#!/usr/bin/env python3
"""Genera una pagina HTML con tutti i settori di Bottega: palette, caratteri, azione principale.

Uso:
    python3 catalogo.py > catalogo.html
"""
from __future__ import annotations

import html
import sys

from cerca import carica
from tokens import costruisci, contrasto


def scheda(s: dict, pal: dict, fnt: dict) -> str:
    t = costruisci(pal, "#0A6E3C" if "USA" in pal["primario"] else None)
    e = html.escape
    pulsante = f"background:{t['primario']};color:{t['su-primario']}"
    return f"""
<article style="background:{t['sfondo']};color:{t['testo']};border:1px solid {t['bordo']}">
  <p class="settore" style="color:{t['primario-testo']}">{e(s['settore'])}</p>
  <h2 style="font-family:'{e(fnt['titoli'])}',serif">{e(s['cta_principale'])}</h2>
  <p class="tono">{e(s['tono'])}</p>
  <div class="strisce">{''.join(f'<span style="background:{t[r]}" title="{r} {t[r]}"></span>' for r in ('sfondo','superficie','testo','primario','accento'))}</div>
  <div class="piede"><span class="btn" style="{pulsante}">{e(s['cta_principale'])}</span>
  <small>{e(fnt['titoli'])} + {e(fnt['testo'])} · {contrasto(t['testo'], t['sfondo']):.1f}:1</small></div>
</article>"""


def main() -> int:
    palette = {p["nome"]: p for p in carica("palette")}
    font = {f["nome"]: f for f in carica("font")}
    famiglie = sorted({f[k] for f in font.values() for k in ("titoli", "testo")})
    query = "&".join("family=" + f.replace(" ", "+") + ":wght@400;600" for f in famiglie)
    schede = "".join(scheda(s, palette[s["palette"]], font[s["font"]]) for s in carica("settori"))
    print(f"""<!doctype html><html lang="it"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>Bottega · catalogo</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?{query}&display=swap">
<style>
body{{margin:0;padding:40px;background:#EDEBE6;font-family:Inter,system-ui,sans-serif;color:#1B1B1A}}
header{{max-width:1240px;margin:0 auto 28px}} header h1{{font:600 40px/1.1 Fraunces,serif;margin:0 0 6px}}
header p{{margin:0;color:#55534E}}
main{{display:grid;grid-template-columns:repeat(4,1fr);gap:16px;max-width:1240px;margin:0 auto}}
article{{border-radius:12px;padding:20px;display:flex;flex-direction:column;gap:8px}}
.settore{{font-size:13px;font-weight:600;margin:0}} h2{{font-size:24px;line-height:1.15;margin:0;font-weight:600}}
.tono{{font-size:13px;margin:0;opacity:.8;min-height:34px}}
.strisce{{display:flex;height:28px;border-radius:6px;overflow:hidden}} .strisce span{{flex:1}}
.piede{{display:flex;flex-direction:column;align-items:flex-start;gap:8px;margin-top:4px}}
.btn{{font-size:13px;font-weight:600;padding:8px 12px;border-radius:8px;white-space:nowrap}}
small{{font-size:11px;opacity:.75}}
</style></head><body>
<header><h1>Bottega</h1><p>20 settori di attività italiane: palette, caratteri e azione principale, con il contrasto del testo.</p></header>
<main>{schede}</main></body></html>""")
    return 0


if __name__ == "__main__":
    sys.exit(main())
