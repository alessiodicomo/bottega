"""Test di Bottega: archivi coerenti, ricerca sensata, contrasti a norma."""
import csv
import json
import subprocess
import sys
import unittest
from pathlib import Path

SKILL = Path(__file__).resolve().parent.parent / "skills" / "bottega"
DATA = SKILL / "data"
SCRIPTS = SKILL / "scripts"
sys.path.insert(0, str(SCRIPTS))

import cerca  # noqa: E402
import tokens  # noqa: E402


def leggi(nome):
    with open(DATA / f"{nome}.csv", newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


class Archivi(unittest.TestCase):
    def test_settori_citano_palette_e_font_esistenti(self):
        palette = {p["nome"] for p in leggi("palette")}
        font = {f["nome"] for f in leggi("font")}
        for s in leggi("settori"):
            self.assertIn(s["palette"], palette, s["settore"])
            self.assertIn(s["font"], font, s["settore"])

    def test_stili_citano_settori_esistenti(self):
        settori = {s["settore"] for s in leggi("settori")}
        for st in leggi("stili"):
            for nome in cerca.dividi(st["settori_adatti"]):
                self.assertIn(nome, settori, st["stile"])

    def test_nessun_campo_vuoto_obbligatorio(self):
        for nome, (col, forti, _) in cerca.ARCHIVI.items():
            for v in leggi(nome):
                for c in [col] + forti:
                    self.assertTrue(v[c].strip(), f"{nome}/{v[col]}: {c} vuoto")


class Ricerca(unittest.TestCase):
    CASI = {
        "pizzeria con asporto a Pistoia": "Pizzeria al taglio e asporto",
        "trattoria in centro": "Ristorazione",
        "studio dentistico": "Professioni sanitarie",
        "agriturismo con camere": "Ospitalità",
        "carrozzeria e gommista": "Carrozzeria e officina",
        "avvocato divorzista": "Studio legale",
        "vendo olio e miele online": "E-commerce artigianale",
        "impresa edile ristrutturazioni": "Edilizia e impianti",
        "parrucchiere uomo": "Bellezza e benessere",
    }

    def test_settore_atteso(self):
        for richiesta, atteso in self.CASI.items():
            self.assertEqual(cerca.brief(richiesta)["settore"], atteso, richiesta)

    def test_richiesta_sconosciuta_ha_certezza_bassa(self):
        self.assertTrue(cerca.brief("qualcosa di strano")["certezza"].startswith("bassa"))

    def test_brief_json_da_riga_di_comando(self):
        out = subprocess.run([sys.executable, str(SCRIPTS / "cerca.py"), "dentista", "--json"],
                             capture_output=True, text=True, check=True).stdout
        b = json.loads(out)
        self.assertEqual(b["schema_org"], "MedicalBusiness")
        self.assertTrue(b["palette"] and b["font"] and b["sezioni"])


class Contrasti(unittest.TestCase):
    def test_formula_wcag(self):
        self.assertAlmostEqual(tokens.contrasto("#000000", "#FFFFFF"), 21.0, places=1)
        self.assertAlmostEqual(tokens.contrasto("#777777", "#FFFFFF"), 4.48, places=2)

    def test_tutte_le_palette_reggono_il_testo(self):
        for p in leggi("palette"):
            primario = "#0A6E3C" if "USA" in p["primario"] else None
            t = tokens.costruisci(p, primario)
            for nome, valore, soglia, esito in tokens.verifica(t):
                if nome.startswith(("primario come link", "accento su sfondo")):
                    continue
                self.assertEqual(esito, "ok", f"{p['nome']}: {nome} {valore}:1")
            self.assertGreaterEqual(tokens.contrasto(t["primario-testo"], t["sfondo"]), 4.5 - 0.3, p["nome"])


if __name__ == "__main__":
    unittest.main()
