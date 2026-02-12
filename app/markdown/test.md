# CSS

### Doelgroep

Voor wie is deze cursus bedoeld? Als je de volgende vragen met 'ja' kunt beantwoorden dan is deze cursus voor jou!

- Je kunt met HTML5 een structuur voor een website opzetten
- Je wil graag leren en begrijpen hoe je een website kunt vormgeven
- Je wil graag aan de slag met het maken van moderne websites

**Wat ga je leren in deze cursus**

- Je leert gebruik te maken van selectors en attributen om de html-elementen op je website van een stijl te voorzien
- Je leert welke manieren er zijn om een layout op te bouwen
- Je leert elementen te positioneren en vorm te geven.
- Je leert hoe je een website vanaf het ontwerp kunt realiseren met HTML5 en CSS3

**Activiteiten**

- In de cursus ga je vooral zelf aan de slag met het maken van websites
- Je gaat een aantal sites bouwen en vormgeven met behulp van CSS

Uitgangspunt bij de eerste oefeningen met CSS is de website van Wilkens.

Met CSS kun je HTML-elementen een stijl geven. Dat betekent dat je de vorm, de positie en de kleur van elementen kunt manipuleren met CSS.

Je kunt zelfs animaties maken met elementen.



## Externe css

Je kunt je css-stijlen  opnemen in een apart document. Bijv. stijl.css.

Je moet dan een verwijzing maken naar stijl.css vanuit het html-document (index.html).

Stel je hebt de volgende map-structuur:

```
website | -- css | -- stijl . css | -- index . html
```

In dit geval moet je in het index.html bestand een (relatieve) verwijzing opnemen naar css/stijl.css.

Externe css is vooral handig als je meerdere pagina's hebt waar dezelfde stijl wordt toegepast.

```
<! DOCTYPE html >
< html lang = " en " > < head > < link rel = " stylesheet " href = " css/stijl.css " > </ head > ....
```

## Interne css

Bij de introductie heb je gezien dat je css kunt opnemen in de header van je document.

Je maakt dan gebruik van de style-tag.

```
<! DOCTYPE html >
< html lang = " en " > < head > < style > nav { background-color : yellow ; } </ style > </ head >
```

Interne css is vooral handig als je stijlen hebt die maar op 1 pagina voorkomen.

## Inline css

Bij inline css plaats je de css code als attribuut van de tag....

```
< h1 style = " background-color : yellow ; padding : 20px ; " > Dit is een kopje </ h1 >
```

Vooral handig als je 1 element hebt dat een andere stijl moet krijgen.

Je kunt de verschillende methoden door elkaar gebruiken, maar als je een element op meerdere plaatsen een stijl geeft dan

gaat inline voor intern en intern gaat weer voor extern.

```
<! DOCTYPE html >
< html lang = " en " > < head > < style > p { color : green ; } </ style > </ head >
< body > < p style = " color : red ; " > Deze tekst wordt rood, want inline overschrijft de waarde in het interne stylesheet. </ p > </ body >
```

Stel, er moet een lijn komen om de tabel en de afzonderlijke tabel-cellen moeten ook een lijn krijgen.

Als je onderstaande css toepast op een tabel dan krijg je een dubbele lijn...

```
table, td, th { border-width : 1px ; border-color : black ; border-style : solid ;
```

| Woningtype              | Gemiddeld verbruik per jaar in m3   | Kosten per maand in €   |
|-------------------------|-------------------------------------|-------------------------|
| Hoekwoning              | 1.380 m3                            | 113,-                   |
| 2 onder 1 kap           | 1.560 m3                            | 124,-                   |
| Vrijstaand              | 2.010 m3                            | 154,-                   |
| Gemiddeld alle woningen | 1.254 m3                            | 104,-                   |

Standaard voegt je browser een beetje ruimte tussen de lijn om de tabel (table) en de lijn om een tabel-cel (td).

Je kunt dit voorkomen met de eigenschap 'border-collapse' en de waarde 'collapse'.

```
table, td, th { border-collapse : collapse ; border-width : 1px ; border-color : black ; border-style : solid ;
```

| Woningtype              | Gemiddeld verbruik per jaar in m3   | Kosten per maand in €   |
|-------------------------|-------------------------------------|-------------------------|
| Hoekwoning              | 1.380 m3                            | 113,-                   |
| 2 onder 1 kap           | 1.560 m3                            | 124,-                   |
| Vrijstaand              | 2.010 m3                            | 154,-                   |
| Gemiddeld alle woningen | 1.254 m3                            | 104,-                   |

### Onderwerpen

- [Externe css](#externe-css)
- [Interne css](#interne-css)
- [Inline css](#inline-css)