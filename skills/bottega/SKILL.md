---
name: bottega
description: "Archivio di design per i siti delle attività italiane: 20 settori (ristoranti, B&B, officine, studi legali, commercialisti, dentisti, negozi, B2B...), 14 direzioni di stile, 18 modelli di sezione, 20 palette con controllo dei contrasti WCAG, 14 coppie di caratteri, dati schema.org e obblighi italiani. Da una frase («sito per la pizzeria di mio zio a Pistoia») compone il brief di design e genera i token CSS o Tailwind. Usala quando progetti, costruisci o rifai il sito di una PMI, di un artigiano o di un professionista italiano, anche se l'utente non parla di design."
license: MIT
metadata:
  author: Alessio Di Como
  version: "1.0.0"
---

# Bottega

Il sito di una piccola attività ha un lavoro solo: far fare al visitatore **una** azione (chiamare, prenotare, chiedere un preventivo, passare in negozio). Tutto il resto serve a fargli capire che si può fidare.

Bottega è l'archivio da cui partire per non progettare ogni volta da zero e per non finire nel sito-modello che sta bene a tutti e non appartiene a nessuno. Le scelte vengono dal settore e dall'attività vera, non da quello che va di moda.

## Come si usa

`scripts/` è dentro la cartella di questa skill. Lancia i comandi da lì oppure con il percorso completo.

### 1. Il brief

Passa la richiesta dell'utente con le sue parole:

```bash
python3 scripts/cerca.py "pizzeria con asporto a Pistoia"
```

Ottieni: settore, certezza, azione principale, tono, tipo schema.org, due direzioni di stile possibili, palette, caratteri, sezioni della home con la loro struttura, errori tipici del settore e obblighi da verificare. Aggiungi `--json` per leggerlo da codice.

- **Certezza bassa o media**: guarda le alternative. Se l'attività resta ambigua, chiedi all'utente una riga su che cosa fa prima di andare avanti.
- **Due direzioni di stile**: scegline una e dichiarala nella risposta, con il perché. Non mescolarle.

### 2. Una ricerca mirata

Per un solo archivio, quando serve un pezzo e non il brief intero:

```bash
python3 scripts/cerca.py "prenotazione" --dominio sezioni
python3 scripts/cerca.py "elegante" --dominio stili
python3 scripts/cerca.py --elenco palette
```

Archivi: `settori`, `stili`, `sezioni`, `palette`, `font`.

### 3. I token

```bash
python3 scripts/tokens.py terracotta-crema --font fraunces-inter              # CSS
python3 scripts/tokens.py terracotta-crema --font fraunces-inter --formato tailwind
python3 scripts/tokens.py colori-insegna --primario "#0A6E3C"                  # colore dal logo
```

Il comando stampa le variabili e il controllo dei contrasti WCAG 2.2 (testo, pulsanti, link, etichette). Esce con errore se una coppia di testo non arriva a 4,5:1. Se il primario non regge come colore dei link, propone `--colore-primario-testo`, una sua variante più scura: usala per i link.

**Se l'attività ha già un logo o un'insegna**, il primario si prende da lì con `--primario`. La palette dell'archivio dà il resto.

## Regole che valgono per ogni settore

1. **Dati veri o segnaposto.** Mai inventare anni di attività, numeri, recensioni, certificazioni, prezzi o orari. Se manca un dato scrivi `[DA CONFERMARE: orari]` ed elencalo alla fine.
2. **L'azione principale si vede subito**, anche a 360px di larghezza, senza scorrere.
3. **Telefono, WhatsApp, email e indirizzo sono link** (`tel:`, `https://wa.me/`, `mailto:`, Maps).
4. **Il testo è testo**: menù, listini e orari non stanno dentro immagini o PDF.
5. **Foto vere.** Le foto stock si riconoscono e abbassano la fiducia. Meglio meno foto, ma dell'attività.
6. **Caratteri ospitati sul sito**, al massimo due famiglie e quattro pesi.
7. **Niente che parta prima del consenso**: mappe, video e statistiche di terzi si caricano dopo la scelta sui cookie o al clic.
8. **Piè di pagina legale** con ragione sociale e P.IVA: vedi [references/obblighi-legali.md](references/obblighi-legali.md).
9. **SEO locale**: titolo con attività e città, JSON-LD del tipo indicato dal brief, nome-indirizzo-telefono identici alla scheda Google. Vedi [references/seo-locale.md](references/seo-locale.md).

## Ordine di lavoro

1. Brief con `cerca.py`.
2. Raccolta dei dati veri dell'attività (vecchio sito, scheda Google, titolare).
3. Scelta della direzione e dei token con `tokens.py`.
4. Costruzione: prima mobile, poi desktop.
5. Controllo finale: contrasti, link di contatto, dati legali, segnaposto rimasti.

## Allargare l'archivio

Gli archivi sono CSV in `data/`: si modificano con un foglio di calcolo. Una riga nuova in `settori.csv` deve citare una `palette` e un `font` esistenti; `tests/` controlla che sia così.
