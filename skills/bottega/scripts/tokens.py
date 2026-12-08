#!/usr/bin/env python3
"""Trasforma una palette e una coppia di caratteri di Bottega in token pronti, con il controllo dei contrasti.

Uso:
    python3 tokens.py terracotta-crema                       # CSS custom properties + report contrasti
    python3 tokens.py terracotta-crema --font fraunces-inter --formato tailwind
    python3 tokens.py --primario "#B5532E"                    # usa il colore del logo al posto del primario

Formati: css (predefinito), tailwind (blocco @theme di Tailwind v4), json.
Il report segue WCAG 2.2: 4,5:1 per il testo normale, 3:1 per testo grande ed elementi grafici.
"""
from __future__ import annotations

import argparse
import csv
import json
import re
import sys
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data"
RUOLI = ("sfondo", "superficie", "testo", "primario", "accento")


def leggi(nome: str) -> list[dict[str, str]]:
    with open(DATA / f"{nome}.csv", newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def rgb(hex_: str) -> tuple[float, float, float]:
    h = hex_.lstrip("#")
    if not re.fullmatch(r"[0-9a-fA-F]{6}", h):
        raise ValueError(f"colore non valido: {hex_}")
    return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))  # type: ignore[return-value]


def luminanza(hex_: str) -> float:
    def lin(c: float) -> float:
        return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4

    r, g, b = (lin(c) for c in rgb(hex_))
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrasto(a: str, b: str) -> float:
    la, lb = sorted((luminanza(a), luminanza(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


def scurisci(hex_: str, fattore: float) -> str:
    return "#" + "".join(f"{round(c * fattore * 255):02X}" for c in rgb(hex_))


def testo_su(colore: str, *candidati: str) -> str:
    """Sceglie, tra i candidati, il colore di testo che si legge meglio sopra un fondo."""
    return max(candidati, key=lambda c: contrasto(colore, c))


def verifica(t: dict[str, str]) -> list[tuple[str, float, float, str]]:
    coppie = [
        ("testo su sfondo", t["testo"], t["sfondo"], 4.5),
        ("testo su superficie", t["testo"], t["superficie"], 4.5),
        ("testo sul primario (pulsanti)", t["su-primario"], t["primario"], 4.5),
        ("primario come link su sfondo", t["primario"], t["sfondo"], 4.5),
        ("testo sull'accento (etichette, evidenziazioni)", t["su-accento"], t["accento"], 4.5),
        ("accento su sfondo come icona o bordo", t["accento"], t["sfondo"], 3.0),
    ]
    return [(nome, round(contrasto(a, b), 2), soglia, "ok" if contrasto(a, b) >= soglia else "NO") for nome, a, b, soglia in coppie]


def costruisci(palette: dict[str, str], primario: str | None) -> dict[str, str]:
    t = {r: palette[r] for r in RUOLI}
    if primario:
        t["primario"] = primario
    for r in ("primario", "accento"):
        if not t[r].startswith("#") or "USA" in t[r]:
            raise SystemExit(f"La palette «{palette['nome']}» prende il {r} dal logo: passa --primario \"#RRGGBB\".")
    t["su-primario"] = testo_su(t["primario"], "#FFFFFF", t["testo"], t["sfondo"])
    t["su-accento"] = testo_su(t["accento"], "#FFFFFF", t["testo"], t["sfondo"])
    # variante del primario leggibile come testo su sfondo chiaro
    link, f = t["primario"], 1.0
    while contrasto(link, t["sfondo"]) < 4.5 and f > 0.3:
        f -= 0.05
        link = scurisci(t["primario"], f)
    t["primario-testo"] = link
    t["bordo"] = t["testo"] + "1A"  # testo al 10%
    return t


def css(t: dict[str, str], font: dict[str, str] | None) -> str:
    righe = [":root {"] + [f"  --colore-{k}: {v};" for k, v in t.items()]
    if font:
        righe += [f"  --font-titoli: \"{font['titoli']}\", Georgia, serif;" if font["titoli"] in SERIF
                  else f"  --font-titoli: \"{font['titoli']}\", system-ui, sans-serif;",
                  f"  --font-testo: \"{font['testo']}\", system-ui, sans-serif;"]
    righe += ["  --raggio: 8px;", "  --passo: 4px;", "}"]
    return "\n".join(righe)


def tailwind(t: dict[str, str], font: dict[str, str] | None) -> str:
    righe = ['@import "tailwindcss";', "", "@theme {"] + [f"  --color-{k}: {v};" for k, v in t.items()]
    if font:
        righe += [f"  --font-titoli: \"{font['titoli']}\", serif;", f"  --font-testo: \"{font['testo']}\", sans-serif;"]
    return "\n".join(righe + ["}"])


SERIF = {"Fraunces", "Cormorant Garamond", "Newsreader", "Playfair Display"}


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("palette", nargs="?", default="inchiostro-avorio", help="nome della palette (vedi cerca.py --elenco palette)")
    ap.add_argument("--font", help="nome della coppia di caratteri")
    ap.add_argument("--primario", help="colore del logo da usare come primario, es. #B5532E")
    ap.add_argument("--formato", choices=["css", "tailwind", "json"], default="css")
    a = ap.parse_args()

    palette = next((p for p in leggi("palette") if p["nome"] == a.palette), None)
    if not palette:
        print(f"Palette «{a.palette}» non trovata.", file=sys.stderr)
        return 2
    font = next((f for f in leggi("font") if f["nome"] == a.font), None) if a.font else None
    t = costruisci(palette, a.primario)
    report = verifica(t)

    if a.formato == "json":
        print(json.dumps({"token": t, "font": font, "contrasti": report}, ensure_ascii=False, indent=2))
    else:
        print(css(t, font) if a.formato == "css" else tailwind(t, font))
        print("\n/* Contrasti WCAG 2.2")
        for nome, valore, soglia, esito in report:
            print(f"   {esito:>2}  {valore:>5}:1  (min {soglia}:1)  {nome}")
        if contrasto(t["accento"], t["sfondo"]) < 3:
            print("   L'accento è chiaro: usalo come fondo con --colore-su-accento sopra, non per icone o bordi sottili.")
        if t["primario-testo"] != t["primario"]:
            print(f"   Per i link usa --colore-primario-testo ({t['primario-testo']}): il primario puro non regge su sfondo.")
        print("*/")
    # il primario come link non blocca: per i link c'è già la variante scurita
    return 1 if any(esito == "NO" for nome, _, _, esito in report if not nome.startswith(("primario come link", "accento su sfondo"))) else 0


if __name__ == "__main__":
    sys.exit(main())
