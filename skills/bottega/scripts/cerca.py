#!/usr/bin/env python3
"""Bottega: cerca negli archivi di design e compone il brief per il sito di un'attività italiana.

Uso:
    python3 cerca.py "pizzeria con asporto a Pistoia"          # brief completo in Markdown
    python3 cerca.py "dentista" --json                          # brief in JSON
    python3 cerca.py "prenotazione" --dominio sezioni           # cerca in un solo archivio
    python3 cerca.py --elenco settori|stili|sezioni|palette|font

Archivi in ../data/*.csv. Solo libreria standard.
"""
from __future__ import annotations

import argparse
import csv
import json
import math
import re
import sys
import unicodedata
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data"
VUOTE = set(
    "con per una uno del della dei degli delle che non sono mio mia nel nella alla dal tra fra come anche piu molto "
    "sito web pagina fare fammi voglio".split()
)
# colonna con il nome e colonne in cui cercare, per ogni archivio
ARCHIVI = {
    "settori": ("settore", ["settore", "parole_chiave"], ["sezioni_essenziali"]),
    "stili": ("stile", ["stile", "parole_chiave", "settori_adatti"], ["descrizione"]),
    "sezioni": ("sezione", ["sezione", "parole_chiave"], ["quando", "struttura"]),
    "palette": ("nome", ["nome", "umore"], ["note"]),
    "font": ("nome", ["nome", "titoli", "testo", "carattere", "uso"], ["note"]),
}


def carica(nome: str) -> list[dict[str, str]]:
    with open(DATA / f"{nome}.csv", newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def parole(testo: str) -> list[str]:
    testo = unicodedata.normalize("NFKD", testo.lower())
    testo = "".join(c for c in testo if not unicodedata.combining(c))
    # radice grezza a 6 lettere: "ristoranti" e "ristorante" si incontrano
    return [p[:6] for p in re.findall(r"[a-z0-9&]+", testo) if len(p) > 2 and p not in VUOTE]


class Indice:
    """Punteggio a parole pesate (tipo BM25 senza lunghezza): le colonne forti decidono, le deboli spareggiano."""

    def __init__(self, archivio: str) -> None:
        self.nome_col, self.forti, self.deboli = ARCHIVI[archivio]
        self.voci = carica(archivio)
        conteggi: dict[str, int] = {}
        for v in self.voci:
            for p in set(self._forti(v)):
                conteggi[p] = conteggi.get(p, 0) + 1
        self.idf = {p: math.log(1 + len(self.voci) / c) for p, c in conteggi.items()}

    def _forti(self, v: dict[str, str]) -> list[str]:
        return parole(" ".join(v[c] for c in self.forti))

    def punteggio(self, q: list[str], v: dict[str, str]) -> float:
        forti = set(self._forti(v))
        s = sum(3.0 * self.idf.get(p, 1.0) for p in q if p in forti)
        if s == 0:
            return 0.0
        deboli = set(parole(" ".join(v[c] for c in self.deboli)))
        return s + sum(0.3 for p in q if p in deboli)

    def cerca(self, richiesta: str, n: int = 3) -> list[tuple[float, dict[str, str]]]:
        q = parole(richiesta)
        ris = sorted(((self.punteggio(q, v), v) for v in self.voci), key=lambda x: x[0], reverse=True)
        return [r for r in ris[:n] if r[0] > 0]


def dividi(campo: str) -> list[str]:
    return [s.strip() for s in campo.split(";") if s.strip()]


def brief(richiesta: str) -> dict:
    trovati = Indice("settori").cerca(richiesta, n=3)
    settori = carica("settori")
    if not trovati:
        settore = next(v for v in settori if v["settore"] == "Servizi alla persona")
        certezza, alternative = "bassa: nessuna parola chiave riconosciuta, uso un settore generico", []
    else:
        settore = trovati[0][1]
        secondo = trovati[1][0] if len(trovati) > 1 else 0
        certezza = "alta" if trovati[0][0] > 2 * secondo else "media"
        alternative = [v["settore"] for _, v in trovati[1:]]

    palette = next((p for p in carica("palette") if p["nome"] == settore["palette"]), None)
    font = next((f for f in carica("font") if f["nome"] == settore["font"]), None)
    stili = [s for s in carica("stili") if settore["settore"] in dividi(s["settori_adatti"])]
    tutte_sezioni = carica("sezioni")
    sezioni = []
    for nome in dividi(settore["sezioni_essenziali"]):
        modello = Indice("sezioni").cerca(nome, n=1)
        sezioni.append({"sezione": nome, "modello": modello[0][1] if modello else None})

    return {
        "richiesta": richiesta,
        "settore": settore["settore"],
        "certezza": certezza,
        "alternative": alternative,
        "schema_org": settore["schema_org"],
        "azione_principale": settore["cta_principale"],
        "tono": settore["tono"],
        "stili": stili[:2],
        "palette": palette,
        "font": font,
        "sezioni": sezioni,
        "sezioni_sempre": [s for s in tutte_sezioni if s["quando"] == "Sempre"],
        "errori_tipici": dividi(settore["errori_tipici"]),
        "obblighi": dividi(settore["obblighi_specifici"]),
    }


def markdown(b: dict) -> str:
    out = [f"# Brief Bottega · {b['settore']}",
           f"_«{b['richiesta']}» · certezza {b['certezza']}"
           + (f" · alternative: {', '.join(b['alternative'])}" if b["alternative"] else "") + "_", "",
           f"- **Azione principale:** {b['azione_principale']}",
           f"- **Tono:** {b['tono']}",
           f"- **Tipo schema.org:** `{b['schema_org']}`", ""]
    if b["stili"]:
        out.append("## Direzioni possibili")
        for s in b["stili"]:
            out += [f"### {s['stile']}", s["descrizione"] + ".",
                    f"- Segni distintivi: {s['segni_distintivi']}", f"- Da evitare: {s['da_evitare']}", ""]
    p = b["palette"]
    if p:
        out += [f"## Palette `{p['nome']}` · {p['umore']}", "| Ruolo | Colore |", "|---|---|"]
        out += [f"| {r} | `{p[r]}` |" for r in ("sfondo", "superficie", "testo", "primario", "accento")]
        out += ["", f"> {p['note']}" if p["note"] else "",
                f"Token e contrasti: `python3 tokens.py {p['nome']}`", ""]
    f = b["font"]
    if f:
        out += [f"## Caratteri `{f['nome']}`",
                f"Titoli **{f['titoli']}**, testo **{f['testo']}**: {f['carattere']}. {f['note']}".strip(), ""]
    out.append("## Sezioni della home")
    for s in b["sezioni"]:
        m = s["modello"]
        out.append(f"- **{s['sezione']}**" + (f": {m['struttura']}. _Evita: {m['errori']}_" if m else ""))
    out += ["", "In ogni pagina: " + "; ".join(s["sezione"] for s in b["sezioni_sempre"]) + ".", "",
            "## Errori tipici del settore"] + [f"- {e}" for e in b["errori_tipici"]]
    out += ["", "## Obblighi da verificare"] + [f"- {o}" for o in b["obblighi"]]
    out += ["", "> Promemoria tecnico, non consulenza legale: vedi `references/obblighi-legali.md`."]
    return "\n".join(x for x in out if x is not None)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("richiesta", nargs="?", help="descrizione dell'attività o di quello che cerchi, in parole libere")
    ap.add_argument("--dominio", choices=list(ARCHIVI), help="cerca in un solo archivio")
    ap.add_argument("--elenco", choices=list(ARCHIVI), help="elenca le voci di un archivio")
    ap.add_argument("--json", action="store_true", help="risultato in JSON")
    ap.add_argument("-n", type=int, default=3, help="quanti risultati con --dominio (predefinito 3)")
    a = ap.parse_args()

    if a.elenco:
        col = ARCHIVI[a.elenco][0]
        print("\n".join(v[col] for v in carica(a.elenco)))
        return 0
    if not a.richiesta:
        ap.print_help()
        return 2
    if a.dominio:
        ris = Indice(a.dominio).cerca(a.richiesta, n=a.n)
        if a.json:
            print(json.dumps([v for _, v in ris], ensure_ascii=False, indent=2))
        elif not ris:
            print(f"Nessun risultato in «{a.dominio}». Prova --elenco {a.dominio}.")
        else:
            for s, v in ris:
                print(f"## {v[ARCHIVI[a.dominio][0]]}  (punteggio {s:.1f})")
                print("\n".join(f"- {k}: {x}" for k, x in v.items() if k != ARCHIVI[a.dominio][0]) + "\n")
        return 0
    b = brief(a.richiesta)
    print(json.dumps(b, ensure_ascii=False, indent=2) if a.json else markdown(b))
    return 0


if __name__ == "__main__":
    sys.exit(main())
