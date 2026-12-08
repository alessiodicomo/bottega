# Brief Bottega · Ristorazione
_«trattoria a Firenze» · certezza alta_

- **Azione principale:** Prenota un tavolo
- **Tono:** caldo, concreto, sensoriale ma sobrio
- **Tipo schema.org:** `Restaurant`

## Direzioni possibili
### Editoriale caldo
Impaginazione da rivista: titoli con grazie grandi, foto a tutta larghezza, testo su colonna stretta.
- Segni distintivi: Capolettera; didascalie sotto le foto; filetti sottili come separatori
- Da evitare: Fondi beige ovunque senza contrasto; corsivi a pioggia

### Trattoria vera
Diretto e generoso come la lavagna del giorno: piatti e prezzi in grande, poche foto ma vere.
- Segni distintivi: Piatto del giorno in evidenza; prezzi con cifre tabellari; numero di telefono enorme
- Da evitare: Finto rustico con texture legno e font calligrafici illeggibili

## Palette `terracotta-crema` · caldo artigianale
| Ruolo | Colore |
|---|---|
| sfondo | `#FBF7F0` |
| superficie | `#F3EADB` |
| testo | `#2B2118` |
| primario | `#B5532E` |
| accento | `#5F6E33` |

> Ristorazione tradizionale; il primario regge testo bianco solo da 18px in su
Token e contrasti: `python3 tokens.py terracotta-crema`

## Caratteri `fraunces-inter`
Titoli **Fraunces**, testo **Inter**: caldo, editoriale. Fraunces con opsz; self-hosting consigliato

## Sezioni della home
- **Menù in pagina come testo**: Categorie come indice cliccabile; piatto, descrizione breve, prezzo allineato; data di aggiornamento; allergeni o come chiederli. _Evita: Solo PDF; foto del menù cartaceo; prezzi in immagine_
- **Orari e giorno di chiusura**: Tabella giorni/orari; oggi evidenziato; chiusure e festività; stesso dato del JSON-LD e di Google. _Evita: Orari in immagine; «sempre aperti» non vero_
- **Prenotazione**: Il canale preferito per primo (telefono, WhatsApp, servizio esterno); 3 passi al massimo; conferma chiara. _Evita: Modulo con 12 campi; prenotazione solo via email_
- **Dove siamo con mappa**: Indirizzo come link a Maps; mappa statica o caricata al clic; parcheggio, citofono, accessibilità. _Evita: Iframe di Google Maps caricato prima del consenso_
- **Foto di sala e piatti**: Lavori reali con didascalia: dove, cosa, quando; filtri per tipo se più di 12. _Evita: Foto stock; galleria senza testo; lightbox che non si chiude su mobile_

In ogni pagina: Apertura con azione; Orari; Chi siamo; Piè di pagina legale.

## Errori tipici del settore
- Menù solo in PDF
- foto stock di piatti che non fanno
- orari non aggiornati
- musica automatica

## Obblighi da verificare
- Allergeni: informazione disponibile (Reg. UE 1169/2011)
- P.IVA in home

> Promemoria tecnico, non consulenza legale: vedi `references/obblighi-legali.md`.
