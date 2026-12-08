# Bottega

**L'archivio di design per i siti delle attività italiane, come skill per Claude Code e gli altri agenti.**

Dici «fammi il sito per la pizzeria di mio zio a Pistoia» e l'agente non parte dal solito modello viola con tre card: parte dal settore. Bottega gli dà l'azione principale che quel cliente deve fare, il tono, due direzioni di stile, una palette con i contrasti già controllati, i caratteri, le sezioni della home con la loro struttura, il tipo schema.org e gli obblighi italiani da verificare.

![Le 20 schede di settore di Bottega: palette, caratteri e azione principale](assets/catalogo.png)

[English below](#english)

## Che cosa c'è dentro

| Archivio | Voci | Esempi |
|---|---|---|
| Settori | 20 | ristorazione, asporto, ospitalità, officine, studi legali, commercialisti, sanità, B2B, terzo settore |
| Stili | 14 | Editoriale caldo, Trattoria vera, Studio sobrio, Officina tecnica, Clinico gentile, Bottega di quartiere |
| Sezioni | 18 | apertura con azione, barra azione mobile, menù in pagina, orari, preventivo guidato, piè di pagina legale |
| Palette | 20 | con ruoli (sfondo, superficie, testo, primario, accento) e controllo WCAG 2.2 |
| Caratteri | 14 coppie | tutte disponibili con licenza libera |

Più due riferimenti: [obblighi legali](skills/bottega/references/obblighi-legali.md) (P.IVA in home, art. 2250 c.c., cookie secondo il Garante, accessibilità, Codice del Consumo, regole di settore) e [SEO locale](skills/bottega/references/seo-locale.md).

## Installazione

Claude Code, in ogni progetto:

```bash
claude plugin marketplace add alessiodicomo/bottega
claude plugin install bottega@bottega
```

Poi apri una nuova sessione. Per altri agenti (Codex, Cursor, Gemini CLI) copia la cartella `skills/bottega` dove l'agente legge le skill.

## Come si usa

Non serve un comando: chiedi un sito per un'attività e la skill entra da sola. Gli script si possono usare anche a mano.

```bash
# brief completo
python3 skills/bottega/scripts/cerca.py "trattoria a Firenze"

# un solo archivio
python3 skills/bottega/scripts/cerca.py "prenotazione" --dominio sezioni

# token CSS o Tailwind v4, con il controllo dei contrasti
python3 skills/bottega/scripts/tokens.py terracotta-crema --font fraunces-inter --formato tailwind

# primario preso dal logo del cliente
python3 skills/bottega/scripts/tokens.py colori-insegna --primario "#0A6E3C"
```

Esempi di uscita: [brief per una trattoria](esempi/brief-trattoria.md), [tema Tailwind](esempi/tema-trattoria.css), [catalogo HTML](esempi/catalogo.html).

```text
/* Contrasti WCAG 2.2
   ok  14.75:1  (min 4.5:1)  testo su sfondo
   ok   4.95:1  (min 4.5:1)  testo sul primario (pulsanti)
   ok   4.64:1  (min 4.5:1)  primario come link su sfondo
*/
```

## Perché

I siti delle piccole attività italiane sbagliano quasi sempre le stesse cose: menù in PDF, orari vecchi, telefono non cliccabile, foto stock, P.IVA dimenticata, Google Maps caricato prima del consenso. E i siti generati con l'AI aggiungono le loro: gradienti viola, emoji, testi che potrebbero essere di chiunque. Bottega mette nero su bianco le regole che un buon web designer applica a memoria, settore per settore, in un formato che un agente può interrogare.

## Principi

- **Dati veri o segnaposto**: la skill vieta di inventare numeri, recensioni, orari e certificazioni.
- **Nessuna dipendenza**: solo Python 3.10+ e la libreria standard.
- **Archivi modificabili**: sono CSV, si aprono con un foglio di calcolo; i test controllano che restino coerenti.

## Sviluppo

```bash
python3 -m unittest discover -s tests -v
```

## Skill della stessa famiglia

- [sartoria](https://github.com/alessiodicomo/sartoria): critica e rifinitura su misura di un'interfaccia
- [senzafronzoli](https://github.com/alessiodicomo/senzafronzoli): toglie l'aspetto «fatto con l'AI» da interfacce e testi italiani
- [cruscotto](https://github.com/alessiodicomo/cruscotto): interfacce per gestionali, magazzino, ordini e dashboard

## Licenza

MIT. I nomi dei caratteri si riferiscono a famiglie con licenza libera (SIL OFL); le norme citate sono un promemoria tecnico, non consulenza legale.

---

## English

**Bottega** ("workshop") is a design knowledge base for websites of Italian small businesses, packaged as an agent skill. From one sentence ("a website for my uncle's pizzeria in Pistoia") it builds a design brief: primary action, tone, two style directions, a palette with WCAG 2.2 contrast checks, font pairing, home-page sections, schema.org type and the Italian legal requirements to check (VAT number on the home page, cookie rules from the Italian DPA, accessibility, consumer code).

20 business sectors, 14 styles, 18 section patterns, 20 palettes, 14 font pairings, all as editable CSV files queried by dependency-free Python scripts. Install with `claude plugin marketplace add alessiodicomo/bottega` and `claude plugin install bottega@bottega`.
