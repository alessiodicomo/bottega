# SEO locale per piccole attività

Chi cerca una pizzeria, un idraulico o un commercialista cerca **vicino a sé**. Il sito deve dire con chiarezza che cosa fai e dove.

## Titoli e descrizioni

- `<title>`: `Attività · Servizio principale a Città` (55-60 caratteri). Esempio: `Officina Rossi · Carrozzeria e revisioni a Pistoia`.
- `<meta name="description">`: 140-160 caratteri, con città e azione («Prenota la revisione online»).
- Un solo `<h1>` per pagina; `lang="it"` sull'elemento `<html>`.
- URL brevi e in italiano: `/servizi/revisione-auto`, non `/page?id=12`.

## Una pagina per ogni cosa che si cerca

Se l'attività fa tre cose che i clienti cercano in modo diverso (es. carrozzeria, gommista, soccorso stradale), fai tre pagine, ognuna con il suo titolo e testo vero. Non creare pagine copia per ogni comune vicino: Google le tratta come contenuto duplicato.

## NAP coerente

Nome, indirizzo e telefono (**NAP**) devono essere scritti **identici** sul sito, sulla scheda Google Business Profile, su Facebook e sulle directory. Stesse abbreviazioni, stesso prefisso.

## Dati strutturati (JSON-LD)

Usa il tipo schema.org del brief (es. `Restaurant`, `AutoRepair`, `LegalService`):

```html
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "AutoRepair",
  "name": "Officina Rossi",
  "url": "https://www.officinarossi.it",
  "telephone": "+39 0573 000000",
  "address": {
    "@type": "PostalAddress",
    "streetAddress": "Via Esempio 1",
    "postalCode": "51100",
    "addressLocality": "Pistoia",
    "addressRegion": "PT",
    "addressCountry": "IT"
  },
  "openingHoursSpecification": [{
    "@type": "OpeningHoursSpecification",
    "dayOfWeek": ["Monday","Tuesday","Wednesday","Thursday","Friday"],
    "opens": "08:30", "closes": "18:30"
  }],
  "vatID": "IT00000000000"
}
</script>
```

Non inserire `aggregateRating` scritto a mano: le valutazioni devono venire da recensioni presenti sul sito, altrimenti Google le ignora o penalizza.

## Rifare un sito senza perdere posizioni

1. Prima di cambiare, elenca tutti gli URL del vecchio sito (sitemap, Search Console, scansione).
2. Ogni vecchio URL resta uguale o fa un **redirect 301** diretto verso la pagina nuova più vicina. Mai tutti verso la home.
3. Dopo la pubblicazione: nuova sitemap in Search Console e controllo degli errori 404 per qualche settimana.

## Velocità

Obiettivi su mobile: LCP sotto 2,5 s, CLS sotto 0,1, INP sotto 200 ms. Le cause più comuni nei siti delle PMI: foto da 4 MB, slider, widget social, caratteri esterni.
