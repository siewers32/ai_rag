### Pagina's

[Introductie](/css/introductie)

[Starten met CSS](/css/starten-met-css)

[Classes en Ids](/css/classes-en-ids)

[Boxmodel](/css/boxmodel)

[Units en maten](/css/units-en-maten)

[Fonts](/css/fonts)

[Display en position](/css/display-en-position)

[Flexbox](/css/flexbox)

[CSS Grid](/css/css-grid)

[Media Queries](/css/media-queries)

[Projecten](/css/projecten)

[Introductie](/css/introductie)

[Starten met CSS](/css/starten-met-css)

[Classes en Ids](/css/classes-en-ids)

[Boxmodel](/css/boxmodel)

[Units en maten](/css/units-en-maten)

[Fonts](/css/fonts)

[Display en position](/css/display-en-position)

[Flexbox](/css/flexbox)

[CSS Grid](/css/css-grid)

[Media Queries](/css/media-queries)

[Projecten](/css/projecten)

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

### Presentaties

- [Presentaties over Frontend](https://static.edutorial.nl/presentaties/index.php?tpl=deltion/#9)

### Uitleg

Websites waar je veel informatie kunt vinden over CSS zijn o.a.

- [Mozilla developer docs](https://developer.mozilla.org/)
- [CSS Tricks](https://css-tricks.com/)
- [W3 Schools](https://www.w3schools.com/)

### Onderwerpen
### Pagina's

[Introductie](/blockchain/introductie)

[Introductie](/blockchain/introductie)

# Blockchain

## Introductie

### Voor wie is deze cursus bedoeld

Blockchain oriëntatie bestaat uit informatie en opdrachten voorbereidend op het examen keuzedeel blockchain oriëntatie (K1105).

Om de cursus te kunnen doen heb je basiskennis ICT nodig.

- Je kunt uitleggen wat een database is
- Je kunt uitleggen wat een netwerk is
- Je hebt ervaring met het werken op computers

### Onderwerpen

- [Introductie](#introductie)
### Pagina's

[Introductie](/css/introductie)

[Starten met CSS](/css/starten-met-css)

[Classes en Ids](/css/classes-en-ids)

[Boxmodel](/css/boxmodel)

[Units en maten](/css/units-en-maten)

[Fonts](/css/fonts)

[Display en position](/css/display-en-position)

[Flexbox](/css/flexbox)

[CSS Grid](/css/css-grid)

[Media Queries](/css/media-queries)

[Projecten](/css/projecten)

[Introductie](/css/introductie)

[Starten met CSS](/css/starten-met-css)

[Classes en Ids](/css/classes-en-ids)

[Boxmodel](/css/boxmodel)

[Units en maten](/css/units-en-maten)

[Fonts](/css/fonts)

[Display en position](/css/display-en-position)

[Flexbox](/css/flexbox)

[CSS Grid](/css/css-grid)

[Media Queries](/css/media-queries)

[Projecten](/css/projecten)

# CSS

```
< ! DOCTYPE html >
< html lang = "en" > < head > < meta charset = "UTF-8" > < title > Wilkens installatiebedrijf < / title > < / head > < body > < header > < nav > < a href = "#nieuws" > Nieuws < / a > < a href = "#over-ons" > Over ons < / a > < a href = "#producten" > Producten < / a > < a href = "#contact" > Contact < / a > < / nav > < / header > ... . < / body >
< / html >
```

Bovenstaande code resulteert in de volgende output in de browser:

[Nieuws](#)

[Over ons](#over-ons)

[Producten](#producten)

[Contact](#contact)

Als we nu de achtergrond van de navigatiebalk een andere kleur willen geven, dan moeten we de volgende css-code toevoegen aan de head van het html-document:

```
< ! DOCTYPE html >
< html lang = "en" > < head > < style > nav { background - color : yellow ; } < / style > < / head > < body > ... ...
```

[Nieuws](#)

[Over ons](#over-ons)

[Producten](#producten)

[Contact](#contact)

De css-code komt tussen 'style'-tags te staan. 'nav' is de selector. De selector geeft aan op welk(e) element(en) de stijl betrekking heeft.

'background-color' is de eigenschap die we in willen stellen voor de 'nav'-tag,

'yellow' is in dit geval de waarde die we toe willen kennen aan de eigenschap 'background-color'.

Als we de kleur van de links willen aanpassen en de lijn onder de letters willen verwijderen,

dan moeten we de volgende selector en eigenschappen gebruiken:

```
nav { background - color : yellow ; } nav a { color : red ; text - decoration : none ; }
```

[Nieuws](#)

[Over ons](#over-ons)

[Producten](#producten)

[Contact](#contact)

'nav a' verwijst naar alle 'a'-tags die in een 'nav' voorkomen.

Je kunt op allerlei manieren verwijzen naar elementen in een html-document.

Je kunt bijvoorbeeld de stijl aanpassen als je de muis over een link beweegt.

Op onderstaande sites kun je een opsomming van alle selectors en hun mogelijkheden vinden:

- [w3 schools css-selectors](https://www.w3schools.com/cssref/css_selectors.asp)
- [MDN css-selectors](https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_Selectors)

Je kunt op 3 manieren een stylesheet toevoegen:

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
### Pagina's

[Introductie](/dbo/introductie)

[Wat is een database](/dbo/wat-is-een-database)

[Onderdelen van een database](/dbo/onderdelen-van-een-database)

[Hoe werkt een database](/dbo/hoe-werkt-een-database)

[Informatie analyse](/dbo/informatie-analyse)

[Relationeel model](/dbo/relationeel-model)

[Normaliseren](/dbo/normaliseren)

[Bloemenzaak](/dbo/bloemenzaak)

[Reminder](/dbo/reminder)

[DeeBee Train](/dbo/deebee-train)

[Voorbeelden](/dbo/voorbeelden)

[EasyTiger Patio](/dbo/easytiger-patio)

[Introductie](/dbo/introductie)

[Wat is een database](/dbo/wat-is-een-database)

[Onderdelen van een database](/dbo/onderdelen-van-een-database)

[Hoe werkt een database](/dbo/hoe-werkt-een-database)

[Informatie analyse](/dbo/informatie-analyse)

[Relationeel model](/dbo/relationeel-model)

[Normaliseren](/dbo/normaliseren)

[Bloemenzaak](/dbo/bloemenzaak)

[Reminder](/dbo/reminder)

[DeeBee Train](/dbo/deebee-train)

[Voorbeelden](/dbo/voorbeelden)

[EasyTiger Patio](/dbo/easytiger-patio)

# Database ontwerp

## Introductie

### Voor wie is deze cursus bedoeld

Om verder te gaan met databaseontwerp is het belangrijk dat je al gewend

bent met het werken met SQL databases in het algemeen.

Onderstaande zaken heb je al gehad in de cursus database SQL:

- Je kunt eenvoudige queries en selecties maken met LIKE en %
- Je kunt aggregaties maken met GROUP BY en functies als AVG en SUM
- Je kunt gegevens uit meerdere tabellen opvragen met JOINS

### Uitleg over databaseontwerp

### Onderwerpen

- [Introductie](#introductie)
### Pagina's

[Introductie](/dbq/introductie)

[Installeren](/dbq/installeren)

[Postgresql](/dbq/postgresql)

[Eenvoudige queries](/dbq/eenvoudige-queries)

[Gegevens filteren](/dbq/gegevens-filteren)

[CRUD](/dbq/crud)

[Database maken](/dbq/database-maken)

[Aggregatie functies](/dbq/aggregatie-functies)

[Tabellen combineren](/dbq/tabellen-combineren)

[Permissies](/dbq/permissies)

[CSV bestanden importeren](/dbq/csv-bestanden-importeren)

[Introductie](/dbq/introductie)

[Installeren](/dbq/installeren)

[Postgresql](/dbq/postgresql)

[Eenvoudige queries](/dbq/eenvoudige-queries)

[Gegevens filteren](/dbq/gegevens-filteren)

[CRUD](/dbq/crud)

[Database maken](/dbq/database-maken)

[Aggregatie functies](/dbq/aggregatie-functies)

[Tabellen combineren](/dbq/tabellen-combineren)

[Permissies](/dbq/permissies)

[CSV bestanden importeren](/dbq/csv-bestanden-importeren)

# Database queries

## Introductie

### Voor wie is deze cursus bedoeld

Iedereen die meer wil weten over het opslaan van gegevens en het opvragen van gegevens.

Maar ook het sorteren en ordenen van gegevens.

Onderstaande zaken kun je al:

- Je bent handig op de computer, je kunt werken met bestanden en mappen.
- Je hebt nog geen ervaring met programmeren, maar je hebt er ook geen hekel aan.

### Wat heb je nodig

Om te kunnen werken met gegevens in een database heb je een database-server en databases nodig. We beginnen met het installeren van de software die je gaat gebruiken:

- XAMPP
    - Apache (webserver om phpMyAdmin te kunnen draaien)
    - MySQL/MariaDB Server(de database-server)
    - MySQL Client (command-line app om een database-server te beheren)
    - PHP (met phpMyAdmin om een database-server te beheren)
    - Mercury (niet nodig)
    - Tomcat (niet nodig)
- MySQL Workbench
    - Wordt vooral gebruikt om databases te ontwerpen
    - Workflow tool om databases te combineren met een programmeeromgeving

In eerste instantie is alleen XAMPP nodig, later gaan we aan de slag met MySQL Workbench.

### Onderwerpen

- [Introductie](#introductie)
### Pagina's

[Introductie](/examen/introductie)

[Examen 25187](/examen/examen-25187)

[Examen 25604](/examen/examen-25604)

[Casus briefing](/examen/casus-briefing)

[Examen 25998](/examen/examen-25998)

[Loopbaanbegeleiding](/examen/loopbaanbegeleiding)

[Introductie](/examen/introductie)

[Examen 25187](/examen/examen-25187)

[Examen 25604](/examen/examen-25604)

[Casus briefing](/examen/casus-briefing)

[Examen 25998](/examen/examen-25998)

[Loopbaanbegeleiding](/examen/loopbaanbegeleiding)

# Examenvoorbereiding

## Introductie

Hier vind je alle informatie over de examens voor de opleidingen Applicatie- / Mediaontwikkelaar (25187) en Software Developer (25604). Als je examen doet na 2020 heb je te maken met het examen Software Developer (25604). Vraag het na bij docenten als je het niet zeker weet!

### Onderwerpen

- [Introductie](#introductie)
### Pagina's

[Introductie](/examen/introductie)

[Examen 25187](/examen/examen-25187)

[Examen 25604](/examen/examen-25604)

[Casus briefing](/examen/casus-briefing)

[Examen 25998](/examen/examen-25998)

[Loopbaanbegeleiding](/examen/loopbaanbegeleiding)

[Introductie](/examen/introductie)

[Examen 25187](/examen/examen-25187)

[Examen 25604](/examen/examen-25604)

[Casus briefing](/examen/casus-briefing)

[Examen 25998](/examen/examen-25998)

[Loopbaanbegeleiding](/examen/loopbaanbegeleiding)

# Vragen over de opleiding.

### Onderwerpen
### Pagina's

[Introductie](/git/introductie)

[Git en github](/git/git-en-github)

[Git branches](/git/git-branches)

[Conflicten](/git/conflicten)

[Introductie](/git/introductie)

[Git en github](/git/git-en-github)

[Git branches](/git/git-branches)

[Conflicten](/git/conflicten)

# Versiebeheer met Git

## Introductie

### Wat is Git

Git is een uitvinding van Linus Torvalds. Linus is ook de bedenker van het Linux besturingssysteem. Er werken heel veel developers aan Linux, dus Linus heeft zijn handen vol aan het reviewen en testen van code van anderen. Om dit proces te vergemakkelijken heeft hij het Git versiesysteem bedacht. Git is razend populair bij vrijwel alle developers.

### Wat is Github?

Github is een website-versie van Git. De bestanden die je bewaart in Git kun je ook bewaren en beheren op Github.com. Op die manier raak je nooit iets kwijt. Github is een soort Google Drive voor developers.

### Wat is er zo handig aan Git

Git in combinatie met Github geeft je altijd de laatste versie van een applicatie. Het geeft je de mogelijkheid om samen te werken aan applicaties zonder dat je elkaar in de weg zit of dat je elkaars bestanden per ongeluk overschrijft.

### Hoe werkt Git

Git werkt met een repository. Een repository is een soort database waarin je bestanden en alle aanpassingen op die bestanden worden bewaard. Om te kunnen werken met een repository moet je eerst Git installeren en een lege repository aanmaken. [Installeer Git](https://github.com/git-guides/install-git)

Als je Git hebt geïnstalleerd is er een programma dat 'git bash' heet. Git bash is een eenvoudige (maar uitgebreide) app om git te besturen.

Er zijn ook GUI's voor git. Bijv. Git Desktop, Git Kraken etc.

Als je je applicatiebestanden op wilt slaan in een git repository navigeer dan in git bash naar je 'working directory'. Dit is de directory waar al je applicatiebestanden staan.

```
git init
```

Met 'init' initialiseer je een nieuwe git repository.

```
git add . git commit - m 'first commit'
```

Met 'add' voeg je alle bestanden uit de 'working directory' toe aan de 'stage'. Met 'commit' worden de bestanden uit de 'working directory' opgeslagen in de repository. '-m'  geeft nog de mogelijkheid om een message mee te bewaren die iets zegt over de commit. Bijv. 'first commit'.

Om je bestanden toe te voegen aan een repository moet je 2 stappen doen. Je voegt de bestanden toe aan de 'stage', daarmee zet je ze klaar om opgeslagen te worden. Daarna doe je een 'commit' waarmee de bestanden worden opgeslagen in de repository.

Stadia van working directory naar repository met Git

<!-- image -->

Als je 'git init' start vanuit een directory, dan krijg je in die directory een 'verborgen' mapje met de naam '.git'. Een bestandsnaam of map die begint met een punt is verborgen. Je kunt ook verborgen bestanden zien als je de toevoeging '-a' gebruikt bij het commando 'ls' (list directory)

```
| -- working directory | -- . git
```

## Overzicht Git opdrachten

```
// Maak een nieuwe lege repository aan
// in de huidige map git init // Maak een kopie van een bestaande repository
//(bijvoorbeeld vanaf github) git clone gebruiker@host : / path / to / repository // Voeg bestanden toe aan de stage. git add // Voer de veranderingen in de stage door in de repository git commit - m "mijn bericht"
// Bekijk een lijst van repositories waarmee deze repository is gelinkt git remote - v // Voeg een link toe naar een remote repository
// Noem de link 'origin' en gebruik de master branch git remote
add origin gebruiker@host : / path / to / repository
git push origin master // Stuur de wijzigingen in de lokale repo
// naar een remote repository git push origin master // Haal een nieuwe versie op van de server en
// synchroniseer met je lokale repository git pull origin master // Bekijk een overzicht van alle commits git log // Bekijk welke bestanden in de stage staan git status // Als je helemaal gek wordt van de foutmeldingen en conflicten,
// dan kun je altijd opnieuw beginnen met.. rm - rf . / . git
```

`rm -rf ./.git` is erg destructief dus gebruik het 'verstandig'.

- Met rm -rf verwijder je alle bestanden en mappen in een bepaalde map
- Het is geen prullebakje dat je nog kunt herstellen!!
- Je verwijdert alle git-bestanden voor het project in je working-directory.
- De overige bestanden (je code) in je working-directory blijven wel bewaard.

### Onderwerpen

- [Introductie](#introductie)
- [Overzicht Git opdrachten](#overzicht-git-opdrachten)
### Pagina's

[Introductie](/html/introductie)

[Starten met HTML](/html/starten-met-html)

[HTML structuur](/html/html-structuur)

[Veel voorkomende tags](/html/veel-voorkomende-tags)

[Bestanden beheren](/html/bestanden-beheren)

[Eerste website](/html/eerste-website)

[Tabellen](/html/tabellen)

[Afbeeldingen aanpassen](/html/afbeeldingen-aanpassen)

[Formulieren](/html/formulieren)

[Website vanaf schets](/html/website-vanaf-schets)

[Hosting](/html/hosting)

[Tot slot](/html/tot-slot)

[Introductie](/html/introductie)

[Starten met HTML](/html/starten-met-html)

[HTML structuur](/html/html-structuur)

[Veel voorkomende tags](/html/veel-voorkomende-tags)

[Bestanden beheren](/html/bestanden-beheren)

[Eerste website](/html/eerste-website)

[Tabellen](/html/tabellen)

[Afbeeldingen aanpassen](/html/afbeeldingen-aanpassen)

[Formulieren](/html/formulieren)

[Website vanaf schets](/html/website-vanaf-schets)

[Hosting](/html/hosting)

[Tot slot](/html/tot-slot)

# HTML 5

## Introductie

Wat ga je leren in deze cursus

- Je leert de basis-elementen en -attributen van HTML5
- Je leert hoe je het bouwen van een website kan voorbereiden
- Je leert hoe je een website vanaf het ontwerp kunt realiseren met HTML5
- Je leert hoe je een website online kunt zetten, zodat iedereen je site op internet kan bekijken.

Activiteiten

- Je gaat een ontwikkelomgeving inrichten
    - Installatie en configuratie van ontwikkelsoftware
- Je leert hoe je afbeeldingen, video's en teksten moet bewerken voor het web.
    - Installatie en bediening van software om afbeeldingen en video te bewerken
    - Installatie van browsers om te testen
- Je gaat een aantal websites bouwen en online zetten. Van simpel (beetje saai), naar complexer (modern, gaaf en zoals huidige websites er uit moeten zien!)

## Uitleg

Uitleg over de verschillende onderwerpen vind je hier op de website in de vorm van tekst, code-voorbeelden, try-it-yourself voorbeelden op [codepen.io](https://codepen.io/janjaapsiewers) en [video's op youtube](https://www.youtube.com/channel/UCl_OgPCPnnlJoZTRTj5xcxA/featured) .

De presentaties die worden gebruikt tijdens de lessen kun je terugvinden op

[static.edutorial.nl/presentaties](https://static.edutorial.nl/presentaties)

### Onderwerpen

- [Introductie](#introductie)
- [Uitleg](#uitleg)
### Pagina's

[Introductie](/javascript/introductie)

[Javascript Basis](/javascript/javascript-basis)

[Javascript loops en condities](/javascript/javascript-loops-en-condities)

[Javascript arrays](/javascript/javascript-arrays)

[Javascript en DOM](/javascript/javascript-en-dom)

[Javascript en Formulieren](/javascript/javascript-en-formulieren)

[Javascript functies](/javascript/javascript-functies)

[Javascript listeners](/javascript/javascript-listeners)

[Events in javascript](/javascript/events-in-javascript)

[NodeJS, Express en MySQL](/javascript/nodejs-express-en-mysql)

[Introductie](/javascript/introductie)

[Javascript Basis](/javascript/javascript-basis)

[Javascript loops en condities](/javascript/javascript-loops-en-condities)

[Javascript arrays](/javascript/javascript-arrays)

[Javascript en DOM](/javascript/javascript-en-dom)

[Javascript en Formulieren](/javascript/javascript-en-formulieren)

[Javascript functies](/javascript/javascript-functies)

[Javascript listeners](/javascript/javascript-listeners)

[Events in javascript](/javascript/events-in-javascript)

[NodeJS, Express en MySQL](/javascript/nodejs-express-en-mysql)

# Javascript

## Introductie

## Doelgroep

#### Voor wie is deze cursus bedoeld? Als je de volgende vragen met 'ja' kunt beantwoorden dan is deze cursus voor jou!

- Je hebt een computer en je weet hoe je die zo'n beetje kunt bedienen.
- Je hebt specialistische kennis van HTML (je kunt een eenvoudige website bouwen)
- Je heb specialistische kennis van CSS
- Je wil graag leren en begrijpen hoe je een website interactief maakt

## Leerdoelen

- Je leert de basis-principes van het programmeren in Javascript
- Je leert hoe je Javascript kunt toepassen in een browser
- Je leert hoe je Javascript kunt gebruiken om een website interactief te maken

## Activiteiten

- Je gaat een ontwikkelomgeving inrichten
- Je gaat mogelijkheden met javascript onderzoeken en toepassen
- Je gaat javascript toepassen in verschillende web-scenario's

### Onderwerpen

- [Introductie](#introductie)
- [Doelgroep](#doelgroep)
- [Leerdoelen](#leerdoelen)
- [Activiteiten](#activiteiten)
### Pagina's

[Introductie](/php/introductie)

[PHP code maken](/php/php-code-maken)

[PHP variabelen](/php/php-variabelen)

[Condities](/php/condities)

[Tekstbewerkingen](/php/tekstbewerkingen)

[Loops](/php/loops)

[Formulieren](/php/formulieren)

[Sessions](/php/sessions)

[Functions](/php/functions)

[Opdracht Pokerio](/php/opdracht-pokerio)

[Opdracht Casino](/php/opdracht-casino)

[Proeftoetsen](/php/proeftoetsen)

[Toets](/php/toets)

[Hertoets](/php/hertoets)

[Introductie](/php/introductie)

[PHP code maken](/php/php-code-maken)

[PHP variabelen](/php/php-variabelen)

[Condities](/php/condities)

[Tekstbewerkingen](/php/tekstbewerkingen)

[Loops](/php/loops)

[Formulieren](/php/formulieren)

[Sessions](/php/sessions)

[Functions](/php/functions)

[Opdracht Pokerio](/php/opdracht-pokerio)

[Opdracht Casino](/php/opdracht-casino)

[Proeftoetsen](/php/proeftoetsen)

[Toets](/php/toets)

[Hertoets](/php/hertoets)

# Starten met PHP

## Introductie

### Voor wie is deze cursus bestemd?

* Je hebt al ervaring met HTML en CSS

* PHP werkt samen met deze talen, dus zonder kennis van HTML en CSS kun je PHP alleen gebruiken op de commandline.

* Je hebt nog geen ervaring met PHP. Programmeren is nieuw voor je, maar je wilt het graag leren.

* Je weet nog niet precies wat je wilt gaan programmeren. PHP is flexibel dus handig om mee te beginnen.

* Je wilt later misschien in een andere taal programmeren. PHP is heel geschikt om webapplicaties te maken, maar de basis programmeer-technieken kun je in iedere programmeertaal toepassen.

### Voor wie is deze cursus niet bestemd?

- Je hebt een aversie tegen code en programmeren.
- Je hebt al veel programmeerervaring en je wilt aan de slag met OO programming en frameworks. Deze onderwerpen komen in een andere cursus aan de orde. Deze cursus bereidt je daar wel op voor!

### Een ontwikkelomgeving

Om te starten met PHP heb je een ontwikkelomgeving nodig.

De populairste editors voor PHP op dit moment zijn PHPStorm van Jetbrains en Visual Studio Code van Microsoft. Beide editors zijn voor meerdere platforms beschikbaar en ze zijn buitengewoon geschikt om php-applicaties mee te maken.

PHPStorm biedt een educatieve license waarvan studenten gratis gebruik kunnen maken. PHPStorm is helemaal ingericht op het werken met PHP. Na installatie kun je meteen aan de slag. Visual Studio Code is een veelzijdige open source editor die je voor allerlie programmeertalen kunt gebruiken. Om de editor goed tot zijn recht te laten komen met PHP moet je nog wat instellingen en extensies aanpassen. Er staat een goed artikel met tips op

[digitalocean.com](https://www.digitalocean.com/community/tutorials/how-to-set-up-visual-studio-code-for-php-projects)

Hieronder zie je wat je nodig hebt om te beginnen....

### De servers van XAMPP

- 'X' van cross-platform
    - Linux, Mac, Windows
- Apache webserver
- MySQL database server
- PHP interpreter

In onderstaande video kun je zien hoe je XAMPP installeert.

XAMPP wil nog wel eens conflicteren met VMWare. Dit komt omdat ze allebei server willen spelen op dezelfde serverpoort. Dit kun je oplossen door in de preferences van VMWare bij 'Shared VMs'het poortnummer aan te passen van '443' naar '4443'.

Als 'Shared VMs' niet in het lijstje preferences voorkomt, dan moet je waarschijnlijk VMWare updaten. Dit doe je onder het menu 'help'

## Een website op internet

Je kunt je websites ook op internet publiceren. Hiervoor heb je een hostingbedrijf nodig.  Een hosting-bedrijf biedt meestal een aantal pakketten aan. Je hebt een pakket nodig waar je minimaal 1 database en 1 domeinnaam en website krijgt. Het pakket moet naast MySQL (database) ook PHP ondersteunen. Voorbeelden van hosting-bedrijven zijn:

- Antgonist
- Cloud86
- Siteground
- Argeweb (bron: [hostingvergelijker](https://hostingvergelijker.nl/) )

## De built-in webserver van PHP

- PHP heeft een ingebouwde webserver
- Zorg ervoor dat je vanuit iedere map op je systeem `php` kunt opstarten
- Stel je maakt een bestand test.php
- Start de server vanuit de map waar ook test.php

```
php -S localhost:8888
```

- Als je nu naar je browser gaat kun je met de url: http://localhost:8888/test.php je pagina bekijken.
- PS: Dat `8888` kun je ook vervangen voor een ander getal (iets tussen 8000-9000 is gebruikelijk)

### Onderwerpen

- [Introductie](#introductie)
- [Een website op internet](#een-website-op-internet)
- [De built-in webserver van PHP](#de-built-in-webserver-van-php)
### Pagina's

[Introductie](/php2/introductie)

[PHP en MySQL](/php2/php-en-mysql)

[CRUD applicatie](/php2/crud-applicatie)

[Werken met bestanden](/php2/werken-met-bestanden)

[OO Programmeren](/php2/oo-programmeren)

[Access Modifiers](/php2/access-modifiers)

[Inheritance](/php2/inheritance)

[Project Gallery](/php2/project-gallery)

[Interfaces](/php2/interfaces)

[MVC](/php2/mvc)

[Composer](/php2/composer)

[Radiostation Kraeken](/php2/radiostation-kraeken)

[Opdracht top-10 app](/php2/opdracht-top-10-app)

[Introductie](/php2/introductie)

[PHP en MySQL](/php2/php-en-mysql)

[CRUD applicatie](/php2/crud-applicatie)

[Werken met bestanden](/php2/werken-met-bestanden)

[OO Programmeren](/php2/oo-programmeren)

[Access Modifiers](/php2/access-modifiers)

[Inheritance](/php2/inheritance)

[Project Gallery](/php2/project-gallery)

[Interfaces](/php2/interfaces)

[MVC](/php2/mvc)

[Composer](/php2/composer)

[Radiostation Kraeken](/php2/radiostation-kraeken)

[Opdracht top-10 app](/php2/opdracht-top-10-app)

# PHP Object georiënteerd

## Introductie

### Voor wie is deze cursus bestemd?

- Je hebt al ervaring met HTML, CSS en PHP
    - Je hebt de beginnerscursus PHP als gedaan of je kunt de volgende concepten toepassen:
        - Gebruik van variabelen
        - Loops
        - Condities
        - Functies
        - Sessions
- Je kunt werken met een database
    - Je kent de basiselementen waaruit databases bestaan:
        - tabel
        - record
        - veld
    - Je kunt simpele sql-commando's uitvoeren om data te selecteren en te manipuleren (CRUD)
- Je wilt later misschien in een andere taal programmeren. PHP is heel geschikt om webapplicaties te maken, maar de programmeer-technieken in deze cursus kun je in iedere programmeertaal toepassen.

### Voor wie is deze cursus niet bestemd?

- Je hebt een aversie tegen code en programmeren.
- Je wilt je uitsluitend toeleggen op frontend programmeren (HTML, CSS en javascript)
- Je bent al bekend met object georienteerd programmeren en je kunt design patterns toepassen waaronder MVC.

### Ontwikkelomgeving

Bij deze cursus heb je een ontwikkelomgeving geïnstalleerd. Deze bestaat in ieder geval uit een geschikte IDE (integrated development environment):

- Visual Studio Code of PHP Storm of vergelijkbaar

Je hebt de volgende servers/software lokaal geïnstalleerd (bijv. met XAMPP):

- Apache webserver
- PHP module
- MySQL
- phpMyAdmin

### Onderwerpen

- [Introductie](#introductie)
### Pagina's

[Introductie](/python/introductie)

[Python installeren](/python/python-installeren)

[Werkwijze](/python/werkwijze)

[Variabelen](/python/variabelen)

[Berekeningen](/python/berekeningen)

[Tekstfuncties](/python/tekstfuncties)

[Lists](/python/lists)

[Input functions](/python/input-functions)

[Loops en lists](/python/loops-en-lists)

[Condities](/python/condities)

[Werken met tekst](/python/werken-met-tekst)

[Foutafhandeling](/python/foutafhandeling)

[Functions](/python/functions)

[Modules](/python/modules)

[PyPi](/python/pypi)

[Projectopdrachten](/python/projectopdrachten)

[Introductie](/python/introductie)

[Python installeren](/python/python-installeren)

[Werkwijze](/python/werkwijze)

[Variabelen](/python/variabelen)

[Berekeningen](/python/berekeningen)

[Tekstfuncties](/python/tekstfuncties)

[Lists](/python/lists)

[Input functions](/python/input-functions)

[Loops en lists](/python/loops-en-lists)

[Condities](/python/condities)

[Werken met tekst](/python/werken-met-tekst)

[Foutafhandeling](/python/foutafhandeling)

[Functions](/python/functions)

[Modules](/python/modules)

[PyPi](/python/pypi)

[Projectopdrachten](/python/projectopdrachten)

# Python basis

## Introductie

Python is een veelzijdige scripttaal die gebruikt wordt in verschillende disciplines:

- Data analyse.
    - Denk bijvoorbeeld aan het uitpluizen van logfiles om te zien of er security-issues zijn.
    - Het omzetten van databestanden en het visualiseren van data. De gegevens uit een excel bestand combineren met gegevens uit een database-programma
- Processen controleren en beheren zoals je dat ook kan doen met powershell of bash
    - Configureren en beheren van netwerkapparatuur, CI/DI pipelines opzetten (ansible)
- IoT
    - Aansturen en beheren exteren apparatuur en het uitlezen van gegevens van sensoren
- Financiële software
    - Bank of America gebruikt python in hun financiële systemen
- Webdevelopment
    - Django en Flask zijn populaire frameworks om webapplicatie te bouwen
- En nog veel meer......

Volgens [TechRepublic](https://www.techrepublic.com/article/the-best-programming-languages-to-learn-in-2022/) is in 2022 python de belangrijkste programmeertaal om te leren

## Doel van de cursus

- Leren scripten met python
- Leren werken met python als tool om it-processen aan te sturen en te beheren.
- Python leren gebruiken als tool voor data-analyse
- Python leren gebruiken als tool voor IoT-oplossingen

## Voorwaarden om aan deze cursus te beginnen

- Je hebt al ervaring met het werken met besturingssystemen zoals windows, mac of linux. Je kunt mappen en bestanden beheren
- Je kunt werken met office-pakketten. Je weet hoe je bestanden kunt opslaan in verschillende formaten
- Je hebt al gewerkt met command-line tools. Je kunt van directory veranderen en je kunt bestanden kopieren en verplaatsen vanuit de commandline.

## Opdrachten

Om python te leren moet je veel oefenen. Bij ieder onderdeel van deze cursus horen ook opdrachten Deze opdrachten kun je vinden op [github.com](https://github.com/DeltionICT/python_basis_opdrachten) .

De repository op github.com kun je niet aanpassen, maar je kunt wel een fork maken van de repository.

### Onderwerpen

- [Introductie](#introductie)
- [Doel van de cursus](#doel-van-de-cursus)
- [Voorwaarden om aan deze cursus te beginnen](#voorwaarden-om-aan-deze-cursus-te-beginnen)
- [Opdrachten](#opdrachten)
### Pagina's

[Introductie](/dbo/introductie)

[Wat is een database](/dbo/wat-is-een-database)

[Onderdelen van een database](/dbo/onderdelen-van-een-database)

[Hoe werkt een database](/dbo/hoe-werkt-een-database)

[Informatie analyse](/dbo/informatie-analyse)

[Relationeel model](/dbo/relationeel-model)

[Normaliseren](/dbo/normaliseren)

[Bloemenzaak](/dbo/bloemenzaak)

[Reminder](/dbo/reminder)

[DeeBee Train](/dbo/deebee-train)

[Voorbeelden](/dbo/voorbeelden)

[EasyTiger Patio](/dbo/easytiger-patio)

[Introductie](/dbo/introductie)

[Wat is een database](/dbo/wat-is-een-database)

[Onderdelen van een database](/dbo/onderdelen-van-een-database)

[Hoe werkt een database](/dbo/hoe-werkt-een-database)

[Informatie analyse](/dbo/informatie-analyse)

[Relationeel model](/dbo/relationeel-model)

[Normaliseren](/dbo/normaliseren)

[Bloemenzaak](/dbo/bloemenzaak)

[Reminder](/dbo/reminder)

[DeeBee Train](/dbo/deebee-train)

[Voorbeelden](/dbo/voorbeelden)

[EasyTiger Patio](/dbo/easytiger-patio)

# Database ontwerp

## Wat is een database

Een database, gegevensbank of databank is een (meestal digitaal opgeslagen) gegevensverzameling, ingericht met het oog op flexibele raadpleging en gebruik.

Denk bijvoorbeeld aan:

- Je verzameling schooldocumenten op je laptop
- Een verzameling spreadsheets
- Een tekstbestand waarin je al je afspraken bijhoud.
- Het filesysteem van mappen, bestanden en applicaties op je laptop.

### Soorten databases

- Flatfile databases
    - Het beheer van records wordt aan het bestandssysteem overgelaten
    - Geschikt voor kleine teams en beperkte hoeveelheid data
- Distributed databases
    - Bijvoorbeeld blockchain
- NoSQL Databases
    - Laatste jaren sterk in opkomst door o.a. social media
    - Write once, read many
- Relationele Databases
    - Geschikt voor veel taken, veel data en veel gebruikers
    - Het beheer gebeurt door een Relationeel Database Management Systeem (RDBMS).
    - Meestal gaat de communicatie met een relationele database met SQL (structured query language)

### Wat is dan een relationele database

Volgens Oracle.... Een relationele database is een type database dat datapunten opslaat en toegang biedt tot datapunten die met elkaar in relatie staan.

Volgens Wikipedia.... Een relationele database is een database die is opgebouwd volgens een relationeel model.

De gegevens worden opgeslagen in tabellen waarin de rijen de soortgelijke groepen informatie, de records vormen, en de kolommen de informatie die voor elk record moet worden opgeslagen. Verschillende tabellen kunnen met elkaar worden verbonden door een kolom toe te voegen waarin een verwijzing naar een record in een andere tabel wordt opgenomen.

### Onderwerpen

- [Wat is een database](#wat-is-een-database)
### Pagina's

[Introductie](/dbq/introductie)

[Installeren](/dbq/installeren)

[Postgresql](/dbq/postgresql)

[Eenvoudige queries](/dbq/eenvoudige-queries)

[Gegevens filteren](/dbq/gegevens-filteren)

[CRUD](/dbq/crud)

[Database maken](/dbq/database-maken)

[Aggregatie functies](/dbq/aggregatie-functies)

[Tabellen combineren](/dbq/tabellen-combineren)

[Permissies](/dbq/permissies)

[CSV bestanden importeren](/dbq/csv-bestanden-importeren)

[Introductie](/dbq/introductie)

[Installeren](/dbq/installeren)

[Postgresql](/dbq/postgresql)

[Eenvoudige queries](/dbq/eenvoudige-queries)

[Gegevens filteren](/dbq/gegevens-filteren)

[CRUD](/dbq/crud)

[Database maken](/dbq/database-maken)

[Aggregatie functies](/dbq/aggregatie-functies)

[Tabellen combineren](/dbq/tabellen-combineren)

[Permissies](/dbq/permissies)

[CSV bestanden importeren](/dbq/csv-bestanden-importeren)

# Database queries

## Installeren

## Installatie

Een database bevat gegevens die voor een langere periode bewaard dienen te worden. Je kunt gegevens toevoegen, opvragen, wijzigen en/of verwijderen. SQL (Structured Query Language) is een taal waarmee je een database opdrachten kunt geven.

Om een database te kunnen gebruiken heb je een databasemanagementsysteem (DBMS) nodig. Dat is software waarmee een of meer databases gedefinieerd en onderhouden kunnen worden. Voorbeelden van DBMS-en zijn IBM DB2, Oracle en MySQL. Een computer waarop zo'n DBMS draait, wordt een databaseserver genoemd.

## Installatie MariaDB

In deze cursus gebruiken we het DBMS MariaDB. Dat is databasesoftware die op bijna elke computer kan draaien en gratis en legaal gedownload kan worden. Omdat je voor de cursus PHP gebruik gaat maken van een zogenaamde AMP-stack (een stuk software waarin Apache, MySQL of MariaDB en PHP gebundeld zitten) kun je voor deze SQL cursus het beste die AMP-stack al installeren.

In de uitleg bij deze cursus gaan we er van uit dat je de

[XAMPP](https://www.apachefriends.org/download.html) stack hebt geïnstalleerd.

In het control-panel van XAMPP kun je de MySQL of MariaDB server starten.

Vanuit hetzelfde control-panel kun je ook een terminal starten met de knop 'shell'

In deze 'shell' kun je nu een verbinding opzetten met de MariaDB databaseserver

```
# mysql -u root Welcome to the MariaDB monitor . Commands end with ; or \g . Your MariaDB connection id is 112 Server version: 10.4 .21 - MariaDB - log mariadb . org binary distribution

Copyright ( c ) 2000 , 2018 , Oracle , MariaDB Corporation Ab and others .
Type 'help;' or '\h' for help . Type '\c' to clear the current input statement . MariaDB [ ( none ) ] >
```

## Cursus bestanden

Tijdens de cursus maken we gebruik van een database met de naam `school` Je kunt de database hier downloaden.... [School database](https://static.edutorial.nl/dbq/school.sql) Als je op bovenstaande link klikt, wordt het bestand 'school.sql' in je downloadmap geplaatst.

Ga naar de 'shell' waarin de MariaDB client draait en toets het volgende commando in...

```
MariaDB > source C:\Users\ < jouw accountnaam > \Downloads\
school . sql
```

Als alles goed is gegaan heb je nu een database geïnstalleerd! Je kunt dit controleren met:

```
MariaDB [ ( none ) ] > use school ;
Database changed
MariaDB [ school ] > show tables ;
+ ------------------+
| Tables_in_school |
+ ------------------+
| c_regel |
| cursist |
| cursus |
| docent |
+ ------------------+
4 rows in set ( 0.010 sec )
```

Zoals je ziet heb je nu een database met 4 tabellen!

#### Recap

Je hebt een databaseserver geïnstalleerd door XAMPP te installeren. In XAMPP zitten verschillende servers en 1 daarvan is de MariaDB databaseserver. Je het een database geïnstalleerd. Het bestand school.sql bevat een sql-script dat een database aanmaakt in je database-server. Je hebt hebt een overzicht gezien van de tabellen in de database school. Met de opdrachten 'use school' en 'show tables' heb je de tabellen opgevraagd in de database school.

## Hulp, hij doet het niet meer!

Het kan zijn dat MySQL niet meer werkt, doordat 1 van de tabellen beschadigd raakt. Dit kan komen doordat je laptop in sluimerstand gaat.

Hieronder het stappenplan om je installatie weer aan de praat te krijgen:

- **Stap 1** :
    - Verwijder in C:\xampp\mysql\data\aria\_log.00000001 en aria\_log\_control
- **Stap 2** :
    - In de xampp control panel klik op [Config] en dan [my.ini] op de mysql regel.
    - Voeg onder [mysqld] de regel toe: `skip-grant-tables`
- **Stap 3** :
    - restart nu Mysql ( [Start] in xampp control panel).
- **stap 4** :
    - voer op de commandline (CMD.exe) uit:
    - mysqlcheck -u root -p --auto-repair --check --all-databases
- **Stap 5** :
    - Verwijder weer de `skip-grant-tables` regel uit stap 2
- **Stap 6** :
    - restart nu opnieuw op Mysql ( [Start] in xampp control panel).

### Onderwerpen

- [Installeren](#installeren)
- [Installatie](#installatie)
- [Installatie MariaDB](#installatie-mariadb)
- [Cursus bestanden](#cursus-bestanden)
- [Hulp, hij doet het niet meer!](#hulp%2C-hij-doet-het-niet-meer!)
### Pagina's

[Introductie](/dbq/introductie)

[Installeren](/dbq/installeren)

[Postgresql](/dbq/postgresql)

[Eenvoudige queries](/dbq/eenvoudige-queries)

[Gegevens filteren](/dbq/gegevens-filteren)

[CRUD](/dbq/crud)

[Database maken](/dbq/database-maken)

[Aggregatie functies](/dbq/aggregatie-functies)

[Tabellen combineren](/dbq/tabellen-combineren)

[Permissies](/dbq/permissies)

[CSV bestanden importeren](/dbq/csv-bestanden-importeren)

[Introductie](/dbq/introductie)

[Installeren](/dbq/installeren)

[Postgresql](/dbq/postgresql)

[Eenvoudige queries](/dbq/eenvoudige-queries)

[Gegevens filteren](/dbq/gegevens-filteren)

[CRUD](/dbq/crud)

[Database maken](/dbq/database-maken)

[Aggregatie functies](/dbq/aggregatie-functies)

[Tabellen combineren](/dbq/tabellen-combineren)

[Permissies](/dbq/permissies)

[CSV bestanden importeren](/dbq/csv-bestanden-importeren)

# Database queries

## Postgresql

## Voorwoord

Een andere populaire database, die veel gebruikt wordt in combinatie met bijv. Python is Postgresql. Postgresql is o.a. populair als het gaat om het bouwen van ai-systemen. Postgresql kent een aantal extra data-typen waardoor het werken met LLM's en JSON makkelijker gaat. Postgresql is een gratis open-source toepassing.

## Installatie

- Je kunt Postgresql installeren via de website (https://www.postgresql.org/).
- Macgebruikers kunnen het beste gebruik maken van `homebrew` . Let op dat je de laatste versie installeert!
- Pas indien nodig de `PATH` variabele aan, zodat je systeem de server- en clientapplicaties overal op je computer kan vinden.
    - Bij windows gaat dat bij `omgevingsvariabelen` of in het engels `environment variables`
    - Op de mac kun je `psql` starten vanuit `Terminal` . Als dat niet lukt dan pas je het bestand `~/.zprofile` aan.

## Client applicatie

Postgresql is net als MySQL en MariaDB een client-server applicatie. Je gebruikt de client-applicatie om commando's naar de server te sturen. Hieronder zie je hoe je voor de eerste keer kunt inloggen (standaard naam is postgres zonder wachtwoord)

```
psql postgres
```

## Nieuwe superuser

- Maak een nieuwe superuser aan die je gebruikt voor development-doeleinden

```
CREATE ROLE mijngebruiker WITH LOGIN PASSWORD 'mijnwachtwoord' SUPERUSER ;
CREATE DATABASE mijngebruiker ;
```

## Cursus bestanden

- Je kunt de database `school` hier downloaden.... [School database](https://static.edutorial.nl/dbq/school_pg.sql) Als je op bovenstaande link klikt, wordt het bestand 'school\_pg.sql' in je downloadmap geplaatst.
- Start psql en maak eerst een database aan:

```
create database school ;
```

- Je kunt checken of door een listing van alle databases op te vragen met `\l` :
- Laad het sql bestand om de tabellen en gegevens te importeren.

```
psql postgres -f C: \ school_pg.sql
```

## Cheatsheet Postgresql

| Option      | Example                                      | Description                    |
|-------------|----------------------------------------------|--------------------------------|
| [-d]        | psql -d mydb                                 | Connecting to database         |
| -U          | psql -U john mydb                            | Connecting as a specific user  |
| -h -p       | psql -h localhost -p 5432 mydb               | Connecting to a host/port      |
| -U -h -p -d | psql -U admin -h 192.168.1.5 -p 2506 -d mydb | Connect remote PostgreSQL      |
| -W          | psql -W mydb                                 | Force password                 |
| -c          | psql -c '\c postgres' -c '\dt'               | Execute a SQL query or command |
| -H          | psql -c "\l+" -H postgres > database.html    | Generate HTML report           |
| -l          | psql -l                                      | List all databases             |
| -f          | psql mydb -f file.sql                        | Execute commands from a file   |
| -V          | psql -V                                      | Print the psql version         |

### Onderwerpen

- [Postgresql](#postgresql)
- [Voorwoord](#voorwoord)
- [Installatie](#installatie)
- [Client applicatie](#client-applicatie)
- [Nieuwe superuser](#nieuwe-superuser)
- [Cursus bestanden](#cursus-bestanden)
- [Cheatsheet Postgresql](#cheatsheet-postgresql)
### Pagina's

[Introductie](/examen/introductie)

[Examen 25187](/examen/examen-25187)

[Examen 25604](/examen/examen-25604)

[Casus briefing](/examen/casus-briefing)

[Examen 25998](/examen/examen-25998)

[Loopbaanbegeleiding](/examen/loopbaanbegeleiding)

[Introductie](/examen/introductie)

[Examen 25187](/examen/examen-25187)

[Examen 25604](/examen/examen-25604)

[Casus briefing](/examen/casus-briefing)

[Examen 25998](/examen/examen-25998)

[Loopbaanbegeleiding](/examen/loopbaanbegeleiding)

# Examenvoorbereiding

## Examen 25187 Applicatie- / Mediaontwikkelaar

## Vooraf aan het examen

Je krijgt een zgn. kandidaatset. Hierin staat beschreven in welke vorm het examen wordt uitgevoerd, wat je rol is en hoe je wordt beoordeeld.

Je krijgt ook al een tipje van de sluier over het onderwerp. Gebruik deze info om je voor te bereiden. Ga alvast op zoek naar vergelijkbare apps/bedrijven etc.

***S-BB***

- [Kwalificatiedossier crebo 25187](https://kwalificatie-mijn.s-bb.nl/kwalificatie/applicatie-en-mediaontwikkelaar/cmVzdWx0YWF0VHlwZT01O2Rvc3NpZXJJZD0yODgzO2t3YWxpZmljYXRpZUlkPTEwMDgyMTI=)

## Kerntaak 1

### Levert een bijdrage aan het ontwikkeltraject

### Start van het examen

Als totale groep examenkandidaten worden jullie gebriefd.

Tijdens de briefing kun je vragen stellen (bereid die vragen voor!).

### Situatie

Kerntaak 1 voer je alleen uit!

Je maakt gebruik van je laptop

zonder internet-toegang.

**Werkprocessen**

- Stelt de opdracht vast
- Levert een bijdrage aan het projectplan
- Levert een bijdrage aan het ontwerp
- Bereidt de realisatie voor

**Stelt de opdracht vast**

- Briefing
- Programma van Eisen / Productvision
    - Oorspronkelijke situatie
    - Probleemstelling (doel wat je wilt bereiken)
    - Gewenste situatie (wat is het resultaat)
    - Doelgroep (wie zijn de gebruikers van de applicatie)
    - Vormgeving
    - Informatie (welke informatie wordt weergegeven)

**Levert een bijdrage aan het projectplan**

- Plan van aanpak
    - Inleiding (Verwijs naar het resultaat in het PvE)
    - Doelstellingen (Zie probleemstelling PvE)
    - Betrokkenen (Wie zit er in je projectgroep en wie is er betrokken vanuit de opdrachtgever)
    - Takenlijst (Welke scrumonderdelen worden gedaan, hoeveel sprints en hoelang duren die)
    - Planning (Zet de scrumonderdelen in een planning, je hebt 60 uur de tijd voor de realisatie)
        - Wat, wanneer en wie zijn er bij betrokken.
    - Risico's
    - Projectgrenzen (Wat gaan jullie vooral **niet** doen)

**Levert een bijdrage aan het ontwerp**

- Functioneel ontwerp
    - Backlog, voorzien van alle user stories
    - Wireframes
    - Activiteitendiagrammen (UML)
- Technisch ontwerp
    - ERD

**Ontwikkelomgeving**

- Beschrijf welke hard- en software je gebruikt om je werkzaamheden uit te kunnen voeren.

## Kerntaak 2

***Realiseert en test onderdelen van een product***

#### Werkprocessen

- Realiseert (onderdelen van) een product
- Test onderdelen van een product

#### Activiteiten

- Werken met een scrumtool (Azure DevOps, Github projects, Trello etc.)
- Scrum cyclus
    - Sprint planning
        - Maken sprint backlog
        - Daily scrums
        - Testen
    - Sprint review
    - Sprint retrospective

Uitleg verschillende onderdelen scrum:

- Opstellen product backlog
    - User stories (uit ontwerp) vertalen naar taken.
- Sprint planning
    - Samen met product-owner bepalen welke doelen behaald kunnen worden
    - Op basis van product backlog, items toevoegen aan het sprint backlog
    - Inschatten wat gedaan kan worden en door wie (scrum poker)
- Daily scrums
    - Wat heb ik gisteren gedaan
    - Wat ga ik vandaag doen
    - Welke obstakels ga ik tegenkomen?
- Testen
    - Testplan maken per sprint
    - Test uitvoeren en een testlog bijhouden.
- Sprint review
    - [klassendiagram](https://francescolelli.info/generic/developing-uml-diagrams/)
- Sprint retrospective
    - Wat ging goed (product en proces)
    - Wat kan beter (product en proces)

#### Testplan

| Onderdeel   | User Story                                    |
|-------------|-----------------------------------------------|
| Reservering | Als gebruiker kan ik een reservering plaatsen |

#### Testlog

| Onderdeel   | Datum      | Tester   |   Prioriteit | Verbeteractie                                    | Datum      | Afgehandeld door   |
|-------------|------------|----------|--------------|--------------------------------------------------|------------|--------------------|
| Reservering | 12-12-2021 | Piet     |            2 | Voorkomen dat je in het verleden kunt reserveren | 13-12-2021 | Willem             |

## Kerntaak 3

#### Acceptatietest

Tijdens de acceptatietest wordt de applicatie door de gebruiker (of opdrachtgever) getest.

De ontwikkelaar maakt een acceptatietest voor de gebruiker zodat die zelfstandig de applicatie kan testen.

### Opstellen acceptatietest

- Functionaliteit
    - Bijv. bestellen of registreren. Korte beschrijving van de functionaliteit
- Actie
    - Beschrijving van hetgeen de gebruiker moet doen om de functionaliteit te testen
    - Bijv. vul gegevens in op het registratieformulier en druk op 'verstuur'-knop.
- Scenario
    - De situatie en handelingen die gedaan moeten zijn voordat de functionaliteit getest kan worden.
    - Bijv. de gebruiker moet ingelogd zijn voordat het uitloggen getest kan worden.
- Verwachte resultaat
    - Bijv. de gebruiker ziet zijn naam boven in de menubalk na het inloggen.
- Werkelijk resultaat
    - Dit kun je pas invullen als er daadwerkelijk is getest!
    - Bijv. de gebruiker logt in met de juiste inloggegevens, maar hij ziet een wit scherm!
- Aanpassingen
    - Als het werkelijk resultaat afwijkt van het verwachte resultaat gaat er dus iets mis!
    - Geef aan wat er aangepast moet worden om toch het verwachte resultaat te krijgen.
    - Bijv. de functionaliteit van het inloggen moet gecontroleerd en aangepast worden.
- Geef aan wat de prioriteit is van het gesignaleerde probleem en voeg je naam toe, zodat men kan zien wie de acceptatietest heeft begeleid.

## Uitvoeren acceptatietest

- Geef de gebruiker muis en toetsenbord en leg aan de hand van de acceptatietest uit welke handelingen hij uit moet voeren om de functionaliteit te testen.
- Noteer opmerkingen van de gebruiker die relevant zijn voor de applicatie. Het kan gaan om fouten en bugs, maar ook om wensen of interpretatieverschillen of gebruiksvriendelijkheid.
- Noteer ook opmerkingen die gaan over het proces en de totstandkoming van de applicatie. Deze opmerkingen kun je later gebruiken bij het schrijven van de evaluatie.
- Geef de aanpassingen een prioriteit (fouten en bugs moeten natuurlijk opgelost worden, maar wensen moeten wel in overeenstemming zijn met het functioneel ontwerp).

## Opleveren applicatie

- Demonstreren functionaliteit
- Technische uitleg met behulp van [klassendiagram](https://francescolelli.info/generic/developing-uml-diagrams/)

## Evaluatie

- Gebruik de STAR methodiek om de applicatie en de totstandkoming van de applicatie te evalueren
    - Beschrijf de Situatie
    - Wat was jouw Taak
    - Wat heb je gedaan (Actie)
    - Hoe kijk je daar op terug. Wat ging goed en wat had beter gekund (Reflectie)

### Onderwerpen

- [Examen 25187 Applicatie- / Mediaontwikkelaar](#examen-25187-applicatie--%2F-mediaontwikkelaar)
- [Vooraf aan het examen](#vooraf-aan-het-examen)
- [Kerntaak 1](#kerntaak-1)
- [Kerntaak 2](#kerntaak-2)
- [Kerntaak 3](#kerntaak-3)
- [Uitvoeren acceptatietest](#uitvoeren-acceptatietest)
- [Opleveren applicatie](#opleveren-applicatie)
- [Evaluatie](#evaluatie)
### Pagina's

[Introductie](/git/introductie)

[Git en github](/git/git-en-github)

[Git branches](/git/git-branches)

[Conflicten](/git/conflicten)

[Introductie](/git/introductie)

[Git en github](/git/git-en-github)

[Git branches](/git/git-branches)

[Conflicten](/git/conflicten)

# Versiebeheer met Git

## Git en github

### Samenwerken met github

Als je met meerdere mensen aan een project werkt, dan is het de kunst om allemaal met de laatste versie te werken zonder dat je elkaars werk overschrijft. Hiervoor moet je afspraken maken. Je moet natuurlijk niet tegelijkertijd dezelfde bestanden gaan bewerken. Git kan helpen om ervoor te zorgen dat je altijd de laatste versie hebt.

### Bestanden synchroniseren

Je kunt een repository opzetten op github.com. Deze repository kun je delen met anderen, zodat je met je team gebruik kunt maken van dezelfde bestanden.

### Communicatie met github.com

Er zijn verschillende manieren waarop je kunt communiceren met Github, maar de meest veilige, handige en meestgebruikte manier is op basis van SSH. SSH is een protocol waarbij de authenticatie niet op basis een naam- en wachtwoord combinatie wordt afgehandeld, maar met 2 sleutels. Een publieke en een privé-sleutel. De publieke sleutel is afgeleid van de privé-sleutel. Door de publieke sleutel aan github.com te geven, kun je op basis van je privé-sleutel toegang krijgen tot je repositories op github.com.

Om de communicatie op touw te zetten moet je de volgende stappen doen:

- SSH keys genereren op je lokale computer
- Je public key delen met Github.com
- Als je meerdere sleutelparen hebt, dan start je de ssh-agent op om aan te geven met welke sleutel je authenticeerd. Als je maar 1 sleutelpaar hebt, dan is deze stap niet nodig.

Uitleg hoe je ssh-keys maakt en gebruikt lees je hier:

- [Documentatie op github.com](https://docs.github.com/en/authentication/connecting-to-github-with-ssh/generating-a-new-ssh-key-and-adding-it-to-the-ssh-agent)

## Starten met een lokale repository

Je kunt op 2 manieren je bestanden synchroniseren met github.

- Je hebt al een working directory met bestanden en een lokale repository.
    - Je wil dan een remote repository opzetten op github.com
    - Je lokale bestanden synchroniseren op github.com
- Je hebt nog geen bestanden lokaal staan en je wilt een bestaande repository op github.com lokaal gebruiken
    - Je wil dan een remote repository clonen naar je laptop of pc

## Lokale bestanden synchroniseren met github.com

Op je eigen computer navigeer je naar de (project)directory met bestanden. Dit wordt je working-directory genoemd. Als je met een editor werkt en/of een framework gebruikt, dan wil je waarschijnlijk niet alle bestanden opslaan in een repository.

Om dit te voorkomen neem je de mappen en bestanden die je niet wil opslaan op in een bestand met de naam .gitignore.

Stel je werkt aan een laravel project en je maakt gebruik van Jetbrains' PHPStorm, dan neem je de volgende mappen en bestanden op in .gitignore

```
# Als je op een mac werkt kom je metadata tegen in de vorm van .DS_Store files.
. DS_Store # PHPStorm bewaart project-informatie in de map .idea
. idea /
# Laravel gebruikt allerlei externe libraries die worden binnengehaald met composer vendor /
# Front-ends frameworks zoals Vue en React gebruken npm packages node_modules /
# wachtwoorden en sleutels heb je liever ook niet op github.com
. env
```

Bovenstaand is een voorbeeld. De inhoud van een .gitignore-bestand verschilt per project dus je moet zelf goed kijken hoe jouw situatie is. Je kunt op google veel discussies en voorbeelden vinden.

- [.gitignore voorbeelden](https://github.com/github/gitignore)
- [nog meer .gitignore voorbeelden](https://www.toptal.com/developers/gitignore)

Nadat je een .gitignore bestand hebt toegevoegd aan  je working-directory voer je de volgende commando's uit.

```
git init
git add . git commit - m "first commit"
```

- Met git init initialiseer je een nieuwe repository in je working-directory
- Met "git add ." voeg je alle bestanden uit je working-directory toe aan de stage van je repository
- Met git commit maak je een nieuwe versie aan met de bestanden in de stage.
- Ga naar github.com en maak een nieuwe lege repository. Belangrijk: Voeg nog geen bestanden toe aan de repository. Geen readme of gitignore!!
- Als je al lokaal een repository hebt gemaakt, dan kopieer je de url naar de repo op github.com en gebruik je 'git remote add' om de github repo te koppelen met je lokale repository.

```
git remote add origin git@github . com : jouw - account - naam / je - repository . git
```

De naam van je remote repository is 'origin' en je bewaart je werk in de 'master' of 'main'-branch, afhankelijk van je standaard git-instellingen. Gebruik 'git status' om te zien in welke branch je aan het werk bent.

Met het volgende commando synchroniseer je de lokale repository met de remote repository op github.com door de je lokale bestanden op github.com te zetten.

```
git push origin master
```

Als alles goed is gegaan, zie je nu je bestanden op github.com!

### Starten met een repository op github.com

Stel dat je nu je lokale repository op je laptop hebt staan en op github.com, maar je wilt verder werken aan je project op een desktop computer. Je wil dan een kopie van github.com op je desktop computer zetten.

Ga naar github.com en kopieer de (ssh) link van je github-repository.

Op je desktop computer ga je naar de directory waar je de repository wilt uitchecken, vervolgens haal je de repository op van github.com....

```
git clone git@github . com : account - naam / je - repository . git
```

### Workflow

Stel je zit nog achter je desktop computer en je verandert een aantal bestanden. Voordat je de computer uitzet doe je weer.....

```
git add . git commit 'aanpassing aan login-scherm' git push origin master
```

Je veranderingen zijn opgeslagen en je bent weer in sync op github.com

Als je weer verder  wil werken op je laptop, dan start je weer met...

```
git pull origin master
```

en je bent weer in sync!

### Onderwerpen

- [Git en github](#git-en-github)
- [Starten met een lokale repository](#starten-met-een-lokale-repository)
- [Lokale bestanden synchroniseren met github.com](#lokale-bestanden-synchroniseren-met-github.com)
### Pagina's

[Introductie](/html/introductie)

[Starten met HTML](/html/starten-met-html)

[HTML structuur](/html/html-structuur)

[Veel voorkomende tags](/html/veel-voorkomende-tags)

[Bestanden beheren](/html/bestanden-beheren)

[Eerste website](/html/eerste-website)

[Tabellen](/html/tabellen)

[Afbeeldingen aanpassen](/html/afbeeldingen-aanpassen)

[Formulieren](/html/formulieren)

[Website vanaf schets](/html/website-vanaf-schets)

[Hosting](/html/hosting)

[Tot slot](/html/tot-slot)

[Introductie](/html/introductie)

[Starten met HTML](/html/starten-met-html)

[HTML structuur](/html/html-structuur)

[Veel voorkomende tags](/html/veel-voorkomende-tags)

[Bestanden beheren](/html/bestanden-beheren)

[Eerste website](/html/eerste-website)

[Tabellen](/html/tabellen)

[Afbeeldingen aanpassen](/html/afbeeldingen-aanpassen)

[Formulieren](/html/formulieren)

[Website vanaf schets](/html/website-vanaf-schets)

[Hosting](/html/hosting)

[Tot slot](/html/tot-slot)

# HTML 5

## Starten met HTML

### Opbouw van een HTML-document

Deze onderwerpen komen aan de orde:

- Waar is HTML voor en wat kun je er mee
- Hoe maak je HTML
- Hoe bekijk je HTML
- Het world wide web consortium (W3C)
- De opbouw van een HTML pagina
    - De header
    - body

## Waar is HTML voor en wat kun je er mee

HTML is een pagina-beschrijvingstaal. Je browser kan op basis van de HTML-code bepalen hoe een pagina moet worden weergegeven.

HTML beschrijft de elementen waarmee een pagina is opgebouwd. Met HTML maak je de structuur van een webpagina.

## Hoe maak je HTML

HTML is gewoon tekst. Je kunt HTML maken met een tekst-editor. Een tekst-editor is geen word-processor!

Met Microsoft Word kun je geen HTML pagina's maken. Een Word document (.doc) is geen tekst document (.txt).

Een HTML document is een tekstdocument, maar dan met de extensie '.htm' of '.html'.

#### Opdracht

- Gebruik onderstaande code. Hier zie je de basis-code van een HTML-pagina
- Plak de code in een nieuw tekstdocument in je HTML editor en bewaar het in een nieuwe map.
- Controleer of je de pagina kunt openen in een browser zoals bijvoorbeeld Safari, Google Chrome, Edge of Firefox.

```
<! DOCTYPE html >
< html > < head > < title > Titel van de pagina </ title > </ head > < body > < h1 > >Dit is een heading </ h1 > < p > Dit is een paragraaf </ p > </ body >
</ html >
```

### Tip:

Gebruik in mappen en namen van HTML-documenten geen hoofdletters, spaties of andere vreemde tekens.

Zo zorg je ervoor dat je bestanden op andere platforms (zoals Linux of Mac OS) ook goed werken!

In onderstaande video worden alle stappen die je moet doen nog eens voorgedaan.

### Onderwerpen

- [Starten met HTML](#starten-met-html)
- [Waar is HTML voor en wat kun je er mee](#waar-is-html-voor-en-wat-kun-je-er-mee)
- [Hoe maak je HTML](#hoe-maak-je-html)
### Pagina's

[Introductie](/javascript/introductie)

[Javascript Basis](/javascript/javascript-basis)

[Javascript loops en condities](/javascript/javascript-loops-en-condities)

[Javascript arrays](/javascript/javascript-arrays)

[Javascript en DOM](/javascript/javascript-en-dom)

[Javascript en Formulieren](/javascript/javascript-en-formulieren)

[Javascript functies](/javascript/javascript-functies)

[Javascript listeners](/javascript/javascript-listeners)

[Events in javascript](/javascript/events-in-javascript)

[NodeJS, Express en MySQL](/javascript/nodejs-express-en-mysql)

[Introductie](/javascript/introductie)

[Javascript Basis](/javascript/javascript-basis)

[Javascript loops en condities](/javascript/javascript-loops-en-condities)

[Javascript arrays](/javascript/javascript-arrays)

[Javascript en DOM](/javascript/javascript-en-dom)

[Javascript en Formulieren](/javascript/javascript-en-formulieren)

[Javascript functies](/javascript/javascript-functies)

[Javascript listeners](/javascript/javascript-listeners)

[Events in javascript](/javascript/events-in-javascript)

[NodeJS, Express en MySQL](/javascript/nodejs-express-en-mysql)

# Javascript

## Javascript Basis

Javascript is een van de belangrijkste programmeertalen van het web. Een webpagina bestaat meestal uit:

- HTML - de structuur van de pagina
- CSS - de vormgeving van de pagina
- JS - het gedrag van de pagina en de elementen op de pagina

## Termen

ECMAScript is een standaard. Browsers volgen deze standaard zo dat ze allemaal op dezelfde manier Javascript interpreteren. Zo werkt javascript in iedere browser hetzelfde!

- Node.js
- Javascript vind zijn oorsprong in de browser, maar de motor die javascript interpreteert is tegenwoordig ook buiten de browser te gebruiken. Bijvoorbeeld als server bij node.js.

## Frameworks

#### React,Vue, Angular en jQuery.

Dit zijn frameworks die zijn gebaseerd op javascript. Een framework is een verzameling van functies en objecten waarmee je snel en consequent functionaliteit aan een applicatie toe kunt voegen.

## Hello World met javascript

```
<! DOCTYPE html >
< html > < head > < title > Beginnen met Javascript </ title > </ head > < body > < h1 > Een pagina met een inline Javascript! </ h1 > < script > console . log ( 'Hello World' ) ; </ script > </ body >
</ html >
```

In bovenstaand voorbeeld is de javascript-code opgenomen in script-tags. Je kunt javascript ook opnemen in een extern bestand. Je maakt vervolgens een verwijzing naar het bestand in een script-tag.

```
< script src = " mijnscript.js " > </ script >
```

## Variabelen

Hieronder zie je hoe je een variabele maakt met javascript:

```
let y = 3 ; console . log ( 'dit is y: ' + y ) ; //Output: 3.
```

Er is ook nog de mogelijkheid is om een variabele met 'const' te maken. Dit wordt een constante genoemd. Een constante is in principe 'immutable' (je kunt hem maken, maar niet meer aanpassen.)

```
let y = 3 ; y = 5 ;
const x = 12 ; x = 13 ; console . log ( 'dit is y: ' + y ) ; console . log ( 'dit is x: ' + x ) ; //Output: Uncaught TypeError: invalid assingment to const 'x'
```

## Output van javascript

Zoals je hebt gezien kun je de output van een javascript weergeven in de console. Dit doe je meestal tijdens het ontwikkelen om te controleren of je applicatie goed werkt. Je kunt de output van javascript ook weer laten geven in HTML elementen.

Je hebt dan een referentie naar een HTML-element nodig en de javascript output die je weer wilt geven.

```
<! DOCTYPE html >
< html > < head > < title > Beginnen met Javascript </ title > </ head > < body > < div id = " output " > Hier komt de output van het javascript </ div > < script > document . getElementById ( "output" ) . innerHTML = "Hello World" ; </ script > </ body >
</ html >
```

Met 'getElementById' verwijs je naar een element waarvan het 'id' gelijk is aan 'output'. In dit geval is dat de div-tag. innerHTML verwijst naar de content...

```
< div id = "output" > hier is de content ! < / div >
```

De tekst 'Hello World' wordt dus in de div-tag geplaatst!.

## Typen Variabelen

Net als in andere programmeertalen heeft javascript verschillende typen variabelen. Je hoeft bij het declareren van een variabele niet zelf aan te geven wat het type is. Javascript zoekt dat voor je uit!

- string (is een tekst die je maakt door de karakters binnen aanhalingstekens te zetten).
- number (gehele getallen en gebroken getallen, javascript kent geen int of double).
- boolean (true of false)
- array (meerdere elementen)
- object ()

```
const i = "Dit is een string" ;
const f = 5 ; // Dit is een number
const y = 6.7 // Dit is ook een number
const z = true // Boolean
const person = { firstName : "John" , lastName : "Doe" , age : 50 , eyeColor : "blue" } // Object console . log ( person . firstName ) ; //firstname van person wordt weergegeven in de console.
const a = [ "truus" , "paard" , 2 , persons ] // array met verschillende type elementen
```

Je kunt variabelen testen met:

```
console . log ( typeof ( i ) ) ; //Geeft string weer in de console console . log ( typeof ( f ) ) ; //Geeft number weer in de console console . log ( typeof ( person ) ) ; //Geeft object weer in de console
```

### Onderwerpen

- [Javascript Basis](#javascript-basis)
- [Termen](#termen)
- [Frameworks](#frameworks)
- [Hello World met javascript](#hello-world-met-javascript)
- [Variabelen](#variabelen)
- [Output van javascript](#output-van-javascript)
- [Typen Variabelen](#typen-variabelen)
### Pagina's

[Introductie](/javascript/introductie)

[Javascript Basis](/javascript/javascript-basis)

[Javascript loops en condities](/javascript/javascript-loops-en-condities)

[Javascript arrays](/javascript/javascript-arrays)

[Javascript en DOM](/javascript/javascript-en-dom)

[Javascript en Formulieren](/javascript/javascript-en-formulieren)

[Javascript functies](/javascript/javascript-functies)

[Javascript listeners](/javascript/javascript-listeners)

[Events in javascript](/javascript/events-in-javascript)

[NodeJS, Express en MySQL](/javascript/nodejs-express-en-mysql)

[Introductie](/javascript/introductie)

[Javascript Basis](/javascript/javascript-basis)

[Javascript loops en condities](/javascript/javascript-loops-en-condities)

[Javascript arrays](/javascript/javascript-arrays)

[Javascript en DOM](/javascript/javascript-en-dom)

[Javascript en Formulieren](/javascript/javascript-en-formulieren)

[Javascript functies](/javascript/javascript-functies)

[Javascript listeners](/javascript/javascript-listeners)

[Events in javascript](/javascript/events-in-javascript)

[NodeJS, Express en MySQL](/javascript/nodejs-express-en-mysql)

# Javascript

## Javascript loops en condities

### Leerdoelen

- Je weet wat een loop is en wat je er mee kunt doen.
- Je kunt zelf loops maken en stukken code herhaaldelijk laten uitvoeren
- Je kunt op basis van een conditie code laten uitvoeren

### Wat is een loop

Een loop in javascript is vergelijkbaar met loops in andere programmeertalen. Je kunt een bewerking herhalen door gebruik te maken van een for-loop. Hieronder zie je de code om de tafel van 5 weer te geven in de console.

```
for ( let i = 1 ; i <= 10 ; i ++ ) { //deze code wordt 5 keer herhaald console . log ( "5 * " + i + " = " + ( i * 5 ) ) ;
}
```

### Wat zijn condities

Je kunt in javascript controleren of er aan een bepaalde conditie wordt voldaan. Een conditie is altijd waar of onwaar.

Je kunt bijvoorbeeld checken of de leeftijd van een bezoeker hoger is dan 65.

```
const price = 50 ;
const leeftijd = 66 ;
if ( leeftijd > 65 ) { //Persoon is ouder dan 65 dus hij/zij krijgt korting! let betalen = price - ( 0.25 * price ) ; // 25% korting! console . log ( betalen ) ; //Output 37,50
}
```

## Meer over variabelen

Als je een variabele met 'let' maakt, dan is die alleen beschikbaar in de 'blocked scope'. Een block is een bijvoorbeeld de code tussen accolades.

```
if ( 1 == 1 ) { let y = 3 ;
} console . log ( 'dit is y: ' + y ) ; //Output: Uncaught ReferenceError: y is not defined.
```

De variabele y is tussen de accolades van het if-statement gemaakt waardoor hij niet meer bereikbaar is voor de functie `console.log` !

Dit werkt wel....

```
if ( 1 == 1 ) { let y = 3 ; console . log ( 'dit is y: ' + y ) ; //Output: dit is y: 3
}
```

De laatste mogelijkheid is om een variabele met 'const' te maken. Dit wordt een constante genoemd. Een constante is in principe 'immutable' (je kunt hem maken, maar niet meer aanpassen.)

```
let y = 3 ; y = 5 ; const x = 12 ; x = 13 ; console . log ( 'dit is y: ' + y ) ; console . log ( 'dit is x: ' + x ) ; //Output: Uncaught TypeError: invalid assingment to const 'x'
```

### Onderwerpen

- [Javascript loops en condities](#javascript-loops-en-condities)
- [Meer over variabelen](#meer-over-variabelen)
### Pagina's

[Introductie](/php/introductie)

[PHP code maken](/php/php-code-maken)

[PHP variabelen](/php/php-variabelen)

[Condities](/php/condities)

[Tekstbewerkingen](/php/tekstbewerkingen)

[Loops](/php/loops)

[Formulieren](/php/formulieren)

[Sessions](/php/sessions)

[Functions](/php/functions)

[Opdracht Pokerio](/php/opdracht-pokerio)

[Opdracht Casino](/php/opdracht-casino)

[Proeftoetsen](/php/proeftoetsen)

[Toets](/php/toets)

[Hertoets](/php/hertoets)

[Introductie](/php/introductie)

[PHP code maken](/php/php-code-maken)

[PHP variabelen](/php/php-variabelen)

[Condities](/php/condities)

[Tekstbewerkingen](/php/tekstbewerkingen)

[Loops](/php/loops)

[Formulieren](/php/formulieren)

[Sessions](/php/sessions)

[Functions](/php/functions)

[Opdracht Pokerio](/php/opdracht-pokerio)

[Opdracht Casino](/php/opdracht-casino)

[Proeftoetsen](/php/proeftoetsen)

[Toets](/php/toets)

[Hertoets](/php/hertoets)

# Starten met PHP

## PHP code maken

## Wat ga je leren

In dit onderdeel leer je:

- PHP code te combineren met HMTL en CSS
- Commentaar schrijven in PHP

Om de uitvoer van een PHP-bestand te kunnen bekijken heb je een webserver nodig die is uitgerust met een PHP interpreter.

Als de webserver juist is geconfigureerd zal hij ieder bestand dat eindigt met de extensie .php doorsturen naar de PHP interpreter.

De PHP interpreter herkent PHP-code aan de uitvoermarkeringen '&lt;?php' en '?&gt;'.

Alle code die tussen de uitvoermarkeringen staat wordt uitgevoerd door PHP.

```
<?php /*  code  */ ?>
```

Als de code is uitgevoerd geeft de PHP interpreter de pagina weer terug aan de webserver en die stuurt de pagina terug naar de browser. In het onderstaande voorbeeld wordt het commando 'echo' gegeven. Met 'echo' kun je output genereren. De tekst "Hello World!" wordt als output gegenereerd.

```
<! DOCTYPE html >
< html lang = " en " >
< head > < meta charset = " UTF-8 " > < title > Title </ title >
</ head >
< body >
<?php echo "Hello World!" ; ?>
</ body >
</ html >
```

Nadat de PHP interpreter bovenstaande code heeft uitgevoerd, wordt de code hieronder teruggestuurd naar de browser....

```
<! DOCTYPE html >
< html lang = " en " >
< head > < meta charset = " UTF-8 " > < title > Title </ title >
</ head >
< body > Hello World! </ body >
</ html >
```

.... Je ziet de tekst Hello World! op het scherm!

### Commando's in PHP

In PHP zet je een commando op een nieuwe regel. Je sluit de regel af met een ';'-teken. Bijvoorbeeld...

```
<?php $a = 5 ; $b = "Truus" ; echo "Hello!" ;
?>
```

### Commentaar in PHP

**Waarom commentaar gebruiken** In PHP en andere programmeertalen kun je stukken code voorzien van commentaar. Soms is het nodig om code toe te lichten, zodat andere ontwikkelaars jouw code makkelijker kunnen begrijpen. Sterker nog, als je een tijdje je eigen code niet meer hebt gezien is het een hele zoektocht om uit te vinden hoe alles ook alweer werkt als je geen commentaar hebt gebruikt.

**Hoe gebruik je commentaar in PHP**

```
<?php //Dit is commentaar. De PHP interpreter doet hier niets mee! /*
        Dit is ook commentaar.
        Als je meerdere regels nodig hebt 
        kun je gebruik maken van een asterisk en een slash!
     */
?>
```

### Onderwerpen

- [PHP code maken](#php-code-maken)
- [Wat ga je leren](#wat-ga-je-leren)
### Pagina's

[Introductie](/php2/introductie)

[PHP en MySQL](/php2/php-en-mysql)

[CRUD applicatie](/php2/crud-applicatie)

[Werken met bestanden](/php2/werken-met-bestanden)

[OO Programmeren](/php2/oo-programmeren)

[Access Modifiers](/php2/access-modifiers)

[Inheritance](/php2/inheritance)

[Project Gallery](/php2/project-gallery)

[Interfaces](/php2/interfaces)

[MVC](/php2/mvc)

[Composer](/php2/composer)

[Radiostation Kraeken](/php2/radiostation-kraeken)

[Opdracht top-10 app](/php2/opdracht-top-10-app)

[Introductie](/php2/introductie)

[PHP en MySQL](/php2/php-en-mysql)

[CRUD applicatie](/php2/crud-applicatie)

[Werken met bestanden](/php2/werken-met-bestanden)

[OO Programmeren](/php2/oo-programmeren)

[Access Modifiers](/php2/access-modifiers)

[Inheritance](/php2/inheritance)

[Project Gallery](/php2/project-gallery)

[Interfaces](/php2/interfaces)

[MVC](/php2/mvc)

[Composer](/php2/composer)

[Radiostation Kraeken](/php2/radiostation-kraeken)

[Opdracht top-10 app](/php2/opdracht-top-10-app)

# PHP Object georiënteerd

## Project Gallery

apen\_klein

<!-- image -->

## Wat moet je al kunnen

Er wordt vanuit gegaan dat je al handig bent met de volgende onderwerpen:

- HTML
- CSS (positioneren en weergave van html-objecten)
- PHP
    - Variabelen (int, string, float, array)
    - Stringfunctions (str\_replace(), sub\_str(), strtolower())
    - Condities (if, if else)
    - Loops (for, foreach, while)
    - Formulieren (method=post, $\_POST, $\_GET)

## Wat ga je leren tijdens dit project

- PHP
    - Meer over arrays
    - Functions en code organiseren
    - Sessions
    - Koppeling met een databaseserver (MySQL)
    - SQL Queries
    - PHP en GD image library

## Waar gaat het over

Je gaat een image-gallery maken met PHP, HTML en CSS en misschien nog javascript. Je mag zelf kiezen welke plaatjes je gebruikt. De opdracht begint eenvoudig: Een html-pagina met een aantal plaatjes. Maar gaandeweg wordt de gallery uitgebreid met nieuwe functionaliteit.

Hieronder een opsomming:

- De image-gallery geeft een willekeurig aantal plaatjes weer.
- De image-gallery is niet voor iedereen bestemd, je moet kunnen inloggen om de afbeeldingen weer te geven.
- De image-gallery moet beheerd kunnen worden. Vanuit de web-interface moet je plaatjes kunnen toevoegen.
- Na uploaden worden plaatjes geoptimaliseerd, zodat ze niet te groot zijn en snel laden in je browser.
- Per pagina worden er maximaal 20 plaatjes getoond. De applicatie genereerd automatisch nieuwe pagina's als er meer plaatjes worden geupload.

Misschien kun je nog veel meer functionaliteiten verzinnen als je er over nadenkt. Kijk maar eens naar printerest, instagram of google photo's e.a. om te zien hoe de image gallery's van die sites werken.

Google photo's is niet in 1 dag gebouwd, dus dit project gaat 4 weken in beslag nemen.

## De lessen

Er zijn 2 lesmomenten per week. Zorg dat je op tijd in de online lessen aanwezig bent. De les start met algemene informatie die voor iedereen van belang is. Denk aan informatie over de opdracht, het rooster of andere zaken die te maken hebben met de lessen. Dit duurt gemiddeld een half uurtje.

Informatie over

**wat** je moet doen vind je in deze opdrachtbeschrijving.

Informatie over

**hoe** je iets moet doen vind je op de website [edutorial.nl](https://www.edutorial.nl/) . Daarnaast moet je geregeld gebruik maken van belangrijke bronnen op internet over programmeren. Onderaan dit document vind je een aantal suggesties.

## Zelfstandig werken

Programmeren is een kwestie van heel veel oefenen. Je moet heel wat puzzelen en uitzoeken hoe iets werkt om een applicatie werkend te krijgen.

Wat doe je als je ergens niet uitkomt:

1. Probeer het zelf op te lossen. Raadpleeg bronnen en zoek naar voorbeelden. Als je langer dan een uur bezig bent met zelf uitzoeken. Ga dan naar stap 2.
2. Probeer je vraag zo goed mogelijk te formuleren. Leg het probleem goed uit en voeg je code bij. Stuur je vraag naar medestudenten en/of docent. Samen komen we er wel uit!

## Werken in groepjes

Naast de momenten dat we met de hele groep bijeen komen zijn er ook momenten dat je met een projectgroepje bij elkaar komt. Hoewel je je eigen image gallery moet maken, kun je wel (en dat is juist de bedoeling) samenwerken met anderen! Wekelijks bespreek je met je projectgroep en de docent je voortgang. Er is ook ruimte voor 1-op-1 momenten met de docent. Stuur je docent een berichtje als je 1-op-1 iets wilt bespreken!

## Het programma

1. Git en Github

- Een git repository maken
- Bestanden opslaan in een repository
- Een lokale git-repository synchroniseren met github.com

2. Een image-gallery op basis van HTML, CSS en PHP

- Werken met arrays
- Tekstfuncties

3. Een inlog-systeem maken

- Werken met MySQL Server en PHP

4. Files lezen en schrijven met PHP

- Formulieren en file-uploads
- Werken met GD-library

## Git en Github

[Versiebeheer met Git](https://edutorial.nl/course/git)

1. Wat is Git en wat is een repository
2. Git downloaden
3. Een github-account aanmaken
    - Gebruik je deltion-mailadres
4. Oefenen met een boerenkoolrecept
    - Maak een repository voor recepten
    - Zie [Versiebeheer met Git](https://edutorial.nl/course/git)

## Een image-gallery op basis van HTML, CSS en PHP

1. Maak een html-versie van de image-gallery
2. Zorg ervoor dat je afbeeldingen hebt in het juiste formaat
3. Zorg dat het er een beetje leuk uitziet met CSS

- Probeer een grid te maken zoals in het voorbeeld
- [Afbeeldingen aanpassen doe je zo](https://edutorial.nl/course/html/ch8)

4. Sla de namen van de afbeeldingen op in een PHP-array

- Zorg ervoor dat je met een foreach-loop de afbeeldingen weer kunt geven
- Als je meer plaatjes toevoegd, krijg je automatisch een nieuwe rij

### Onderwerpen

- [Project Gallery](#project-gallery)
- [Wat moet je al kunnen](#wat-moet-je-al-kunnen)
- [Wat ga je leren tijdens dit project](#wat-ga-je-leren-tijdens-dit-project)
- [Waar gaat het over](#waar-gaat-het-over)
- [De lessen](#de-lessen)
- [Zelfstandig werken](#zelfstandig-werken)
- [Werken in groepjes](#werken-in-groepjes)
- [Het programma](#het-programma)
- [Git en Github](#git-en-github)
- [Een image-gallery op basis van HTML, CSS en PHP](#een-image-gallery-op-basis-van-html%2C-css-en-php)
### Pagina's

[Introductie](/python/introductie)

[Python installeren](/python/python-installeren)

[Werkwijze](/python/werkwijze)

[Variabelen](/python/variabelen)

[Berekeningen](/python/berekeningen)

[Tekstfuncties](/python/tekstfuncties)

[Lists](/python/lists)

[Input functions](/python/input-functions)

[Loops en lists](/python/loops-en-lists)

[Condities](/python/condities)

[Werken met tekst](/python/werken-met-tekst)

[Foutafhandeling](/python/foutafhandeling)

[Functions](/python/functions)

[Modules](/python/modules)

[PyPi](/python/pypi)

[Projectopdrachten](/python/projectopdrachten)

[Introductie](/python/introductie)

[Python installeren](/python/python-installeren)

[Werkwijze](/python/werkwijze)

[Variabelen](/python/variabelen)

[Berekeningen](/python/berekeningen)

[Tekstfuncties](/python/tekstfuncties)

[Lists](/python/lists)

[Input functions](/python/input-functions)

[Loops en lists](/python/loops-en-lists)

[Condities](/python/condities)

[Werken met tekst](/python/werken-met-tekst)

[Foutafhandeling](/python/foutafhandeling)

[Functions](/python/functions)

[Modules](/python/modules)

[PyPi](/python/pypi)

[Projectopdrachten](/python/projectopdrachten)

# Python basis

## Python installeren

Python installeren is niet moeilijk. Tijdens de installatie moet je er op letten dat je de locatie waar python is geïnstalleerd toevoegd aan de PATH-omgevingsvariabele van je systeem. Hierdoor kun je python op iedere locatie van je systeem opstarten!

- Bekijk de video. Hierin wordt stap voor stap uitgelegd hoe je Python en de Pycharm editor moet installeren.
- [Een stappenplan waarin wordt uitgelegd hoe je python kunt installeren vind je hier](https://phoenixnap.com/kb/how-to-install-git-windows)

## De Pycharm editor installeren

In deze cursus maken we gebruik van de producten van Jetbrains. Er zijn twee versies beschikbaar van de editor PyCharm. De community-version van PyCharm is gratis, maar mist een aantal functies (maar is prima geschikt voor deze cursus!). De commerciële versie van PyCharm is gratis beschikbaar voor studenten. Met je schoolmail kun je die versie downloaden en installeren.

#### Installatie

- In de video wordt uitgelegd hoe en wat je moet installeren om met Pycharm aan de slag te gaan. Je leert tevens hoe je een virtuele omgeving maakt om in te werken.
- [Hier vind je een stappenplan om Pycharm te installeren](https://www.jetbrains.com/help/pycharm/installation-guide.html)
- Meestal maak je een virtuele omgeving (=geen virtuele machine). [Lees hier waarom dit handig is en hoe je een virtuele omgeving in Pycharm maakt](https://tms-outsource.com/blog/posts/how-to-create-virtual-environment-in-pycharm/)

Kijk of alles goed werkt....

### Opdracht 1.1

Check of python is geïnstalleerd op je computer Start een terminal op en type "python --version"

```
( venv ) janjaap@iMac - Pro - van - Jan pythoncisco % python - - version
Python 3.9 .2
```

### Opdracht 1.2

Schrijf je eerste script, laat met behulp van de functie print "Hello World" op het scherm zien!

Open de commandline en type python Type vervolgens de code print("Hello World")

```
( venv ) janjaap@iMac - Pro - van - Jan pythoncisco % python
Python 3.9 .2 ( v3 . 9.2 : 1a79785e3e , Feb 19 2021 , 09 : 06 : 10 ) [ Clang 6.0 ( clang - 600.0 .57 ) ] on darwin
Type "help" , "copyright" , "credits" or "license" for more information .
>> > print ( "Hello World" ) Hello World >> >
```

Bovenstaand voorbeeld is op een mac gemaakt. Op windows zal je soortgelijke informatie zien, maar dan afgeleid van jouw naam en systeem.

## Git

Om je opdrachten op te slaan en versiebeheer toe te kunnen passen heb je Git nodig. Git is een soort OneDrive voor programmeurs.

- In de video wordt uitgelegd hoe je git kunt installeren.
- Deze video maakt onderdeel van een [lijst met video's](https://www.youtube.com/watch?v=zfzxrley6nU&list=PLBtXOV0WuE_GRm9onlLXE2QPhWB96poCS) . In de overige video's wordt uitgelegd hoe git werkt en wat je er verder mee kan. Zie ook [de cursus versiebeheer met Git](https://www.edutorial.nl/git/introductie/) om er meer over te leren.

### Opdracht 2

1. Fork de [repository met opdrachten](https://github.com/DeltionICT/python_basis_opdrachten) naar je eigen github-omgeving
2. Clone de repository vanuit je eigen github-omgeving naar je lokale computer.
3. Maak de opdrachten die bij de verschillende hoofdstukken horen en commit en push het resultaat weer terug naar je github-omgeving.
4. Als je alle opdrachten hebt afgerond stuur je een pull-request. (hoe dit moet, wordt later in de cursus uitgelegd.)

### Onderwerpen

- [Python installeren](#python-installeren)
- [De Pycharm editor installeren](#de-pycharm-editor-installeren)
- [Git](#git)
### Pagina's

[Introductie](/css/introductie)

[Starten met CSS](/css/starten-met-css)

[Classes en Ids](/css/classes-en-ids)

[Boxmodel](/css/boxmodel)

[Units en maten](/css/units-en-maten)

[Fonts](/css/fonts)

[Display en position](/css/display-en-position)

[Flexbox](/css/flexbox)

[CSS Grid](/css/css-grid)

[Media Queries](/css/media-queries)

[Projecten](/css/projecten)

[Introductie](/css/introductie)

[Starten met CSS](/css/starten-met-css)

[Classes en Ids](/css/classes-en-ids)

[Boxmodel](/css/boxmodel)

[Units en maten](/css/units-en-maten)

[Fonts](/css/fonts)

[Display en position](/css/display-en-position)

[Flexbox](/css/flexbox)

[CSS Grid](/css/css-grid)

[Media Queries](/css/media-queries)

[Projecten](/css/projecten)

# CSS

## Classes en Ids

In het vorige hoofdstuk heb je gezien hoe je tags kunt koppelen aan een css-stijl. Soms komt het voor dat je verschillende stijlen toe

wil passen op dezelfde tag. In het voorbeeld van Wilkens zijn de navigatielinks in de header en de footer wit geworden met een zwarte achtergrond.

Wat nou als je in de footer zwarte links op een witte achtergrond wil! Dat kan als je gebruik maakt van een class-attribuut of een id-attribuut.

## Class

Een class-attribuut maak je op de volgende manier:

```
.mijnstijl { background-color : red ;
}
```

In bovenstaand voorbeeld heb ik een class gemaakt met de naam 'mijnstijl'. Een class herken je aan de punt die je voor de naam zet.

Om de class toe te passen op een html-element maak je gebruik van het class-attribuut.

```
< p class = " mijnstijl " > Deze tekst krijgt een rode achtergrond </ p >
```

Deze tekst krijgt een rode achtergrond

Een class kun je meerdere keren toepassen op verschillende html-elementen. Dus:

```
< p class = " mijnstijl " > Deze tekst krijgt een rode achtergrond </ p >
< a class = " mijnstijl " href = " /bidibidi.html " > Link naar een andere pagina </ a >
```

## Id

Een id werkt op dezelfde manier als een class, maar de naamaanduiding begint met een '#' en een id kan maar op 1 html-element worden toegepast.

Bijvoorbeeld:

```
#title { border : 1px solid green ;
}
```

In html...

```
< h1 id = ' title ' > Deze titel krijgt een groene lijn </ h1 >
```

# Deze titel krijgt een groene lijn

Een id is een zgn. identifier. Er kan maar 1 element met het id 'title' zijn. Het gebruik van id t.o.v. classes is daarom beperkt.

### Onderwerpen

- [Classes en Ids](#classes-en-ids)
- [Class](#class)
- [Id](#id)
### Pagina's

[Introductie](/dbo/introductie)

[Wat is een database](/dbo/wat-is-een-database)

[Onderdelen van een database](/dbo/onderdelen-van-een-database)

[Hoe werkt een database](/dbo/hoe-werkt-een-database)

[Informatie analyse](/dbo/informatie-analyse)

[Relationeel model](/dbo/relationeel-model)

[Normaliseren](/dbo/normaliseren)

[Bloemenzaak](/dbo/bloemenzaak)

[Reminder](/dbo/reminder)

[DeeBee Train](/dbo/deebee-train)

[Voorbeelden](/dbo/voorbeelden)

[EasyTiger Patio](/dbo/easytiger-patio)

[Introductie](/dbo/introductie)

[Wat is een database](/dbo/wat-is-een-database)

[Onderdelen van een database](/dbo/onderdelen-van-een-database)

[Hoe werkt een database](/dbo/hoe-werkt-een-database)

[Informatie analyse](/dbo/informatie-analyse)

[Relationeel model](/dbo/relationeel-model)

[Normaliseren](/dbo/normaliseren)

[Bloemenzaak](/dbo/bloemenzaak)

[Reminder](/dbo/reminder)

[DeeBee Train](/dbo/deebee-train)

[Voorbeelden](/dbo/voorbeelden)

[EasyTiger Patio](/dbo/easytiger-patio)

# Database ontwerp

## Hoe werkt een database

### Snel zoeken en filteren

Databases zijn vooral zo handig omdat je er razendsnel in kunt zoeken en data kunt filteren. Toch geldt voor databases ook 'garbage in, garbage out'. M.a.w. je moet zorgvuldig omgaan met je data.

- Sla alleen gegevens op die je ook 'echt' nodig hebt.
- Bedenk een goede structuur om je gegevens in op te slaan.

### Snel zoeken

Databases kunnen snel zoeken in gegevens omdat ze slimme manieren (algoritmen) hebben om gegevens met elkaar te vergelijken.

De meest eenvoudig manier van zoeken is 'linear search'. Bij deze methode ga je door alle gegevens heen, totdat je een match hebt. Het maakt niet uit of de gegevens op volgorde staan.

In onderstaand voorbeeld zie je een reeks willekeurige getallen. Als je op zoek gaat naar het getal 12 dan heb je dat met een 'linear search' in 4 stappen gevonden.

Om 29 te vinden zijn er 11 stappen nodig. Met deze methode moet je een beetje mazzel hebben dat hetgeen je zoekt vooraan in de zoekreeks is te vinden!

**Linear search**

2

3

6

12

14

17

19

21

22

27

28

29

30

40

47

48

52

12 == 12

2

3

6

12

14

17

19

21

22

27

28

29

30

40

47

48

52

29 == 29

Linear zoeken gaat in dit geval in 11 stappen!

### Binary search

Bij 'binary search' start de zoektocht in het midden van de getallenreeks. Als de gevonden waarde lager is dan het getal dat wordt gezocht, dan worden alle lagere getallen genegeerd en wordt opnieuw het midden opgezocht van de resterende getallen.

Deze stap wordt net zolang herhaald totdat het getal gevonden wordt.

#### Op zoek naar index 12...

2

3

6

12

14

17

19

21

22

27

28

29

30

40

47

48

52

12 &lt;= 22

2

3

6

12

14

17

19

21

22

12 &lt;= 14

2

3

6

12

14

12 &gt; 6

12

14

12 == 12

Binair zoeken gaat dus in 4 stappen!

#### Op zoek naar index 29...

2

3

6

12

14

17

19

21

22

27

28

29

30

40

47

48

52

29 &gt;= 22

22

27

28

29

30

40

47

48

52

30 &gt;= 29

22

27

28

29

30

28 &lt;= 29

28

29

29 == 29

Binair zoeken gaat weer in 4 stappen!

### Online testen

Je kunt [de vergelijkig tussen binair en linaer zoeken online](https://static.edutorial.nl/dbo/search/index.php?records=286) doen!

### Onderwerpen

- [Hoe werkt een database](#hoe-werkt-een-database)
### Pagina's

[Introductie](/dbq/introductie)

[Installeren](/dbq/installeren)

[Postgresql](/dbq/postgresql)

[Eenvoudige queries](/dbq/eenvoudige-queries)

[Gegevens filteren](/dbq/gegevens-filteren)

[CRUD](/dbq/crud)

[Database maken](/dbq/database-maken)

[Aggregatie functies](/dbq/aggregatie-functies)

[Tabellen combineren](/dbq/tabellen-combineren)

[Permissies](/dbq/permissies)

[CSV bestanden importeren](/dbq/csv-bestanden-importeren)

[Introductie](/dbq/introductie)

[Installeren](/dbq/installeren)

[Postgresql](/dbq/postgresql)

[Eenvoudige queries](/dbq/eenvoudige-queries)

[Gegevens filteren](/dbq/gegevens-filteren)

[CRUD](/dbq/crud)

[Database maken](/dbq/database-maken)

[Aggregatie functies](/dbq/aggregatie-functies)

[Tabellen combineren](/dbq/tabellen-combineren)

[Permissies](/dbq/permissies)

[CSV bestanden importeren](/dbq/csv-bestanden-importeren)

# Database queries

## Eenvoudige queries

Je kunt onderstaande queries uitproberen als je een mysql- of mariadb databaseserver hebt draaien en je hebt de database [school](https://static.edutorial.nl/dbq/school.sql) geïnstalleerd. Als je net de terminal of shell hebt geopend dan log je in met:

```
mysql - u < naam > - p < wachtwoord >
```

Als je net XAMPP hebt geïnstalleerd dan is je naam 'root' zonder wachtwoord, dan log je in met:

```
mysql - u root
```

Als de 'school'-database goed is geïnstalleerd kun je hem ook gebruiken:

```
use school ;
```

Bekijk weer welke tabellen er zijn:

```
show tables ;
+ ------------------+
| Tables_in_school |
+ ------------------+
| c_regel |
| cursist |
| cursus |
| docent |
+ ------------------+
```

Bekijk welke records er zijn in de tabel docent:

```
select * from docent ;
+ ----------+------------+---------------+----------+------------+------------+---------+------------+
| doc_code | doc_naam | straat | postcode | plaats | telefoon | uurloon | geb_datum |
+ ----------+------------+---------------+----------+------------+------------+---------+------------+
| WI | Witlok | Madeseweg 8 | 4841 PT | Oosterhout | 071 - 123378 | 100.00 | 1957 - 04 - 25 |
| HM | Hooymayers | Ignatiusstr 6 | 4847 EZ | Breda | 076 - 442786 | 200.00 | 1952 - 09 - 01 |
| GR | Grond | Bolwerk 10 | 4541 CC | Tilburg | 013 - 426786 | 150.00 | 1958 - 10 - 25 |
| PE | Peters | Breedonk 64 | 4142 EC | Oosterhout | 01620 - 3429 | 185.50 | 1963 - 10 - 08 |
| SE | Sengers | Bredaseweg 2 | 4344 DE | Bavel | NULL | 110.00 | 1955 - 05 - 17 |
| MO | Mol | Waterstr 8 | 4841 KA | Breda | 076 - 227788 | 300.00 | 1948 - 11 - 30 |
+ ----------+------------+---------------+----------+------------+------------+---------+------------+
```

Bekijk nu welke velden er zijn in de tabel 'docent':

```
show fields from docent ;
+ -----------+--------------+------+-----+---------+-------+
| Field | Type | Null | Key | Default | Extra |
+ -----------+--------------+------+-----+---------+-------+
| doc_code | varchar ( 2 ) | YES | | NULL | |
| doc_naam | varchar ( 25 ) | YES | | NULL | |
| straat | varchar ( 25 ) | YES | | NULL | |
| postcode | varchar ( 7 ) | YES | | NULL | |
| plaats | varchar ( 25 ) | YES | | NULL | |
| telefoon | varchar ( 12 ) | YES | | NULL | |
| uurloon | decimal ( 5 , 2 ) | YES | | NULL | |
| geb_datum | date | YES | | NULL | |
+ -----------+--------------+------+-----+---------+-------+
```

Je ziet nu dat de eerste rij van de records van docent overeenkomst met de eerste kolom in het overzicht van de velden van een docent. In de query `select * from docent` staat het sterretje voor 'alle velden/kolommen'. Alle kolommen worden weergegeven uit de tabel docent. Met `select` bepaal je dus welke kolommen worden weergegeven

Met

`from` bepaal je welke tabel je gebruikt. Je kunt na `select` opgeven welke kolommen je wil zien:

```
select doc_naam , telefoon from docent ;
+ ------------+------------+
| doc_naam | telefoon |
+ ------------+------------+
| Witlok | 071 - 123378 |
| Hooymayers | 076 - 442786 |
| Grond | 013 - 426786 |
| Peters | 01620 - 3429 |
| Sengers | NULL |
| Mol | 076 - 227788 |
+ ------------+------------+
```

### Onderwerpen

- [Eenvoudige queries](#eenvoudige-queries)
### Pagina's

[Introductie](/git/introductie)

[Git en github](/git/git-en-github)

[Git branches](/git/git-branches)

[Conflicten](/git/conflicten)

[Introductie](/git/introductie)

[Git en github](/git/git-en-github)

[Git branches](/git/git-branches)

[Conflicten](/git/conflicten)

# Versiebeheer met Git

## Git branches

### Samenwerken met behulp van Git en Github

Als je samen aan een project gaat werken, dan is het best ingewikkeld om er voor te zorgen dat ieder zijn eigen stukje code kan produceren. Vaak moet je toch dezelfde files bewerken en dat kan leiden tot gedoe en zelfs ruzie in software-teams.

Git kan hierbij helpen! Een project dat gesmeerd loopt is gestart bij een heldere taakverdeling en goede afspraken, maar Git helpt je met het bijhouden van versies en het uitwisselen van code in je project.

### Werkwijze met Git en Github

#### Main branch

In git kun je werken met verschillende branches. In een branch kun je de veranderingen van software bijhouden. Als je een nieuwe git repository initialiseert dan heb je in ieder geval 1 'master' of 'main' branch. (Afhankelijk van je voorkeur voor een bepaalde naam).

De 'main'-branch bevat betrouwbare geteste code. Dit is de code die je met je klanten of gebruikers deelt.

#### Feature branch

Zodra je met je team de ontwikkeltaken hebt verdeeld ga je aan de slag het bouwen van nieuwe features voor je produkt. Als ontwikkelaar maak je dan een nieuwe 'feature'-branch aan. Zolang je 'feature' nog niet helemaal 100% werkt blijft je code in een apart 'tak' van de code-structuur. Je klanten en gebruikers worden niet met deze code geconfronteerd.

Pas op het moment dat je code getest is en goedbevonden wordt je nieuwe feature onderdeel van de main-branch. Je voert dan een 'merge' uit. Je voegt jouw feature-code samen met de code in de main-branch.

Bij de eerstvolgende release van de software wordt jouw feature bij klanten en gebruikers geimplementeerd.

Alle ontwikkelaars in een softwareteam maken branches voor de features waar ze aan werken.

#### Bugfixes

Naast features zijn er ook altijd bugs op te lossen. Meestal kiezen teams voor een aparte branche voor het oplossen van bugs. Bugs moeten snel en goed worden opgelost. Door gebruik te maken van een aparte branch kunnen bugfixes zowel aan de main-branche als aan nieuwe features worden toegevoegd (gemerged).

Github branches

<!-- image -->

[Git branches en merging](https://www.varonis.com/blog/git-branching/)

### Onderwerpen

- [Git branches](#git-branches)
### Pagina's

[Introductie](/html/introductie)

[Starten met HTML](/html/starten-met-html)

[HTML structuur](/html/html-structuur)

[Veel voorkomende tags](/html/veel-voorkomende-tags)

[Bestanden beheren](/html/bestanden-beheren)

[Eerste website](/html/eerste-website)

[Tabellen](/html/tabellen)

[Afbeeldingen aanpassen](/html/afbeeldingen-aanpassen)

[Formulieren](/html/formulieren)

[Website vanaf schets](/html/website-vanaf-schets)

[Hosting](/html/hosting)

[Tot slot](/html/tot-slot)

[Introductie](/html/introductie)

[Starten met HTML](/html/starten-met-html)

[HTML structuur](/html/html-structuur)

[Veel voorkomende tags](/html/veel-voorkomende-tags)

[Bestanden beheren](/html/bestanden-beheren)

[Eerste website](/html/eerste-website)

[Tabellen](/html/tabellen)

[Afbeeldingen aanpassen](/html/afbeeldingen-aanpassen)

[Formulieren](/html/formulieren)

[Website vanaf schets](/html/website-vanaf-schets)

[Hosting](/html/hosting)

[Tot slot](/html/tot-slot)

# HTML 5

## HTML structuur

Als je het html-bestand in je browser kon openen, dan heb je gezien dat je browser verschillende lettertypen en lettergroottes weergeeft.

HTML-code beschrijft op een logische manier wat de inhoud voor moet stellen. Een h1 is een heading, dus het gaat om de titel van een tekst.

Een p is een paragraaf en beschrijft een paragraaf met tekst. Er zijn nog veel meer tags.

Je kunt alle tags met uitleg vinden op

[MDN webdocs van Mozilla](https://developer.mozilla.org/en-US/docs/Web/HTML/Element) of op [W3 Schools](https://www.w3schools.com/html/)

```
<! DOCTYPE html >
```

Dit vertelt de browser welke versie of type HTML code er is gebruikt.

De browser kan zo bepalen hoe de code omgezet moet worden naar een pagina.

```
< html >
```

Met de HTML-tag wordt aangegeven dat de uit te voeren HTML-code hier begint.

```
</ html >
```

Onderaan zie je dat de code wordt afgesloten met een / en de naam van de tag.

Alle HTML code staat tussen de &lt;html&gt; en de &lt;/html&gt; tags.

```
< head > < title > Titel van de pagina </ title >
</ head >
```

In de head wordt nog meer informatie gegeven over de pagina.

Bijvoorbeeld de titel zoals die in de titelbalk of tab van het venster verschijnt.

```
< body > < h1 > >Dit is een heading </ h1 > < p > Dit is een paragraaf </ p >
</ body >
```

De body-tag bepaalt wat er in je browser-venster wordt getoond.

Alle elementen die binnen de body-tag staan worden gepresenteerd in de browser.

```
< h1 > Dit is een heading </ h1 >
< p > Dit is een paragraaf </ p >
```

Deze code zorgt ervoor dat er twee regels tekst worden weergegeven. De heading is de grote tekst, de paragraaf is kleinere tekst.

## Opbouw van een HTML pagina

Zoals je ziet bestaat een HTML-pagina uit tags. Bijna alle tags hebben een openingstag (bijv. ) en een sluitingstag ( ).

Er zijn wel eens uitzonderingen, maar 95% van HTML werkt op die manier.

Je kunt ook zien dat je binnen de html-tags ook weer andere tags kunt gebruiken. Bijvoorbeeld de head-tags. Binnen de head-tags kun je ook weer tags gebruiken.

Dit wordt nesting genoemd.

Dit kan bijvoorbeeld:

```
< p > < b > Een beetje tekst </ b >
</ p >
```

Maar dit kan niet....

```
< b > < p > Een beetje tekst </ b >
</ p >
```

In bovenstaand voorbeeld zijn de tags niet goed genest!

### Onderwerpen

- [HTML structuur](#html-structuur)
- [Opbouw van een HTML pagina](#opbouw-van-een-html-pagina)
### Pagina's

[Introductie](/php/introductie)

[PHP code maken](/php/php-code-maken)

[PHP variabelen](/php/php-variabelen)

[Condities](/php/condities)

[Tekstbewerkingen](/php/tekstbewerkingen)

[Loops](/php/loops)

[Formulieren](/php/formulieren)

[Sessions](/php/sessions)

[Functions](/php/functions)

[Opdracht Pokerio](/php/opdracht-pokerio)

[Opdracht Casino](/php/opdracht-casino)

[Proeftoetsen](/php/proeftoetsen)

[Toets](/php/toets)

[Hertoets](/php/hertoets)

[Introductie](/php/introductie)

[PHP code maken](/php/php-code-maken)

[PHP variabelen](/php/php-variabelen)

[Condities](/php/condities)

[Tekstbewerkingen](/php/tekstbewerkingen)

[Loops](/php/loops)

[Formulieren](/php/formulieren)

[Sessions](/php/sessions)

[Functions](/php/functions)

[Opdracht Pokerio](/php/opdracht-pokerio)

[Opdracht Casino](/php/opdracht-casino)

[Proeftoetsen](/php/proeftoetsen)

[Toets](/php/toets)

[Hertoets](/php/hertoets)

# Starten met PHP

## PHP variabelen

## Wat ga je leren

- Je leert verschillende type data op te slaan in variabelen
- Je leert data te manipuleren door berekeningen uit te voeren met variabelen.
- Je leert verschillende datatypen kennen
    - String
    - Integer
    - Double
    - Array
- Je leert variabelen te combineren met tekst.

## Wat is een variabele

Een variabele is een label dat gekoppeld is aan een plek in het geheugen van de computer. In deze geheugenplek kun je een waarde opslaan. Een waarde kan een getal zijn, een stuk tekst of 1 van de mogelijke datatypen waar PHP mee kan werken. Hieronder zie je hoe de waarde 5 aan het label 'var' wordt toegekend. De waarde 5 is nu opgeslagen in het computergeheugen en kan weer opgevraagd worden met $var. Het dollar-teken geeft in php aan dat het om een variabele gaat.

```
<?php $var = 5 ; echo $var ; // De output op het scherm is 5. $mijn_tekst = "Dit is een stuk tekst dat ik wil bewaren." echo $mijn_tekst ; // De output op het scherm is "Dit is een stuk tekst dat ik wil bewaren." $a = 5 ; $b = 2 ; echo $a * $b ; // De output op het scherm is 10, want 5 maal 2 is 10!
?>
```

PHP kan zelf bepalen wat voor soort waarde er wordt toegekend aan een variabele.

- Bij $var = 5, bepaalt PHP dat 5 een geheel getal (=integer) is.
- Een getal waar een komma in voorkomt is een double.
- Een variabele waar wat tekst in is bewaard is van het type 'string'.

Je kunt op allerlei manieren berekeningen maken met PHP. Zoals optellen, aftrekken, vermenigvuldigen, delen en nog veel meer. Op [W3Schools](https://www.w3schools.com/php/php_operators.asp) vind je een overzicht van de mogelijke opties.

Je kunt aan PHP ook vragen wat het type is van een variabele....

```
$var = 5 ;
echo gettype ( $var ) ;
// De output is 'integer'
$var = "Stukkie tekst..." ;
echo gettype ( $var ) ;
// De output is 'string'
$var = 5.324 ;
echo gettype ( $var ) ;
// De output is 'double'
```

### Werken met tekst

Met tekst kun je weliswaar geen berekeningen maken, maar je kunt variabelen en tekst wel met elkaar verbinden. Je gebruikt een "." om een variabele met een tekst te verbinden.

```
<?php $a = "rood" ; echo "Het stoplicht staat op " . $a // Output is "Het stoplicht staat op rood"
?>
```

### Arrays

Arrays zijn variabelen die meerdere waarden kunnen bevatten.

Je kunt arrays op verschillende manieren maken....

```
$var = array ( "banaan" , "peer" , 5 ) ; // of $var = [ "banaan" , "peer" , 5 ] ; // of $var [ 0 ] = "banaan" ; $var [ 1 ] = "peer" ; $var [ 2 ] = 5 ; $var [ 432 ] = "wel gek, maar dit kan ook!!!"
```

Als je een waarde uit een array wilt weergeven, moet je dat doen op basis van de index.

```
echo $var [ 0 ] ; // output: banaan
echo $var [ 1 ] ; // output: peer
echo $var [ 432 ] ; // output: wel gek, maar dit kan ook!!!
```

### Onderwerpen

- [PHP variabelen](#php-variabelen)
- [Wat ga je leren](#wat-ga-je-leren)
- [Wat is een variabele](#wat-is-een-variabele)
### Pagina's

[Introductie](/php2/introductie)

[PHP en MySQL](/php2/php-en-mysql)

[CRUD applicatie](/php2/crud-applicatie)

[Werken met bestanden](/php2/werken-met-bestanden)

[OO Programmeren](/php2/oo-programmeren)

[Access Modifiers](/php2/access-modifiers)

[Inheritance](/php2/inheritance)

[Project Gallery](/php2/project-gallery)

[Interfaces](/php2/interfaces)

[MVC](/php2/mvc)

[Composer](/php2/composer)

[Radiostation Kraeken](/php2/radiostation-kraeken)

[Opdracht top-10 app](/php2/opdracht-top-10-app)

[Introductie](/php2/introductie)

[PHP en MySQL](/php2/php-en-mysql)

[CRUD applicatie](/php2/crud-applicatie)

[Werken met bestanden](/php2/werken-met-bestanden)

[OO Programmeren](/php2/oo-programmeren)

[Access Modifiers](/php2/access-modifiers)

[Inheritance](/php2/inheritance)

[Project Gallery](/php2/project-gallery)

[Interfaces](/php2/interfaces)

[MVC](/php2/mvc)

[Composer](/php2/composer)

[Radiostation Kraeken](/php2/radiostation-kraeken)

[Opdracht top-10 app](/php2/opdracht-top-10-app)

# PHP Object georiënteerd

## PHP en MySQL

## Twee handen op 1 buik

PHP en MySQL zijn uitstekend op elkaar afgestemd. MySQL is een open source database-server waar PHP al vanaf begin af aan mee kan communiceren. Dit betekent dat je vanuit PHP commando's kunt sturen (sql) naar MySQL. MySQL kan op zijn beurt de commando's uitvoeren en eventueel data uit een database teruggeven aan PHP.

Door de samenwerking van MySQL en PHP is het mogelijk om dynamische websites te bouwen die kunnen opschalen naar een groot publiek.

Voorbeelden van applicaties zijn:

- Facebook
- Wikipedia
- Tumblr
- Slack
- MailChimp
- Wordpress
- Flickr

## Een connectie maken tussen PHP en MySQL

Er zijn verschillende manieren (functies) om PHP te koppelen aan MySQL. De meest populaire op dit moment is het gebruik van PDO.

Met PDO kun je een veilige verbinding maken met een MySQL server. Met PDO kan je ook communiceren met andere database-servers zoals:

- Microsoft SQL Server
- Postgress
- Oracle

## Deze gegevens zijn nodig voor een databaseconnectie

Zonder naam en wachtwoord heb je geen toegang tot de server en de databases die door de server worden beheerd.

Om een databaseconnectie op te zetten heb je de volgende informatie nodig:

- Het IP-adres of de naam van de machine waarop de database-server draait.
- Het poortnummer waarop de server luistert naar commando's
- De database waar de gebruiker toegang toe heeft.
- De naam van de gebruiker
- Het wachtwoord van de gebruiker.

In PHP ziet dit er als volgt uit:

```
<?php // De server draait op je eigen laptop en de naam van de database is 'test' // De gebruiker root heeft toegang. Hij heeft geen wachtwoord (standaardinstelling in XAMPP) $connection = new PDO ( 'mysql:host=localhost;port=3306;dbname=test' , 'root' , '' ) ;
```

### XAMPP

Xampp wordt geleverd met Apache, PHP en MySQL. Daarnaast wordt er met Xampp een php-applicatie meegeleverd met de naam 'phpMyAdmin'. 'phpMyAdmin' is gemaakt met php en het is bedoeld om een databaseserver mee te beheren. Je kunt phpMyAdmin openen vanuit het Xampp control-panel of je gaat direct naar http://localhost/phpmyadmin/. In phpMyAdmin kun je databases aanmaken en configureren.

### Testen

Als je een php-pagina maakt met bovenstaande code, dan kan het zijn dat e.e.a. nog niet meteen werkt.

- Je ziet niks!
    - Dat is juist prima. De code genereert geen output en er treden kennelijk geen errors op!
    - Blijkbaar kun je vanaf hier geweldige applicaties gaan bouwen!
- Je ziet een foutmelding
    - Lees goed wat er staat bij de foutmelding!
    - Controleer in het Xampp control-panel:
        - Komt het portnummer in de code overeen met het portnummer van MySQL.
    - Controleer in 'phpMyAdmin':
        - Bestaat er een database met een naam van die overeenkomst met de databasenaam in je code.
        - Kijk bij 'user accounts' of de gebruiker met de naam en wachtwoord in je code overeenkomt met 1 van de user accounts.

## Opdrachten

#### Opdracht 1.1

Download het bestand [school.sql](https://static.edutorial.nl/php2/school.sql) Installeer de database school: Open phpMyAdmin en klik op de tab "SQL". Plak de inhoud van het bestand school.sql in het venster en klik op 'Go'.

Verifieer of er in de linker-kolom van phpMyAdmin een nieuwe database met de naam 'school' verschijnt.

Pas de code voor de databaseconnectie aan zodat PHP een connectie maakt met de database 'school'.

Voeg onderstaande code toe en test of je de gegevens van alle cursisten uit de database school te zien krijgt!

```
// Bouw een query
$query = $connection -> prepare ( "SELECT *  FROM cursist" ) ;
// Voer de query uit
$query -> execute ( ) ;
// Haal alle records op en maak van de gegevens een associatieve array
$result = $query -> fetchAll ( PDO :: FETCH_ASSOC ) ;
// Geef alle elementen uit de array $result weer.
print_r ( $result ) ;
```

#### Opdracht 1.2

Maak met behulp van phpmyadmin een extra password veld in de tabel cursist.

Verzin passwords voor de verschillende cursisten en voeg ze toe aan de tabel.

Maak een login-systeem waarbij er wordt gecontroleerd op de naam en het password van de cursisten

### Onderwerpen

- [PHP en MySQL](#php-en-mysql)
- [Twee handen op 1 buik](#twee-handen-op-1-buik)
- [Een connectie maken tussen PHP en MySQL](#een-connectie-maken-tussen-php-en-mysql)
- [Deze gegevens zijn nodig voor een databaseconnectie](#deze-gegevens-zijn-nodig-voor-een-databaseconnectie)
- [Opdrachten](#opdrachten)
### Pagina's

[Introductie](/php2/introductie)

[PHP en MySQL](/php2/php-en-mysql)

[CRUD applicatie](/php2/crud-applicatie)

[Werken met bestanden](/php2/werken-met-bestanden)

[OO Programmeren](/php2/oo-programmeren)

[Access Modifiers](/php2/access-modifiers)

[Inheritance](/php2/inheritance)

[Project Gallery](/php2/project-gallery)

[Interfaces](/php2/interfaces)

[MVC](/php2/mvc)

[Composer](/php2/composer)

[Radiostation Kraeken](/php2/radiostation-kraeken)

[Opdracht top-10 app](/php2/opdracht-top-10-app)

[Introductie](/php2/introductie)

[PHP en MySQL](/php2/php-en-mysql)

[CRUD applicatie](/php2/crud-applicatie)

[Werken met bestanden](/php2/werken-met-bestanden)

[OO Programmeren](/php2/oo-programmeren)

[Access Modifiers](/php2/access-modifiers)

[Inheritance](/php2/inheritance)

[Project Gallery](/php2/project-gallery)

[Interfaces](/php2/interfaces)

[MVC](/php2/mvc)

[Composer](/php2/composer)

[Radiostation Kraeken](/php2/radiostation-kraeken)

[Opdracht top-10 app](/php2/opdracht-top-10-app)

# PHP Object georiënteerd

## CRUD applicatie

## Connectie maken

```
<?php // zie https://phpdelusions.net/pdo $host = '127.0.0.1' ; $db = 'test' ; $user = 'root' ; $pass = '' ; $charset = 'utf8mb4' ; $dsn = "mysql:host= $host ;dbname= $db ;charset= $charset " ; $options = [ PDO :: ATTR_ERRMODE => PDO :: ERRMODE_EXCEPTION , PDO :: ATTR_DEFAULT_FETCH_MODE => PDO :: FETCH_ASSOC , PDO :: ATTR_EMULATE_PREPARES => false , ] ; $pdo = new PDO ( $dsn , $user , $pass , $options ) ;
```

- De host is altijd je eigen machine/laptop dus: localhost of 127.0.0.1
- De database is de database die je wilt gaan gebruiken (voor iedere database kun je eigen rechten en permissies instellen)
- In Xampp kun je inloggen met de gebruiker 'root' zonder wachtwoord
- Charset zorgt ervoor dat ook de é en de ä en andere vreemde karakters goed worden weergegeven.
- De options kun je zo laten staan.
- in de laatste regel wordt een nieuw PDO object aangemaakt met de juiste gegevens.

## Een database aanmaken

In de terminal of in phpMyAdmin kun je een nieuwe database aanmaken met `create database <databasenaam>`

## Gegevens importeren in phpMyAdmin

In phpMyAdmin kun je bij de tab SQL data van een sql-bestand importeren. Open het sql-bestand in een code-editor en kopieer alle tekst met ctrl-a. Plak alle tekst met ctrl-v in het sql-venster in phpMyAdmin.

Of

In de terminal doe je

```
source c:\pad\naar\mijndata.sql
```

## Gegevens weergeven in HTML

## Een record toevoegen

## Een record aanpassen

## Een record verwijderen

### XAMPP

Xampp wordt geleverd met Apache, PHP en MySQL. Daarnaast wordt er met Xampp een php-applicatie meegeleverd met de naam 'phpMyAdmin'. 'phpMyAdmin' is gemaakt met php en het is bedoeld om een databaseserver mee te beheren. Je kunt phpMyAdmin openen vanuit het Xampp control-panel of je gaat direct naar http://localhost/phpmyadmin/. In phpMyAdmin kun je databases aanmaken en configureren.

### Testen

Als je een php-pagina maakt met bovenstaande code, dan kan het zijn dat e.e.a. nog niet meteen werkt.

- Je ziet niks!
    - Dat is juist prima. De code genereert geen output en er treden kennelijk geen errors op!
    - Blijkbaar kun je vanaf hier geweldige applicaties gaan bouwen!
- Je ziet een foutmelding
    - Lees goed wat er staat bij de foutmelding!
    - Controleer in het Xampp control-panel:
        - Komt het portnummer in de code overeen met het portnummer van MySQL.
    - Controleer in 'phpMyAdmin':
        - Bestaat er een database met een naam van die overeenkomst met de databasenaam in je code.
        - Kijk bij 'user accounts' of de gebruiker met de naam en wachtwoord in je code overeenkomt met 1 van de user accounts.

## Opdrachten

#### Opdracht 1.1

Download het bestand [school.sql](https://static.edutorial.nl/php2/school.sql) Installeer de database school: Open phpMyAdmin en klik op de tab "SQL". Plak de inhoud van het bestand school.sql in het venster en klik op 'Go'.

Verifieer of er in de linker-kolom van phpMyAdmin een nieuwe database met de naam 'school' verschijnt.

Pas de code voor de databaseconnectie aan zodat PHP een connectie maakt met de database 'school'.

Voeg onderstaande code toe en test of je de gegevens van alle cursisten uit de database school te zien krijgt!

```
// Bouw een query
$query = $connection -> prepare ( "SELECT *  FROM cursist" ) ;
// Voer de query uit
$query -> execute ( ) ;
// Haal alle records op en maak van de gegevens een associatieve array
$result = $query -> fetchAll ( PDO :: FETCH_ASSOC ) ;
// Geef alle elementen uit de array $result weer.
print_r ( $result ) ;
```

#### Opdracht 1.2

Maak met behulp van phpmyadmin een extra password veld in de tabel cursist.

Verzin passwords voor de verschillende cursisten en voeg ze toe aan de tabel.

Maak een login-systeem waarbij er wordt gecontroleerd op de naam en het password van de cursisten

### Onderwerpen

- [CRUD applicatie](#crud-applicatie)
- [Connectie maken](#connectie-maken)
- [Een database aanmaken](#een-database-aanmaken)
- [Gegevens importeren in phpMyAdmin](#gegevens-importeren-in-phpmyadmin)
- [Gegevens weergeven in HTML](#gegevens-weergeven-in-html)
- [Een record toevoegen](#een-record-toevoegen)
- [Een record aanpassen](#een-record-aanpassen)
- [Een record verwijderen](#een-record-verwijderen)
- [Opdrachten](#opdrachten)
### Pagina's

[Introductie](/python/introductie)

[Python installeren](/python/python-installeren)

[Werkwijze](/python/werkwijze)

[Variabelen](/python/variabelen)

[Berekeningen](/python/berekeningen)

[Tekstfuncties](/python/tekstfuncties)

[Lists](/python/lists)

[Input functions](/python/input-functions)

[Loops en lists](/python/loops-en-lists)

[Condities](/python/condities)

[Werken met tekst](/python/werken-met-tekst)

[Foutafhandeling](/python/foutafhandeling)

[Functions](/python/functions)

[Modules](/python/modules)

[PyPi](/python/pypi)

[Projectopdrachten](/python/projectopdrachten)

[Introductie](/python/introductie)

[Python installeren](/python/python-installeren)

[Werkwijze](/python/werkwijze)

[Variabelen](/python/variabelen)

[Berekeningen](/python/berekeningen)

[Tekstfuncties](/python/tekstfuncties)

[Lists](/python/lists)

[Input functions](/python/input-functions)

[Loops en lists](/python/loops-en-lists)

[Condities](/python/condities)

[Werken met tekst](/python/werken-met-tekst)

[Foutafhandeling](/python/foutafhandeling)

[Functions](/python/functions)

[Modules](/python/modules)

[PyPi](/python/pypi)

[Projectopdrachten](/python/projectopdrachten)

# Python basis

## Werkwijze

- Clone de opdrachten op [Deltion Github](https://github.com/DeltionICT/python_basis_opdrachten?tab=readme-ov-file)
    - Door te `git clone` te gebruiken maak je een kopie van de repository op github
- Voeg `siewers32` toe als collaborator
    - Zo kan ik meekijken met je inleveropdrachten
- Iedere opdracht bestaat uit een `.md` bestand met daarin uitleg over de opdracht
- Meestal is er een `.py` bestand toegevoegd, hierin vind je al een stukje code om je op weg te helpen.
- Maak een nieuw bestand of pas het `.py` -bestand aan zodat de uitvoer klopt met de opdracht!
- Gebruik na iedere opdracht `git add .` en `git commit -m "met jouw commentaar"` .
- Gebruik vervolgens `git push origin master` om je code op github te zetten.

## Planning en beoordeling

- De planning en beoordeling staan op Teams!
- Als je verder wilt met andere opdrachten, omdat je al klaar bent of je verder wilt verdiepen kijk dan naar de opdrachten op [Lucy](https://deltionict.github.io/lucy/subjects/python/introductie/)

### Onderwerpen

- [Werkwijze](#werkwijze)
- [Planning en beoordeling](#planning-en-beoordeling)
### Pagina's

[Introductie](/python/introductie)

[Python installeren](/python/python-installeren)

[Werkwijze](/python/werkwijze)

[Variabelen](/python/variabelen)

[Berekeningen](/python/berekeningen)

[Tekstfuncties](/python/tekstfuncties)

[Lists](/python/lists)

[Input functions](/python/input-functions)

[Loops en lists](/python/loops-en-lists)

[Condities](/python/condities)

[Werken met tekst](/python/werken-met-tekst)

[Foutafhandeling](/python/foutafhandeling)

[Functions](/python/functions)

[Modules](/python/modules)

[PyPi](/python/pypi)

[Projectopdrachten](/python/projectopdrachten)

[Introductie](/python/introductie)

[Python installeren](/python/python-installeren)

[Werkwijze](/python/werkwijze)

[Variabelen](/python/variabelen)

[Berekeningen](/python/berekeningen)

[Tekstfuncties](/python/tekstfuncties)

[Lists](/python/lists)

[Input functions](/python/input-functions)

[Loops en lists](/python/loops-en-lists)

[Condities](/python/condities)

[Werken met tekst](/python/werken-met-tekst)

[Foutafhandeling](/python/foutafhandeling)

[Functions](/python/functions)

[Modules](/python/modules)

[PyPi](/python/pypi)

[Projectopdrachten](/python/projectopdrachten)

# Python basis

## Variabelen

In python kun je, net als in andere script- en programmeertalen werken met variabelen. Een variabele kan een beetje informatie onthouden, zodat je dat verderop in je programma kunt gebruiken.

Hieronder zie je een voorbeeld hoe je een waarde kunt toekennen aan de variabele a. Op de volgende regel wordt de waarde van a op het scherm getoond:

```
a = 5
print ( a )
# output: 5
```

## Verschillende typen variabelen

Je kunt variabelen gebruiken om verschillende typen informatie op te slaan. Denk aan integers, floats, strings, lists, tuples, dictionaries en meer!

**Integers** Integers zijn gehele getallen zoals: 5 of 6 of 120993

```
my_integer = 5
```

**Floats** Floats zijn getallen waar een punt in staat zoals: 4.95 of 45.332

In nederland is die punt een komma. 4,25 betekent 4 en nog een beetje. 0,25 is een kwart of 25-honderste. In python schrijf je gebroken getallen (floats) altijd met een punt.

```
my_float = 5.0
```

**Strings** Een string is een serie karaters of tekst. Je herkent een string aan het feit dat er aanhalingstekens omheen staan zoals:

```
my_string = "Dit is een stukje tekst"
```

**Lists** Een list is een lijst die weer bestaat uit verschillende waarden zoals:

```
mylist = [ 1 , 3 , "tekst" , 4.86 ]
```

**Tuple** Een tuple lijkt op een list, maar je kunt hem niet aanpassen. In een list kun je gerust andere waarden toevoegen of verwijderen. Een tuple is zoals die is en verandert verder niet. Dit is een voorbeeld (1, 8, 75, "lekker weertje")

```
my_tuple = ( 1 , 8 , 75 , "lekker weertje" )
```

**Dictionary** Een dictionary is ook weer een soort list, maar nu kun je alle waarden in de dictionary ook een naam geven.

```
my_dictionary = { "naam" : "pipo" , "mijn_getal" : 8 , "fav_kleur" : "groen" }
```

## Opdrachten

De opdrachten bij dit hoofdstuk vind je op [github](https://github.com/DeltionICT/python_basis_opdrachten)

### Onderwerpen

- [Variabelen](#variabelen)
- [Verschillende typen variabelen](#verschillende-typen-variabelen)
- [Opdrachten](#opdrachten)
### Pagina's

[Introductie](/css/introductie)

[Starten met CSS](/css/starten-met-css)

[Classes en Ids](/css/classes-en-ids)

[Boxmodel](/css/boxmodel)

[Units en maten](/css/units-en-maten)

[Fonts](/css/fonts)

[Display en position](/css/display-en-position)

[Flexbox](/css/flexbox)

[CSS Grid](/css/css-grid)

[Media Queries](/css/media-queries)

[Projecten](/css/projecten)

[Introductie](/css/introductie)

[Starten met CSS](/css/starten-met-css)

[Classes en Ids](/css/classes-en-ids)

[Boxmodel](/css/boxmodel)

[Units en maten](/css/units-en-maten)

[Fonts](/css/fonts)

[Display en position](/css/display-en-position)

[Flexbox](/css/flexbox)

[CSS Grid](/css/css-grid)

[Media Queries](/css/media-queries)

[Projecten](/css/projecten)

# CSS

## Boxmodel

Met het boxmodel kun je zien hoe je elementen ten opzichte van elkaar kunt positioneren.

In principe kun je een html-element zien als een soort box. Een box heeft dan weer inhoud.

Bijvoorbeeld de h1-tag. De h1-tag is een box. De tekst in de tag is de inhoud.

```
< h1 > Dit is de tekst in de h1 - box ! < / h1 >
```

De afstand tussen de rand van de box en de inhoud noem je 'padding'. Met css kun je deze instellen.

Om een en ander zichtbaar te maken geven we de h1 box een gele achtergrondkleur en een zwarte rand.

De css-code komt er dan zo uit te zien:

```
h1 { border : 1px solid black ; /* Je kunt meerdere waarden in een keer toekennen aan een border (rand) */ background-color : yellow ; padding : 20px ; /* De afstand tussen rand en inhoud */
}
```

# Dit is de tekst in de h1-box

Voor een paragraph (&lt;p&gt;) kunnen we hetzelfde doen. We maken de achtergrond lichtblauw.

```
p { border : 1px solid black ; background-color : lightblue ; padding : 20px ;
}
```

# Dit is de tekst in de h1-box

Dit is een paragraph

Je ziet dat de paragraph precies onder de box van de h1 terecht komt. Als je tussen twee elementen meer ruimte wilt maken,

dan gebruik je de eigenschap 'margin'.

```
p { border : 1px solid black ; background-color : lightblue ; padding : 20px ; margin-top : 20px ; /* alleen extra margin aan de bovenkant van <p> */
}
```

# Dit is de tekst in de h1-box

Dit is een paragraph

De afstand tussen de h1 en de paragraph is nu 20 pixels. Zo ziet het boxmodel er uit:

Margin Border Padding Inhoud

Afstand tussen elementen regel je met margin

(margin is alle zijden, met margin-top, margin-bottom, margin-right en margin-left kun je de afstand vanaf een bepaalde zijde instellen). Afstand tussen de inhoud en de rand van een element stel je in met padding. (padding, padding-top, padding-bottom, padding-right en padding-left)

De border is de rand om een element. De border stel je in met 3 waarden. De stijl van de border, de dikte en de kleur.

Bijv. border: 1px solid black;

Afzonderlijke borders stel je in met border-bottom, border-top, border-right en border-left.

Bij de Wilkens website hebben we te maken met de navigatie...

```
< nav > < a href = " #nieuws " > Nieuws </ a > < a href = " #over-ons " > Over ons </ a > < a href = " #producten " > Producten </ a > < a href = " #contact " > Contact </ a > </ nav >
```

We kunnen met de padding van het &lt;nav&gt;-element zorgen dat de links wat afstand van de rand hebben

Door de margin aan te passen komt er meer ruimte tussen de verschillende links

```
nav { background-color : lightgrey ; padding : 10px ;
}
a { margin-right : 20px ;
}
```

[Nieuws](#nieuws)

[Over ons](#over-ons)

[Producten](#producten)

[Contact](#contact)

### Onderwerpen

- [Boxmodel](#boxmodel)
### Pagina's

[Introductie](/dbo/introductie)

[Wat is een database](/dbo/wat-is-een-database)

[Onderdelen van een database](/dbo/onderdelen-van-een-database)

[Hoe werkt een database](/dbo/hoe-werkt-een-database)

[Informatie analyse](/dbo/informatie-analyse)

[Relationeel model](/dbo/relationeel-model)

[Normaliseren](/dbo/normaliseren)

[Bloemenzaak](/dbo/bloemenzaak)

[Reminder](/dbo/reminder)

[DeeBee Train](/dbo/deebee-train)

[Voorbeelden](/dbo/voorbeelden)

[EasyTiger Patio](/dbo/easytiger-patio)

[Introductie](/dbo/introductie)

[Wat is een database](/dbo/wat-is-een-database)

[Onderdelen van een database](/dbo/onderdelen-van-een-database)

[Hoe werkt een database](/dbo/hoe-werkt-een-database)

[Informatie analyse](/dbo/informatie-analyse)

[Relationeel model](/dbo/relationeel-model)

[Normaliseren](/dbo/normaliseren)

[Bloemenzaak](/dbo/bloemenzaak)

[Reminder](/dbo/reminder)

[DeeBee Train](/dbo/deebee-train)

[Voorbeelden](/dbo/voorbeelden)

[EasyTiger Patio](/dbo/easytiger-patio)

# Database ontwerp

## Onderdelen van een database

### Database server

- Een database server zorgt voor de opslag van gegevens.
    - Een database server beheert meerdere databases.
- De server regelt toegang voor verschillende typen gebruikers.
- De server regelt toegang tot gegevens.

## Database clients

- MySQL (commandline)
- MySQL Workbench
- PHPMyAdmin
- HeidiSQL
- DBeaver

## Database

- Een database is een verzameling van tabellen (vergelijkbaar met een spreadsheet)
- Een database is een systeem waarin data op een gestructureerde manier kan worden opgeslagen
    - Je kan dan makkelijk gegevens terugvinden

## Tabellen

- Een tabel lijkt een soort spreadsheet.
    - Een tabel heeft een naam
    - Een tabel heeft rijen en kolommen met data
    - Iedere kolom heeft een naam

## Velden

- Een veld is de naam van een kolom in een tabel

## Records

- Een record is een rij in een tabel.

## Voorbeeld

#### Bibliotheek

Tabel: **Boek**

|   book_id | title           | author        | genre     |      isbn |   stock_status |
|-----------|-----------------|---------------|-----------|-----------|----------------|
|         1 | Guide to SQL    | Joe Bloggs    | Computing | 123456789 |             25 |
|         2 | Database design | Deborah Smith | Computing | 987654321 |              4 |
|         3 | Database basics | Joel Bily     | Computing | 456738274 |              0 |

Tabel: **Uitleen**

|   uitleen_id | date       |   customer | return     |   book |
|--------------|------------|------------|------------|--------|
|           23 | 22-12-2020 |      12443 | 01-02-2021 |      2 |
|           24 | 11-11-2020 |      21233 | 01-12-2020 |      3 |
|           28 | 11-10-2020 |      23399 |            |      1 |

### Onderwerpen

- [Onderdelen van een database](#onderdelen-van-een-database)
- [Database clients](#database-clients)
- [Database](#database)
- [Tabellen](#tabellen)
- [Velden](#velden)
- [Records](#records)
- [Voorbeeld](#voorbeeld)
### Pagina's

[Introductie](/dbq/introductie)

[Installeren](/dbq/installeren)

[Postgresql](/dbq/postgresql)

[Eenvoudige queries](/dbq/eenvoudige-queries)

[Gegevens filteren](/dbq/gegevens-filteren)

[CRUD](/dbq/crud)

[Database maken](/dbq/database-maken)

[Aggregatie functies](/dbq/aggregatie-functies)

[Tabellen combineren](/dbq/tabellen-combineren)

[Permissies](/dbq/permissies)

[CSV bestanden importeren](/dbq/csv-bestanden-importeren)

[Introductie](/dbq/introductie)

[Installeren](/dbq/installeren)

[Postgresql](/dbq/postgresql)

[Eenvoudige queries](/dbq/eenvoudige-queries)

[Gegevens filteren](/dbq/gegevens-filteren)

[CRUD](/dbq/crud)

[Database maken](/dbq/database-maken)

[Aggregatie functies](/dbq/aggregatie-functies)

[Tabellen combineren](/dbq/tabellen-combineren)

[Permissies](/dbq/permissies)

[CSV bestanden importeren](/dbq/csv-bestanden-importeren)

# Database queries

## Gegevens filteren

Stel dat je niet alle records uit een tabel wil opvragen maar je wilt gegevens filteren. In onderstaand voorbeeld worden alleen de kolommen `doc_naam` en `telefoon` weergegeven uit de tabel docent. Met `where` worden de gegevens gefilterd. De data uit de kolom `doc_naam` moet overeenkomen met de tekst 'Witlok'. Omdat het om tekst gaat, moet 'Witlok' tussen aanhalingstekens worden geplaatst.

```
select doc_naam , telefoon from docent where doc_naam = 'Witlok' ;
+ ----------+------------+
| doc_naam | telefoon |
+ ----------+------------+
| Witlok | 071 - 123378 |
+ ----------+------------+
```

Filteren op plaatsnaam:

```
select doc_naam , telefoon from docent where plaats = 'Oosterhout' ;
+ ----------+------------+
| doc_naam | telefoon |
+ ----------+------------+
| Witlok | 071 - 123378 |
| Peters | 01620 - 3429 |
+ ----------+------------+
```

## LIKE

Zowel Peters al Witlok wonen in Oosterhout!

Er kan ook gefilterd worden op een deel van de data. Stel dat alle namen en telefoonnumers van docenten uit plaatsen die beginnen met de letter 'B' moeten worden weergegeven. Dan kan dat door weer gebruik te maken van `where` en de operator `like` .

```
select doc_naam , plaats , telefoon from docent where plaats like 'B%' ;
+ ------------+--------+------------+
| doc_naam | plaats | telefoon |
+ ------------+--------+------------+
| Hooymayers | Breda | 076 - 442786 |
| Sengers | Bavel | NULL |
| Mol | Breda | 076 - 227788 |
+ ------------+--------+------------+
```

Met bovenstaande query worden de docenten uit 'Bavel' en 'Breda' weergegeven.

Het '%'-tekentje in de query staat voor een 'wildcard'. Je kunt voor een %-teken iedere reeks van karakters in de plaats zetten. Zo moet een plaats in ieder geval beginnen met de letter 'B', maar maakt het niet uit welke karakters daar nog achteraan komen.

## Filters combineren

Het is ook mogelijk om op meerdere criteria te filteren.

```
select doc_naam , plaats , telefoon from docent where plaats = 'Bavel' or plaats = 'Oosterhout' ;
+ ----------+------------+------------+
| doc_naam | plaats | telefoon |
+ ----------+------------+------------+
| Witlok | Oosterhout | 071 - 123378 |
| Peters | Oosterhout | 01620 - 3429 |
| Sengers | Bavel | NULL |
+ ----------+------------+------------+
```

In `where plaats = 'Bavel' or plaats = 'Oosterhout'` uit bovenstaand voorbeeld worden alle docenten getoond die wonen in Bavel **of** Oosterhout. Beide plaatsen worden in het overzicht getoond.

Je kunt de criteria ook aanscherpen zodat data aan meerdere voorwaarden moet voldoen.

Hieronder worden alle docenten getoond waarvan de naam eindigt op 'rs'

**en** de plaats begint met een 'B'. Met `where doc_naam like '%rs' and plaats like 'B%'` gelden beide voorwaarden alleen voor Hooymayers en Sengers!

```
select doc_naam , plaats , telefoon from docent where doc_naam like '%rs' and plaats like 'B%' ;
+ ------------+--------+------------+
| doc_naam | plaats | telefoon |
+ ------------+--------+------------+
| Hooymayers | Breda | 076 - 442786 |
| Sengers | Bavel | NULL |
+ ------------+--------+------------+
```

## IS NULL

Er kan ook gefilterd worden op velden die leeg zijn. Sommige docenten hebben geen telefoon. Om te bepalen wie dat zijn kan de volgende query worden gebruikt:

```
select doc_naam , telefoon from docent where telefoon is null ;
+ ----------+----------+
| doc_naam | telefoon |
+ ----------+----------+
| Sengers | NULL |
+ ----------+----------+
```

Met `is null` vind je alle lege velden.

De omgekeerde select kan ook handig zijn. In onderstaand voorbeeld worden alle docenten met een telefoon weergegeven:

```
select doc_naam , telefoon from docent where not telefoon is null ;
+ ------------+------------+
| doc_naam | telefoon |
+ ------------+------------+
| Witlok | 071 - 123378 |
| Hooymayers | 076 - 442786 |
| Grond | 013 - 426786 |
| Peters | 01620 - 3429 |
| Mol | 076 - 227788 |
+ ------------+------------+
```

Met `not` voor de veldnaam-operator-waarde ( `telefoon is null` ) wordt de omgekeerde selectie getoond.

## Distinct

Als je een overzicht wilt opvragen van de verschillende woonplaatsen van de cursisten dan kun je de volgende query gebruiken:

```
select plaats from cursist ;
```

```
+------------+ | plaats | +------------+ | Made |
| Oosterhout |
| Goirle |
| Breda |
| Dronten |
| Dronten | +------------+
```

Zoals je ziet krijg je ook dubbele waarden. Er zijn meerdere cursisten die uit Dronten komen. Je kunt alleen unieke waarden opvragen door de dubbele waarnden te filteren met `distinct` .

```
select distinct plaats from cursist ;
```

```
+------------+ | plaats | +------------+ | Made |
| Oosterhout |
| Goirle |
| Breda |
| Dronten | +------------+
```

Dronten komt nog maar 1 keer voor in de uitvoer.

## Oefeningen

- Geef de query voor een overzicht van de naam en roepnaam van alle cursisten die in Oosterhout wonen.
- Geef de query voor een overzicht van het cursistnummer en de roepnaam van alle cursisten die niet in Oosterhout wonen.
- Geef de query voor een overzicht van alle cursisten die vrouw zijn.
- Geef de query voor een overzicht van alle cursisten die niet man zijn. (dit is een andere query dan de vorige vraag, maar met hetzelfde resultaat)
- Geef de query voor een overzicht van alle cursisten die in Breda wonen en vrouw zijn.
- Geef de query voor een overzicht van alle cursisten die in Oosterhout of Made wonen.
- Geef de query voor een overzicht van alle plaatsen waar cursussen worden gegeven.

### Onderwerpen

- [Gegevens filteren](#gegevens-filteren)
- [LIKE](#like)
- [Filters combineren](#filters-combineren)
- [IS NULL](#is-null)
- [Distinct](#distinct)
- [Oefeningen](#oefeningen)
### Pagina's

[Introductie](/git/introductie)

[Git en github](/git/git-en-github)

[Git branches](/git/git-branches)

[Conflicten](/git/conflicten)

[Introductie](/git/introductie)

[Git en github](/git/git-en-github)

[Git branches](/git/git-branches)

[Conflicten](/git/conflicten)

# Versiebeheer met Git

## Conflicten

### Samenwerken

Het samenvoegen van bestanden met collega's is niet altijd even makkelijk. Je doet natuurlijk je best om zo goed mogelijk taken te verdelen. De kans dat je elkaars bestanden bewerkt is daarmee zo klein mogelijk. Toch kun je niet altijd uitsluiten dat je samen aan hetzelfde bestand hebt gewerkt.

### Niet in sync met github.com

In Laravel hebben bijvoorbeeld veel ontwikkelaars met 'web.php' of 'api.php' te maken. Je maakt daar routes aan naar de verschillende controllers. Dit kan voor conflicten zorgen.

### Samen dezelfde bestanden bewerken

Om conflicten op te lossen moet je begrijpen dat git werkt met versies. Iedere commit is weer een nieuwe versie. Conflicten ontstaan als je een nieuwe versie wil creëren, maar je collega wil dat ook en jullie hebben dezelfde bestanden bewerkt.

Je zult dan toch samen moeten bekijken hoe je de wijzigingen in zo'n bestand samenvoegt.

Hieronder zie je een voorbeeld van een merge-conflict in Visual Studio Code....

Merge conflict in Visual Studio Code

<!-- image -->

- Bij `<<<<<<< HEAD (Current change)` tot aan `=======` zie je de code van je collega.
- Jouw code is de code vanaf `>>>>>>>Test (Incoming change)` Pas het bestand aan zodat alleen de gewenste code nog overblijft
    - Alleen jouw code
    - Alleen de code van je collega, of
    - De code van jullie beide
- Commit je code en push opnieuw naar github.com

## Niet in sync met github.com

Een andere reden voor conflicten is dat je bent vergeten om de laatste wijzigingen in een github repository op te halen. Jouw lokale repository is daardoor niet meer in sync met de laatste wijzigingen op github. Dit is vaak op te lossen met een 'git pull'-commando. Daarna kun je je nieuwe wijzigingen weer committen en pushen naar github.

```
error : failed to push some refs to 'github.com:edutorial/the-cook-book.git' hint : Updates were rejected because the remote contains work that you do hint : not have locally . This is usually caused by another repository pushing
hint : to the same ref . You may want to first integrate the remote changes
hint : ( e . g . , 'git pull ...' ) before pushing again . hint : See the 'Note about fast-forwards' in 'git push --help' for details .
```

## Niet de juiste bestanden in de stage

Het komt ook wel voor dat je `git add .` hebt gedaan. De hele vendor-map is per ongeluk meegekomen. Wat nu? In dat geval kun je nog terug met:

```
# git status geeft weer welke bestanden zijn opgenomen in de stage git status # git reset verwijdert alle bestanden uit de stage git reset
```

Je verwijdert dan de bestanden uit de stage en je kunt je .gitignore bestand nog in orde maken of een selectie maken uit de files die je uiteindelijk wil committen.

### Onderwerpen

- [Conflicten](#conflicten)
- [Niet in sync met github.com](#niet-in-sync-met-github.com-1)
- [Niet de juiste bestanden in de stage](#niet-de-juiste-bestanden-in-de-stage)
### Pagina's

[Introductie](/html/introductie)

[Starten met HTML](/html/starten-met-html)

[HTML structuur](/html/html-structuur)

[Veel voorkomende tags](/html/veel-voorkomende-tags)

[Bestanden beheren](/html/bestanden-beheren)

[Eerste website](/html/eerste-website)

[Tabellen](/html/tabellen)

[Afbeeldingen aanpassen](/html/afbeeldingen-aanpassen)

[Formulieren](/html/formulieren)

[Website vanaf schets](/html/website-vanaf-schets)

[Hosting](/html/hosting)

[Tot slot](/html/tot-slot)

[Introductie](/html/introductie)

[Starten met HTML](/html/starten-met-html)

[HTML structuur](/html/html-structuur)

[Veel voorkomende tags](/html/veel-voorkomende-tags)

[Bestanden beheren](/html/bestanden-beheren)

[Eerste website](/html/eerste-website)

[Tabellen](/html/tabellen)

[Afbeeldingen aanpassen](/html/afbeeldingen-aanpassen)

[Formulieren](/html/formulieren)

[Website vanaf schets](/html/website-vanaf-schets)

[Hosting](/html/hosting)

[Tot slot](/html/tot-slot)

# HTML 5

## Veel voorkomende tags

Een aantal tags die je veel tegenkomt zijn bijvoorbeeld:

h1...h6, body, div, p, br, ul, ol, nav, img, a, en main. Deze tags worden hier behandeld.

# Dit is een h1 tag

## dit is een h2 tag

### dit is een h3 tag

#### dit is een h4 tag

##### dit is een h5 tag

###### dit is een h6 tag

De &lt;p&gt;-tag staat voor paragraaf Een &lt;div&gt; is een element waarin je afbeeldingen of tekst kun insluiten. Een &lt;br&gt; is een 'break'. Hiermee ga je naar de volgende regel. Een &lt;ul&gt; staat voor unordered list die weer bestaat uit &lt;li&gt;-elementen:

- Dit is een unordered
- list. Dat zie je aan die bolletjes
- voor de tekst.

```
< ul > < li > Dit is een unordered </ li > < li > list. Dat zie je aan de bolletjes </ li > < li > voor de tekst. </ li >
</ ul >
```

Een &lt;ol&gt; is een ordered list die weer bestaat uit &lt;li&gt;-elementen:

1. Een ordered list is genummerd
2. of oplopend geletterd.

```
< ol > < li > Dit is een ordered list </ li > < li > Dat zie je aan de nummertjes </ li > < li > voor de tekst. </ li >
</ ol >
```

&lt;nav&gt; en &lt;main&gt; zijn elementen die redelijk nieuw zijn (sinds HTML5).

Ze hebben dezelfde functie als een &lt;div&gt;-element, maar de naam geeft ook aan waar ze voor zijn.

&lt;nav&gt; staat voor navigatie en &lt;main&gt; staat voor het hoofdgedeelte waarin de content wordt weergegeven.

Met de &lt;a&gt;-tag kun je links maken. Een link verwijst naar een andere webpagina.

Bij een link tag moet je ook weten naar welke website je wilt verwijzen. Dit kun je doen met een attribuut.

```
< a href = " https://www.apple.com " > Deze link gaat naar de apple website </ a >
```

In dit geval is &lt;a&gt; de tag voor een link en "href" is het attribuut waarmee aangegeven wordt welke webpagina wordt geladen.

Bij afbeeldingen werkt het vergelijkbaar. Een afbeelding wordt geladen met de &lt;img&gt;-tag. De plek waar de afbeelding zich bevindt wordt aangegeven met het src-attribuut.

```
< img src = " https://images.app.goo.gl/cqRE85p2eDBYThi49 " >
```

App zonder copyright

<!-- image -->

Een link of afbeelding waarvan het src-attribuut start met `https://` is een absolute link. De afbeelding of pagina staat op een vaste plaats op internet.

Er zijn ook relatieve links. Die beginnen niet met `https://` . Bijvoorbeeld

```
< img src = " plaatjes/aap.jpg " >
```

De verwijzing is relatief omdat het plaatje `aap.jpg` ten opzichte van de html-pagina vanwaar het wordt opgevraagd wordt aangeduid met `plaatjes/aap.jp` . Dit betekent dat het plaatje 'aap.jpg' in de map plaatjes is te vinden. De map plaatjes staat in dezelfde map als het html-bestand.

```
website | -- plaatjes | -- plaatje.jpg | -- index.html
```

### Onderwerpen

- [Veel voorkomende tags](#veel-voorkomende-tags)
- [dit is een h2 tag](#dit-is-een-h2-tag)
### Pagina's

[Introductie](/php/introductie)

[PHP code maken](/php/php-code-maken)

[PHP variabelen](/php/php-variabelen)

[Condities](/php/condities)

[Tekstbewerkingen](/php/tekstbewerkingen)

[Loops](/php/loops)

[Formulieren](/php/formulieren)

[Sessions](/php/sessions)

[Functions](/php/functions)

[Opdracht Pokerio](/php/opdracht-pokerio)

[Opdracht Casino](/php/opdracht-casino)

[Proeftoetsen](/php/proeftoetsen)

[Toets](/php/toets)

[Hertoets](/php/hertoets)

[Introductie](/php/introductie)

[PHP code maken](/php/php-code-maken)

[PHP variabelen](/php/php-variabelen)

[Condities](/php/condities)

[Tekstbewerkingen](/php/tekstbewerkingen)

[Loops](/php/loops)

[Formulieren](/php/formulieren)

[Sessions](/php/sessions)

[Functions](/php/functions)

[Opdracht Pokerio](/php/opdracht-pokerio)

[Opdracht Casino](/php/opdracht-casino)

[Proeftoetsen](/php/proeftoetsen)

[Toets](/php/toets)

[Hertoets](/php/hertoets)

# Starten met PHP

## Condities

## Wat ga je leren

- Je leert hoe je code uit kunt laten voeren als er wordt voldaan aan een conditie.
- Je leert de volgende code elementen
    - if statement
    - ternary operator
    - switch statement.

## Het if-statement

Met het if-statement kun je een conditie inbouwen die bepaalt welke code uitgevoerd moet worden.

```
<?php $a = 6 ;
$b = 7 ;
if ( $a > $b ) { //voer deze code uit als het waar is;
} else { //voer deze code uit als het niet waar is;
}
```

#### Opdracht 4.0

Met de functie `in_array('10', $mijnarray)` kun je controleren of het getal `10` in de array `$mijnarray` voorkomt.

Maak een conditie waarin je controleert of 'appel' voorkomt in een array met fruit.

De code geeft "appel komt wel degelijk voor in de array" op het scherm, maar als je de appel uit de array fruit verwijderd zie je "Er is geen appel in de array!"

```
$fruit = [ "appel" , "banaan" , "meloen" ] ;
if ( in_array ( ... , ... ) ) { echo "appel komt wel degelijk voor in de array" ;
} ... . . { echo ... ... .
}
```

Je kunt condities ook combineren met '&amp;&amp;' en '||'. '&amp;&amp;' betekent dat je twee of meer condities wilt combineren. Alle condities moeten dan 'waar' zijn. Met '||' kun je eveneens twee of meer condities combineren. Dan geldt dat 1 van de condities 'waar' moet zijn.

```
$cijfer = - 11 ;
// && betekent "en"! Beide condities moeten "waar" zijn.
if ( $cijfer < 5.5 && $cijfer > 0 ) { $waardering = "onvoldoende" ;
} elseif ( $cijfer >= 5.5 && $cijfer <= 10 ) { $waardering = "voldoende" ;
} else { $waardering = "niet valide!" ;
}
echo $waardering ;
// Twee strepen || betekent "of"
if ( $cijfer > 5.5 || $cijfer < 4.5 ) { echo "Je cijfer is groter dan 5.5. of kleinder dan 4.5" ;
}
```

#### Opdracht 4.1

Een rondvaartboot op de Seine in Parijs heeft speciale tarieven voor mensen die een tochtje willen maken.

- Normaal kost een kaartje 12 euro
- Baby's kunnen gratis mee
- Kinderen 3 t/m 16 jaar krijgen 50% korting
- Ouderen 65+ krijgen 25% korting

Maak een programma in PHP met een variable voor een leeftijd Het programma berekent de prijs die betaald moet worden voor een tochtje Maak gebruik gebruik van een 'if'- 'else'-constructie om het juiste bedrag te berekenen.

Voer onderstaand testplan uit:

|   leeftijd | bedrag   | resultaat   |
|------------|----------|-------------|
|         15 | 6 euro   | ?           |
|          2 | gratis   | ?           |
|         24 | 12 euro  | ?           |
|         66 | 9 euro   | ?           |

### Ternary operator

Het if-statement kun je ook nog verkort weergeven.

Als de leeftijd groter is dan 65 dan wordt er 25% korting gegeven op het tarief.

Als de leeftijd niet groter is dan 65 dan wordt het volledige tarief in rekening gebracht.

Met de ternary-operator werkt dit zoals hieronder weergegeven:

```
( $leeftijd > 65 ) ? $tarief - ( 0 , 25 * $tarief ) : $tarief ;
```

#### Opdracht 4.2

Voor een toets geldt de volgende cesuur ( = welke cijfer je krijgt bij een aantal gescoorde punten)

| Aantal punten   | 0   | 1   | 2   | 3   | 4   | 5   | 6   | 7   | 8   | 9   | 10   | 11   | 12   | 13   | 14   | 15   | 16   | 17   |
|-----------------|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|------|------|------|------|------|------|------|------|
| Cijfer          | 1,0 | 1,6 | 2,1 | 2,6 | 3,2 | 3,7 | 4,2 | 4,8 | 5,3 | 5,8 | 6,3  | 6,9  | 7,4  | 7,9  | 8,5  | 9,0  | 9,5  | 10,0 |

Laat het programma berekenen of opzoeken wat je cijfer is bij het behalen van een willekeurig aantal punten. Je laat op het scherm weergeven of je een voldoende of een onvoldoende hebt behaald. TIP: Kijk bij het onderdeel variabelen hoe je waarden uit een array op kunt vragen!

```
<?php $cesuur = array ( 1.0 , 1.6 , 2.1 ... ... . ) ; $aantal_punten = 12 ; $cijfer = ... . . $if ( ... . ) { } else { }
?>
```

### Onderwerpen

- [Condities](#condities)
- [Wat ga je leren](#wat-ga-je-leren)
- [Het if-statement](#het-if-statement)
### Pagina's

[Introductie](/php2/introductie)

[PHP en MySQL](/php2/php-en-mysql)

[CRUD applicatie](/php2/crud-applicatie)

[Werken met bestanden](/php2/werken-met-bestanden)

[OO Programmeren](/php2/oo-programmeren)

[Access Modifiers](/php2/access-modifiers)

[Inheritance](/php2/inheritance)

[Project Gallery](/php2/project-gallery)

[Interfaces](/php2/interfaces)

[MVC](/php2/mvc)

[Composer](/php2/composer)

[Radiostation Kraeken](/php2/radiostation-kraeken)

[Opdracht top-10 app](/php2/opdracht-top-10-app)

[Introductie](/php2/introductie)

[PHP en MySQL](/php2/php-en-mysql)

[CRUD applicatie](/php2/crud-applicatie)

[Werken met bestanden](/php2/werken-met-bestanden)

[OO Programmeren](/php2/oo-programmeren)

[Access Modifiers](/php2/access-modifiers)

[Inheritance](/php2/inheritance)

[Project Gallery](/php2/project-gallery)

[Interfaces](/php2/interfaces)

[MVC](/php2/mvc)

[Composer](/php2/composer)

[Radiostation Kraeken](/php2/radiostation-kraeken)

[Opdracht top-10 app](/php2/opdracht-top-10-app)

# PHP Object georiënteerd

## Werken met bestanden

In php kun je de inhoud van een bestand toevoegen aan de inhoud van een ander bestand. Dit is vooral handig als je dezelfde code op verschillende plaatsen in je applicatie wilt gebruiken.

Een databaseconnectie wil je vaak op meerdere pagina's gebruiken. Om te voorkomen dat je op meerdere plekken in je applicatie de gegevens voor je server en gebruiker opnieuw in moet typen, kun je gebruik maken van een include:

```
//Databaseconnectie in bestand db.php
$dbc = new PDO ( 'mysql:hostname=localhost;dbname=test' , 'root' , '' ) ;
```

Je kunt met include (of require) het bestand db.php opnemen in een ander bestand:

```
include ( 'db.php' )
// Overzicht met gebruikers (overzicht.php)
$query = $dbc -> prepare ( "select * from user" ) ;
```

Door include te gebruiken wordt de code uit db.php toegevoegd aan de code in overzicht.php. Hierdoor is ook de variabele $dbc in overzicht.php beschikbaar! Include() wordt ook gebruikt om bijv. de layout van een pagina te kunnen hergebruiken:

```
<!-- layout.html -->
<! DOCTYPE html >
< html > < head > < link rel = " stylesheet " href = " css/stijl.css " > < title > <?= $html['title'] ?> </ title > </ head > < body > < h1 > <?= $html['heading'] ?> </ h1 > < p > <?= $html['tekst'] ?> </ p > </ body >
</ html >
```

```
Overigens: <?= $var ?> is hetzelfde als <?php echo $var ?>
```

De pagina in php....

```
<?php $html = array ( 'title' => 'Sportnieuws' , 'heading' => 'Koeman niet bang voor Clásico' 'text' => 'FC Barcelona-trainer Ronald Koeman leeft niet met angst en beven toe naar de Clásico tegen Real Madrid. Volgens Spaanse media zijn veel supporters van de Spaanse grootmacht pessimistisch over de kansen van het tegenvallende FC Barcelona in de derby met Real, die zondag op het programma staat.' ) ;
include ( 'layout.html' ) ;
```

Zo kun je dezelfde pagina-layout voor meerdere artikelen gebruiken.

### Onderwerpen

- [Werken met bestanden](#werken-met-bestanden)
### Pagina's

[Introductie](/python/introductie)

[Python installeren](/python/python-installeren)

[Werkwijze](/python/werkwijze)

[Variabelen](/python/variabelen)

[Berekeningen](/python/berekeningen)

[Tekstfuncties](/python/tekstfuncties)

[Lists](/python/lists)

[Input functions](/python/input-functions)

[Loops en lists](/python/loops-en-lists)

[Condities](/python/condities)

[Werken met tekst](/python/werken-met-tekst)

[Foutafhandeling](/python/foutafhandeling)

[Functions](/python/functions)

[Modules](/python/modules)

[PyPi](/python/pypi)

[Projectopdrachten](/python/projectopdrachten)

[Introductie](/python/introductie)

[Python installeren](/python/python-installeren)

[Werkwijze](/python/werkwijze)

[Variabelen](/python/variabelen)

[Berekeningen](/python/berekeningen)

[Tekstfuncties](/python/tekstfuncties)

[Lists](/python/lists)

[Input functions](/python/input-functions)

[Loops en lists](/python/loops-en-lists)

[Condities](/python/condities)

[Werken met tekst](/python/werken-met-tekst)

[Foutafhandeling](/python/foutafhandeling)

[Functions](/python/functions)

[Modules](/python/modules)

[PyPi](/python/pypi)

[Projectopdrachten](/python/projectopdrachten)

# Python basis

## Tekstfuncties

Een function of methode is een actie die je kunt uitvoeren op een stukje data. Je kunt bijvoorbeeld in een stukje tekst automatisch alle woorden met een hoofdletter wil laten beginnen. Hiervoor gebruik je de methode title()

```
stukje_tekst = "dit is een stukje tekst"
print ( stukje_tekst . title ( ) )
# output: Dit Is Een Stukje Tekst
```

Je kunt ook alle letters hoofletters maken...

```
print ( stukje_tekst . upper ( ) )
# output: DIT IS EEN STUKJE TEKST
```

... of juist weer kleine letters....

```
print ( stukje_tekst . lower ( ) )
# output: dit is een stukje tekst
```

## Variabelen en functies

Je kunt ook variabelen printen en aanpassen.

```
fname = "ariane" lname = "grande" fullname = f" { fname } { lname } "
print ( fullname . title ( ) )
# output: Ariane Grande
```

De letter f bij fullname staat voor format.  Met format kun je variabelen en tekst door elkaar gebruiken. Aan `fullname` wordt nu de string "ariane grande" toegekend. Door de title-methode krijgen alle woorden een hoofdletter aan het begin.

## Gedoe met aanhalingstekens

Aanhalingstekens heb je in 2 smaken `'` en `"` . Je gebruikt ze vaak in teksten, maar ze worden ook gebruikt om aan python aan te geeven dat een string ergens begint of eindigt.

```
# Dit kan wel... kroegnaam = "The World's Best Place to Be"
print ( kroegnaam )
# Maar dit kan niet.... kroegnaam = 'The World' s Best Place to Be' print ( kroegnaam )
```

Je kunt best gebruik maken van aanhalingstekens in een string, maar gebruik dan niet dezelfde aanhalingstekens om een string te beginnen en te eindigen.

Soms ontkom je er niet aan. Je kunt dan een \ voor een speciaal karakter (bijv. een aanhalingsteken) zetten...

```
# Zo kan het ook.... kroegnaam = 'The World\'s Best Place to Be'
print ( kroegnaam )
```

Een zogenaamd escape-karakter \ heeft dus een speciale functie in python. Je kunt een escape-karakter ook printen...

```
# Zo kan het ook....
# locatie = "C:\python\mapje wordt dan" locatie = "C:\\python\\mapje"
print ( locatie )
#output C:\python\mapje
```

Door een escape-karakter \ voor een karakter met een speciale betekenis te zetten, acteert het weer als een gewoon karakter.

In teksten heb je ook te maken met karakters die je niet kunt zien! Denk aan een karakter om naar de volgende regel te gaan of een tab. In python kun je deze karakters wel gebruiken. Een volgende-regel of next-line charakter is een `\n` . Een tab wordt aangeduid met een `\t` .

```
eerste = "Deze tekst staat op de eerste regel" tweede = "Deze tekst staat op de tweede regel"
print ( f" { eerste } \n { tweede } " )
#output Deze tekst staat op de eerste regel
Deze tekst staat op de tweede regel
```

## Berekeningen met tekst

Met teksten kun je natuurlijk niet echt rekenen, maar python neemt berekeningen wel serieus. Bekijk onderstaande code maar eens:

```
mijn_tekst = "***"
print ( mijn_tekst * 2 )
#output is twee keer zoveel sterren!!
** ** **
```

```
mijn_tekst = "***"
print ( mijn_tekst + mijn_tekst )
#output is twee keer zoveel sterren!!
** ** **
```

Je kunt niet alle bewerkingstekens gebruiken. Je kunt tekst niet delen en teksten van elkaar aftrekken werkt ook niet.

## Opdrachten

De opdrachten bij dit hoofdstuk vind je op [github](https://github.com/DeltionICT/python_basis/tree/main/opdrachten/tekstfuncties)

### Onderwerpen

- [Tekstfuncties](#tekstfuncties)
- [Variabelen en functies](#variabelen-en-functies)
- [Gedoe met aanhalingstekens](#gedoe-met-aanhalingstekens)
- [Berekeningen met tekst](#berekeningen-met-tekst)
- [Opdrachten](#opdrachten)
### Pagina's

[Introductie](/css/introductie)

[Starten met CSS](/css/starten-met-css)

[Classes en Ids](/css/classes-en-ids)

[Boxmodel](/css/boxmodel)

[Units en maten](/css/units-en-maten)

[Fonts](/css/fonts)

[Display en position](/css/display-en-position)

[Flexbox](/css/flexbox)

[CSS Grid](/css/css-grid)

[Media Queries](/css/media-queries)

[Projecten](/css/projecten)

[Introductie](/css/introductie)

[Starten met CSS](/css/starten-met-css)

[Classes en Ids](/css/classes-en-ids)

[Boxmodel](/css/boxmodel)

[Units en maten](/css/units-en-maten)

[Fonts](/css/fonts)

[Display en position](/css/display-en-position)

[Flexbox](/css/flexbox)

[CSS Grid](/css/css-grid)

[Media Queries](/css/media-queries)

[Projecten](/css/projecten)

# CSS

## Units en maten

Je kunt op meerdere manieren maten definiëren met CSS.

Je kunt werken met vaste waarden (zoals pixels)

Je kunt werken met relatieve waarden (zoals een percentage)

Welke maateenheid je kiest hangt  af van wat je wil bereiken.

Op het Mozilla Developer Network vind je het complete overzicht over maten en waarden.

Hieronder heb ik de belangrijkste uitgelicht.

**Vaste waarden** Er zijn meerdere mogelijkheden, maar vaste waarden worden meestal weergegeven in pixels (px). Je beeldscherm is opgebouwd uit kleine puntjes. Een waarde van 1 px komt overeen met 1 punt van je beeldscherm.

Je zult ook merken dat een 4k beeldscherm een website kleiner weergeeft dan een full HD scherm van dezelfde grootte.

Bij een 4k scherm staan de beeldpunten dichter bij elkaar.

**Relatieve waarden** Soms wil je dat elementen vanzelf meeschalen als je bijvoorbeeld een venster groter maakt. Hieronder zie je de maateenheden en de relatie die ze hebben met omliggende elementen.

| Maateenheid   | Relatief tot..                                                                                                                                                                                                                                                                                                                                                                  |
|---------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| em            | Deze eenheid wordt meestal gebruikt voor lettergrootte. Bij gebruik van em is de lettergrootte relatief aan de lettergrootte van het omliggende element. Je kunt bijvoorbeeld de lettergrootte voor een <div> instellen op 16 pixels. De tekst van een element in die <div> (bijv. <p>) met een waarde van 1 em is zodoende ook 16 pixels. of bij 1.5 em =  1.5 x 16px = 24 px. |
| rem           | De rem-eenheid is te vergelijken met em, maar nu is de waarde afhankelijk van een vaste waarde in het root-element.                                                                                                                                                                                                                                                             |
| %             | Percentage relatief tot omliggende element.                                                                                                                                                                                                                                                                                                                                     |
| vw            | 1% van de viewport. De viewport is vergelijkbaar met de grootte van het venster                                                                                                                                                                                                                                                                                                 |
| vh            | 1% van de hoogte van de viewport.                                                                                                                                                                                                                                                                                                                                               |

Op codepen kun je uitproberen wat onderstaande code doet...

```
< style > :root { font-size : 16px ; } .px,
		.vw,
		.em { background-color : cyan ; border : 1px solid blue ; margin : 10px ; } .px { font-size : 2rem ; width : 200px ; } .vw { width : 10vw ; } .em { width : 10em ; } </ style > < h3 > Maten en units in css </ h3 > < div class = " vw " > Deze is 10vw breed. </ div > < div class = " em " > Deze is 10em breed </ div > < div class = " px " > deze is 200px breed en de tekst is 2rem </ div >
```

### Onderwerpen

- [Units en maten](#units-en-maten)
### Pagina's

[Introductie](/dbo/introductie)

[Wat is een database](/dbo/wat-is-een-database)

[Onderdelen van een database](/dbo/onderdelen-van-een-database)

[Hoe werkt een database](/dbo/hoe-werkt-een-database)

[Informatie analyse](/dbo/informatie-analyse)

[Relationeel model](/dbo/relationeel-model)

[Normaliseren](/dbo/normaliseren)

[Bloemenzaak](/dbo/bloemenzaak)

[Reminder](/dbo/reminder)

[DeeBee Train](/dbo/deebee-train)

[Voorbeelden](/dbo/voorbeelden)

[EasyTiger Patio](/dbo/easytiger-patio)

[Introductie](/dbo/introductie)

[Wat is een database](/dbo/wat-is-een-database)

[Onderdelen van een database](/dbo/onderdelen-van-een-database)

[Hoe werkt een database](/dbo/hoe-werkt-een-database)

[Informatie analyse](/dbo/informatie-analyse)

[Relationeel model](/dbo/relationeel-model)

[Normaliseren](/dbo/normaliseren)

[Bloemenzaak](/dbo/bloemenzaak)

[Reminder](/dbo/reminder)

[DeeBee Train](/dbo/deebee-train)

[Voorbeelden](/dbo/voorbeelden)

[EasyTiger Patio](/dbo/easytiger-patio)

# Database ontwerp

## Informatie analyse

### Bepalen welke informatie relevant is

#### Functioneel ontwerp vertalen naar technisch ontwerp

### Zelfstandige naamwoorden

- Functionaliteit vertalen naar een database

### Welke informatie opslaan

- Vaste gegevens
- Berekende gegevens
- Elementaire gegevens

### Normaliseren

- Bepalen welke tabellen en velden nodig zijn

### Onderwerpen

- [Informatie analyse](#informatie-analyse)
### Pagina's

[Introductie](/dbq/introductie)

[Installeren](/dbq/installeren)

[Postgresql](/dbq/postgresql)

[Eenvoudige queries](/dbq/eenvoudige-queries)

[Gegevens filteren](/dbq/gegevens-filteren)

[CRUD](/dbq/crud)

[Database maken](/dbq/database-maken)

[Aggregatie functies](/dbq/aggregatie-functies)

[Tabellen combineren](/dbq/tabellen-combineren)

[Permissies](/dbq/permissies)

[CSV bestanden importeren](/dbq/csv-bestanden-importeren)

[Introductie](/dbq/introductie)

[Installeren](/dbq/installeren)

[Postgresql](/dbq/postgresql)

[Eenvoudige queries](/dbq/eenvoudige-queries)

[Gegevens filteren](/dbq/gegevens-filteren)

[CRUD](/dbq/crud)

[Database maken](/dbq/database-maken)

[Aggregatie functies](/dbq/aggregatie-functies)

[Tabellen combineren](/dbq/tabellen-combineren)

[Permissies](/dbq/permissies)

[CSV bestanden importeren](/dbq/csv-bestanden-importeren)

# Database queries

## CRUD

CRUD staat voor CReate, Update en Delete. Het toevoegen, aanpassen of verwijderen van records uit een tabel. Stel dat er nieuwe cursist zich heeft aangemeld. De cursist moet worden toegevoegd aan de tabel `cursist` .

## Records toevoegen

Om records toe te kunnen voegen aan de tabel moet helder zijn wat de structuur van de tabel is.

Hieronder worden de velden weergegeven met hun eigenschappen. Zo kun je zien dat de postcode van het type

`varchar` moet zijn en maximaal 7 karakters mag hebben. `varchar` staat voor variabel aantal karakters. In de kolom 'Null' staat bij ieder veld 'YES'. Dit betekent dat dit veld leeg gelaten mag worden. Het is dus niet nodig om alle gegevens te gebruiken voor het aanmaken van een nieuwe cursist!

```
show fields from cursist ;
+ -----------+-------------+------+-----+---------+-------+
| Field | Type | Null | Key | Default | Extra |
+ -----------+-------------+------+-----+---------+-------+
| cursistnr | varchar ( 4 ) | YES | | NULL | |
| naam | varchar ( 25 ) | YES | | NULL | |
| roepnaam | varchar ( 25 ) | YES | | NULL | |
| straat | varchar ( 25 ) | YES | | NULL | |
| postcode | varchar ( 7 ) | YES | | NULL | |
| plaats | varchar ( 25 ) | YES | | NULL | |
| geslacht | varchar ( 1 ) | YES | | NULL | |
| geb_datum | date | YES | | NULL | |
+ -----------+-------------+------+-----+---------+-------+
```

Stel 'Kees Stofman' moet worden toegevoegd. Van 'Kees' is zijn naam, zijn postcode en plaats bekend...

```
insert into cursist ( cursistnr , roepnaam , postcode , plaats ) values ( 92 , 'Kees' , '4889 HJ' , 'Rotterdam' ) ; Query OK , 1 row affected ( 0 , 00 sec )
```

Met `insert into cursist` wordt aangegeven dat er een record toegevoegd gaat worden aan de tabel 'cursist'. Tussen aanhalingstekens volgen dan de veldnamen waar waarden voor beschikbaar zijn. De waarden die moeten worden toegevoegd staan tussen haakjes achter values. Ze corresponderen met de positie van de velden.

## Records updaten

Stel dat inmiddels de geboortedatum van Kees bekend is. Het record van Kees wordt op de volgende manier aangepast.

```
update cursist set geb_datum = '1999-03-22' where cursistnr = 92 ; Query OK , 1 row affected ( 0 , 00 sec )
Rows matched : 1 Changed: 1 Warnings : 0
```

Met `update cursist` wordt aangegeven dat het om de tabel cursist gaat. Met `set geb_datum = '1999-03-22'` wordt aangegeven welk veld aangepast moet worden. Gelukkig heeft Kees ook een uniek cursistnummer gekregen zo is precies bekend welke 'Kees' aangepast moet worden. Je kunt meerdere records tegelijk aanpassen, dus zorg ervoor dat de where-clause klopt! Zonder where-clause wordt van alle records in de tabel de geboortedatum aangepast.

PS: De where-clause is het gedeelte van de query dat na

`where` komt.

## Records verwijderen

Om een record te kunnen verwijderen is weer een unieke waarde nodig zoals 'cursistnr'. Met cursistnr wordt aangegeven welk record precies verwijdert moet worden.

```
delete from cursist where cursistnr = 92 ; Query OK , 1 row affected ( 0 , 00 sec ) ` ` `
```

## Oefeningen

- Maak een nieuwe database aan met de naam 'reisbureau' en voer de queries uit van [dit sql-bestand](https://static.edutorial.nl/projecten/reisbureau_001.sql) .
- Geef de query om alle tabellen in de database 'reisbureau' weer te gegeven
- Voeg 2 nieuwe klanten toe aan de tabel 'customers' (je mag de waarden zelf bedenken)
- Geef de query om de eerste 10 boekingen te verwijderen (reservations)
- De klant met id 13 is verhuist naar 'De van der veldensteeg 81' in 'Apeldoorn'. Pas het record aan en geef de query om het record weer te geven. Controleer of de gegevens correct zijn.

### Onderwerpen

- [CRUD](#crud)
- [Records toevoegen](#records-toevoegen)
- [Records updaten](#records-updaten)
- [Records verwijderen](#records-verwijderen)
- [Oefeningen](#oefeningen)
### Pagina's

[Introductie](/dbq/introductie)

[Installeren](/dbq/installeren)

[Postgresql](/dbq/postgresql)

[Eenvoudige queries](/dbq/eenvoudige-queries)

[Gegevens filteren](/dbq/gegevens-filteren)

[CRUD](/dbq/crud)

[Database maken](/dbq/database-maken)

[Aggregatie functies](/dbq/aggregatie-functies)

[Tabellen combineren](/dbq/tabellen-combineren)

[Permissies](/dbq/permissies)

[CSV bestanden importeren](/dbq/csv-bestanden-importeren)

[Introductie](/dbq/introductie)

[Installeren](/dbq/installeren)

[Postgresql](/dbq/postgresql)

[Eenvoudige queries](/dbq/eenvoudige-queries)

[Gegevens filteren](/dbq/gegevens-filteren)

[CRUD](/dbq/crud)

[Database maken](/dbq/database-maken)

[Aggregatie functies](/dbq/aggregatie-functies)

[Tabellen combineren](/dbq/tabellen-combineren)

[Permissies](/dbq/permissies)

[CSV bestanden importeren](/dbq/csv-bestanden-importeren)

# Database queries

## Database maken

Tot nu toe heb je steeds gebruik gemaakt van een bestaande database. De queries om de database aan te maken vond je in een sql-bestand. In dit hoofdstuk ga je zelf een database maken.

Stel je moet een database maken voor een bibliotheek. De database bestaat uit 3 tabellen:

- De tabel klanten bestaat uit de volgende velden: `voornaam` , `achternaam` , `emailadres`
- De tabel boeken bestaat uit de velden: `titel` , `jaar` en `hoeveelste druk`
- De tabel uitleen bestaat uit `uitleendatum` , `retourdatum` , `klant_id` , `boek_id`
- Alle tabellen hebben een veld `id` dat tevens de primaire sleutel is.
- De tabel uitleen heeft 2 vreemde sleutels:
    - `klant_id` die refereert naar de primaire sleutel `id` in de tabel klanten
    - en `boek_id` die refereert naar de primaire sleutel `id` in de tabel boeken.

Hieronder zie je het script om de database aan te maken:

```
CREATE DATABASE bibliotheek ;
USE bibliotheek ;
CREATE TABLE klanten ( id INT AUTO_INCREMENT PRIMARY KEY , voornaam VARCHAR ( 50 ) , achternaam VARCHAR ( 50 ) , emailadres VARCHAR ( 100 )
) ;
CREATE TABLE boeken ( id INT AUTO_INCREMENT PRIMARY KEY , titel VARCHAR ( 100 ) , jaar INT , druk INT
) ;
CREATE TABLE uitleengegevens ( id INT AUTO_INCREMENT PRIMARY KEY , uitleendatum DATE , retourdatum DATE , klant_id INT , boek_id INT , FOREIGN KEY ( klant_id ) REFERENCES klanten ( id ) , FOREIGN KEY ( boek_id ) REFERENCES boeken ( id )
) ;
```

#### Uitleg

- In de regel `id INT AUTO_INCREMENT PRIMARY KEY` geef je aan dat je een veld met de naam `id` wilt aanmaken van het type `INT` . `id` is een primaire sleutel. De waarde is een unieke integer die het record identificeert. Met `AUTO_INCREMENT` wordt aangegeven bij ieder nieuw record het `id` automatisch wordt gegenereerd naar het eerst volgende integer.
- Met `VAR_CHAR(50)` wordt aangegeven dat de waarde van het type `string` of `tekst` is. Het mag maximaal 50 karakters bevatten.
- Met `INT` wordt een geheel getal bedoeld
- Met `DATE` gaat het om een datum-veld.
- Onderaan bij uitleen zie je dat de vreemde sleutels `FOREIGN KEY` verwijzen naar de velden id in de klanten- en boekentabel.

## Oefeningen

Voeg onderstaande records toe aan de tabel boeken van de database:

```
+----+----------------------------+------+------+ | id | titel | jaar | druk | +----+----------------------------+------+------+ | 1 | De Avonden | 1947 | 1 |
| 2 | Het Diner | 2009 | 1 |
| 3 | De Ontdekking van de Hemel | 1992 | 1 |
| 4 | De Aanslag | 1982 | 1 | +----+----------------------------+------+------+
```

Voeg onderstaande records toe aan de tabel klanten:

```
+----+----------+------------+--------------------------+ | id | voornaam | achternaam | emailadres | +----+----------+------------+--------------------------+ | 1 | Jan | Jansen | jan.jansen@email.com |
| 2 | Piet | Pietersen | piet.pietersen@email.com |
| 3 | Klaas | Klaassen | klaas.klaassen@email.com |
| 4 | Emma | de Vries | emma.devries@email.com | +----+----------+------------+--------------------------+
```

Voeg onderstaande records toe aan de tabel uitleengegevens:

```
+----+--------------+-------------+----------+---------+ | id | uitleendatum | retourdatum | klant_id | boek_id | +----+--------------+-------------+----------+---------+ | 5 | 2023 -01-01 | 2023 -01-15 | 1 | 1 |
| 6 | 2023 -01-02 | 2023 -01-16 | 2 | 2 |
| 7 | 2023 -01-03 | 2023 -01-17 | 3 | 3 |
| 8 | 2023 -12-29 | 2024 -01-12 | 4 | 4 | +----+--------------+-------------+----------+---------+
```

Maak nu het sql-script voor een database met 3 tabellen:

- Voor een autoverhuurbedrijf moet je een database maken
- De tabel auto's bevat gegevens over het merk, kenteken, kilometerstand en aankoopdatum
- De tabel huurders bevat gegevens zoals voornaam, achternaam, rijbewijsnummer, adres, postcode, plaats en geboortedatum.
- De tabel verhuur bevat gegevens over de auto, de datum van verhuur, de verwachte datum waarop de auto wordt ingeleverd en de huurder.
- Gebruik logische namen voor de naam van velden en denk om primaire en vreemde sleutels!

### Onderwerpen

- [Database maken](#database-maken)
- [Oefeningen](#oefeningen)
### Pagina's

[Introductie](/html/introductie)

[Starten met HTML](/html/starten-met-html)

[HTML structuur](/html/html-structuur)

[Veel voorkomende tags](/html/veel-voorkomende-tags)

[Bestanden beheren](/html/bestanden-beheren)

[Eerste website](/html/eerste-website)

[Tabellen](/html/tabellen)

[Afbeeldingen aanpassen](/html/afbeeldingen-aanpassen)

[Formulieren](/html/formulieren)

[Website vanaf schets](/html/website-vanaf-schets)

[Hosting](/html/hosting)

[Tot slot](/html/tot-slot)

[Introductie](/html/introductie)

[Starten met HTML](/html/starten-met-html)

[HTML structuur](/html/html-structuur)

[Veel voorkomende tags](/html/veel-voorkomende-tags)

[Bestanden beheren](/html/bestanden-beheren)

[Eerste website](/html/eerste-website)

[Tabellen](/html/tabellen)

[Afbeeldingen aanpassen](/html/afbeeldingen-aanpassen)

[Formulieren](/html/formulieren)

[Website vanaf schets](/html/website-vanaf-schets)

[Hosting](/html/hosting)

[Tot slot](/html/tot-slot)

# HTML 5

## Bestanden beheren

Als je een website gaat maken, dan krijg je te maken met veel bestanden.

Denk aan afbeeldingen, html-pagina's en andere media-bestanden.

Het is handig om van te voren na te denken over een mappen structuur.

Maak een map 'website' en maak in die map weer een map 'img'. Gebruik je html-editor om een nieuw bestand met de naam 'index.html' te maken in de map 'website'.

Als het goed is ziet je folder-structuur er zo uit:

```
website | -- img | -- index . html
```

Zoek een willekeurig plaatje (bijv. de aap uit het vorige hoofdstuk) en sla dit op in de map 'img'.

Hernoem de afbeelding naar 'plaatje.jpg'.

Je folder-structuur ziet er nu zo uit:

```
website | -- img | -- plaatje . jpg | -- index . html
```

Maak een website met een titel en een paragraaf Je mag de titel en de tekst in de paragraaf zelf verzinnen. Onder de paragraaf zorg je er voor dat de afbeelding 'plaatje.jpg' wordt weergegeven

Als het goed is ziet je code er ongeveer zo uit.....

```
<! DOCTYPE html >
< html lang = " nl " >
< head > < meta charset = " UTF-8 " > < title > Mijn eerste website met plaatje! </ title >
</ head >
< body > < h1 > Hier een mooie afbeelding! </ h1 > < p > Ik ben echt goed bezig met dat HTML! </ p > < img src = " img/plaatje.jpg " >
</ body >
</ html >
```

## Tips

- Bij het attribuut 'src' in de tag 'img' is gebruik gemaakt van een relatieve verwijzing.
- Er wordt verwezen naar een plek relatief t.o.v. de pagina.
- Vanaf de pagina index.html ga je naar het mapje img en daar vind je 'plaatje.jpg'
- Een absolute verwijzing begint altijd met http of https. Er wordt verwezen naar een plek die niet relatief is aan de pagina.

### Onderwerpen

- [Bestanden beheren](#bestanden-beheren)
- [Tips](#tips)
### Pagina's

[Introductie](/php/introductie)

[PHP code maken](/php/php-code-maken)

[PHP variabelen](/php/php-variabelen)

[Condities](/php/condities)

[Tekstbewerkingen](/php/tekstbewerkingen)

[Loops](/php/loops)

[Formulieren](/php/formulieren)

[Sessions](/php/sessions)

[Functions](/php/functions)

[Opdracht Pokerio](/php/opdracht-pokerio)

[Opdracht Casino](/php/opdracht-casino)

[Proeftoetsen](/php/proeftoetsen)

[Toets](/php/toets)

[Hertoets](/php/hertoets)

[Introductie](/php/introductie)

[PHP code maken](/php/php-code-maken)

[PHP variabelen](/php/php-variabelen)

[Condities](/php/condities)

[Tekstbewerkingen](/php/tekstbewerkingen)

[Loops](/php/loops)

[Formulieren](/php/formulieren)

[Sessions](/php/sessions)

[Functions](/php/functions)

[Opdracht Pokerio](/php/opdracht-pokerio)

[Opdracht Casino](/php/opdracht-casino)

[Proeftoetsen](/php/proeftoetsen)

[Toets](/php/toets)

[Hertoets](/php/hertoets)

# Starten met PHP

## Tekstbewerkingen

Wat ga je leren

- PHP kent een aantal functies waarmee je teksten kunt manipuleren. Je gaat leren hoe je een aantal van deze functies toe kunt passen.
- Tekstfuncties die hier worden besproken zijn:
    - str\_replace()
    - strtolower()
    - substr()
    - trim()

Een overzicht van alle string-functies vind je bijvoorbeeld op [W3Schools](https://www.w3schools.com/php/php_ref_string.asp)

Een toepassing van stringfuncties zie je bijvoorbeeld bij blogs.

Om artikelen op een blog goed vindbaar te maken voor zoekmachines is het slim om de titel van het artikel op te nemen in de url. (kijk maar eens hoe ze dat doen op nu.nl).

Bijvoorbeeld: De titel van een artikel is: Studenten van het deltion ICT lyceum maken toffe app voor bejaarden!

De url naar dit artikel moet worden:

https://www.deltion.nl/blog/studenten-van-het-ict-lyceum-maken-toffe-app-voor-bejaarden. Om deze url te kunnen maken moeten we een paar string-functies gebruiken.

- strtolower() - om alle hoofdletters om te zetten naar 'kleine' letters
- str\_replace() - om alle spaties om te zetten naar een '-'.
- trim() of substr() - om het uitroepteken uit de titel te verwijderen
- We moeten de bewerkte titel aan de basis-url 'https://www.deltion.nl/blog/' plakken.

```
<?php
$tekst = strtolower ( "Studenten van het ICT lyceum maken toffe app voor bejaarden!" ) ;
$tekst = str_replace ( ' ' , '-' , $tekst ) ;
$tekst = trim ( $tekst , "!" ) ;
echo 'https://www.deltion.nl/blog/' , $tekst ;
//Output is: https : //www.deltion.nl/blog/studenten-van-het-ict-lyceum-maken-toffe-app-voor-bejaarden
?>
```

#### Opdracht 5.1

Vul onderstaande code aan met een stringfunctie zodat het begin van de url wordt omgezet van 'http' naar 'https'

```
$tekst = "http://www.apple.nl" ;
// Pas hier de stringfunctie toe;
echo $tekst ;
//Output moet zijn: https://www.apple.com
```

#### Opdracht 5.2

Zorg ervoor dat de puntjes aan het eind en begin van de tekst worden weggelaten

```
$tekst = "...Dit is de tekst..." ;
// Pas hier de stringfunctie toe
echo $tekst ;
//Output moet zijn: Dit is de tekst
```

#### Opdracht 5.3

In  titels zie je soms dat alle woorden een hoofdletter hebben.

Bijvoorbeeld "How The West Was Won".

Zorg ervoor dat je deze title omzet naar "How the west was won".

### Onderwerpen

- [Tekstbewerkingen](#tekstbewerkingen)
### Pagina's

[Introductie](/php2/introductie)

[PHP en MySQL](/php2/php-en-mysql)

[CRUD applicatie](/php2/crud-applicatie)

[Werken met bestanden](/php2/werken-met-bestanden)

[OO Programmeren](/php2/oo-programmeren)

[Access Modifiers](/php2/access-modifiers)

[Inheritance](/php2/inheritance)

[Project Gallery](/php2/project-gallery)

[Interfaces](/php2/interfaces)

[MVC](/php2/mvc)

[Composer](/php2/composer)

[Radiostation Kraeken](/php2/radiostation-kraeken)

[Opdracht top-10 app](/php2/opdracht-top-10-app)

[Introductie](/php2/introductie)

[PHP en MySQL](/php2/php-en-mysql)

[CRUD applicatie](/php2/crud-applicatie)

[Werken met bestanden](/php2/werken-met-bestanden)

[OO Programmeren](/php2/oo-programmeren)

[Access Modifiers](/php2/access-modifiers)

[Inheritance](/php2/inheritance)

[Project Gallery](/php2/project-gallery)

[Interfaces](/php2/interfaces)

[MVC](/php2/mvc)

[Composer](/php2/composer)

[Radiostation Kraeken](/php2/radiostation-kraeken)

[Opdracht top-10 app](/php2/opdracht-top-10-app)

# PHP Object georiënteerd

## OO Programmeren

OO programmeren is een afkorting voor Objectgeoriënteerd programmeren. Deze vorm van programmeren is erg populair geworden omdat het developers een structuur biedt waardoor het mogelijk is om complexe applicaties beheersbaar te maken. Een ander groot voordeel van objectgeoriënteerd programmeren is dat het de mogelijkheid biedt om op een gestructureerde manier code her te gebruiken.

Bijna alle php-frameworks zijn gebaseerd op deze aanpak. Niet allemaal, want je ziet dat populaire CMS-frameworks (zoals Wordpress) een objectgeorienteerde aanpak maar deels omarmen.

## Wat is oo-programmeren

De term objectgeoriënteerd (oo) is afgeleid van het gebruik van zgn. 'objecten' in programmeertalen. Een object is vergelijkbaar met andere typen zoals string, int en array. In een object kun je (net als in een array) meerdere eigenschappen opslaan. Daarnaast kun je in een object ook methoden (=functies) opslaan. Een object heeft dus eigenschappen en het kan een aantal dingen.

Je kunt objecten vergelijken met 'dingen' in de echte wereld. Een 'auto' is een object of een 'fiets'. Een fiets heeft eigenschappen, zoals: kleur en formaat, maar een fiets kan ook van alles: rijden, bellen, remmen, sturen etc.

Een fiets-object ziet er in php zo uit:

```
class Fiets { public string $kleur ; public string $hoogte ; public string $lengte ; public int $snelheid ; public function __construct ( ) { $this -> snelheid = 0 ; // Deze code wordt uitgevoerd bij iedere nieuwe fiets! } public function rijden ( $km_per_uur ) { //code om de fiets te laten rijden.. } public function remmen ( $km_per_uur ) { //code om de fiets te laten stoppen.. } public function snelheidWeergeven ( ) { echo "Je fietst nu " . $this -> snelheid . " km/uur.<br>" ; }
}
$nieuwe_fiets = new Fiets ( ) ;
$nieuwe_fiets -> kleur = "rood" ;
$nieuwe_fiets -> hoogte = "120" ;
//Voila, je hebt een nieuwe fiets!
```

Je maakt een fiets-object door eerst een 'class' te definiëren. Zo kun je meerdere fietsen maken die dezelfde functionaliteit hebben, maar wel een andere kleur of hoogte.

Je kunt kijken hoe snel de fiets gaat:

```
$nieuwe_fiets -> snelheidWeergeven ( ) ;
```

De fiets gaat in eerste instantie 0 km/per uur.

Hieronder wordt er voor gezorgd dat de fiets sneller gaat rijden. Eerst wordt de methode rijden() gemaakt...

```
function rijden ( $km_per_uur ) { //$km_per_uur wordt opgetelt bij de snelheid $this -> snelheid += $km_per_uur ;
}
```

De snelheid wordt aangepast met de methode 'rijden()', daarna wordt de snelheid opnieuw weergegeven...

```
$nieuwe_fiets -> rijden ( 34 ) ;
$nieuwe_fiets -> snelheidWeergeven ( ) ;
//Output: Je fietst nu 34 km/uur.
```

De methode om te remmen werkt precies andersom....

```
function remmen ( $km_per_uur ) { //$km_per_uur wordt afgetrokken van de snelheid if ( $this -> snelheid > $km_per_uur ) { $this -> snelheid -= $km_per_uur ; } else { $this -> snelheid = 0 ; }
}
```

en dan...

```
$nieuwe_fiets -> remmen ( 4 ) ;
$nieuwe_fiets -> snelheidWeergeven ( ) ;
//Output: Je fietst nu 30 km/uur.
```

## This

Je ziet dat er geregeld wordt verwezen naar $this-&gt;snelheid. Het key-word $this verwijst naar het object zelf. Naar variabelen die in de klasse worden gedeclareerd kun je refereren door $this te gebruiken.

## Opdracht voor garagebedrijf MrWheely

Voor autobedrijf 'Mr. Wheely' moet een app worden gebouwd waarmee je het aanbod aan occasions op een website kunt bekijken.

- Maak een php-bestand met de naam 'Auto.php'.
- Maak in Auto.php een class Auto.
- Een Auto heeft de volgende eigenschappen:
    - string Merk
    - string Type
    - string Kleur
    - int Prijs
- Een Auto heeft de volgende methodes:
    - Een constructor die 4 variabelen accepteert voor merk, type, kleur en prijs. `__constructor($merk, $type, $kleur, $prijs)`
    - In de constructor worden de klasse-variabelen geïnitialiseerd.
    - Getter-methodes om de verschillende eigenschappen op te vragen van een auto. (zoals `getPrijs()` )
- Maak een php-bestand met de naam 'AutoOverzicht.php'
- Maak in AutoOverzicht.php een class AutoOverzicht
- Een AutoOverzicht heeft de volgende eigenschappen:
    - array Autos
- Een AutoOverizcht heeft de methodes
    - addAuto()
    - getAutoos()

Gebruik onderstaande code om een aantal auto's toe te voegen aan een AutoOverzicht.

```
$ao -> add ( new Auto ( "BMW" , "316" , "rood" , 27500 ) ;
$ao -> add ( new Auto ( "Audi" , "A8" , "blauw" , 37000 ) ;
$ao -> add ( new Auto ( "Mercedes" , "C200" , "grijs" , 41000 ) ;
$ao -> add ( new Auto ( "Ford" , "Mondeo" , "zwart" , 18700 ) ;
$ao -> add ( new Auto ( "Ford" , "Focus" , "paars" , 14300 ) ;
$ao -> add ( new Auto ( "Volkswagen" , "Tiguan" , "groen" , 22500 ) ;
```

Voeg nieuwe methoden toe aan de AutoOverzicht-class en/of aan de Auto-class om de onderstaande functionaliteit te realiseren.

[Zie hier een voorbeeld van de website van 'Mr Wheely'](https://static.edutorial.nl/oop/wheely/index.php)

## Uitleg en videoplaylist

### Onderwerpen

- [OO Programmeren](#oo-programmeren)
- [Wat is oo-programmeren](#wat-is-oo-programmeren)
- [This](#this)
- [Opdracht voor garagebedrijf MrWheely](#opdracht-voor-garagebedrijf-mrwheely)
- [Uitleg en videoplaylist](#uitleg-en-videoplaylist)
### Pagina's

[Introductie](/python/introductie)

[Python installeren](/python/python-installeren)

[Werkwijze](/python/werkwijze)

[Variabelen](/python/variabelen)

[Berekeningen](/python/berekeningen)

[Tekstfuncties](/python/tekstfuncties)

[Lists](/python/lists)

[Input functions](/python/input-functions)

[Loops en lists](/python/loops-en-lists)

[Condities](/python/condities)

[Werken met tekst](/python/werken-met-tekst)

[Foutafhandeling](/python/foutafhandeling)

[Functions](/python/functions)

[Modules](/python/modules)

[PyPi](/python/pypi)

[Projectopdrachten](/python/projectopdrachten)

[Introductie](/python/introductie)

[Python installeren](/python/python-installeren)

[Werkwijze](/python/werkwijze)

[Variabelen](/python/variabelen)

[Berekeningen](/python/berekeningen)

[Tekstfuncties](/python/tekstfuncties)

[Lists](/python/lists)

[Input functions](/python/input-functions)

[Loops en lists](/python/loops-en-lists)

[Condities](/python/condities)

[Werken met tekst](/python/werken-met-tekst)

[Foutafhandeling](/python/foutafhandeling)

[Functions](/python/functions)

[Modules](/python/modules)

[PyPi](/python/pypi)

[Projectopdrachten](/python/projectopdrachten)

# Python basis

## Berekeningen

Zoals veel andere script- en programmeertalen kun je in python verbluffend goed rekenen. Je kunt natuurlijk optellen, aftrekken, vermenigvuldigen en delen maar er zijn nog een aantal bewerkingen die handig zijn zoals de modulus, machtsverheffen.

Met de modulus bewerking (%) kun je bepalen of een getal deelbaar is door een ander getal. Als het niet deelbaar is de restwaarde de uitkomst

5 % 3 = 2 want als je 5 door 3 deelt dan kan dat 1 keer en hou je 2 over 6 % 3 = 0 want als je 6 door 3 deelt dan kan dat 2 keer en hou je niks over 0.3 % 3 = 0.3 want als je 0.3 deelt door 3 dan kan dat 0 keer en hou je 0.3 over

8.3 % 0.3 = 0.2 want 0.3 x 27 = 8.1 dus hou je 0.2 over.

Machtsverheffen doe je met (**)

2 ** 2 = 4 want 2 tot de macht 2 = 2 x 2 = 4 2 ** 3 = 8 want 2 tot de macht 3 = 2 x 2 x 2 = 8 5 ** 4 = 625 want 5 x 5 x 5 x 5 = 625

Delen is altijd tricky

9 / 3 = 3 19 / 3 = 6.33333333 (float)

21 / 0 = ZeroDivisionError: division by zero

Als je een integer deelt door een andere integer dan kan de uitkomst een float zijn. Python kan niet door 0 delen dus zie een division by zero error op het scherm. Je kunt ook delen en altijd een integer als uitkomst hebben. Je gebruikt dan `//` ipv `/`

9 // 3 = 3 19 // 3 = 6 21 // 0 = ZeroDivisionError: integer division or modulo by zero

## Bewerkingen en prioriteiten

Als je meer dan 2 waarden moet bewerken, dan moet je opletten in welke volgorde de berekening wordt uitgevoerd...

24 / 4 - 3 = 3 en niet 24 (eest delen dan aftrekken) 8 + 16 // 4 = 12 en niet 8 (eerst delen dan optellen)

Je kunt prioriteit afdwingen door haakjes te gebruiken:

(8 + 16) // 4 = 6 en niet 12 (eerst haakjes dan delen)

## Opdrachten

De opdrachten bij dit hoofdstuk staan op...

### Onderwerpen

- [Berekeningen](#berekeningen)
- [Bewerkingen en prioriteiten](#bewerkingen-en-prioriteiten)
- [Opdrachten](#opdrachten)
### Pagina's

[Introductie](/css/introductie)

[Starten met CSS](/css/starten-met-css)

[Classes en Ids](/css/classes-en-ids)

[Boxmodel](/css/boxmodel)

[Units en maten](/css/units-en-maten)

[Fonts](/css/fonts)

[Display en position](/css/display-en-position)

[Flexbox](/css/flexbox)

[CSS Grid](/css/css-grid)

[Media Queries](/css/media-queries)

[Projecten](/css/projecten)

[Introductie](/css/introductie)

[Starten met CSS](/css/starten-met-css)

[Classes en Ids](/css/classes-en-ids)

[Boxmodel](/css/boxmodel)

[Units en maten](/css/units-en-maten)

[Fonts](/css/fonts)

[Display en position](/css/display-en-position)

[Flexbox](/css/flexbox)

[CSS Grid](/css/css-grid)

[Media Queries](/css/media-queries)

[Projecten](/css/projecten)

# CSS

## Fonts

In moderne webapplicaties worden verschillende lettertypen gebruikt. Je kunt lettertypen indelen in 3 categorieën:

- Systeemlettertypen
- Webfonts
- Variable fonts

#### Wat is een lettertype

Een lettertype bestaat uit een verzameling vectorafbeeldingen van letters. Een vectorafbeelding is eigenlijk een soort wiskundige formule waarmee je de vorm van een letter of afbeelding beschrijft. Als je een svg-bestand opent zie je hoe de code voor een vectorafbeelding eruit ziet.

In een tekst maak je heel vaak gebruik van dezelfde afbeeldingen. De letter 'e' komt in deze tekst al tientallen keren voor. Het is voor een computer nogal overbodig om voor iedere letter 'e' uit te rekenen hoe die op het scherm getekend moet worden. Het is voldoende om een letter 1 keer uit te rekenen en vervolgens meerdere keren op dezelfde manier te tekenen op het scherm.

#### Systeemlettertypen

De systeemlettertypen zijn fonts die op iedere computer standaard voorkomen. Voorbeelden zijn Arial, Times, Verdana en meer. Je kunt deze letterstypen zo opnemen in je css-code zonder extra handelingen.

```
h1 { font-family : 'Arial' , sans-serif ;
}
```

Hierboven wordt voor 'h1' het lettertype 'Arial' ingesteld. Als dit lettertype niet voorkomt in het systeem van de gebruiker, dan maakt de browser gebruik van het sans-serif font. Het sans-serif font is altijd beschikbaar in de browser.

#### Webfonts

Webfonts zijn lettertypen van andere leveranciers die standaard niet voorkomen op de computer van gebruikers. Er zijn gratis webfonts te vinden op o.a. [google fonts](https://fonts.google.com/) .

Om webfonts te gebruiken moet je 2 handelingen uitvoeren. Je moet er voor zorgen dat het font (=lettertype) naar de computer van de gebruiker wordt gedownload en je moet het in css toevoegen aan een html-element.

Op de site van Google Fonts krijg je uitleg over het gebruik van de beschikbare lettertypen. Stel dat je het font Roboto wilt gebruken met een dikte van 300.

In de head van je html-bestand moet je ervoor zorgen dat het font wordt gedownload naar de computer van de gebruiker

```
<! DOCTYPE html >
< html > < head > < link href = " https://fonts.googleapis.com/css2?family=Roboto:wght@300&display=swap " rel = " stylesheet " > </ head > < body >
```

```
h1 { font-family : 'Roboto' , sans-serif ;
}
```

Als je een letter cursief wilt maken of dikker wilt afdrukken, dan heb je daar een ander lettertype voor nodig. Veel verschillende dikten levert veel verschillende lettertypes op. Probeer het aantal lettertypen dat je gebruikt in een site zoveel mogelijk te beperken. All you need is speed, dus minder lettertypes betekent een snellere site!

#### Variable fonts

Als laatste optie heb je de variable fonts. Anders dan bij de webfonts heb je bij variable fonts geen verschillende lettertypen nodig als je letters dikker of dunner wilt maken. Het verdikken of verdunnen van de letters gaat dan electronisch.

Op

[v-fonts.com](https://v-fonts.com/) kun je heel mooi zien hoe variable fonts werken. Op de site van Google Fonts vind je ook variable fonts.

### Onderwerpen

- [Fonts](#fonts)
### Pagina's

[Introductie](/dbo/introductie)

[Wat is een database](/dbo/wat-is-een-database)

[Onderdelen van een database](/dbo/onderdelen-van-een-database)

[Hoe werkt een database](/dbo/hoe-werkt-een-database)

[Informatie analyse](/dbo/informatie-analyse)

[Relationeel model](/dbo/relationeel-model)

[Normaliseren](/dbo/normaliseren)

[Bloemenzaak](/dbo/bloemenzaak)

[Reminder](/dbo/reminder)

[DeeBee Train](/dbo/deebee-train)

[Voorbeelden](/dbo/voorbeelden)

[EasyTiger Patio](/dbo/easytiger-patio)

[Introductie](/dbo/introductie)

[Wat is een database](/dbo/wat-is-een-database)

[Onderdelen van een database](/dbo/onderdelen-van-een-database)

[Hoe werkt een database](/dbo/hoe-werkt-een-database)

[Informatie analyse](/dbo/informatie-analyse)

[Relationeel model](/dbo/relationeel-model)

[Normaliseren](/dbo/normaliseren)

[Bloemenzaak](/dbo/bloemenzaak)

[Reminder](/dbo/reminder)

[DeeBee Train](/dbo/deebee-train)

[Voorbeelden](/dbo/voorbeelden)

[EasyTiger Patio](/dbo/easytiger-patio)

# Database ontwerp

## Relationeel model

Een relationele database is gebaseerd op een zgn. relationeel model. Door dit model toe te passen zorg je ervoor dat gegevens gestructureerd en genormaliseerd worden opgeslagen. Dit betekent:

- Alleen relevante gegevens worden opgeslagen
- Gegevens worden maar 1 keer opgeslagen (geen redundantie!)
    - Als een klant verhuist, hoef je maar in 1 tabel het adres te wijzigen!
- Gegevens zijn consistent
    - In een bestelsysteem hoort een bestelling altijd bij een klant. Zonder klant kun je geen bestelling hebben.
- Gegevens zijn betrouwbaar
    - Denk aan je bankrekening. Je hebt liever niet dat anderen jouw geld uitgeven door een probleem in de database.

## Sleutels

Tabellen hebben sleutelvelden. Een sleutelveld identificeert een record. De waarde van een sleutel kan maar 1 rij data behoren. Een klantnummer is uniek voor iedere klant. Hierdoor kun je klanten niet door elkaar halen!

- Primaire sleutel (primary key)
    - Deze sleutel is uniek voor ieder record in de tabel
- Vreemde sleutel (foreign key)
    - Deze sleutel is een verwijzing naar de primaire sleutel in een andere tabel.
- Kandidaatsleutel
    - Deze sleutel is een wel een unieke waarde, maar niet de primaire sleutel. Bijvoorbeeld je emailadres is uniek voor jou, maar je krijgt toch een klantnummer!
- Gecombineerde sleutels
    - Deze sleutels bestaan uit meerdere velden. Individueel zijn de waarden niet uniek, maar als je ze combineert wel!

## Relaties

Door een sleutel uit een tabel in een andere tabel op te nemen creëer je een relatie.

In onderstaand voorbeeld zie je dat het 'id' van de klant is opgenomen in de tabel orders ('custormer').

Er zijn 2 type relaties:

- 1-op-meer relaties
    - Bestellingen horen bij één klant, maar een klant kan meerdere bestellingen hebben.
- meer-op-meer relaties
    - Bij een film zijn meerdere acteurs betrokken, maar acteurs spelen ook in meerdere films.

## Voorbeelden

#### Tabel klanten

- **id** : dit is de primaire sleutel. Id is een uniek gegeven

|   id | first name   | last name   | phone        | address         |   zip |
|------|--------------|-------------|--------------|-----------------|-------|
| 1234 | Tom          | Jewett      | 714-555-1212 | 10200 Slater    | 92708 |
| 5678 | Alvaro       | Monge       | 562-333-4141 | 2145 Main       | 90840 |
| 9012 | Wayne        | Dick        | 562-777-3030 | 1250 Bellflower | 90840 |

#### Tabel orders

- **id** : Dit is de primaire sleutel van de tabel orders
- **customer** : Dit is de vreemde sleutel, de waarde komt overeen met het id uit de tabel klanten

|   id |   customer | order-date   | employee   |
|------|------------|--------------|------------|
|   21 |       5678 | 2003-07-14   | Patrick    |
|   22 |       9012 | 2003-07-14   | Patrick    |
|   23 |       5678 | 2003-07-18   | Kathleen   |
|   24 |       5678 | 2003-07-20   | Kathleen   |

### Onderwerpen

- [Relationeel model](#relationeel-model)
- [Sleutels](#sleutels)
- [Relaties](#relaties)
- [Voorbeelden](#voorbeelden)
### Pagina's

[Introductie](/dbq/introductie)

[Installeren](/dbq/installeren)

[Postgresql](/dbq/postgresql)

[Eenvoudige queries](/dbq/eenvoudige-queries)

[Gegevens filteren](/dbq/gegevens-filteren)

[CRUD](/dbq/crud)

[Database maken](/dbq/database-maken)

[Aggregatie functies](/dbq/aggregatie-functies)

[Tabellen combineren](/dbq/tabellen-combineren)

[Permissies](/dbq/permissies)

[CSV bestanden importeren](/dbq/csv-bestanden-importeren)

[Introductie](/dbq/introductie)

[Installeren](/dbq/installeren)

[Postgresql](/dbq/postgresql)

[Eenvoudige queries](/dbq/eenvoudige-queries)

[Gegevens filteren](/dbq/gegevens-filteren)

[CRUD](/dbq/crud)

[Database maken](/dbq/database-maken)

[Aggregatie functies](/dbq/aggregatie-functies)

[Tabellen combineren](/dbq/tabellen-combineren)

[Permissies](/dbq/permissies)

[CSV bestanden importeren](/dbq/csv-bestanden-importeren)

# Database queries

## Aggregatie functies

### Sorteren van data

Data kan gesorteerd worden weergegeven. Om de cursussen in de tabel te sorteren voeg je aan het einde van de query 'order by' en het veld waarop gesorteerd moet worden toe. Bijvoorbeeld:

```
select omschr , curs_prijs from cursus order by curs_prijs ; + ---------------------+------------+
| omschr | curs_prijs |
+ ---------------------+------------+
| Framework | 850.00 |
| Wordperfect | 1450.00 |
| Programmeren in C + + | 1450.00 |
| Open Access 2.1 | 2400.00 |
| Open Access 3.0 | 2600.00 |
| Normaliseren | 3000.00 |
| Dbase III Plus | 3300.00 |
| Dbase IV | 3600.00 |
+ ---------------------+------------+
```

De gegevens worden gesorteerd op prijs weergegeven.

Standaard wordt er oplopend gesorteerd (ascending). Om aflopend te sorteren moet de afkorting 'desc' na de veldnaam komen. Bijvoorbeeld:

```
select omschr , curs_prijs from cursus order by curs_prijs desc ; + ---------------------+------------+
| omschr | curs_prijs |
+ ---------------------+------------+
| Dbase IV | 3600.00 |
| Dbase III Plus | 3300.00 |
| Normaliseren | 3000.00 |
| Open Access 3.0 | 2600.00 |
| Open Access 2.1 | 2400.00 |
| Wordperfect | 1450.00 |
| Programmeren in C + + | 1450.00 |
| Framework | 850.00 |
+ ---------------------+------------+
```

In bovenstaand voorbeeld hebben 'Wordperfect' en 'Programmeren in C++' dezelfde prijs. In de query kunnen we nog specificeren dat nadat er op prijs is gesorteerd er ook nog gesorteerd moet worden op omschrijving, zodat eerst 'Programmeren in C++' wordt weergegeven en dan pas 'Wordperfect'. Dat gaat zo:

```
select omschr , curs_prijs from cursus order by curs_prijs desc , omschr asc ;
+ ---------------------+------------+
| omschr | curs_prijs |
+ ---------------------+------------+
| Dbase IV | 3600.00 |
| Dbase III Plus | 3300.00 |
| Normaliseren | 3000.00 |
| Open Access 3.0 | 2600.00 |
| Open Access 2.1 | 2400.00 |
| Programmeren in C + + | 1450.00 |
| Wordperfect | 1450.00 |
| Framework | 850.00 |
+ ---------------------+------------+
```

## Berekeningen

MySQL kan ook gebruikt worden om berekeningen uit te voeren op data. Het aantal records kan geteld worden of de gemiddelde prijs kan worden berekend. Hieronder 2 voorbeelden:

Tel het aantal records in de tabel cursus

```
select count ( * ) from cursus ;
+ ----------+
| count ( * ) |
+ ----------+
| 8 |
+ ----------+
```

Om de weergave wat interessanter te maken kun je de kop in de eerste regel aanpassen. In dit geval zit er een spatie tussen aantal en records. Hierdoor moet `aantal records` tussen 'backticks' worden geplaatst. Dit zijn niet de normale aanhalingstekens, maar een speciaal naar links hellend aanhalingsteken dat je meestal aan de linkerkant van je toetsenbord kunt vinden.

```
select count ( * ) as ` aantal records ` from cursus ;
+ ----------------+
| aantal records |
+ ----------------+
| 8 |
+ ----------------+
```

In dit voorbeeld wordt gekeken naar de cursus die het meeste kost.

```
select omschr , max ( curs_prijs ) as ` kost het meest ` from cursus ;
+ ----------------+----------------+
| omschr | kost het meest |
+ ----------------+----------------+
| Dbase III Plus | 3600.00 |
+ ----------------+----------------+
```

Vind nog meer voorbeelden op W3Schools.com:

- https://www.w3schools.com/sql/sql\_min\_max.asp
- https://www.w3schools.com/sql/sql\_count\_avg\_sum.asp

## Groeperen van data

Om berekeningen te maken over groepen data kun je in mysql gebruik maken van 'group by'. Door data te groeperen kun je gemiddelden uitrekenen of data optellen en tellen hoe vaak gegevens voorkomen.

Stel er moet een overzicht komen van het aantal cursussen per plaats. In het voorbeeld hieronder worden de unieke plaatsnamen weergegeven en er wordt met de functie

`count()` geteld hoe vaak iedere naam voorkomt in de tabel.

```
select curs_plts , count ( curs_plts ) as aantal from cursus group by curs_plts ;
+ -----------+--------+
| curs_plts | aantal |
+ -----------+--------+
| Breda | 5 |
| Etten | 1 |
| Made | 2 |
+ -----------+--------+
```

Je kunt gegevens die zijn gegenereerd met group by ook nog filteren. Je gebruikt dan 'having' in plaats van 'where'. 'Where' gebruik je voor groepering en 'having' erna.

```
select curs_plts , count ( curs_plts ) as aantal from cursus group by curs_plts having aantal > 1 ;
+ -----------+--------+
| curs_plts | aantal |
+ -----------+--------+
| Breda | 5 |
| Made | 2 |
+ -----------+--------+
```

In onderstaand voorbeeld wordt er eerst gefilterd op cursusprijs. Met die selectie wordt er gegroepeerd. Als er in een plaats meer dan 1 cursussen zijn die meer kosten dan 1400 euro, dan wordt de plaats weergegeven en het aantal cursussen dat voldoet aan de criteria.

```
select curs_plts , count ( curs_plts ) as aantal from cursus where curs_prijs > 1400 group by curs_plts having aantal > 1 ;
+ -----------+--------+
| curs_plts | aantal |
+ -----------+--------+
| Breda | 4 |
| Made | 2 |
+ -----------+--------+
```

### Onderwerpen

- [Aggregatie functies](#aggregatie-functies)
- [Berekeningen](#berekeningen)
- [Groeperen van data](#groeperen-van-data)
### Pagina's

[Introductie](/html/introductie)

[Starten met HTML](/html/starten-met-html)

[HTML structuur](/html/html-structuur)

[Veel voorkomende tags](/html/veel-voorkomende-tags)

[Bestanden beheren](/html/bestanden-beheren)

[Eerste website](/html/eerste-website)

[Tabellen](/html/tabellen)

[Afbeeldingen aanpassen](/html/afbeeldingen-aanpassen)

[Formulieren](/html/formulieren)

[Website vanaf schets](/html/website-vanaf-schets)

[Hosting](/html/hosting)

[Tot slot](/html/tot-slot)

[Introductie](/html/introductie)

[Starten met HTML](/html/starten-met-html)

[HTML structuur](/html/html-structuur)

[Veel voorkomende tags](/html/veel-voorkomende-tags)

[Bestanden beheren](/html/bestanden-beheren)

[Eerste website](/html/eerste-website)

[Tabellen](/html/tabellen)

[Afbeeldingen aanpassen](/html/afbeeldingen-aanpassen)

[Formulieren](/html/formulieren)

[Website vanaf schets](/html/website-vanaf-schets)

[Hosting](/html/hosting)

[Tot slot](/html/tot-slot)

# HTML 5

## Eerste website

## Video

In onderstaande video's wordt uitgelegd hoe je een eerste website kunt maken. Je gaat gebruik maken van diverse html-tags die je in de voorgaande hoofdstukken hebt geleerd.

### Een website valideren

Op de [W3C Markup Validation Service](https://validator.w3.org/) kun je bekijken of je geen fouten hebt gemaakt in je code.

Soms lijkt je browser een pagina goed weer te geven, maar dan kan het toch nog zijn dat je niet voldoet aan de strenge regels die het W3C stelt aan HTML-code.

### Onderwerpen

- [Eerste website](#eerste-website)
- [Video](#video)
### Pagina's

[Introductie](/php/introductie)

[PHP code maken](/php/php-code-maken)

[PHP variabelen](/php/php-variabelen)

[Condities](/php/condities)

[Tekstbewerkingen](/php/tekstbewerkingen)

[Loops](/php/loops)

[Formulieren](/php/formulieren)

[Sessions](/php/sessions)

[Functions](/php/functions)

[Opdracht Pokerio](/php/opdracht-pokerio)

[Opdracht Casino](/php/opdracht-casino)

[Proeftoetsen](/php/proeftoetsen)

[Toets](/php/toets)

[Hertoets](/php/hertoets)

[Introductie](/php/introductie)

[PHP code maken](/php/php-code-maken)

[PHP variabelen](/php/php-variabelen)

[Condities](/php/condities)

[Tekstbewerkingen](/php/tekstbewerkingen)

[Loops](/php/loops)

[Formulieren](/php/formulieren)

[Sessions](/php/sessions)

[Functions](/php/functions)

[Opdracht Pokerio](/php/opdracht-pokerio)

[Opdracht Casino](/php/opdracht-casino)

[Proeftoetsen](/php/proeftoetsen)

[Toets](/php/toets)

[Hertoets](/php/hertoets)

# Starten met PHP

## Loops

Wat ga je leren

- Je gaat leren hoe je opdrachten in een herhaal-lus kunt uit laten voeren.
- Je weet hoe je een herhaal-lus met de opdracht 'for' kunt maken
- Je kunt een herhaal-lus maken met de opdracht 'while'.
- Je gaat leren hoe je een array met waarden kunt doorlopen met 'foreach'

Hieronder zie een voorbeeld van een for-lus. Een for-lus start met het initialiseren van een variabele.

- Tussen de haakjes krijgt de variabele $i de waarde 0.
- Na de eerste ';' wordt een voorwaarde gesteld voor het doorlopen van de lus. $i moet kleinder zijn dan 5 om verder te kunnen.
- Na de tweede ';' wordt de waarde van $i met 1 verhoogd. ($i++ is hetzelfde als $i = $i + 1).

De code 'echo $i' wordt uitgevoerd zolang $i kleiner is dan 5.

| lus       | waarde $i   | conditie   | output   |
|-----------|-------------|------------|----------|
| 1         | 0           | $i < 5     | 1        |
| 2         | 1           | $i < 5     | 2        |
| 3         | 2           | $i < 5     | 3        |
| 4         | 3           | $i < 5     | 4        |
| 5         | 4           | $i < 5     | 5        |
| 6         | 5           | $i < 5     | geen     |
| Einde lus |             |            |          |

```
<?php for ( $i = 0 ; $i < 5 ; $i ++ ) { echo $i . "<br>" ; }
?>
```

Hetzelfde voorbeeld werkt met een while-lus. Een while-lus heeft wel een conditie, maar het initialiseren en ophogen van een variabele moet je zelf doen!

```
$i = 0 ; //initialiseren variabele
while ( $i < 5 ) { //Doe iets... $i ++ //ophogen variabele
}
```

Arrays kun je met een foreach-lus doorlopen.

```
$fruitmand = [ "banaan" , "appel" , "citroen" ] ;
foreach ( $fruitmand as $fruit ) { echo $fruit ;
}
```

### Onderwerpen

- [Loops](#loops)
### Pagina's

[Introductie](/php2/introductie)

[PHP en MySQL](/php2/php-en-mysql)

[CRUD applicatie](/php2/crud-applicatie)

[Werken met bestanden](/php2/werken-met-bestanden)

[OO Programmeren](/php2/oo-programmeren)

[Access Modifiers](/php2/access-modifiers)

[Inheritance](/php2/inheritance)

[Project Gallery](/php2/project-gallery)

[Interfaces](/php2/interfaces)

[MVC](/php2/mvc)

[Composer](/php2/composer)

[Radiostation Kraeken](/php2/radiostation-kraeken)

[Opdracht top-10 app](/php2/opdracht-top-10-app)

[Introductie](/php2/introductie)

[PHP en MySQL](/php2/php-en-mysql)

[CRUD applicatie](/php2/crud-applicatie)

[Werken met bestanden](/php2/werken-met-bestanden)

[OO Programmeren](/php2/oo-programmeren)

[Access Modifiers](/php2/access-modifiers)

[Inheritance](/php2/inheritance)

[Project Gallery](/php2/project-gallery)

[Interfaces](/php2/interfaces)

[MVC](/php2/mvc)

[Composer](/php2/composer)

[Radiostation Kraeken](/php2/radiostation-kraeken)

[Opdracht top-10 app](/php2/opdracht-top-10-app)

# PHP Object georiënteerd

## Access Modifiers

Access modifiers geven een manier om gegevens in een object te beschermen. Er zijn 3 mogelijkheden:

- public
    - Een variabele die met de access modifier 'public' is gedeclareerd, kan direct worden aangepast vanuit een applicatie. (geen bescherming)
- protected
    - Protected variabelen kunnen alleen door methoden uit de klasse of door afgeleiden van die klasse worden aangepast.
- private
    - Private variabelen kunnen alleen vanuit de eigen klasse worden aangepast.

Het is gebruikelijk om variabelen die gevoelige gegevens kunnen bevatten af te schermen. In onderstaand voorbeeld, willen we niet dat het bankrekening-saldo direct kan worden aangepast door code in de applicatie. Om fouten te voorkomen wordt het saldo afgeschermd door een methode. De methode controleert of data waarmee het saldo wordt aangepast, voldoet aan een aantal voorwaarden.

In deze code wordt er nog niets gecontroleerd. Wat zou er gebeuren als iemand -1200 probeert toe te voegen aan het saldo?

```
class Bankrekening { private int $saldo ; private int $max ; public function __construct ( ) { $this -> saldo = 0 ; $this -> max = 1000 ; // Op een nieuwe bankrekening staat 0 euro. } public function getSaldo ( ) { return $this -> saldo ; } public function addSaldo ( $amount ) { $this -> saldo += $amount ; } }
```

Om te voorkomen dat je het saldo negatief kunt beïnvloeden door juist geld toe te voegen, wordt de methode aangepast.

```
function addSaldo ( $amount ) { if ( is_numeric ( $amount ) && $amount >= 0 ) { $this -> saldo += $amount }
}
```

Je kunt ook voorkomen dat er te grote bedragen in 1 keer worden afgeschreven...

```
function withdrawSaldo ( $amount ) { if ( is_numeric ( $amount ) && $amount >= 0 && $amount <= $this -> max ) { $this -> saldo -= $amount } else { echo 'per keer mag er maximaal ' . $this -> max . ' worden opgenomen' . }
}
```

Het aanpassen van het saldo is nu gebonden aan een aantal strenge regels!

## Opdracht

#### El Credito

El Credito is een bank waar je geld kunt betalen en ontvangen van de rekeninghouders. De applicatie bestaat uit 3 klassen. Bank, Rekeningen en Transacties. Bestudeer de code van de applicatie en breidt deze uit met de volgende functionaliteit:

1. Creëer een nieuwe rekening voor "elvis"
2. De bank betaalt 50 euro aan elvis.
3. Op dit moment kan je ieder gewenst bedrag overmaken aan een andere rekeninghouder. Zorg ervoor dat je niet meer geld kan overmaken dan er op een rekening staat! De bank zelf mag wel rood staan!
4. Je kan nu nog negatieve bedragen aan elkaar overmaken. Zorg ervoor dat dit niet meer kan.

De voorbeeld applicatie kun je vinden op: [https://github.com/siewers32/el-credito](https://github.com/siewers32/el-credito)

### Onderwerpen

- [Access Modifiers](#access-modifiers)
- [Opdracht](#opdracht)
### Pagina's

[Introductie](/python/introductie)

[Python installeren](/python/python-installeren)

[Werkwijze](/python/werkwijze)

[Variabelen](/python/variabelen)

[Berekeningen](/python/berekeningen)

[Tekstfuncties](/python/tekstfuncties)

[Lists](/python/lists)

[Input functions](/python/input-functions)

[Loops en lists](/python/loops-en-lists)

[Condities](/python/condities)

[Werken met tekst](/python/werken-met-tekst)

[Foutafhandeling](/python/foutafhandeling)

[Functions](/python/functions)

[Modules](/python/modules)

[PyPi](/python/pypi)

[Projectopdrachten](/python/projectopdrachten)

[Introductie](/python/introductie)

[Python installeren](/python/python-installeren)

[Werkwijze](/python/werkwijze)

[Variabelen](/python/variabelen)

[Berekeningen](/python/berekeningen)

[Tekstfuncties](/python/tekstfuncties)

[Lists](/python/lists)

[Input functions](/python/input-functions)

[Loops en lists](/python/loops-en-lists)

[Condities](/python/condities)

[Werken met tekst](/python/werken-met-tekst)

[Foutafhandeling](/python/foutafhandeling)

[Functions](/python/functions)

[Modules](/python/modules)

[PyPi](/python/pypi)

[Projectopdrachten](/python/projectopdrachten)

# Python basis

## Lists

Lists, tuples en dictionaries bieden de mogelijkheid om een set van informatie op te slaan. Lists zijn bijvoorbeeld handig als je alle namen van files in een directory op wil slaan. Of je wilt de namen en adressen van medewerkers opslaan. Als het gaat om een set van waarden die met elkaar te maken hebben, dan kan een list uitkomst bieden.

Je kunt bijvoorbeeld de (eerste) letters van het alfabet opslaan in een list...

```
my_list = [ "A" , "B" , "C" , "D" , "E" , "F" ]
```

Je kunt een letter opzoeken op basis van de plek waar hij in de lijst staat. De letter "A" staat op de eerste plek. Bij een list begin je altijd te tellen vanaf 0. Je zou dus kunnen zeggen dat de letter "A" op de 0-de plek staat. Om de letter "A" te printen doe je dit...

```
print ( my_list [ 0 ] )
```

Zo toon je het eerste element van de list my\_list op het scherm.

```
print ( my_list [ 0 ] ) A print ( my_list [ 2 ] ) C print ( my_list [ 3 ] ) D
```

Je kunt ook vanaf de andere kant van de list beginnen te tellen.

Bijvoorbeeld:

```
print ( my_list [ - 1 ] ) F print ( my_list [ - 2 ] ) E
```

## Elementen in een list aanpassen

Stel je hebt een lijst motoren en je wilt er 1 aanpassen

```
motorcycles = [ 'honda' , 'yamaha' , 'suzuki' ] print ( motorcycles )
# honda wordt aangepast naar ducati motorcycles [ 0 ] = 'ducati' print ( motorcycles )
# output: ['ducati', 'yamaha', 'suzuki']
```

## Elementen toevoegen aan een list

De honda moet toch weer terugkomen in de lijst. We willen dus een extra element toevoegen. Dat doe je met de methode `append()`

```
motorcycles . append ( 'honda' ) print ( motorcycles )
# output: ['ducati', 'yamaha', 'suzuki', 'honda']
```

## Elementen op een bepaalde plek toevoegen in een lijst

Een KTM ontbreekt nog, maar die willen we toevoegen na de ducati. Dit kun je doen met de methode `insert()` . Insert neemt 2 argumenten, namelijk de plek waar moet worden ingevoegd en de waarde.

```
motorcycles . insert ( 0 , 'ktm' ) print ( motorcycles )
# output: ['ktm', 'ducati', 'yamaha', 'suzuki', 'honda'] motorcycles . insert ( 3 , 'kawasaki' ) print ( motorcycles )
# output: ['ktm', 'ducati', 'yamaha', 'kawasaki', 'suzuki', 'honda']
```

## Elementen weggooien

Dat kan natuurlijk ook..

```
del motorcycles [ 3 ]
print ( motorcycles )
# output: ['ktm', 'ducati', 'yamaha', 'suzuki', 'honda']
```

## List methoden

Eigenlijk heb je al gewerkt met list methoden. Je kunt door een methode te gebruiken gegevens toevoegen aan een list met `insert()` of `append()` . Er zijn nog meer mogelijkheden met lists. Een opsomming vind je op [w3schools python list methods](https://www.w3schools.com/python/python_ref_list.asp)

## Een list in een list

Lists kunnen zelf ook weer onderdeel uitmaken van een list. Stel dat je een list hebt met voertuigen:

```
voertuigen = [ "vliegtuig" , "auto" , "fiets" ]
```

Je hebt nog een 2e list met dieren

```
dieren = [ "aap" , "mier" , "rat" ]
```

En nu voegen we beide lists toe aan een nieuwe list

```
allebei = [ voertuigen , dieren ]
```

Als je dan "mier" wilt printen dan moet je op zoek naar het 2e element in de 2e list. Aangezien we beginnen te tellen bij 0 wordt dat...

```
print ( allebei [ 1 ] [ 1 ] )
```

De aap is dan het eerste element in de 2e list `allebei[1][0]` Het vliegtuig is het eerste element in de 1e list `allebei[0][0]`

We voegen nog een dictionary toe. In een dictionary hebben elementen een naam, bijvoorbeeld:

```
b = { "naam" : "Benny" , "fav_kleur" : "groen" } g = { "naam" : "Gerard" , "fav_kleur" : "paars" } allebei . append ( b ) allebei . append ( g )
print ( allebei )
```

Als je nu de naam van de eerste dictionary wil printen, dan moet je dus zijn bij het 3e element in de list allebei. Van dat 3e element wil je de naam printen:

```
print ( allebei [ 2 ] [ "naam" ] )
```

### Onderwerpen

- [Lists](#lists)
- [Elementen in een list aanpassen](#elementen-in-een-list-aanpassen)
- [Elementen toevoegen aan een list](#elementen-toevoegen-aan-een-list)
- [Elementen op een bepaalde plek toevoegen in een lijst](#elementen-op-een-bepaalde-plek-toevoegen-in-een-lijst)
- [Elementen weggooien](#elementen-weggooien)
- [List methoden](#list-methoden)
- [Een list in een list](#een-list-in-een-list)
### Pagina's

[Introductie](/css/introductie)

[Starten met CSS](/css/starten-met-css)

[Classes en Ids](/css/classes-en-ids)

[Boxmodel](/css/boxmodel)

[Units en maten](/css/units-en-maten)

[Fonts](/css/fonts)

[Display en position](/css/display-en-position)

[Flexbox](/css/flexbox)

[CSS Grid](/css/css-grid)

[Media Queries](/css/media-queries)

[Projecten](/css/projecten)

[Introductie](/css/introductie)

[Starten met CSS](/css/starten-met-css)

[Classes en Ids](/css/classes-en-ids)

[Boxmodel](/css/boxmodel)

[Units en maten](/css/units-en-maten)

[Fonts](/css/fonts)

[Display en position](/css/display-en-position)

[Flexbox](/css/flexbox)

[CSS Grid](/css/css-grid)

[Media Queries](/css/media-queries)

[Projecten](/css/projecten)

# CSS

## Display en position

Om elementen goed te kunnen positioneren is het belangrijk om te weten hoe je browser bepaald waar een element wordt geplaatst. Plaatsing wordt door een aantal eigenschappen beïnvloed. Te weten:

- de display-eigenschap
- de position-eigenschap
- de aanwezige ruimte

#### De display eigenschap

```
< style > div { display : block ; height : 100px ; width : 100px ; background-color : red ; margin : 10px ; padding : 10px ; }
</ style >
< div > Dit is een div met tekst </ div >
< div style = " background-color : green " > Dit is nog een div met tekst </ div >
```

Dit is een div met tekst

Dit is nog een div met tekst

Doordat de waarde van de eigenschap 'display' op 'block' is ingesteld, komen de twee div's onder elkaar te staan.

Als we de waarde van 'display' aanpassen naar 'inline', dan komen de div's naast elkaar te staan.

```
div { display : inline ;
}
```

Dit is een div met tekst

Dit is nog een div met tekst

Je ziet dat bij de waarde inline, voor de elementen geen hoogte of breedte kan worden ingesteld. Inline elementen lopen mee met de tekst in een document. Ze worden behandeld alsof het karakters zijn. De ruimte die ze innemen wordt bepaald door de inhoud van de box. De waarden voor padding en margin zijn alleen van toepassing op -left en -right. Boven en onder hebben ze geen invloed.

Je kunt de waarde voor display ook op inline-block instellen. Dan worden de eigenschappen height en width behouden en worden de elementen naast elkaar geplaatst.

```
div { display : inline-block ;
}
```

Dit is een div met tekst

Dit is nog een div met tekst

#### De position eigenschap

De meest gebruikte waarden voor de eigenschap position zijn 'static', 'relative' en 'absolute'.

Ook als je zelf niets instelt zijn elementen voorzien van waarden voor eigenschappen zoals display en position.

Een &lt;div&gt; is standaard ingesteld op 'display: block;'

Een &lt;img&gt; is standaard ingesteld op 'display: inline;'

HTML elementen zijn standaard ingesteld op 'position: static;'. Dit houdt in dat elementen worden geplaatst volgens de normale flow van de pagina.

Bij 'position: relative;', kun je een element aanpassen ten opzichte van de positie waar het element volgens de normale flow terecht zou komen. Bijvoorbeeld.

```
div#groen { display : block ; background-color : green ; position : relative ; left : 50px ;
}
```

Dit is een div met tekst

Dit is nog een div met tekst

De onderste div verschuift 50px naar links ten opzichte van zijn 'normale' positie.

```
div { display : block ; position : absolute ; top : 10px ; left : 50px ; background-color : green ;
}
```

Dit is een div met tekst

Dit is nog een div met tekst

Een div die met 'position: absolute;' is ingesteld, wordt geplaatst ten opzichte van het eerste omliggende element dat zelf gepositioneerd is. In dit geval is het omliggende grijze element voorzien van de instelling "position: relative".

### Onderwerpen

- [Display en position](#display-en-position)
### Pagina's

[Introductie](/dbo/introductie)

[Wat is een database](/dbo/wat-is-een-database)

[Onderdelen van een database](/dbo/onderdelen-van-een-database)

[Hoe werkt een database](/dbo/hoe-werkt-een-database)

[Informatie analyse](/dbo/informatie-analyse)

[Relationeel model](/dbo/relationeel-model)

[Normaliseren](/dbo/normaliseren)

[Bloemenzaak](/dbo/bloemenzaak)

[Reminder](/dbo/reminder)

[DeeBee Train](/dbo/deebee-train)

[Voorbeelden](/dbo/voorbeelden)

[EasyTiger Patio](/dbo/easytiger-patio)

[Introductie](/dbo/introductie)

[Wat is een database](/dbo/wat-is-een-database)

[Onderdelen van een database](/dbo/onderdelen-van-een-database)

[Hoe werkt een database](/dbo/hoe-werkt-een-database)

[Informatie analyse](/dbo/informatie-analyse)

[Relationeel model](/dbo/relationeel-model)

[Normaliseren](/dbo/normaliseren)

[Bloemenzaak](/dbo/bloemenzaak)

[Reminder](/dbo/reminder)

[DeeBee Train](/dbo/deebee-train)

[Voorbeelden](/dbo/voorbeelden)

[EasyTiger Patio](/dbo/easytiger-patio)

# Database ontwerp

## Normaliseren

### Wat is het

Normaliseren is het proces waarbij je een relationeel model ontwerpt. Je bepaalt welke gegevens worden opgeslagen, welke sleutels nodig zijn en hoe relaties tussen de verschillende tabellen worden gelegd.

## Normaliseren

- Inventariseer welke gegevens worden opgeslagen
    - Wel elementaire gegevens opslaan
    - Geen procesgegevens. Dit zijn gegevens die je kunt berekenen. Bijvoorbeeld de totaalprijs van een bestelling
    - Geen vaste gegevens. Dit zijn gegevens die niet veranderen. Bijvoorbeeld de naam 'Wehkamp' voor de database achter de website van 'Wehkamp'.
- Bepaal welke gegevens een relatie met elkaar hebben
    - Welke gegevens horen bij elkaar. Bijvoorbeeld persoonsgegevens zoals voornaam, achternaam, adres. Deze gegevens horen bij 1 persoon.
    - Geef een groep gegevens een sleutel
    - Welke gegevens hebben een relatie met elkaar en wat voor relatie is dat dan. Een-op-meer of meer-op-meer.

## Een voorbeeld

Een winkel in sportartikelen gaat een webshop beginnen. Welke gegevens zijn nodig om producten weer te geven en klanten bestellingen te laten doen.

**Klanten** id , voornaam, tussenvoegsel, achternaam, email, telefoon

**Producten** id , leverancier, omschrijving, prijs

**Bestelling** id , klant-id , datum

**Bestelregel** bestelling\_id , product\_id , aantal

## Normaalvormen

Download hier het [voorbeeld van een orderformulier van sportpaleis 'Snel, dat wel'](https://static.edutorial.nl/dbo/normaliseren_voorbeeld.pdf)

#### 0e normaalvorm

- Bepaal welke gegevens opgeslagen moeten worden in de database:
    - Elementaire gegevens opslaan
    - Berekende gegevens niet opslaan
    - Vaste gegevens niet opslaan.
- Geef de groep een sleutel

Ordernummer

Orderdatum

Klantnummer

Klantnaam

Adres

Plaats

Artikelnummer

Artikel

Prijs

Aantal

Totaalprijs

**0e normaalvorm**

Ordernummer

Orderdatum

Klantnummer

Klantnaam

Adres

Plaats

Artikelnummer

Artikel

Prijs

Aantal

#### 1e normaalvorm

- Verzamel repeterende groepen en verwijder ze uit de oorspronkelijke groep
- Voeg de sleutel uit de oorspronkelijke groep toe aan de nieuwe groepen
- Geef de nieuwe groepen een sleutel

**0e normaalvorm**

Ordernummer

Orderdatum

Klantnummer

Klantnaam

Adres

Plaats

Artikelnummer

Artikel

Prijs

Aantal

**1e normaalvorm**

Ordernummer

Orderdatum

Klantnummer

Klantnaam

Adres

Plaats

Ordernummer

Artikelnummer

Artikel

Prijs

Aantal

#### 2e Normaalvorm

- Plaats de attributen die functioneel afhankelijk zijn van slechts een deel van de sleutel in een nieuwe groep samen met het attribuut waarvan zij wel functioneel afhankelijk zijn.
- Geef de nieuwe groep een sleutel.

**1e normaalvorm**

Ordernummer

Orderdatum

Klantnummer

Klantnaam

Adres

Plaats

Ordernummer

Artikelnummer

Artikel

Prijs

Aantal

**2e normaalvorm**

Ordernummer

Orderdatum

Klantnummer

Klantnaam

Adres

Plaats

Ordernummer

Artikelnummer

Aantal

Artikelnummer

Artikel

Prijs

#### 3e Normaalvorm

- Plaats alle attributen die functioneel afhankelijk zijn van niet sleutelvelden in een nieuwe groep, samen met het attribuut waar ze van afhankelijk zijn.
- Geef deze nieuwe groep een sleutel
- Verwijder al deze attributen uit de oorspronkelijke groep, behalve het attribuut waar ze van afhankelijk zijn.

**2e normaalvorm**

Ordernummer

Orderdatum

Klantnummer

Klantnaam

Adres

Plaats

Ordernummer

Artikelnummer

Aantal

Artikelnummer

Artikel

Prijs

**3e normaalvorm**

Ordernummer

Orderdatum

Klantnummer

Ordernummer

Artikelnummer

Aantal

Artikelnummer

Artikel

Prijs

Klantnummer

Klantnaam

Adres

Plaats

### Onderwerpen

- [Normaliseren](#normaliseren)
- [Normaliseren](#normaliseren-1)
- [Een voorbeeld](#een-voorbeeld)
- [Normaalvormen](#normaalvormen)
### Pagina's

[Introductie](/dbq/introductie)

[Installeren](/dbq/installeren)

[Postgresql](/dbq/postgresql)

[Eenvoudige queries](/dbq/eenvoudige-queries)

[Gegevens filteren](/dbq/gegevens-filteren)

[CRUD](/dbq/crud)

[Database maken](/dbq/database-maken)

[Aggregatie functies](/dbq/aggregatie-functies)

[Tabellen combineren](/dbq/tabellen-combineren)

[Permissies](/dbq/permissies)

[CSV bestanden importeren](/dbq/csv-bestanden-importeren)

[Introductie](/dbq/introductie)

[Installeren](/dbq/installeren)

[Postgresql](/dbq/postgresql)

[Eenvoudige queries](/dbq/eenvoudige-queries)

[Gegevens filteren](/dbq/gegevens-filteren)

[CRUD](/dbq/crud)

[Database maken](/dbq/database-maken)

[Aggregatie functies](/dbq/aggregatie-functies)

[Tabellen combineren](/dbq/tabellen-combineren)

[Permissies](/dbq/permissies)

[CSV bestanden importeren](/dbq/csv-bestanden-importeren)

# Database queries

## Tabellen combineren

De mooiste resultaten krijg je als je gegevens uit tabellen kunt combineren. In de school-database is het bijvoorbeeld handig als je een lijst kunt opvragen van de namen van cursisten die aan een cursus meedoen. Om dit overzicht te maken zijn de gegevens uit meerdere tabellen nodig.

Bekijk hiervoor de inhoud uit de tabel cursisten en de tabel c\_regel. In c\_regel wordt bijgehouden wie voor welke cursus is ingeschreven.

```
select * from c_regel ;
+ -----------+-----------+--------+---------+
| curs_code | cursistnr | cijfer | betaald |
+ -----------+-----------+--------+---------+
| DB3 | 64 | 8 | 3300.00 |
| DB3 | 2 | 6 | NULL |
| DB3 | 68 | 9 | 3300.00 |
| OA2 | 14 | 5 | 2400.00 |
| OA2 | 88 | 7 | 2000.00 |
| OA2 | 2 | 9 | NULL |
| DB4 | 14 | 6 | 3600.00 |
+ -----------+-----------+--------+---------+
```

Hieronder de gegevens uit de cursisten-tabel

```
select * from cursist ;
+ -----------+---------+----------+----------------+----------+------------+----------+------------+
| cursistnr | naam | roepnaam | straat | postcode | plaats | geslacht | geb_datum |
+ -----------+---------+----------+----------------+----------+------------+----------+------------+
| 64 | Broeken | Bram | Drimmelseweg 8 | 4395 XX | Made | M | 1988 - 03 - 24 |
| 88 | Vos | Henk | Besbeemd 64 | 4142 CE | Oosterhout | M | 1989 - 09 - 22 |
| 2 | Krimpen | Tanja | Tilburgseweg 2 | 4222 BB | Goirle | V | 1990 - 02 - 08 |
| 14 | Norbart | Niels | Gershof 8 | 4841 PL | Breda | M | 1987 - 12 - 06 |
| 89 | Stofman | Kees | Lindenlaan 23 | 4998 XF | Dronten | M | 1987 - 03 - 22 |
| 91 | Stofman | Kees | Lindenlaan 23 | 4998 XF | Dronten | M | NULL |
+ -----------+---------+----------+----------------+----------+------------+----------+------------+
```

## Join

In tabel c\_regel vind je de cursus-code, terwijl in de tabel cursisten de namen van de cursisten te vinden zijn. Je kunt beide tabellen combineren omdat in de tabel c\_regel cursistnummers worden gebrukt om aan te geven wie aan welke cursus meedoet. In de eerste rij zie je dat cursist 64 meedoet met de cursus 'DB3'. De cursistnummers in de tabel c\_regel komen overeen met cursistnummers in de tabel cursist. Met `join` worden de tabellen gecombineerd. Daarna wordt er met `on` aangegeven wat de relatie is tussen de tabellen. Het cursistnummer in tabel cursisten moet corresponderen met het cursistnummer in de tabel c\_regel...

```
select roepnaam , naam , curs_code from cursist c join c_regel cr on c . cursistnr = cr . cursistnr ;
+ ----------+---------+-----------+
| roepnaam | naam | curs_code |
+ ----------+---------+-----------+
| Bram | Broeken | DB3 |
| Tanja | Krimpen | DB3 |
| Niels | Norbart | OA2 |
| Henk | Vos | OA2 |
| Tanja | Krimpen | OA2 |
| Niels | Norbart | DB4 |
+ ----------+---------+-----------+
```

In de query wordt de naam van de tabel cursist afgekort naar de letter c. Dat scheelt veel tekst en maakt de query overzichtelijker. De naam van de tabel c\_regel wordt afgekort naar cr. Zo kun je beide tabellen combineren op basis van het cursistnummer.

In het volgende voorbeeld willen we de volledige naam van de cursus weergeven. Deze naam komt wel voor in de cursus-tabel, maar niet in c\_regel. Beide tabellen kunnen worden gecombineerd omdat de cursus-code wel in beide tabellen voorkomt. Op basis van de cursuscode kan in de cursus-tabel de omschrijving van de cursus worden opgehaald.

## Joins combineren

```
select roepnaam , naam , omschr from cursist c join c_regel cr on c . cursistnr = cr . cursistnr join cursus cu on cr . curs_code = cu . curs_code ;
+ ----------+---------+-----------------+
| roepnaam | naam | omschr |
+ ----------+---------+-----------------+
| Bram | Broeken | Dbase III Plus |
| Tanja | Krimpen | Dbase III Plus |
| Niels | Norbart | Dbase IV |
| Niels | Norbart | Open Access 2.1 |
| Henk | Vos | Open Access 2.1 |
| Tanja | Krimpen | Open Access 2.1 |
+ ----------+---------+-----------------+
```

Na het samenvoegen van tabellen kan er weer gefilterd en gegroepeerd worden. Met filtering worden alleen de Dbase-cursussen getoond:

```
select roepnaam , naam , omschr from cursist c join c_regel cr on c . cursistnr = cr . cursistnr join cursus cu on cr . curs_code = cu . curs_code where omschr like 'Dbase%' ;
+ ----------+---------+----------------+
| roepnaam | naam | omschr |
+ ----------+---------+----------------+
| Bram | Broeken | Dbase III Plus |
| Tanja | Krimpen | Dbase III Plus |
| Niels | Norbart | Dbase IV |
+ ----------+---------+----------------+
```

## Berekeningen en filteren

Een overzicht genereren van de cursussen met hoogst behaalde cijfers;

```
select omschr , max ( cijfer ) as ` highest score ` from cursist c join c_regel cr on c . cursistnr = cr . cursistnr join cursus cu on cr . curs_code = cu . curs_code group by cu . curs_code order by cu . curs_code desc ;
+ -----------------+---------------+
| omschr | highest score |
+ -----------------+---------------+
| Open Access 2.1 | 9 |
| Dbase IV | 6 |
| Dbase III Plus | 8 |
+ -----------------+---------------+
```

Een overzicht van de namen en resultaten van de studenten aflopend gesorteerd op gemiddeld cijfer:

```
select roepnaam , naam , avg ( cijfer ) as ` gemiddelde score ` from cursist c join c_regel cr on c . cursistnr = cr . cursistnr join cursus cu on cr . curs_code = cu . curs_code group by c . cursistnr order by avg ( cijfer ) desc ;
+ ----------+---------+------------------+
| roepnaam | naam | gemiddelde score |
+ ----------+---------+------------------+
| Bram | Broeken | 8.0000 |
| Tanja | Krimpen | 7.5000 |
| Henk | Vos | 7.0000 |
| Niels | Norbart | 5.5000 |
+ ----------+---------+------------------+
```

## Oefeningen

Maak gebruik van de database `bibliotheek` die je bij het onderdeel 'Database maken' hebt gemaakt. Zorg ervoor dat de gegevens correct zijn toegevoegd.

Maak de queries bij onderstaande vragen:

- Schrijf een query om alle klanten met hun voornaam, achternaam en emailadres te tonen.
- Schrijf een query om de titel, het jaar en de druk van alle boeken te tonen die na het jaar 2000 zijn gepubliceerd.
- Schrijf een query om de voornaam en achternaam van klanten te tonen die een boek hebben geleend in 2023.
- Schrijf een query om de titel van de boeken te tonen die momenteel zijn uitgeleend (retourdatum is nog niet bereikt).
- Schrijf een query om het aantal keren dat elk boek is uitgeleend te tonen, samen met de titel van het boek.
- Schrijf een query om het totale aantal boeken dat in 2022 is uitgeleend te tonen.
- Schrijf een query om de voornaam en achternaam van klanten te tonen die meer dan 3 boeken hebben uitgeleend.
- Schrijf een query om de gemiddelde uitleenperiode (verschil tussen uitleendatum en retourdatum) van alle boeken te berekenen.
- Schrijf een query om alle boeken die na de 3e druk zijn gepubliceerd te tonen.
- Schrijf een query om de klantgegevens van klanten die nog geen enkel boek hebben uitgeleend te tonen.
- Schrijf een query om de 5 meest uitgeleende boeken te tonen, inclusief hun titel en het aantal keer dat ze zijn uitgeleend.
- Schrijf een query om de naam en emailadres van klanten te tonen die een boek met de titel 'De Hobbit' hebben uitgeleend.
- Schrijf een query om de titel van de boeken en de totale uitleenperiode per boek te tonen (het totaal aantal dagen dat elk boek is uitgeleend).
- Schrijf een query om de klant(en) te tonen die het vaakst een boek hebben geleend, samen met het aantal keer dat ze iets hebben geleend.
- Schrijf een query om de titel van boeken te tonen die zowel in 2022 als in 2023 zijn uitgeleend.

### Onderwerpen

- [Tabellen combineren](#tabellen-combineren)
- [Join](#join)
- [Joins combineren](#joins-combineren)
- [Berekeningen en filteren](#berekeningen-en-filteren)
- [Oefeningen](#oefeningen)
### Pagina's

[Introductie](/html/introductie)

[Starten met HTML](/html/starten-met-html)

[HTML structuur](/html/html-structuur)

[Veel voorkomende tags](/html/veel-voorkomende-tags)

[Bestanden beheren](/html/bestanden-beheren)

[Eerste website](/html/eerste-website)

[Tabellen](/html/tabellen)

[Afbeeldingen aanpassen](/html/afbeeldingen-aanpassen)

[Formulieren](/html/formulieren)

[Website vanaf schets](/html/website-vanaf-schets)

[Hosting](/html/hosting)

[Tot slot](/html/tot-slot)

[Introductie](/html/introductie)

[Starten met HTML](/html/starten-met-html)

[HTML structuur](/html/html-structuur)

[Veel voorkomende tags](/html/veel-voorkomende-tags)

[Bestanden beheren](/html/bestanden-beheren)

[Eerste website](/html/eerste-website)

[Tabellen](/html/tabellen)

[Afbeeldingen aanpassen](/html/afbeeldingen-aanpassen)

[Formulieren](/html/formulieren)

[Website vanaf schets](/html/website-vanaf-schets)

[Hosting](/html/hosting)

[Tot slot](/html/tot-slot)

# HTML 5

## Tabellen

In HTML maak kun je tabellen weergeven met de 'table'-tag. In het verleden werden tabellen gebruikt om een website vorm te geven,

maar tegenwoordig wordt de 'table'-tag alleen nog gebruikt waar hij ook oorspronkelijk voor bedoeld is.

Namelijk het weergeven van tabulaire informatie.

De structuur van een tabel start met een 'table'-tag. Verder bestaat een tabel uit rijen en (data)cellen.

Hieronder een voorbeeld van een simpele tabel:

```
< table > < tr > < th > Groen </ th > < th > Rood </ th > </ tr > < tr > < td > komkommer </ td > < td > tomaat </ td > </ tr >
</ table >
```

Hieronder het resultaat in de browser:

| Groen     | Rood   |
|-----------|--------|
| komkommer | tomaat |

Uitleg:

- Met 'table' wordt de tabel gecreëerd.
- Bij 'tr' wordt de eerste table-row gemaakt.
- Daarna volgt 2x een 'th' table-header. (groen en rood).
- Vervolgens begint de volgende rij 'tr'.
- En dan 2x een data-cel 'td'. (komkommer, tomaat).

Een tabel in HTML lijkt wel wat op een spreadsheet. Je kunt ook cellen samenvoegen...

Met het attribuut colspan kun je aangeven dat een data-cel over meerdere kolommen gaat.

```
< table > < tr > < th colspan = " 2 " > Groente </ th > </ tr > < tr > < td > komkommer </ td > < td > tomaat </ td > </ tr >
</ table >
```

| Groente   | Groente   |
|-----------|-----------|
| komkommer | tomaat    |

Met het rowspan-attribuut kun je een cel over meerdere rijen laten gaan....

```
< table > < tr > < th rowspan = " 2 " > Groente </ th > < td > komkommer </ td > </ tr > < tr > < td > tomaat </ td > </ tr >
</ table >
```

| Groente   | komkommer   |
|-----------|-------------|
| Groente   | tomaat      |

Hieronder zowel colspan als rowspan toegepast..

```
< table > < th > < td colspan = " 2 " > Tabel </ td > </ th > < tr > < th rowspan = " 2 " > Groente </ th > < td > komkommer </ td > </ tr > < tr > < td > tomaat </ td > </ tr >
</ table >
```

| Tabel   | Tabel     |
|---------|-----------|
| Groente | komkommer |
| Groente | tomaat    |

#### Opdracht 7.1 Zelf tabellen maken.

Maak minimaal 3 tabellen na van de tabellen die je hier kunt downloaden: [Tabellen downloaden](https://static.edutorial.nl/html/tabellen.zip)

In de video's wordt uitgelegd hoe je tabellen maakt en er wordt een complexe tabel geanalyseerd en nagebouwd:

### Onderwerpen

- [Tabellen](#tabellen)
### Pagina's

[Introductie](/php/introductie)

[PHP code maken](/php/php-code-maken)

[PHP variabelen](/php/php-variabelen)

[Condities](/php/condities)

[Tekstbewerkingen](/php/tekstbewerkingen)

[Loops](/php/loops)

[Formulieren](/php/formulieren)

[Sessions](/php/sessions)

[Functions](/php/functions)

[Opdracht Pokerio](/php/opdracht-pokerio)

[Opdracht Casino](/php/opdracht-casino)

[Proeftoetsen](/php/proeftoetsen)

[Toets](/php/toets)

[Hertoets](/php/hertoets)

[Introductie](/php/introductie)

[PHP code maken](/php/php-code-maken)

[PHP variabelen](/php/php-variabelen)

[Condities](/php/condities)

[Tekstbewerkingen](/php/tekstbewerkingen)

[Loops](/php/loops)

[Formulieren](/php/formulieren)

[Sessions](/php/sessions)

[Functions](/php/functions)

[Opdracht Pokerio](/php/opdracht-pokerio)

[Opdracht Casino](/php/opdracht-casino)

[Proeftoetsen](/php/proeftoetsen)

[Toets](/php/toets)

[Hertoets](/php/hertoets)

# Starten met PHP

## Formulieren

PHP is ideaal om websites dynamisch te maken. Je kan een webapplicatie laten reageren op input van gebruikers. Formulieren zijn hierbij een fantastisch hulpmiddel. Denk bijvoorbeeld aan een inlogscherm of een registratieformulier. Je kunt de pagina's voor gebruikers personaliseren!

Met PHP kun je de input van gebruikers afvangen en verwerken. De basis hiervoor is een formulier:

```
< form action = " check_credentials.php " method = " post " > < label for = " login " > Login </ label > < input type = " email " id = " login " name = " login " required > < label for = " password " > Password </ label > < input type = " password " id = " password " name = " password " required > < input type = " submit " > </ form >
```

Login

Password

Met bovenstaand formulier kun je de inloggegevens van de gebruiker checken. De code hieronder laat de code zien van "check\_credentials.php". De pagina wordt aangeroepen als de gebruiker op de submit-button klikt.

```
< h3 > Dit zijn de gegevens uit het formulier </ h3 >
< ul > < li > Login: <?php echo $_POST [ 'login' ] ; ?> </ li > < li > password: <?php echo $_POST [ 'password' ] ; ?> </ li >
</ ul >
```

Gegevens uit een formulier die met de methode 'POST' zijn verstuurd, worden door PHP opgevangen in $\_POST.

$\_POST is een associatieve array die door PHP wordt beheerd. In een associatieve array worden alle gegevens gelabeled. Het label wordt overgenomen uit de 'name' van het formulier.

```
< input type = " text " name = " broodje_kaas " id = " test " >
```

De ingevoerde waarde in het tekstveld kun je opvragen en weergeven met:

```
<?php echo $_POST [ 'broodje_kaas' ] ;
?>
```

Door condities toe te passen kun je ervoor zorgen dat je op basis van gebruikersinput de content van je applicatie aanpast.

Bijvoorbeeld door de naam en het wachtwoorde te controleren...

```
<?php if ( $_POST [ 'username' ] == "admin" && $_POST [ 'password' ] == "1234" ) { echo "Hey administratoortje. Lekker bezig!" ; } else { echo "No way administrator-wannabee, geen toegang voor jou!" } //Merk op dat bovenstaande code leuk is om te testen, maar in productie niet gebruikt kan worden! //Don't try this at home, deze code is absoluut niet veilig!!
?>
```

### Onderwerpen

- [Formulieren](#formulieren)
### Pagina's

[Introductie](/php2/introductie)

[PHP en MySQL](/php2/php-en-mysql)

[CRUD applicatie](/php2/crud-applicatie)

[Werken met bestanden](/php2/werken-met-bestanden)

[OO Programmeren](/php2/oo-programmeren)

[Access Modifiers](/php2/access-modifiers)

[Inheritance](/php2/inheritance)

[Project Gallery](/php2/project-gallery)

[Interfaces](/php2/interfaces)

[MVC](/php2/mvc)

[Composer](/php2/composer)

[Radiostation Kraeken](/php2/radiostation-kraeken)

[Opdracht top-10 app](/php2/opdracht-top-10-app)

[Introductie](/php2/introductie)

[PHP en MySQL](/php2/php-en-mysql)

[CRUD applicatie](/php2/crud-applicatie)

[Werken met bestanden](/php2/werken-met-bestanden)

[OO Programmeren](/php2/oo-programmeren)

[Access Modifiers](/php2/access-modifiers)

[Inheritance](/php2/inheritance)

[Project Gallery](/php2/project-gallery)

[Interfaces](/php2/interfaces)

[MVC](/php2/mvc)

[Composer](/php2/composer)

[Radiostation Kraeken](/php2/radiostation-kraeken)

[Opdracht top-10 app](/php2/opdracht-top-10-app)

# PHP Object georiënteerd

## Inheritance

Een eigenschap van een klasse is de mogelijkheid van overerving (= nederlands voor inheritance).

Overerving kun je toepassen als je objecten hebt die op elkaar lijken en eigenschappen van elkaar kunnen overnemen.

Neem bijvoorbeeld een applicatie over koeien! We starten met een klasse Koe!

Een koe heeft 4 poten, hij roept boe en hij eet gras

Dus:

```
class Koe
{ public int $aantal_poten ; public string $kleur ; public string $voer ; public string $geluid ; public function __construct ( ) { $this -> aantal_poten = 4 ; $this -> kleur = "geel met wit" ; $this -> voer = "gras" ; $this -> geluid = "Boe" ; } public function asText ( ) { echo 'Ik ben een koe met ' . $this -> aantal_poten . ' poten,  
        ik ben grotendeels ' . $this -> kleur . ' en ik lust graag ' . $this -> voer . " en 
        ik roep " . $this -> geluid . "<br>" ; }
}
```

Toch zijn een bruine koe, en een lakenvel allebei koeien, maar wel van een andere soort.

Er zijn dus overeenkomsten en een aantal verschillen. De klasse bruine koe overerft het aantal\_poten en het geluid, maar het voer van de koe en de kleur verschillen.

```
class BruineKoe extends Koe
{ public function __construct ( ) { parent :: __construct ( ) ; $this -> kleur = 'bruin' ; $this -> voer = 'gras en bix' ; }
}
class LakenVel extends Koe
{ public function __construct ( ) { parent :: __construct ( ) ; $this -> kleur = 'zwart met wit' ; $this -> voer = 'gras' ; }
}
```

In de constructor van de bruine koe en de lakenvel wordt met parent::\_\_construct() de constructor van de Koe aangeroepen. Alle koeien hebben 4 poten. In de constructor van Koe worden die 4 poten geïnitialiseerd (= van een beginwaarde voorzien).

Bij de bruine koe wordt de constructor nog aangevuld met de kleur 'bruin' en het voer 'gras en bix'. Op dezelfde manier wordt de Lakenvel aangepast.

```
$bkoe = new BruineKoe ( ) ;
$bkoe -> asText ( ) ;
$lkoe = new LakenVel ( ) ;
$lkoe -> asText ( ) ;
```

De volgende teksten worden op het scherm getoond:

- Ik ben een koe met 4 poten, ik ben grotendeels bruin en ik lust graag gras en bix en ik roep Boe.
- Ik ben een koe met 4 poten, ik ben grotendeels zwart met wit en ik lust graag gras en ik roep Boe.

## Toets

Schrijf je in op [de site](https://mdl.edutorial.nl/) en schrijf je in voor de cursus OOPHP.

Volg

[deze link](https://mdl.edutorial.nl/mod/quiz/view.php?id=4) om de toets te maken.

## Opdracht Models

Een model is in dit geval een klasse voor een tabel in een database. Door gebruik te maken van deze klasse en vervolgens een subklasse te maken voor iedere tabel in de database kun je veel code hergebruiken.

Het ophalen van alle records uit een tabel is steeds weer dezelfde sql-query. Het enige dat steeds verandert is de tabelnaam.

- Clone de repository: [https://github.com/siewers32/models](https://github.com/siewers32/models)
- importeer mdb.sql in je mysql-server
- Bestudeer de code:
    - Er zijn 3 klassen
    - DB met een methode om een databaseconnectie op te zetten
    - Model is een abstracte klasse. Je kunt de functionaliteit uit deze klasse alleen gebruiken als je een subklasse aanmaakt
    - UserModel is een subklasse van Model
- Maak een nieuwe klasse MovieModel aan
    - Bestudeer mdb.sql
    - Net als in UserModel pas je de waarden voor table, fields en primary key (pk) aan.
- Gebruik MovieModel om alle movies weer te geven
- Maak een formulier om nieuwe movies toe te kunnen voegen

### Onderwerpen

- [Inheritance](#inheritance)
- [Toets](#toets)
- [Opdracht Models](#opdracht-models)
### Pagina's

[Introductie](/python/introductie)

[Python installeren](/python/python-installeren)

[Werkwijze](/python/werkwijze)

[Variabelen](/python/variabelen)

[Berekeningen](/python/berekeningen)

[Tekstfuncties](/python/tekstfuncties)

[Lists](/python/lists)

[Input functions](/python/input-functions)

[Loops en lists](/python/loops-en-lists)

[Condities](/python/condities)

[Werken met tekst](/python/werken-met-tekst)

[Foutafhandeling](/python/foutafhandeling)

[Functions](/python/functions)

[Modules](/python/modules)

[PyPi](/python/pypi)

[Projectopdrachten](/python/projectopdrachten)

[Introductie](/python/introductie)

[Python installeren](/python/python-installeren)

[Werkwijze](/python/werkwijze)

[Variabelen](/python/variabelen)

[Berekeningen](/python/berekeningen)

[Tekstfuncties](/python/tekstfuncties)

[Lists](/python/lists)

[Input functions](/python/input-functions)

[Loops en lists](/python/loops-en-lists)

[Condities](/python/condities)

[Werken met tekst](/python/werken-met-tekst)

[Foutafhandeling](/python/foutafhandeling)

[Functions](/python/functions)

[Modules](/python/modules)

[PyPi](/python/pypi)

[Projectopdrachten](/python/projectopdrachten)

# Python basis

## Input functions

Python is veelzijdig, je kunt er desktop-apps mee maken, websites, maar je kunt er ook interactieve programma's mee maken die draaien vanaf de command-line.

Om input van gebruikers te kunnen verwerken kun je gebruik maken van de gelijknamige functie

```
input()
```

## User input is altijd van het type string

Wat je ook invult het resultaat is altijd een string.

Je kunt berekeningen maken met invoer via

`input()` , maar dan moet je de ingevoerde gegevens omzetten naar een integer of een float.

```
num = input ( "Geef me een nummertje tussen 0 en 10 \n" )
print ( num * 5 ) Geef me een nummertje tussen 0 en 10
9
99999
```

## Typecasting

In plaats van de uitkomst van 9 * 5 wordt de variabele num als een string gezien en wordt zodanig 5 keer herhaald dus 99999. Om met input te kunnen rekenen moet de waarde gecast worden naar een ander type. Casting is het omzetten van string naar integer of van integer naar float. Casting lukt niet altijd. De letter "A" is geen getal, dus als je een letter naar een integer probeert te casten krijg je een ValueError.

Hieronder de aangepaste code

```
num = int ( input ( "Geef me een nummertje tussen 0 en 10 \n" ) )
print ( num * 5 ) Geef me een nummertje tussen 0 en 10
9
45
```

Mogelijke conversies:

```
a = "1" num = int ( a ) num = float ( num )
print ( num )
#output 1.0 a = "Tekstje" a = tuple ( a ) a = list ( a ) a . reverse ( )
print ( a )
#output
[ 'e' , 'j' , 't' , 's' , 'k' , 'e' , 'T' ]
```

### Onderwerpen

- [Input functions](#input-functions)
- [User input is altijd van het type string](#user-input-is-altijd-van-het-type-string)
- [Typecasting](#typecasting)
### Pagina's

[Introductie](/css/introductie)

[Starten met CSS](/css/starten-met-css)

[Classes en Ids](/css/classes-en-ids)

[Boxmodel](/css/boxmodel)

[Units en maten](/css/units-en-maten)

[Fonts](/css/fonts)

[Display en position](/css/display-en-position)

[Flexbox](/css/flexbox)

[CSS Grid](/css/css-grid)

[Media Queries](/css/media-queries)

[Projecten](/css/projecten)

[Introductie](/css/introductie)

[Starten met CSS](/css/starten-met-css)

[Classes en Ids](/css/classes-en-ids)

[Boxmodel](/css/boxmodel)

[Units en maten](/css/units-en-maten)

[Fonts](/css/fonts)

[Display en position](/css/display-en-position)

[Flexbox](/css/flexbox)

[CSS Grid](/css/css-grid)

[Media Queries](/css/media-queries)

[Projecten](/css/projecten)

# CSS

## Flexbox

Flexbox is een redelijk nieuwe functionaliteit in CSS. Voorheen kon je elementen positioneren door ze uit de element-flow te halen met de eigenschappen float en position, maar je moest dan toch wat 'hacks' gebruiken om elementen in de juiste positie te krijgen. Flexbox biedt een oplossing om elementen of verticaal of horizontaal goed te positioneren (1-dimensionaal).

In het volgende hoofdstuk wordt Grid behandeld. Grid is een tweede mogelijkheid om beter te positioneren. Grid werkt 2-dimensionaal.

Een veel voorkomend voorbeeld is een website met een header waarin een logo links wordt geplaatst en de navigatie rechts....

```
< style > div#logo { float : left ; background-color : black ; color : white ; font-size : 24px ; font-weight : 800 ; } nav { float : right ; }
</ style >
< header > < div id = " logo " > L </ div > < nav > < a href = " #home " > home </ a > < a href = " #producten " > producten </ a > < a href = " #overons " > over ons </ a > < a href = " #contact " > contact </ a > </ nav >
</ header >
```

L

[home](#home)

[producten](#producten)

[over ons](#overons)

[contact](#contact)

Het lijkt er wel op, maar je ziet dat het grijze vlak (de header) niet meer doorloopt achter het logo en de navigatielinks. De eigenschap float maakt elementen 'zwevend' door ze uit de normale element-flow te halen. Ze nemen dan ook geen ruimte meer in beslag t.o.v. de omliggende elementen. Er is een 'hack' nodig om de header achter het logo en de navigatie door te laten lopen.

```
< style > header:after { content : '' ; display : block ; clear : both ; }
</ style >
```

L

[home](#home)

[producten](#producten)

[over ons](#overons)

[contact](#contact)

Grid en flexbox bieden oplossingen voor dit soort layout-problemen. Geen ingewikkelde hacks meer, maar een heldere structuur en logische waarden en eigenschappen.

In Flexbox kunnen we bovenstaand probleem makkelijk oplossen.....

```
< style > header { display : flex ; flex-direction : row ; justify-content : space-between ; }
</ style >
```

Hiermee geef je aan dat de elementen in de header in de 'row'-richting (=horizontaal) worden verdeeld.

Met 'justify-content: space-between' wordt bepaald dat de ruimte die overblijft wordt verdeeld tussen de elementen.

Het logo komt links, de 'nav' komt helemaal rechts want de ruimte die overblijft komt tussen de elementen.

L

[home](#home)

[producten](#producten)

[over ons](#overons)

[contact](#contact)

Hieronder nog een paar voorbeelden met flexbox...

```
< style >
div#container { display : flex ; justify-content : space-between ;
}
div.item { height : 50px ; width : 50px ;
}
</ style >
< div id = " container " > < div class = " item " > </ div > < div class = " item " > </ div > < div class = " item " > </ div >
</ div >
```

```
< style >
div#container { display : flex ; justify-content : space-between ; flex-direction : column ; height : 200px ;
}
div.item { height : 50px ; width : 50px ; background-color : red ;
}
</ style >
< div id = " container " > < div class = " item " > </ div > < div class = " item " > </ div > < div class = " item " > </ div > < div class = " item " > </ div > < div class = " item " > </ div >
</ div >
```

De flexitems worden onder elkaar geplaatst door de eigenschap 'flex-direction' met waarde 'column'. Er kunnen maar 3 blokjes van 50 pixels onder elkaar. vandaar dat de andere twee blokjes op de helft van de 'wrapper' worden geplaatst. Space-between zorgt er weer voor dat alle ruimte die overblijft wordt verdeeld tussen de elementen.

Er is nog veel meer mogelijk met flexbox. Op [MDN](https://developer.mozilla.org/en-US/docs/Learn/CSS/CSS_layout/Flexbox) en [W3schools](https://www.w3schools.com/css/css3_flexbox.asp) vindt je uitgebreide uitleg en overzichten van de verschillende eigenschappen van de flex-container en de flex-items. [CSS-tricks](https://css-tricks.com/snippets/css/a-guide-to-flexbox/) heeft ook een uitgebreide uitleg over flexbox.

### Onderwerpen

- [Flexbox](#flexbox)
### Pagina's

[Introductie](/dbq/introductie)

[Installeren](/dbq/installeren)

[Postgresql](/dbq/postgresql)

[Eenvoudige queries](/dbq/eenvoudige-queries)

[Gegevens filteren](/dbq/gegevens-filteren)

[CRUD](/dbq/crud)

[Database maken](/dbq/database-maken)

[Aggregatie functies](/dbq/aggregatie-functies)

[Tabellen combineren](/dbq/tabellen-combineren)

[Permissies](/dbq/permissies)

[CSV bestanden importeren](/dbq/csv-bestanden-importeren)

[Introductie](/dbq/introductie)

[Installeren](/dbq/installeren)

[Postgresql](/dbq/postgresql)

[Eenvoudige queries](/dbq/eenvoudige-queries)

[Gegevens filteren](/dbq/gegevens-filteren)

[CRUD](/dbq/crud)

[Database maken](/dbq/database-maken)

[Aggregatie functies](/dbq/aggregatie-functies)

[Tabellen combineren](/dbq/tabellen-combineren)

[Permissies](/dbq/permissies)

[CSV bestanden importeren](/dbq/csv-bestanden-importeren)

# Database queries

## Permissies

In eem database management systeem (DBMS oftewel database-server) moet worden aangegeven wie er toegang heeft tot de data van de gegevens. In een offline situatie is het gebruikelijk om namen en wachtwoorden simpel te houden en vooral alle rechten toe te kennen aan de gebruiker 'root'.

## Backend voor applicaties

Zodra de database gebruikt gaat worden door meer gebruikers moet er op een veilige manier omgegaan worden met permissies.

Vaak zal een database worden gebruikt als 'backend' voor applicaties. De applicatie moet dan (net als een gebruiker) inloggen op de database om toegang te krijgen tot de gegevens.

In PHP gaat dat zo....

```
$connection = new PDO ( 'mysql:host=localhost;port=3306;dbname=test' , 'gebruiker' , 'geheim' ) ;
```

## Gebruikers aanmaken

De applicatie heeft toegang nodig m.b.v een naam en een wachtwoord. Gebruik hier een sterke naam en een sterk wachtwoord! Afhankelijk van de applicatie moeten we de gebruiker (=applicatie) voldoende rechten geven om de acties te doen die nodig zijn.

NB: In de applicatie wordt geregeld welke gebruikers toegang hebben tot data en acties.

De applicatie moet minimaal de permissies bieden aan de gebruiker met de meeste rechten in de applicatie. Meestal betekent dit dat een applicatie de CRUD acties uit moet kunnen voeren. Een applicatie hoeft over het algemeen geen tabellen aan te kunnen maken of aan te passen, laat staan dat een applicatie zelf databases moet kunnen creëren.

Voor een php-applicatie wordt een gebruiker aangemaakt die CRUD-acties uit kan voeren, maar de database verder niet kan beheren. Eerst de gebruiker aanmaken....

```
create user 'newuser' @'localhost' identified by 'password' ;
```

Vervang newuser en password door veilige gegevens. Bijvoorbeeld...

```
create user 'fk5fdVr.' @'localhost' identified by 'deksli^kffk()dfk.S_' ;
```

## Permissies toekennen

De nieuwe gebruiker kan in eerste instantie nog helemaal niets. Hieronder krijgt de nieuwe gebruiker de rechten om records aan te maken, aan te passen en te verwijderen (CRUD).

```
grant select , insert , update , delete ON school . * TO 'fk5fdVr.' @'localhost' ;
```

Wanneer de vers aangemaakte gebruiker inlogt is dit het resultaat wanneer hij een overzicht van de beschikbare databases opvraagt:

```
show databases ;
+ --------------------+
| Database |
+ --------------------+
| information_schema |
| school |
+ --------------------+
```

Er zijn meer databases in de database-server aanwezig, maar daar heeft deze gebruiker geen toegang toe.

Het gaat niet lukken om tabellen aan te passen, aan te maken of te verwijderen. De gebruiker kan alleen records bekijken, toevoegen, aanpassen of verwijderen. Precies dat wat nodig is, is ook mogelijk!

Hieronder een stukje php-code om alle records uit de tabel cursist weer te geven...

## Connectie vanuit applicaties

```
$dsn = 'mysql:host=localhost;port=3306;dbname=school' ;
$con = new PDO ( $dsn , 'fk5fdVr.' , 'deksli^kffk()dfk.S_' ) ;
$stmt = $con -> prepare ( "select * from cursist" ) ;
$stmt -> execute ( ) ;
$result = $stmt -> fetchAll ( PDO :: FETCH_ASSOC ) ;
print_r ( $result ) ;
```

In python gaat dat zo..

```
import pymysql . cursors # Connect to the database con = pymysql . connect ( host = 'localhost' , user = 'fk5fdVr.' , password = 'deksli^kffk()dfk.S_' , database = 'school' , port = 3306 , charset = 'utf8mb4' , cursorclass = pymysql . cursors . DictCursor )
try : with con . cursor ( ) as cur : cur . execute ( 'SELECT * FROM cursist' ) rows = cur . fetchall ( ) for row in rows : print ( row )
finally : con . close ( )
```

- [Proefopdrachten examens met python-mysql](https://www.edutorial.nl/python/projectopdrachten/)
- [Hier alles over PDO en PHP op phpdelusions.net](https://phpdelusions.net/pdo)

### Onderwerpen

- [Permissies](#permissies)
- [Backend voor applicaties](#backend-voor-applicaties)
- [Gebruikers aanmaken](#gebruikers-aanmaken)
- [Permissies toekennen](#permissies-toekennen)
- [Connectie vanuit applicaties](#connectie-vanuit-applicaties)
### Pagina's

[Introductie](/dbq/introductie)

[Installeren](/dbq/installeren)

[Postgresql](/dbq/postgresql)

[Eenvoudige queries](/dbq/eenvoudige-queries)

[Gegevens filteren](/dbq/gegevens-filteren)

[CRUD](/dbq/crud)

[Database maken](/dbq/database-maken)

[Aggregatie functies](/dbq/aggregatie-functies)

[Tabellen combineren](/dbq/tabellen-combineren)

[Permissies](/dbq/permissies)

[CSV bestanden importeren](/dbq/csv-bestanden-importeren)

[Introductie](/dbq/introductie)

[Installeren](/dbq/installeren)

[Postgresql](/dbq/postgresql)

[Eenvoudige queries](/dbq/eenvoudige-queries)

[Gegevens filteren](/dbq/gegevens-filteren)

[CRUD](/dbq/crud)

[Database maken](/dbq/database-maken)

[Aggregatie functies](/dbq/aggregatie-functies)

[Tabellen combineren](/dbq/tabellen-combineren)

[Permissies](/dbq/permissies)

[CSV bestanden importeren](/dbq/csv-bestanden-importeren)

# Database queries

## CSV bestanden importeren

Soms heb je al een database structuur, maar krijg je later nieuwe nieuwe data die je aan een tabel toe wilt voegen.

Het kan gaan om data uit Excel-bestanden of data uit een IoT omgeving. In dit hoofdstuk kun je zien hoe je de bestaande data uit een tabel kunt verwijderen en hoe je nieuwe data toevoegd.

## Voorbeeld

Eerder is er gebruik gemaakt van een database `school` . De database bevat 4 tabellen...

```
MariaDB [ ( none ) ] > use school ;
Database changed
MariaDB [ school ] > show tables ;
+ ------------------+
| Tables_in_school |
+ ------------------+
| c_regel |
| cursist |
| cursus |
| docent |
+ ------------------+
4 rows in set ( 0.010 sec )
```

Stel er wordt nieuwe data aangeleverd (bijv. de gegevens van een andere school). Welke handelingen moet je doen om de database te legen en de nieuwe data te importeren.

- Bestaande tabellen leegmaken, hier moet je rekening mee houden:
    - Je kunt geen cursisten verwijderen die nog gekoppeld zijn aan een cursus
    - Je kunt geen cursussen verwijderen waar nog cursisten aan zijn gekoppeld.
    - De volgorde waarin je gegevens verwijderd is dus belangrijk!

```
MariaDB [ school ] > show fields from c_regel ;
+ -----------+--------------+------+-----+---------+-------+
| Field | Type | Null | Key | Default | Extra |
+ -----------+--------------+------+-----+---------+-------+
| curs_code | varchar ( 8 ) | YES | | NULL | |
| cursistnr | varchar ( 4 ) | YES | | NULL | |
| cijfer | decimal ( 2 , 0 ) | YES | | NULL | |
| betaald | decimal ( 6 , 2 ) | YES | | NULL | |
+ -----------+--------------+------+-----+---------+-------+
4 rows in set ( 0.042 sec )
```

- In dit geval is de volgorde van verwijderen als volgt:
    - c\_regel (in c\_regel staat het cursistnr en de curs\_code)
    - docent (docent is niet gekoppeld aan andere tabellen)
    - cursist (c\_regel is leeg, dus cursist kan worden verwijderd)
    - cursus (c\_regel is leeg, dus cursu kan worden verwijderd)

Voer de volgende queries uit:

```
truncate c_regel ;
truncate docent ;
truncate cursist ;
truncate cursus ;
```

NB: `truncate` verwijdert alle records uit een tabel. De identity ('id') wordt ook gereset en begint weer bij 1. `delete from c_regel` verwijdert ook alle records uit de tabel, maar als er weer nieuwe records worden toegevoegd zal het oorspronkelijke id weer worden opgehoogd. (hoogste id was bijv. 100, nieuwe records invoegen starten bij 101...).

## CSV-data importeren

- In een csv bestand is ieder record opgeslagen in 1 regel.
- In onderstaand voorbeeld bestaat de eerste regel uit de veldnamen
- Iedere volgende regel is data (in dit geval personeelsgegevens)

```
voorbeeld 1:
id , title , firstname , lastname , email , jobtitle
1 , mevr. , Liam , Polat , l.polat@superduper-markets.com , verkoopassistent
2 , dhr. , Ian , van der Horst , i.vanderhorst@superduper-markets.com , magazijnmedewerker
3 , mevr. , Riley , Yüksel , r.yüksel@superduper-markets.com , medewerker administratie
```

- Hieronder een voorbeeld van dezelfde data, ook in CSV-format, maar nu zonder eerste regel met veldnamen, alle velden zijn ingesloten door `""` en de data is gescheiden door `;` in plaats van `,` .
- CSV-data kan dus in verschillende vormen worden gepresenteerd.

```
voorbeeld 2:
"1" ; "mevr." ; "Liam" ; "Polat" ; "l.polat@superduper-markets.com" ; "verkoopassistent"
"2" ; "dhr." ; "Ian" ; "van der Horst" ; "i.vanderhorst@superduper-markets.com" ; "magazijnmedewerker"
"3;" mevr. ";" Riley ";" Yüksel ";" r.yüksel@superduper-markets.com ";" medewerker administratie "
```

Om CSV-data op de juiste manier te importeren moet je rekening houden met de verschillende verschijningsvormen.

```
Data import voorbeeld 1:
LOAD DATA INFILE "C:/Users/jsiewers/Downloads/school/cursus.csv" \
INTO TABLE cursus \
COLUMNS TERMINATED BY ' , ' \
LINES TERMINATED BY '\n' \
IGNORE 1 LINES;
```

```
Data import voorbeeld 2:
LOAD DATA INFILE "C:/Users/jsiewers/Downloads/school/cursus.csv" \
INTO TABLE cursus \
COLUMNS TERMINATED BY ';' \
ENCLOSED BY ' " ' \
LINES TERMINATED BY '\n' \
IGNORE 0 LINES;
```

### Onderwerpen

- [CSV bestanden importeren](#csv-bestanden-importeren)
- [Voorbeeld](#voorbeeld)
- [CSV-data importeren](#csv-data-importeren)
### Pagina's

[Introductie](/html/introductie)

[Starten met HTML](/html/starten-met-html)

[HTML structuur](/html/html-structuur)

[Veel voorkomende tags](/html/veel-voorkomende-tags)

[Bestanden beheren](/html/bestanden-beheren)

[Eerste website](/html/eerste-website)

[Tabellen](/html/tabellen)

[Afbeeldingen aanpassen](/html/afbeeldingen-aanpassen)

[Formulieren](/html/formulieren)

[Website vanaf schets](/html/website-vanaf-schets)

[Hosting](/html/hosting)

[Tot slot](/html/tot-slot)

[Introductie](/html/introductie)

[Starten met HTML](/html/starten-met-html)

[HTML structuur](/html/html-structuur)

[Veel voorkomende tags](/html/veel-voorkomende-tags)

[Bestanden beheren](/html/bestanden-beheren)

[Eerste website](/html/eerste-website)

[Tabellen](/html/tabellen)

[Afbeeldingen aanpassen](/html/afbeeldingen-aanpassen)

[Formulieren](/html/formulieren)

[Website vanaf schets](/html/website-vanaf-schets)

[Hosting](/html/hosting)

[Tot slot](/html/tot-slot)

# HTML 5

## Afbeeldingen aanpassen

Om afbeeldingen aan te kunnen passen heb je een photo-editor nodig. In deze cursus gebruiken we op windows het programma paint.net op de mac is dat voorvertoning.

Er zijn gratis editors die veel meer opties hebben, maar meer is niet altijd beter.

Gimp is bijvoorbeeld een open source kloon van Photoshop.

Adobe Photoshop is de standaard als het gaat om beeldbewerking,

maar daar hangt dan ook een prijskaartje aan.

Als software developer hoef je niet een geweldenaar te zijn op het gebied van beeldbewerking, maar je moet wel met een technisch oog kunnen kijken naar afbeeldingen en je moet afbeeldingen kunnen optimaliseren voor het gebruik op internet.

De volgende handelingen zijn van belang:

- Je kiest voor het meest geschikte bestandsformaat voor afbeeldingen
- Je kunt de bestandsgrootte van afbeeldingen optimaliseren
- Je kunt de kwaliteit van afbeeldingen positief beïnvloeden.
- Je kunt afbeeldingen uitsnijden en bijwerken voor gebruik op internet.

Als webontwikkelaar wil je graag afbeeldingen met een zo hoog mogelijke kwaliteit, maar met een zo klein mogelijke bestandsgrootte.

Alle afbeeldingen moeten over het (internet)netwerk naar je computer worden gestuurd en dat kost tijd.

Voor iedere website geldt: 'All you need is speed!'

## Bestandsformaat kiezen

Je kunt afbeeldingen grofweg in 3 categorieën indelen.

- lijntekeningen zoals logo's en beeldmerken
- clip-art afbeeldingen.
    - Dit zijn afbeeldingen die weinig kleuren bevatten
- Foto's
    - Foto's bestaan uit miljoenen kleuren.

### Lijntekeningen

Logo's, symbolen, letters en beeldmerken bestaan meestal uit een paar kleuren en vormen.

Deze vormen kun je maken met programma's die vectortekeningen ondersteunen. Denk hierbij aan Adobe Illustrator of Inkscape (free).

De afbeeldingen worden gemaakt door punten te zetten en deze met lijnen te verbinden.

Het voordeel van vectortekeningen is dat ze output-onafhankelijk zijn.

Je kunt vectortekeningen schalen zonder dat er kwaliteitsverlies optreedt en vectorbestanden zijn klein!

Je bewaart vectorbestanden voor internettoepassingen in .svg formaat.

(filmpje over illustrator)

### Clipart

Clipart zit een beetje tussen vector en foto in.

Denk hierbij aan illustraties waar niet alleen vaste lijnen en vormen zijn gebruikt,

maar ook verlooptinten en schaduwen. Deze illustraties kun je niet met vectoren maken.

Clipart afbeeldingen bestaan uit pixels. Het aantal pixels en het aantal kleuren bepaald uiteindelijk de bestandsgrootte.

Clipart afbeeldingen kun je meestal kleiner maken door het aantal kleuren te verminderen.

Het bestandsformaat waar je dit mee kan doen is .png.

#### Foto's

Foto's bestaan uit pixels en miljoenen kleuren. Dit levert in 'raw'-formaat grote bestanden op.

Je kunt foto's comprimeren (= kleiner maken) door overbodige kleuren weg te laten.

Een foto van een blauwe lucht bestaat uit heel veel pixels met (bijna) dezelfde kleur. Door deze informatie slim op te slaan, kun je kleinere bestanden maken.

Door de kleurverschillen tussen de blauwe pixels te verminderen doe je wel concessies aan de kwaliteit.

Het bestandsformaat waar je foto's in bewaard is .jpg

## Foto's bijsnijden

Om foto's passend te maken voor gebruik op internet moet je het volgende doen:

- De uitsnede bepalen voor de foto
    - Ervoor zorgen dat de foto precies past in de ruimte die beschikbaar is.
    - Uitgerekte of in elkaar gedrukte plaatjes zijn onacceptabel!
- De grootte in pixels bepalen.
    - Wat is het ideale formaat in pixels (resolutie). Minder pixels levert kleinere bestanden!
    - Door het venster van je browser te vergroten of verkleinen kun je een afbeelding laten meeschalen. Dit heeft consequenties voor je beeldgrootte
    - Op sommige websites worden afbeeldingen in meerdere resoluties bewaard.

### Onderwerpen

- [Afbeeldingen aanpassen](#afbeeldingen-aanpassen)
- [Bestandsformaat kiezen](#bestandsformaat-kiezen)
- [Foto's bijsnijden](#foto's-bijsnijden)
### Pagina's

[Introductie](/javascript/introductie)

[Javascript Basis](/javascript/javascript-basis)

[Javascript loops en condities](/javascript/javascript-loops-en-condities)

[Javascript arrays](/javascript/javascript-arrays)

[Javascript en DOM](/javascript/javascript-en-dom)

[Javascript en Formulieren](/javascript/javascript-en-formulieren)

[Javascript functies](/javascript/javascript-functies)

[Javascript listeners](/javascript/javascript-listeners)

[Events in javascript](/javascript/events-in-javascript)

[NodeJS, Express en MySQL](/javascript/nodejs-express-en-mysql)

[Introductie](/javascript/introductie)

[Javascript Basis](/javascript/javascript-basis)

[Javascript loops en condities](/javascript/javascript-loops-en-condities)

[Javascript arrays](/javascript/javascript-arrays)

[Javascript en DOM](/javascript/javascript-en-dom)

[Javascript en Formulieren](/javascript/javascript-en-formulieren)

[Javascript functies](/javascript/javascript-functies)

[Javascript listeners](/javascript/javascript-listeners)

[Events in javascript](/javascript/events-in-javascript)

[NodeJS, Express en MySQL](/javascript/nodejs-express-en-mysql)

# Javascript

## Javascript en DOM

### Leerdoelen

- Je hebt kennis van het Document Object Model
- Je kunt in javascript refereren naar HTML-elementen
- Je kunt reageren op events in javascript

Javascript wordt uitgevoerd door de browser. Je hebt dus geen server nodig!

Met javascript kun je heel goed HTML-elementen bewerken. HTML-elementen bevinden zich in het Document Object Model. De document objects zijn de html-elementen waaruit een pagina is opgebouwd.

Er zijn verschillende manieren om in javascript aan te wijzen welk html-element opgevraagd of bewerkt moet worden. HTML-elementen kun je voorzien van een id. Dit id kun je gebruiken om css eigenschappen aan te koppelen, maar je kunt het ook gebruiken om javascript controle te geven over een element. Id's van elementen moeten daarom wel uniek zijn.

Probeer onderstaande code...

```
<! DOCTYPE html >
< html > < head > < title > Beginnen met Javascript </ title > </ head > < body > < div id = " output " > Hier komt de output van het javascript </ div > < script > console . log ( document . getElementById ( "output" ) ) ; </ script > </ body >
</ html >
```

In de console zie je nu het div-element. Als je op het driehoekje klikt in de console zie vervolgens alle eigenschappen van het div-element.

Sommige elementen kun je aanpassen. Je kunt de waarde van eigenschappen ook opvragen. Probeer maar uit met bijvoorbeeld offetWidth:

```
< script > console . log ( document . getElementById ( "output" ) . offsetWidth )
</ script >
```

De eigenschap 'innerHTML' kun je aanpassen. Je ziet het resultaat in de console en in je browservenster.

```
< script > console . log ( document . getElementById ( "output" ) . innerHTML = "Hey joe" ) ;
</ script >
```

Je kunt ook de stijl aanpassen van elementen met javascript. Als je de achtergrondkleur van de div 'output' wilt veranderen dan kan dat met...

```
document . getElementById ( "output" ) . style . backgroundColor = '#ffaacc' ;
```

Om html-elementen een stijl te geven heb je met javascript dezelfde opties als met css. De eigenschappen in css worden altijd in 'kebab-case' geschreven. Dat betekent dat het altijd kleine letters zijn waarbij woorden worden gescheiden door een '-' streepje. Bijv. background-color, margin-top of padding-left. Dezelfde stijlen worden in javascript in camelCase geschreven (eerste woord kleine letters, opeenvolgende woorden starten met een hoofdletter). Dus backgroundColor, marginTop en paddingLeft.

Hieronder zie je een voorbeeld waarbij een knop reageert op een onclick-event. M.a.w. als je op de knop drukt wordt de code bij `onclick` uitgevoerd....

Deze tekst gaat van kleur veranderen

Verander de tekst van kleur

Zo ziet de code er uit....

```
< div id = "output" > Deze tekst gaat van kleur veranderen < / div >
< button onclick = 'document.getElementById("output").style.color = "#ffaacc";' > Verander de tekst van kleur < / button >
```

## Ander voorbeeld

```
< ! DOCTYPE html >
< html > < head > < title > Beginnen met Javascript < / title > < / head > < body > < div id = "output" > Hier komt de output van het javascript < / div > < p onclick = "drukOpKnop()" > Druk maar op mij ! < / p > < script > let mijndiv = document . getElementById ( "output" ) function drukOpKnop ( ) { console . log ( mijndiv ) ; mijndiv . innerHTML = "Hallo" mijndiv . style . border = "1px black solid" } < / script > < / body >
< / html >
```

### Onderwerpen

- [Javascript en DOM](#javascript-en-dom)
- [Ander voorbeeld](#ander-voorbeeld)
### Pagina's

[Introductie](/php/introductie)

[PHP code maken](/php/php-code-maken)

[PHP variabelen](/php/php-variabelen)

[Condities](/php/condities)

[Tekstbewerkingen](/php/tekstbewerkingen)

[Loops](/php/loops)

[Formulieren](/php/formulieren)

[Sessions](/php/sessions)

[Functions](/php/functions)

[Opdracht Pokerio](/php/opdracht-pokerio)

[Opdracht Casino](/php/opdracht-casino)

[Proeftoetsen](/php/proeftoetsen)

[Toets](/php/toets)

[Hertoets](/php/hertoets)

[Introductie](/php/introductie)

[PHP code maken](/php/php-code-maken)

[PHP variabelen](/php/php-variabelen)

[Condities](/php/condities)

[Tekstbewerkingen](/php/tekstbewerkingen)

[Loops](/php/loops)

[Formulieren](/php/formulieren)

[Sessions](/php/sessions)

[Functions](/php/functions)

[Opdracht Pokerio](/php/opdracht-pokerio)

[Opdracht Casino](/php/opdracht-casino)

[Proeftoetsen](/php/proeftoetsen)

[Toets](/php/toets)

[Hertoets](/php/hertoets)

# Starten met PHP

## Sessions

### Wat ga je leren

- Je gaat leren hoe je variabelen kunt bewaren van de ene pagina naar de andere.
- Je gaat leren hoe je sessions kunt gebruiken voor het bewaren van gebruikers-informatie.

### Wat is een session?

Als een php-pagina wordt opgevraagd van de server, dan zijn alle variabelen beschikbaar totdat er een andere pagina wordt opgevraagd.

Met een sessie wordt bedoeld dat variabelen bewaard blijven ondanks dat er andere pagina's worden geladen.

Een gebruiker die is ingelogd kan op meerdere pagina's zijn naam zien. Dit kan doordat zijn naam in een sessie-variabele is opgeslagen.

### Hoe werkt een sessie

Een sessie in PHP wordt gestart met de functie....

```
<?php session_start ( ) ;
```

Voordat je sessie-variabelen kunt gebruiken moet de php-functie session\_start() worden aangeroepen. Dit moet je op alle pagina's doen waar je sessie-variabelen wilt gebruiken.

Nadat een session is gestart kun je waarden bewaren in de '$\_SESSION'-array;

```
<?php session_start ( ) ; $_SESSION [ 'username' ] = "piet" ;
?> /*--------------Andere pagina-----------------*/ <?php //Op een andere pagina kun je de waarde van $_SESSION['username'] weergeven met: session_start ( ) ; echo $_SESSION [ 'username' ]
?>
```

### Onderwerpen

- [Sessions](#sessions)
### Pagina's

[Introductie](/php2/introductie)

[PHP en MySQL](/php2/php-en-mysql)

[CRUD applicatie](/php2/crud-applicatie)

[Werken met bestanden](/php2/werken-met-bestanden)

[OO Programmeren](/php2/oo-programmeren)

[Access Modifiers](/php2/access-modifiers)

[Inheritance](/php2/inheritance)

[Project Gallery](/php2/project-gallery)

[Interfaces](/php2/interfaces)

[MVC](/php2/mvc)

[Composer](/php2/composer)

[Radiostation Kraeken](/php2/radiostation-kraeken)

[Opdracht top-10 app](/php2/opdracht-top-10-app)

[Introductie](/php2/introductie)

[PHP en MySQL](/php2/php-en-mysql)

[CRUD applicatie](/php2/crud-applicatie)

[Werken met bestanden](/php2/werken-met-bestanden)

[OO Programmeren](/php2/oo-programmeren)

[Access Modifiers](/php2/access-modifiers)

[Inheritance](/php2/inheritance)

[Project Gallery](/php2/project-gallery)

[Interfaces](/php2/interfaces)

[MVC](/php2/mvc)

[Composer](/php2/composer)

[Radiostation Kraeken](/php2/radiostation-kraeken)

[Opdracht top-10 app](/php2/opdracht-top-10-app)

# PHP Object georiënteerd

## Interfaces

Om code te kunnen hergebruiken moet het flexibel zijn en onafhankelijk. In dit hoofdstuk worden 2 manieren besproken om dat te bereiken.

## Abstract classes

Abstract classes zijn classes die eigenlijk nog niet helemaal af zijn. Ze zijn nog niet zo specifiek. Het voorbeeld van de Koe zouden we kunnen gebruiken als een abstract class. Een abstract class kun je niet zo gebruiken. Je moet een sub-class (bijv. LakenVel in het voorbeeld) maken die je wel rechtstreeks kunt gebruiken.

Je kunt een 'extended' (=subklasse) class maken van onderstaande 'class Koe'. In de extended class moet je opnieuw de kleur en het voer instellen. Je kunt de class Koe dus niet rechtstreeks gebruiken, maar wel via een extended class zoals bijv. LakenVel...

```
abstract class Koe
{ public int $aantal_poten ; public string $kleur ; public string $voer ; public function __construct ( ) { $this -> aantal_poten = 4 ; } abstract function doeIets ( ) ; public function asText ( ) { echo 'Ik ben een koe met ' . $this -> aantal_poten . ' poten,  ik ben grotendeels ' . $this -> kleur . ' en ik lust graag ' . $this -> voer . "<br>" ; }
}
```

```
// Dit kan dus niet...
$koe = new Koe ( ) ;
// Je krijgt dan deze error
// Uncaught Error: Cannot instantiate abstract class Koe
```

Hier de extended class LakenVel

```
class LakenVel extends Koe
{ public function __construct ( ) { parent :: __construct ( ) ; $this -> kleur = 'zwart met wit' ; $this -> voer = 'gras' ; } function doeIets ( ) { echo 'Doe iets anders' ; }
}
// Dit kan wel want je kunt wel een subklasse van een abstract class instantiëren.
$koe = new LakenVel ( ) ;
```

## Interfaces

Een interface lijkt op een abstracte klasse, maar bij een interface zijn de methoden nog niet geïmplementeerd, alleen de signatuur van de methode is aanwezig. Er is nog geen code om uit te voeren! Aan de signatuur kun je zien wat de naam is van de functie. Je ziet welke argumenten moeten worden meegestuurd en je ziet of een methode een return-waarde heeft. Een interface werkt als een soort contract. Een interface bepaalt welke methoden en eigenschappen geïmplementeerd moeten worden in een klasse. Vanaf PHP 7.4 kun je het type van variabelen aanduiden. Hierdoor heb je nog meer controle over het 'contract'.

Hier de interface van een Koe! De interface wordt gebruikt in de klasse Koe!. Dat betekent dat alle methoden en eigenschappen uit de interface geïmplementeerd moeten worden (er moet code voor geschreven worden).

Hier een interface voor Koe:

```
interface Koe
{ public function getAantal_poten ( ) : int ; public function setAantal_poten ( $aantal_poten ) : void ; public function setVoer ( $voer ) : void ; public function getVoer ( ) : string ; public function asText ( ) : void ;
}
```

De lakenvel implementeert de interface van Koe. In de class LakenVel worden de methoden voorzien van code. Iedere afgeleide van koe moet deze methoden implementeren. Zo weet je zeker dat alle classes die van Koe zijn afgeleid dezelfde functionaliteit en eigenschappen hebben.

```
class LakenVel implements Koe
{ protected string $voer ; protected int $aantal_poten ; public function getAantal_poten ( ) : int { return $this -> aantal_poten ; } public function setAantal_poten ( $aantal_poten ) : void { $this -> aantal_poten = $aantal_poten ; } public function setVoer ( $voer ) : void { $this -> voer = $voer ; } public function getVoer ( ) : string { return $this -> voer ; } public function asText ( ) : void { echo 'Ik ben een koe met ' . $this -> aantal_poten . ' poten en ik lust graag ' . $this -> voer . "<br>" ; } }
$koe = new LakenVel ( ) ;
$koe -> setAantal_poten ( 4 ) ;
$koe -> setVoer ( 'bix en gras' ) ;
$koe -> asText ( ) ;
```

### Onderwerpen

- [Interfaces](#interfaces)
- [Abstract classes](#abstract-classes)
- [Interfaces](#interfaces-1)
### Pagina's

[Introductie](/python/introductie)

[Python installeren](/python/python-installeren)

[Werkwijze](/python/werkwijze)

[Variabelen](/python/variabelen)

[Berekeningen](/python/berekeningen)

[Tekstfuncties](/python/tekstfuncties)

[Lists](/python/lists)

[Input functions](/python/input-functions)

[Loops en lists](/python/loops-en-lists)

[Condities](/python/condities)

[Werken met tekst](/python/werken-met-tekst)

[Foutafhandeling](/python/foutafhandeling)

[Functions](/python/functions)

[Modules](/python/modules)

[PyPi](/python/pypi)

[Projectopdrachten](/python/projectopdrachten)

[Introductie](/python/introductie)

[Python installeren](/python/python-installeren)

[Werkwijze](/python/werkwijze)

[Variabelen](/python/variabelen)

[Berekeningen](/python/berekeningen)

[Tekstfuncties](/python/tekstfuncties)

[Lists](/python/lists)

[Input functions](/python/input-functions)

[Loops en lists](/python/loops-en-lists)

[Condities](/python/condities)

[Werken met tekst](/python/werken-met-tekst)

[Foutafhandeling](/python/foutafhandeling)

[Functions](/python/functions)

[Modules](/python/modules)

[PyPi](/python/pypi)

[Projectopdrachten](/python/projectopdrachten)

# Python basis

## Loops en lists

Vaak komt het voor dat je een bewerking wilt uitvoeren op alle elementen in een list. Als je een list print, dan zie je ook de haken van de list en komma's tussen de elementen. Stel dat je alle elementen gewoon onder elkaar wilt printen, hoe gaat dat?

```
tovenaars = [ 'tita' , 'merlin' , 'hans klok' ]
print ( tovenaars )
# output
[ 'tita' , 'merlin' , 'hans klok' ]
```

Hieronder worden de tovenaars 1 voor 1 in een loop getoond op het scherm.

```
for tovenaar in tovenaars : print ( tovenaar ) #output tita
merlin
hans klok
```

In de regel `for tovenaar in tovenaars` wordt voor alle tovenaars 1 voor 1 een waarde aan de variabele tovenaar toegekend. Je noemt dit een 'loop' omdat deze actie net zo lang wordt herhaald totdat alle elementen in tovenaars een keer aan de beurt zijn geweest.

- De eerste keer wordt de waarde 'tita' toegekend aan de variabele tovenaar.
- De waarde van tovenaar wordt geprint
- De volgende waarde uit tovenaars wordt opgehaald en opnieuw wordt er geprint
- Dit proces wordt herhaald totdat alle elementen uit de list aan de beurt zijn geweest.

Je ziet dat de regel `print(tovenaar)` iets van de kant af staat. Deze regel is ingesprongen. In Python betekent dit dat de print-opdracht is ingebed in de for-loop. Hier moet je goed op letten, want Python is streng. Als je slordig omgaat met inspringingen dan krijg je foutmeldingen.

```
counter = 0
for tovenaar in tovenaars : counter += 1 # Dit is hetzelfde als counter = counter + 1 # counter wordt dus steeds 1 meer in de loop print ( tovenaar . title ( ) ) print ( f" { tovenaar . title ( ) } is tovenaar { counter } " ) # Je kunt meerdere opdrachten uitvoeren in een loop!
print ( "Zo, dat was het" )
```

Zoals je ziet wordt alle code die is ingesprongen herhaald in de for-loop. Als laatste wordt nog "Zo, dat was het" getoond. Dit is niet ingesprongen. Het valt buiten de loop en wordt na de loop maar 1 keer uitgevoerd. De `:` in de eerste regel can de for-loop en de inspringing bepalen waar de code in de loop begint en waar die eindigt.

## Code herhalen zonder list

Je kunt ook zelf definiëren hoe vaak een loop moet worden gebruikt. Hieronder een voorbeeld:

```
for v in range ( 1 , 3 ) : print ( v )
#output
1
2
```

Met `range()` kun je aangeven hoe vaak de code in de for-loop moet worden herhaald. De variabele v krijgt steeds de eerstvolgende waarde uit de range.

Je ziet dat de loop maar 2x wordt uitgevoerd. De eerste waarde in range wordt getoond, maar de laatste niet!

Je kunt ook nummers overslaan in een range...

```
for v in range ( 2 , 8 , 2 ) : print ( v )
#output
2
4
6
```

Het derde argument in de functie `range()` bepaalt hoeveel er wordt opgeteld bij huidig getal.

De eerste keer wordt 2 weergegeven. Bij 2 wordt 2 opgeteld, dus wordt 4 weergegeven etc. etc.

Het laatste getal 8 wordt niet meer weergegeven!

## Berekeningen in een loop

Je kunt de variabele `v` gebruiken om berekeningen mee uit te voeren. Onderstaand voorbeeld laat zien hoe je iedere v kunt vermenigvuldigen met zichzelf (kwadraat). Het resultaat wordt toegevoegd aan een list!

```
# Een lege list maken lst = [ ]
for v in range ( 2 , 8 , 2 ) : # kwadraat van zichzelf lst . append ( v ** 2 )
print ( lst ) #output
[ 4 , 16 , 36 ]
```

## List comprehensions

Bovenstaand voorbeeld kun je ook nog korter weergeven. Python heeft hiervoor de list comprehension. Je kunt tussen de rechte haken van een list een klein stukje code opnemen waarmee je de list genereert...

```
kwadraten = [ v ** 2 for v in range ( 2 , 8 , 2 ) ]
print ( kwadraten )
#output
[ 4 , 16 , 36 ]
```

## Lists to copy or not to copy

Bekijk onderstaande code...

```
a = [ 1 , 2 , 3 ] b = a
b [ 2 ] = 4
print ( a )
#output
[ 1 , 2 , 4 ]
```

Wat gebeurt hier? Er wordt een lijst `a` gemaakt. `b` wordt gelijk aan `a` . `b` wordt veranderd, maar uit de print-opdracht blijkt dat `a` ook is veranderd!

De opdracht

`b = a` levert alleen een verwijzing op in plaats van een kopie. `a` en `b` verwijzen beide naar dezelfde list!

## Lists slicen

We herhalen het bovenstaande nog een keer maar met 1 klein verschil..

```
a = [ 1 , 2 , 3 ] b = a [ : ] b [ 2 ] = 4
print ( a )
#output
[ 1 , 2 , 3 ]
```

Door de toevoeging van `[:]` wordt er wel een echte kopie gemaakt van `a` !

Met de

`[:]` -syntax kun je met een gedeelte van een list een nieuwe list maken. Met `[:]` geef je aan dat je van alle elementen in een bestaande list een nieuwe list wilt maken. Als je alle elementen vanaf het 1e element in de list wil hebben dan doe je dat zo...

```
my_lst = [ 1 , 2 , 3 , 4 ] nw_list = my_lst [ 1 : ]
print ( nw_list )
#output
[ 2 , 3 , 4 ]
```

Alle elementen tot aan list-element 4...

```
my_lst = [ 1 , 2 , 3 , 4 ] nw_list = my_lst [ : 3 ]
print ( nw_list )
#output
[ 1 , 2 , 3 ]
```

Alle elementen vanaf 1 tot 4

```
my_lst = [ 1 , 2 , 3 , 4 ] nw_list = my_lst [ 1 : 3 ]
print ( nw_list )
#output
[ 2 , 3 ]
```

### Onderwerpen

- [Loops en lists](#loops-en-lists)
- [Code herhalen zonder list](#code-herhalen-zonder-list)
- [Berekeningen in een loop](#berekeningen-in-een-loop)
- [List comprehensions](#list-comprehensions)
- [Lists to copy or not to copy](#lists-to-copy-or-not-to-copy)
- [Lists slicen](#lists-slicen)
### Pagina's

[Introductie](/css/introductie)

[Starten met CSS](/css/starten-met-css)

[Classes en Ids](/css/classes-en-ids)

[Boxmodel](/css/boxmodel)

[Units en maten](/css/units-en-maten)

[Fonts](/css/fonts)

[Display en position](/css/display-en-position)

[Flexbox](/css/flexbox)

[CSS Grid](/css/css-grid)

[Media Queries](/css/media-queries)

[Projecten](/css/projecten)

[Introductie](/css/introductie)

[Starten met CSS](/css/starten-met-css)

[Classes en Ids](/css/classes-en-ids)

[Boxmodel](/css/boxmodel)

[Units en maten](/css/units-en-maten)

[Fonts](/css/fonts)

[Display en position](/css/display-en-position)

[Flexbox](/css/flexbox)

[CSS Grid](/css/css-grid)

[Media Queries](/css/media-queries)

[Projecten](/css/projecten)

# CSS

## CSS Grid

In den beginne was het World Wide Web en HTML vooral bedoeld als alternatief voor de dikke encyclopedie. Je kon nu veel makkelijker informatie terugvinden omdat HTML kon werken met hyperlinks!

Destijds hadden we niet kunnen bedenken dat HTML en CSS gebruikt gingen worden voor het bouwen van webshops en mobiele applicaties.

HTML en CSS moesten dezelfde functionaliteit krijgen als 'moderne' layout-managers die gebruikt worden bij de ontwikkeling van desktop- en mobiele applicaties met bijvoorbeeld Swift en Java.

Inmiddels biedt CSS moderne tools om applicaties vorm te geven. De belangrijkste zijn Grid en Flexbox. De naam zegt het al. Op basis van een grid kun je html-elementen positioneren.

```
#grid-container { display : grid ; grid-template-areas : 'header header' 'article nieuws' 'footer footer' ; gap : 10px ; padding : 10px ;
}
header { grid-area : header ; background-color : yellow ;
}
article { grid-area : article ; background-color : lightgreen ; height : 100px ;
}
aside { grid-area : nieuws ; background-color : pink ;
}
footer { grid-area : footer ; background-color : lightblue ;
}
```

```
< div class = " html " > < div id = " grid-container " > < header > Dit is de header </ header > < article > Dit is een article </ article > < aside > Hier komt het nieuws </ aside > < footer > Dit is de footer </ footer > </ div >
</ div >
```

Dit is de header

Dit is een article

Hier komt het nieuws

Als je meer over grid wil weten, dan moet je eens kijken op de site van [CSS-tricks.com](https://css-tricks.com/snippets/css/complete-guide-grid/) . Maar ook [W3 Schools](https://www.w3schools.com/css/css_grid.asp) en [MDN](https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_Grid_Layout/Basic_Concepts_of_Grid_Layout) hebben uitgebreide hoofdstukken over CSS Grid.

### Onderwerpen

- [CSS Grid](#css-grid)
### Pagina's

[Introductie](/dbo/introductie)

[Wat is een database](/dbo/wat-is-een-database)

[Onderdelen van een database](/dbo/onderdelen-van-een-database)

[Hoe werkt een database](/dbo/hoe-werkt-een-database)

[Informatie analyse](/dbo/informatie-analyse)

[Relationeel model](/dbo/relationeel-model)

[Normaliseren](/dbo/normaliseren)

[Bloemenzaak](/dbo/bloemenzaak)

[Reminder](/dbo/reminder)

[DeeBee Train](/dbo/deebee-train)

[Voorbeelden](/dbo/voorbeelden)

[EasyTiger Patio](/dbo/easytiger-patio)

[Introductie](/dbo/introductie)

[Wat is een database](/dbo/wat-is-een-database)

[Onderdelen van een database](/dbo/onderdelen-van-een-database)

[Hoe werkt een database](/dbo/hoe-werkt-een-database)

[Informatie analyse](/dbo/informatie-analyse)

[Relationeel model](/dbo/relationeel-model)

[Normaliseren](/dbo/normaliseren)

[Bloemenzaak](/dbo/bloemenzaak)

[Reminder](/dbo/reminder)

[DeeBee Train](/dbo/deebee-train)

[Voorbeelden](/dbo/voorbeelden)

[EasyTiger Patio](/dbo/easytiger-patio)

# Database ontwerp

## Bloemenzaak

Hier wordt getoond hoe je een database ontwerpt voor Flower Power. Flower Power is een winkel die bloemen verkoopt. De eigenaar wil zijn zaak uitbreiden naar online verkoop. **Functionaliteiten**

- De webapplicatie moet de volgende functionaliteiten hebben.
- Een hoofdpagina ter informatie met daarop wat informatie over FlowerPower, een foto van een duur en mooi boeket en een foto van een van de winkels.
- Een contactpagina ter informatie met daarop de adressen van de winkels met telefoonnummers en een e-mailadres.
- Klanten moeten zich kunnen registreren.
- Klanten moeten kunnen inloggen.
- Klanten moeten een bestelling kunnen plaatsen.
- Klanten moeten kunnen uitloggen.
- Klanten moeten hun gegevens kunnen wijzigen.
- Klanten moeten een factuur kunnen uitdraaien.
- Medewerkers van FlowerPower moeten kunnen inloggen.
- Medewerkers van FlowerPower moeten kunnen uitloggen.
- Medewerkers van FlowerPower moeten een lijst kunnen zien waarop de bestellingen staan voor hun winkel.
- Medewerkers van FlowerPower moeten artikelen kunnen toevoegen.
- Medewerkers van FlowerPower moeten gegevens van artikelen kunnen wijzigen.
- Medewerkers van FlowerPower moeten artikelen kunnen verwijderen.
- Gegevens van een medewerker moeten toegevoegd kunnen worden.
- Gegevens van een medewerker moeten gewijzigd kunnen worden.
- Gegevens van een medewerker moeten verwijderd kunnen worden.

### Bijlagen

[Bijlagen Flower Power](https://static.edutorial.nl/dbo/bijlagen_flowerpower.pdf)

### Onderwerpen

- [Bloemenzaak](#bloemenzaak)
### Pagina's

[Introductie](/html/introductie)

[Starten met HTML](/html/starten-met-html)

[HTML structuur](/html/html-structuur)

[Veel voorkomende tags](/html/veel-voorkomende-tags)

[Bestanden beheren](/html/bestanden-beheren)

[Eerste website](/html/eerste-website)

[Tabellen](/html/tabellen)

[Afbeeldingen aanpassen](/html/afbeeldingen-aanpassen)

[Formulieren](/html/formulieren)

[Website vanaf schets](/html/website-vanaf-schets)

[Hosting](/html/hosting)

[Tot slot](/html/tot-slot)

[Introductie](/html/introductie)

[Starten met HTML](/html/starten-met-html)

[HTML structuur](/html/html-structuur)

[Veel voorkomende tags](/html/veel-voorkomende-tags)

[Bestanden beheren](/html/bestanden-beheren)

[Eerste website](/html/eerste-website)

[Tabellen](/html/tabellen)

[Afbeeldingen aanpassen](/html/afbeeldingen-aanpassen)

[Formulieren](/html/formulieren)

[Website vanaf schets](/html/website-vanaf-schets)

[Hosting](/html/hosting)

[Tot slot](/html/tot-slot)

# HTML 5

## Formulieren

Formulieren worden gebruikt om een gebruiker input te laten geven. Vervolgens kan met javascript of een serverside script (bijv. php) iets gedaan worden met die input. Een formulier start met de &lt;form&gt;-tag.

```
< form > </ form >
```

In een formulier kun je gebruik maken van form-elementen. Bijvoorbeeld om je naam in te voeren of om een datum op te geven...

```
< form action = " verwerk_gegevens.php " method = " post " > Voornaam: < input type = " text " name = " voornaam " value = " " > < br > Geboortedatum: < input type = " date " name = " geboortedatum " value = " 2015-05-05 " > < input type = " submit " value = " verstuur " >
</ form >
```

Voornaam:

Geboortedatum:

Je hebt nu kennis gemaakt met het &lt;form&gt; element.

Je ziet dat een form een attribuut 'action' en een attribuut 'method' heeft. De waarde van 'action' (= verwerk\_gegevens.php) is in dit geval een server-script dat de gegevens gaat verwerken. De 'method' geeft aan hoe de gegevens naar de server worden verstuurd. In de cursus over PHP krijg je hier meer over.

Je hebt nu kennis gemaakt met 3 formulier-elementen:

- Een input-element van het type text
- Een input-element van het type datum
- Een input-element van het type submit.
    - Hiermee krijg je een knop waarmee je de gegevens kunt versturen.

## Checkboxes en radiobuttons

Hieronder zie je voorbeelden van een rij checkboxjes en radiobuttons.

```
< form > < p > < input type = " checkbox " name = " snoep " value = " 0 " checked > Drop < input type = " checkbox " name = " snoep " value = " 1 " > Kauwgom < input type = " checkbox " name = " snoep " value = " 3 " > Zure mat </ p > < p > < input type = " radio " name = " gebak " value = " 0 " checked > Cheesecake < input type = " radio " name = " gebak " value = " 1 " > Limburgse vlaai < input type = " radio " name = " gebak " value = " 2 " > Chocolade fudge </ p >
</ form >
```

Drop Kauwgom Zure mat

Cheesecake Limburgse vlaai Chocolade fudge

Bij de checkbox kun je meer dingen selecteren. Je kunt kiezen voor kauwgom en een zure mat.

Bij de radiobuttons kun je altijd maar 1 element selecteren

De eerste elementen zijn al voorgeselecteerd. Dat komt door het woordje 'checked'. Je kunt dus van te voren instellen of er al een keuze is voorgeselecteerd.

## Text-area

Met de 'text-area' kun je een flinke lap tekst versturen.

```
< textarea name = " flinke_lap " > Zoals je ziet heeft een text-area zowel een openingstag als een sluit-tag,  
    dit in tegenstelling tot de input-elementen en het br-element die je niet hoeft af te sluiten. 
    Dit is een beetje inconsequent in html5! </ textarea >
```

Probeer op codepen het formulier aan te passen. Kijk wat er gebeurt als je andere waarden invult bij 'value' en bij 'name'

### Onderwerpen

- [Formulieren](#formulieren)
- [Checkboxes en radiobuttons](#checkboxes-en-radiobuttons)
- [Text-area](#text-area)
### Pagina's

[Introductie](/javascript/introductie)

[Javascript Basis](/javascript/javascript-basis)

[Javascript loops en condities](/javascript/javascript-loops-en-condities)

[Javascript arrays](/javascript/javascript-arrays)

[Javascript en DOM](/javascript/javascript-en-dom)

[Javascript en Formulieren](/javascript/javascript-en-formulieren)

[Javascript functies](/javascript/javascript-functies)

[Javascript listeners](/javascript/javascript-listeners)

[Events in javascript](/javascript/events-in-javascript)

[NodeJS, Express en MySQL](/javascript/nodejs-express-en-mysql)

[Introductie](/javascript/introductie)

[Javascript Basis](/javascript/javascript-basis)

[Javascript loops en condities](/javascript/javascript-loops-en-condities)

[Javascript arrays](/javascript/javascript-arrays)

[Javascript en DOM](/javascript/javascript-en-dom)

[Javascript en Formulieren](/javascript/javascript-en-formulieren)

[Javascript functies](/javascript/javascript-functies)

[Javascript listeners](/javascript/javascript-listeners)

[Events in javascript](/javascript/events-in-javascript)

[NodeJS, Express en MySQL](/javascript/nodejs-express-en-mysql)

# Javascript

## Javascript en Formulieren

### Leerdoelen

- Je kunt waarden in formulieren aanpassen
- Je kunt eenvoudige berekeningen maken met javascript

Stel je hebt een formulier en je wilt dat hetgeen je invult in het formulier getoond wordt op de pagina....

```
< input type = " text " id = " naam " value = " " > < br >
< button onclick = " kopieerTekst ( ) " > Klik hier </ button >
< div id = " output " > Hier komt wat je invult in het formulier! </ div >
```

Klik hier

Hier komt wat je invult in het formulier!

Om dit werkend te krijgen moet je de volgende stappen maken:

- Maak een script-tag aan
- Gebruik `getElementById()` om de het object waar de naam in staat op aan een variabele toe te voegen
- Lees de waarde uit het input-veld
- Gebruik opnieuw `getElementById()` om te refereren naar het div-element met id 'output'
- Voeg de waarde toe aan `innerHTML` .
- Stop alle code in een function met de naam 'kopieerTekst()'

In javascript ziet dat er zo uit...

```
< script > function kopieerTekst ( ) { let invoerveld = document . getElementById ( 'naam' ) ; let invoer = invoerveld . value ; let outputdiv = document . getElementById ( 'output' ) ; outputdiv . innerHTML = invoer ; }
< / script >
```

## Rekenmachine

```
< input type = " text " id = " waarde1 " value = " " > + < input type = " text " id = " waarde2 " value = " " > < br >
< button onclick = " Bereken ( ) " > Klik hier </ button >
< div id = " output " > Hier komt de uitkomst </ div >
```

+

Klik hier

Hier komt de uitkomst

Om dit werkend te krijgen moet je de volgende stappen maken:

- Maak een script-tag aan
- Gebruik `getElementById()` om de het object waar `waarde1` in staat op aan een variabele toe te voegen
- Gebruik `getElementById()` om de het object waar `waarde2` in staat op aan een variabele toe te voegen
- Bereken de uitkomst door waarde1 en waarde2 op te tellen
- Gebruik opnieuw `getElementById()` om te refereren naar het div-element met id 'output'
- Voeg de berekende waarde toe aan `innerHTML` .
- Stop alle code in een function met de naam 'bereken()'

In javascript ziet dat er zo uit...

```
< script > function bereken ( ) { let waarde1 = document . getElementById ( 'waarde1' ) ; let waarde2 = document . getElementById ( 'waarde2' ) ; let uitkomst = waarde1 . value + waarde2 . value ; let outputdiv = document . getElementById ( 'output' ) ; outputdiv . innerHTML = uitkomst ; }
< / script >
```

- Test of alles goed werkt
- Waarschijnlijk gaat er nog iets fout:
    - Als je 7 en 8 invult krijg je als antwoord 78!
- Je moet de invoer nog converteren naar een getal!
- Javascript ziet invoer altijd als tekst vandaar dat de 7 en de 8 gewoon tegen elkaar aan worden geplakt!
- Het omzetten van tekst (string) naar getal (int) doe je met parseInt()
- Uiteindelijk ziet het script er dus zo uit:

```
< script > function bereken ( ) { let waarde1 = document . getElementById ( 'waarde1' ) ; let waarde2 = document . getElementById ( 'waarde2' ) ; let uitkomst = parseInt ( waarde1 . value ) + parseInt ( waarde2 . value ) ; let outputdiv = document . getElementById ( 'output' ) ; outputdiv . innerHTML = uitkomst ; }
< / script >
```

### Onderwerpen

- [Javascript en Formulieren](#javascript-en-formulieren)
- [Rekenmachine](#rekenmachine)
### Pagina's

[Introductie](/php/introductie)

[PHP code maken](/php/php-code-maken)

[PHP variabelen](/php/php-variabelen)

[Condities](/php/condities)

[Tekstbewerkingen](/php/tekstbewerkingen)

[Loops](/php/loops)

[Formulieren](/php/formulieren)

[Sessions](/php/sessions)

[Functions](/php/functions)

[Opdracht Pokerio](/php/opdracht-pokerio)

[Opdracht Casino](/php/opdracht-casino)

[Proeftoetsen](/php/proeftoetsen)

[Toets](/php/toets)

[Hertoets](/php/hertoets)

[Introductie](/php/introductie)

[PHP code maken](/php/php-code-maken)

[PHP variabelen](/php/php-variabelen)

[Condities](/php/condities)

[Tekstbewerkingen](/php/tekstbewerkingen)

[Loops](/php/loops)

[Formulieren](/php/formulieren)

[Sessions](/php/sessions)

[Functions](/php/functions)

[Opdracht Pokerio](/php/opdracht-pokerio)

[Opdracht Casino](/php/opdracht-casino)

[Proeftoetsen](/php/proeftoetsen)

[Toets](/php/toets)

[Hertoets](/php/hertoets)

# Starten met PHP

## Functions

Wat ga je leren

- Je gaat leren hoe je code kunt hergebruiken.
- Je kunt 3 verschillende typen functies maken.

### Wat zijn functions?

Functions zijn stukjes code die je vaker gebruikt in je applicatie. Door de code in een function op te nemen kun je met 1 commando een heel stuk code uit laten voeren.

Stel dat je in een webpagina vaak een dubbele lijn wilt tekenen. Dan kun je natuurlijk steeds 40 x een "="-teken typen, maar dit kun je makkelijk automatiseren met een function!

```
<?php
function tekenDubbeleLijn ( ) { for ( $i = 1 ; $i <= 40 ; $i ++ ) { echo "=" ; } }
?>
< p > Hier een stukje tekst met daaronder een mooie dubbele lijn! </ p >
<?php tekenDubbelelijn ( ) ; ?>
< p > En dan nog wat tekst en opnieuw een dubbele lijn.... </ p >
<?php tekenDubbelelijn ( ) ; ?>
```

Resultaat:

Hier een stukje tekst met daaronder een mooie dubbele lijn!

========================================

En dan nog wat tekst en opnieuw een dubbele lijn....

========================================

#### Functions die je argumenten mee kunt geven

Stel dat je een toetscijfer om moet zetten in een (O)nvoldoende, (V)oldoende of (G)oed waardering.

De formule is dan:

- Als het cijfer gelijk of hoger is dan een 8, dan wordt de waardering (G).
- Als het cijfer gelijk of hoger is dan een 5.5 dan wordt de waardering (V).
- Als het cijfer lager is dan een 5.5 dan wordt de waardering (O).

Als je meerdere cijfers om moet zetten naar een OVG-waardering, dan is het handg als je de code kunt herhalen met steeds een ander cijfer!

```
function ovgWaardering ( $cijfer ) { if ( $cijfer >= 8 && $cijfer <= 10 ) { $waardering = "G" ; } elseif ( $cijfer >= 5.5 && $cijfer <= 10 ) { $waardering = "V" ; } elseif ( $cijfer < 5.5 && $cijfer >= 1 ) { $waardering = "O" ; } else { $waardering = "invalid!" ; } echo $waardering ;
}
```

Je kunt de function aanroepen met een cijfer als argument.

```
< p > De OVG-waardering voor het cijfer 4 is: <?php ovgWaardering ( 4 ) ; ?> </ p > //Output: O < p > De OVG-waardering voor het cijfer 9 is: <?php ovgWaardering ( 9 ) ; ?> </ p > //Output: G < p > De OVG-waardering voor het cijfer 11 is: <?php ovgWaardering ( 11 ) ; ?> </ p > //Output: invalid!
```

#### functions die een waarde retourneren

Bij een functie die wordt gebruikt om iets te berekenen kun je de uitkomst van de berekening retourneren

```
function telOp ( $a , $b ) { return $a + $b ;
}
$c = telOp ( 4 , 5 ) ; //$c is 9
```

### Onderwerpen

- [Functions](#functions)
### Pagina's

[Introductie](/php2/introductie)

[PHP en MySQL](/php2/php-en-mysql)

[CRUD applicatie](/php2/crud-applicatie)

[Werken met bestanden](/php2/werken-met-bestanden)

[OO Programmeren](/php2/oo-programmeren)

[Access Modifiers](/php2/access-modifiers)

[Inheritance](/php2/inheritance)

[Project Gallery](/php2/project-gallery)

[Interfaces](/php2/interfaces)

[MVC](/php2/mvc)

[Composer](/php2/composer)

[Radiostation Kraeken](/php2/radiostation-kraeken)

[Opdracht top-10 app](/php2/opdracht-top-10-app)

[Introductie](/php2/introductie)

[PHP en MySQL](/php2/php-en-mysql)

[CRUD applicatie](/php2/crud-applicatie)

[Werken met bestanden](/php2/werken-met-bestanden)

[OO Programmeren](/php2/oo-programmeren)

[Access Modifiers](/php2/access-modifiers)

[Inheritance](/php2/inheritance)

[Project Gallery](/php2/project-gallery)

[Interfaces](/php2/interfaces)

[MVC](/php2/mvc)

[Composer](/php2/composer)

[Radiostation Kraeken](/php2/radiostation-kraeken)

[Opdracht top-10 app](/php2/opdracht-top-10-app)

# PHP Object georiënteerd

## MVC

Als je op basis van object georiënteerd programmeren een applicatie bouwt dan is het overzichtelijk om de klassen op te slaan in afzonderlijke bestanden.

Structuur aanbrengen in grote applicaties is een kunst op zich. In de loop van de tijd zijn er een aantal modellen ontstaan die goed blijken te werken in de praktijk. Het Model-View-Controller model is er 1 van. Veel php-frameworks zijn hierop gebaseerd. Denk aan Symphony, Laravel of Code Igniter.

## Model

Het model-onderdeel is verantwoordelijk voor het ophalen of opslaan van gegevens. Communiceren met een database of een filesysteem gaat op basis van classes die deze functionaliteit leveren.

## View

Een view-class zorgt er voor dat gegevens worden weergegeven. Binnen een view-class wordt er geen data meer gemanipuleerd, dat is al eerder gedaan in de model- en controller-classes.

## Controller

Een controller-class zorgt voor de verbinding tussen de model- en de view-classes. De controller manipuleert de data die wordt opgehaald of opgeslagen en levert de gegevens die moeten worden weergegeven aan een view-class.

## Frameworks

Frameworks hebben nog meer overeenkomsten.

### Routing

Normaliter geeft je webserver de pagina terug die je opvraagt met behulp van een url. Bijvoorbeeld de url https://www.example.com/test.php geeft de geïnterpreteerde inhoud van test.php terug aan de broser. Met behulp van de 'rewrite'-functie van webservers kun je zorgen voor een single point of entry'. Alle urls worden doorgestuurd naar 1 punt, te weten: `index.php` . In `index.php` wordt aan de hand van de url bekeken welke informatie wordt teruggestuurd naar de browser. Deze methode heeft 2 belangrijke voordelen:

- Je kunt als developer goed controleren welke informatie je naar de client terugstuurd en dat is een belangrijk stukje beveiliging!
- Je kunt als developer goed bepalen hoe urls worden gevormd. Hierdoor kun je de applicatie optimaliseren voor zoekmachines.

### Middleware

Voordat een applicatie de gevraagde pagina teruggeeft aan de browser kan er vooraf nog code uitgevoerd worden. Je wilt bijvoorbeeld controleren of de gebruiker wel is ingelogd en de juiste rechten heeft om de opgevraagde

pagina weer te geven. Met middleware kan in het proces vooraf en achteraf code uitgevoerd worden. Dit is ideaal voor bijvoorbeeld:

- Authenticatie
- Checken of een gebruiker geen robot is
- Validatie van formulieren

### Namespaces

Frameworks lijken veel op elkaar. Ze bieden in de basis vrijwel dezelfde functionaliteit. Er is in het Laravel framework zelfs veel code terug te vinden die ook in het Symfony-framework wordt gebruikt. Ook onderdelen van Zend-framework zie je terug in andere frameworks. Om naam-conflicten van klassen te vermijden biedt php de mogelijkheid om 'namespaces' te gebruiken. Het idee is dat iedere 'vendor' (=leverancier) zijn klassen in een mapje zet met zijn eigen naam. Zo is de Laravel\Router.php klasse een andere dan de Symfony\Router.php klasse. Beide kunnen nu in dezelfde applicatie worden gebruikt.

### Autoloading

Onder autoloading wordt verstaan dat je klasses niet voortduren met `include('pad/naar/klasse)` hoeft te laden. Door het gebruik van een vaste structuur en afspraken (PSR-4) met namespaces en vendors is het mogelijk om klassen automatisch te laden. Hiervoor wordt `composer` gebruikt.

## Opdrachten

- Clone de applicatie op github: [https://github.com/siewers32/app](https://github.com/siewers32/app)
- Installeer de applicatie op je eigen computer
- Zorg ervoor dat je php overal van je systeem kunt opstarten (omgevingsvariabele path instellen!)
    - git clone
    - installeer [composer](https://getcomposer.org/)
    - composer install vanuit de `app` -directory
    - installeer de database
    - copy `sample.env` naar `.env` en pas configuratie aan naar jouw situatie
    - start vanuit public-directory met `php -S localhost:8666 index.php`
- Bestudeer de code:
    - index.php - single point of entry
    - Appfactory - klasse waarmee de applicatie wordt geïnstantieerd
    - App - is de applicatie
    - After.php en Before.php zijn de middleware-klassen
    - Request.php beheert alle informatie die wordt opgevraagd door de client
    - Response.php beheert alle informatie die uiteindelijk wordt weergegeven op de pagina.

## Project

- Maak op basis van de app op github zelf een applicatie.
- Je mag met maximaal 2 mensen samenwerken (groepjes van max. 3 personen)
- Je mag zelf een onderwerp verzinnen
- App vereisten:
    - Single point of entry
    - MVC-pattern gebruiken
    - Minimaal 1 database met 2 tabellen

### Onderwerpen

- [MVC](#mvc)
- [Model](#model)
- [View](#view)
- [Controller](#controller)
- [Frameworks](#frameworks)
- [Opdrachten](#opdrachten)
- [Project](#project)
### Pagina's

[Introductie](/python/introductie)

[Python installeren](/python/python-installeren)

[Werkwijze](/python/werkwijze)

[Variabelen](/python/variabelen)

[Berekeningen](/python/berekeningen)

[Tekstfuncties](/python/tekstfuncties)

[Lists](/python/lists)

[Input functions](/python/input-functions)

[Loops en lists](/python/loops-en-lists)

[Condities](/python/condities)

[Werken met tekst](/python/werken-met-tekst)

[Foutafhandeling](/python/foutafhandeling)

[Functions](/python/functions)

[Modules](/python/modules)

[PyPi](/python/pypi)

[Projectopdrachten](/python/projectopdrachten)

[Introductie](/python/introductie)

[Python installeren](/python/python-installeren)

[Werkwijze](/python/werkwijze)

[Variabelen](/python/variabelen)

[Berekeningen](/python/berekeningen)

[Tekstfuncties](/python/tekstfuncties)

[Lists](/python/lists)

[Input functions](/python/input-functions)

[Loops en lists](/python/loops-en-lists)

[Condities](/python/condities)

[Werken met tekst](/python/werken-met-tekst)

[Foutafhandeling](/python/foutafhandeling)

[Functions](/python/functions)

[Modules](/python/modules)

[PyPi](/python/pypi)

[Projectopdrachten](/python/projectopdrachten)

# Python basis

## Condities

Op basis van condities kun je beslissen wat je programma moet doen in een bepaalde situatie. Stel je wil weten of een bepaalde waarde voorkomt in een list. Dan kan je dat zo doen....

```
autos = [ 'audi' , 'bmw' , 'subaru' , 'toyota' ]
for auto in autos : if auto == "bmw" : print ( "yep, er zit een bmw bij!" )
```

In bovenstaande code zie je het if-statement weer zijn eigen code-block heeft. Je ziet het if-commando - een conditie die wel of niet waar kan zijn - en een `:` Daarna zie je de ingesprongen tekst &lt;codeprint("yep, er zit een bmw bij!") . Dit stukje code wordt alleen uitgevoerd als de conditie `auto == "bmw"` waar is (True).

De dubbele `==` -tekens staan voor: 'gelijk aan'.

```
# x krijgt de waarde 10 toegewezen x = 10 # x wordt vergeleken met 10 x == 10
# Als x gelijk is aan 10 dan is x == 10 gelijk aan True
print ( x == 10 )
# output
True
```

Vergelijken is dus iets anders dan toekennen waarbij je een waarde in een variabele stopt. Op [w3schools](https://www.w3schools.com/python/gloss_python_comparison_operators.asp) vind je een heel overzicht van vergelijkings-operatoren. Dit is er ook een van:

```
x = 9
print ( x != 10 )
# output
True
```

## AND en OF

Je kunt meerdere vergelijkingen maken in 1 regel... Met `and` moeten beide vergelijkingen `True` zijn

```
x = 9
print ( x != 10 and x == 10 )
# output
False
```

Met `or` moet een van de vergelijkingen `True` zijn

```
print ( x != 10 or x == 10 )
#output
True
```

Controleren of een element voorkomt in een list..

```
lst = [ 'audi' , 'bmw' , 'subaru' , 'toyota' ]
if 'audi' in lst : print ( 'audi is in the list' )
```

of juist niet...

```
lst = [ 'audi' , 'bmw' , 'subaru' , 'toyota' ]
if 'mercedes' not in lst : print ( 'mercedes is niet in list' )
```

## if-else statements

Je kunt ook de uitkomst van een conditie koppelen aan code die wordt uitgevoerd als de uitkomst `True` is en weer ander code als de uitkomst juist `False` is....

```
lst = [ 'audi' , 'bmw' , 'subaru' , 'toyota' ]
if 'mercedes' in lst : print ( 'Mercedes is wel in de list' )
else : print ( 'Mercedes is niet in de list' )
```

En nog veelzijdiger wordt het als je ook nog verschillende condities kunt testen....

```
clubs = [ 'PEC Zwolle' , 'Ajax' , 'Feijenoord' , 'AZ' , 'FC Knudde' ]
for club in clubs : if club [ 0 ] == 'A' : print ( f" { club } begint met de letter A" ) elif club [ 0 ] == 'F' : print ( f" { club } begint met de letter F" ) else : print ( f"De eerste letter van { club } begint niet met een A of F" )
```

Zoals je ziet kun je met de rechte haken ook in een string refereren naar de plek waar een karakter zich bevindt. Je kunt ook teksten slicen met `[:]` !

### Onderwerpen

- [Condities](#condities)
- [AND en OF](#and-en-of)
- [if-else statements](#if-else-statements)
### Pagina's

[Introductie](/css/introductie)

[Starten met CSS](/css/starten-met-css)

[Classes en Ids](/css/classes-en-ids)

[Boxmodel](/css/boxmodel)

[Units en maten](/css/units-en-maten)

[Fonts](/css/fonts)

[Display en position](/css/display-en-position)

[Flexbox](/css/flexbox)

[CSS Grid](/css/css-grid)

[Media Queries](/css/media-queries)

[Projecten](/css/projecten)

[Introductie](/css/introductie)

[Starten met CSS](/css/starten-met-css)

[Classes en Ids](/css/classes-en-ids)

[Boxmodel](/css/boxmodel)

[Units en maten](/css/units-en-maten)

[Fonts](/css/fonts)

[Display en position](/css/display-en-position)

[Flexbox](/css/flexbox)

[CSS Grid](/css/css-grid)

[Media Queries](/css/media-queries)

[Projecten](/css/projecten)

# CSS

## Media Queries

Inmiddels is iedereen er wel aan gewend dat je websites en webapplicaties op verschillende devices wil kunnen bekijken. Aangezien die devices niet allemaal even groot zijn, moet een ontwerper er voor zorgen dat een app zich aanpast aan het scherm waarop hij bekeken wordt.

Met behulp van CSS kan een website reageren op de grootte van het scherm waarop hij wordt getoond. Dit doe je met media-queries.

Het responsive maken van een site of app doe je in twee stappen. In eerste instantie moet een app zich aanpassen aan de 'viewport' van een device. Door de viewport in te stellen zorgt een device ervoor dat een app optimaal wordt weegegeven. De viewport stel je in in de head van een html-document.

```
< meta name = " viewport " content = " width=device-width, initial-scale=1.0 " >
```

Op [W3Schools](https://www.w3schools.com/css/css_rwd_viewport.asp) en [MDN](https://developer.mozilla.org/en-US/docs/Web/HTML/Viewport_meta_tag) kun je precies zien wat het effect is van de instellingen van de viewport-metatag. De instelling hierboven levert in 99% van de gevallen het resultaat wat je wilt bereiken.

```
/* Stel de achtergrond kleur in op geel */
body { background-color : yellow ;
}
/* Op kleine schermen tot een breedte van 992px wordt de achtergrond nu lichtblauw */
@media screen and ( max-width : 992px ) { body { background-color : lightblue ; }
}
/* Op nog kleinere schermen van 600px of minder, wordt de achtergrond groen */
@media screen and ( max-width : 600px ) { body { background-color : green ; }
}
```

Zoals je in bovenstaand voorbeeld ziet, kun je op basis van de schermgrootte de stijl van elementen in je app aanpassen!

### Onderwerpen

- [Media Queries](#media-queries)
### Pagina's

[Introductie](/html/introductie)

[Starten met HTML](/html/starten-met-html)

[HTML structuur](/html/html-structuur)

[Veel voorkomende tags](/html/veel-voorkomende-tags)

[Bestanden beheren](/html/bestanden-beheren)

[Eerste website](/html/eerste-website)

[Tabellen](/html/tabellen)

[Afbeeldingen aanpassen](/html/afbeeldingen-aanpassen)

[Formulieren](/html/formulieren)

[Website vanaf schets](/html/website-vanaf-schets)

[Hosting](/html/hosting)

[Tot slot](/html/tot-slot)

[Introductie](/html/introductie)

[Starten met HTML](/html/starten-met-html)

[HTML structuur](/html/html-structuur)

[Veel voorkomende tags](/html/veel-voorkomende-tags)

[Bestanden beheren](/html/bestanden-beheren)

[Eerste website](/html/eerste-website)

[Tabellen](/html/tabellen)

[Afbeeldingen aanpassen](/html/afbeeldingen-aanpassen)

[Formulieren](/html/formulieren)

[Website vanaf schets](/html/website-vanaf-schets)

[Hosting](/html/hosting)

[Tot slot](/html/tot-slot)

# HTML 5

## Website vanaf schets

#### Opdracht 10.1

Bouw een website voor Wilkens installatiebedrijf. Je hebt een gesprek gehad met Dirk Wilkens over zijn nieuwe website. Hieronder zie je het resultaat van het gesprek in de vorm van  wireframes (= schets). Dirk heeft aangegeven welke onderdelen hij op zijn site wil laten zien. Aan jou en je collega's nu de taak om de html-structuur voor de website te bouwen.

Hoe je de aboutus-pagina moet maken wordt uitgelegd in de video! De overige pagina's moet je zelf maken.

Download hier het

[materiaal voor Wilkens website](https://static.edutorial.nl/html/wilkens-materiaal.zip) Je kunt deze opdracht met maximaal 4 personen maken. Iedereen werkt minimaal 1 wireframe uit.

Er komt nogal wat bij kijken om een hele website inclusief logo, afbeeldingen, tabel en tekst te maken.

In de video kun je zien hoe afbeeldingen zijn voorbereid en hoe de HTML structuur is opgezet.

## Een HTML structuur opzetten

Nu duidelijk is welke onderdelen op de website getoond moeten worden kunnen we de html-structuur voor de website opzetten.

Hieronder zie je de schetsen die zijn gemaakt voor de nieuwe website. Met een HTML-structuur kunnen we alleen aangeven uit welke onderdelen de website gaat bestaan. Het lukt nog niet om alle onderdelen te stylen en te positioneren.

Bekijk de video's om te zien wat je tot nu toe kunt doen om de website voor te bereiden in HTML.

In de cursus CSS werken we de site verder uit met de juiste positionering en stijl voor de verschillende elementen.

## Wireframes

Wilkens nieuws

<!-- image -->

Wilkens producten

<!-- image -->

Wilkens overons

<!-- image -->

Wilkens conract

<!-- image -->

Veel websites hebben een header, een content-gedeelte (main) en een footer. Deze indeling hebben we ook voor Wilkens toegepast.

```
< ! DOCTYPE html >
< html lang = "en" >
< head > < meta charset = "UTF-8" > < title > Wilkens installatiebedrijf < / title >
< / head >
< body >
< header > < nav > < / nav >
< / header >
< main > < img src = "" alt = "wilkens visual" > < article > < / article > < table > < / table >
< / main >
< footer > < / footer >
< / body >
< / html >
```

### Onderwerpen

- [Website vanaf schets](#website-vanaf-schets)
- [Een HTML structuur opzetten](#een-html-structuur-opzetten)
- [Wireframes](#wireframes)
### Pagina's

[Introductie](/php/introductie)

[PHP code maken](/php/php-code-maken)

[PHP variabelen](/php/php-variabelen)

[Condities](/php/condities)

[Tekstbewerkingen](/php/tekstbewerkingen)

[Loops](/php/loops)

[Formulieren](/php/formulieren)

[Sessions](/php/sessions)

[Functions](/php/functions)

[Opdracht Pokerio](/php/opdracht-pokerio)

[Opdracht Casino](/php/opdracht-casino)

[Proeftoetsen](/php/proeftoetsen)

[Toets](/php/toets)

[Hertoets](/php/hertoets)

[Introductie](/php/introductie)

[PHP code maken](/php/php-code-maken)

[PHP variabelen](/php/php-variabelen)

[Condities](/php/condities)

[Tekstbewerkingen](/php/tekstbewerkingen)

[Loops](/php/loops)

[Formulieren](/php/formulieren)

[Sessions](/php/sessions)

[Functions](/php/functions)

[Opdracht Pokerio](/php/opdracht-pokerio)

[Opdracht Casino](/php/opdracht-casino)

[Proeftoetsen](/php/proeftoetsen)

[Toets](/php/toets)

[Hertoets](/php/hertoets)

# Starten met PHP

## Opdracht Pokerio

Verschillende pokergames.

speelkaart

<!-- image -->

#### Opdracht 1

#### Maak een deck kaarten d.m.v loops.

- [Hier kun je een deck kaarten downloaden](https://static.edutorial.nl/php/cards.zip)

#### Een kaart heeft de volgende naam:

- Cards-2-Club.svg (= klaver 2)
- Cards-J-Club.svg is een klaver boer
- Cards-Q-Club.svg is een klaver vrouw
- Cards-K-Club.svg is een klaver koning
- Cards-A-Club.svg is een klaver aas

#### Opdracht 2

Kaarten schudden met shuffle($array);

#### Opdracht 3

Kaarten uitdelen.

Haal 5 kaarten uit het deck. (Met array\_pop zodat ze ook echt uit het deck worden gehaald.);

### Onderwerpen

- [Opdracht Pokerio](#opdracht-pokerio)
### Pagina's

[Introductie](/php2/introductie)

[PHP en MySQL](/php2/php-en-mysql)

[CRUD applicatie](/php2/crud-applicatie)

[Werken met bestanden](/php2/werken-met-bestanden)

[OO Programmeren](/php2/oo-programmeren)

[Access Modifiers](/php2/access-modifiers)

[Inheritance](/php2/inheritance)

[Project Gallery](/php2/project-gallery)

[Interfaces](/php2/interfaces)

[MVC](/php2/mvc)

[Composer](/php2/composer)

[Radiostation Kraeken](/php2/radiostation-kraeken)

[Opdracht top-10 app](/php2/opdracht-top-10-app)

[Introductie](/php2/introductie)

[PHP en MySQL](/php2/php-en-mysql)

[CRUD applicatie](/php2/crud-applicatie)

[Werken met bestanden](/php2/werken-met-bestanden)

[OO Programmeren](/php2/oo-programmeren)

[Access Modifiers](/php2/access-modifiers)

[Inheritance](/php2/inheritance)

[Project Gallery](/php2/project-gallery)

[Interfaces](/php2/interfaces)

[MVC](/php2/mvc)

[Composer](/php2/composer)

[Radiostation Kraeken](/php2/radiostation-kraeken)

[Opdracht top-10 app](/php2/opdracht-top-10-app)

# PHP Object georiënteerd

## Composer

Composer is verantwoordelijk voor het automatisch laden van class-bestanden. Dit vereist wel het een en ander aan configuratie zodat composer 'weet' waar classes zich bevinden op je systeem. Om composer te gebruiken moet het eerst geïnstalleerd worden. Dat kun je doen op [https://getcomposer.org/](https://getcomposer.org/) .

Na installatie met de installer kun je direct vanuit iedere directory composer gebruiken. Tijdens de installatie voegt de installer de directory waar composer zich bevindt toe aan de PATH directive.

## Opdracht

- Clone de repository [siewers32/composer-test](https://github.com/siewers32/composer-test.git) naar je laptop.
- Installeer de mdb-database
- run `composer` install vanuit de directory van de applicatie
    - Dit zorgt er voor dat alle 'dependencies' en classes worden gedownload en geconfigureerd.
    - Je kunt de pakketten die zijn geïnstalleerd zien in composer.json
- Start een lokale webserver vanuit de directory composer-test/public/index.php
    - public/index.php is de single-point-entry voor de website.
- Op dit moment wordt iedere keer dat index.php wordt opgevraagd een film toegevoegd aan de database.
- Zorg ervoor dat de bij het aanroepen van index.php de laatste film van james bond wordt toegevoegd!

### Onderwerpen

- [Composer](#composer)
- [Opdracht](#opdracht)
### Pagina's

[Introductie](/python/introductie)

[Python installeren](/python/python-installeren)

[Werkwijze](/python/werkwijze)

[Variabelen](/python/variabelen)

[Berekeningen](/python/berekeningen)

[Tekstfuncties](/python/tekstfuncties)

[Lists](/python/lists)

[Input functions](/python/input-functions)

[Loops en lists](/python/loops-en-lists)

[Condities](/python/condities)

[Werken met tekst](/python/werken-met-tekst)

[Foutafhandeling](/python/foutafhandeling)

[Functions](/python/functions)

[Modules](/python/modules)

[PyPi](/python/pypi)

[Projectopdrachten](/python/projectopdrachten)

[Introductie](/python/introductie)

[Python installeren](/python/python-installeren)

[Werkwijze](/python/werkwijze)

[Variabelen](/python/variabelen)

[Berekeningen](/python/berekeningen)

[Tekstfuncties](/python/tekstfuncties)

[Lists](/python/lists)

[Input functions](/python/input-functions)

[Loops en lists](/python/loops-en-lists)

[Condities](/python/condities)

[Werken met tekst](/python/werken-met-tekst)

[Foutafhandeling](/python/foutafhandeling)

[Functions](/python/functions)

[Modules](/python/modules)

[PyPi](/python/pypi)

[Projectopdrachten](/python/projectopdrachten)

# Python basis

## Werken met tekst

We hebben eerder gezien dat je code kunt herhalen in een for-loop. Een while-loop doet in principe precies hetzelfde, maar er zijn situaties waarbij een while-loop een betere oplossing is dan een for-loop.

Een van die situaties is bij applicaties waar user-input wordt gevraagd. Bekijk onderstaande code eens..

```
prompt = "Vertel me iets dan geef ik terug wat je invoerde! \n" \ "Vul 'q' in om het programma te eindigen. \n" active = True
while active : message = input ( prompt ) if message == 'q' : active = False else : print ( message )
```

In gewoon nederlands: Zolang de variabele `active` gelijk is aan `True` gaan we het volgende doen:

- Er wordt gechecked of de gebruiker de letter 'q' heeft ingegvoerd.
- Als dat zo is wordt `active` op False gezet. Het programma wordt dan gestopt.
- Als dan niet zo is dan wordt hetgeen de gebruiker heeft ingevoerd op het scherm getoond.

Bij een while-loop wordt de code dus net zo lang herhaald totdat de conditie achter `while` -loop `False` is. Dan stopt de while loop.

Als het programma stopt, dan gaat alle gebruikers-input verloren. In het volgende stukje code zie je hoe je die gebruikersinput op kan slaan in een tekst-bestand:

```
prompt = "Vertel me iets dan geef ik terug wat je invoerde! \n" \ "Vul 'q' in om het programma te eindigen. \n" active = True lst = [ ]
while active : message = input ( prompt ) if message == 'q' : active = False fo = open ( 'newtext.txt' , 'wt' ) for i in lst : fo . write ( i + "\n" ) fo . close ( ) else : lst . append ( message )
```

Er wordt een lege list toegevoegd aan de code `lst` Alle gebruikersinput wordt toegevoegd aan de list `lst` .

Als er op

`q` wordt gedrukt wordt er....

- Een nieuw tekstbestand aangemaakt met de naam `newtext.txt`
- Alle elementen in `lst` worden in een for-loop naar het text-bestand geschreven

## Werken met tekstbestanden

```
fo = open ( 'newtext.txt' , 'wt' )
```

`fo` is een zogenaamde 'handle' naar het tekstbestand `newtext.txt` . De methode `open` accepteert 2 argumenten. De naam van het bestand en wat je met dat bestande gaat doen. De optie `wt` staat voor 'write text'. Python gaat anders om met textbestanden dan met binaire bestanden zoals afbeeldingen e.d. De functie write betekent dat het tekstbestand wordt aangemaakt als het nog niet bestaat, maar als het wel bestaat, dan wordt het overschreven.

Als je informatie toe wilt voegen aan een bestaand bestand, dan gebruik je de optie

`at` . Dit staat voor 'append' zodat je meer tekst toe kan voegen.

Je kunt ook teksten uit bestanden lezen. Dan geef je de optie

```
rt
```

## Charactersets

Voor de computer zijn letters eigenlijk gewoon nummers. Een karakter wordt omgezet naar nullen en enen in een byte. Byte betekent letterlijk by eight. Dus er zijn 8 nullen en enen beschikbaar om een karakter op te slaan. Met 8 nullen en enen kun je 2 8 = 256 verschillende tekens maken. De letter 'a' wordt opgeslagen onder code 97, letter 'b' wordt dan 98 en 'c' dus 99 enzovoort. De hoofdletter 'A' wordt opgeslagen als code '65'. Python werkt onder de motorkap ook met deze codes. Je kunt deze codes opzoeken in de [ASCII](https://nl.wikipedia.org/wiki/ASCII_(tekenset)#Standaard-ASCII) lijst.

Kijk maar eens naar de sortering van deze list:

```
letters = [ 'a' , 'A' , 'B' , 'b' ] letters . sort ( )
print ( letters )
#output
[ 'A' , 'B' , 'a' , 'b' ]
```

De hoofdletters komen voor de kleine letters, omdat die een lagere code hebben in de ASCII lijst.

Je kunt de codering voor karakters opzoeken met python...

```
print ( ord ( 'a' ) )
#output
97
print ( chr ( 97 ) )
#output a
```

## Uit een loop breken

Stel je hebt dit programma....

```
prompt = "Geef me de naam van een voetbalclub \n" \ "(vul een 'q' in om te stoppen) \n"
while True : vc = input ( prompt ) if vc == 'q' : break else : print ( f"De voetbalclub { vc } is helemaal baas!" )
```

Zolang while True is wordt de code herhaald. Daar komt dus nooit een einde aan. In de vorige voorbeelden hadden we nog de variabele 'active' gebruikt om de while-loop te stoppen. In dit geval stoppen we de loop met het commando `break`

## Teruggaan naar het begin van de loop

Met het commando `continue` kun je de rest van de code in een loop overslaan en direct terug gaan naar het begin van de loop.

Stel je hebt onderstaande code...

```
num = 0
while num < 10 : num += 1 if num % 2 == 0 : continue print ( num )
```

Deze loop gaat net zo lang door totdat de variabele `num` niet meer kleiner is dan 10. In het if-statement wordt bekeken of `num` deelbaar is door 2. Als dat zo is wordt `num` niet op het scherm getoond omdat `continue` er voor zorgt dat de code wordt afgebroken en het programma weer terug gaat naar het begin van de loop. De print-opdracht aan het einde van het programma wordt dus overgeslagen!

### Onderwerpen

- [Werken met tekst](#werken-met-tekst)
- [Werken met tekstbestanden](#werken-met-tekstbestanden)
- [Charactersets](#charactersets)
- [Uit een loop breken](#uit-een-loop-breken)
- [Teruggaan naar het begin van de loop](#teruggaan-naar-het-begin-van-de-loop)
### Pagina's

[Introductie](/css/introductie)

[Starten met CSS](/css/starten-met-css)

[Classes en Ids](/css/classes-en-ids)

[Boxmodel](/css/boxmodel)

[Units en maten](/css/units-en-maten)

[Fonts](/css/fonts)

[Display en position](/css/display-en-position)

[Flexbox](/css/flexbox)

[CSS Grid](/css/css-grid)

[Media Queries](/css/media-queries)

[Projecten](/css/projecten)

[Introductie](/css/introductie)

[Starten met CSS](/css/starten-met-css)

[Classes en Ids](/css/classes-en-ids)

[Boxmodel](/css/boxmodel)

[Units en maten](/css/units-en-maten)

[Fonts](/css/fonts)

[Display en position](/css/display-en-position)

[Flexbox](/css/flexbox)

[CSS Grid](/css/css-grid)

[Media Queries](/css/media-queries)

[Projecten](/css/projecten)

# CSS

## Projecten

## Oefeningen

Hieronder vind je de complete video-playlist over Wilkens installatiebedrijf. Probeer de website zo goed mogelijk na te maken. Het is veel nadoen en uitproberen, maar als je eenmaal begrijpt wat je aan het doen bent, kun je ook zelf een site bouwen (zie volgende opdracht). [Download hier het materiaal dat bij de video's hoort](https://static.edutorial.nl/html/wilkens-materiaal.zip)

## Teamopdracht

Komende lessen/weken ga je met je team een app of website bouwen.

## Youhoe Zwolle

Samen met je team ga je de "YouHoe Zwolle website realiseren". YouHoe is een site voor nieuwe studenten die Zwolle leren kennen. De site laat zien waar de hotspots in Zwolle zijn. Wat zijn de beste uitgaansplekken, waar kan je lekker eten, met andere woorden: Waar gebeurt het in Zwolle!

[Download hier de opdracht en de wireframes](https://static.edutorial.nl/css/youhoe_zwolle/youhoe_zwolle.zip) voor de YouHoe Zwolle website.

#### Teams samenstellen

- Een team bestaat uit maximaal 4 personen.
- Bepaal zelf met wie je samen gaat werken

#### Onderwerp

Bepaal samen het onderwerp voor je app of website. Dit kan van alles zijn: kettingzagen, tandpasta, bodembedekkers, verzin maar iets.

#### Resultaat

- De website is online bereikbaar via bijv. Github pages.
- De html/css-code is netjes ingesprongen en goed leesbaar
    - De bestanden hebben de juiste extensie (.html, .jpg, .css etc)
    - De bestanden hebben een naam waar geen hoofdletters, spaties of vreemde tekens in staan (alleen de underscore '\_' is toegestaan!)
- Voor het stylen van elementen is gebruik gemaakt van CSS en eventueel javascript
    - Er is logisch gebruik gemaakt van interne, externe of inline stylesheets.
    - Je moet kunnen uitleggen waarom je gebruik hebt gemaakt van classes of id's.
- De teksten zijn in een ander lettertype dan de standaard systeem-lettertypen
    - Dus geen Arial, Times of Verdana
    - Wel gebruik maken van Google Fonts of andere (free) fonts (= lettertypen).
- Ieder teamlid maakt (minimaal) een eigen pagina.
    - Pagina's mogen helemaal in de door jou gekozen stijl worden aangepast
    - Iedere pagina (van alle teamleden) heeft hetzelfde menu.
    - Alle pagina's van het hele team zijn samengevoegd tot een complete applicatie
    - Alle links werken op je eigen laptop!
- Alle teamleden hebben de laatste versie van de website op de eigen laptop staan!
- Alle bestanden van de website staan in 1 map (bijv. webapp). Afbeeldingen en stylesheets staan in een submap (bijv. images en styles).

### Onderwerpen

- [Projecten](#projecten)
- [Oefeningen](#oefeningen)
- [Teamopdracht](#teamopdracht)
- [Youhoe Zwolle](#youhoe-zwolle)
### Pagina's

[Introductie](/html/introductie)

[Starten met HTML](/html/starten-met-html)

[HTML structuur](/html/html-structuur)

[Veel voorkomende tags](/html/veel-voorkomende-tags)

[Bestanden beheren](/html/bestanden-beheren)

[Eerste website](/html/eerste-website)

[Tabellen](/html/tabellen)

[Afbeeldingen aanpassen](/html/afbeeldingen-aanpassen)

[Formulieren](/html/formulieren)

[Website vanaf schets](/html/website-vanaf-schets)

[Hosting](/html/hosting)

[Tot slot](/html/tot-slot)

[Introductie](/html/introductie)

[Starten met HTML](/html/starten-met-html)

[HTML structuur](/html/html-structuur)

[Veel voorkomende tags](/html/veel-voorkomende-tags)

[Bestanden beheren](/html/bestanden-beheren)

[Eerste website](/html/eerste-website)

[Tabellen](/html/tabellen)

[Afbeeldingen aanpassen](/html/afbeeldingen-aanpassen)

[Formulieren](/html/formulieren)

[Website vanaf schets](/html/website-vanaf-schets)

[Hosting](/html/hosting)

[Tot slot](/html/tot-slot)

# HTML 5

## Hosting

#### Ontwikkelomgeving opzetten

- Ontwikkelomgeving
    - XAMPP installeren
    - Environment variables instellen
        - Ervoor zorgen dat je PHP vanuit iedere directory kunt starten
        - Google op 'add php to path windows 10'
    - IDE installeren (Visual Studio Code / PHP Storm)
    - Git installeren (Google op 'git installeren op windows')
    - Maak een Github account

## DevOps Engineer

#### IT Systems &amp; Devices

**Testserver opzetten met je team**

- Shared hosting op internet
    - Bijv. Strato, Antagonist, Flexwebhosting etc.
- VPS
    - Eigen server, die je zelf moet inrichten
    - LAMP of IIS met PHP
- Cloud Platform
    - AWS, GCP, Heroku of Openshift
    - Kubernetes
    - Docker
- Testserver op school (alleen via netwerk op school te bereiken)
    - Zelf XAMPP installeren
    - Gebruik maken van het hosts-bestand om op basis van een domeinnaam je server te kunnen gebruiken.
    - FTP server installeren
    - Git installeren en je bestanden toevoegen aan een repository

**Workflow 1**

- Applicatie met FTP overzetten op een testserver (Zelf een FTP server bouwen met XAMPP)
- Leg uit hoe anderen connectie kunnen maken met jouw web- en ftp-server.
- Na testen, de website opnieuw aanpassen en testen op testserver
- Website publiceren op internet.

FTP Workflow

<!-- image -->

**Workflow 2**

- Voor je applicatie versiebeheer instellen met Git
- Een account op Github maken en daarmee de applicatie synchroniseren
- De applicatie testen op een testserver door de bestanden met git 'uit te checken' op de server.

In en uit-checken vanaf Github.com

<!-- image -->

**Workflow 3**

- Voor je applicatie versiebeheer instellen met Git
- Een bare-git repository maken op de server
- Jouw git repository synchroniseren met de git-repo op de server
- Automatisch bestanden uitschecken op de server op het moment dat er een nieuwe versie wordt gesynchroniseerd met de repo op de server.

Github Post-receive hook

<!-- image -->

### Opdracht 11.1

Zorg ervoor dat je als developer overal op je systeem een php-webserver kunt opstarten. Als je het pad naar een applicatie (bijv. c:\xampp\php) opneemt in de 'PATH-environment variable' dan kun je die applicatie vanaf iedere locatie op je harde schijf opstarten. PS: environment variable = omgevingsvariabele in het nederlands. [De PATH-omgevingsvariabele instellen](https://dinocajic.medium.com/add-xampp-php-to-environment-variables-in-windows-10-af20a765b0ce#:~:text=Start%20by%20typing%20in%20Environment,Path%20variable%20and%20click%20Edit.)

### Opdracht 11.2

Laat zien hoe je workflow 1 hebt geïnstalleerd. Andere developers kunnen gebruik maken van jouw test-oplossing.

Leg uit en demonstreer wat developers moeten doen om hun website op jouw hosting-oplossing te kunnen publiceren.

Denk aan: hosts (lokaal DNS), FTP accounts etc. Je website moet een domeinnaam krijgen.

[Lokaal DNS gebruiken met het hosts bestand](https://nl.joecomp.com/how-edit-write-protect) [Een FTP-server opzetten met XAMPP](https://www.youtube.com/watch?v=eJuJrMyuiXw)

### Opdracht 11.3

Maak een Git repository aan. (Dit geldt voor iedereen)

Zorg ervoor dat al je bestanden worden opgenomen in de repository.

Maak een link aan met een remote repsository op github.

Synchroniseer je lokale repository met de repository op github.

[Uitleg over het gebruik van Git en Github](https://youtube.com/playlist?list=PL_dDpKbU0KLZpqoYU6u0w6AdVTqwfUw4M)

## Creative- en software development

#### Software developer

[Zie javascript opdracht....](https://www.edutorial.nl/course/js/ch3)

### Onderwerpen

- [Hosting](#hosting)
- [DevOps Engineer](#devops-engineer)
- [Creative- en software development](#creative--en-software-development)
### Pagina's

[Introductie](/php/introductie)

[PHP code maken](/php/php-code-maken)

[PHP variabelen](/php/php-variabelen)

[Condities](/php/condities)

[Tekstbewerkingen](/php/tekstbewerkingen)

[Loops](/php/loops)

[Formulieren](/php/formulieren)

[Sessions](/php/sessions)

[Functions](/php/functions)

[Opdracht Pokerio](/php/opdracht-pokerio)

[Opdracht Casino](/php/opdracht-casino)

[Proeftoetsen](/php/proeftoetsen)

[Toets](/php/toets)

[Hertoets](/php/hertoets)

[Introductie](/php/introductie)

[PHP code maken](/php/php-code-maken)

[PHP variabelen](/php/php-variabelen)

[Condities](/php/condities)

[Tekstbewerkingen](/php/tekstbewerkingen)

[Loops](/php/loops)

[Formulieren](/php/formulieren)

[Sessions](/php/sessions)

[Functions](/php/functions)

[Opdracht Pokerio](/php/opdracht-pokerio)

[Opdracht Casino](/php/opdracht-casino)

[Proeftoetsen](/php/proeftoetsen)

[Toets](/php/toets)

[Hertoets](/php/hertoets)

# Starten met PHP

## Opdracht Casino

Deze opdracht ga je maken in teamverband. Je team mag bestaan uit maximaal 4 personen.

#### Omschrijving van het project

Je gaat samen met je teamleden een game-site bouwen waar je een aantal kaartspelen kunt doen.

#### Wat moet er gebeuren

Bedenk samen met je teamleden hoe de site er uit komt te zien.

De site bestaat uit:

- Een header met navigatie
    - Dit onderdeel is op alle pagina's hetzelfde!
- Een contentgedeelte waar de inhoud van de site komt
    - Het contentgedeelte komt in het midden van de pagina en is maximaal 1000px breed.
- Een footer met daarin de namen van jezelf en je teamleden.

Jullie moeten samen overeenkomen:

- Welke lettertypes jullie gaan gebruiken
    - Maak gebruik van Google Fonts! (of anders, maar geen standaard systeemlettertypen zoals Arial of Times)
    - Denk ook aan grootte en kleur
- Welke kleuren ga je gebruiken
    - Wat is de achtergrond-kleur van de site
    - Welke tekstkleur ga je toepassen (zorg ervoor dat teksten goed leesbaar zijn)

Jullie moeten de volgende functionaliteiten realiseren

- Een login-pagina. Alle teamleden kunnen inloggen en uitloggen!
- Weergeven van speelkaarten
    - Je kunt de kaarten vinden op [Download speelkaarten](https://static.edutorial.nl/php/cards.zip)
- Je kunt alle kaarten weergeven
    - Hier vind je [voorbeeldcode....](https://static.edutorial.nl/php/cards/cards.txt)
- Je kunt alleen de kaarten weergeven van een bepaalde kleur (harten, schoppen, ruiten of klavers).
- Je kunt alleen de kaarten weergeven met een bepaalde waarde (alle 10-en, heren, vrouwen etc.)
- Je kunt de kaarten schudden!
- Een pagina waarop je kaarten kunt delen.
    - Je kunt 4 spelers ieder 13 kaarten geven
    - Je kunt zelf kiezen voor een aantal spelers en het aantal kaarten dat je wilt delen.
        - Het aantal uit te delen kaarten moet deelbaar zijn door 52 (anders krijgt niet iedereen evenveel kaarten)
- Kaartspelen
    - Twee willekeurige kaarten selecteren en weergeven welke kaart het meeste waard is.
    - Poker:
        - Willekeurig 5 kaarten spelen en bepalen of de kaarten voldoen aan:
            - 4-of-a-kind (carré)
            - 3-of-a-kind
            - 2-of-a-kind
            - full house (2 en 3 dezelfde waarde kaarten)
            - kleine straat
            - grote straat
    - BlackJack (21)
        - [Uitleg blackjack](https://games.washingtonpost.com/games/blackjack)

### Resultaten:

#### Week 1

- Overzicht van de teamleden
- Overzicht van de functionaliteiten die jullie in de eerste week gaan realiseren.
    - Zet bij iedere functionaliteit wie het gaat doen
        - Sommige functionaliteiten kun je ook met z'n 2-en realiseren
    - Zet bij iedere functionaliteit wanneer het klaar is.
        - Denk ook aan de volgorde waarin de site gebouwd wordt.
- De gerealiseerde website!
- De evaluatie
    - Wat ging er goed
        - Zijn de functionaliteiten gerealiseerd?
        - Is er goed samengewerkt?
    - Wat kan beter
        - Wat gaan jullie volgende week nog veel beter doen.

#### Week 2

- Zie vorige week
- Aan het einde van week 2 presenteren jullie het eindproduct

### Onderwerpen

- [Opdracht Casino](#opdracht-casino)
### Pagina's

[Introductie](/php2/introductie)

[PHP en MySQL](/php2/php-en-mysql)

[CRUD applicatie](/php2/crud-applicatie)

[Werken met bestanden](/php2/werken-met-bestanden)

[OO Programmeren](/php2/oo-programmeren)

[Access Modifiers](/php2/access-modifiers)

[Inheritance](/php2/inheritance)

[Project Gallery](/php2/project-gallery)

[Interfaces](/php2/interfaces)

[MVC](/php2/mvc)

[Composer](/php2/composer)

[Radiostation Kraeken](/php2/radiostation-kraeken)

[Opdracht top-10 app](/php2/opdracht-top-10-app)

[Introductie](/php2/introductie)

[PHP en MySQL](/php2/php-en-mysql)

[CRUD applicatie](/php2/crud-applicatie)

[Werken met bestanden](/php2/werken-met-bestanden)

[OO Programmeren](/php2/oo-programmeren)

[Access Modifiers](/php2/access-modifiers)

[Inheritance](/php2/inheritance)

[Project Gallery](/php2/project-gallery)

[Interfaces](/php2/interfaces)

[MVC](/php2/mvc)

[Composer](/php2/composer)

[Radiostation Kraeken](/php2/radiostation-kraeken)

[Opdracht top-10 app](/php2/opdracht-top-10-app)

# PHP Object georiënteerd

## Opdracht top-10 app

Maak een app waarin je een lijst presenteert van je favoriete 'dingen'. Dingen kunnen bijvoorbeeld films, artiesten, games, dieren of anders zijn.

De app presenteert de top 10!

Een voorbeeld van zo'n app is de

[top 10 van IMDB](https://www.imdb.com/list/ls058705802/) . IMDB is een database van alle films allertijden.

Je kunt aan de lijst zien dat gebruikers die ingelogd zijn, de mogelijkheid hebben om een rating te kunnen geven aan hun favoriete film.

De app moet voldoen aan de volgende eisen:

- Alle 'dingen' zijn opgeslagen in een database
- Als bezoeker kun je de top 10 bekijken op basis van de gegeven rating
- Als bezoeker kun je je registreren in de app
- Als geregistreerde gebruiker kun je inloggen met je email en password
- Als (ingelogde) gebruiker kun je een rating geven aan 'dingen'
- Als administrator kun je een gebruiker op actief of non-actief zetten
- Als administrator kun je 'dingen' toevoegen aan de app
- Als administrator kun je 'dingen' aanpassen in de app
- Als administrator kun je 'dingen' verwijderen uit de app

### Onderwerpen

- [Opdracht top-10 app](#opdracht-top-10-app)
### Pagina's

[Introductie](/python/introductie)

[Python installeren](/python/python-installeren)

[Werkwijze](/python/werkwijze)

[Variabelen](/python/variabelen)

[Berekeningen](/python/berekeningen)

[Tekstfuncties](/python/tekstfuncties)

[Lists](/python/lists)

[Input functions](/python/input-functions)

[Loops en lists](/python/loops-en-lists)

[Condities](/python/condities)

[Werken met tekst](/python/werken-met-tekst)

[Foutafhandeling](/python/foutafhandeling)

[Functions](/python/functions)

[Modules](/python/modules)

[PyPi](/python/pypi)

[Projectopdrachten](/python/projectopdrachten)

[Introductie](/python/introductie)

[Python installeren](/python/python-installeren)

[Werkwijze](/python/werkwijze)

[Variabelen](/python/variabelen)

[Berekeningen](/python/berekeningen)

[Tekstfuncties](/python/tekstfuncties)

[Lists](/python/lists)

[Input functions](/python/input-functions)

[Loops en lists](/python/loops-en-lists)

[Condities](/python/condities)

[Werken met tekst](/python/werken-met-tekst)

[Foutafhandeling](/python/foutafhandeling)

[Functions](/python/functions)

[Modules](/python/modules)

[PyPi](/python/pypi)

[Projectopdrachten](/python/projectopdrachten)

# Python basis

## Foutafhandeling

Om er voor te zorgen dat gebruikers niet met foutmeldingen worden geconfronteerd en applicaties niet instorten als een gebruiker iets verkeerd doet, is het belangrijk dat fouten worden afgevangen.

Bij applicaties waarbij om invoer wordt gevraagd kan niet van tevoren worden voorspeld wat een gebruiker gaat invoeren. Alles is mogelijk, maar een applicatie kan niet altijd met de invoer van een gebruiker overweg....

```
prompt = "Geef een getal tussen 1 en 10\n" getal = int ( input ( prompt ) )
print ( 10 + getal )
```

Als de gebruiker nu `sdfdsf` invult wordt onderstaande error getoond:

```
ValueError : invalid literal for int ( ) with base 10 : 'sdfdsf'
( venv ) janjaap@iMac - Pro - van - Jan pythoncisco %
```

Python probeert de input om te zetten naar een `int` , maar dat lukt niet met `sdfs` .

Het programma wordt onderbroken.

Om te voorkomen dat de programma abrupt stopt nadat er een fout optreedt, kan de code eerst getest worden en kan de developer bepalen wat het programma moet doen bij een fout.

```
try : prompt = "Geef een getal tussen 1 en 10\n" getal = int ( input ( prompt ) ) print ( 10 + getal )
except : print ( 'Oeps, er ging iets mis' )
```

Door het try/except block wordt de code getest en als er iets fout gaat wordt de regel 'Oeps er ging iets mis' getoond. Nog niet geweldig, maar beter dan een lelijke foutmelding.

Het programma wordt uitgebreid met een while-lus, zodat de gebruiker net zo lang invoer kan geven totdat het programma een waarde krijgt waarmee de berekening kan worden uitgevoerd....

```
doorgaan = True
while doorgaan : try : prompt = "Geef een getal tussen 1 en 10\n" getal = int ( input ( prompt ) ) print ( 10 + getal ) doorgaan = False except : print ( 'Geef een getal anders kan het programma geen berekening uitvoeren!' )
```

Hieronder de output van het programma....

```
Geef een getal tussen 1 en 10 bla
Geef een getal anders kan het programma geen berekening uitvoeren!
Geef een getal tussen 1 en 10
3
13
```

Het programma kan nog robuuster worden gemaakt. De gebruiker moet een getal tussen 1 en 10 geven. Python kan wel controleren of de invoer van het juiste type is, maar de programmeur bepaalt of een getal zich binnen de gewenste range bevindt. Als er een getal hoger dan 10 en lager dan 1 wordt gegeven kan je zelf een error programmeren...

```
doorgaan = True
while doorgaan : try : prompt = "Geef een getal tussen 1 en 10\n" getal = int ( input ( prompt ) ) if getal > 10 or getal < 0 : raise Exception else : print ( 10 + getal ) doorgaan = False except ValueError : print ( 'Geef een getal anders kan het programma geen berekening uitvoeren!' ) except : print ( "Alleen getallen tussen 1 en 10 zijn geldig!" )
```

Nu is het vrijwel onmogelijk om het programma nog over zijn toeren te krijgen. Alle input die niet geldig is wordt afgevangen en er wordt een passende melding gegeven. Het programma draait net zo lang door tot de gewenste input is gegeven.

### Onderwerpen

- [Foutafhandeling](#foutafhandeling)
### Pagina's

[Introductie](/html/introductie)

[Starten met HTML](/html/starten-met-html)

[HTML structuur](/html/html-structuur)

[Veel voorkomende tags](/html/veel-voorkomende-tags)

[Bestanden beheren](/html/bestanden-beheren)

[Eerste website](/html/eerste-website)

[Tabellen](/html/tabellen)

[Afbeeldingen aanpassen](/html/afbeeldingen-aanpassen)

[Formulieren](/html/formulieren)

[Website vanaf schets](/html/website-vanaf-schets)

[Hosting](/html/hosting)

[Tot slot](/html/tot-slot)

[Introductie](/html/introductie)

[Starten met HTML](/html/starten-met-html)

[HTML structuur](/html/html-structuur)

[Veel voorkomende tags](/html/veel-voorkomende-tags)

[Bestanden beheren](/html/bestanden-beheren)

[Eerste website](/html/eerste-website)

[Tabellen](/html/tabellen)

[Afbeeldingen aanpassen](/html/afbeeldingen-aanpassen)

[Formulieren](/html/formulieren)

[Website vanaf schets](/html/website-vanaf-schets)

[Hosting](/html/hosting)

[Tot slot](/html/tot-slot)

# HTML 5

## Tot slot

Als alles gelukt is tot nu toe, dan heb je samen met collega's een website gebouwd! Uiteindelijk is dit precies wat je moet leren in deze opleiding! Samen met anderen applicaties bouwen!

Applaus voor jezelf! Goed bezig! Je bent een baas!

**Wat heb je tot nu toe geleerd:**

- Je kunt op basis van een wireframe een html-structuur opzetten voor een eenvoudige website
- Je kunt html-tags en attributen toepassen
- Je kunt headings, lijsten, links en tabellen toepassen
- Je kunt afbeeldingen bijsnijden en geschikt maken voor internet

**Wat nu?**

- De website van Wilkens is goed opgezet, maar hij heeft nog het uiterlijk van een jaren-90 website.
- In de volgende cursus over CSS ga je leren hoe je verschillende HTML-elementen kunt vormgeven en positioneren.

### Onderwerpen

- [Tot slot](#tot-slot)
### Pagina's

[Introductie](/javascript/introductie)

[Javascript Basis](/javascript/javascript-basis)

[Javascript loops en condities](/javascript/javascript-loops-en-condities)

[Javascript arrays](/javascript/javascript-arrays)

[Javascript en DOM](/javascript/javascript-en-dom)

[Javascript en Formulieren](/javascript/javascript-en-formulieren)

[Javascript functies](/javascript/javascript-functies)

[Javascript listeners](/javascript/javascript-listeners)

[Events in javascript](/javascript/events-in-javascript)

[NodeJS, Express en MySQL](/javascript/nodejs-express-en-mysql)

[Introductie](/javascript/introductie)

[Javascript Basis](/javascript/javascript-basis)

[Javascript loops en condities](/javascript/javascript-loops-en-condities)

[Javascript arrays](/javascript/javascript-arrays)

[Javascript en DOM](/javascript/javascript-en-dom)

[Javascript en Formulieren](/javascript/javascript-en-formulieren)

[Javascript functies](/javascript/javascript-functies)

[Javascript listeners](/javascript/javascript-listeners)

[Events in javascript](/javascript/events-in-javascript)

[NodeJS, Express en MySQL](/javascript/nodejs-express-en-mysql)

# Javascript

## Javascript arrays

### Leerdoelen

- Je weet wat een array is en wat je er mee kunt doen.
- Je kunt zelf arrays maken en elementen uit een array laten weergeven
- Je kunt elementen aan een array toevoegen en verwijderen
- Je kunt bewerkingen op alle elementen in een array laten uitvoeren

### Wat is een array

- Een array in javascript is vergelijkbaar met arrays in andere programmeertalen.
- Een array is een variabele die meerdere waarden kan bevatten.
- Een array kan verschillende type waarden bevatten (strings, numbers, arrays, objects etc.)
- Je maakt arrays met behulp van 'squared brackets []'.

```
const myArray = [ 1 , 2 , 3 , 4 , "Jan" ] ;
//Alle waarden uit myArray weergeven in de console...
for ( let i = 0 ; i < myArray . length ; i ++ ) { console . log ( myArray [ i ] ) ;
}
```

### Bewerkingen

- Een element toevoegen aan een array `array.push('hallo')`
- De laatste waarde uit een array verwijderen `array.pop()`
- Vind meer bewerkingen op [w3schools](https://www.w3schools.com/js/js_array_methods.asp)

### Weergeven

```
const myArray = [ 1 , 2 , 3 , 4 , "Jan" ] ;
//Een elemement uit een array weergeven console . log ( myArray [ 0 ] ) // 1 wordt weergegeven in de console
//Een element opzoeken en laten zien op welke positie het staat.. console . log ( myArray . indexOf ( "Jan" ) ) // 4 wordt weergegeven in de console
//Alle elementen uit een array weergeven:
for ( i = 0 ; i < myArray . length ; i ++ ) { console . log ( myArray [ i ] )
}
```

## Uitleg

- [Alles over arrays op w3schools](https://www.w3schools.com/js/js_arrays.asp)
- [Alles over arraymethods](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array)

#### Oefening

Monkey Shuffle is een webpagina met 9 plaatjes van apen. Door de pagina te verversen worden de plaatjes door elkaar gehusseld. In de code wordt gebruik gemaakt van een array met de namen van de plaatjes. Zoek 9 afbeeldingen van je favoriete dier en zorg dat ze zijn uitgesneden op het formaat 300 bij 300 pixels.

### Onderwerpen

- [Javascript arrays](#javascript-arrays)
- [Uitleg](#uitleg)
### Pagina's

[Introductie](/php/introductie)

[PHP code maken](/php/php-code-maken)

[PHP variabelen](/php/php-variabelen)

[Condities](/php/condities)

[Tekstbewerkingen](/php/tekstbewerkingen)

[Loops](/php/loops)

[Formulieren](/php/formulieren)

[Sessions](/php/sessions)

[Functions](/php/functions)

[Opdracht Pokerio](/php/opdracht-pokerio)

[Opdracht Casino](/php/opdracht-casino)

[Proeftoetsen](/php/proeftoetsen)

[Toets](/php/toets)

[Hertoets](/php/hertoets)

[Introductie](/php/introductie)

[PHP code maken](/php/php-code-maken)

[PHP variabelen](/php/php-variabelen)

[Condities](/php/condities)

[Tekstbewerkingen](/php/tekstbewerkingen)

[Loops](/php/loops)

[Formulieren](/php/formulieren)

[Sessions](/php/sessions)

[Functions](/php/functions)

[Opdracht Pokerio](/php/opdracht-pokerio)

[Opdracht Casino](/php/opdracht-casino)

[Proeftoetsen](/php/proeftoetsen)

[Toets](/php/toets)

[Hertoets](/php/hertoets)

# Starten met PHP

## Proeftoetsen

### Pizzeria

Pizzeria "circulare delicioso" is bezig met de realisatie van een website waar je een pizza kunt bestellen.

Maak onderstaand formulier en zorg ervoor dat de juiste prijs voor de pizza wordt berekend!

<!-- image -->

Pizza Spianata Piccante € 12,50

<!-- image -->

Pizza Seppi € 11,50

<!-- image -->

Pizza Tirato  € 10,50

Ik wil extra olijven bijbestellen € 2,50

Ik wil extra kaas bijbestellen € 1,50

Ik wil de pizza laten bezorgen € 3,50

```
<?php
//Vanuit het formulier stuur je de waarde door van de pizza en de verschillende opties
//Hier wordt de prijs aan de variabelen $pizza, $kaas, $olijven  en $bezorgd toegekend.
$pizza = 0 ;
$kaas = 0 ;
$olijven = 0 ;
$bezorgd = 0 ;
if ( isset ( $_POST [ 'pizza' ] ) ) { $pizza = $_POST [ 'pizza' ] ;
}
if ( isset ( $_POST [ 'kaas' ] ) ) { $kaas = $_POST [ 'kaas' ] ;
}
if ( isset ( $_POST [ 'olijven' ] ) ) { $olijven = $_POST [ 'olijven' ] ;
}
if ( isset ( $_POST [ 'bezorgd' ] ) ) { $bezorgd = $_POST [ 'bezorgd' ] ;
}
//Vul de code aan om te voldoen aan het testscenario
```

#### Testscenario

Als je een pizza Tirato besteld met extra kaas en je laat hem bezorgen, dan zie je op het scherm:

Bedankt voor uw bestelling!

- U heeft een pizza: € 10,50
- U heeft extra kaas besteld: € 1,50
- U wilt de pizza laten bezorgen: € 3,50
- Als de pizzabezorger komt moet u € 15,50 betalen!

Als je een pizza Spinacio Piccante  besteld met extra olijven en je laat hem **niet** bezorgen, dan zie je op het scherm:

Bedankt voor uw bestelling!

- U heeft een pizza: € 12,50
- U heeft extra olijven besteld: € 1,50
- U komt de pizza zelf afhalen
- U betaalt € 14,00 aan onze kassa.

## Timmerbedrijf

Timmerbedrijf "Houtmans" is bezig met een calculatieprogramma. Zij willen uit kunnen rekenen wat het kost om hout te bestellen om bijvoorbeeld een tafel te maken.

Voor het tafelblad kun je kiezen uit drie verschillende houtsoorten.

Verder kun je kiezen voor een rond of voor een rechthoekig blad. De applicatie rekent het aantal m2 uit en berekent de prijs.

<!-- image -->

Berken - prijs per m2 € 9,50

<!-- image -->

Grenen - prijs per m2 € 8,50

<!-- image -->

Hardhout - prijs per m2 € 11,50

Ik wil een rechthoekige tafel

Breedte in mm

Lengte in mm

Ik wil een ronde tafel

Diameter in mm

## Betonmolen Calculator

Bouwbedrijf Bireco wil graag kunnen uitrekenen hoeveel water, grind en cement er nodig is om beton te kunnen maken.

Voor het bereiden van 1 m3 beton is nodig:

- 325 kg zand
- 650 kg cement
- 1300 kg grind

Je kunt kunt kiezen uit hoogvloeibaar of normaal beton

- Voor 1 m3 hoogvloeibaar beton is 170 liter water nodig
- Voor 1 m3 normaal beton is 160 liter water nodig

#### Formulier betoncalculator

Hoeveel m3 beton is er nodig:

Normaal

Hoogvloeibaar

### Uitwerking betoncalculator

```
< form action = " # " method = " post " > < h4 > Formulier betoncalculator </ h4 > Hoeveel m3 beton is er nodig: < input type = " number " name = " beton " value = " 1 " > < br > < input type = " radio " name = " vloeibaarheid " value = " 160 " checked > Normaal < br > < input type = " radio " name = " vloeibaarheid " value = " 170 " > Hoogvloeibaar < br > < input type = " submit " name = " knop " value = " verstuur " >
</ form >
<?php if ( isset ( $_POST [ 'knop' ] ) ) { echo "<b>Weergave van wat er is ingevuld</b><br>" ; echo "<p>De hoeveelheid beton is: " . $_POST [ 'beton' ] . "m3.</p>" ; echo "<p>De hoeveelheid water die nodig per m3: " . $_POST [ 'vloeibaarheid' ] . " liter.</p>" ; echo "Voor " . $_POST [ 'beton' ] . "m3 beton is nodig:<br>" ; echo ( $_POST [ 'beton' ] * 325 ) . " kg zand<br>" ; echo ( $_POST [ 'beton' ] * 650 ) . " kg cement<br>" ; echo ( $_POST [ 'beton' ] * 1300 ) . " kg grind<br>" ; echo ( $_POST [ 'vloeibaarheid' ] * $_POST [ 'beton' ] ) . " liter water<br>" ;
}
?>
```

## Oefentoets Zwemcalculator

[Download de oefentoets zwemcalculator](https://static.edutorial.nl/php/Zwembadcalculator.pdf)

### Onderwerpen

- [Proeftoetsen](#proeftoetsen)
- [Timmerbedrijf](#timmerbedrijf)
- [Betonmolen Calculator](#betonmolen-calculator)
- [Oefentoets Zwemcalculator](#oefentoets-zwemcalculator)
### Pagina's

[Introductie](/python/introductie)

[Python installeren](/python/python-installeren)

[Werkwijze](/python/werkwijze)

[Variabelen](/python/variabelen)

[Berekeningen](/python/berekeningen)

[Tekstfuncties](/python/tekstfuncties)

[Lists](/python/lists)

[Input functions](/python/input-functions)

[Loops en lists](/python/loops-en-lists)

[Condities](/python/condities)

[Werken met tekst](/python/werken-met-tekst)

[Foutafhandeling](/python/foutafhandeling)

[Functions](/python/functions)

[Modules](/python/modules)

[PyPi](/python/pypi)

[Projectopdrachten](/python/projectopdrachten)

[Introductie](/python/introductie)

[Python installeren](/python/python-installeren)

[Werkwijze](/python/werkwijze)

[Variabelen](/python/variabelen)

[Berekeningen](/python/berekeningen)

[Tekstfuncties](/python/tekstfuncties)

[Lists](/python/lists)

[Input functions](/python/input-functions)

[Loops en lists](/python/loops-en-lists)

[Condities](/python/condities)

[Werken met tekst](/python/werken-met-tekst)

[Foutafhandeling](/python/foutafhandeling)

[Functions](/python/functions)

[Modules](/python/modules)

[PyPi](/python/pypi)

[Projectopdrachten](/python/projectopdrachten)

# Python basis

## Functions

Met functies kun je stukken code schrijven die je vaker nodig hebt. In plaats van iedere keer dezelfde code in te typen, kun je een functie *definiëren* en *aanroepen* op het moment dat je de code nodig hebt.

Hieronder een voorbeeld van een simpele functie

```
# functie definiëren
def groet_gebruiker ( ) : print ( "Hallo beste gebruiker, leuk dat je er bent" )
# functie aanroepen groet_gebruiker ( )
# output Hallo beste gebruiker , leuk dat je er bent
```

Met 'def' geef je aan dat je een functie wil definiëren. De code die ingesprongen is, hoort bij de functie. Iedere keer als de functie groet\_gebruiker() wordt aangeroepen, zoals in de regels onder de functie, wordt die code uitgevoerd.

## Informatie doorgeven aan een functie

Natuurlijk is bovenstaand voorbeeld nog niet zo nuttig. Maar stel je voor dat je iedere gebruiker die inlogt wil begroeten met een persoonlijke groet. Dat kan met onderstaande functie...

```
def groet_gebruiker ( naam ) : print ( f"Hallo beste { naam } , leuk dat je er bent" )
# functie aanroepen groet_gebruiker ( 'Kees' )
# output Hallo beste Kees , leuk dat je er bent
```

## Positional arguments

Bovenstaande functie groet\_gebruiker(naam) accepteert 1 argument. Je kunt meerdere argumenten meegeven aan een functie. We kunnen de functie uitbreiden met een voornaam en een achternaam. Python weet niets van voornamen en achternamen, dus je kunt de voor- en achternaam met elkaar verwisselen als je ze in de verkeerde volgorde doorgeeft.

De positie van de argumenten is dus bepalend.

```
def groet_gebruiker ( voornaam , achternaam ) : print ( f"Hallo beste { voornaam } { achternaam } , leuk dat je er bent" )
# functie aanroepen groet_gebruiker ( 'van der Broek' , 'Kees' )
# output Hallo beste van der Broek Kees , leuk dat je er bent
```

## Named arguments

Je kunt python ook forceren om te letten op de namen van de variabelen, zodat je zeker weet dat alles in de juiste volgorde wordt geprint.

```
def groet_gebruiker ( voornaam , achternaam ) : print ( f"Hallo beste { voornaam } { achternaam } , leuk dat je er bent" )
# functie aanroepen groet_gebruiker ( achternaam = 'van der Broek' , voornaam = 'Kees' )
# output Hallo beste Kees van der Broek , leuk dat je er bent
```

## Default waarden invullen

Als een functie 2 argumenten accepteert, maar je weet er maar 1 dan kun je het 2e argument een default waarde aan laten nemen....

```
def groet_gebruiker ( voornaam , achternaam = "" ) : print ( f"Hallo beste { voornaam } { achternaam } , leuk dat je er bent" )
# functie aanroepen groet_gebruiker ( 'Kees' )
# output Hallo beste Kees , leuk dat je er bent
```

De achternaam blijft leeg, omdat dat de default waarde is. Er blijft wel een spatie staan, dat komt omdat tussen voornaam en achternaam een spatie staat.

Zonder default waarde voor achternaam, kun je niet een argument weglaten. Als je dat doet krijg je een foutmelding...

```
def groet_gebruiker ( voornaam , achternaam = ) : print ( f"Hallo beste { voornaam } { achternaam } , leuk dat je er bent" )
# functie aanroepen groet_gebruiker ( 'Kees' )
# output TypeError : groet_gebruiker ( ) missing 1 required positional argument : 'achternaam'
```

## Return waarde

Een functie kan in plaats van iets te printen ook een waarde teruggeven. Als we bovenstaande functie ombouwen met een return-waarde dan ziet dat er zo uit.

```
def groet_gebruiker ( voornaam , achternaam = ) : return f"Hallo beste { voornaam } { achternaam } , leuk dat je er bent"
# functie aanroepen datum = "Het is vandaag 27 januari." groet = groet_gebruiker ( 'Kees' , 'Jansen' )
print ( f" { datum } { groet } " )
# output Het is vandaag 27 januari . Hallo beste Kees Jansen , leuk dat je er bent
```

Je ziet dat je nu de return-waarde van de functie ergens in je programma kunt hergebruiken.

### Onderwerpen

- [Functions](#functions)
- [Informatie doorgeven aan een functie](#informatie-doorgeven-aan-een-functie)
- [Positional arguments](#positional-arguments)
- [Named arguments](#named-arguments)
- [Default waarden invullen](#default-waarden-invullen)
- [Return waarde](#return-waarde)
### Pagina's

[Introductie](/python/introductie)

[Python installeren](/python/python-installeren)

[Werkwijze](/python/werkwijze)

[Variabelen](/python/variabelen)

[Berekeningen](/python/berekeningen)

[Tekstfuncties](/python/tekstfuncties)

[Lists](/python/lists)

[Input functions](/python/input-functions)

[Loops en lists](/python/loops-en-lists)

[Condities](/python/condities)

[Werken met tekst](/python/werken-met-tekst)

[Foutafhandeling](/python/foutafhandeling)

[Functions](/python/functions)

[Modules](/python/modules)

[PyPi](/python/pypi)

[Projectopdrachten](/python/projectopdrachten)

[Introductie](/python/introductie)

[Python installeren](/python/python-installeren)

[Werkwijze](/python/werkwijze)

[Variabelen](/python/variabelen)

[Berekeningen](/python/berekeningen)

[Tekstfuncties](/python/tekstfuncties)

[Lists](/python/lists)

[Input functions](/python/input-functions)

[Loops en lists](/python/loops-en-lists)

[Condities](/python/condities)

[Werken met tekst](/python/werken-met-tekst)

[Foutafhandeling](/python/foutafhandeling)

[Functions](/python/functions)

[Modules](/python/modules)

[PyPi](/python/pypi)

[Projectopdrachten](/python/projectopdrachten)

# Python basis

## Modules

Naarmate je code complex wordt, ga je steeds meer code onderbrengen in functies. Hierdoor blijft je code overzichtelijk. Als je logische namen voor functies en variabelen gebruikt houdt je veel meer overzicht over de structuur van je programma. Naarmate het aantal functies groeit kun je ook overwegen om functies in aparte bestanden onder te brengen. Dit soort bestanden noem je modules.

Een voorbeeld: Stel je krijgt een .csv bestand met namen van gebruikers die je netjes uit moet printen.

Het .csv bestand is een soort tekstbestand dat is geëxporteert uit Excel.

In ons geval bevatten de rijen een voornaam, een tussenvoegsel en een achternaam.

Dit is het .csv bestand...

```
Jan , van der , vliet , zandlaan 13 , 4930 FJ , Harsen
Kees , , Marijnissen , Perenboomweg 21 , 3999 GG , Plaaggeest
GRIET , van der , Pol , Harlekijnplein 33 , 4952 DN , Den haag
Tara , , weeslanden , Kreakenmolenweg 3 , 3900 DG , Muizegat
clarijn , , Ommezwaai , Melemoor 20 , 4992 DS , Haperen
Piet , De , Vries , Stelsprong 10 , 4930 DF , Harsen
Jan jaap , , Siewers , De kaapstander 20 , 8251 LH , Dronten
```

Je ziet dat de namen soms met hoofdletters beginnen, maar soms ook weer niet.

We hebben de taak om de namen netjes af te drukken op het scherm. Onderaan de lijst moet het aantal personen worden weergegeven. Dit doen we in een aantal stappen:

- Open het .csv-bestand in read modus
- Lees alle regels uit het .csv bestand en tel de regels
- Zet alle letters in een regel om naar kleine letters
- Breek iedere regel op in een voornaam, tussenvoegsel, achternaam, adres, postcode en plaats
- Zorg ervoor dat voornaam en achternaam beginnen met een hoofdletter
- Voeg een veld volledige\_naam toe die is opgebouwd uit voornaam, tussenvoegsel en achternaam
- Print de volledige naam van alle personen op het scherm
- Print het aantal personen op het scherm

## Functies gebruiken

Dat zijn heel wat taken om in 1 script uit te voeren! Laten we de code opbreken in functies:

```
def sanitize ( line ) : # haal alle dubbele spaties en hoofdletters eruit pass
def create_person ( lst ) : # zet de gegevens om in een dictionary
def add_fullname ( person ) : # stel voor- en achternaam samen tot een volledige naam pass def print_persons ( persons , filter = [ "full_name" ] ) : # print de van alle personen de volledige naam en het totaal aantal personen pass
```

Als je de functies zo bekijkt, kun je al heel goed zien wat het programma gaat doen.

Hieronder de implementatie van de functies.

1. Haal alle dubbele spaties en hoofdletters eruit

```
def sanitize ( line ) : # kleine letters maken en spaties voor en na het woord weghalen new_lst = [ ] lst = line . split ( ',' ) for item in lst : new_lst . append ( item . lower ( ) . strip ( ) ) return new_lst
```

2. Converteer naar een dictionary zodat we toegang hebben tot de verschillende elementen van de naam:

```
def create_person ( lst ) : person = { "voornaam" : "" , "tussenvoegsel" : "" , "achternaam" : "" } person [ "voornaam" ] = lst [ 0 ] person [ "tussenvoegsel" ] = lst [ 1 ] person [ "achternaam" ] = lst [ 2 ] return person
```

3. Voeg de volledige naam toe aan de person dictionary:

```
def add_fullname ( person ) : if person [ "tussenvoegsel" ] == "" : person [ 'full_name' ] = f" { person [ 'voornaam' ] . title ( ) } { person [ 'achternaam' ] . title ( ) } " else : person [ 'full_name' ] = f" { person [ 'voornaam' ] . title ( ) } { person [ 'tussenvoegsel' ] } { person [ 'achternaam' ] . title ( ) } " return person
```

4. Print volledige naam en aantal personen

```
def print_persons ( persons , filter = [ "full_name" ] ) : counter = 0 for person in persons : counter += 1 for attr in filter : print ( person [ attr ] . title ( ) , end = " " ) print ( end = "\n" ) print ( f"Er zijn in totaal { counter } personen" )
```

Bovenstaande functies beslaan de totale functionaliteit van het programma.

Het basis programma bestaat uit volgende functie-aanroepen

```
persons = [ ]
for line in open ( "test.csv" , 'rt' ) : lst = sanitize ( line ) person = create_person ( lst ) person = add_fullname ( person ) persons . append ( person ) print_persons ( persons )
```

Dat is best veel code voor het uitprinten van een paar namen. Maar in het ontwerp is al een beetje nagedacht over toekomstige aanpassingen. Zou het niet handig zijn als je kunt aangeven welke gegevens je van personen wilt uitprinten. Misschien willen we later ook kunnen filteren op naam. Door de functies voor deze opdracht in een module onder te brengen kunnen we ze makkelijk hergebruiken en maken ze het uiteindelijke programma veel overzichtelijker.

Het idee is om nu 2 bestanden aan te maken. Het programma zelf en een module met de functies. Belangrijk is de locatie van de bestanden ten opzicht van elkaar. Als je een module maakt in dezelfde map als het programma, dan kun je de module importeren in het programma...

```
# stel je hebt je file csv_module.py genoemd dan werkt dat zo...
import csv_module
```

Deze manier van werken is al een beetje riskant, omdat je met python ook modules van anderen kunt importeren. Sterker nog standaard wordt Python met meerdere standaard modules geïnstalleerd. De kans dat er al een module bestaat die 'csv' heet is heel aannemelijk. Sterker nog, die bestaat ook!

Probeer maar eens vanaf de commandline:

```
python >> > import csv >> > dir ( csv )
[ 'Dialect' , 'DictReader' , 'DictWriter' , 'Error' , 'QUOTE_ALL' , 'QUOTE_MINIMAL' , 'QUOTE_NONE' , 'QUOTE_NONNUMERIC' , 'Sniffer' , 'StringIO' , '_Dialect' , '__all__' , '__builtins__' , '__cached__' , '__doc__' , '__file__' , '__loader__' , '__name__' , '__package__' , '__spec__' , '__version__' , 'excel' , 'excel_tab' , 'field_size_limit' , 'get_dialect' , 'list_dialects' , 're' , 'reader' , 'register_dialect' , 'unix_dialect' ,
'unregister_dialect' , 'writer' ]
```

Met dir kun je opvragen welke eigenschappen en functies beschikbaar zijn in een module!

Als je verwacht dat je nog veel meer functies gaat maken die te maken hebben met het manipuleren van csv bestanden, dan kun je ook een map maken waarin je meerdere modules bewaard.

Stel je noemt je programma 'main.py' en je hebt een map 'my\_modules' met daarin een bestanden met csv-functies. Dit is dan je mappen-structuur

```
programma | - - main . py | - - my_modules | - - csv . py | - - extra . py
```

In 'main.py' importeer je dan je module met...

```
from modules import csv
```

Het voordeel is nu dat je de zelfgemaakte module gewoon 'csv' kunt noemen. Het werkt net als met bestanden. Er zijn veel bestanden die 'help.txt' heten, maar doordat bestanden in verschillende mappen staan kun je ze toch naast elkaar gebruiken. Je kunt niet 2 bestanden met dezelfde naam in een map bewaren!

## Opdracht

- Maak de module csv en plaats die in een map in je project
- Plaats de functies uit dit hoofdstuk in de module
- Maak het csv-bestand zoals hierboven is aangegeven
- Laadt de module in een python-bestand en zorg dat je de functies kunt gebruiken om de lijst met personen weer te geven.
- Voeg een functie do\_filter() toe aan de module waarmee je kunt filteren op voornaam of achternaam!
- Test het filter met `do_filter("achternaam", "V")` . Output is dan:

Jan van der Vliet Piet de Vries

```
do_filter("plaats", "d")
```

Griet van der Pol Jan Jaap Siewers

### Onderwerpen

- [Modules](#modules)
- [Functies gebruiken](#functies-gebruiken)
- [Opdracht](#opdracht)
### Pagina's

[Introductie](/python/introductie)

[Python installeren](/python/python-installeren)

[Werkwijze](/python/werkwijze)

[Variabelen](/python/variabelen)

[Berekeningen](/python/berekeningen)

[Tekstfuncties](/python/tekstfuncties)

[Lists](/python/lists)

[Input functions](/python/input-functions)

[Loops en lists](/python/loops-en-lists)

[Condities](/python/condities)

[Werken met tekst](/python/werken-met-tekst)

[Foutafhandeling](/python/foutafhandeling)

[Functions](/python/functions)

[Modules](/python/modules)

[PyPi](/python/pypi)

[Projectopdrachten](/python/projectopdrachten)

[Introductie](/python/introductie)

[Python installeren](/python/python-installeren)

[Werkwijze](/python/werkwijze)

[Variabelen](/python/variabelen)

[Berekeningen](/python/berekeningen)

[Tekstfuncties](/python/tekstfuncties)

[Lists](/python/lists)

[Input functions](/python/input-functions)

[Loops en lists](/python/loops-en-lists)

[Condities](/python/condities)

[Werken met tekst](/python/werken-met-tekst)

[Foutafhandeling](/python/foutafhandeling)

[Functions](/python/functions)

[Modules](/python/modules)

[PyPi](/python/pypi)

[Projectopdrachten](/python/projectopdrachten)

# Python basis

## PyPi

PyPi staat voor Python Package index. Het is de plek waar ontwikkelaars hun open source modules beschikbaar stellen voor anderen. Python heeft veel van zijn populariteit te danken aan de eigen developer gemeenschap en de wil om code te delen.

In dit onderdeel worden de volgende modules behandeld:

- PSUtil
- Netmiko

## PSUtil

PSUtil is een module waarmee je gegevens over processen en gegevens over het gebruik van resources zoals CPU, geheugen en netwerkverkeer kunt meten.

## Externe module

PSUtil is een externe module. Deze module moet je dus eerst installeren.

Dit doe je met

`pip` ...

```
python - m pip install psutil
```

Stel je maakt een nieuw `main.py` -bestand, dan kun je gebruik maken van de module door deze te importeren...

```
import psutil print ( psutil . cpu_times ( ) )
```

## Opdracht

Bekijk de [PSUtil documentatie](https://pypi.org/project/psutil/) en probeer uit te vogelen hoe je met

een python-script de IPv4 adressen opvraagt van alle netwerkinterfaces in je computer.

### Onderwerpen

- [PyPi](#pypi)
- [PSUtil](#psutil)
- [Externe module](#externe-module)
- [Opdracht](#opdracht)
### Pagina's

[Introductie](/python/introductie)

[Python installeren](/python/python-installeren)

[Werkwijze](/python/werkwijze)

[Variabelen](/python/variabelen)

[Berekeningen](/python/berekeningen)

[Tekstfuncties](/python/tekstfuncties)

[Lists](/python/lists)

[Input functions](/python/input-functions)

[Loops en lists](/python/loops-en-lists)

[Condities](/python/condities)

[Werken met tekst](/python/werken-met-tekst)

[Foutafhandeling](/python/foutafhandeling)

[Functions](/python/functions)

[Modules](/python/modules)

[PyPi](/python/pypi)

[Projectopdrachten](/python/projectopdrachten)

[Introductie](/python/introductie)

[Python installeren](/python/python-installeren)

[Werkwijze](/python/werkwijze)

[Variabelen](/python/variabelen)

[Berekeningen](/python/berekeningen)

[Tekstfuncties](/python/tekstfuncties)

[Lists](/python/lists)

[Input functions](/python/input-functions)

[Loops en lists](/python/loops-en-lists)

[Condities](/python/condities)

[Werken met tekst](/python/werken-met-tekst)

[Foutafhandeling](/python/foutafhandeling)

[Functions](/python/functions)

[Modules](/python/modules)

[PyPi](/python/pypi)

[Projectopdrachten](/python/projectopdrachten)

# Python basis

## Projectopdrachten

### De stembus

Zoals je weet wordt er tijdens de verkiezingen in Nederland gebruik gemaakt van 'de stembus'. Al jarenlang wordt er geprobeerd om het stemmen te digitaliseren, maar helaas is dat tot op heden nog niet gelukt. Een nobele taak dus voor een nieuwe lichting IT-ers om hier verandering in aan te brengen.

### Projectgroep

Als projectgroep van 3 personen ga je een opstelling maken met 3 laptops. Stemgerechtigden maken gebruik van jullie python-applicatie om hun stem uit te brengen op een van de verkiesbaar gestelde politici. Aan het einde van de stemdag kun je met de applicatie weergeven hoeveel stemmen de verschillende politici hebben gekregen.

Zo kan het invoerscherm er uit zien:

Maak hieronder een keuze?

### Groenlinks

1. Roelfs, A.H. (Anja) (v) Zwolle
2. Pelman, P. (Patrick) (m) Zwolle
3. Roetman-Visser, M. (Marloes) (v)

### ChristenUnie

4. van de Belt, R.A. (Ruben) (m) Zwolle
5. Rots, D.G. (Gerdien) (v) Zwolle
6. de Boer, J.W. (Wietse) (m) Zwolle

- Hier is het [complete overzicht](https://www.kiesraad.nl/binaries/kiesraad/documenten/proces-verbalen/2023/10/23/definitief-vastgestelde-kandidatenlijsten-tk-2023/Kandidatenlijsten_TK2023.zip) . Dit is een enorme lijst met alle kandidaten voor de tweede kamer verkiezingen in 2023. Maak een werkbare selectie uit het bestand "osv3-5\_kandidaatgegevens\_TK2023.csv". (10 - 20 kandidaten kunnen kiezen is voldoende voor jouw applicatie)
- De applicatie moet 'hufter-proof' zijn. Probeer errors op het scherm te vermijden.
- De applicatie moet 'veilig' zijn. Dat is lastig, maar probeer te voorkomen dat mensen meerdere keren kunnen stemmen.
- Er moet met 3 computers tegelijk gestemd kunnen worden.
- Nadat er gestemd is kun je een overzicht genereren van alle politici en het aantal keer dat er op ze is gestemd. De lijst wordt aflopend gesorteerd op het aantal keer dat is gestemd.
- Hoe op- en in te leveren en alle criteria voor het eindgesprek vind je op [https://static.edutorial.nl/presentaties](https://static.edutorial.nl/presentaties/index.php?tpl=deltion&md=301_python/python_11_april.md#1)

## Projecten

### Project Warmred

- Download de behoefte-analyse voor het [project Warmred](https://static.edutorial.nl/python/proefexamen_warmred.docx)
- Maak een [stroomdiagram](https://static.edutorial.nl/python/activiteiten_diagram.docx) om de activiteiten op volgorde weer te geven
- [Voorbeeld stroomdiagram](https://static.edutorial.nl/python/python_stroomschema.pdf)
- Gebruik [deze bestanden](https://static.edutorial.nl/python/apachelog_v2.zip) om een tool te maken volgens de beschrijving in de behoefte-analyse.
- Hieronder zie je een voorbeeld van het keuzemenu dat de tool laat zien nadat de applicatie is opgestart.

```
===============================================================
Maak een keuze
0. Maak MySQL-tabel apache-log leeg
1. Laadt het apache-log in mysql
2. Overzicht van top 10 meest gebruikte browsers
3. enz. enz.
===============================================================
Maak een keuze:
```

### Project Flitspaal

- Download de behoefte-analyse voor het [project flitspaal](https://static.edutorial.nl/python/proefexamen_flitspaal_v2.docx) .
- Download de (gedeeltelijke) applicatie. [Projectbestanden flitspaal](https://static.edutorial.nl/python/project_flits_v2.zip)
- Maak een [stroomdiagram](https://static.edutorial.nl/python/activiteiten_diagram.docx) voor het bouwen van de applicatie.
- Pas opdracht.py aan, zodat de werking van de applicatie voldoet aan de opdracht
- Hieronder zie je de uitwerking van het keuzescherm:

```
===============================================================
Maak een keuze
1. Tabellen leegmaken en nieuwe csv-bestanden inlezen
2. Overzicht van de flitscameras en hun locatie
3. Overzicht van de boetes op 50-kilometer wegen
4. Overzicht van auto's waarvan het kenteken bestaat uit 1 letter , 3 cijfers en 2 letters (bijv. X-999-XX)
5. Overzicht van overtredingen voor een bepaald kenteken
6. De top 10 van camera's die de hoogste gemiddelde snelheidsoverschrijding hebben gemeten
7. De top 10 van auto's die het meest geflitst zijn
8. De top 10 van camera's die het meeste geflitst hebben
9. De top 10 van kentekens met het hoogste bedrag aan boetes en het aantal keer dat ze geflitst zijn
===============================================================
Maak een keuze:
```

### Project Superduper

- Download de behoefte-analyse voor het [project superduper](https://static.edutorial.nl/python/behoefte-analyse_proefexamen_superduper.docx) .
- Download de (gedeeltelijke) applicatie. [Projectbestanden superduper](https://static.edutorial.nl/python/superduper2.zip)
- Maak een [stroomdiagram](https://static.edutorial.nl/python/activiteiten_diagram.docx) voor het bouwen van de applicatie.
- Pas opdracht.py aan, zodat de werking van de applicatie voldoet aan de opdracht

### Onderwerpen

- [Projectopdrachten](#projectopdrachten)
- [Projecten](#projecten)
### Pagina's

[Introductie](/dbo/introductie)

[Wat is een database](/dbo/wat-is-een-database)

[Onderdelen van een database](/dbo/onderdelen-van-een-database)

[Hoe werkt een database](/dbo/hoe-werkt-een-database)

[Informatie analyse](/dbo/informatie-analyse)

[Relationeel model](/dbo/relationeel-model)

[Normaliseren](/dbo/normaliseren)

[Bloemenzaak](/dbo/bloemenzaak)

[Reminder](/dbo/reminder)

[DeeBee Train](/dbo/deebee-train)

[Voorbeelden](/dbo/voorbeelden)

[EasyTiger Patio](/dbo/easytiger-patio)

[Introductie](/dbo/introductie)

[Wat is een database](/dbo/wat-is-een-database)

[Onderdelen van een database](/dbo/onderdelen-van-een-database)

[Hoe werkt een database](/dbo/hoe-werkt-een-database)

[Informatie analyse](/dbo/informatie-analyse)

[Relationeel model](/dbo/relationeel-model)

[Normaliseren](/dbo/normaliseren)

[Bloemenzaak](/dbo/bloemenzaak)

[Reminder](/dbo/reminder)

[DeeBee Train](/dbo/deebee-train)

[Voorbeelden](/dbo/voorbeelden)

[EasyTiger Patio](/dbo/easytiger-patio)

# Database ontwerp

## DeeBee Train

## Database trainingcentre

**DeebeeTrain trainingen** Voor een groot bedrijf (DeebeeTrain) moet worden vastgelegd welke cursussen allemaal worden aangeboden aan eigen medewerkers en wie welke cursus wanneer volgt. Het bedrijf heeft een aantal trainers in dienst die bijvoorbeeld projectmanagementcursussen aanbieden aan de andere medewerkers. Ook zijn er cursussen op het gebied van software engineering en databases.

Het bedrijf kent een aantal afdelingen en iedere afdeling wordt geleid door een afdelingshoofd. Het afdelingshoofd is één van de medewerkers op de afdeling. Medewerkers hebben een chef. Een chef kan meerdere medewerkers onder zich hebben. Een medewerker werkt altijd maar op 1 afdeling.

Een cursus wordt op meerdere momenten/datums uitgevoerd. De cursus wordt altijd uitgevoerd door een medewerker. Een medewerker kan als docent meerdere cursussen uitvoeren. Het kan ook zo zijn dat een cursus op verschillende momenten door verschillende medewerkers wordt uitgevoerd.

Alle medewerkers kunnen zich inschrijven voor cursussen. Je geeft dan altijd aan welke cursus je op welk moment wilt volgen. Na afloop van een cursus vindt een evaluatie plaats. Een cursist geeft de desbetreffende cursus een aantal sterren: 1 is het laagst, 5 is het hoogst.

### Onderwerpen

- [DeeBee Train](#deebee-train)
- [Database trainingcentre](#database-trainingcentre)
### Pagina's

[Introductie](/dbo/introductie)

[Wat is een database](/dbo/wat-is-een-database)

[Onderdelen van een database](/dbo/onderdelen-van-een-database)

[Hoe werkt een database](/dbo/hoe-werkt-een-database)

[Informatie analyse](/dbo/informatie-analyse)

[Relationeel model](/dbo/relationeel-model)

[Normaliseren](/dbo/normaliseren)

[Bloemenzaak](/dbo/bloemenzaak)

[Reminder](/dbo/reminder)

[DeeBee Train](/dbo/deebee-train)

[Voorbeelden](/dbo/voorbeelden)

[EasyTiger Patio](/dbo/easytiger-patio)

[Introductie](/dbo/introductie)

[Wat is een database](/dbo/wat-is-een-database)

[Onderdelen van een database](/dbo/onderdelen-van-een-database)

[Hoe werkt een database](/dbo/hoe-werkt-een-database)

[Informatie analyse](/dbo/informatie-analyse)

[Relationeel model](/dbo/relationeel-model)

[Normaliseren](/dbo/normaliseren)

[Bloemenzaak](/dbo/bloemenzaak)

[Reminder](/dbo/reminder)

[DeeBee Train](/dbo/deebee-train)

[Voorbeelden](/dbo/voorbeelden)

[EasyTiger Patio](/dbo/easytiger-patio)

# Database ontwerp

## EasyTiger Patio

### Casus

EasyTiger Patio is een klein cafe/muziektheater dat muziekavonden organiseert waarop bands

op bezoek komen om te spelen. De eigenaar van EasyTiger Patio wil graag een overzicht

kunnen zien met de bands die komen spelen. Op 1 avond is er ruimte voor een hoofdact en een

supportact, maar er zijn ook wel eens festivals waarbij er meerdere hoofdacts spelen op een

avond of dag. Om een band in te plannen moet er een aanvangstijd bekend zijn. Bands moeten

aangeven hoeveel sets ze spelen en hoe lang een set duurt. Van bands wordt verder

bijgehouden, wie de bandleden zijn van de band met email-adres en telefoonnummer. Het

muziek-genre, de herkomst van de band en een korte omschrijving.

Soms is de toegang gratis, maar in veel gevallen wordt er entreegeld gevraagd. Een band heeft

zo zijn prijs.

Per avond wil de eigenaar weten hoeveel mensen er aanwezig zijn geweest en waar die

mensen allemaal vandaan komen. Van de mensen die een kaartje kopen wordt bijgehouden

wat hun postcode is. Om te zien of het aantrekken van bands ook wat oplevert wil de eigenaar

bij kunnen houden wat de omzet is geweest op de avonden dat er bands spelen in EasyTiger

Patio. Het gaat hierbij om de drank-omzet en de verdiensten aan entreegeld.

### Onderwerpen

- [EasyTiger Patio](#easytiger-patio)
### Pagina's

[Introductie](/javascript/introductie)

[Javascript Basis](/javascript/javascript-basis)

[Javascript loops en condities](/javascript/javascript-loops-en-condities)

[Javascript arrays](/javascript/javascript-arrays)

[Javascript en DOM](/javascript/javascript-en-dom)

[Javascript en Formulieren](/javascript/javascript-en-formulieren)

[Javascript functies](/javascript/javascript-functies)

[Javascript listeners](/javascript/javascript-listeners)

[Events in javascript](/javascript/events-in-javascript)

[NodeJS, Express en MySQL](/javascript/nodejs-express-en-mysql)

[Introductie](/javascript/introductie)

[Javascript Basis](/javascript/javascript-basis)

[Javascript loops en condities](/javascript/javascript-loops-en-condities)

[Javascript arrays](/javascript/javascript-arrays)

[Javascript en DOM](/javascript/javascript-en-dom)

[Javascript en Formulieren](/javascript/javascript-en-formulieren)

[Javascript functies](/javascript/javascript-functies)

[Javascript listeners](/javascript/javascript-listeners)

[Events in javascript](/javascript/events-in-javascript)

[NodeJS, Express en MySQL](/javascript/nodejs-express-en-mysql)

# Javascript

## Javascript functies

### Leerdoelen

- Je weet wat een 'functie' is en wat je er mee kunt doen.
- Je kunt zelf functies maken
- Je kunt functies uit laten voeren in javascript

### Functies

Functies in javascript lijken weer veel op functies in andere programmeertalen. Een functie is een blok code dat je vaker wilt gebruiken.

Javascript heeft zelf functies, maar je kunt ook eigen functies maken.

Dit is zijn functies van javascript....

```
console . log ( "Deze tekst komt in de console" ) ;
alert ( "Deze tekst verschijnt in een dialog-box" ) ;
```

Om een eigen functie te gebruiken moet je hem maken en aanroepen:

```
<! DOCTYPE html >
< html lang = " en " > < head > < meta charset = " UTF-8 " > < title > Title </ title >
</ head >
< body > < script > function makeBodyBackgroundYellow ( ) { document . body . style . backgroundColor = "yellow" ; } makeBodyBackgroundYellow ( ) ; </ script >
</ body >
</ html >
```

Functies kunnen ook argumenten accepteren. Je kunt een object of andere type variabele meegeven in de aanroep van een functie. In het voorgaande voorbeeld krijgt de body een andere achtergrondkleur, maar je kunt ook een HTML-element in de functie-aanroep meegeven. Dat element krijgt een andere achtergrondkleur....

```
< div id = " blokje " style = " width : 100px ; height : 100px ; " > </ div >
< script > function makeBackgroundYellow ( el ) { el . style . backgroundColor = "yellow" ; } makeBackgroundYellow ( document . getElementById ( 'blokje' ) ) ;
</ script >
```

Functies kunnen ook waarden retourneren...

```
< div id = " blokje " style = " width : 100px ; height : 100px ; " > </ div >
< script > function vermenigvuldig ( x , y ) { return x * y ; } document . getElementById ( 'blokje' ) . innerHTML = "De uitkomst is: " + vermenigvuldig ( 3 , 4 ) ;
</ script >
```

Het '+'-teken is nodig om de uitkomst van de functie achter de tekst 'De uitkomst is: ' te plakken.

### Onderwerpen

- [Javascript functies](#javascript-functies)
### Pagina's

[Introductie](/dbo/introductie)

[Wat is een database](/dbo/wat-is-een-database)

[Onderdelen van een database](/dbo/onderdelen-van-een-database)

[Hoe werkt een database](/dbo/hoe-werkt-een-database)

[Informatie analyse](/dbo/informatie-analyse)

[Relationeel model](/dbo/relationeel-model)

[Normaliseren](/dbo/normaliseren)

[Bloemenzaak](/dbo/bloemenzaak)

[Reminder](/dbo/reminder)

[DeeBee Train](/dbo/deebee-train)

[Voorbeelden](/dbo/voorbeelden)

[EasyTiger Patio](/dbo/easytiger-patio)

[Introductie](/dbo/introductie)

[Wat is een database](/dbo/wat-is-een-database)

[Onderdelen van een database](/dbo/onderdelen-van-een-database)

[Hoe werkt een database](/dbo/hoe-werkt-een-database)

[Informatie analyse](/dbo/informatie-analyse)

[Relationeel model](/dbo/relationeel-model)

[Normaliseren](/dbo/normaliseren)

[Bloemenzaak](/dbo/bloemenzaak)

[Reminder](/dbo/reminder)

[DeeBee Train](/dbo/deebee-train)

[Voorbeelden](/dbo/voorbeelden)

[EasyTiger Patio](/dbo/easytiger-patio)

# Database ontwerp

## Voorbeelden

#### Hieronder links naar situaties waarin gevraagd wordt om een database-ontwerp

1. [Casus vakantiepark](https://static.edutorial.nl/dbo/vakantiepark.pdf)
2. [Casus apotheek](https://static.edutorial.nl/dbo/apotheek.pdf)
3. [Casus ziekenhuis](https://static.edutorial.nl/dbo/ziekenhuis.pdf)

### Onderwerpen

- [Voorbeelden](#voorbeelden)
### Pagina's

[Introductie](/dbo/introductie)

[Wat is een database](/dbo/wat-is-een-database)

[Onderdelen van een database](/dbo/onderdelen-van-een-database)

[Hoe werkt een database](/dbo/hoe-werkt-een-database)

[Informatie analyse](/dbo/informatie-analyse)

[Relationeel model](/dbo/relationeel-model)

[Normaliseren](/dbo/normaliseren)

[Bloemenzaak](/dbo/bloemenzaak)

[Reminder](/dbo/reminder)

[DeeBee Train](/dbo/deebee-train)

[Voorbeelden](/dbo/voorbeelden)

[EasyTiger Patio](/dbo/easytiger-patio)

[Introductie](/dbo/introductie)

[Wat is een database](/dbo/wat-is-een-database)

[Onderdelen van een database](/dbo/onderdelen-van-een-database)

[Hoe werkt een database](/dbo/hoe-werkt-een-database)

[Informatie analyse](/dbo/informatie-analyse)

[Relationeel model](/dbo/relationeel-model)

[Normaliseren](/dbo/normaliseren)

[Bloemenzaak](/dbo/bloemenzaak)

[Reminder](/dbo/reminder)

[DeeBee Train](/dbo/deebee-train)

[Voorbeelden](/dbo/voorbeelden)

[EasyTiger Patio](/dbo/easytiger-patio)

# Database ontwerp

## Reminder

### Connections

- Database server
- Poortnummers
- Queries sturen en bewaren

### Models

- Een eenvoudig diagram maken
- Tabellen maken
    - Typen
    - Sleutels
    - Opties (not null, auto increment)
- Records maken

### Workflow

### Onderwerpen

- [Reminder](#reminder)
### Pagina's

[Introductie](/javascript/introductie)

[Javascript Basis](/javascript/javascript-basis)

[Javascript loops en condities](/javascript/javascript-loops-en-condities)

[Javascript arrays](/javascript/javascript-arrays)

[Javascript en DOM](/javascript/javascript-en-dom)

[Javascript en Formulieren](/javascript/javascript-en-formulieren)

[Javascript functies](/javascript/javascript-functies)

[Javascript listeners](/javascript/javascript-listeners)

[Events in javascript](/javascript/events-in-javascript)

[NodeJS, Express en MySQL](/javascript/nodejs-express-en-mysql)

[Introductie](/javascript/introductie)

[Javascript Basis](/javascript/javascript-basis)

[Javascript loops en condities](/javascript/javascript-loops-en-condities)

[Javascript arrays](/javascript/javascript-arrays)

[Javascript en DOM](/javascript/javascript-en-dom)

[Javascript en Formulieren](/javascript/javascript-en-formulieren)

[Javascript functies](/javascript/javascript-functies)

[Javascript listeners](/javascript/javascript-listeners)

[Events in javascript](/javascript/events-in-javascript)

[NodeJS, Express en MySQL](/javascript/nodejs-express-en-mysql)

# Javascript

## Javascript listeners

### Leerdoelen

- Je weet wat een 'listener' is
- Je kunt een listener koppelen aan een DOM-element
- Je kunt vanuit een listener een functie aanroepen

### Listeners

Je hebt inmiddels gezien dat je met een aanroep zoals `onclick` of `onblur` een functie kunt activeren op basis van een gebeurtenis (= event) Een andere manier om ongeveer hetzelfde te bereiken is het koppelen van een `event-listener` aan een html-element. Het html-element 'luistert' dan naar 'events'. Als een bepaald event zich voordoet, kun je een stukje javascript code uit laten voeren.

Bijvoorbeeld:

```
document . getElementById ( "output" ) . addEventListener ( "click" , displayDate ) ; function displayDate ( ) { alert ( new Date ( ) ) ;
}
```

Als je op het element met het attribuut `id=output` klikt, dan wordt de datum weergegeven in een alert-box.

### Onderwerpen

- [Javascript listeners](#javascript-listeners)
### Pagina's

[Introductie](/javascript/introductie)

[Javascript Basis](/javascript/javascript-basis)

[Javascript loops en condities](/javascript/javascript-loops-en-condities)

[Javascript arrays](/javascript/javascript-arrays)

[Javascript en DOM](/javascript/javascript-en-dom)

[Javascript en Formulieren](/javascript/javascript-en-formulieren)

[Javascript functies](/javascript/javascript-functies)

[Javascript listeners](/javascript/javascript-listeners)

[Events in javascript](/javascript/events-in-javascript)

[NodeJS, Express en MySQL](/javascript/nodejs-express-en-mysql)

[Introductie](/javascript/introductie)

[Javascript Basis](/javascript/javascript-basis)

[Javascript loops en condities](/javascript/javascript-loops-en-condities)

[Javascript arrays](/javascript/javascript-arrays)

[Javascript en DOM](/javascript/javascript-en-dom)

[Javascript en Formulieren](/javascript/javascript-en-formulieren)

[Javascript functies](/javascript/javascript-functies)

[Javascript listeners](/javascript/javascript-listeners)

[Events in javascript](/javascript/events-in-javascript)

[NodeJS, Express en MySQL](/javascript/nodejs-express-en-mysql)

# Javascript

## Events in javascript

Een 'event' is een gebeurtenis in Javascript. Als je op een element klikt dan is dat een 'klik'-gebeurtenis oftewel een 'click'-event.

Als een 'event' plaatsvindt, dan kan je applicatie daarop reageren. Bijv. je klikt op een div-element en daardoor verandert de kleur van het div-element.

Om dit voor elkaar te krijgen moet je de volgende stappen ondernemen:

1. Refereer naar een element met getElementById()
2. Gebruik de referentie om een element naar bepaalde 'events' te laten luisteren
    1. Dit noem je een 'event-listener'
    2. Met een 'event-listener' kun je element laten luisteren naar een 'click-event'
3. Reageer op het 'click-event'

```
< div id = " knop " style = " width : 100px ; height : 100px ; background-color : lightblue ; " > Klik me! </ div >
< div id = " view " style = " width : 100px ; height : 100px ; " > Bla </ div >
< script > const el = document . getElementById ( 'knop' ) ; el . addEventListener ( 'click' , function ( ) { const target = document . getElementById ( 'view' ) ; target . style . backgroundColor = "red" ; target . innerHTML = "Ik ben geklikt!" ; } ) ;
</ script >
```

### Een imageslider maken

Bij een imageslider wil je dat je met een klik een andere afbeelding laat zien.

### Hoe maak je een imageslider.

Maak een html-pagina waarin een afbeelding wordt omgewisseld voor een andere afbeelding op het moment dat je er op klikt. Hoe is de aanpak:

- Maak een div-tag waarin een afbeelding wordt weergegeven van bijv. 300 x 400 pixels.
- Maak een achtergrondafbeelding van 3 aanelkaar gemaakte plaatjes. Totaal wordt de afbeelding 300 x 1200 pixels.
- Maak de javascript die de achtergrond-afbeelding steeds 400 pixels naar links verschuift.

Dit is de css-stijl:

```
< style > #apen { width : 400px ; height : 300px ; border : 4px solid black ; background-image : url ( 'https://static.edutorial.nl/js/apen.jpg' ) ; transition : background-position 2s ; } </ style >
```

In de body van het html-document:

```
< div id = " apen " > </ div >
```

Onderaan de html-pagina in de body komt het script:

```
< script > const apen = document . getElementById ( 'apen' ) ; let pos = 0 ; apen . addEventListener ( 'click' , function ( ) { if ( pos >= 800 ) { pos = 0 ; } else { pos += 400 ; } apen . style . backgroundPosition = pos + "px" ; } ) ;
</ script >
```

### Onderwerpen

- [Events in javascript](#events-in-javascript)
### Pagina's

[Introductie](/javascript/introductie)

[Javascript Basis](/javascript/javascript-basis)

[Javascript loops en condities](/javascript/javascript-loops-en-condities)

[Javascript arrays](/javascript/javascript-arrays)

[Javascript en DOM](/javascript/javascript-en-dom)

[Javascript en Formulieren](/javascript/javascript-en-formulieren)

[Javascript functies](/javascript/javascript-functies)

[Javascript listeners](/javascript/javascript-listeners)

[Events in javascript](/javascript/events-in-javascript)

[NodeJS, Express en MySQL](/javascript/nodejs-express-en-mysql)

[Introductie](/javascript/introductie)

[Javascript Basis](/javascript/javascript-basis)

[Javascript loops en condities](/javascript/javascript-loops-en-condities)

[Javascript arrays](/javascript/javascript-arrays)

[Javascript en DOM](/javascript/javascript-en-dom)

[Javascript en Formulieren](/javascript/javascript-en-formulieren)

[Javascript functies](/javascript/javascript-functies)

[Javascript listeners](/javascript/javascript-listeners)

[Events in javascript](/javascript/events-in-javascript)

[NodeJS, Express en MySQL](/javascript/nodejs-express-en-mysql)

# Javascript

## NodeJS, Express en MySQL

### Links

- [LogRocket REST API](https://blog.logrocket.com/build-rest-api-node-express-mysql/)
- [Login en authentication in vanilla javascript](https://dev.to/thedevdrawer/login-validation-authentication-using-vanilla-javascript-4i45)
- [Github news insights top-10 developer programming languages](https://github.blog/news-insights/research/the-state-of-open-source-and-ai/)

### Onderwerpen

- [NodeJS, Express en MySQL](#nodejs%2C-express-en-mysql)
### Pagina's

[Introductie](/php2/introductie)

[PHP en MySQL](/php2/php-en-mysql)

[CRUD applicatie](/php2/crud-applicatie)

[Werken met bestanden](/php2/werken-met-bestanden)

[OO Programmeren](/php2/oo-programmeren)

[Access Modifiers](/php2/access-modifiers)

[Inheritance](/php2/inheritance)

[Project Gallery](/php2/project-gallery)

[Interfaces](/php2/interfaces)

[MVC](/php2/mvc)

[Composer](/php2/composer)

[Radiostation Kraeken](/php2/radiostation-kraeken)

[Opdracht top-10 app](/php2/opdracht-top-10-app)

[Introductie](/php2/introductie)

[PHP en MySQL](/php2/php-en-mysql)

[CRUD applicatie](/php2/crud-applicatie)

[Werken met bestanden](/php2/werken-met-bestanden)

[OO Programmeren](/php2/oo-programmeren)

[Access Modifiers](/php2/access-modifiers)

[Inheritance](/php2/inheritance)

[Project Gallery](/php2/project-gallery)

[Interfaces](/php2/interfaces)

[MVC](/php2/mvc)

[Composer](/php2/composer)

[Radiostation Kraeken](/php2/radiostation-kraeken)

[Opdracht top-10 app](/php2/opdracht-top-10-app)

# PHP Object georiënteerd

## Radiostation Kraeken

#### Casus

Radiostation Kraeken uit Enschede biedt 24 uur per dag 7 dagen per week programma's met muziek en documentaires.

De directeur van het station maakt zich zorgen over de programmering. DJ's komen te laat op het werk en uitzendingen gaan soms de mist in omdat vooraf niet duidelijk is welke muziek gedraaid moet worden.

De directeur is Ton Scheurbuuk. Ton Scheurbuuk wil graag een applicatie/website waarmee bovenstaande problemen verholpen worden. Op de frontpage wil Ton Scheurbuuk het logo van het radiostation en de foto's van legendarische DJ's die de populairste programma's van het station presenteren.

[Radiostation Kraeken](https://docs.google.com/document/d/12oKdhFFYBMgXENWxADqphVDC2TVSVjPnSRixjQg39C4/edit?usp=sharing) [Afbeeldingen](static.edutorial.nl/php2/kraeken_afbeeldingen.zip)

### Onderwerpen

- [Radiostation Kraeken](#radiostation-kraeken)
### Pagina's

[Introductie](/php/introductie)

[PHP code maken](/php/php-code-maken)

[PHP variabelen](/php/php-variabelen)

[Condities](/php/condities)

[Tekstbewerkingen](/php/tekstbewerkingen)

[Loops](/php/loops)

[Formulieren](/php/formulieren)

[Sessions](/php/sessions)

[Functions](/php/functions)

[Opdracht Pokerio](/php/opdracht-pokerio)

[Opdracht Casino](/php/opdracht-casino)

[Proeftoetsen](/php/proeftoetsen)

[Toets](/php/toets)

[Hertoets](/php/hertoets)

[Introductie](/php/introductie)

[PHP code maken](/php/php-code-maken)

[PHP variabelen](/php/php-variabelen)

[Condities](/php/condities)

[Tekstbewerkingen](/php/tekstbewerkingen)

[Loops](/php/loops)

[Formulieren](/php/formulieren)

[Sessions](/php/sessions)

[Functions](/php/functions)

[Opdracht Pokerio](/php/opdracht-pokerio)

[Opdracht Casino](/php/opdracht-casino)

[Proeftoetsen](/php/proeftoetsen)

[Toets](/php/toets)

[Hertoets](/php/hertoets)

# Starten met PHP

## Toets

### Oma's cake

Om 12 plakken van oma's favoriete cake te bakken zijn de volgende ingrediënten nodig...

- 240 gram suiker
- 240 gram boter
- 240 gram meel
- 4 grote eieren

### de cake-generator

Maak een formulier dat er zo uit ziet....

Aantal plakken:

- Stel je kiest voor 6 plakken.
- Nadat op de knop is gedrukt zie je het volgende:

Je hebt gekozen voor 6 plakken van oma's cake. Je hebt de volgende ingrediënten nodig:

- 120 gram suiker
- 120 gram boter
- 120 gram meel
- 2 grote eieren

- Stel je kiest voor 3 plakken.
- Nadat op de knop is gedrukt zie je het volgende:

Je hebt gekozen voor 3 plakken van oma's cake. Je hebt de volgende ingrediënten nodig:

- 60 gram suiker
- 60 gram boter
- 60 gram meel
- 1 grote eieren

Stuur je code naar: jsiewers@deltion.nl

### Onderwerpen

- [Toets](#toets)
### Pagina's

[Introductie](/php/introductie)

[PHP code maken](/php/php-code-maken)

[PHP variabelen](/php/php-variabelen)

[Condities](/php/condities)

[Tekstbewerkingen](/php/tekstbewerkingen)

[Loops](/php/loops)

[Formulieren](/php/formulieren)

[Sessions](/php/sessions)

[Functions](/php/functions)

[Opdracht Pokerio](/php/opdracht-pokerio)

[Opdracht Casino](/php/opdracht-casino)

[Proeftoetsen](/php/proeftoetsen)

[Toets](/php/toets)

[Hertoets](/php/hertoets)

[Introductie](/php/introductie)

[PHP code maken](/php/php-code-maken)

[PHP variabelen](/php/php-variabelen)

[Condities](/php/condities)

[Tekstbewerkingen](/php/tekstbewerkingen)

[Loops](/php/loops)

[Formulieren](/php/formulieren)

[Sessions](/php/sessions)

[Functions](/php/functions)

[Opdracht Pokerio](/php/opdracht-pokerio)

[Opdracht Casino](/php/opdracht-casino)

[Proeftoetsen](/php/proeftoetsen)

[Toets](/php/toets)

[Hertoets](/php/hertoets)

# Starten met PHP

## Hertoets

### Slijterij

Slijterij van Dongen heeft bier in de aanbieding Als je 5 flessen bier bestelt krijg je 1 fles gratis!! Maak een formulier waar je kunt kiezen voor leffe, westmalle of korenwolf bier

- leffe kost 1.40 per fles
- westmalle kost 1.25 per fles
- korenwolf kost 1.35 per fles.

Leffe

Westmalle

Korenwolf

Aantal:

Geef weer hoeveel je moet betalen voor het aantal flessen dat je hebt gekozen.

Je hebt 5 flessen besteld van 1.25 per fles

Geef weer hoeveel je moet betalen

Je betaald € 6.25

Bonus:

Als je 6 flessen bier bestelt hoef je maar voor 5 flessen te betalen!!

### Onderwerpen

- [Hertoets](#hertoets)
### Pagina's

[FarOut Project](/projecten/farout-project)

[Introductie](/projecten/introductie)

[Projectmanagement](/projecten/projectmanagement)

[Documentatie](/projecten/documentatie)

[Userstories](/projecten/userstories)

[Klassediagram](/projecten/klassediagram)

[Activiteitendiagram](/projecten/activiteitendiagram)

[Planning poker](/projecten/planning-poker)

[Retrospective](/projecten/retrospective)

[Poor man's API](/projecten/poor-man's-api)

[Simple Laravel API](/projecten/simple-laravel-api)

[Swaggie](/projecten/swaggie)

[Serial downloader](/projecten/serial-downloader)

[FarOut Project](/projecten/farout-project)

[Introductie](/projecten/introductie)

[Projectmanagement](/projecten/projectmanagement)

[Documentatie](/projecten/documentatie)

[Userstories](/projecten/userstories)

[Klassediagram](/projecten/klassediagram)

[Activiteitendiagram](/projecten/activiteitendiagram)

[Planning poker](/projecten/planning-poker)

[Retrospective](/projecten/retrospective)

[Poor man's API](/projecten/poor-man's-api)

[Simple Laravel API](/projecten/simple-laravel-api)

[Swaggie](/projecten/swaggie)

[Serial downloader](/projecten/serial-downloader)

# Projecten

## Introductie

- [Oefenproject (reisbureau)](https://edutorial.nl/projecten/farout-project/)
- Authentiek project (= echt project vanuit de praktijk)
- [Presentatie projecten](https://static.edutorial.nl/presentaties/index.php?tpl=deltion&md=601_projecten/FarOut_startproject.md#1)
- Serial downloader

### Onderwerpen

- [Introductie](#introductie)
### Pagina's

[FarOut Project](/projecten/farout-project)

[Introductie](/projecten/introductie)

[Projectmanagement](/projecten/projectmanagement)

[Documentatie](/projecten/documentatie)

[Userstories](/projecten/userstories)

[Klassediagram](/projecten/klassediagram)

[Activiteitendiagram](/projecten/activiteitendiagram)

[Planning poker](/projecten/planning-poker)

[Retrospective](/projecten/retrospective)

[Poor man's API](/projecten/poor-man's-api)

[Simple Laravel API](/projecten/simple-laravel-api)

[Swaggie](/projecten/swaggie)

[Serial downloader](/projecten/serial-downloader)

[FarOut Project](/projecten/farout-project)

[Introductie](/projecten/introductie)

[Projectmanagement](/projecten/projectmanagement)

[Documentatie](/projecten/documentatie)

[Userstories](/projecten/userstories)

[Klassediagram](/projecten/klassediagram)

[Activiteitendiagram](/projecten/activiteitendiagram)

[Planning poker](/projecten/planning-poker)

[Retrospective](/projecten/retrospective)

[Poor man's API](/projecten/poor-man's-api)

[Simple Laravel API](/projecten/simple-laravel-api)

[Swaggie](/projecten/swaggie)

[Serial downloader](/projecten/serial-downloader)

# Projecten

## Documentatie

### Criteria

- Indeling - Welke pagina's zijn er en waar plaats je de informatie
- Taal - Schrijf in een stijl die past bij de informatie en de doelgroep.
- Vormgeving - Zorg voor een passende layout, lettertype en bestandsformaat
- Inhoud - Pas de informatie aan op basis van onderwerp en doelgroep.

### Indeling

- Titelpagina
    - Jouw gegevens (naam, klas, studentnummer)
    - Titel van het document en de naam van het project of de opdracht
    - De titelpagina heeft geen paginanummer
    - Toon eventueel een logo van het bedrijf waar je voor werkt
- Inhoudsopgave
    - Bij grotere verslagen (meer dan 4 A4'tjes tekst) komt na de titelpagina een inhoudsopgave. De inhoudsopgave bestaat uit de relevante onderdelen in je document en op welke pagina die te vinden zijn.
    - Doot stijlen te gebruiken in je tekstverwerker kun je er voor zorgen dat je inhoudsopgave automatisch wordt gegenereerd.
    - De inhoudsopgave heeft geen paginanummer
- Overige pagina's
    - Maak een voettekst met daarin de titel van het document
    - De bewerkingsdatum
    - Toon een paginanummer
    - Toon het totaal aantal pagina's van het document. (zo weet je of je document compleet is als je hebt geprint!)
- Inleiding
    - Waar gaat dit document over, wat is het onderwerp
    - Voor wie is het bestemd (doelgroep)
- Kern
    - Verschillende hoofdstukken met tekst afhankelijk van de aard van het document en het onderwerp
- Slot of samenvatting
    - Bij langere verslagen of ontwerpen kan een samenvatting een goede toevoeging zijn.
- Bronvermelding
    - Hoe kom je aan de informatie die je hebt gebruikt in je verslag. Gebruik hiervoor de [arpa-richtlijnen](#apa-richtlijnen)
- Bijlage(n)
    - Voeg bijlagen toe zoals schema's of illustraties of documenten die een ander formaat hebben.
    - Als er meer dan 1 bijlage is, krijgen de bijlagen een apart volgnummer.

### Taal

- Zorg ervoor dat je document gemaakt is voor de doelgroep of persoon voor wie het bestemd is.
- Zorg ervoor dat de toon in je document past bij de informatie die je verstrekt.
    - zakelijk
    - feestelijk
- Gebruik goed nederlands
    - Laat je tekstverwerker je checken of er geen fouten zijn (bijv. met copilot)
    - Gebruik een LLM om je tekst te controleren (bijv. chatGPT)

### Vormgeving

- Kies voor een passend lettertype
    - Zorg ervoor dat je 1 hooguit 2 verschillende lettertypen toepast.
    - Denk aan kleurgebruik, zorg er voor dat teksten goed leesbaar zijn.
    - Tekstgrootte: platte tekst niet groter dan 12 of kleiner dan 10.
- Maak gebruik van stijlen
    - Definieer in ieder geval stijlen voor kop 1, 2 en 3 en platte tekst, zodat je automatisch een inhoudsopgave kunt genereren.
- Bewerk je document in je favoriete tekstverwerker, maar verstuur je document in pdf-formaat.
    - PDF zorgt er voor dat alle gebruikte lettertypen goed worden weergegeven op alle computers en devices
    - PDF is hetzelfde als naar een printer printen, maar dan naar een document.
    - What you see is *echt* what you get!
- Geef je document een logische naam en versienummer.

### Inhoud

- Plan van te voren hoe je de informatie in gaat delen
    - Bepaal welke informatie je gaat verwerken
    - Bepaal welke kopjes je gaat gebruiken

## APA richtlijnen

- Als je informatie uit een boek, website of artikel gebruikt, moet je vertellen waar je die informatie vandaan hebt.
- Dat doe je op twee manieren:
    1. In de tekst zelf (korte verwijzing)
    2. Aan het einde van je verslag in een lijst (volledige bronvermelding)

### In de tekst (korte verwijzing)

Je zet tussen haakjes de achternaam van de schrijver + het jaartal van publicatie. Voorbeeld 1: Een tekst in je eigen woorden (parafraseren)

- Kunstmatige intelligentie verandert de manier waarop mensen werken (Jansen, 2022).
- Jansen (2022) zegt dat kunstmatige intelligentie de manier waarop mensen werken verandert.

Voorbeeld 2: Een letterlijke zin (citaat)

Als je een zin precies overneemt, moet je ook het **paginanummer** erbij zetten.

- "AI zal in de toekomst steeds meer taken van mensen overnemen" (Jansen, 2022, p. 34).
- Jansen (2022) zegt: "AI zal in de toekomst steeds meer taken van mensen overnemen" (p. 34).

### Aan het einde: de bronnenlijst (volledige bronvermelding)

- Aan het einde van je verslag maak je een lijst met alle bronnen die je hebt gebruikt.
    - Dit heet de referentielijst.
    - De lijst moet alfabetisch zijn (op achternaam van de auteur).

Hier zijn een paar voorbeelden voor verschillende soorten bronnen:

**Een boek**

- Achternaam, Voorletter(s). (Jaar). *Titel van het boek* . Uitgever.
- bijvoorbeeld: Jansen, P. (2022). *De toekomst van AI* . Boom Uitgevers.

**Een artikel in een tijdschrift**

- Achternaam, Voorletter(s). (Jaar). Titel van het artikel. *Naam van het tijdschrift, volume* (nummer), pagina's. https://doi.org/xxxxx
- bijvoorbeeld: De Vries, L. (2021). AI in het onderwijs. *Onderwijsblad, 15* (2), 45-56.

**Een website**

- Achternaam, Voorletter(s). (Datum). Titel van het artikel of de pagina. *Naam van de website* . URL
- bijvoorbeeld: Peters, M. (2023, 10 januari). Hoe AI onze banen beïnvloedt. *NU.nl* . https://www.nu.nl/ai-banen

**Geen auteur? Gebruik dan de naam van de organisatie**

- NOS. (2023, 15 maart). AI en de toekomst van werk. *NOS* . https://www.nos.nl/ai-werk

### Onderwerpen

- [Documentatie](#documentatie)
- [APA richtlijnen](#apa-richtlijnen)
### Pagina's

[FarOut Project](/projecten/farout-project)

[Introductie](/projecten/introductie)

[Projectmanagement](/projecten/projectmanagement)

[Documentatie](/projecten/documentatie)

[Userstories](/projecten/userstories)

[Klassediagram](/projecten/klassediagram)

[Activiteitendiagram](/projecten/activiteitendiagram)

[Planning poker](/projecten/planning-poker)

[Retrospective](/projecten/retrospective)

[Poor man's API](/projecten/poor-man's-api)

[Simple Laravel API](/projecten/simple-laravel-api)

[Swaggie](/projecten/swaggie)

[Serial downloader](/projecten/serial-downloader)

[FarOut Project](/projecten/farout-project)

[Introductie](/projecten/introductie)

[Projectmanagement](/projecten/projectmanagement)

[Documentatie](/projecten/documentatie)

[Userstories](/projecten/userstories)

[Klassediagram](/projecten/klassediagram)

[Activiteitendiagram](/projecten/activiteitendiagram)

[Planning poker](/projecten/planning-poker)

[Retrospective](/projecten/retrospective)

[Poor man's API](/projecten/poor-man's-api)

[Simple Laravel API](/projecten/simple-laravel-api)

[Swaggie](/projecten/swaggie)

[Serial downloader](/projecten/serial-downloader)

# Projecten

## Projectmanagement

## Problemen bij projectmanagement

projectmanagement

<!-- image -->

## Waterval methode

waterval methode

<!-- image -->

## Scrum

scrumplanning

<!-- image -->

## Scrumboard

scrumboard

<!-- image -->

### Onderwerpen

- [Projectmanagement](#projectmanagement)
- [Problemen bij projectmanagement](#problemen-bij-projectmanagement)
- [Waterval methode](#waterval-methode)
- [Scrum](#scrum)
- [Scrumboard](#scrumboard)
### Pagina's

[FarOut Project](/projecten/farout-project)

[Introductie](/projecten/introductie)

[Projectmanagement](/projecten/projectmanagement)

[Documentatie](/projecten/documentatie)

[Userstories](/projecten/userstories)

[Klassediagram](/projecten/klassediagram)

[Activiteitendiagram](/projecten/activiteitendiagram)

[Planning poker](/projecten/planning-poker)

[Retrospective](/projecten/retrospective)

[Poor man's API](/projecten/poor-man's-api)

[Simple Laravel API](/projecten/simple-laravel-api)

[Swaggie](/projecten/swaggie)

[Serial downloader](/projecten/serial-downloader)

[FarOut Project](/projecten/farout-project)

[Introductie](/projecten/introductie)

[Projectmanagement](/projecten/projectmanagement)

[Documentatie](/projecten/documentatie)

[Userstories](/projecten/userstories)

[Klassediagram](/projecten/klassediagram)

[Activiteitendiagram](/projecten/activiteitendiagram)

[Planning poker](/projecten/planning-poker)

[Retrospective](/projecten/retrospective)

[Poor man's API](/projecten/poor-man's-api)

[Simple Laravel API](/projecten/simple-laravel-api)

[Swaggie](/projecten/swaggie)

[Serial downloader](/projecten/serial-downloader)

# Projecten

## Poor man's API

## SQL Data

In onderstaand voorbeeld wordt gebruik gemaakt van een MySQL database. Het script kun je gebruiken om een enkele tabel met gebruikers aan te maken. Het doel is om de gebruikers te delen via een API. Maak in een MySQL client een database aan en gebruik het [script](https://static.edutorial.nl/projecten/customers.sql) om de een tabel met klanten te genereren.

In de MySQL client (terminal):

```
mysql > create database poormansapi ; mysql > use poormansapi ; mysql > source C:\customers . sql ; mysql > select * from customers ;
+ ----+------------+-------------+------------------------------+------------------------------+-------------+-------------+--------------+----------------+---------------------+------------+
| id | first_name | last_name | email | address | postal_code | city | country_code | phone | created_at | updated_at |
+ ----+------------+-------------+------------------------------+------------------------------+-------------+-------------+--------------+----------------+---------------------+------------+
| 1 | Leon | Lauritsen | fjeremiassen @live.dk | Borch Have 30 | 9428 | Jerup | da_DK | + 385415834585 | 2022 - 08 - 31 12 : 29 : 23 | NULL |
| 2 | Kim | Voss | merete . borup @hotmail.com | Klarskov Boulevard 4 , 6. mf . | 6873 | Låsby | da_DK | + 37487824395 | 2022 - 08 - 31 12 : 29 : 23 | NULL |
| 3 | Elisabeth | Jeremiassen | johansson . ejgil @hotmail.dk | Koch Gade 7 , 6. sal . | 2263 | Bredebro | da_DK | + 3780273439214 | 2022 - 08 - 31 12 : 29 : 23 | NULL |
| 4 | Jon | Svenningsen | jakob . meldgaard @hotmail.com | Vestergaardgade 4 Q , st . mf . | 2492 | Regstrup | da_DK | + 351358191177 | 2022 - 08 - 31 12 : 29 : 23 | NULL |
+ ----+------------+-------------+------------------------------+------------------------------+-------------+-------------+--------------+----------------+---------------------+------------+
```

## REST API

Om de klanten vanuit de database te exporteren via JSON kun je PHP gebruiken. In onderstaand voorbeeld is er vanuit gegaan dat je de database kunt benaderen met de gebruiker 'root' en password 'root'.

```
<?php
try { $user = 'root' ; $pass = 'root' ; $dbh = new PDO ( 'mysql:host=localhost;dbname=poormansapi' , $user , $pass ) ;
} catch ( PDOException $e ) { print "Error!: " . $e -> getMessage ( ) . "<br/>" ; die ( ) ;
}
function showCustomers ( $dbh ) { $sql = 'SELECT * FROM customers' ; $stmt = $dbh -> prepare ( $sql ) ; $stmt -> execute ( ) ; $result = $stmt -> fetchAll ( PDO :: FETCH_ASSOC ) ; return json_encode ( $result ) ;
}
echo showCustomers ( $dbh ) ;
?>
```

Bewaar de code als `api.php` .

Er wordt geprobeerd om een databaseconnectie op te zetten met PDO. Let op dat de naam van de database, de username en het password kloppen met je eigen gegevens. Als de connectie niet lukt krijg je een error! (Heb je de database-server wel aangezet?).

Als de connectie wel lukt dan wordt het PDO-object geïnstantieerd en wordt het toegekend aan de variabele

`$dbh` .

Om

`$dbh` binnen de functie `showCustomers($dbh)` te kunnen gebruiken wordt hij als argument aan de functie meegegeven.

In de functie

`showCustomers` wordt een select-query opgebouwd en uitgevoerd. Met `fetchAll()` worden alle rijen als een array opgehaald uit de database. `PDO::FETCH_ASSOC` zorgt ervoor dat de data als een associatieve array wordt opgehaald zodat de waarden uit de database worden gekoppeld aan de veldnamen waar ze bij horen [veldnaam =&gt; waarde] zoals `['first_name' => 'Jan']` .

De associatieve array wordt vervolgens omgezet naar json met de json\_encode methode. De functie wordt aangeroepen en het resultaat wordt weergegeven met

`echo showCustomers($dbh)` .

Dit is wat je in je browser krijgt te zien als je de pagina aanroept:

```
[ { "id" : "1" , "first_name" : "Leon" , "last_name" : "Lauritsen" , "email" : "fjeremiassen@live.dk" , "address" : "Borch Have 30" , "postal_code" : "9428" , "city" : "Jerup" , "country_code" : "da_DK" , "phone" : "+385415834585" , "created_at" : "2022-08-31 12:29:23" , "updated_at" : null } , { "id" : "2" , "first_name" : "Kim" , "last_name" : "Voss" , "email" : "merete.borup@hotmail.com" , "address" : "Klarskov Boulevard 4, 6. mf." , "postal_code" : "6873" , "city" : "Låsby" , "country_code" : "da_DK" , "phone" : "+37487824395" , "created_at" : "2022-08-31 12:29:23" , "updated_at" : null } , { "id" : "3" , "first_name" : "Elisabeth" , "last_name" : "Jeremiassen" , "email" : "johansson.ejgil@hotmail.dk" , "address" : "Koch Gade 7, 6. sal." , "postal_code" : "2263" , "city" : "Bredebro" , "country_code" : "da_DK" , "phone" : "+3780273439214" , "created_at" : "2022-08-31 12:29:23" , "updated_at" : null } , { "id" : "4" , "first_name" : "Jon" , "last_name" : "Svenningsen" , "email" : "jakob.meldgaard@hotmail.com" , "address" : "Vestergaardgade 4Q, st. mf." , "postal_code" : "2492" , "city" : "Regstrup" , "country_code" : "da_DK" , "phone" : "+351358191177" , "created_at" : "2022-08-31 12:29:23" , "updated_at" : null }
]
```

## Frontend

Je hebt nu een werkende API backend gemaakt. De API kan nu gebruikt worden met een frontend applicatie. Hieronder zie je de stappen hoe je dat kunt doen. In dit geval wordt er gebruik gemaakt van pure javascript! Dat noemen ze ook wel 'vanilla javascript'. Er wordt geen Vue, React of ander javascript-framework gebruikt.

Het begint allemaal met een standaard html5-pagina....

```
<! DOCTYPE html >
< html lang = " en " >
< head > < meta charset = " UTF-8 " > < title > Poormans API </ title > < script > </ script > < style > #customers div { background-color : yellow ; } </ style >
</ head >
< body >
< div id = " customers " > </ div >
</ body >
</ html >
```

Bewaar de pagina als `index.html` .

Wat opvalt is . Hier worden straks de gegevens van de klanten weergegeven.

Om de gegevens op te halen is een beetje javascript nodig. Hieronder zie je welke code tussen -tags komt te staan.

Om data op te halen vanaf een url of een bestand gebruik je de methode

`fetch` . In Vue heb je misschien met axios gewerkt. Axios maakt intern ook gebruik van dezelfde `fetch` -methode:

```
fetch ( 'http://localhost/api.php' , { mode : 'cors' } ) . then ( function ( response ) { return response . json ( ) ; } ) . then ( function ( data ) { console . log ( 'Request successful' , data ) ; } ) . catch ( function ( error ) { console . log ( 'Request failed' , error ) } ) ;
```

Met fetch haal je een 'promise' op. Normaal gesproken werkt de javascript-code niet van boven naar beneden. Maar nu wil je eerst even wachten tot de data is opgehaald voordat het script verder gaat. Dit kan kan met een 'promise'!

Als alles goed gaat worden bij de eerste

`.then` de gegevens uit de response opgehaald met `response.json` .

Als dan nog alles goed gaat, worden de gegevens in de variabele

`data` doorgegeven aan de tweede `.then` .

Met console.log kun je de verstuurde gegevens in de console van je browser weergegeven.

Lukt het allemaal niet, dan wordt de derde

`.then` aangeroepen.

Als je webserver op poort 80 draait, kun je bovenstaande code uitvoeren door met `http://localhost/index.html` de html-pagina te openen in je browser. Kijk in de console van de developer-tools of de data wordt weergegeven...

```
Request successful 
0: {id: '1', first_name: 'Leon', last_name: 'Lauritsen', email....
1: {id: '2', first_name: 'Kim', last_name: 'Voss', email: '
etc.
```

## Browser

Om de data niet in de console, maar in de html-pagina weer te geven moeten de javascript-objecten omgezet worden in html-elementen. Over het algemeen zijn frameworks als Vue en React hier heel handig in, maar je kunt het ook met 'vanilla javascript' doen.

Eerst wordt de tweede `.then` aangepast van de fetch-promise.

```
. then ( function ( data ) { console . log ( 'Request successful' , data ) ; for ( i = 0 ; i < data . length ; i ++ ) { console . log ( data [ i ] ) ; //addElement (data[i]); } } )
```

De data is een array javascript-objecten die wordt doolopen met een for-loop.

Ieder javascript-object ( = customer) wordt meegegeven als argument in de functie

`addElement` .

Voeg onderstaande functie toe aan de `script` -tag:

```
function addElement ( el ) { // create a new div element const newDiv = document . createElement ( "div" ) ; const firstName = document . createTextNode ( el . first_name + " - " ) ; const lastName = document . createTextNode ( el . last_name ) ; // add the text nodes to the newly created div newDiv . appendChild ( firstName ) ; newDiv . appendChild ( lastName ) ; // add the newly created element and its content into the DOM const currentDiv = document . getElementById ( "customers" ) ; currentDiv . appendChild ( newDiv ) ; }
```

Met de gegevens van iedere klant (customer) wordt nu een nieuw `div` -element gemaakt.

Er worden twee regels tekst toegevoegd met de voor- en achternaam van iedere klant. Uiteindelijk worden de gegevens toegevoegd aan de

`div` met id 'customers', zoals die in het html-document al was gedefinieerd.

Dit is wat je in je browser te zien krijgt:

Leon - Lauritsen

Kim - Voss

Elisabeth - Jeremiassen

Jon - Svenningsen

Vilhelm - Brodersen

Proof of concept voltooid!!

### Onderwerpen

- [Poor man's API](#poor-man's-api)
- [SQL Data](#sql-data)
- [REST API](#rest-api)
- [Frontend](#frontend)
- [Browser](#browser)
### Pagina's

[FarOut Project](/projecten/farout-project)

[Introductie](/projecten/introductie)

[Projectmanagement](/projecten/projectmanagement)

[Documentatie](/projecten/documentatie)

[Userstories](/projecten/userstories)

[Klassediagram](/projecten/klassediagram)

[Activiteitendiagram](/projecten/activiteitendiagram)

[Planning poker](/projecten/planning-poker)

[Retrospective](/projecten/retrospective)

[Poor man's API](/projecten/poor-man's-api)

[Simple Laravel API](/projecten/simple-laravel-api)

[Swaggie](/projecten/swaggie)

[Serial downloader](/projecten/serial-downloader)

[FarOut Project](/projecten/farout-project)

[Introductie](/projecten/introductie)

[Projectmanagement](/projecten/projectmanagement)

[Documentatie](/projecten/documentatie)

[Userstories](/projecten/userstories)

[Klassediagram](/projecten/klassediagram)

[Activiteitendiagram](/projecten/activiteitendiagram)

[Planning poker](/projecten/planning-poker)

[Retrospective](/projecten/retrospective)

[Poor man's API](/projecten/poor-man's-api)

[Simple Laravel API](/projecten/simple-laravel-api)

[Swaggie](/projecten/swaggie)

[Serial downloader](/projecten/serial-downloader)

# Projecten

## Simple Laravel API

## Installatie met composer

```
composer create-project laravel/laravel simple-api
```

## MySQL Data

Maak een database aan: simple-api... In sql-client terminal:

```
mysql > create database simple - api ;
```

Pas het .env-bestand aan in laravel met de juiste gegevens voor de database:

```
DB_CONNECTION = mysql DB_HOST = 127.0 .0.1 DB_PORT = 3306
DB_DATABASE = simple_api DB_USERNAME = root DB_PASSWORD = root
```

- Maak de standaard laravel-tabellen aan voor users, passwords en tokens met php artisan.

```
php artisan migrate
```

- Voeg de [tabel customers](https://static.edutorial.nl/projecten/customers.sql) toe aan de simple\_api database

```
mysql > use simple_api ; mysql > source C:\customers . sql ;
```

## Routes definiëren

In de routes-folder kun je nu een route toevoegen aan api.php.

```
use Illuminate \ Support \ Facades \ DB ;
Route :: get ( '/customers' , function ( Request $request ) { return DB :: table ( 'customers' ) -> get ( ) -> toJson ( ) ;
} ) ;
```

In de browser ga je nu naar http://127.0.0.1/api/customers en voila je ziet een overzicht van alle customers.

### Onderwerpen

- [Simple Laravel API](#simple-laravel-api)
- [Installatie met composer](#installatie-met-composer)
- [MySQL Data](#mysql-data)
- [Routes definiëren](#routes-defini%C3%ABren)
### Pagina's

[FarOut Project](/projecten/farout-project)

[Introductie](/projecten/introductie)

[Projectmanagement](/projecten/projectmanagement)

[Documentatie](/projecten/documentatie)

[Userstories](/projecten/userstories)

[Klassediagram](/projecten/klassediagram)

[Activiteitendiagram](/projecten/activiteitendiagram)

[Planning poker](/projecten/planning-poker)

[Retrospective](/projecten/retrospective)

[Poor man's API](/projecten/poor-man's-api)

[Simple Laravel API](/projecten/simple-laravel-api)

[Swaggie](/projecten/swaggie)

[Serial downloader](/projecten/serial-downloader)

[FarOut Project](/projecten/farout-project)

[Introductie](/projecten/introductie)

[Projectmanagement](/projecten/projectmanagement)

[Documentatie](/projecten/documentatie)

[Userstories](/projecten/userstories)

[Klassediagram](/projecten/klassediagram)

[Activiteitendiagram](/projecten/activiteitendiagram)

[Planning poker](/projecten/planning-poker)

[Retrospective](/projecten/retrospective)

[Poor man's API](/projecten/poor-man's-api)

[Simple Laravel API](/projecten/simple-laravel-api)

[Swaggie](/projecten/swaggie)

[Serial downloader](/projecten/serial-downloader)

# Projecten

## FarOut Project

## Casus

Reisbureau FarOut laat door jullie een applicatie bouwen. In de applicatie kunnen de medewerkers van het reisbureau alle data rondom reizen beheren, daarnaast kunnen reizigers hun eigen reisgegevens boeken en inzien. Het reisbureau heeft al een complete database met gegevens, deze (mysql) database moeten jullie gebruiken als backend van de applicatie.

## Functionaliteit

Er is een overzicht van alle userstories die in de applicatie uitgewerkt moeten worden.

- Als bezoeker kan ik me registeren als klant
- Als klant wil ik een overzicht kunnen zien van al mijn bestellingen
- Als bezoeker wil ik een overzicht kunnen zien van alle landen waar reizen naartoe gaan.
- Als bezoeker wil ik kunnen zien welke reizen beschikbaar zijn naar een stad van mijn keuze.
- Als medewerker wil een overzicht van alle klanten weergeven. (= 'proof of concept').
- Als medewerker wil ik een klant kunnen selecteren en kunnen zien welke boekingen die klant heeft.
- Als medewerker wil ik een klant kunnen selecteren en kunnen zien hoeveel die klant nog moet betalen voor de boekingen die zijn gedaan.
- Als medewerker wil ik een klant kunnen selecteren en kunnen zien naar welke steden die klant al eerder is geweest.
- Als medewerker wil ik een stad kunnen selecteren en kunnen zien welke reizen er mogelijk zijn naar die stad.
- Als medewerker wil ik een land en stad kunnen selecteren en een datum op kunnen geven zodat ik kan zien welke reizen mogelijk zijn in een bepaalde periode naar een bepaalde stad.
- Als medewerker kan ik een klant opzoeken en voor die klant een reis boeken.
- Als medewerker kan ik een klant opzoeken en voor die klant een reis annuleren. (boeking verwijderen)
- Als medewerker kan ik nieuwe reizen toevoegen
- Als medewerker kan ik nieuwe klanten toevoegen
- Als medewerker kan ik een land selecteren en moet ik aangeven hoeveel dagen maximaal of minimaal een reis mag duren. De reizen die voldoen aan de criteria worden weergegeven.
- Als medewerker wil ik een top 10 kunnen weergeven van de meest geboekte reizen.
- Als medewerker wil ik een overzicht kunnen genereren van alle landen gesorteerd op het aantal keer dat ze zijn geboekt.

## Techniek

De applicatie bestaat uit een front- en een backend. Het front-end gedeelte wordt gemaakt in javascript (vue, react, vanilla javascript, bootstrap etc.) De backend is een api die op een server draait. Deze kan worden gemaakt in bijv. php, python, java, node.js. De backend applicatie werkt samen met een database-server (mysql)

reisbureau api

<!-- image -->

## Samenwerken

Je werkt samen in groepjes van 4 personen (of minder als dat zo uitkomt).

- 2 developers houden zich bezig met het front-end gedeelte
- 2 developers houden zich bezig met de backend.

Bepaal samen welke programmeertalen of frameworks jullie gaan gebruiken

## Planning

- Week 1 (6 - 9 september) - Voorbereiding
    - uitleg casus
    - groepen samenstellen
    - inrichten ontwikkelomgeving
    - scrumboard met taakverdeling en userstories (1e sprint)
    - gerealiseerd 'proof of concept'
- Week 2 (12 - 16 september) - 1e sprint
    - wireframes maken
    - realiseren userstories 1e sprint
    - oplevering / presentatie product
    - retrospective schrijven
- Week 3 - (19 - 23 september) - 2e sprint
    - bepalen taakverdeling en userstories 2e sprint
    - wireframes maken
    - realiseren userstories 2e sprint
    - opleveren product
    - retrospective schrijven
- Week 4 (26 - 30 september ) - presentaties
    - presentatie eindproducten

## Materialen en links

- [Edutorial.nl -&gt; projecten](https://www.edutorial.nl/projecten/farout/)
- Downloads
    - [JSON voorbeeld customer-reservations](https://static.edutorial.nl/projecten/customer_reservations.json)
    - [JSON voorbeeld alle reservations](https://static.edutorial.nl/projecten/reservations.json)
    - [ERD reisbureau database](https://static.edutorial.nl/projecten/reisbureau-erd.png)
    - [SQL data reisbureau](https://static.edutorial.nl/projecten/reisbureau_001.sql)

### Onderwerpen

- [FarOut Project](#farout-project)
- [Casus](#casus)
- [Functionaliteit](#functionaliteit)
- [Techniek](#techniek)
- [Samenwerken](#samenwerken)
- [Planning](#planning)
- [Materialen en links](#materialen-en-links)
### Pagina's

[FarOut Project](/projecten/farout-project)

[Introductie](/projecten/introductie)

[Projectmanagement](/projecten/projectmanagement)

[Documentatie](/projecten/documentatie)

[Userstories](/projecten/userstories)

[Klassediagram](/projecten/klassediagram)

[Activiteitendiagram](/projecten/activiteitendiagram)

[Planning poker](/projecten/planning-poker)

[Retrospective](/projecten/retrospective)

[Poor man's API](/projecten/poor-man's-api)

[Simple Laravel API](/projecten/simple-laravel-api)

[Swaggie](/projecten/swaggie)

[Serial downloader](/projecten/serial-downloader)

[FarOut Project](/projecten/farout-project)

[Introductie](/projecten/introductie)

[Projectmanagement](/projecten/projectmanagement)

[Documentatie](/projecten/documentatie)

[Userstories](/projecten/userstories)

[Klassediagram](/projecten/klassediagram)

[Activiteitendiagram](/projecten/activiteitendiagram)

[Planning poker](/projecten/planning-poker)

[Retrospective](/projecten/retrospective)

[Poor man's API](/projecten/poor-man's-api)

[Simple Laravel API](/projecten/simple-laravel-api)

[Swaggie](/projecten/swaggie)

[Serial downloader](/projecten/serial-downloader)

# Projecten

## Swaggie

- [Swaggie voorbeeldsite](https://static.edutorial.nl/projecten/swaggie)
- [Swaggie repository](https://github.com/DeltionICT/swaggie)

### Onderwerpen

- [Swaggie](#swaggie)
### Pagina's

[FarOut Project](/projecten/farout-project)

[Introductie](/projecten/introductie)

[Projectmanagement](/projecten/projectmanagement)

[Documentatie](/projecten/documentatie)

[Userstories](/projecten/userstories)

[Klassediagram](/projecten/klassediagram)

[Activiteitendiagram](/projecten/activiteitendiagram)

[Planning poker](/projecten/planning-poker)

[Retrospective](/projecten/retrospective)

[Poor man's API](/projecten/poor-man's-api)

[Simple Laravel API](/projecten/simple-laravel-api)

[Swaggie](/projecten/swaggie)

[Serial downloader](/projecten/serial-downloader)

[FarOut Project](/projecten/farout-project)

[Introductie](/projecten/introductie)

[Projectmanagement](/projecten/projectmanagement)

[Documentatie](/projecten/documentatie)

[Userstories](/projecten/userstories)

[Klassediagram](/projecten/klassediagram)

[Activiteitendiagram](/projecten/activiteitendiagram)

[Planning poker](/projecten/planning-poker)

[Retrospective](/projecten/retrospective)

[Poor man's API](/projecten/poor-man's-api)

[Simple Laravel API](/projecten/simple-laravel-api)

[Swaggie](/projecten/swaggie)

[Serial downloader](/projecten/serial-downloader)

# Projecten

## Serial downloader

## Aanleiding

Op school wordt er vaak gewerkt met licenties van leveranciers. Studenten krijgen een serienummer of sleutel waarmee ze software kunnen activeren.

Het uitdelen van deze sleutels is vaak een lastige en tijdrovende klus.

- Studenten kunnen maar 1 sleutel ontvangen en gebruiken
- Er moet worden bijghouden wie welke sleutel heeft gekregen, want het komt nogal eens voor dat studenten hun nummer of sleutel niet meer kunnen vinden.
- Het digitaal versturen (per mail) is tijdrovend en foutgevoelig.
- De administratie is tijdrovend en foutgevoelig.

## Resultaat

Er is behoefte aan een applicatie die het uitdelen van serienummers en sleutels vergemakkelijkt. Medewerkers kunnen in de applicatie makkelijk opzoeken welke student al een serienummer heeft ontvangen.

## Backlog

- Als gebruiker wil ik een serial nummer op kunnen vragen zodat ik de software die ik heb geïnstalleerd kan activeren.
- Als gebruiker wil ik instructies kunnen volgen zodat ik de procedure om software te activeren kan volgen.
- Als medewerker wil ik op basis van een excel-sheet studentgegevens en serienummers kunnen toevoegen aan de applicatie.

## Eisen

- De software moet veilig zijn
- Er wordt zorgvuldig omgegaan met gegevens van gebruikers, alleen de gegevens die nodig zijn voor de beveiliging van de applicatie worden in het systeem opgeslagen.
    - Een gebruiker geeft een id-nummer, zijn/haar geboortedatum en een huisnummer
    - Gegevens in de database zijn encrypted, zodat gegevens niet teruggeleid kunnen worden naar een specifieke persoon
    - De installatieprocedure en serial-gegevens worden naar het email-adres van de gebruiker gestuurd.

## Activity diagram

Activity diagram serial number app

<!-- image -->

## Software

Het systeem wordt gebouwd op basis van een REST API.

- Frontend
    - HTML/CSS en (vanilla) javascript om met de api te communiceren
- Backend
    - De API zelf wordt gebouwd in PHP
    - Er wordt gebruik gemaakt van het Laravel framework

### Onderwerpen

- [Serial downloader](#serial-downloader)
- [Aanleiding](#aanleiding)
- [Resultaat](#resultaat)
- [Backlog](#backlog)
- [Eisen](#eisen)
- [Activity diagram](#activity-diagram)
- [Software](#software)
### Pagina's

[Introductie](/blog/introductie)

[Jan-Dec 2024](/blog/jan-dec-2024)

[Jan-Dec 2023](/blog/jan-dec-2023)

[Introductie](/blog/introductie)

[Jan-Dec 2024](/blog/jan-dec-2024)

[Jan-Dec 2023](/blog/jan-dec-2023)

# Blog

### Onderwerpen
### Pagina's

[Introductie](/examen/introductie)

[Examen 25187](/examen/examen-25187)

[Examen 25604](/examen/examen-25604)

[Casus briefing](/examen/casus-briefing)

[Examen 25998](/examen/examen-25998)

[Loopbaanbegeleiding](/examen/loopbaanbegeleiding)

[Introductie](/examen/introductie)

[Examen 25187](/examen/examen-25187)

[Examen 25604](/examen/examen-25604)

[Casus briefing](/examen/casus-briefing)

[Examen 25998](/examen/examen-25998)

[Loopbaanbegeleiding](/examen/loopbaanbegeleiding)

# Examenvoorbereiding

## Examen 25604 Software Developer

## Ontwerp

- Projectomschrijving
    - Wat is de huidig situatie
    - Wat is het doel van de applicatie
    - Wat is het eindresultaat
- Product backlog
    - Alle userstories
        - Alle taken die horen bij een userstory
- Technieken
    - Welk framework/programmeertaal
    - Welke gegevensopslag of database
    - Welk platform of besturingssysteem
- Wireframes
    - Schets van alle schermen
    - Sitemap of navigatie-diagram
    - Clickle wireframe

## Testplan

- Invullen door developer
- Userstory
    - Scenario
    - Acties
    - Verwachte resultaten
- Invullen door tester
    - Werkelijke resultaat
    - Aanpassingen
    - Uitvoering
        - Prioriteit
        - Wie gaat het uitvoeren

## Verbetervoorstel

- Verbetervoorstel voor je eigen user stories
    - Na realiseren van het product
    - Niet meer verwerken in het product
        - Bedenk verbetervoorstellen voor jouw userstories
        - Wat heb je goed gemaakt
        - Wat kon nog beter
- Verbetervoorstel van de klant
    - Verwerk de informatie die je gekregen hebt tijdens de sprint-review
- Verbetervoorstel voor het proces
    - Beschrijf hier over de samenwerking
    - Wat heb je goed aangepakt
    - Wat kan volgende keer nog beter

## Retrospective

- Groepsopdracht: Met de projectgroep reflecteer je op het proces
- Beschrijf de reflectie met behulp van de KALM-methode
    - Keep: wat deden jullie goed en moet worden behouden?
    - Add: wat zijn nieuwe ideeën waarmee je jullie project kunt verbeteren?
    - Less: wat wordt nu gedaan, maar draagt niks (positiefs) bij aan de uitkomst van jullie project?
    - More: Wat wordt momenteel te weinig gedaan? Als je hier meer van doet, wordt de uitkomst van jullie project beter.

## Voor aanvang van het examen

- Kandidaatset
    - Beschrijving van de context
        - Uitleg type applicatie
        - Projectteam
        - Betrokkenen
- Beoordelingsformulieren
    - Score per werkproces
    - Cesuur
        - Het examen bestaat uit Kerntaken
        - Een kerntaak bestaat uit werkprocessen
        - Om een voldoende te halen voor het examen moet aan de volgende criteria zijn voldaan:
            - Alle kerntaken moeten voldoende zijn
            - Een kerntaak is voldoende als aan de volgende criteria is voldaan:
                - Gemiddeld moeten alle werkprocessen voldoende zijn
                - Er mag maximaal 1 werkproces met een onvoldoende zijn
                - Er mag op een werkproces niet lager worden gescoord dan een 4
                - Voor alle cruciale criteria is minimaal 1 punt gescoord

## Dag 1

- Briefing en ontwerp
- Briefing
    - Met alle examenkandidaten in 1 grote ruimte
    - Uitleg over de casus door de opdrachtgever (docent)
    - Mogelijkheid om vragen te stellen
        - TIP: Gebruik hiervoor kopjes uit het sjabloon ontwerp
- Het ontwerp
    - Dit doe je alleen op je eigen laptop
    - Er is geen internet toegestaan
        - Zorg ervoor dat alle benodigde software op je eigen laptop is geïnstalleerd
            - Microsoft Office (of soortgelijk)
            - Ontwerpsoftware (balsamiq)
- Je maakt een ontwerp op basis van de opdracht/briefing
    - Je hoeft tijdens het ontwerp nog geen rekening te houden met de realisatie

## Dag 2

- Groepsindeling
    - Je wordt ingedeeld in een groep met 3 andere studenten
    - Als je van te voren hebt aangegeven met welke programmeertaal of framework je wilt werken, dan wordt daar rekening mee gehouden als dat kan. (geen garantie!)
    - Nu mag je wel internet gebruiken!
- Inrichten DevOps-omgeving
    - Bepaal met je groepsleden wie welke userstories en taken gaat uitwerken.
        - Maak hiervoor gebruik van de ontwerpen die jullie eerder hebben gemaakt.
    - Meestal is 1 van de groepsleden verantwoordelijk voor het inrichten van de DevOps omgeving.
    - Bepaal een strategie om met Git en Github te werken.
    - Bepaal wie het front- of backend gedeelte van de applicatie gaat bouwen
    - Neem de tijd voor een goede taakverdeling en het inrichten van devops.
- Start met het werken aan de 1e sprint

## Dag 3 - 5

- Werken aan het eindprodukt

## Dag 6

- Schrijven testplan
    - Testen van elkaars produkt met de testplannen die je hebt geschreven
- Schrijven verbeterplan
    - Schrijf verbetervoorstel op basis van hetgeen je hebt gemaakt.
    - Code wordt niet meer aangepast
- Code freeze

## Dag 7

- Sprintreviews
    - Presenteer het groepsproduct aan de opdrachtgever
    - Noteer feedback van opdrachtgever
- Verwerk de opmerkingen tijdens de presentaties in je verbetervoorstel
- Schrijf de retrospective met je groep. (groepsdocument)

## Dag 8

- Code reviews
- Individuele beoordeling van het gedeelte dat jij hebt gemaakt produkt
- Beoordeling van jouw aanpak in het proces
- Soms krijg je direct na deze beoordeling te horen of je resultaten onvoldoende, voldoende of goed zijn. Dit is een voorlopige beoordeling. Als alle resultaten zijn vastgesteld krijg je het officiële resultaat binnen 10 werkdagen.

## FAQ

- Mag ik op mijn eigen laptop werken?
    - Ja, dat is zelfs de bedoeling
- Mag er gepraat worden tijdens het examen?
    - Ja, het is de bedoeling dat je zo goed mogelijk samen werkt aan een product
- Mag ik code van internet kopiëren?
    - Ja, dat mag, maar je moet code die je toepast wel kunnen uitleggen tijdens de code-review.
- Ik moet wachten op een groepsgenoot, wat moet ik doen?
    - Wachten is nooit een goed idee. Probeer een testomgeving te maken waarbij je niet afhankelijk bent van groepsgenoten. Als frontender kun je gebruik maken van een test-json file als er nog geen api beschikbaar is. Als backender kun je zelf een eenvoudig html frontend maken om je code te testen. etc.
- Meer vragen?...mail [jsiewers@deltion.nl](mailto:jsiewers@deltion.nl)

## Links

- [Examenrooster jan 2025 (onder voorbehoud)](https://static.edutorial.nl/examen/examenrooster-jan-2025.xlsx)
- [Balsamiq](https://balsamiq.com/wireframes/desktop/)
- [Balsamiq License](https://static.edutorial.nl/examen/license_balsamiq.txt)
- [Beoordelingsformulieren B1-K1](https://static.edutorial.nl/examen/Beoordelingsformulier-SD_SD20_B1-K1.xlsm)
- [Beoordelingsformulieren B1-K2](https://static.edutorial.nl/examen/Beoordelingsformulier-SD_SD20_B1-K2.xlsm)
- [Azure Devops](https://dev.azure.com.mcas.ms/)
- [S-BB Kwalificatiedossier Software Developer](https://kwalificatie-mijn.s-bb.nl/kwalificatie/software-developer/cmVzdWx0YWF0VHlwZT01O2Rvc3NpZXJJZD01MTI5O2t3YWxpZmljYXRpZUlkPTEzMjEzNzk=)
- [Sjabloon-documenten](https://static.edutorial.nl/examen/sjablonen.zip)

### Onderwerpen

- [Examen 25604 Software Developer](#examen-25604-software-developer)
- [Ontwerp](#ontwerp)
- [Testplan](#testplan)
- [Verbetervoorstel](#verbetervoorstel)
- [Retrospective](#retrospective)
- [Voor aanvang van het examen](#voor-aanvang-van-het-examen)
- [Dag 1](#dag-1)
- [Dag 2](#dag-2)
- [Dag 3 - 5](#dag-3---5)
- [Dag 6](#dag-6)
- [Dag 7](#dag-7)
- [Dag 8](#dag-8)
- [FAQ](#faq)
- [Links](#links)
### Pagina's

[Introductie](/laravel/introductie)

[Monolithische applicaties](/laravel/monolithische-applicaties)

[Installatie](/laravel/installatie)

[Request lifecycle](/laravel/request-lifecycle)

[Views](/laravel/views)

[Models en Controllers](/laravel/models-en-controllers)

[Authenticatie](/laravel/authenticatie)

[Migrations](/laravel/migrations)

[Formulier](/laravel/formulier)

[Introductie](/laravel/introductie)

[Monolithische applicaties](/laravel/monolithische-applicaties)

[Installatie](/laravel/installatie)

[Request lifecycle](/laravel/request-lifecycle)

[Views](/laravel/views)

[Models en Controllers](/laravel/models-en-controllers)

[Authenticatie](/laravel/authenticatie)

[Migrations](/laravel/migrations)

[Formulier](/laravel/formulier)

# Laravel

## Introductie

### Voor wie is deze cursus bestemd?

- Je hebt al ervaring met HTML, CSS, PHP en Object georiënteerd programmeren.
- Je hebt al ervaring met SQL en het ontwerpen van databases
- Je wilt meer leren van het programmeren in PHP in combinatie met Laravel, zodat je goed voorbereid bent op een eventuele stage of baan op het gebied van webdevelopment.

### Voor wie is deze cursus niet bestemd?

- Je bent niet zo geïnteresseerd in webdevelopment, maar misschien wel andere programeer-toepassingen
- Je wilt je uitsluitend toeleggen op frontend programmeren (HTML, CSS en javascript)

### Ontwikkelomgeving

Bij deze cursus heb je een ontwikkelomgeving geïnstalleerd. Deze bestaat in ieder geval uit een geschikte IDE (integrated development environment):

- Visual Studio Code of PHP Storm of vergelijkbaar

Je hebt de volgende servers/software lokaal geïnstalleerd (bijv. met XAMPP):

- Apache webserver
- PHP module
- MySQL
- MySQL Workbench

### Onderwerpen

- [Introductie](#introductie)
### Pagina's

[Introductie](/laravel/introductie)

[Monolithische applicaties](/laravel/monolithische-applicaties)

[Installatie](/laravel/installatie)

[Request lifecycle](/laravel/request-lifecycle)

[Views](/laravel/views)

[Models en Controllers](/laravel/models-en-controllers)

[Authenticatie](/laravel/authenticatie)

[Migrations](/laravel/migrations)

[Formulier](/laravel/formulier)

[Introductie](/laravel/introductie)

[Monolithische applicaties](/laravel/monolithische-applicaties)

[Installatie](/laravel/installatie)

[Request lifecycle](/laravel/request-lifecycle)

[Views](/laravel/views)

[Models en Controllers](/laravel/models-en-controllers)

[Authenticatie](/laravel/authenticatie)

[Migrations](/laravel/migrations)

[Formulier](/laravel/formulier)

# Laravel

## Monolithische applicaties

## Waar gaat deze cursus over?

Je kunt het Laravel framework op verschillende manieren inzetten om een webapplicatie te bouwen. In deze cursus volg je de aanpak voor een monolithische applicatie.

## Wat is een monolithische applicatie?

Monolithische applicaties, zijn applicaties waarbij alle componenten in één enkele eenheid zijn gebouwd, ze hebben hun eigen set voor- en nadelen. Dus zowel de front-end als de back-end maken onderdeel van een en dezelfde applicatie.

**Voordelen:**

- **Eenvoudige ontwikkeling, testen en implementatie:** Omdat alles in één codebase zit, zijn de beginfases van ontwikkeling en implementatie vaak eenvoudiger met monolithische applicaties.
- **Horizontale schaalbaarheid:** Hoewel vaak gedacht wordt dat monolieten moeilijk te schalen zijn, kunnen ze horizontaal geschaald worden door meerdere kopieën achter een load balancer te draaien.
- **Minder cross-cutting concerns:** Met één codebase zijn er minder zorgen over zaken als logging en prestatiemonitoring die meerdere componenten doorkruisen.
- **Verbeterde prestatie:** Componenten in een monoliet delen hetzelfde geheugen, wat de communicatie sneller maakt dan tussen services in een microservices architectuur.

**Nadelen:**

- **Stijve structuur en sterke componentkoppeling:** Monolieten zijn inherent minder flexibel door hun vaste, lineaire structuur. Dit maakt beheer, schaling en updates op lange termijn complex.
- **Gevoeligheid voor fouten:** Een fout in één module kan de hele applicatie onbruikbaar maken door de sterke afhankelijkheid tussen componenten.
- **Omslachtige updates:** Elke update vereist een herimplementatie van de volledige applicatie, wat tijdrovend kan zijn.
- **Technologische beperkingen:** Dezelfde technologische stack moet voor de hele applicatie gebruikt worden, waardoor latere aanpassingen kostbaar kunnen zijn.

**Conclusie:**

Hoewel monolithische applicaties voordelen hebben zoals eenvoud in de beginfase, maken de nadelen op het gebied van flexibiliteit, schaalbaarheid en onderhoud ze minder geschikt voor complexe applicaties of snelgroeiende omgevingen.

## Wanneer een monolithische applicatie?

Hoewel microservices aan populariteit winnen, zijn er nog steeds situaties waarin een monolithische applicatie de juiste keuze is. De bronnen beschrijven verschillende scenario's waarin een monolithische architectuur de voorkeur heeft:

**Wanneer eenvoud en snelheid belangrijk zijn:**

- **Klein team:** Als u alleen of met een klein team werkt, is de complexiteit van microservices waarschijnlijk niet nodig. Een monolithische applicatie is eenvoudiger te bouwen, testen en implementeren, omdat alles in één codebase zit.
- **Eenvoudige applicatie:** Voor kleine applicaties met beperkte eisen aan flexibiliteit en schaalbaarheid is een monolithische aanpak vaak voldoende.
- **Snelle lancering:** Een monoliet helpt u om de oplossing snel te ontwikkelen en te lanceren, waardoor u uw idee sneller kunt valideren en de initiële kosten laag blijven.

**Wanneer microservices-expertise ontbreekt:**

- **Gebrek aan kennis:** Microservices vereisen veel kennis en ervaring. Zonder de nodige expertise in huis, zullen de voordelen van microservices niet worden gerealiseerd.

### Onderwerpen

- [Monolithische applicaties](#monolithische-applicaties)
- [Waar gaat deze cursus over?](#waar-gaat-deze-cursus-over%3F)
- [Wat is een monolithische applicatie?](#wat-is-een-monolithische-applicatie%3F)
- [Wanneer een monolithische applicatie?](#wanneer-een-monolithische-applicatie%3F)
### Pagina's

[Introductie](/laravel/introductie)

[Monolithische applicaties](/laravel/monolithische-applicaties)

[Installatie](/laravel/installatie)

[Request lifecycle](/laravel/request-lifecycle)

[Views](/laravel/views)

[Models en Controllers](/laravel/models-en-controllers)

[Authenticatie](/laravel/authenticatie)

[Migrations](/laravel/migrations)

[Formulier](/laravel/formulier)

[Introductie](/laravel/introductie)

[Monolithische applicaties](/laravel/monolithische-applicaties)

[Installatie](/laravel/installatie)

[Request lifecycle](/laravel/request-lifecycle)

[Views](/laravel/views)

[Models en Controllers](/laravel/models-en-controllers)

[Authenticatie](/laravel/authenticatie)

[Migrations](/laravel/migrations)

[Formulier](/laravel/formulier)

# Laravel

## Installatie

### Installatie met composer

In de documentatie van Laravel worden grofweg 2 manieren beschreven waarop je Laravel kunt installeren. De methode om Laravel met Docker te installeren is vooral handig als je de docker-image ook daadwerkelijk in een productie-omgeving gaat gebruiken. (Bijvoorbeeld op AWS of Google Cloud).

Tijdens testen en ontwikkelen kun je ook gebruik maken van composer en een installatie van php op je localhost. Het is wel belangrijk dat je dan php hebt toegevoegd aan de

[path environment variable van je windows installatie](https://dinocajic.medium.com/add-xampp-php-to-environment-variables-in-windows-10-af20a765b0ce) of aan de [PATH variabele van je linux of mac-systeem](https://support.apple.com/nl-nl/guide/terminal/apd382cc5fa-4f58-4449-b20a-41c53c006f8f/mac) .

Op dezelfde manier kun je er voor zorgen dat je composer overal op je

[mac](https://www.chriscollins.me/notes/install-composer-globally-on-mac-os/) kunt starten. Als je de installer gebruikt voor composer op windows, dan wordt automatisch de path-variabele ingesteld.

Alles over installatie vind je natuurlijk op de [site van Laravel](https://laravel.com/docs/12.x/installation)

### Voorbeeld installatie van een movie-app

```
//Installeer in de directory waar je je projecten wilt bewaren composer create - project laravel / laravel movie - app
```

### Onderwerpen

- [Installatie](#installatie)
### Pagina's

[Introductie](/laravel/introductie)

[Monolithische applicaties](/laravel/monolithische-applicaties)

[Installatie](/laravel/installatie)

[Request lifecycle](/laravel/request-lifecycle)

[Views](/laravel/views)

[Models en Controllers](/laravel/models-en-controllers)

[Authenticatie](/laravel/authenticatie)

[Migrations](/laravel/migrations)

[Formulier](/laravel/formulier)

[Introductie](/laravel/introductie)

[Monolithische applicaties](/laravel/monolithische-applicaties)

[Installatie](/laravel/installatie)

[Request lifecycle](/laravel/request-lifecycle)

[Views](/laravel/views)

[Models en Controllers](/laravel/models-en-controllers)

[Authenticatie](/laravel/authenticatie)

[Migrations](/laravel/migrations)

[Formulier](/laravel/formulier)

# Laravel

## Request lifecycle

[Lees hier meer over op laravel.com](https://laravel.com/docs/8.x/lifecycle) . Hier wordt een korte uitleg gegeven van de stappen die worden genomen van request (het intypen van de url in de browser of het versturen van een formulier) tot aan de het teruggeven van de response (de pagina die wordt teruggestuurd naar de browser).

Nadat je een Laravel applicatie hebt geïnstalleerd met composer krijg je een hoeveelheid mappen met bestanden. De map public is de map die door de webserver wordt gepubliceerd.

Het opstarten van je applicatie doe je vanuit de map movie-app....

```
php artisan serve
Starting Laravel development server : http : //127.0.0.1:8000
[ Wed Oct 27 20 : 55 : 18 2021 ] PHP 8.0 .8 Development Server ( http : //127.0.0.1:8000) started
```

Als je naar de url gaat zie je het startscherm van laravel.

## Wat is er gebeurd?

In eerste instantie wordt het bestand index.php gelezen.

Alle aanvragen in een Laravel applicatie gaan via index.php. Dit gebeurt omdat de websserver hierop is ingesteld. In de map public vind je een bestand met de naam .htaccess. Htaccess wordt door de webserver gelezen en geeft je de mogelijkheid om op map-niveau de configuratie van de apache webserver aan te passen. In htaccess worden alle url-aanvragen doorgestuurd naar index.php. In de $\_SERVER array kun je nog steeds de oorspronkelijke aanvraag terugvinden. Door middel van het routing-mechanisme in Laravel krijgt je de weergave te zien die bij de url-aanvraag hoort.

## index.php

In index.php worden een aantal bestanden ingeladen (met require). De applicatie wordt gestart met het bestand app.php.

```
$app = require_once __DIR__ . '/../bootstrap/app.php' ;
```

app.php is de service container van een laravel applicatie. In de service container worden services opgeslagen die worden gebruikt door de applicatie. Denk bijvoorbeeld aan een databaseconnectie. Als een databaseconnectie nodig is, dan wordt die uit de service container opgevraagd.

Welke applicatie-onderdelen worden gebruikt wordt bepaald door de router. De router bepaalt aan de hand van de url welke classes en methoden moeten worden uitgevoerd.

De url https://www.movie-app.nl/user/1

Op basis van 'user' en '1' kan de applicatie besluiten om de gebruiker met id 1 op te halen en weer te geven.

De router bepaald op basis van routes hoe een url moet worden geïnterpreteerd.

In de movie-app applicatie kun je zelf een route maken in de map routes-&gt;web.php

De eerste route bestaat al. Die zorgt voor het welkomst-scherm van laravel. De tweede route regelt dat de aanvraag http://127.0.0.1:8000/test een response met de tekst 'Hello World' teruggeeft aan de browser.

```
Route :: get ( '/' , function ( ) { return view ( 'welcome' ) ;
} ) ;
Route :: get ( '/test' , function ( ) { return 'Hello World' ;
} ) ;
```

### Onderwerpen

- [Request lifecycle](#request-lifecycle)
- [Wat is er gebeurd?](#wat-is-er-gebeurd%3F)
- [index.php](#index.php)
### Pagina's

[Introductie](/laravel/introductie)

[Monolithische applicaties](/laravel/monolithische-applicaties)

[Installatie](/laravel/installatie)

[Request lifecycle](/laravel/request-lifecycle)

[Views](/laravel/views)

[Models en Controllers](/laravel/models-en-controllers)

[Authenticatie](/laravel/authenticatie)

[Migrations](/laravel/migrations)

[Formulier](/laravel/formulier)

[Introductie](/laravel/introductie)

[Monolithische applicaties](/laravel/monolithische-applicaties)

[Installatie](/laravel/installatie)

[Request lifecycle](/laravel/request-lifecycle)

[Views](/laravel/views)

[Models en Controllers](/laravel/models-en-controllers)

[Authenticatie](/laravel/authenticatie)

[Migrations](/laravel/migrations)

[Formulier](/laravel/formulier)

# Laravel

## Views

In een standaard installatie van Laravel wordt een route aangemaakt die er voor zorgt dat je het welkomstscherm te zien krijgt. met `return view('welcome')` wordt de pagina `resources/views/welcome.blade.php` aangeroepen. In deze pagina staat de html en css die er voor zorgt dat je een mooi welkomstscherm te zien krijgt.

Een view is een object dat de gegenereerde output van je applicatie samenvoegd met de layout in html en css.

```
// routes/web.php
Route :: get ( '/' , function ( ) { return view ( 'welcome' ) ;
} ) ;
```

Het samenvoegen van HTML, CSS en componenten uit Laravel kun je op verschillende manieren doen. Je kunt gebruik maken van javascript frameworks zoals Vue en React, maar je kunt ook gebruik maken van de template-engine van Laravel zelf. Deze engine is heet Blade

## Blade

In onderstaand voorbeeld wordt Blade gebruikt om een simpele website te bouwen met 2 menu-items. In blade maak je gebruik van templates. Hierdoor kun je bijvoorbeeld een navigatiemenu in meerdere pagina's hergebruiken.

- Maak 2 nieuwe routes.

```
// routes/web.php
Route :: get ( '/home' , function ( ) { return view ( 'home' ) ;
} ) ;
Route :: get ( '/contact' , function ( ) { return view ( 'contact' , [ 'data' => "wereld" ] ) ;
} ) ;
```

- Het view-object in de eerste route zorgt ervoor dat `home.blade.php` wordt aangeroepen.
- Bij de tweede route naar `/contact` wordt met het aanroepen van de pagina ook nog `data` meegestuurd. Deze `data` in de route wordt de variabele `$route` in het view-object.

Maak 3 nieuwe templates met de naam `home.blade.php` , `contact.blade.php` en `layout.blade.php` . Hieronder zie je de directory-structuur

```
resources | -- views | -- layout.blade.php | -- home.blade.php | -- contact.blade.php
```

In `layout.blade.php` vind je de basisopmaak.

```
<!-- resources/views/layout.blade.php -->
< html > < head > < title > Restaurant | @yield('title') </ title > < link rel = " stylesheet " href = " {{ asset('css/mystyle.css') }} " > </ head > < body > < nav > < a href = " /home " > Home </ a > | < a href = " /contact " > Contact </ a > | </ nav > < div class = " container " > @yield('content') </ div > </ body >
</ html >
```

In de pagina's `home.blade.php` en `contact.blade.php` wordt de layout overgenomen. Dit is `home.blade.php` ...

```
<!-- resources/views/home.blade.php --> @extends('layout')
 
@section('title', 'Home') 
 
@section('content')
    Dit is de home-page
@endsection
```

- Met `@extends('layout')` wordt de opmaak van de basispagina (layout) overgenomen.
- Met `@section('title','Home')` verander je de titel in de titelbalk van het paginavenster naar `Home` .
- Bij `@section('content')` wordt de variabele `$data` gebruikt die in het view-object is meegegeven.

Dit is `contact.blade.php` ...

```
<!-- resources/views/contact.blade.php --> @extends('layout')
 
@section('title', 'Home') 
 
@section('content')
    Hallo {{ $data }}
@endsection
```

In dit laatste voorbeeld zie je hoe je data mee kunt geven aan een view. Het woord "world" wordt in de route al toegekend aan de variabele `$data` .

### Onderwerpen

- [Views](#views)
- [Blade](#blade)
### Pagina's

[Introductie](/laravel/introductie)

[Monolithische applicaties](/laravel/monolithische-applicaties)

[Installatie](/laravel/installatie)

[Request lifecycle](/laravel/request-lifecycle)

[Views](/laravel/views)

[Models en Controllers](/laravel/models-en-controllers)

[Authenticatie](/laravel/authenticatie)

[Migrations](/laravel/migrations)

[Formulier](/laravel/formulier)

[Introductie](/laravel/introductie)

[Monolithische applicaties](/laravel/monolithische-applicaties)

[Installatie](/laravel/installatie)

[Request lifecycle](/laravel/request-lifecycle)

[Views](/laravel/views)

[Models en Controllers](/laravel/models-en-controllers)

[Authenticatie](/laravel/authenticatie)

[Migrations](/laravel/migrations)

[Formulier](/laravel/formulier)

# Laravel

## Models en Controllers

Laravel werkt volgens het [model-view-controller](https://nl.wikipedia.org/wiki/Model-view-controller-model) concept. Volgens dit concept wordt de opslag van data, het bewerken van data en de presentatie van data gescheiden in de applicatie. In de praktijk blijkt deze opdeling van verantwoordelijkheden te leiden tot applicaties die makkelijk te schalen zijn en code die goed herbruikbaar is.

In Laravel betekent dit onderscheid dat alle database-acties worden ondergebracht in models. De controllers verbinden de data met de javascript, css en html uit de view.

## Controllers

Vanaf de command-line in de projectmap kun je een controller aanmaken

```
php artisan make : controller MenuItemController
```

Artsisan maakt een MenuItemController.php aan in de map app-&gt;Http-&gt;Controllers met de volgende code:

```
<?php
namespace App \ Http \ Controllers ;
use Illuminate \ Http \ Request ;
class MenuItemController extends Controller
{ //
}
```

In de class MenuItemController kunnen we de volgende methode schrijven...

```
class MenuItemController extends Controller
{ function index ( ) { return "Hello World" ; }
}
```

Om de index-methode aan te roepen in de MenuItemController is er een route nodig in app-&gt;routes-&gt;web.php

```
use App \ Http \ Controllers \ MenuItemController ;
Route :: get ( '/menu_item' , [ MenuItemController :: class , 'index' ] ) ;
```

## Models

Een model wordt gebruikt om de communicatie met een gegevensbron zoals bijvoorbeeld database mogelijk te maken.

De models van Laravel/Eloquent maken gebruik van PDO (Persisten database object) om queries en data te sturen naar een databaseserver. De connectie heeft gegevens nodig uit het .env-bestand in de projectmap.

```
DB_CONNECTION = mysql DB_HOST = 127.0 .0 .1
DB_PORT = 3306
DB_DATABASE = mdb DB_USERNAME = root DB_PASSWORD = secret
```

Met php artisan kan een model worden gecreeërd. Een model is de classe-presentatie van een tabel. Laravel koppelt een model met de naam 'Movie' automatisch aan de tabel met de naam 'movies'. Laravel maakt de tabelnaam in kleine letters en in meervoud. Dit gaat natuurlijk alleen goed als je de tabellen engelse benamingen geeft. Gelukkig kun je de tabelnaam ook zelf instellen met de eigenschap $table.

Laravel gaat er ook van uit dat je tabel een primaire sleutel heeft met de naam 'id'. Dit kun je eventueel ook aanpassen. Als je start met Laravel is het handig om zo veel mogelijk engelse benamingen te gebruiken, zodat je applicatie de

[naam-conventies van Laravel](https://xqsit.github.io/laravel-coding-guidelines/docs/naming-conventions/) volgt.

```
php artisam make : model MenuItem
```

```
class MenuItem extends Model
{ use HasFactory ;
}
```

In feite is dit al voldoende om gegevens uit een database op te halen en weer te geven.

De MenuItemController aangepast met een nieuwe methode 'show' in app-&gt;http-&gt;controllers-&gt;MenuItemController.php

Er wordt een nieuwe route gedefineerd (in routes-&gt;web.php) die gebruik maakt van de nieuwe methode in de TestController.

```
//In web.php
Route :: get ( '/menu_items' , [ MenuItemController :: class , 'show' ] ) ;
//In TestController.php
class MenuItemController extends Controller
{ function index ( ) { return "Hello World" ; } function show ( ) { return MenuItem :: all ( ) ; }
}
```

Het resultaat is een lijst met alle menu-items uit de tabel menu\_items!

## Views

Om het resultaat  weer te geven in een view wordt hier een voorbeeld gegeven: Views worden opgeslagen in resources-&gt;views. Voor het menu-item-overzicht wordt het bestand menu\_items.blade.php in de views-map aangemaakt.

Een blade-template bestaat uit html waarbinnen variabelen en zgn. blade-directives gebruikt worden om door php/laravel gegenereerde data weer te geven. Om de movies weer te geven kun je de volgende code gebruiken....

```
< ! DOCTYPE html >
< html lang = "nl_NL" >
< head > < meta charset = "utf-8" > < meta name = "viewport" content = "width=device-width, initial-scale=1" > < title > Laravel < / title > < ! -- Fonts -- > < link href = "https://fonts.googleapis.com/css2?family=Nunito:wght@400;600;700&display=swap" rel = "stylesheet" > < style > body { font - family : 'Nunito' , sans - serif ; } < / style >
< / head >
< body >
< table > < tr > < th > Name < / th > < th > Category ID < / th > < / tr > @ foreach ( $menu_items as $menu_item ) < tr > < td > { { $menu_item -> name } } < / td > < td > { { $menu_item -> category_id } } < td > < / tr > @ endforeach
< / table >
< / body >
< / html >
```

De variabelen herken je aan de {{ ... }} structuur. Binnen de accolades kun je php code gebruiken.

Daarnaast zie je de for-each loop die bestaat uit blade-directives (@foreach .... @endforeach).

### Onderwerpen

- [Models en Controllers](#models-en-controllers)
- [Controllers](#controllers)
- [Models](#models)
- [Views](#views)
### Pagina's

[Introductie](/laravel/introductie)

[Monolithische applicaties](/laravel/monolithische-applicaties)

[Installatie](/laravel/installatie)

[Request lifecycle](/laravel/request-lifecycle)

[Views](/laravel/views)

[Models en Controllers](/laravel/models-en-controllers)

[Authenticatie](/laravel/authenticatie)

[Migrations](/laravel/migrations)

[Formulier](/laravel/formulier)

[Introductie](/laravel/introductie)

[Monolithische applicaties](/laravel/monolithische-applicaties)

[Installatie](/laravel/installatie)

[Request lifecycle](/laravel/request-lifecycle)

[Views](/laravel/views)

[Models en Controllers](/laravel/models-en-controllers)

[Authenticatie](/laravel/authenticatie)

[Migrations](/laravel/migrations)

[Formulier](/laravel/formulier)

# Laravel

## Authenticatie

Authenticatie kun je natuurlijk zelf programmeren. Je hebt een mogelijkheid nodig om je te registreren, vervolgens kun je inloggen in de applicatie. Authenticatie zegt nog niet veel over wat je allemaal mag in de applicatie, het betekent alleen dat je geen `bezoeker` meer bent, maar een `gebruiker` in het systeem.

Authorisatie bepaald wel wat je wel en niet mag in een applicatie. Gebruikers worden meestal gekoppeld aan een rol in het systeem. De rol bepaald wat je wel en niet mag.

Vaak is de rol

`admin` toebedeeld aan een gebruiker die alles mag. De `admin` is de beheerder van de applicatie.

Je kunt dit allemaal zelf maken, maar het idee van een framework als Laravel is juist dat je dat niet meer hoeft te doen en dat je gebruik kunt maken van bestaande modules in Laravel. De documentatie van Laravel stelt een aantal starterkits voor die je hiervoor kunt installeren. We gaan hier verder met Laravel Breeze!

## Breeze

Bekijk de documentatie van Laravel om te zien hoe je Breeze installeert. In Laravel 10 gaat het als volgt:

Ga naar de directory met de laravel installatie en open de terminal...

```
composer require laravel/breeze --dev
```

Met dit commmando haalt composer de pakketten op die nodig zijn en voegt ze toe aan een bestaande laravel installatie.

Vervolgens:

```
php artisan breeze:install
```

Je krijgt dan de keuze uit een paar opties:

```
Which stack would you like to install?
  blade .. .. .. .. .. .. .. .. .. .. .. . 0 react .. .. .. .. .. .. .. .. .. .. .. . 1 vue .. .. .. .. .. .. .. .. .. .. .. .. . 2 api .. .. .. .. .. .. .. .. .. .. .. .. . 3
```

Kies `0` voor `Blade` . Vervolgens krijg je nog een aantal opties die je allemaal met `no` kunt beantwoorden. Uiteindelijk wordt je applicatie opgetuigd met routes, models en controllers (en meer) die het mogelijk maken om authenticatie toe te passen.

Wat is er veranderd in je applicatie nadat Breeze is geïnstalleerd?

In eerste instantie zie je dat er een aantal routes bij zijn gekomen, maar helaas zijn eerder gemaakt routes voor home en contact overschreven. (Let daar op!)

```
// web.php
Route :: get ( '/dashboard' , function ( ) { return view ( 'dashboard' ) ;
} ) -> middleware ( [ 'auth' , 'verified' ] ) -> name ( 'dashboard' ) ;
Route :: middleware ( 'auth' ) -> group ( function ( ) { Route :: get ( '/profile' , [ ProfileController :: class , 'edit' ] ) -> name ( 'profile.edit' ) ; Route :: patch ( '/profile' , [ ProfileController :: class , 'update' ] ) -> name ( 'profile.update' ) ; Route :: delete ( '/profile' , [ ProfileController :: class , 'destroy' ] ) -> name ( 'profile.destroy' ) ;
} ) ;
require __DIR__ . '/auth.php' ;
```

Onderaan zie je dat er nog een bestand wordt ingesloten (met `require __DIR__./'auth.php'` ).

In

`auth.php` worden ook nog een aantal routes gedefinieerd zoals `/login` , `/register` etc.

Breeze zorgt voor een compleet authenticatiesysteem inclusief registreren, inloggen, wachtwoorden aanpassen etc.

De map

`resources/views` is ook gevuld met een scala aan componenten en layout-bestanden die er voor zorgen dat er een mooi dashboard wordt weergegeven met alles wat nodig is voor authenticatie.

## Authenticatie toepassen

Het slechte nieuws is dat we eerder gedefinieerde routes zijn kwijtgeraakt, maar we kunnen de routes opnieuw aanmaken en er voor zorgen dat bepaalde routes alleen toegankelijk zijn voor gebruikers die zijn ingelogd.

```
Route :: get ( '/home' , function ( ) { return view ( 'home' ) ;
} ) ;
Route :: middleware ( 'auth' ) -> group ( function ( ) { Route :: get ( '/profile' , [ ProfileController :: class , 'edit' ] ) -> name ( 'profile.edit' ) ; Route :: patch ( '/profile' , [ ProfileController :: class , 'update' ] ) -> name ( 'profile.update' ) ; Route :: delete ( '/profile' , [ ProfileController :: class , 'destroy' ] ) -> name ( 'profile.destroy' ) ; Route :: get ( '/contact' , function ( ) { return view ( 'contact' , [ 'data' => 'wereld' ] ) ; } ) ; } ) ;
```

De url naar `/home` werkt nu altijd en voor iedereen, maar de url naar `/contact` werkt nu alleen voor mensen die zijn ingelogd. Als je niet bent ingelogd wordt je automatisch doorgestuurd naar het inlogformulier.

## Hoe nu verder

Naast Laravel Breeze is er Laravel Jetstream. Zie documentatie Laravel. Jetstream gaat nog veel verder met o.a. teammanagement en gebruik van verschillende rollen.

### Onderwerpen

- [Authenticatie](#authenticatie)
- [Breeze](#breeze)
- [Authenticatie toepassen](#authenticatie-toepassen)
- [Hoe nu verder](#hoe-nu-verder)
### Pagina's

[Introductie](/laravel/introductie)

[Monolithische applicaties](/laravel/monolithische-applicaties)

[Installatie](/laravel/installatie)

[Request lifecycle](/laravel/request-lifecycle)

[Views](/laravel/views)

[Models en Controllers](/laravel/models-en-controllers)

[Authenticatie](/laravel/authenticatie)

[Migrations](/laravel/migrations)

[Formulier](/laravel/formulier)

[Introductie](/laravel/introductie)

[Monolithische applicaties](/laravel/monolithische-applicaties)

[Installatie](/laravel/installatie)

[Request lifecycle](/laravel/request-lifecycle)

[Views](/laravel/views)

[Models en Controllers](/laravel/models-en-controllers)

[Authenticatie](/laravel/authenticatie)

[Migrations](/laravel/migrations)

[Formulier](/laravel/formulier)

# Laravel

## Migrations

In het onderdeel Authenticatie heb je gezien hoe `Breeze` gebruik maakt van gegevens uit een database. Het creeëren van tabellen en het toevoegen van gegevens kun je doen met migrations.

In de map database vind je de volgende bestanden:

```
database | -- factories | -- .. . | -- seeders | -- .. . | -- migrations | -- 2014_10_12_000000_create_users_table.php | -- 2014_10_12_100000_create_password_reset_tokens_table.php | -- 2019_08_19_000000_create_failed_jobs_table.php | -- 2019_12_14_000001_create_personal_access_tokens_table.php
```

Deze bestanden bevatten code om de verschillende tabellen aan te maken die nodig zijn voor authenticatie voor zowel webapplicaties als API's.

Hieronder een deel van de inhoud van 2014\_10\_12\_000000\_create\_users\_table.php

```
public function up ( ) : void { Schema :: create ( 'users' , function ( Blueprint $table ) { $table -> id ( ) ; $table -> string ( 'name' ) ; $table -> string ( 'email' ) -> unique ( ) ; $table -> timestamp ( 'email_verified_at' ) -> nullable ( ) ; $table -> string ( 'password' ) ; $table -> rememberToken ( ) ; $table -> timestamps ( ) ; } ) ; }
```

De `up()` functie bevat de code om een tabel 'users' aan te maken. In het `$table` -object wordt aangegeven welke velden er zijn en van welk type de velden zijn.

Iedere tabel die wordt gemaakt met migrations bevat `timestamps()` . Dit zijn 2 velden waarmee de datum van aanmaak en de datum van wijziging van een record in een tabel wordt opgeslagen.

Om zelf een nieuwe tabel aan te maken gebruik je het volgende commando:

```
php artisan make:migration create_menu_items
```

Er wordt een nieuwe migration aangemaakt

```
public function up ( ) : void { Schema :: create ( 'menu_items' , function ( Blueprint $table ) { $table -> id ( ) ; $table -> timestamps ( ) ; } ) ; }
```

Om menu-items op te kunnen slaan zijn 2 velden nodig. Een naam van het menu-item en een categorie-id (verderop wordt hier gebruik van gemaakt).

De

`up()` -functie ziet er nu zo uit:

```
public function up ( ) : void { Schema :: create ( 'menu_items' , function ( Blueprint $table ) { $table -> id ( ) ; $table -> integer ( 'category_id' ) ; $table -> string ( "name" ) ; $table -> timestamps ( ) ; } ) ; }
```

Om de nieuwe tabel in de database aan te maken voer je het volgende commando uit:

```
php artisan migrate
```

De up-functie wordt uitgevoerd en de tabel wordt aangemaakt.

### Onderwerpen

- [Migrations](#migrations)
### Pagina's

[Introductie](/laravel/introductie)

[Monolithische applicaties](/laravel/monolithische-applicaties)

[Installatie](/laravel/installatie)

[Request lifecycle](/laravel/request-lifecycle)

[Views](/laravel/views)

[Models en Controllers](/laravel/models-en-controllers)

[Authenticatie](/laravel/authenticatie)

[Migrations](/laravel/migrations)

[Formulier](/laravel/formulier)

[Introductie](/laravel/introductie)

[Monolithische applicaties](/laravel/monolithische-applicaties)

[Installatie](/laravel/installatie)

[Request lifecycle](/laravel/request-lifecycle)

[Views](/laravel/views)

[Models en Controllers](/laravel/models-en-controllers)

[Authenticatie](/laravel/authenticatie)

[Migrations](/laravel/migrations)

[Formulier](/laravel/formulier)

# Laravel

## Formulier

Om gegevens aan een applicatie toe te voegen, aan te passen of te verwijderen maak je gebruik van formulieren. Hier wordt getoond hoe je een bezoeker de mogelijkheid geeft om alle menu\_items uit een tabel in de database weer te geven. Daarnaast kan een ingelogde gebruiker ook gegevens toevoegen. Er wordt gebruik gemaakt van de blade-componenten die met de installatie van `Breeze` zijn geïnstalleerd.

## Gegevens toevoegen

Om gegevens toe te kunnen voegen is er een formulier nodig. Het formulier wordt gemaakt op basis van de layout zoals die met `Breeze` is geïnstalleerd.

In de map

`resources/views/layout` zijn de bestanden die de basislayout van `Breeze` bepalen. In `resources/views/auth` vind je het login-formulier. Door een kopie van het login-formulier te maken en dit aan te passen, krijg je eenvoudig een formulier om menu\_items toe te kunnen voegen.

Dit is een stukje formulier uit

`resources/views/auth/login.blade.php` .

```
< form method = "POST" action = "{{ route('login') }}" > @csrf ... < / form >
```

`route('login')` verwijst naar een named route. In web.php vind je meer named routes. Je kunt een route een naam geven door de methode `name('...')` aan te roepen:

```
Route :: post ( '/add_menu_item' , function ( Request $request ) { ... return view ( 'menu_items' , [ 'menu_items' => $menuItems ] ) ; } ) -> name ( 'add_menu_item' ) ;
```

In bovenstaand formulier moet je de action dus aanpassen naar de route voor het toevoegen van een menu\_item:

```
< form method = "POST" action = "{{ route('add_menu_item') }}" >
```

Daarnaast moet je nog de velden aanpassen. Om een menu\_item toe te voegen heb je een `name` nodig en een `category_id`

```
< ! -- Menu Item -- >
< div > < x - input - label for = "name" : value = "__('Name')" / > < x - text - input id = "name" class = "block mt-1 w-full" type = "text" name = "name" : value = "old('name')" required / > < x - input - error : messages = " $errors -> get ('name')" class = "mt-2" / >
< / div >
< div > < x - input - label for = "category_id" : value = "__('Category')" / > < x - text - input id = "category_id" class = "block mt-1 w-full" type = "number" name = "category_id" : value = "old('category_id')" required / > < x - input - error : messages = " $errors -> get ('category_id')" class = "mt-2" / >
< / div > < x - primary - button class = "ml-3" > { { __ ( 'Add' ) } }
< / x - primary - button >
```

Als er op de `Add` -knop wordt gedrukt, gebeurt er het volgende:

- De `Route::post()` met de naam `add_menu_item` wordt getriggered door de `action` uit het formulier.
- Er wordt op basis van het `MenuItem` -model een nieuw `$menuItem` -object gemaakt.
- De naam en de category\_id uit het formulier worden toegekend aan de attributen in het object ( `$menuItem->name = $request->name` ).
- Het object wordt bewaard ( `$menuItem->save()` ). Hier wordt het record opgeslagen in de database.
- Vervolgens wordt er een query uitgevoerd op alle records in de database ( `MenuItem:all()` )
- De view wordt aangeroepen met de set gevonden records ( `return view('menu_items', ['menu_items' => $menuItems])` )

Zo ziet de route er nu uit:

```
Route :: post ( '/add_menu_item' , function ( Request $request ) { $menuItem = new MenuItem ( ) ; $menuItem -> name = $request -> name ; $menuItem -> category_id = $request -> category_id ; $menuItem -> save ( ) ; $menuItems = MenuItem :: All ( ) ; return view ( 'menu_items' , [ 'menu_items' => $menuItems ] ) ; } ) -> name ( 'add_menu_item' ) ;
```

### Onderwerpen

- [Formulier](#formulier)
- [Gegevens toevoegen](#gegevens-toevoegen)
# 

## Introductie

In deze cursus wordt uitgelegd hoe je een laravel backendapplicatie maakt met een Vue frontend.

Een aantal technieken komen in deze cursus bij elkaar.

#### Voorkennis

- Je kunt werken met SQL-queries
- Je kunt een ERD maken en een database normaliseren
- Je kunt een eenvoudige frontend applicatie maken met Vue.js
- Je kunt een eenvoudige Laravel applicatie bouwen
- Je hebt kennis van scrum en je weet hoe je userstories moet maken.

Het onderwerp in de cursus is een movie-app.

## User stories

- Bezoekers kunnen zoeken op de titel van movies
- Bezoekers kunnen een top-10 van movies bekijken met de hoogste gemiddelde rating
- Bezoekers kunnen registreren
- Gebruikers kunnen movies een rating geven

Technisch gezien betekent dit dat een gebruiker meerdere movies een rating kan geven en een movie kan van meerdere gebruikers een rating ontvangen. M.a.w. een meer-op-meer relatie die je kan opdelen in 2 1-op-meer relaties doormiddel van een tussentabel (rating).

De movie-app wordt opgedeeld in een front-end en een back-end gedeelte. Laravel wordt gebruikt voor de back-end (API). VueJS wordt gebruikt voor het front-end gedeelte. Uitgangspunt van de applicatie is dat straks ook andere front-end webapps maar ook mobiele applicaties gebruik kunnen maken van de Movie-app's API.

## Normalisatie

- Bepaal welke gegevens je wilt opslaan in de database.
- Maak onderscheid tussen tabellen, velden en records.
- Bepaal welke relaties er zijn tussen de tabellen:
    - Meer-op-meer relaties
    - Een-op-meer relaties
- Bepaal welke sleutels nodig zijn om gegevens te identificeren

#### Stap 1

Welke gegevens zijn er in de applicatie:

movietitel, moviejaar, rating, email gebruiker, voornaam, tussenvoegsel, achternaam

#### Stap 2

Welke gegevens zijn van elkaar afhankelijk

- movies: movietitel, moviejaar
- ratings: rating (hoort bij een movie en bij een gebruiker!)
- users: email, voornaam, tussenvoegsel, achternaam

#### Stap 3:

Sleutels en relaties table: **movies** id , title, year

table: **ratings** movie-id , user-id , rating

table: **users** id , email, fname, prefix, lname, password

## Entiteit Relatie Diagram (ERD)

Movie app ERD

<!-- image -->
# 

## Microservices

## Wat is een Microservice?

Een microservice is een architectuurbenadering waarbij een applicatie wordt opgebouwd uit kleine, onafhankelijke componenten die elk een specifieke functie vervullen.  In plaats van één grote applicatie te creëren (zoals bij een monoliet), worden bij microservices de functies opgedeeld in afzonderlijke "microservices". Deze microservices zijn "loosely coupled", wat betekent dat ze onafhankelijk van elkaar kunnen worden ontwikkeld, getest, geïmplementeerd en geschaald.

Vaak worden microservices ingepakt in containers, die te vergelijken zijn met kleine, gestandaardiseerde pakketjes met alle benodigde software en afhankelijkheden om de microservice te laten draaien. Dit maakt het voor ontwikkelaars mogelijk om microservices als puzzelstukjes te combineren en zo applicaties samen te stellen.

### Voordelen van Microservices:

- **Schaalbaarheid:** Individuele microservices kunnen onafhankelijk worden geschaald, waardoor resources efficiënter kunnen worden ingezet.
- **Flexibiliteit en snelle ontwikkeling:** De losse koppeling tussen microservices maakt het makkelijker om wijzigingen aan te brengen en te testen zonder de hele applicatie te beïnvloeden. Dit versnelt het ontwikkelproces.
- **Fouttolerantie:** Als een microservice uitvalt, heeft dit geen invloed op de rest van de applicatie. De defecte microservice kan afzonderlijk worden hersteld.
- **Technologische vrijheid:** Ontwikkelaars kunnen voor elke microservice de meest geschikte programmeertaal en platform kiezen.

### Nadelen van Microservices:

- **Complexiteit:** Microservices vereisen een andere aanpak en infrastructuur dan monolithische applicaties, wat de complexiteit verhoogt.
- **Monitoring:** Het monitoren van de prestaties en fouten in een gedistribueerde microservices-architectuur kan uitdagend en complexer zijn dan bij een monoliet.
- **Implementatie vereist expertise:** Een succesvolle implementatie van microservices vereist de nodige kennis en ervaring binnen het team op het gebied van microservices, DevOps, containerisatie en domeinmodellering.
- **Resource-intensief:** Het beheren van meerdere microservices kan meer resources vergen dan een enkele monolithische applicatie.

**Conclusie:** Microservices bieden voordelen op het gebied van schaalbaarheid, flexibiliteit en fouttolerantie.  Echter, de complexiteit en de benodigde expertise maken het belangrijk om zorgvuldig te overwegen of microservices de juiste keuze zijn voor uw applicatie.
# 

## Models

Voor dit project is een laravel-backend en een vue3-frontend de basis. Aangezien er een verschil is tussen de functionaliteit voor bezoekers en gebruikers moet de mogelijkheid er zijn om je als bezoeker te kunnen registreren. Een geregistreerde bezoeker is een gebruiker. Gebruikers hebben meer bevoegdheden in de applicatie dan bezoekers.

Laravel wordt met verschillende start-pakketten geleverd. In deze cursus maak je gebruik van `Breeze` . Je kunt breeze op verschillende manieren installeren. In dit geval maak je gebruik van de optie om `Breeze` als backend van een `API` te installeren.

- Maak een database met een mysql-client
- Installeer een blanco laravel project
- Installeer breeze met de optie `api`
- Start de migration om de database tabellen aan te maken.

```
php artisan create-project laravel/laravel breeze_backend
php artisan breeze:install api
php artisan migrate
```

De start is aan de 'achterkant' van de applicatie. De data voor de applicatie wordt opgeslagen in de database. De 'models' van de applicatie zorgen voor de communicatie met de database en ze leveren de gevraagde gegevens aan de 'controllers'.

Je maakt een nieuw model om movie-gegevens in op te slaan met onderstaande code:

```
php artisan make : model Movie - m
```

Met bovenstaand commando wordt een model-class aangemaakt en er wordt een migration-class aangemaakt. De migration zorgt voor het aanmaken van de tabel in de database.

Laravel maakt in de map app&gt;Models een bestand aan met de naam van het model

```
movie-app | -- app | -- Models | -- Movie.php
```

## Migrations

Laravel maakt in de map database-&gt;migrations een bestand aan met als naam de creatiedatum en de titel die je zelf hebt meegegeven.

```
movie-app | -- database | -- 2021_11_07_140728_create_movie_table.php
```

In de migration moet je aangeven welke velden je nodig hebt. Zoals je ziet is er al een veld 'id' voor de primaire sleutel. De methode timestamps creëert twee velden om de aanmaakdatum vast te leggen en eventueel een datum waarop records zijn aangepast.

```
public function up ( ) { Schema :: create ( 'movies' , function ( Blueprint $table ) { $table -> id ( ) ; $table -> timestamps ( ) ; } ) ; }
```

De migration wordt aangevuld met de velden die nodig zijn om de informatie voor movies vast te leggen. [Hier](https://laravel.com/docs/8.x/migrations#available-column-types) vind je alle mogelijke veld-typen die je kunt gebruiken

```
public function up ( ) { Schema :: create ( 'movies' , function ( Blueprint $table ) { $table -> id ( ) ; $table -> string ( 'title' , 125 ) ; $table -> smallinteger ( 'year' ) ; $table -> timestamps ( ) ; } ) ; }
```

De migration zorgt ervoor dat de tabel in de database wordt aangemaakt, zodat het model via een pdo connectie data kan opvragen of manipuleren. Je start de migration vanaf de command-line:

```
php artisan migrate // of php artisan migrate : fresh // zodat 'oude' data eerst wordt verwijderd en de tabel opnieuw wordt aangemaakt
```

Inmiddels heb je in de map app-&gt;Models nu 2 models. 'User' en 'Movie'. User is bij de installatie al aangemaakt door Laravel. Bij het uitvoeren van de migration zijn nog een aantal andere tabellen aangemaakt, waaronder de users-tabel.
# 

## Migrations

In het voorbeeld met movies en ratings is de rating-tabel een pivot-table. Een movie kan meerdere keren een rating ontvangen van een user en een user kan op zijn beurt meerdere movies een rating geven.

In de pivot-table 'ratings' wordt dit bijgehouden. Aangezien een user maar 1 keer dezelfde film een rating kan geven wordt de primaire sleutel voor de ratings-table een combinatie van het 'id' van de 'movie' en het 'id' van de 'user'.

Eerst maak je een migration-file

```
php artisan make : migration create_ratings_table
```

Van de gecombineerde primaire sleutel wordt opgebouwd uit 'movie\_id' en 'user\_id'. Beide velden zijn ook nog eens vreemde sleutel van het 'id' in resp. de 'movie' en de user 'tabel'. In de migration moeten de volgende stappen worden genomen:

- Aanmaken van 'user\_id' en 'movie\_id' als 'unsigned bigInteger'.
- Beide velden combineren tot 1 primaire sleutel
- Relaties maken de 'user' en 'movie' tabel

De up-methode voor deze migration ziet er nu zo uit:

```
public function up ( ) { Schema :: create ( 'ratings' , function ( Blueprint $table ) { $table -> unsignedbigInteger ( 'movie_id' ) ; $table -> unsignedbigInteger ( 'user_id' ) ; $table -> primary ( [ 'movie_id' , 'user_id' ] ) ; $table -> foreign ( 'user_id' ) -> references ( 'id' ) -> on ( 'users' ) ; $table -> foreign ( 'movie_id' ) -> references ( 'id' ) -> on ( 'movies' ) ; $table -> smallinteger ( 'rating' ) ; $table -> timestamps ( ) ; } ) ; }
```

## Seeders

Nu de tabellen zijn gecreëerd hebben we nog een aantal records nodig om straks mee te kunnen testen.

Laravel biedt hiervoor de mogelijkheid om 'factories' en 'seeders' aan te maken. Mapjes voor deze bestanden vind je in

`databases` .

Laravel kan gebruik maken van een

`faker` . Dit is een library die automatisch fake-data kan genereren. In dit geval willen we graag fake-movies aanmaken.

Hiervoor moeten we een faker-library installeren.

```
composer require xylis/faker-cinema-providers
```

Vervolgens maken we een `MovieFactory` met

```
php artisan make:factory MovieFactory
```

Met de MovieFactory in combinatie met Faker kun je een fake movie maken....

```
public function definition ( ) : array { $faker = \ Faker \ Factory :: create ( ) ; $faker -> addProvider ( new FakeMovie ( $faker ) ) ; return [ 'title' => $faker -> movie , 'year' => random_int ( 1975 , 2022 ) , ] ; }
```

De `MovieFactory` produceert maar 1 movie, maar met een seeder kunnen we er meer maken... Creeër een MovieSeeder-class met `php artisan`

```
php artisan make : seeder MovieSeeder
```

Vul de `MovieSeeder` aan met onderstaande code....

```
use App \ Models \ Movie ;
class MovieSeeder extends Seeder
{ /**
     * Run the database seeds.
     */ public function run ( ) : void { Movie :: factory ( ) -> count ( 20 ) -> create ( ) ; }
}
```

Hetzelfde kun je doen om een aantal test-gebruikers toe te voegen....

```
php artisan make : factory UserFactory
```

Dit is de factory om 1 user te maken...

```
public function definition ( ) : array { return [ 'name' => fake ( ) -> name ( ) , 'email' => fake ( ) -> unique ( ) -> safeEmail ( ) , 'email_verified_at' => now ( ) , 'password' => '$2y$10$92IXUNpkjO0rOQ5byMi.Ye4oKoEa3Ro9llC/.og/at2.uheWG/igi' , // password 'remember_token' => Str :: random ( 10 ) , ] ; }
```

```
php artisan make:seeder UserSeeder
```

Maak 10 users aan op basis van de `UserFactory`

```
public function run ( ) : void { User :: factory ( 10 ) -> create ( ) ; }
```

En nu de ratings. Ook hiervoor kun je een seeder maken. Je moet er alleen rekening mee houden dat je geen ratings aanmaakt van users of movies die niet bestaan. In dit geval is er voor gekozen om alle movies door een gebruiker een random rating te laten geven.

```
php artisan make : seeder RatingSeeder
```

```
use App \ Models \ Movie ;
use App \ Models \ User ;
use App \ Models \ Rating ;
class RatingSeeder extends Seeder
{ public function run ( ) { $movies = Movie :: all ( ) ; $users = User :: all ( ) ; foreach ( $movies as $movie ) { foreach ( $users as $user ) { $rating = new Rating ( ) ; $rating -> user_id = $user -> id ; $rating -> movie_id = $movie -> id ; $rating -> rating = random_int ( 0 , 5 ) ; $rating -> save ( ) ; } } }
}
```

Om de seeders hun werk te laten doen moeten ze worden aangeroepen vanuit `DatabaseSeeder`

```
public function run ( ) : void { $this -> call ( [ MovieSeeder :: class , UserSeeder :: class , RatingSeeder :: class ] ) ; }
```

En dan de migration uitvoeren om oude tabellen te verwijderen en een `fresh` installatie uit te laten voeren van de tabellen in de database.

Met

`--seed` wordt `DatabaseSeeder` aangeroepen om alle gegevens toe te voegen aan de tabellen.

```
php artisan migrate : fresh -- seed
```
# 

## Movie-Relations

Om gegevens weer te geven moeten we gebruik maken van de request cycle.

- Er moet een route worden gedefinieerd (in routes/web.php)
- Er moet een controller worden gemaakt die de gegevens omzet naar json, zodat we kunnen zien wat er uit de database is opgehaald. (download hiervoor een json extensie voor je browser voor een betere weergave of maak gebruik van een tool om met api's te communiceren zoals postman).

## Controllers

Maak een nieuwe controller waarin alle movie-acties komen....

```
php artisan make : controller MovieController
```

De controller komt in de map App/Http/Controllers. De controller gaat intensief gebruik maken van het Movie-model. Dit is de code om in ieder geval alle movies weer te geven als json-data...

Voeg deze route toe aan routes/web.php...

```
Route :: get ( '/movies' , [ MovieController :: class , 'index' ] ) ;
```

De route verwijst naar de methode index in de MovieController. Deze methode moeten we aanmaken...

```
class MovieController extends Controller
{ function index ( ) { return Movie :: all ( ) -> toJson ( ) ; }
}
```

Ga naar 'http://127.0.0.1/8000/movies' en zie...

```
[ { "id" : 1 , "title" : "Tokyo Story" , "year" : 1953 , "created_at" : "2021-11-07T17:47:11.000000Z" , "updated_at" : null } , { "id" : 2 , "title" : "Sunrise" , "year" : 1927 , "created_at" : "2021-11-07T17:47:11.000000Z" , "updated_at" : null } ,
]
```

## Relaties met Eloquent

Om alle movies en hun ratings weer te geven kunnen we gebruik maken van de mogelijkheden van Eloquent of van de Querybuilder van Laravel. Eloquent is een zgn. ORM een object-relational-manager. Het doel is om het opzoeken en manipuleren van data zoveel mogelijk te integereren in de programmeeromgeving. Dat betekent dat het opvragen zoveel mogelijk object-georiënteerd gaat en dat resources uit de database zo goed mogelijk worden vertaald naar objecten en arrays.

Eloquent maakt gebruik van informatie uit de models om dit te doen. Als we alle movies en hun ratings op willen halen dan moeten we in de models definiëren wat hun relatie is.

## Een-op-meer

Voor movies betekent dit:

- Een movie has-many ratings.
- Een rating belongs-to one movie.

Er is dan nog wel een model nodig voor de tabel ratings.

```
php artisan make : model Rating
```

In de models ziet dat er als volgt uit:

```
class Movie extends Model
{ use HasFactory ; public function ratings ( ) { return $this -> hasMany ( Rating :: class ) ; }
}
```

In routes/web.php (of api.php als je een api bouwt) wordt er een route toegevoegd.

```
Route :: get ( '/movies-with-ratings' , [ MovieController :: class , 'withRatings' ] ) ;
```

In de MovieController wordt een query opgebouwd die de ratings aggregeerd op basis van het gemiddelde (withAvg).

```
function withRatings ( ) { return Movie :: withAvg ( 'ratings' , 'rating' ) -> get ( ) -> toJson ( ) ; }
```

Met http://127.0.0.1/movies-with-ratings/ is dit het resultaat..

```
{ "id" : 2 , "title" : "Sunrise" , "year" : 1927 , "created_at" : "2021-11-07T17:47:11.000000Z" , "updated_at" : null , "ratings_avg_rating" : "4.0000" } , { "id" : 3 , "title" : "A Space Odyssey" , "year" : 1968 , "created_at" : "2021-11-07T17:47:11.000000Z" , "updated_at" : null , "ratings_avg_rating" : "3.5000" } ,
```

## Many-to-Many

In het volgende voorbeeld gaan we een weergave maken van een user met de movies die hij/zij een rating heeft gegeven. In het model van de 'User' moeten we de relatie met 'Movie' opnemen. Deze relatie gaat op basis van de tussentabel 'ratings' omdat het een meer-op-meer relatie is. In het 'User'-model gebruik je daarom 'belongsToMany' in plaats van 'hasMany'. De methode 'withPivot' zorgt ervoor dat we ook een waarde uit de tussentabel weer kunnen geven. De 'rating' is immers opgeslagen in de tussentabel 'ratings'.

In 'App/Models/User.php'...

```
public function movies ( ) { return $this -> belongsToMany ( Movie :: class , 'ratings' ) -> withPivot ( 'rating' ) ; }
```

In App/Http/Controllers/UsersController gebruiken we de relatie om de movies bij 1 user op te halen op basis van het 'id'.

```
function withMovies ( $id ) { return User :: with ( 'movies' ) -> where ( 'id' , $id ) -> first ( ) -> toJson ( ) ; }
```

en in routes/web.php

```
Route :: get ( '/user-with-movies/{id}' , [ UserController :: class , 'withMovies' ] ) ;
```

Resultaat:

```
{ "id" : 1 , "name" : "spock" , "email" : "spock@gmail.com" , "email_verified_at" : null , "created_at" : "2021-11-07T17:47:11.000000Z" , "updated_at" : null , "movies" : [ { "id" : 1 , "title" : "Tokyo Story" , "year" : 1953 , "created_at" : "2021-11-07T17:47:11.000000Z" , "updated_at" : null , "pivot" : { "user_id" : 1 , "movie_id" : 1 , "rating" : 5 } } , { "id" : 2 , "title" : "Sunrise" , "year" : 1927 , "created_at" : "2021-11-07T17:47:11.000000Z" , "updated_at" : null , "pivot" : { "user_id" : 1 , "movie_id" : 2 , "rating" : 3 } } ]
}
```
# 

## Movie-CRUD

Naast het ophalen van gegevens kun je ook de gebruikelijke create, update en delete acties uitvoeren. Het komt vaak voor dat je voor een model al deze acties beschikbaar wilt hebben. In het geval van de movie-app moeten users, movies en ratings kunnen worden aangemaakt en aangepast in de applicatie. Laravel biedt hiervoor de resource-controller. Een resource-controller biedt de standaard 'CRUD'-functionaliteit voor een model. Let op: Als je de vorige hoofdstukken hebt gevolgd, dan heb je al een model voor een movie. Bewaar de gemaakte methoden in het model even in een apart bestand, zodat je ze later weer toe kunt voegen aan het resource-model.

Hieronder zie je om welke methoden het gaat:

```
function showWithAvgRating ( $id = null ) { return Movie :: withAvg ( 'ratings' , 'rating' ) -> get ( ) -> toJson ( ) ; } //en function withMovies ( $id ) { return User :: with ( 'movies' ) -> where ( 'id' , $id ) -> first ( ) -> toJson ( ) ; }
```

Verwijder de bestaande MovieController en voeg dan opnieuw een controller toe. Je kunt dit doen met de optie --resource of met de optie --api. Met --resource ga je er van uit dat de formulieren in blade worden gemaakt, met --api worden alleen de routes aangemaakt om de CRUD acties uit te voeren. In deze applicatie gaan we de frontend zoveel mogelijk in een aparte app maken dus kiezen we hier voor:

```
php artisan make : MovieController -- api
```

Je krijgt nu opnieuw een MovieController, maar dan met de signatuur voor alle mogelijke CRUD functies (store, update en destroy). De functionaliteit voor de methoden moet nog wel worden toegevoegd.

## Resource controller

Het voordeel van een resource-controller is dat je in de routes met veel minder code toe kan om de verschillende CRUD functionaliteiten te activeren.

```
Route :: resource ( 'movies' , MovieController :: class ) ;
```

De Route::resource staat gelijk aan:

```
Route :: get ( '/movies' , MovieController :: class , 'index' )
Route :: post ( '/movies' , MovieController :: class , 'store' )
Route :: get ( '/movies/{movie}' , MovieController :: class , 'show' )
Route :: put ( '/movies/{movie}' , MovieController :: class , 'update' )
Route :: delete ( '/movies/{movie}' , MovieController :: class , 'destroy' )
```

Om dezelfde functionaliteit voor de users en ratings te genereren maak je nog 2 ResourceControllers aan:

```
php artisan make : UserController -- api
php artisan make : RatingsController -- api //Voeg de routes toe aan routes/api.php
Route :: resource ( 'users' , UserController :: class ) ;
Route :: resource ( 'ratings' , RatingController :: class ) ;
```
# 

## Validatie

Met de nodig routes en controllers op hun plek, kunnen we nu de methoden bouwen waarmee gegevens worden opgehaald, opgeslagen en verwijderd.

## Gegevens opslaan

Om een movie op te slaan hebben we een aantal gegevens nodig. In de app is er minimaal een 'title' en een 'year' nodig, aangezien het 'id' automatisch wordt aangemaakt (auto-increment) hoef je daar niks voor te doen!

Dit is de code voor de store-methode in de MovieController:

```
public function store ( Request $request ) { $movie = new Movie ; $movie -> title = $request -> title ; $movie -> year = $request -> year ; $movie -> save ( ) ; return response ( ) -> json ( [ 'message' => 'Movie is succesvol toegevoegd' , ] ) ;
}
```

Een manier om bovenstaande code te testen is om een post-request te sturen naar de api met de benodigde gegevens.

Dit kan met Postman. In Postman maak je een url: http://127.0.0.1:8000/api/movies die je aanroept met de methode POST. In de body stuur je de form data mee (x-www-form-urlencoded). Geef een waarde voor 'title' en een waarde voor 'year'.

Om alles goed te laten werken moet je er ook nog voor zorgen dat je Postman de gegevens verstuurt als JSON en ook de response weer als JSON-code ontvangt. Dit doe je door de volgende headers mee te sturen:

```
Accept : application / json
Content - type : application / json
```

Als je de url aanroept, maakt Laravel een nieuw record aan in de movie-tabel en geeft de melding terug dat de movie succesvol is toegevoegd!

```
{ "message" : "Movie is succesvol toegevoegd"
}
```

## Gegevens controleren

Het is natuurlijk geen goed idee om willekeurige data van een client zo maar op te slaan. Vanuit security-oogpunt moet alle data die van gebruikers of andere systemen komt vooraf gechecked worden op geldigheid en validiteit.

In Laravel moet je daarom de gegevens valideren voordat je ze opslaat.

In het request-object is een functie 'validate' beschikbaar die dit voor je kan doen:

```
public function store ( Request $request ) { $validated = $request -> validate ( [ 'title' => 'required|max:255' , 'year' => 'required|numeric' ] , [ 'year.numeric' => 'Een jaar moet worden uitgedrukt in cijfers!' ] ) ; $movie = new Movie ; $movie -> title = $request -> title ; $movie -> year = $request -> year ; $movie -> save ( ) ; return response ( ) -> json ( [ 'message' => 'Movie is succesvol toegevoegd' , ] ) }
```

Als je opnieuw probeert een movie aan te maken waarbij 'year' de waarde 'abcd' heeft, dan krijg je een foutmelding terug omdat 'year', 'numeric' moet zijn. In bovenstaand voorbeeld is de foutmelding handmatig aangepast. Het resultaat is:

```
{ "message" : "The given data was invalid." , "errors" : { "year" : [ "Een jaar moet worden uitgedrukt in cijfers!" ] }
}
```

## Formrequest

Aangezien je bij een 'update' van een record weer dezelfde data moet controleren als bij 'store' is het misschien niet altijd logisch om de validatieregels op te nemen in een methode in de controller. Je gaat dan al snel dezelfde code kopiëren. Om dit te ondervangen kun je ook gebruik maken van een formrequest. Een formrequest is een class die je kunt aanroepen wanneer je hem nodig hebt in een controller. Zo kun je dezelfde validatie-logic op meerdere plekken in je controller gebruiken zonder dat je code kopieert.

Zo maak je een formrequest aan:

```
php artisan make : request StoreMovieRequest
```

Een formrequest biedt nog extra functionaliteit. Naast het feit dat je op basis van 'rules' kunt bepalen of de gegevens geschikt zijn om op te slaan, kun je ook controleren of de gebruiker voldoende rechten 'authorize' heeft om de gewenste actie uit te voeren.

In bovenstaand voorbeeld kun je dezelfde validatieregels gebruiken als in de controller:

```
//StoreMovieRequest
public function authorize ( ) { return true ; //We doen nog niks met authorisatie, dus deze moet 'true' zijn.
}
public function rules ( ) { return [ 'title' => [ 'required' , 'max:255' ] , 'year' => [ 'required' , 'numeric' ] , ] ;
}
public function messages ( ) { return [ 'year.numeric' => 'Een jaar moet worden uitgedrukt in cijfers!' ] ;
}
```
# 

## API Security

De blade template engine maakt de presentatie van data via views mogelijk. Toch kun je laravel ook uitsluitend als back-end oplossing gebruiken. De presentatie wordt dan overgelaten aan javascript frameworks zoals Vue.js of React. Deze opzet is vooral van toepassing als je een single page application wilt maken.

Laravel publiceert dan data als json-objecten aan een front-end javascript applicatie.

Het gebruik van blade en views wordt op deze manier overbodig.

## Laravel Sanctum

In Laravel 8 is Sanctum standaard al geactiveerd. Ook een aantal van de starter-kits van Laravel zoals Jetstream en Breeze zijn al voorzien van Sanctum.

Sanctum is een authenticatie systeem voor o.a. SPA's, third-party apps en mobiele applicaties. De authenticatie gebeurt op basis van tokens. Het gebruik van tokens is essentieel voor API's zodat ook andere applicaties dan webbrowsers gebruik kunnen maken van authenticatie-mechanismen. Alleen webbrowsers werken met cookies en sessie-variabelen. De meeste webapplicaties zijn hierop gebaseerd. In eerste instantie stuur je vanuit een formulier je username en password naar de API.

- Naam en wachtwoord worden gechecked
- Indien alles ok....
    - Er wordt een token aangemaakt Het token wordt bij ieder volgend request meegestuurd. Authenticatie vindt dan dus plaats op basis van het token.

Hoe weet je of je sanctum al hebt geïnstalleerd?

- In composer.json staat een regel: "laravel/sanctum": "^2.xx",
- In de map config is een bestand 'sanctum.php'
- Er is een migration-file die zorgt voor een extra tabel met API tokens (personal\_access\_token)
- In het User-model wordt gebruik gemaakt van de 'HasApiTokens'-trait

```
class User extends Authenticatable
{ use HasApiTokens ; ... .
```

## Session based authenticatie vs token-bases authenticatie.

Standaard Laravel applicaties die zijn gebaseerd op views met blade werken met cookies en sessies. Authenticatie en authorisatie gebeurd door een key te zetten als cookie en te associeren met data op de server (session-data).

Het voordeel van sessie-authenticatie is dat je gebruik kunt maken van csrf-tokens en dat je daarmee je app tegen xss-aanvallen beschermt. Sanctum zal proberen te werken met een sessies, maar als dat niet kan wordt de authenticatie op basis van het token gedaan.

## Registreren

Om 'users' te registreren en in te kunnen loggen is het handig om een aparte controller te maken...

```
php artisan make : controller AuthController
```

Om een user te registreren zijn naam, email, password en een rol nodig. Op basis van de rol wordt bepaald wat de 'user' allemaal mag en kan (abilities).

In eerste instantie moet de data om de 'user' aan te maken gevalideerd worden. Dit kan weer met een formrequest.

```
php artisan make : request StoreUserRequest
```

Dit zijn de 'rules' waarmee de data wordt gecontroleerd...

```
public function rules ( ) { return [ 'name' => 'required|string' , 'email' => 'required|string|email|unique:users,email' , 'password' => 'required|confirmed' , 'role' => 'required' ] ; }
```

In de AuthController wordt een register-methode gedefinieerd, waarbij een user wordt aangemaakt in de database...

```
public function register ( StoreUserRequest $request ) { $user = new User ; $user -> name = $request [ 'name' ] ; $user -> email = $request [ 'email' ] ; $user -> role = $request [ 'role' ] ; $user -> password = Hash :: make ( $request [ 'password' ] ) ; $user -> save ( ) ;
```

Met sanctum kun je zgn. abilities verwerken in een token. Bijvoorbeeld 'read', 'edit post', 'destroy user' etc. zijn 'abilities' die je kunt koppelen aan een rol. Je kunt de koppeling tussen rol en abilities natuurlijk opslaan in een database, in dit geval is er voor gekozen om een object te maken waarin de rollen en abilities zijn verwerkt.

Om gebruik te kunnen maken van 'abilities' moet je nog 2 classes toevoegen aan de variabele '$routeMiddleWare' in 'kernel.php':

```
protected $routeMiddleware = [ ... . 'abilities' => \ Laravel \ Sanctum \ Http \ Middleware \ CheckAbilities :: class , 'ability' => \ Laravel \ Sanctum \ Http \ Middleware \ CheckForAnyAbility :: class ] ;
```

Met de methode getAbilities wordt een array met abilities voor een bepaalde rol opgehaald.

```
namespace App \ Http \ Lib ;
class Abilities
{ public function getAbilities ( $role ) { $abilities = [ 'admin' => [ 'edit-any' , 'create-movie' , 'destroy-any' ] , 'user' => [ 'edit-own' , 'create' ] , 'editor' => [ 'edit-any' ] ] ; if ( in_array ( $role , array_keys ( $abilities ) ) ) { return $abilities [ $role ] ; } else { return array ( ) ; } }
}
```

Sanctum kan op basis van het user-object een token genereren en opslaan in de database (personal\_access\_tokens-tabel). De abilities worden verwerkt in het token....

```
public function register ( Abilities $abilities , StoreUserRequest $request ) { $user = new User ; $user -> name = $request [ 'name' ] ; $user -> email = $request [ 'email' ] ; $user -> role = $request [ 'role' ] ; $user -> password = Hash :: make ( $request [ 'password' ] ) ; $user -> save ( ) ; $tokenabilities = $abilities -> getAbilities ( $user -> role ) ; $token = $user -> createToken ( 'test-app-token' , $tokenabilities ) -> plainTextToken ; $response = [ 'status' => true , 'message' => 'registered successfully!' , 'data' => [ 'user' => $user , 'token' => $token ] ] ; return response ( $response , 201 ) ; }
```

Om de authorisatie te laten werken kun je gebruik maken van de sanctum-middleware in de routes. Bijvoorbeeld om uit te loggen moet een gebruiker een token hebben. (Er zijn verder geen abilities vereist)

```
Route :: post ( "/logout" , [ AuthController :: class , 'logout' ] ) -> middleware ( 'auth:sanctum' ) ;
```

Niet iedereen mag movies aanmaken. Daarvoor is de ability 'create-movie' voor vereist...

```
Route :: post ( '/movies' , [ MovieController :: class , 'store' ] ) -> middleware ( 'auth:sanctum' , 'abilities:create-movie' ) ;
```
# 

## Movie-app

De movie-app is een eenvoudige applicatie waarmee je een top-10 van movies kunt samenstellen op basis van ratings van gebruikers. Dit betekent dat een gebruiker meerdere movies een rating kan geven en een movie kan van meerdere gebruikers een rating ontvangen. M.a.w. een meer-op-meer relatie die je kan opdelen in 2 1-op-meer relaties doormiddel van een tussentabel (rating).

De movie-app wordt opgedeeld in een front-end en een back-end gedeelte. Laravel wordt gebruikt voor de back-end (API). VueJS wordt gebruikt voor het front-end gedeelte. Uitgangspunt van de applicatie is dat straks ook andere front-end webapps maar ook mobiele applicaties gebruik kunnen maken van de Movie-app's API.

## Normalisatie

### Wat is een normalisatie

In een genormaliseerde database zijn gegevens zo gerangschikt:

- Alleen elementaire gegevens worden opgeslagen
    - Atomair (dus voornaam, achternaam i.p.v. alleen naam.)
    - Geen berekende gegevens
    - Geen vaste gegevens
- Gegevens worden zo veel mogelijk op 1 plek of in 1 tabel opgeslagen
    - Voorkom redundantie
    - Voorkom inconsistentie

### Normaliseren

- Bepaal welke gegevens je wilt opslaan in de database.
- Probeer onderscheid te maken tussen tabellen, velden en records.
- Probeer te bepalen welke relaties er zijn tussen de tabellen:
    - Meer-op-meer relaties
    - Een-op-meer relaties
- Bepaal welke sleutels nodig zijn om gegevens te identificeren

#### Stap 1:

Welke gegevens zijn er in de applicatie:

movietitel, moviejaar, rating, email gebruiker, voornaam, tussenvoegsel, achternaam

#### Stap 2:

Welke gegevens zijn van elkaar afhankelijk

- movies: movietitel, moviejaar
- ratings: rating (hoort bij een movie en bij een gebruiker!)
- users: email, voornaam, tussenvoegsel, achternaam

#### Stap 3:

Sleutels en relaties table: **movies** id , title, year

table: **ratings** movie-id , user-id , rating

table: **users** id , email, fname, prefix, lname, password

## Entiteit Relatie Diagram (ERD)

Movie app ERD

<!-- image -->
### Pagina's

[Introductie](/blog/introductie)

[Jan-Dec 2024](/blog/jan-dec-2024)

[Jan-Dec 2023](/blog/jan-dec-2023)

[Introductie](/blog/introductie)

[Jan-Dec 2024](/blog/jan-dec-2024)

[Jan-Dec 2023](/blog/jan-dec-2023)

# Blog

## Jan-Dec 2023

## December 2023

Hieronder de playlist met filmpjes over PHP en PDO. Dit is de uitleg van 08-12-2023.

## November 2023

Helaas geen opnames deze keer, vergeten op opnemen te drukken :( Wel [de voorbeeldcode, die kun je hier downloaden](https://static.edutorial.nl/blog/cssphp.zip) De voorbeeldcode is nog iets aangepast. Net zoals de code op stegion.nl van Chris Stegeman staat de footer nu onderaan de pagina.

De

`div.wrapper` is aangepast en `main` heeft extra css-instellingen gekregen:

```
.wrapper { ... display : flex ; flex-direction : column ;
}
main { ... flex : 1 }
```

Hierdoor staat de footer altijd onder aan de pagina

Verder is er gebruik gemaakt van de eigenschap box-sizing om er voor te zorgen dat de breedte van elementen niet meer wordt beïnvloed door een padding of border.

```
* { box-sizing : border-box ;
}
```

Hierbij worden alle (*) elementen voorzien van deze eigenschap.

#### Opnamen uitleg Project Online

### Onderwerpen

- [Jan-Dec 2023](#jan-dec-2023)
- [December 2023](#december-2023)
- [November 2023](#november-2023)
### Pagina's

[Introductie](/zt/introductie)

[Rol van het practoraat](/zt/rol-van-het-practoraat)

[De docentonderzoeker](/zt/de-docentonderzoeker)

[Onderzoekend werken](/zt/onderzoekend-werken)

[Responsief onderwijs](/zt/responsief-onderwijs)

[Zorglogistiek](/zt/zorglogistiek)

[Immersive rooms](/zt/immersive-rooms)

[Datascience](/zt/datascience)

[Links](/zt/links)

[Kwalificatiedossier ICT](/zt/kwalificatiedossier-ict)

[Introductie](/zt/introductie)

[Rol van het practoraat](/zt/rol-van-het-practoraat)

[De docentonderzoeker](/zt/de-docentonderzoeker)

[Onderzoekend werken](/zt/onderzoekend-werken)

[Responsief onderwijs](/zt/responsief-onderwijs)

[Zorglogistiek](/zt/zorglogistiek)

[Immersive rooms](/zt/immersive-rooms)

[Datascience](/zt/datascience)

[Links](/zt/links)

[Kwalificatiedossier ICT](/zt/kwalificatiedossier-ict)

# Technologie en zorg

## Introductie

## Artikelen

De artikelen in deze categorie zijn bedoeld voor iedereen die werkt in het mbo enin het bijzonder voor mensen die werken binnen een practoraat. Practoraten zijn een vrij nieuw gegeven in het MBO en men is nog behoorlijk op zoek naar hoe een practoraat zo goed mogelijk van toegevoegde waarde kan zijn. Het zoeken van verbinding en het van elkaar leren zijn kern-uitgangspunten, vandaar dat ik via deze website probeer informatie over practoraten en onderzoek dat daar op aanhaakt te bundelen en beschikbaar te maken voor alle betrokkenen.

- In deze categorie vind je samenvattingen van artikelen die vrij kunnen worden gedownload van het internet zoals aangegeven bij de bron die is vermeld bij ieder artikel. De teksten zijn samengevat met behulp van GenAI en vervolgens handmatig bewerkt.
- Er is meestal gebruik gemaakt van [NotebookLM](https://notebooklm.google.com/) , waarbij de prompt: "Geef een samenvatting van dit werk" is gebruikt. Daarnaast is soms ook gebruik gemaakt van ChatGPT om aanvullende informatie op te halen over een deelonderwerp.
- De samenvattingen zijn handmatig bewerkt, bijvoorbeeld om overbodige informatie van een AI-tool te verwijderen.
- Ik ga er van uit dat dit een [legale werkwijze](https://auteursrechten.nl/bronvermelding/) is.
- Mocht iemand toch bezwaar hebben, [dan hoor ik dat graag](mailto:admin@edutorial.nl) en zoek ik graag naar een passend alternatief.

### Onderwerpen

- [Introductie](#introductie)
- [Artikelen](#artikelen)
### Pagina's

[Introductie](/zt/introductie)

[Rol van het practoraat](/zt/rol-van-het-practoraat)

[De docentonderzoeker](/zt/de-docentonderzoeker)

[Onderzoekend werken](/zt/onderzoekend-werken)

[Responsief onderwijs](/zt/responsief-onderwijs)

[Zorglogistiek](/zt/zorglogistiek)

[Immersive rooms](/zt/immersive-rooms)

[Datascience](/zt/datascience)

[Links](/zt/links)

[Kwalificatiedossier ICT](/zt/kwalificatiedossier-ict)

[Introductie](/zt/introductie)

[Rol van het practoraat](/zt/rol-van-het-practoraat)

[De docentonderzoeker](/zt/de-docentonderzoeker)

[Onderzoekend werken](/zt/onderzoekend-werken)

[Responsief onderwijs](/zt/responsief-onderwijs)

[Zorglogistiek](/zt/zorglogistiek)

[Immersive rooms](/zt/immersive-rooms)

[Datascience](/zt/datascience)

[Links](/zt/links)

[Kwalificatiedossier ICT](/zt/kwalificatiedossier-ict)

# Technologie en zorg

## Rol van het practoraat

## Practoraat en lectoraat

#### Verschillen en overeenkomsten in onderzoeksaanpak

Zowel practoraten als lectoraten richten zich op praktijkgericht onderzoek dat relevant is voor het onderwijs en het werkveld. Er zijn echter **belangrijke verschillen** in hun aanpak:

- **Omvang en middelen:** Lectoraten zijn doorgaans groter dan practoraten en beschikken over meer middelen.
- **Focus:** Practoraten richten zich primair op het **mbo** en werken aan concrete vraagstukken die direct vanuit de onderwijspraktijk komen. Lectoraten zijn gevestigd in het **hbo** en hebben vaak een bredere focus, met toegang tot een bredere kennisbasis in hun vakgebied.
- **Ervaring en expertise:** Lectoren hebben over het algemeen meer ervaring en expertise in onderzoek dan practoren.
- **Rol in de kennisinfrastructuur:** Lectoren hebben betere toegang tot landelijke onderzoeksfinanciering en netwerken. Practoren werken meer bottom-up en zijn sterker gericht op de lokale context van hun mbo-instelling.
- **Type kennis:** Practoraten richten zich vooral op kennis die direct toepasbaar is in de onderwijspraktijk. Lectoraten kunnen ook meer theoretische kennis genereren.
- **Kennisverspreiding:** De verspreiding van kennis is een uitdaging voor zowel practoraten als lectoraten. Bestuurlijke steun is cruciaal om de resultaten van onderzoek te delen en te implementeren.

**Overeenkomsten:**

- Beide typen richten zich op **evidence-informed werken** , waarbij onderzoeksgegevens worden gebruikt om het onderwijs te verbeteren.
- Zowel practoren als lectoren werken samen met docenten en studenten in hun onderzoek.
- **Docentprofessionalisering** is een belangrijk doel voor beide.
- Beide typen dragen bij aan **onderwijsverbetering en innovatie** .

**Samenwerking:**

Practoraten en lectoraten kunnen elkaar versterken door samen te werken. Lectoraten kunnen mbo-instellingen helpen om onderzoeksvragen te formuleren en te beantwoorden. Practoraten kunnen praktijkervaringen inbrengen en helpen bij het implementeren van onderzoeksresultaten in het mbo.

**Conclusie:** Practoraten en lectoraten hebben een **complementaire rol** in de Nederlandse kennisinfrastructuur voor beroepsonderwijs. Door hun krachten te bundelen, kunnen ze bijdragen aan de verbetering van de kwaliteit en relevantie van het mbo en hbo onderwijs. *(bron:* [*Onderzoek in het MBO: Een exploratieve verkenning van de ontwikkeling van practoraten in het MBO*](https://tijdschrifttops.nl/article/download/14391/20001/39443) *door Marc van der Meer, Henk Ritzen, Jorick Scheerens en Ronald Stevens*

### Onderwerpen

- [Rol van het practoraat](#rol-van-het-practoraat)
- [Practoraat en lectoraat](#practoraat-en-lectoraat)
### Pagina's

[Introductie](/zt/introductie)

[Rol van het practoraat](/zt/rol-van-het-practoraat)

[De docentonderzoeker](/zt/de-docentonderzoeker)

[Onderzoekend werken](/zt/onderzoekend-werken)

[Responsief onderwijs](/zt/responsief-onderwijs)

[Zorglogistiek](/zt/zorglogistiek)

[Immersive rooms](/zt/immersive-rooms)

[Datascience](/zt/datascience)

[Links](/zt/links)

[Kwalificatiedossier ICT](/zt/kwalificatiedossier-ict)

[Introductie](/zt/introductie)

[Rol van het practoraat](/zt/rol-van-het-practoraat)

[De docentonderzoeker](/zt/de-docentonderzoeker)

[Onderzoekend werken](/zt/onderzoekend-werken)

[Responsief onderwijs](/zt/responsief-onderwijs)

[Zorglogistiek](/zt/zorglogistiek)

[Immersive rooms](/zt/immersive-rooms)

[Datascience](/zt/datascience)

[Links](/zt/links)

[Kwalificatiedossier ICT](/zt/kwalificatiedossier-ict)

# Technologie en zorg

## De docentonderzoeker

## De rol van de docentonderzoeker in het MBO

Docentonderzoekers in het MBO spelen een cruciale rol in de vernieuwing van het beroepsonderwijs. Ze doen dit door praktijkgericht onderzoek uit te voeren en te participeren in practoraten. Hoewel er steeds meer aandacht is voor onderzoek en practoraten in het MBO, is de rol van de docentonderzoeker nog grotendeels onontgonnen gebied.

**De rol van docentonderzoeker is geen formele functie, maar eerder een rol die docenten op zich nemen.** De meeste docentonderzoekers hebben een masteropleiding afgerond en combineren hun onderzoeksrol met andere taken, zoals lesgeven, schoolopleider zijn of coördinator. Ze werken meestal deeltijds aan onderzoek, met een werktijdfactor tussen 0,1 en 0,6 fte.

Docentonderzoekers worden doorgaans gedetacheerd vanuit hun opleidingsteam naar een organisatiestructuur waar onderzoek vorm krijgt, zoals een practoraat of een masternetwerk. De meeste docentonderzoekers zijn verbonden aan een practoraat.

**De onderzoeksopdracht van docentonderzoekers komt voort uit schoolcentrale thema's die zijn vastgelegd in een onderzoeksagenda.** De inhoud van het onderzoek is vaak gekoppeld aan de kwaliteitsagenda of komt voort uit praktijkvragen van opleidingen. **De onderzoeksactiviteiten zijn gericht op de eigen school en docentonderzoekers hechten veel belang aan onderzoek dat dicht bij het primaire onderwijsproces staat.** Ze zien onderzoek als een middel om de onderwijspraktijk te verbeteren.

**Naast het uitvoeren van onderzoek vinden docentonderzoekers de doorwerking van hun onderzoek belangrijk.** Ze richten zich hierbij op studenten, docententeams en het beroepenveld. Kennisbenutting wordt als belangrijk gezien, maar is nog niet voldoende gerealiseerd.

**Een goede docentonderzoeker beschikt over verschillende capaciteiten:**

- Onderzoekend vermogen
- Samenwerkingsvaardigheden
- Gerichtheid op eigen professionele ontwikkeling en die van collega's
- Netwerk- en verbindingsvaardigheden
- Tactisch en strategisch handelen
- Sensitiviteit voor de omgeving
- Bijdragen aan kenniscirculatie en kennisbenutting
- Durf om te experimenteren

**Er zijn verschillende uitdagingen voor docentonderzoekers:**

- De waardering voor de rol varieert per school. Soms is het onduidelijk of de waardering wordt gegeven voor de rol van docentonderzoeker, of voor de andere rollen die de docentonderzoeker vervult.
- Er is nog weinig strategisch HR-beleid om de positie van de docentonderzoeker te borgen en te versterken.
- Het combineren van de rol van docentonderzoeker met andere rollen en functies kan leiden tot versnippering.
- Docentonderzoekers ervaren een spanningsveld in het schakelen tussen verschillende rollen en functies.
- Het doen van onderzoek en kenniscirculatie binnen de beschikbare tijd is een uitdaging.

## Conclusie

- Er is nog geen consensus over wat onderzoek precies inhoudt in het MBO en wat de rol van de docentonderzoeker precies is. Dit is een discussie die gevoerd moet worden tussen schoolbesturen, HR-medewerkers, schoolleiders en docentonderzoekers.
- Verder onderzoek is nodig om meer inzicht te krijgen in de rollen en taken van docentonderzoekers, de eisen en verwachtingen die aan de rol worden gesteld, de professionele ontwikkeling van docentonderzoekers en de positionering van de rol binnen scholen.

*(bron:* [*De docentonderzoeker in het mbo*](https://hbo-kennisbank.nl/resolve/utrechthogeschool/eyJ1IjogImh0dHBzOi8vc3VyZnNoYXJla2l0Lm5sL29iamVjdHN0b3JlLzVkMTRkZDVkLWMzYWYtNGQ5Yi1hOGUxLWUxN2FkMWZhZmRhZCIsICJpIjogbnVsbCwgImgiOiAiYTlkOWU3NTQyOTdmZTlmNzc3NjQ5YWQ0ODlkNGFjOTQ0YTc5NDI2ODIzYjA0YTg0ZTBlMDU1YzZjYzUzZWYwMSJ9) *door Hagedoorn, Timmerman, Brouwer e.a. 2023)*

### Onderwerpen

- [De docentonderzoeker](#de-docentonderzoeker)
- [De rol van de docentonderzoeker in het MBO](#de-rol-van-de-docentonderzoeker-in-het-mbo)
- [Conclusie](#conclusie)
### Pagina's

[Introductie](/zt/introductie)

[Rol van het practoraat](/zt/rol-van-het-practoraat)

[De docentonderzoeker](/zt/de-docentonderzoeker)

[Onderzoekend werken](/zt/onderzoekend-werken)

[Responsief onderwijs](/zt/responsief-onderwijs)

[Zorglogistiek](/zt/zorglogistiek)

[Immersive rooms](/zt/immersive-rooms)

[Datascience](/zt/datascience)

[Links](/zt/links)

[Kwalificatiedossier ICT](/zt/kwalificatiedossier-ict)

[Introductie](/zt/introductie)

[Rol van het practoraat](/zt/rol-van-het-practoraat)

[De docentonderzoeker](/zt/de-docentonderzoeker)

[Onderzoekend werken](/zt/onderzoekend-werken)

[Responsief onderwijs](/zt/responsief-onderwijs)

[Zorglogistiek](/zt/zorglogistiek)

[Immersive rooms](/zt/immersive-rooms)

[Datascience](/zt/datascience)

[Links](/zt/links)

[Kwalificatiedossier ICT](/zt/kwalificatiedossier-ict)

# Technologie en zorg

## Onderzoekend werken

#### Onderzoeksverrichtingen in de praktijk van de mbo-docent

### Onderzoeksvragen

- In kaart brengen hoe in het mbo betekenis wordt gegeven aan onderzoekend werken van docenten en docententeams aan onderwijsverbetering.
- In kaart brengen of en op welke wijze lopende initiatieven op mbo-instellingen (interventies) bijdragen aan de versterking van onderzoekend werken van docenten en docententeams en/of aan onderwijsverbetering.

### Waarom is onderzoekend werken van belang

- Kwaliteitsverbetering van het onderwijs:
    - Onderzoekend werken wordt steeds meer gezien als een essentiële factor in het verbeteren van de kwaliteit van het onderwijs. Docenten worden geacht kritisch te reflecteren op hun eigen praktijk, onderzoeksresultaten te gebruiken bij het ontwerpen van onderwijs en nieuwe aanpakken te evalueren. Dit leidt tot een continue verbetering van de onderwijspraktijk en betere leerresultaten voor studenten.
- Aansluiting bij het werkveld:
    - De arbeidsmarkt en de maatschappij zijn voortdurend in ontwikkeling. Onderzoekend werken stelt docenten in staat om op de hoogte te blijven van deze veranderingen en hun onderwijs hierop aan te passen. Door nauwe banden met het werkveld te onderhouden en te onderzoeken wat er speelt, zorgen docenten ervoor dat hun onderwijs relevant en actueel blijft.
- Opleiden van studenten:
    - Docenten die onderzoekend werken, fungeren als rolmodel voor hun studenten. Ze laten zien hoe je kritische vragen kunt stellen, informatie kunt verzamelen en analyseren, en hoe je op basis daarvan tot verbeteringen kunt komen. Studenten leren zo zelf onderzoekende vaardigheden te ontwikkelen, die essentieel zijn in hun toekomstige loopbaan.
- Professionele ontwikkeling van docenten:
    - Onderzoekend werken stimuleert de professionele groei van docenten. Door kritisch te reflecteren op hun eigen handelen, nieuwe kennis op te doen en te experimenteren met nieuwe aanpakken, blijven docenten zich ontwikkelen. Dit draagt bij aan hun professionaliteit en expertise, en vergroot hun tevredenheid in hun werk.
- Problemen oplossen:
    - In de onderwijspraktijk komen docenten voortdurend voor uitdagingen en problemen. Onderzoekend werken geeft hen de tools om deze problemen systematisch aan te pakken. Door de situatie te analyseren, gegevens te verzamelen, mogelijke oplossingen te bedenken en te evalueren, kunnen docenten tot effectieve oplossingen komen.

De interpretatie van onderzoekend werken in het mbo wijkt af van de strikte wetenschappelijke definitie die het doorlopen van de empirische cyclus met methodische grondigheid benadrukt. In de mbo-context ligt de focus meer op praktische relevantie en het verbeteren van de dagelijkse onderwijspraktijk.

- Experimenteren of vernieuwen
- Reflecteren
- Nieuwsgierig (willen) zijn
- Een open houding hebben
- Buiten kaders (willen) denken / patronen (willen) doorbreken / zaken van een afstand (willen) bekijken
- Kritisch (willen) zijn
- Actie uitstellen
- Zoeken naar directe relevantie met (onderwijs)praktijk

### Kenmerken van interventies

De interventies die in het onderzoek zijn bestudeerd, hadden verschillende doelen, waaronder:

- Docentprofessionalisering
- Verhogen van de onderwijskwaliteit
- Onderzoekend werken (expliciet of impliciet)
- Kennisontwikkeling en kenniscirculatie
- Ontwikkeling van een lerende of onderzoekende cultuur
- Vormgeven aan het onderwijsconcept

### Aanbevelingen

Het onderzoek doet een aantal aanbevelingen voor mbo-instellingen en de wetenschap:

- Maak onderzoekend werken een expliciet doel van interventies.
- Zorg voor voldoende tijd en faciliteiten voor onderzoekend werken.
- Stimuleer een onderzoekende houding bij docenten.
- Ondersteun docenten bij het systematisch en cyclisch werken aan onderwijsverbetering.
- Doe onderzoek naar de effectiviteit van verschillende onderzoeksaanpakken in de mbo-praktijk.

### Rol van het practoraat

**Verbinding tussen Onderzoek en Praktijk:**

- Practoraten fungeren als brug tussen de theorie en de praktijk. Ze zorgen ervoor dat wetenschappelijke kennis en inzichten vertaald worden naar concrete toepassingen in het onderwijs.
- Door docentonderzoekers in te zetten die nauw verbonden zijn met de opleidingen, kunnen practoraten direct inspelen op de behoeften en vraagstukken vanuit de onderwijspraktijk.

**Facilitering van Onderzoek:**

- Practoraten bieden docenten de **tijd, ruimte en middelen** om zich te richten op onderzoekend werken.
- Ze ontwikkelen **onderzoeksprogramma's** , begeleiden **onderzoeksprojecten** en organiseren **kenniskringbijeenkomsten** die docenten ondersteunen in hun onderzoekende activiteiten.
- Ze bieden **scholing** aan in onderzoeksmethoden en -vaardigheden, waardoor docenten hun kennis en expertise op dit gebied kunnen vergroten.

**Stimulering van een Onderzoekende Cultuur:**

- Practoraten dragen bij aan het creëren van een **onderzoekende cultuur** binnen de mbo-instelling.
- Ze **inspireren** docenten om kritisch te reflecteren, vragen te stellen en te experimenteren met nieuwe aanpakken.
- Ze faciliteren **kennisdeling** en **samenwerking** tussen docenten, waardoor onderzoekende praktijken breder verspreid worden binnen de organisatie.

**Kennisbenutting en Onderwijsverbetering:**

- Practoraten zorgen ervoor dat de **kennis en inzichten** die uit onderzoek voortkomen, daadwerkelijk **benut** worden voor het verbeteren van het onderwijs.
- Ze ontwikkelen **concrete producten** , zoals lesmaterialen, tools en methoden, die direct toepasbaar zijn in de onderwijspraktijk.

**Uitdagingen:**

- Het is belangrijk dat practoraten **voldoende draagvlak** hebben binnen de mbo-instelling en dat docenten actief betrokken worden bij de onderzoeksprojecten.
- Het vinden van een **balans tussen onderzoek en onderwijs** kan een uitdaging zijn voor docentonderzoekers.
- De **inbedding van de onderzoeksresultaten** in de dagelijkse praktijk van de opleidingen vereist een gerichte aanpak en structurele ondersteuning.

**Conclusie:**

Practoraten kunnen een cruciale rol spelen in het stimuleren en faciliteren van onderzoekend werken binnen mbo-instellingen. Door de verbinding tussen onderzoek en praktijk te versterken, docenten te ondersteunen in hun onderzoekende activiteiten en een onderzoekende cultuur te bevorderen, dragen practoraten bij aan de kwaliteitsverbetering van het onderwijs en de professionalisering van docenten.

### Bronnen

- Auteurs: P. Brouwer, J. Doppenberg, A. Boersma, S. Wagemakers
- Publicatie: Research HvA, 2021
- [Lees PDF](https://research.hva.nl/files/23761665/11_2021_10_Onderzoeksverrichtingen_in_de_praktijk_van_de_mbo_docent.pdf) Dit onderzoek richt zich op de invloed van practoraten op de onderzoeksvaardigheden van mbo-docenten.

## Visie van Deltion

De visie van Deltion is dat onderzoekend werken de kwaliteit en actualiteit van het onderwijs versterkt. Dit wordt bereikt door te werken aan vraagstukken uit de onderwijspraktijk en/of het werkveld met als doel het onderwijs duurzaam te verbeteren en te vernieuwen.

#### Onderzoekend werken binnen Deltion bestaat uit drie elementen:

- Een onderzoekende houding hebben. Dit houdt in dat professionals opmerkzaam, nieuwsgierig, bedachtzaam en kritisch zijn, en kunnen omgaan met onzekerheid.
- Kennis uit eerder onderzoek gebruiken. Dit wordt evidence-informed werken genoemd en omvat kennis uit onderzoek, data en ervaringen van professionals.
- Praktijkgericht onderzoek doen in co-creatie. Dit type onderzoek ontstaat vanuit een praktijkvraagstuk en wordt op een systematische en methodische manier beantwoord, waarbij de opgedane kennis direct bijdraagt aan de verbetering van de praktijk.

De organisatie van onderzoek bij Deltion College vindt plaats via het Onderzoeksplatform.  Dit platform coördineert, verbindt en initieert onderzoeksinitiatieven binnen Deltion. Het platform bestaat uit trekkers van de inhoudelijke thema's, adviseurs en master opgeleide docenten.

Onderzoek vindt plaats binnen vier themagroepen:

- Practoraat Gezondheid en Technologie: Dit practoraat richt zich op de integratie van technologie in de zorg en het opleiden van professionals die hiermee kunnen werken.
- Pedagogiek en Socialisatie: Deze onderzoeksgroep verkent de rol van pedagogiek in het onderwijs en de uitdagingen die docenten hierbij ervaren.
- Onderzoekend werken aan onderwijsverbetering: Dit thema richt zich op het versterken van het onderzoekend vermogen van onderwijsteams om de onderwijskwaliteit te verbeteren.
- Onderzoekswerkplaats Digitaal Bekwaam: Deze werkplaats, gefinancierd door de MBO-raad, richt zich op het vergroten van de digitale bekwaamheid van docenten.

Deltion College streeft naar samenwerking met externe kennispartners, zoals lectoraten, practoraten, universiteiten en bedrijven, om zich zowel inhoudelijk als methodologisch te versterken.  De school wil een eigen profiel op onderzoekend werken ontwikkelen dat uniek is voor het MBO.

### Onderwerpen

- [Onderzoekend werken](#onderzoekend-werken)
- [Visie van Deltion](#visie-van-deltion)
### Pagina's

[Introductie](/zt/introductie)

[Rol van het practoraat](/zt/rol-van-het-practoraat)

[De docentonderzoeker](/zt/de-docentonderzoeker)

[Onderzoekend werken](/zt/onderzoekend-werken)

[Responsief onderwijs](/zt/responsief-onderwijs)

[Zorglogistiek](/zt/zorglogistiek)

[Immersive rooms](/zt/immersive-rooms)

[Datascience](/zt/datascience)

[Links](/zt/links)

[Kwalificatiedossier ICT](/zt/kwalificatiedossier-ict)

[Introductie](/zt/introductie)

[Rol van het practoraat](/zt/rol-van-het-practoraat)

[De docentonderzoeker](/zt/de-docentonderzoeker)

[Onderzoekend werken](/zt/onderzoekend-werken)

[Responsief onderwijs](/zt/responsief-onderwijs)

[Zorglogistiek](/zt/zorglogistiek)

[Immersive rooms](/zt/immersive-rooms)

[Datascience](/zt/datascience)

[Links](/zt/links)

[Kwalificatiedossier ICT](/zt/kwalificatiedossier-ict)

# Technologie en zorg

## Responsief onderwijs

## De rol van practoraten

Practoraten kunnen een aanzienlijke bijdrage leveren aan het vergroten van de responsiviteit van MBO-onderwijs. Bron benadrukt de cruciale functie van practoraten binnen een kennisknooppunt. Door een practoraat op te richten, kan een MBO-instelling, in samenwerking met bedrijven en op basis van haar eigen onderzoeksagenda, onderzoeken welke vragen er leven in de regio en hoe die beantwoord kunnen worden.

**Practoraten fungeren als een brug tussen de onderzoekswereld en de beroepspraktijk** , waardoor kennisdeling tussen onderwijs en het werkveld gestimuleerd wordt. Dit draagt bij aan kwaliteitsverbetering en vernieuwing van het onderwijs, wat essentieel is voor een responsieve onderwijsinstelling.

**Binnen een practoraat werken docenten, studenten en professionals uit het bedrijfsleven samen aan innovatieve en technologisch geavanceerde projecten.** Door studenten en docenten te betrekken bij het formuleren van de onderzoeksvragen, wordt de relevantie van het onderzoek gewaarborgd. Op deze manier ervaren onderwijsteams direct de voordelen van het onderzoek en ontstaan er verbindingen tussen bedrijven en MBO-opleidingen.

**De samenwerking in practoraten draagt bij aan de responsiviteit van het MBO-onderwijs op de volgende manieren:**

- **Snellere reactie op veranderingen:** Door de directe samenwerking met het bedrijfsleven zijn MBO-instellingen beter op de hoogte van de laatste ontwikkelingen en trends in de arbeidsmarkt. Dit stelt hen in staat om sneller te anticiperen op veranderingen en hun onderwijsaanbod aan te passen aan de actuele vraag.
- **Relevanter onderwijsaanbod:** De kennis en ervaring die professionals uit het bedrijfsleven inbrengen, zorgen ervoor dat het onderwijsaanbod beter aansluit op de eisen en verwachtingen van de arbeidsmarkt. Studenten zijn hierdoor beter voorbereid op hun toekomstige beroep.
- **Innovatie en kennisdeling:** Practoraten stimuleren innovatie en kennisdeling tussen onderwijs en bedrijfsleven. Dit leidt tot de ontwikkeling van nieuwe kennis en vaardigheden die relevant zijn voor zowel studenten als professionals.
- **Versterking van de band met de regio:** Practoraten dragen bij aan de versterking van de band tussen MBO-instellingen en de regionale arbeidsmarkt. Dit vergroot de betrokkenheid van bedrijven bij het onderwijs en creëert kansen voor samenwerking op verschillende gebieden.

*Bron:* [*De derde leerweg in het mbo: Responsiviteit voor bedrijven en studenten*](https://www.researchgate.net/profile/Henk-Ritzen/publication/355941198_De_derde_leerweg_in_het_mbo_Responsiviteit_voor_bedrijven_en_studenten_white_paper/links/618544ab3c987366c32e02a1/De-derde-leerweg-in-het-mbo-Responsiviteit-voor-bedrijven-en-studenten-white-paper.pdf) *; H. Ritzen, ResearchGate, 2020*

## De rol van practoraten bij hybride leeromgevingen

- **Kennisbrug tussen onderwijs en werkveld:** Practoraten fungeren als een brug tussen de kennis en expertise van het MBO en de praktijk van het werkveld. Ze kunnen docenten en studenten betrekken bij het identificeren van relevante onderzoeksvragen die voortkomen uit de beroepspraktijk. Deze kennisuitwisseling kan waardevolle input leveren voor het ontwerp van hybride leeromgevingen.
- **Ontwikkelen van innovatieve praktijken:** Practoraten richten zich op het ontwikkelen en delen van innovatieve, creatieve en technologisch vernieuwende praktijken in samenwerking met het beroepenveld, docenten en studenten. Deze focus op innovatie kan leiden tot nieuwe inzichten en benaderingen die bruikbaar zijn voor het ontwerp van hybride leeromgevingen.
- **Bevorderen van samenwerking:** Practoraten stimuleren samenwerking tussen MBO-instellingen en het bedrijfsleven. Ze kunnen een platform bieden voor co-creatie en co-makership, waarbij beide partijen samenwerken aan het ontwerp en de implementatie van hybride leeromgevingen.
- **Versterken van de regionale inbedding:** Practoraten spelen een rol in het verbinden van MBO-instellingen met de regionale economie en het stimuleren van kennisontwikkeling in de regio. Deze regionale focus kan leiden tot de ontwikkeling van hybride leeromgevingen die specifiek zijn afgestemd op de behoeften en kansen van de regio.

*Bron: Artikel in* [*Pedagogischestudien.nl*](https://pedagogischestudien.nl/article/view/13743/19720)

### Onderwerpen

- [Responsief onderwijs](#responsief-onderwijs)
- [De rol van practoraten](#de-rol-van-practoraten)
- [De rol van practoraten bij hybride leeromgevingen](#de-rol-van-practoraten-bij-hybride-leeromgevingen)
### Pagina's

[Introductie](/zt/introductie)

[Rol van het practoraat](/zt/rol-van-het-practoraat)

[De docentonderzoeker](/zt/de-docentonderzoeker)

[Onderzoekend werken](/zt/onderzoekend-werken)

[Responsief onderwijs](/zt/responsief-onderwijs)

[Zorglogistiek](/zt/zorglogistiek)

[Immersive rooms](/zt/immersive-rooms)

[Datascience](/zt/datascience)

[Links](/zt/links)

[Kwalificatiedossier ICT](/zt/kwalificatiedossier-ict)

[Introductie](/zt/introductie)

[Rol van het practoraat](/zt/rol-van-het-practoraat)

[De docentonderzoeker](/zt/de-docentonderzoeker)

[Onderzoekend werken](/zt/onderzoekend-werken)

[Responsief onderwijs](/zt/responsief-onderwijs)

[Zorglogistiek](/zt/zorglogistiek)

[Immersive rooms](/zt/immersive-rooms)

[Datascience](/zt/datascience)

[Links](/zt/links)

[Kwalificatiedossier ICT](/zt/kwalificatiedossier-ict)

# Technologie en zorg

## Zorglogistiek

## Zorglogistiek in het mbo

**Context:**

- De MBO Raad signaleerde begin 2019 een groeiende vraag naar professionals in de zorglogistiek.
- Zorginstellingen worden geconfronteerd met de eis om kwalitatief hoogwaardige zorg te leveren tegen optimale kosten, wat de behoefte aan efficiënte zorgprocessen vergroot.
- Expertise op het gebied van zorglogistiek is schaars in zorginstellingen.

**Initiatieven:**

- Om de kennis van docenten te vergroten werden er **drie online masterclasses** georganiseerd tussen januari en maart 2021.
- De masterclasses behandelden onderwerpen als goederenlogistiek, patiëntenlogistiek en de efficiëntieparadox, met gebruik van casussen en praktijkvoorbeelden.
- Een **keuzedeel "Zorglogistiek"** is in ontwikkeling om mbo-studenten praktische kennis en vaardigheden bij te brengen op het gebied van zorglogistiek.
- Dit keuzedeel wordt ontwikkeld in samenwerking met drie ROC's (ROC Nijmegen, ROC Rivor en het Graafschap College) en het lectoraat Logistiek &amp; Allianties van de HAN.
- Het keuzedeel is in eerste instantie gericht op mbo-studenten van niveau 4, maar er wordt ook gekeken naar de toepasbaarheid voor werkenden en werkzoekenden.

**Conclusie:**

De integratie van zorglogistiek in het mbo-onderwijs is een belangrijk initiatief om tegemoet te komen aan de groeiende vraag naar professionals in dit vakgebied. De masterclasses en het keuzedeel Zorglogistiek dragen bij aan het vergroten van de kennis en vaardigheden van zowel docenten als studenten. De samenwerking tussen mbo en hbo wordt versterkt door deze initiatieven, wat de kwaliteit van het onderwijs en de aansluiting op de arbeidsmarkt ten goede komt.

### Bronnen

- Auteurs: L. Okkerman, R. Westerman, S. Wensink, D. Moeke
- Publicatie: ResearchGate, 2021
- [Lees PDF](https://www.researchgate.net/profile/Dennis-Moeke/publication/352735551_Zorglogistiek_in_het_mbo/links/60d57fb1458515d6fbd71ced/Zorglogistiek-in-het-mbo.pdf)

## Relatie met Technologie

De relatie tussen zorglogistiek en zorgtechnologie is sterk, omdat zorgtechnologie een essentiële rol speelt bij het verbeteren en ondersteunen van zorglogistieke processen. Hier zijn enkele belangrijke manieren waarop ze met elkaar verbonden zijn:

1. Optimalisatie van processen Zorglogistiek richt zich op het stroomlijnen van zorgprocessen, zoals de planning van zorgverleners, patiëntenstromen en materiaalbeheer. Zorgtechnologie, zoals elektronische patiëntendossiers (EPD's), geavanceerde planningssystemen en telemonitoring, helpt om deze processen efficiënter en nauwkeuriger te laten verlopen. Bijvoorbeeld, technologie kan real-time gegevens over bedbezetting, patiëntverplaatsingen en de status van medische apparatuur leveren, waardoor zorglogistieke beslissingen beter en sneller kunnen worden genomen.
2. Automatisering en gegevensbeheer Zorgtechnologie maakt automatisering en het beheer van grote hoeveelheden data mogelijk, wat essentieel is voor zorglogistiek. Denk aan systemen die automatisch de voorraad medische hulpmiddelen beheren, of sensoren die bijhouden waar apparatuur zich bevindt. Hierdoor kunnen zorgorganisaties hun logistiek veel efficiënter inrichten en verspilling minimaliseren. Het gebruik van data-analyse en kunstmatige intelligentie kan ook helpen bij het voorspellen van toekomstige zorgvraag, waardoor logistieke processen proactief kunnen worden verbeterd.
3. Verbetering van communicatie en coördinatie Zorglogistiek vereist vaak nauwkeurige coördinatie tussen verschillende afdelingen en professionals binnen de zorg. Zorgtechnologie, zoals communicatiesystemen voor zorgteams en mobiele apps voor zorgmedewerkers, faciliteert snelle en efficiënte communicatie, waardoor vertragingen in de zorgprocessen worden verminderd. Deze systemen zorgen ervoor dat het zorgpersoneel snel kan reageren op wijzigingen, bijvoorbeeld bij de planning van operaties of het toewijzen van bedden, wat zorgt voor een betere doorstroming van patiënten.

### Conclusie

Zorgtechnologie fungeert als de "motor" die zorglogistieke processen ondersteunt en optimaliseert. Zonder technologie zouden logistieke processen in de zorg veel trager en minder efficiënt verlopen, terwijl moderne technologieën het mogelijk maken om zorgprocessen sneller, nauwkeuriger en goedkoper uit te voeren.

### Bronnen

- HealthTech Solutions - Hospital Supply Chain Challenges &amp; How Tech Can Help | HealthTech Magazine | [healthtechmagazine.net](https://healthtechmagazine.net/article/2022/02/solving-supply-chain-strain-healthcare-and-hospitals-can-use-tech-help-perfcon)
- GHX North America - Future of Healthcare Supply Chains: An In-Depth Analysis | GHX | [ghx.com](https://www.ghx.com/the-healthcare-hub/supply-chain-future-healthcare/)
- MDPI - Assessing the Impact of Healthcare 4.0 Technologies on Healthcare Supply Chain Management: A Multi-Criteria Evaluation Framework | [mdpi.com](https://www.mdpi.com/2305-6290/8/2/44)
- SpringerLink - Healthcare Logistics and Digital Transformation | SpringerLink | [link.springer.com](https://link.springer.com/chapter/10.1007/978-981-99-1818-8_13)
- FedEx - How Technology Is Shaping The Future Of Healthcare Logistics | [fedexbusinessinsights.com](https://fedexbusinessinsights.com/technologies-shaping-the-future-of-healthcare-logistics/)

### Onderwerpen

- [Zorglogistiek](#zorglogistiek)
- [Zorglogistiek in het mbo](#zorglogistiek-in-het-mbo)
- [Relatie met Technologie](#relatie-met-technologie)
### Pagina's

[Introductie](/zt/introductie)

[Rol van het practoraat](/zt/rol-van-het-practoraat)

[De docentonderzoeker](/zt/de-docentonderzoeker)

[Onderzoekend werken](/zt/onderzoekend-werken)

[Responsief onderwijs](/zt/responsief-onderwijs)

[Zorglogistiek](/zt/zorglogistiek)

[Immersive rooms](/zt/immersive-rooms)

[Datascience](/zt/datascience)

[Links](/zt/links)

[Kwalificatiedossier ICT](/zt/kwalificatiedossier-ict)

[Introductie](/zt/introductie)

[Rol van het practoraat](/zt/rol-van-het-practoraat)

[De docentonderzoeker](/zt/de-docentonderzoeker)

[Onderzoekend werken](/zt/onderzoekend-werken)

[Responsief onderwijs](/zt/responsief-onderwijs)

[Zorglogistiek](/zt/zorglogistiek)

[Immersive rooms](/zt/immersive-rooms)

[Datascience](/zt/datascience)

[Links](/zt/links)

[Kwalificatiedossier ICT](/zt/kwalificatiedossier-ict)

# Technologie en zorg

## Immersive rooms

## Stappenplan Immersive room

1. Ruimte-analyse en Planning
2. Projector Keuze en Installatie
3. Software voor Projectiemapping
4. Content Creatie
5. Interactiviteit toevoegen (optioneel)
6. Testen en Fijn Afstellen
7. Presentatie en Onderhoud
8. Kosten

## 1. Ruimte-analyse en Planning

- Ruimte indeling: Meet de grootte van de muren waarop je wilt projecteren. Dit helpt bij het bepalen van de resolutie en positionering van de projectoren.
- Projectieoppervlakken: Zorg ervoor dat de muren egaal zijn en geschikt voor projectie (een lichte of matte kleur werkt het best).
- Zithoek: Bepaal waar de kijkers zich bevinden om ervoor te zorgen dat alle hoeken van de projecties duidelijk zichtbaar zijn.

## 2. Projector Keuze en Installatie

- Projector-specificaties: Kies projectoren die voldoende helderheid (lumen) en resolutie hebben om scherpe beelden weer te geven, ook in de ruimtegrootte waarin je werkt.
- Positionering: Monteer de projectoren op de juiste afstand en hoogte zodat ze de muren volledig kunnen bestrijken zonder schaduw of vervorming.
- Kalibratie en Uitlijning: Zorg ervoor dat de projecties naadloos overgaan van de ene muur naar de andere zonder zichtbare randen of vervormingen. Gebruik eventueel edge-blending software voor een vloeiende overgang tussen projectoren.

## 3. Software voor Projectiemapping

- Projectiemapping: Gebruik gespecialiseerde software zoals [Resolume Arena](https://resolume.com/) , [MadMapper](https://madmapper.com/) , of [TouchDesigner](https://derivative.ca/) om de projecties nauwkeurig op de muren te mappen. Deze software stelt je in staat om de output van elke projector precies op de gewenste muur te plaatsen.
- Synchronisatie van projectoren: De projectoren moeten gesynchroniseerd worden om ervoor te zorgen dat de beelden op alle muren gelijk lopen en geen vertraging hebben.

## 4. Content Creatie

- 3D-modellen en omgevingen: Omdat je een immersive ervaring wilt creëren, kun je content ontwerpen in 3D software zoals [Blende](https://www.blender.org/) , Maya, of Cinema 4D. Dit stelt je in staat om een realistische, interactieve omgeving te ontwikkelen.
- Panoramische of omgevingsvideo's: Als je video gebruikt, moet deze panorama- of surround-video zijn, waarbij de content rondom de kijker beweegt en meeslepend aanvoelt.
- Aanpassing aan de muren: Creëer de content in een formaat dat geschikt is voor de verhoudingen en indelingen van de 3 muren. Dit kan betekenen dat je een breed panoramisch canvas gebruikt dat over alle muren loopt, of je maakt verschillende video's voor elke muur.

## 5. Interactiviteit toevoegen (optioneel)

- Bewegingssensoren: Voeg interactiviteit toe met bewegingssensoren zoals Kinect of Leap Motion. Hiermee kunnen gebruikers interactie hebben met de projectie, zoals door bewegingen te maken die reageren op de content.
- Geluidseffecten: Voeg surround sound of directional audio toe om de immersieve ervaring verder te versterken.

## 6. Testen en Fijn Afstellen

- Test de content op de projectoren en zorg ervoor dat alles correct wordt weergegeven, inclusief synchronisatie, helderheid en kleurconsistentie.
- Fijn afstellen van de projectiemapping om eventuele kleine aanpassingen te maken.

## 7. Presentatie en Onderhoud

- Zorg ervoor dat de projectoren goed onderhouden worden en dat de software up-to-date blijft voor de beste ervaring.
- Overweeg het toevoegen van automatiseringsopties om de installatie gemakkelijk op te starten of aan te passen voor herhaaldelijk gebruik.

## 8. Kosten

Hieronder zijn de kosten voor de apparatuur die nodig is om een 'proof of concept' te maken t.a.v. het ontwikkelen van zelfgemaakte content voor een immsersive omgeving:

- Immersive room aanwezig met beamers
- Ultraleap Leap Motion Controller 2 XR Enterprise Edition

### Onderwerpen

- [Immersive rooms](#immersive-rooms)
- [Stappenplan Immersive room](#stappenplan-immersive-room)
- [1. Ruimte-analyse en Planning](#1.-ruimte-analyse-en-planning)
- [2. Projector Keuze en Installatie](#2.-projector-keuze-en-installatie)
- [3. Software voor Projectiemapping](#3.-software-voor-projectiemapping)
- [4. Content Creatie](#4.-content-creatie)
- [5. Interactiviteit toevoegen (optioneel)](#5.-interactiviteit-toevoegen-(optioneel))
- [6. Testen en Fijn Afstellen](#6.-testen-en-fijn-afstellen)
- [7. Presentatie en Onderhoud](#7.-presentatie-en-onderhoud)
- [8. Kosten](#8.-kosten)
### Pagina's

[Introductie](/zt/introductie)

[Rol van het practoraat](/zt/rol-van-het-practoraat)

[De docentonderzoeker](/zt/de-docentonderzoeker)

[Onderzoekend werken](/zt/onderzoekend-werken)

[Responsief onderwijs](/zt/responsief-onderwijs)

[Zorglogistiek](/zt/zorglogistiek)

[Immersive rooms](/zt/immersive-rooms)

[Datascience](/zt/datascience)

[Links](/zt/links)

[Kwalificatiedossier ICT](/zt/kwalificatiedossier-ict)

[Introductie](/zt/introductie)

[Rol van het practoraat](/zt/rol-van-het-practoraat)

[De docentonderzoeker](/zt/de-docentonderzoeker)

[Onderzoekend werken](/zt/onderzoekend-werken)

[Responsief onderwijs](/zt/responsief-onderwijs)

[Zorglogistiek](/zt/zorglogistiek)

[Immersive rooms](/zt/immersive-rooms)

[Datascience](/zt/datascience)

[Links](/zt/links)

[Kwalificatiedossier ICT](/zt/kwalificatiedossier-ict)

### Onderwerpen
### Pagina's

[Introductie](/zt/introductie)

[Rol van het practoraat](/zt/rol-van-het-practoraat)

[De docentonderzoeker](/zt/de-docentonderzoeker)

[Onderzoekend werken](/zt/onderzoekend-werken)

[Responsief onderwijs](/zt/responsief-onderwijs)

[Zorglogistiek](/zt/zorglogistiek)

[Immersive rooms](/zt/immersive-rooms)

[Datascience](/zt/datascience)

[Links](/zt/links)

[Kwalificatiedossier ICT](/zt/kwalificatiedossier-ict)

[Introductie](/zt/introductie)

[Rol van het practoraat](/zt/rol-van-het-practoraat)

[De docentonderzoeker](/zt/de-docentonderzoeker)

[Onderzoekend werken](/zt/onderzoekend-werken)

[Responsief onderwijs](/zt/responsief-onderwijs)

[Zorglogistiek](/zt/zorglogistiek)

[Immersive rooms](/zt/immersive-rooms)

[Datascience](/zt/datascience)

[Links](/zt/links)

[Kwalificatiedossier ICT](/zt/kwalificatiedossier-ict)

# Technologie en zorg

## Links

#### [CoSpaces Edu](https://www.cospaces.io/)

Dit is een online platform waarmee studenten hun eigen interactieve 3D-inhoud kunnen maken, inclusief 360°-rondleidingen, verhalen, tentoonstellingen, games en simulaties.** Studenten kunnen deze creaties in virtual reality (VR) of augmented reality (AR) bekijken.

#### Immersive rooms

- Projection mapping software
    - [mapmap](https://mapmapteam.github.io/)
    - [madmapper](https://madmapper.com/education) en [voorbeeld](https://www.youtube.com/watch?v=CWAuIGy3Hpc)
    - [Lidar tracking](https://www.youtube.com/watch?v=DI_8PBY-zzU)

#### Internet of Things

* [Keuzedeel IoT bij steamvidz](https://steamvidz.nl/overzicht-mbo/)

### Onderwerpen

- [Links](#links)
### Pagina's

[Introductie](/zt/introductie)

[Rol van het practoraat](/zt/rol-van-het-practoraat)

[De docentonderzoeker](/zt/de-docentonderzoeker)

[Onderzoekend werken](/zt/onderzoekend-werken)

[Responsief onderwijs](/zt/responsief-onderwijs)

[Zorglogistiek](/zt/zorglogistiek)

[Immersive rooms](/zt/immersive-rooms)

[Datascience](/zt/datascience)

[Links](/zt/links)

[Kwalificatiedossier ICT](/zt/kwalificatiedossier-ict)

[Introductie](/zt/introductie)

[Rol van het practoraat](/zt/rol-van-het-practoraat)

[De docentonderzoeker](/zt/de-docentonderzoeker)

[Onderzoekend werken](/zt/onderzoekend-werken)

[Responsief onderwijs](/zt/responsief-onderwijs)

[Zorglogistiek](/zt/zorglogistiek)

[Immersive rooms](/zt/immersive-rooms)

[Datascience](/zt/datascience)

[Links](/zt/links)

[Kwalificatiedossier ICT](/zt/kwalificatiedossier-ict)

## Algemene verschillen niveau 3 en 4

## Specifieke Kerntaken en Werkprocessen: ICT Support Technician vs. ICT System Engineer

De bronnen, met name "ICT support technician.pdf" en "ICT system engineer.pdf", bieden gedetailleerde informatie over de kerntaken en werkprocessen die ICT support technicians en ICT system engineers onderscheiden. Hieronder volgt een vergelijking:

**ICT Support Technician (MBO niveau 3):**

- **Focus op gebruikersondersteuning:** De primaire taak is het bieden van directe ondersteuning aan gebruikers bij problemen met ICT-systemen en apparaten.
- **Uitvoerende rol:** Werkt volgens vastgestelde procedures en instructies.

**ICT System Engineer (MBO niveau 4):**

- **Focus op ontwerp, ontwikkeling en beheer van ICT-systemen:** Heeft een bredere rol dan een support technician en is meer betrokken bij complexe taken.
- **Proactieve en analytische rol:** Signaleert potentiële problemen en lost deze op voordat ze escaleren. Ontwikkelt oplossingen voor complexe vraagstukken.

**Belangrijkste verschillen:**

- **Complexiteit van taken:** System engineers werken aan complexere taken met een hoger afbreukrisico.
- **Zelfstandigheid:** System engineers werken zelfstandiger en proactiever.
- **Diepgang van kennis:** System engineers hebben een diepere kennis van ICT-systemen en -processen.
- **Adviserende rol:** System engineers hebben een adviserende rol naar opdrachtgevers en collega's.

**Overeenkomsten:**

- Beide rollen vereisen een sterke kennis van ICT-infrastructuur en -beveiliging.
- Beide rollen vereisen goede communicatie- en probleemoplossende vaardigheden.

## Verschillen tussen ICT Systemengineer en ICT Support Technician in B1-K3-W1

#### B1-K3-W1

"Adviseert over en configureert applicaties", is een belangrijk onderdeel binnen het kwalificatiedossier voor zowel ICT support technicians als ICT system engineers.

### ICT Support Technician:

- De focus ligt op het **configureren van software/applicaties** op diverse platformen voor standalone- of netwerkgebruik.
- **Installeert applicaties indien nodig** , voert technische installaties uit en stelt gegevens en voorkeuren in voor gebruikers.
- **Test de werking na configuratie** , lokaliseert fouten en probeert deze op te lossen.
- **Escaleert problemen** naar de leidinggevende wanneer deze niet opgelost kunnen worden.
- **Adviseert klanten/opdrachtgevers** over het gebruik of aanpassingen van software/applicaties.
- Communiceert over eisen, wensen en voorgestelde veranderingen.
- Volgt in principe **standaardwerkwijzen, richtlijnen, procedures en/of bedrijfsafspraken** .

### ICT Systemengineer:

- Heeft een **bredere rol** en adviseert klanten/opdrachtgevers ook over de **aanschaf van nieuwe software/applicaties** .
- Moet **proactief zorgen voor de stabiliteit en continuïteit van applicaties** .
- Heeft te maken met een **grotere diversiteit aan werkzaamheden, werkomgevingen en vragen** van klanten/opdrachtgevers, wat het werk complexer maakt.
- Beschikt over **meer analytische vaardigheden** en combineert kennis van bestaande en nieuwe applicaties om tot een integraal advies te komen.
- **Spoort proactief problemen op** in de prestaties en veiligheid van applicaties.
- Doet **voorstellen ter verbetering** van de prestaties of veiligheid van applicaties.

**Samengevat:**

- De ICT support technician heeft een meer uitvoerende rol en focust op het configureren en onderhouden van bestaande applicaties.
- De ICT systemengineer heeft een bredere, meer adviserende rol en is betrokken bij de aanschaf, het ontwerp en de verbetering van applicaties.

## Skillset ICT system engineer (niv. 4)

## Benodigde Skills voor B1-K3-W1: ICT System Engineer

Om succesvol aan de slag te kunnen gaan met onderdeel B1-K3-W1, "Adviseert over en configureert applicaties", binnen de kwalificatie ICT System Engineer, dient een student over een aantal essentiële skills te beschikken. Deze skills worden in de bronnen beschreven en omvatten:

**1. Technische Kennis en Vaardigheden:**

- **Kennis van software/applicaties:** De student moet bekend zijn met gangbare software die draait op diverse platformen, voor zowel standalone- als netwerkgebruik. Dit omvat kennis van **open source en closed source software** , evenals van **(open) standaarden** .
- **Configuratievaardigheden:** De student moet software/applicaties op de juiste manier kunnen configureren voor verschillende platformen. Dit vereist **technisch inzicht** om applicaties correct in te stellen en eventuele configuratiefouten op te lossen.
- **Installatievaardigheden:** In sommige gevallen moet de student applicaties ook kunnen installeren. Dit omvat de **technische installatie** en het instellen van gegevens en voorkeuren voor gebruikers.
- **Testvaardigheden:** Na de configuratie (en eventuele installatie) moet de student de werking van de applicatie kunnen testen. Dit omvat het **lokaliseren van fouten** en het **oplossen** van deze fouten.
- **Probleemoplossend vermogen:** De student moet in staat zijn om **problemen te analyseren** en **oplossingen te vinden** voor problemen die zich voordoen tijdens de configuratie, installatie of het gebruik van applicaties.
- **Kennis van procedures:** De student moet bekend zijn met de relevante **procedures** voor het configureren en installeren van applicaties. Dit omvat het werken volgens **richtlijnen en handleidingen** .

**2. Adviesvaardigheden:**

- **Klantgerichtheid:** De student moet in staat zijn om de **eisen en wensen** van de klant/opdrachtgever te inventariseren en te begrijpen. Dit vereist goede **communicatievaardigheden** om effectief met klanten te kunnen overleggen.
- **Analytisch vermogen:** De student moet in staat zijn om de behoeften van de klant te vertalen naar een passende software/applicatie. Dit vereist **systematisch en logisch denken** om tot de juiste oplossing te komen.
- **Adviserend vermogen:** De student moet in staat zijn om de klant/opdrachtgever te **adviseren** over de meest geschikte software/applicatie. Dit omvat het adviseren over zowel bestaande als **nieuwe applicaties** .
- **Overtuigingskracht:** De student moet zijn/haar advies op een **duidelijke en overtuigende** manier kunnen overbrengen aan de klant/opdrachtgever.

**3. Algemene Vaardigheden:**

- **Zelfstandigheid:** De student moet in staat zijn om zelfstandig te werken en beslissingen te nemen binnen de gestelde kaders.
- **Verantwoordelijkheidsgevoel:** De student is verantwoordelijk voor het correct en tijdig opleveren van het werk.
- **Samenwerking:** De student moet in staat zijn om samen te werken met collega's en externe deskundigen.
- **Communicatie:** De student moet zowel mondeling als schriftelijk effectief kunnen communiceren met collega's, klanten en leidinggevenden.
- **Leergierigheid:** De student moet bereid zijn om continu te leren en nieuwe kennis en vaardigheden te ontwikkelen, gezien de snelle ontwikkelingen in het ICT-vakgebied.

**Aanvullende Informatie:**

De bronnen benadrukken dat een ICT System Engineer, in tegenstelling tot een ICT Support Technician, ook een adviserende rol heeft met betrekking tot de aanschaf van nieuwe software/applicaties. Dit vereist een bredere kennis van de markt en de beschikbare oplossingen.

## Lesprogramma ICT System Engineer

Hier is een opzet voor een 8-weeks lesprogramma voor B1-K3-W1, gericht op het ontwikkelen van de benodigde kennis, vaardigheden en gedragingen voor "Adviseert over en configureert applicaties." Dit programma houdt rekening met de ontwerpprincipes, zoals de integratie van soft skills, flexibiliteit, en tijds- en plaatsonafhankelijke leermogelijkheden.

### **Week 1: Introductie en Basiskennis Applicatiebeheer**

- **Theorie** : Introductie in applicatiebeheer, basiskennis over software en omgevingen (on-premise, SaaS, PaaS).
- **Soft Skills** : Plannen en organiseren, communicatie (focus op helder uitleggen van basisconcepten).
- **Praktijk** : Basisconfiguraties instellen en introductie in verschillende platforms (Windows, Linux, cloud-gebaseerd).
- **Flexibiliteit** : Studenten kunnen verdiepingsmateriaal bekijken over de verschillen tussen SaaS- en on-premise omgevingen.
- **Evaluatie en reflectie** : Reflecteren op eigen planning en leerstijl, feedback van docent en peers op communicatie.

### **Week 2: Klantgerichte Adviesvaardigheden en Analyseren van Klantbehoeften**

- **Theorie** : Inzicht in klantbehoeften, eisen en wensenanalyse, belang van klantgerichtheid en dienstverlenend werken.
- **Soft Skills** : Empathisch vermogen en klantgerichtheid, analytisch vermogen.
- **Praktijk** : Analyseren van casestudy's waarin klantbehoeften worden vastgelegd. Simulatie-oefeningen in gesprekken met "klanten."
- **Flexibiliteit** : Optionele verdieping op klantgericht werken in diverse branches.
- **Evaluatie en reflectie** : Studenten presenteren hun klantanalyse aan de groep voor feedback.

### **Week 3: Applicatieconfiguratie en Oplossingsgericht Werken**

- **Theorie** : Basisprincipes van applicatieconfiguratie en probleemoplossende strategieën.
- **Soft Skills** : Probleemoplossend vermogen, analytisch vermogen.
- **Praktijk** : Oefenen met configuratieproblemen (zoals instellingen aanpassen en foutopsporing). Studententeams lossen problemen samen op.
- **Flexibiliteit** : Extra uitdagingen voor snelle leerders in complexe configuraties en foutoplossing.
- **Evaluatie en reflectie** : Studenten reflecteren op de stappen die ze hebben doorlopen om tot oplossingen te komen.

### **Week 4: Documentatie en Communicatievaardigheden**

- **Theorie** : Inzicht in documentatievereisten en effectief schriftelijk communiceren in IT.
- **Soft Skills** : Communicatie (schriftelijk), plannen en organiseren.
- **Praktijk** : Studenten oefenen met documenteren van configuratiestappen en schrijven van duidelijke instructies voor gebruikers.
- **Flexibiliteit** : Verdere verdieping in het schrijven van technische documentatie.
- **Evaluatie en reflectie** : Feedback op documentatieskills en presentatie van een zelfgemaakt stappenplan aan de klas.

### **Week 5: Testen en Verifiëren van Applicaties**

- **Theorie** : Testmethodes voor applicaties, checks voor betrouwbaarheid en functionaliteit.
- **Soft Skills** : Plannen en organiseren, analytisch vermogen.
- **Praktijk** : Testopdrachten waarbij studenten applicaties configureren en testen, met een focus op foutopsporing en betrouwbaarheid.
- **Flexibiliteit** : Optionele tests met meer complexe applicaties of extra casussen.
- **Evaluatie en reflectie** : Studenten documenteren testresultaten en bespreken verbeterpunten.

### **Week 6: Klantgerichte Communicatie en Presentatievaardigheden**

- **Theorie** : Inzicht in klantgericht communiceren en presenteren.
- **Soft Skills** : Klantgerichtheid, empathisch vermogen, communicatie (verbaal).
- **Praktijk** : Rollenspellen met klantensituaties waarbij studenten oplossingen en advies presenteren.
- **Flexibiliteit** : Verdieping mogelijk in specifieke sectoren en klanttypes.
- **Evaluatie en reflectie** : Feedback en reflectie over de communicatie- en presentatievaardigheden.

### **Week 7: Verdieping en Specialisatie**

- **Theorie** : Studenten kiezen een toepassingsgebied of specialisatie (bijvoorbeeld beveiligingsconfiguratie, cloudbeheer, gebruikerservaring).
- **Soft Skills** : Analytisch vermogen, probleemoplossend vermogen.
- **Praktijk** : Zelfstandig project waarbij studenten een complexere configuratie of adviescase aanpakken.
- **Flexibiliteit** : Ruimte voor versnellen of verdiepen in een geselecteerd thema.
- **Evaluatie en reflectie** : Studenten delen voortgang met de groep en krijgen feedback op hun specialisatieproject.

### **Week 8: Eindpresentatie en Evaluatie**

- **Summatieve toetsing** : Studenten presenteren hun advies en configuratieproject aan de groep of een panel van docenten.
- **Reflectie en terugblik** : Evaluatie van het gehele leerproces met docenten en klasgenoten.
- **Soft Skills** : Alle geleerde soft skills (analytisch, communicatie, klantgerichtheid, enz.).
- **Praktijk** : Eindproject afronden en presenteren.
- **Evaluatie en reflectie** : Studenten reflecteren op hun persoonlijke leerdoelen en ontwikkeling tijdens de module.

### Toetsing en Evaluatie

- **Formatief** : Wekelijkse feedback op opdrachten en oefeningen.
- **Summatief** : Eindpresentatie en verslag met beoordeling op zowel technische als soft skills.

### Opmerkingen

- **Tijd- en plaatsonafhankelijk** : Video's, casussen en opdrachten beschikbaar op een leerplatform.
- **Samenwerking met andere opleidingen** : Cross-overs met bijvoorbeeld klantenservice, communicatie, en data-analyse voor bredere vaardigheden.

Dit programma biedt een evenwichtige opbouw van theorie en praktijk, met aandacht voor de combinatie van technische vaardigheden en soft skills. Het biedt ruimte voor versnelling, verdieping en toepassing van wat geleerd is in een praktische en flexibele context.

## Lesinvulling week 1

In de eerste week ligt de nadruk op het opbouwen van basiskennis over applicatiebeheer en het ontwikkelen van soft skills zoals plannen en organiseren en communicatie. Met deze doelen in gedachten stel ik de volgende opdrachten voor die passen bij de 8 lesuren en 1,5 uur thuiswerk.

### **Week 1: Opdrachten en Activiteiten**

#### **Lesuur 1-2: Introductie in Applicatiebeheer**

1. **Mini-college over Applicatiebeheer** (45 minuten)
    - **Inhoud** : De docent geeft een overzicht van applicatiebeheer, inclusief de rol van on-premise, SaaS, en PaaS omgevingen. Basiselementen van configuratie en onderhoud worden besproken.
    - **Doel** : Studenten krijgen inzicht in wat applicatiebeheer inhoudt en waarom dit belangrijk is.
2. **Klassikale Discussie** (45 minuten)
    - **Inhoud** : Studenten bespreken de verschillen tussen on-premise en cloudgebaseerde applicaties en delen hun voorkennis en vragen.
    - **Doel** : Actief luisteren, mondeling communiceren, en voorkennis activeren.

#### **Lesuur 3-4: Basisconfiguratie-opdracht en Werkplekopzet**

3. **Praktijkopdracht: Basisconfiguratie** (45 minuten)
    - **Opdracht** : Studenten configureren een eenvoudige softwaretoepassing (bijvoorbeeld een tekstverwerker of een e-mailprogramma) op een lokaal systeem. De configuratie-instructies worden door de docent verstrekt.
    - **Doel** : Basisvaardigheden ontwikkelen in applicatiebeheer en werken volgens instructies.
4. **Reflectie en Plannen** (45 minuten)
    - **Opdracht** : Studenten maken een plan van aanpak voor de week, inclusief leerdoelen en tijdsplanning.
    - **Doel** : Plannen en organiseren oefenen, zich voorbereiden op komende lessen en opdrachten.

#### **Lesuur 5-6: Introductie in Standaardprocedures en Documenteren**

5. **Oefening: Instructie lezen en toepassen** (45 minuten)
    - **Opdracht** : Studenten lezen een eenvoudige handleiding voor het instellen van een applicatie en volgen de stappen.
    - **Doel** : Leren werken met vakgerichte instructies en procedures, en nauwkeurig werken.
6. **Documentatie-opdracht** (45 minuten)
    - **Opdracht** : Studenten schrijven een korte documentatie van hun configuratieproces, waarin ze elke stap omschrijven alsof het voor een eindgebruiker is.
    - **Doel** : Schriftelijke communicatievaardigheden ontwikkelen en oefenen met documentatie.

#### **Lesuur 7-8: Kennis en Begripstoets en Rollenspel**

7. **Quiz: Basiskennis Applicatiebeheer** (45 minuten)
    - **Inhoud** : Een korte quiz over de behandelde stof (verschillende applicatieomgevingen, basisconfiguraties, en standaardprocedures).
    - **Doel** : Studenten testen hun basiskennis en identificeren aandachtspunten voor verdere studie.
8. **Rollenspel: Communicatie en Klantgerichte Inleiding** (45 minuten)
    - **Opdracht** : In tweetallen oefenen studenten het uitleggen van de basisconfiguratie aan een "klant" zonder technische achtergrond.
    - **Doel** : Verbaal communiceren en het omzetten van technische informatie naar begrijpelijke taal voor de gebruiker.

### **Thuisopdracht (1,5 uur)**

1. **Korte Reflectie en Planning voor Week 2**
    - **Opdracht** : Studenten schrijven een reflectie over hun ervaring in week 1 en noteren de vaardigheden en kennis die ze verder willen ontwikkelen. Ze bereiden ook vragen voor over de onderwerpen waar ze meer over willen leren.
    - **Doel** : Zelfreflectie stimuleren en voorbereiden op het vervolg.
2. **Extra Oefening: Verkenning van Cloudtoepassingen**
    - **Opdracht** : Studenten zoeken online naar drie voorbeelden van SaaS-applicaties die ze interessant vinden en noteren wat ze denken dat de voordelen en uitdagingen zijn voor bedrijven die deze applicaties gebruiken.
    - **Doel** : Zelfstandig kennis verdiepen en inzicht krijgen in toepassingen van cloudgebaseerde oplossingen.

### **Tijdsindeling voor Week 1**

| **Lesactiviteit**               | **Lesuren**   | **Doel**                                    |
|---------------------------------|---------------|---------------------------------------------|
| Introductie in Applicatiebeheer | 1-2           | Basiskennis en mondelinge communicatie      |
| Praktijkopdracht en planning    | 3-4           | Basisconfiguratie en plannen                |
| Instructie en documentatie      | 5-6           | Documentatie en werken met procedures       |
| Quiz en rollenspel              | 7-8           | Basiskennis toetsen en communicatie oefenen |
| Thuisopdracht (1,5 uur)         | -             | Reflectie en verdieping                     |

Deze opdrachten bieden een balans tussen theorie en praktijk, met een focus op zowel technische basiskennis als soft skills zoals communicatie, plannen en documenteren. Dit vormt een goede basis voor verdere weken.

## Lesinvulling week 2

In week 2 ligt de focus op het analyseren van klantbehoeften en het ontwikkelen van klantgerichte adviesvaardigheden. Studenten leren hoe ze eisen en wensen van klanten kunnen vertalen naar praktische adviezen voor applicatieconfiguratie. Soft skills zoals empathisch vermogen, klantgerichtheid en analytisch vermogen staan centraal.

### **Week 2: Opdrachten en Activiteiten**

#### **Lesuur 1-2: Introductie in Klantbehoefteanalyse en Klantgericht Advies**

1. **Mini-college over Klantgerichtheid en Klantbehoefteanalyse** (45 minuten)
    - **Inhoud** : De docent bespreekt klantgerichtheid, waarom het belangrijk is om klanten goed te begrijpen, en methoden om klantbehoeften te analyseren.
    - **Doel** : Inzicht krijgen in het belang van klantgerichtheid en de basisprincipes van behoefteanalyse.
2. **Groepsdiscussie: Voorbeelden van Klantbehoeften** (45 minuten)
    - **Opdracht** : Studenten werken in kleine groepen en bespreken mogelijke behoeften van verschillende typen klanten. Elk groepje presenteert één voorbeeld en bespreekt hoe ze die behoefte zouden analyseren.
    - **Doel** : Analytisch denken en inlevingsvermogen oefenen door met voorbeelden te werken.

#### **Lesuur 3-4: Klantanalyse-oefening en Empathisch Luisteren**

3. **Casestudy Klantanalyse** (45 minuten)
    - **Opdracht** : De docent biedt een casestudy waarin een klant specifieke wensen voor applicaties heeft. Studenten lezen de casus en beantwoorden vragen over de behoeften en voorkeuren van de klant.
    - **Doel** : Leren klantbehoeften analyseren en vertalen naar concrete eisen en wensen.
4. **Rollenspel: Empathisch Luisteren** (45 minuten)
    - **Opdracht** : Studenten oefenen in tweetallen een gesprek met een "klant" waarin ze de behoeften moeten inventariseren. Ze stellen vragen om het probleem en de wensen van de klant beter te begrijpen.
    - **Doel** : Empathisch luisteren en klantgericht communiceren oefenen, en het belang van doorvragen en bevestigen van informatie.

#### **Lesuur 5-6: Opstellen van een Klantadvies**

5. **Klantadvies Schrijven** (45 minuten)
    - **Opdracht** : Op basis van de casestudy van lesuur 3 stellen studenten een kort klantadvies op waarin ze uitleggen welke configuratie of aanpassing het beste aansluit op de behoeften van de klant.
    - **Doel** : Schriftelijk communiceren en klantgericht denken; technische oplossingen helder kunnen beschrijven.
6. **Feedbacksessie op Klantadvies** (45 minuten)
    - **Opdracht** : Studenten lezen elkaars adviezen en geven elkaar feedback op duidelijkheid, klantgerichtheid en haalbaarheid.
    - **Doel** : Leren om constructieve feedback te geven en ontvangen, en inzicht krijgen in het perspectief van anderen.

#### **Lesuur 7-8: Vaardigheden voor Communicatie en Afsluiting**

7. **Workshop: Communicatie en Presentatievaardigheden** (45 minuten)
    - **Inhoud** : Studenten krijgen tips voor effectieve mondelinge communicatie en presentaties in een zakelijke context.
    - **Doel** : Vaardigheden in klantgerichte communicatie verbeteren en leren presenteren in een professionele setting.
8. **Presentatie van Klantadvies** (45 minuten)
    - **Opdracht** : Studenten presenteren hun klantadvies aan de klas alsof ze dit aan een klant presenteren, inclusief toelichting op de gekozen configuratie of aanpassingen.
    - **Doel** : Verbaal communiceren en klantgericht advies presenteren; feedback ontvangen op communicatie en adviesvaardigheden.

### **Thuisopdracht (1,5 uur)**

1. **Reflectie op Klantgerichtheid en Eigen Leerproces**
    - **Opdracht** : Studenten schrijven een korte reflectie over hoe ze het analyseren van klantbehoeften en het geven van klantgericht advies hebben ervaren. Ze noteren wat ze goed hebben gedaan, wat ze willen verbeteren, en vragen die ze nog hebben.
    - **Doel** : Zelfreflectie stimuleren, aandacht voor doorontwikkeling, en voorbereiden op komende weken.
2. **Extra Oefening: Verdiepingsopdracht Klantbehoeften**
    - **Opdracht** : Studenten zoeken zelf naar een voorbeeld van een organisatie die klantgericht werkt en beschrijven hoe deze organisatie klantbehoeften vertaalt naar dienstverlening.
    - **Doel** : Kennis verdiepen over klantgericht werken en analyseren van praktijkvoorbeelden.

### **Tijdsindeling voor Week 2**

| **Lesactiviteit**                    | **Lesuren**   | **Doel**                                          |
|--------------------------------------|---------------|---------------------------------------------------|
| Introductie en groepsdiscussie       | 1-2           | Inzicht in klantgerichtheid en klantbehoeften     |
| Klantanalyse en empathisch luisteren | 3-4           | Klantbehoeften analyseren en empathisch luisteren |
| Klantadvies opstellen en feedback    | 5-6           | Adviesvaardigheden, schriftelijke communicatie    |
| Communicatieworkshop en presentatie  | 7-8           | Presenteren van klantgericht advies               |
| Thuisopdracht (1,5 uur)              | -             | Reflectie en verdiepingsopdracht                  |

Deze opdrachten en activiteiten bieden een evenwichtige opbouw tussen theorie en praktijk, met een sterke focus op het ontwikkelen van klantgerichtheid, empathie, en communicatieve vaardigheden. Studenten leren deze week ook hoe ze behoeften en wensen effectief kunnen omzetten in praktisch advies, wat essentieel is voor het verdere programma.

## Leertaken B1-K1-W2

#### Prompt

Hieronder een beschrijving van een onderdeel uit het kwalificatiedossier 'ICT system engineer' en 'ICT support technician'. Bedenk een aantal leertaken volgens het 4C/ID model die aansluiten bij deze dossiers. De studenten gaan werken op een gesimuleerde servicedesk. Hier de beschrijving: ## Samenvatting B1-K1-W2: Instrueert gebruikers

Het onderdeel **B1-K1-W2 Instrueert gebruikers** is een onderdeel van het kwalificatiedossier voor zowel de **ICT support technician** als de **ICT system engineer** .  In beide kwalificatiedossiers wordt dit onderdeel op dezelfde manier omschreven.

**Omschrijving:**

- De beginnend beroepsbeoefenaar **instrueert gebruikers** over zaken als:
    - Ingebruikname van devices of applicaties.
    - Werking van devices of applicaties.
    - Benodigde veiligheidsmaatregelen, met aandacht voor geldende securityrisico's.
- Indien nodig stelt de beginnend beroepsbeoefenaar **gebruikersinstructies op** .
- **Voorafgaand aan de instructie** bekijkt de beginnend beroepsbeoefenaar:
    - Voor welke doelgroep de instructie is.
    - Wat de kenmerken van de doelgroep zijn.
    - Hoe de inhoud en vorm van de instructie kan worden **afgestemd op de doelgroep** .

**Resultaat:**

- De betrokkenen zijn geïnstrueerd.
- De communicatie is correct, helder en afgestemd op de doelgroep.
- Waar van toepassing is **bewustzijn gecreëerd over geldende securityrisico's** .

**Gedrag:**

- De beginnend beroepsbeoefenaar:
    - Geeft praktische, correcte, logisch gestructureerde, begrijpelijke en beknopte informatie/instructies.
    - Communiceert kernachtig.
    - Straalt betrouwbaarheid en deskundigheid uit bij het geven van instructie.
    - Stemt de vorm van communiceren af op de situatie en de gebruiker.
    - Toont zich bewust van security door veiligheidsmaatregelen in informatie/instructies op te nemen.

**Onderliggende competenties:**

- Formuleren en rapporteren.
- Vakdeskundigheid toepassen.
- Op de behoeften en verwachtingen van de "klant" richten.
- Met druk en tegenslag omgaan.

#### Antwoord

Bij het ontwerpen van leertaken volgens het **4C/ID-model** (Four Component Instructional Design), kunnen we deze structureren door rekening te houden met de vier componenten: **cognitieve taken** (complexe taken die het leerproces simuleren), **leermaterialen** (om de taak te ondersteunen), **opdrachten** (die de student helpen de taak aan te pakken), en **feedback** (om het leren bij te sturen). Hier volgen enkele leertaken die aansluiten bij het beschreven onderdeel van het kwalificatiedossier 'ICT system engineer' en 'ICT support technician', gericht op het geven van gebruikersinstructies:

### **Leertaak 1: Instructie over apparaatgebruik aan een nieuwe gebruiker**

**Cognitieve taak** : De student moet een instructie geven over het gebruik van een specifiek apparaat (bijvoorbeeld een laptop, smartphone, of een specifiek softwarepakket) aan een nieuwe gebruiker. Dit omvat niet alleen de technische aspecten van het apparaat, maar ook het uitleggen van veiligheidsmaatregelen die belangrijk zijn voor de gebruiker.

**Leermaterialen** :

- Handleidingen of demo-video's van apparaten of applicaties.
- Voorbeelden van veiligheidsmaatregelen voor verschillende soorten apparaten.

**Opdracht** :

- De student krijgt de taak om een instructie voor te bereiden en te geven aan een gebruiker, waarbij de nadruk ligt op het gebruik van het apparaat en het uitleggen van de noodzakelijke veiligheidsmaatregelen (zoals wachtwoordbeveiliging en gebruik van antivirussoftware).
- De student moet een **gebruikershandleiding** opstellen die specifiek gericht is op de doelgroep, rekening houdend met het technische niveau van de gebruiker.

**Feedback** :

- De instructie wordt beoordeeld op helderheid, volledigheid, en hoe goed de veiligheidseisen zijn overgebracht.
- Feedback van de "gebruiker" wordt verzameld over de duidelijkheid van de uitleg en de toepasbaarheid van de veiligheidsmaatregelen.

### **Leertaak 2: Instructie over applicatiegebruik en -beveiliging**

**Cognitieve taak** : De student moet een training geven over het gebruik van een applicatie en de daarbij behorende beveiligingsprotocollen, bijvoorbeeld hoe in te loggen op een bedrijfstoepassing en welke gegevens beschermd moeten worden.

**Leermaterialen** :

- Toepassingshandleidingen en video's.
- Voorbeelden van **securityrisico's** die zich kunnen voordoen bij verkeerd gebruik van de applicatie.

**Opdracht** :

- De student krijgt de taak om een instructie te ontwikkelen voor een groep medewerkers die een nieuwe applicatie gaan gebruiken. De instructie moet zowel de functionele werking van de applicatie als de beveiligingsrisico's en hoe deze te vermijden bevatten.
- De student moet rekening houden met de doelgroep (bijv. technische gebruikers versus niet-technische gebruikers) en de uitleg afstemmen op hun specifieke behoeften.

**Feedback** :

- De instructie wordt beoordeeld op basis van begrijpelijkheid en de mate waarin de gebruiker bewust wordt gemaakt van beveiligingsmaatregelen.
- Gebruikersfeedback wordt verzameld over de effectiviteit van de uitleg en de mate waarin zij zich bewust zijn van beveiligingsrisico's.

### **Leertaak 3: Aangepaste instructie voor diverse doelgroepen**

**Cognitieve taak** : De student moet instructies op maat maken voor verschillende doelgroepen, bijvoorbeeld voor senioren die minder ervaring hebben met technologie of voor technisch onderlegde medewerkers die snelle en gedetailleerde informatie nodig hebben.

**Leermaterialen** :

- Profielen van verschillende doelgroepen, inclusief hun kennisniveau en specifieke behoeften.
- Instructiematerialen die variëren in detailniveau en complexiteit.

**Opdracht** :

- De student krijgt de opdracht om een instructie te geven aan twee verschillende doelgroepen: een senior gebruiker en een technisch onderlegde medewerker. Beide doelgroepen moeten dezelfde applicatie leren gebruiken, maar de inhoud en vorm van de instructie moeten worden aangepast aan hun niveau en behoeften.
- De student moet vooraf de doelgroep analyseren (door middel van vragenlijsten of persona's) om te bepalen hoe de instructie het beste kan worden afgestemd.

**Feedback** :

- Feedback wordt verzameld van beide doelgroepen om te beoordelen of de uitleg geschikt was voor hun kennisniveau en of de instructie duidelijk was.
- Er wordt specifiek gekeken naar de effectiviteit van de communicatie, rekening houdend met de verschillende niveaus van de doelgroep.

### **Leertaak 4: Simulatie van een servicedeskinstructie**

**Cognitieve taak** : De student moet instructies geven op een gesimuleerde servicedeskomgeving, waarbij de focus ligt op het helpen van gebruikers die technische problemen ondervinden en tegelijkertijd beveiligingsmaatregelen uitleggen.

**Leermaterialen** :

- Scenario's van veelvoorkomende technische problemen en beveiligingsproblemen die gebruikers tegen kunnen komen.
- Instructiemateriaal over hoe je effectief kunt communiceren met verschillende typen gebruikers.

**Opdracht** :

- De student neemt de rol aan van een servicedeskmedewerker en krijgt een reeks technische problemen die door verschillende gebruikers moeten worden opgelost. Bij elk probleem moet de student niet alleen de technische oplossing uitleggen, maar ook de nodige beveiligingsmaatregelen uitleggen.
- Na het oplossen van het probleem moet de student een korte samenvatting geven van de belangrijkste punten van de instructie, met nadruk op veiligheid.

**Feedback** :

- De simulatie wordt beoordeeld op de duidelijkheid van de instructies, de correctheid van de informatie, en de nadruk op de beveiligingsmaatregelen.
- Er wordt ook feedback verzameld over de klanttevredenheid en de effectiviteit van de communicatie van de student.

### **Leertaak 5: Opstellen van een gebruikersinstructie voor een nieuwe softwaretool**

**Cognitieve taak** : De student moet een gedetailleerde gebruikersinstructie opstellen voor een softwaretool, inclusief een focus op hoe de gebruiker zich bewust moet zijn van de beveiligingsrisico's bij het gebruik van de tool.

**Leermaterialen** :

- Voorbeelden van gebruikershandleidingen.
- Beveiligingsprotocollen voor de desbetreffende software.

**Opdracht** :

- De student moet een gebruikershandleiding ontwikkelen voor een nieuwe softwaretool, die zowel de werking van de tool uitlegt als de noodzakelijke beveiligingsmaatregelen (zoals wachtwoordbeheer, gebruik van versleuteling, enz.).
- De handleiding moet gericht zijn op een specifieke doelgroep (bijvoorbeeld medewerkers die weinig technische kennis hebben) en dus op begrijpelijke en duidelijke wijze geschreven zijn.

**Feedback** :

- De handleiding wordt beoordeeld op structuur, helderheid, en volledigheid.
- Feedback van de "gebruikers" wordt verzameld om te kijken of de handleiding effectief was en de beveiligingsmaatregelen goed begrepen zijn.

Deze leertaken zijn ontworpen om de studenten zowel de technische als communicatieve vaardigheden te ontwikkelen die nodig zijn om gebruikers effectief te instrueren, met een nadruk op het belang van beveiliging en het afstemmen van de boodschap op de doelgroep.

## Praktische opdrachten B1-K1-W2

### **Concrete opdracht: Instructie geven over het gebruik van een laptop**

#### **Situatieschets**

Je werkt in een organisatie waar nieuwe medewerkers vaak hun eerste werkdag starten met een nieuwe laptop. Het is jouw taak om een instructie te geven over hoe ze deze laptop kunnen instellen en gebruiken. Hierbij is het belangrijk dat je ook de basisprincipes van veilig werken uitlegt.

### **Opdracht**

**Context** : Je geeft een nieuwe collega instructies over het instellen en gebruiken van een zakelijke Windows-laptop. De collega heeft basiskennis van computers, maar is nog niet bekend met dit specifieke apparaat en de veiligheidsvoorschriften.

#### **Stap 1: Voorbereiding**

1. **Technische aspecten**
    - Verdiep je in de basisfuncties van een Windows-laptop:
        - Aan- en uitzetten.
        - Verbinden met een Wi-Fi-netwerk.
        - Instellen van een gebruikersaccount.
        - Openen van veelgebruikte applicaties, zoals Microsoft Word en Teams.
    - Leer hoe je veiligheidsmaatregelen instelt:
        - Creëren van een sterk wachtwoord.
        - Instellen van automatische updates.
        - Installeren van antivirussoftware.
2. **Doelgroepanalyse**
    - Houd rekening met het kennisniveau van de nieuwe gebruiker: mbo-niveau 3 of 4.
    - Maak de uitleg begrijpelijk en stapsgewijs.
3. **Gebruikershandleiding**
    - Schrijf een korte handleiding waarin je in eenvoudige stappen uitlegt hoe je:
        1. De laptop startklaar maakt.
        2. Basisinstellingen configureert.
        3. Veiligheid waarborgt.
    - Voeg eenvoudige afbeeldingen of screenshots toe.

#### **Stap 2: Uitvoering van de instructie**

1. **Voorbereiding van de presentatie**
    - Bereid een korte presentatie voor waarin je de gebruiker begeleidt door de belangrijkste stappen.
    - Zorg dat je voorbeelden laat zien, zoals het instellen van een wachtwoord en het uitvoeren van een update.
2. **Instructie geven**
    - Geef je instructie aan een klasgenoot die de rol van een nieuwe gebruiker speelt.
    - Gebruik je handleiding als leidraad, maar leg uit in je eigen woorden.
    - Demonstreer hoe de gebruiker acties uitvoert, bijvoorbeeld door het openen van een programma of het instellen van een update.
3. **Beantwoord vragen**
    - Sta open voor vragen en geef duidelijke antwoorden.

#### **Stap 3: Veiligheidsmaatregelen uitleggen**

- Benadruk waarom veiligheidsmaatregelen belangrijk zijn:
    - Bescherm je persoonlijke gegevens.
    - Voorkom dat virussen of malware de laptop beschadigen.
- Geef praktische tips, zoals:
    - Gebruik geen openbare Wi-Fi zonder VPN.
    - Sla wachtwoorden niet op in een document.

#### **Beoordelingscriteria**

1. **Gebruikershandleiding**
    - Bevat de handleiding duidelijke stappen met visuele ondersteuning?
    - Is de handleiding afgestemd op het kennisniveau van mbo 3/4 studenten?
2. **Instructie**
    - Is de uitleg gestructureerd en begrijpelijk?
    - Zijn zowel technische aspecten als veiligheidsmaatregelen behandeld?
3. **Praktische toepasbaarheid**
    - Kan de gebruiker zelfstandig aan de slag na de uitleg?
    - Heeft de student veiligheidsaspecten voldoende benadrukt?
4. **Feedback van de "gebruiker"**
    - Wat vond de gebruiker van de duidelijkheid en toepasbaarheid van de instructie?

#### **Reflectieopdracht**

Schrijf een korte reflectie (minimaal 200 woorden) over:

- Wat ging er goed tijdens je instructie?
- Wat kun je verbeteren in een volgende instructie?
- Hoe heb je de veiligheidsmaatregelen op een duidelijke manier kunnen overbrengen?

### **Concrete opdracht: Instructie geven over het gebruik van een zakelijke mobiele telefoon**

#### **Situatieschets**

Je werkt in een organisatie waar nieuwe medewerkers een zakelijke mobiele telefoon ontvangen. Het is jouw taak om de medewerker te begeleiden bij het instellen en veilig gebruiken van de telefoon. Hierbij leg je ook uit welke veiligheidsmaatregelen belangrijk zijn om de bedrijfsgegevens te beschermen.

### **Opdracht**

**Context** : Je geeft een nieuwe collega instructies over het instellen en gebruiken van een zakelijke smartphone (bijvoorbeeld een Android-telefoon of een iPhone). De collega heeft enige ervaring met smartphones, maar is niet bekend met specifieke zakelijke instellingen en veiligheidsvoorschriften.

#### **Stap 1: Voorbereiding**

1. **Technische aspecten**
    - Verdiep je in de basisinstellingen en bedrijfsgerelateerde functies van de smartphone, zoals:
        - Verbinden met Wi-Fi en mobiel netwerk.
        - Instellen van een bedrijfsaccount (bijvoorbeeld Microsoft 365 of Google Workspace).
        - Toegang krijgen tot zakelijke apps zoals e-mail en Teams.
    - Leer hoe je veiligheidsmaatregelen instelt, zoals:
        - Vergrendeling met een pincode of gezichtsherkenning.
        - Encryptie van gegevens.
        - Het activeren van "Zoek mijn apparaat" of een vergelijkbare functie.
2. **Doelgroepanalyse**
    - Houd rekening met het kennisniveau van de nieuwe medewerker (mbo-niveau 3/4).
    - Maak de uitleg eenvoudig, praktisch en stapsgewijs.
3. **Gebruikershandleiding**
    - Schrijf een korte handleiding waarin je in stappen uitlegt hoe je:
        1. De telefoon startklaar maakt.
        2. Zakelijke accounts en apps installeert.
        3. Veiligheidsinstellingen configureert.
    - Voeg eenvoudige afbeeldingen of screenshots toe om de uitleg te verduidelijken.

#### **Stap 2: Uitvoering van de instructie**

1. **Voorbereiding van de presentatie**
    - Bereid een korte presentatie voor waarin je de gebruiker begeleidt door de belangrijkste stappen.
    - Zorg dat je voorbeelden laat zien, zoals het instellen van een pincode of het downloaden van een zakelijke app.
2. **Instructie geven**
    - Geef je instructie aan een klasgenoot die de rol van een nieuwe medewerker speelt.
    - Gebruik je handleiding als leidraad, maar leg uit in je eigen woorden.
    - Laat zien hoe de gebruiker handelingen kan uitvoeren, zoals het openen van de e-mailapp of het configureren van een VPN.
3. **Beantwoord vragen**
    - Sta open voor vragen en geef duidelijke antwoorden.

#### **Stap 3: Veiligheidsmaatregelen uitleggen**

- Bespreek waarom veiligheidsmaatregelen belangrijk zijn:
    - Bescherm bedrijfsgegevens tegen ongeoorloofde toegang.
    - Zorg ervoor dat de telefoon veilig blijft bij verlies of diefstal.
- Geef praktische tips, zoals:
    - Gebruik sterke wachtwoorden en wijzig deze regelmatig.
    - Download alleen apps uit vertrouwde bronnen, zoals de Google Play Store of Apple App Store.
    - Let op phishingberichten in zakelijke e-mail of sms.

#### **Beoordelingscriteria**

1. **Gebruikershandleiding**
    - Is de handleiding duidelijk en gestructureerd?
    - Bevat de handleiding visuele ondersteuning zoals screenshots?
    - Sluit de handleiding aan bij het kennisniveau van mbo 3/4 studenten?
2. **Instructie**
    - Is de uitleg gestructureerd en begrijpelijk?
    - Zijn technische aspecten en veiligheidsmaatregelen duidelijk behandeld?
3. **Praktische toepasbaarheid**
    - Kan de gebruiker zelfstandig aan de slag na de uitleg?
    - Zijn de veiligheidsmaatregelen goed uitgelegd en makkelijk te volgen?
4. **Feedback van de "gebruiker"**
    - Hoe duidelijk en toepasbaar vond de gebruiker de instructie?

#### **Reflectieopdracht**

Schrijf een korte reflectie (minimaal 200 woorden) over:

- Wat ging er goed tijdens je instructie?
- Wat kun je verbeteren in een volgende instructie?
- Hoe heb je de veiligheidsmaatregelen op een begrijpelijke manier overgebracht?

### **Concrete opdracht: Instructie geven over het gebruik van de Epson EB-2250U beamer**

#### **Situatieschets**

Er zijn nieuwe Epson EB-2250U beamers geïnstalleerd in het pand. Het is jouw taak om de medewerkers te leren hoe ze de beamer kunnen bedienen en hoe ze hun laptop kunnen aansluiten voor presentaties. Dit omvat ook het uitleggen van basisinstellingen en het oplossen van eenvoudige problemen, zoals het selecteren van de juiste inputbron.

### **Opdracht**

**Context** : Je begeleidt een medewerker bij het gebruik van de nieuwe Epson EB-2250U beamer. Dit omvat het inschakelen van de beamer, het aansluiten van een laptop (via HDMI of VGA), en het selecteren van de juiste instellingen. De medewerker heeft basiskennis van laptops, maar is niet bekend met deze specifieke beamer.

#### **Stap 1: Voorbereiding**

1. **Technische aspecten**
    - Verdiep je in de functies van de Epson EB-2250U, zoals:
        - Aan- en uitzetten van de beamer.
        - Aansluiten van een laptop via HDMI of VGA.
        - Het gebruik van de afstandsbediening of knoppen op de beamer.
        - Scherpstellen van het beeld en aanpassen van de resolutie.
        - Selecteren van de juiste inputbron (HDMI1, HDMI2, VGA, etc.).
    - Leer basisfouten op te lossen, zoals:
        - Wat te doen als er geen beeld is.
        - Hoe je de instellingen reset.
2. **Doelgroepanalyse**
    - Houd rekening met het technische niveau van de medewerkers (basiskennis laptops, geen ervaring met de beamer).
    - Maak de uitleg visueel en praktisch.
3. **Gebruikershandleiding**
    - Schrijf een handleiding met:
        - Een stapsgewijze uitleg over hoe je:
            1. De beamer inschakelt.
            2. Een laptop aansluit.
            3. De juiste inputbron selecteert.
            4. Eenvoudige problemen oplost.
        - Visuele ondersteuning, zoals diagrammen of foto's van de knoppen en poorten.

#### **Stap 2: Uitvoering van de instructie**

1. **Voorbereiding van de presentatie**
    - Maak een korte presentatie waarin je de belangrijkste functies van de beamer uitlegt.
    - Demonstreer hoe je een laptop aansluit en het beeld op de beamer projecteert.
2. **Instructie geven**
    - Geef je instructie aan een klasgenoot die de rol van een medewerker speelt.
    - Gebruik je handleiding als leidraad, maar leg uit in je eigen woorden.
    - Laat zien hoe je praktische problemen oplost, zoals het ontbreken van beeld of het aanpassen van de resolutie.
3. **Beantwoord vragen**
    - Laat ruimte voor vragen en geef duidelijke, praktische antwoorden.

#### **Stap 3: Uitleggen van basisveiligheid en onderhoud**

- **Basisveiligheid**
    - Leg uit hoe je de beamer op de juiste manier uitschakelt (met de power-knop en afkoelperiode).
    - Waarschuw voor het aansluiten van kabels terwijl de beamer aanstaat.
- **Onderhoud**
    - Adviseer om de lens schoon te houden.
    - Leg uit hoe medewerkers problemen moeten melden (bijvoorbeeld bij defecte lampen).

#### **Beoordelingscriteria**

1. **Gebruikershandleiding**
    - Is de handleiding duidelijk en gestructureerd?
    - Bevat de handleiding visuele ondersteuning zoals afbeeldingen of diagrammen?
    - Zijn eenvoudige probleemoplossingen opgenomen?
2. **Instructie**
    - Is de uitleg gestructureerd en begrijpelijk?
    - Zijn technische aspecten en basisveiligheid duidelijk behandeld?
3. **Praktische toepasbaarheid**
    - Kan de gebruiker zelfstandig de beamer bedienen na de uitleg?
    - Zijn basisproblemen goed uitgelegd en makkelijk op te lossen?
4. **Feedback van de "gebruiker"**
    - Hoe duidelijk en toepasbaar vond de gebruiker de instructie?

#### **Reflectieopdracht**

Schrijf een korte reflectie (minimaal 200 woorden) over:

- Wat ging er goed tijdens je instructie?
- Wat kun je verbeteren in een volgende instructie?
- Hoe heb je de basisveiligheid op een begrijpelijke manier kunnen uitleggen?

Deze opdracht is praktisch, specifiek voor een zakelijke situatie, en sluit aan bij mbo-studenten die hun communicatieve en technische vaardigheden willen ontwikkelen.

### Onderwerpen

- [Algemene verschillen niveau 3 en 4](#algemene-verschillen-niveau-3-en-4)
- [Specifieke Kerntaken en Werkprocessen: ICT Support Technician vs. ICT System Engineer](#specifieke-kerntaken-en-werkprocessen%3A-ict-support-technician-vs.-ict-system-engineer)
- [Verschillen tussen ICT Systemengineer en ICT Support Technician in B1-K3-W1](#verschillen-tussen-ict-systemengineer-en-ict-support-technician-in-b1-k3-w1)
- [Skillset ICT system engineer (niv. 4)](#skillset-ict-system-engineer-(niv.-4))
- [Benodigde Skills voor B1-K3-W1: ICT System Engineer](#benodigde-skills-voor-b1-k3-w1%3A-ict-system-engineer)
- [Lesprogramma ICT System Engineer](#lesprogramma-ict-system-engineer)
- [Lesinvulling week 1](#lesinvulling-week-1)
- [Lesinvulling week 2](#lesinvulling-week-2)
- [Leertaken B1-K1-W2](#leertaken-b1-k1-w2)
- [Praktische opdrachten B1-K1-W2](#praktische-opdrachten-b1-k1-w2)
### Pagina's

[FarOut Project](/projecten/farout-project)

[Introductie](/projecten/introductie)

[Projectmanagement](/projecten/projectmanagement)

[Documentatie](/projecten/documentatie)

[Userstories](/projecten/userstories)

[Klassediagram](/projecten/klassediagram)

[Activiteitendiagram](/projecten/activiteitendiagram)

[Planning poker](/projecten/planning-poker)

[Retrospective](/projecten/retrospective)

[Poor man's API](/projecten/poor-man's-api)

[Simple Laravel API](/projecten/simple-laravel-api)

[Swaggie](/projecten/swaggie)

[Serial downloader](/projecten/serial-downloader)

[FarOut Project](/projecten/farout-project)

[Introductie](/projecten/introductie)

[Projectmanagement](/projecten/projectmanagement)

[Documentatie](/projecten/documentatie)

[Userstories](/projecten/userstories)

[Klassediagram](/projecten/klassediagram)

[Activiteitendiagram](/projecten/activiteitendiagram)

[Planning poker](/projecten/planning-poker)

[Retrospective](/projecten/retrospective)

[Poor man's API](/projecten/poor-man's-api)

[Simple Laravel API](/projecten/simple-laravel-api)

[Swaggie](/projecten/swaggie)

[Serial downloader](/projecten/serial-downloader)

# Projecten

## Retrospective

Er zijn verschillende vormen om een retrospective uit te voeren. Hieronder vind je een aantal voorbeelden, zoals beschreven in de bronnen:

## Zeester

- Bij deze vorm tekent de Scrum Master een zeester op een bord of flipover.
- De teamleden schrijven op post-its antwoorden op vijf vragen: Welke zaken moeten we blijven doen?
- Welke zaken moeten we meer van doen? Welke zaken moeten we minder van doen?
- Waarmee moeten we beginnen? Waarmee moeten we stoppen? Vervolgens plakken ze de post-its bij de betreffende arm van de zeester. Dit maakt de antwoorden van elk teamlid transparant en stimuleert de discussie.

De zeester

<!-- image -->

## K.A.L.M.

- Op het bord worden de woorden More, Keep, Less en Add geschreven.
- Teamleden schrijven hun punten op post-its en plakken deze bij het juiste woord. Dit zorgt voor een visuele weergave van alle punten en start de discussie.

K.A.L.M

<!-- image -->

## De Racewagen

- De Scrum Master tekent een racewagen die wordt afgeremd door een parachute.
- Teamleden schrijven op post-its wat hen heeft afgeremd of versneld en plakken deze bij de parachute of de racewagen.
- Dit leidt tot een discussie over verbeteracties.

De racewagen

<!-- image -->

## Gevoelens tijdlijn

- De Scrum Master tekent een tijdlijn van de sprint met belangrijke gebeurtenissen.
- Boven de tijdlijn staat een happy face en onder de tijdlijn een sad face.
- Teamleden schrijven hun punten op post-its en plaatsen deze op de tijdlijn, waarbij positieve punten hoog en negatieve punten laag worden geplaatst.

Gevoelenslijn

<!-- image -->

## M&amp;M retrospective

Elk teamlid pakt een M&amp;M uit een pot. De kleur van de M&amp;M bepaalt welke vraag beantwoord moet worden.

- Bruin: Wat ging goed, wat moeten we blijven doen?
- Rood: Wat ging minder goed, waar moeten we mee stoppen?
- Geel: Wat is een nieuw idee waarmee we direct moeten beginnen?
- Groen: Welke activiteit moeten we meer doen?
- Blauw: Welke activiteit moeten we minder doen?

M&amp;M

<!-- image -->

*Bron:* [*Agile Scrum Group*](https://agilescrumgroup.nl/retrospective-vormen-ideeen-voorbeelden/)

### Onderwerpen

- [Retrospective](#retrospective)
- [Zeester](#zeester)
- [K.A.L.M.](#k.a.l.m.)
- [De Racewagen](#de-racewagen)
- [Gevoelens tijdlijn](#gevoelens-tijdlijn)
- [M&amp;M retrospective](#m%26m-retrospective)
### Pagina's

[FarOut Project](/projecten/farout-project)

[Introductie](/projecten/introductie)

[Projectmanagement](/projecten/projectmanagement)

[Documentatie](/projecten/documentatie)

[Userstories](/projecten/userstories)

[Klassediagram](/projecten/klassediagram)

[Activiteitendiagram](/projecten/activiteitendiagram)

[Planning poker](/projecten/planning-poker)

[Retrospective](/projecten/retrospective)

[Poor man's API](/projecten/poor-man's-api)

[Simple Laravel API](/projecten/simple-laravel-api)

[Swaggie](/projecten/swaggie)

[Serial downloader](/projecten/serial-downloader)

[FarOut Project](/projecten/farout-project)

[Introductie](/projecten/introductie)

[Projectmanagement](/projecten/projectmanagement)

[Documentatie](/projecten/documentatie)

[Userstories](/projecten/userstories)

[Klassediagram](/projecten/klassediagram)

[Activiteitendiagram](/projecten/activiteitendiagram)

[Planning poker](/projecten/planning-poker)

[Retrospective](/projecten/retrospective)

[Poor man's API](/projecten/poor-man's-api)

[Simple Laravel API](/projecten/simple-laravel-api)

[Swaggie](/projecten/swaggie)

[Serial downloader](/projecten/serial-downloader)

# Projecten

## Planning poker

- Bij Planning Poker krijgt elke Developer een set kaarten met de waarden 0, 1/2, 1, 2, 3, 5, 8, 13, 20, 40 en 100.
- Vervolgens wordt een User Story geselecteerd en legt elk teamlid een kaart neer met een inschatting van de grootte of complexiteit van een activiteit ten opzichte van voorgaande items.
- De personen met de hoogste en laagste inschatting lichten hun keuze toe.
- Vervolgens start een volgende ronde en gooit iedereen opnieuw een kaart op.
- Dit herhaalt zich totdat er overeenstemming is bereikt.

Het doel van Planning Poker is om tot een gezamenlijke inschatting te komen van de benodigde inspanning voor een User Story. Dit helpt het team om de Sprint Planning te bepalen en de voortgang te bewaken.

De bronnen geven ook aan dat er een kaart met een vraagteken kan worden gebruikt als iemand geen inschatting kan of wil maken, en dat er een kaart met een koffiebeker is voor pauzes.

M&amp;M

<!-- image -->

*Bron:* [*Agile Scrum Group*](https://agilescrumgroup.nl/retrospective-vormen-ideeen-voorbeelden/)

### Onderwerpen

- [Planning poker](#planning-poker)
### Pagina's

[Introductie](/blog/introductie)

[Jan-Dec 2024](/blog/jan-dec-2024)

[Jan-Dec 2023](/blog/jan-dec-2023)

[Introductie](/blog/introductie)

[Jan-Dec 2024](/blog/jan-dec-2024)

[Jan-Dec 2023](/blog/jan-dec-2023)

# Blog

## December 2024

- Uitleg php
- Toevoegen van records aan een [wereld-database](https://static.edutorial.nl/dbq/wereld_v3.sql)
- [PHP-bestanden](https://static.edutorial.nl/blog/crud.zip)

#### mysqi procudureel

```
<?php $servername = "localhost" ; $username = "wim" ; $password = "wim" ; $db = "wereld" ; // Create connection $conn = mysqli_connect ( $servername , $username , $password , $db ) ; // Toevoegen
if ( isset ( $_POST [ 'knop' ] ) ) { echo "Ik ga iets toevoegen" ; // prepare and bind $sql = "INSERT INTO land (werelddeelcode, landcode, landnaam) VALUES (?,?,?)" ; $stmt = mysqli_stmt_init ( $conn ) ; mysqli_stmt_prepare ( $stmt , $sql ) ; mysqli_stmt_bind_param ( $stmt , "sss" , $_POST [ "wc" ] , $_POST [ "lc" ] , $_POST [ "ln" ] ) ; mysqli_stmt_execute ( $stmt ) ;
} // Check connection if ( ! $conn ) { die ( "Connection failed: " . mysqli_connect_error ( ) ) ; } $sql = "SELECT * FROM land" ; $result = mysqli_query ( $conn , $sql ) ; if ( mysqli_num_rows ( $result ) > 0 ) { // output data of each row $html = "<table>" ; $html .= "<tr><th>landcode</th><th>werelddeelcode</th><th>landnaam</th></tr>" ; while ( $row = mysqli_fetch_assoc ( $result ) ) { $html .= "<tr><td>" . $row [ "landcode" ] . "</td><td>" . $row [ "werelddeelcode" ] . "</td><td>" . $row [ "landnaam" ] . "</td></tr>" ; } $html .= "</table>" ; } else { echo "0 results" ; } mysqli_close ( $conn ) ; ?> <! DOCTYPE html > < html lang = " en " > < head > < meta charset = " UTF-8 " > < meta name = " viewport " content = " width=device-width, initial-scale=1.0 " > < title > Document </ title > </ head > < body > <?php echo $html ; ?> < a href = " toevoegen.php " > Voeg nog een land toe </ a > </ body > </ html >
```

#### mysqli object oriented

- zie ook [w3schools](https://www.w3schools.com/php/php_mysql_prepared_statements.asp)

```
<?php $servername = "localhost" ; $username = "wim" ; $password = "wim" ; $db = "wereld" ;
// Create connection
$conn = new mysqli ( $servername , $username , $password , $db ) ;
// Check connection
if ( $conn -> connect_error ) { die ( "Connection failed: " . $conn -> connect_error ) ;
} // Toevoegen
if ( isset ( $_POST [ 'knop' ] ) ) { echo "Ik ga iets toevoegen" ; // prepare and bind $sql = "INSERT INTO land (werelddeelcode, landcode, landnaam) VALUES (?,?,?)" ; // prepare and bind $stmt = $conn -> prepare ( $sql ) ; $stmt -> bind_param ( "sss" , $_POST [ "wc" ] , $_POST [ "lc" ] , $_POST [ "ln" ] ) ; $stmt -> execute ( ) ; } $sql = "SELECT * FROM land" ; $result = $result = $conn -> query ( $sql ) ; if ( $result -> num_rows > 0 ) { // output data of each row $html = "<table>" ; $html .= "<tr><th>landcode</th><th>werelddeelcode</th><th>landnaam</th></tr>" ; while ( $row = $result -> fetch_assoc ( ) ) { $html .= "<tr><td>" . $row [ "landcode" ] . "</td><td>" . $row [ "werelddeelcode" ] . "</td><td>" . $row [ "landnaam" ] . "</td></tr>" ; } $html .= "</table>" ; } else { echo "0 results" ; } ?>
```

## November 2024

- Uitleg pip en venv
- Uitleg self-made modules
- Uitleg externe apachelogs module (installatie pip)
    - [Uitleg apache log entries](https://httpd.apache.org/docs/current/mod/mod_log_config.html)
- Uitleg pymysql
- Nieuwe user toevoegen mysql met permissies
- Connectie maken met db

```
# apachelog module
def connect ( user , password , db ) : con = pymysql . connect ( host = 'localhost' , user = user , password = password , database = db , charset = 'utf8mb4' , cursorclass = pymysql . cursors . DictCursor ) return con def write_to_db ( con , filename ) : fo = open ( filename , 'rt' ) parser = LogParser ( "%h %l %u %t \"%r\" %>s %b \"%{Referer}i\" \"%{User-Agent}i\"" ) for line in fo : try : parser . parse ( line ) print ( str ( entry . request_time ) , entry . request_line ) rl = entry . request_line . split ( " " ) print ( rl [ 0 ] . strip ( "/" ) ) # Create a new record with con . cursor ( ) as cursor : sql = "INSERT INTO `apache_log` (`useragent`, `time`, `method`, `page`) VALUES (%s, %s, %s, %s)" cursor . execute ( sql , ( entry . headers_in [ "User-Agent" ] , entry . request_time . strftime ( "%Y-%m-%d %H:%M:%S" ) , rl [ 0 ] , rl [ 1 ] ) ) # connection is not autocommit by default. So you must commit to save # your changes. con . commit ( ) except Exception as e : print ( e )
```

## Augustus 2024

Uitleg over variabelen: [Edutorial.nl -&gt; Starten met PHP -&gt; Variabelen](https://www.edutorial.nl/php/php-variabelen/) Uitleg over variabelen en loops: For-loop van [w3schools.com](https://www.w3schools.com/php/php_looping_for.asp)

```
for ( $x = 0 ; $x <= 10 ; $x ++ ) { echo "The number is: $x \n" ;
}
```

Arrays:

```
$programmeertalen = [ "PHP" , "C#" , "HTML" , "JavaScript" , "Java" , "C++" , "C" ] ; $programmeertalen [ ] = "Swift" ; $programmeertalen [ 34 ] = "Python" ; foreach ( $programmeertalen as $x ) { echo " $x \n" ; }
```

Een webserver starten vanuit een willekeurige map:

```
php -S localhost:8877
```

## Februari 2024

Uitleg inloggen met php:

```
<?php var_dump ( $_POST ) ; echo $_POST [ "login" ] ; echo $_POST [ "password" ] ; $users = [ "Jan" => "123" , "Kees" => "456"
] ;
foreach ( $users as $username => $password ) { if ( $username == $_POST [ 'login' ] ) { echo "Goed bezig!" ; }
}
```

## Januari 2024

- [19-01 Javascript formulier validatie voorbeeldcode](https://github.com/siewers32/javascript_form_validatie/blob/master/index.php)
- [23-01 Nog een formulier met js validatie](https://github.com/siewers32/javascript_form_validatie/blob/master/index2.php)
- [24-01 Formulier dat alleen verzonden wordt als alle velden goed zijn ingevuld](https://github.com/siewers32/javascript_form_validatie/blob/master/index3.php)

### Onderwerpen

- [December 2024](#december-2024)
- [November 2024](#november-2024)
- [Augustus 2024](#augustus-2024)
- [Februari 2024](#februari-2024)
- [Januari 2024](#januari-2024)
### Pagina's

[Introductie](/ai/introductie)

[Uitleg keuzedeel](/ai/uitleg-keuzedeel)

[Wat is AI](/ai/wat-is-ai)

[Starten met prompting](/ai/starten-met-prompting)

[Studeren met AI](/ai/studeren-met-ai)

[Machine learning](/ai/machine-learning)

[Robotica](/ai/robotica)

[AI en Healthcare](/ai/ai-en-healthcare)

[Zorgrobots](/ai/zorgrobots)

[Realities](/ai/realities)

[Internet of things](/ai/internet-of-things)

[Serious Games](/ai/serious-games)

[Sound and Vision](/ai/sound-and-vision)

[Ethiek en privacy](/ai/ethiek-en-privacy)

[Ethiek en privacy 2](/ai/ethiek-en-privacy-2)

[Design Thinking](/ai/design-thinking)

[AI Opdrachten](/ai/ai-opdrachten)

[Links](/ai/links)

[AI en design thinking](/ai/ai-en-design-thinking)

[Introductie](/ai/introductie)

[Uitleg keuzedeel](/ai/uitleg-keuzedeel)

[Wat is AI](/ai/wat-is-ai)

[Starten met prompting](/ai/starten-met-prompting)

[Studeren met AI](/ai/studeren-met-ai)

[Machine learning](/ai/machine-learning)

[Robotica](/ai/robotica)

[AI en Healthcare](/ai/ai-en-healthcare)

[Zorgrobots](/ai/zorgrobots)

[Realities](/ai/realities)

[Internet of things](/ai/internet-of-things)

[Serious Games](/ai/serious-games)

[Sound and Vision](/ai/sound-and-vision)

[Ethiek en privacy](/ai/ethiek-en-privacy)

[Ethiek en privacy 2](/ai/ethiek-en-privacy-2)

[Design Thinking](/ai/design-thinking)

[AI Opdrachten](/ai/ai-opdrachten)

[Links](/ai/links)

[AI en design thinking](/ai/ai-en-design-thinking)

# Artificial Intelligence

## Introductie

## Kennismaken

- Voorstelrondje
- Welke opleidingen en branches
- Relatie met AI

## Links

[Introductie bijeenkomst presentatie](https://static.edutorial.nl/presentaties/index.php?tpl=deltion&md=800_artificial-intelligence/introductie.md#1)

### Onderwerpen

- [Introductie](#introductie)
- [Kennismaken](#kennismaken)
- [Links](#links)
### Pagina's

[Introductie](/ai/introductie)

[Uitleg keuzedeel](/ai/uitleg-keuzedeel)

[Wat is AI](/ai/wat-is-ai)

[Starten met prompting](/ai/starten-met-prompting)

[Studeren met AI](/ai/studeren-met-ai)

[Machine learning](/ai/machine-learning)

[Robotica](/ai/robotica)

[AI en Healthcare](/ai/ai-en-healthcare)

[Zorgrobots](/ai/zorgrobots)

[Realities](/ai/realities)

[Internet of things](/ai/internet-of-things)

[Serious Games](/ai/serious-games)

[Sound and Vision](/ai/sound-and-vision)

[Ethiek en privacy](/ai/ethiek-en-privacy)

[Ethiek en privacy 2](/ai/ethiek-en-privacy-2)

[Design Thinking](/ai/design-thinking)

[AI Opdrachten](/ai/ai-opdrachten)

[Links](/ai/links)

[AI en design thinking](/ai/ai-en-design-thinking)

[Introductie](/ai/introductie)

[Uitleg keuzedeel](/ai/uitleg-keuzedeel)

[Wat is AI](/ai/wat-is-ai)

[Starten met prompting](/ai/starten-met-prompting)

[Studeren met AI](/ai/studeren-met-ai)

[Machine learning](/ai/machine-learning)

[Robotica](/ai/robotica)

[AI en Healthcare](/ai/ai-en-healthcare)

[Zorgrobots](/ai/zorgrobots)

[Realities](/ai/realities)

[Internet of things](/ai/internet-of-things)

[Serious Games](/ai/serious-games)

[Sound and Vision](/ai/sound-and-vision)

[Ethiek en privacy](/ai/ethiek-en-privacy)

[Ethiek en privacy 2](/ai/ethiek-en-privacy-2)

[Design Thinking](/ai/design-thinking)

[AI Opdrachten](/ai/ai-opdrachten)

[Links](/ai/links)

[AI en design thinking](/ai/ai-en-design-thinking)

# Artificial Intelligence

## Uitleg keuzedeel

## Keuzedeel K1359

- 16 lessen
- Wekelijks van 17:30 tot 19:30 in GRN.2.041 in de periode van 24-9 t/m 28-1 (2 periodes)
    - Examen: 13
- Periode 1 = 8 lessen uitleg over verschillende onderwerpen
- Periode 2 = 8 lessen werken aan examenopdracht
- Verplicht aanwezig: ja
- Lessen zijn op Deltion
- [Wie is je mentor](https://docs.google.com/forms/d/e/1FAIpQLSekzG1I27ZYlioTOaLu245D-3aSa6X_TKIsQtNWZzuX1RzwTw/viewform?usp=header)

## Kerntaak en werkprocessen

- [K1359 - Interactieve technologie toepassen](https://kwalificatie-mijn.s-bb.nl/keuzedeel/interactieve-technologie-toepassen/cmVzdWx0YWF0VHlwZT00O2Rvc3NpZXJJZD0yNjAyMjtrd2FsaWZpY2F0aWVJZD0w)
- D1-K1: Werkt mee aan vormgeving voor toepassing van interactieve technologie:
- D1-K1-W1: Onderzoekt de mogelijkheden van interactieve technologieën in het eigen werkveld
- D1-K1-W2: Bedenkt toepassingen binnen eigen vakgebied en werkt deze uit naar een concept/prototype

## Periode 3

- 4 feb. ***Introductieles:*** Kennismaken, uitleg keuzedeel, introductie AI
- 11 feb. ***Starten met prompting:*** Gebruik maken ChatGPT
- 25 feb. ***Ethiek, beperkingen, privacy:*** Ethiek
- 4 mrt. ***Studeren met AI:*** Alles over prompten in ChatGPT
- 11 mrt. ***VR, AR, MR:*** Virtual en augmented reality (HeyGen, Capcut, NotebookLM)
- 18 mrt. ***Deel 1: Internet of Things:*** Alles over home-automation, sensoren etc. (met Andre)
- 18 mrt. ***Deel 2: Start portfolio:*** Problemen onderzoeken en definiëren in je vakgebied
- 25 mrt. ***Aan de slag met portfolio*** Online spreekuur (voorbereiden portfolio)
- 1 apr. ***Plaatjes, video:*** Visualiseren en componeren (met Janine Ganzevles)
- 8 apr. ***Kennistoets***
- 15 apr. ***Bijzondere lesweek (geen les)***

## Periode 4

- 6 mei ***Uitdagingen in je werk:*** Inventariseren problemen
- 13 mei ***Ideeën ontwikkelen:*** Online spreekuur (voorbereiden portfolio)
- 20 mei ***Deltion festival (geen les)***
- 28 mei ***Bonobo Hats presentaties:*** Feedback op problemen en oplossingen
- 3 juni ***Portfolio inlevermoment*** Uitgewerkte ideeën presenteren en inlevermoment
- 10 juni ***Vragen over portfolio / Herkansing kennistoets***
- 17 juni ***Inleveren Portfolio (herkansing)***

### Onderwerpen

- [Uitleg keuzedeel](#uitleg-keuzedeel)
- [Keuzedeel K1359](#keuzedeel-k1359)
- [Kerntaak en werkprocessen](#kerntaak-en-werkprocessen)
- [Periode 3](#periode-3)
- [Periode 4](#periode-4)
### Pagina's

[Introductie](/ai/introductie)

[Uitleg keuzedeel](/ai/uitleg-keuzedeel)

[Wat is AI](/ai/wat-is-ai)

[Starten met prompting](/ai/starten-met-prompting)

[Studeren met AI](/ai/studeren-met-ai)

[Machine learning](/ai/machine-learning)

[Robotica](/ai/robotica)

[AI en Healthcare](/ai/ai-en-healthcare)

[Zorgrobots](/ai/zorgrobots)

[Realities](/ai/realities)

[Internet of things](/ai/internet-of-things)

[Serious Games](/ai/serious-games)

[Sound and Vision](/ai/sound-and-vision)

[Ethiek en privacy](/ai/ethiek-en-privacy)

[Ethiek en privacy 2](/ai/ethiek-en-privacy-2)

[Design Thinking](/ai/design-thinking)

[AI Opdrachten](/ai/ai-opdrachten)

[Links](/ai/links)

[AI en design thinking](/ai/ai-en-design-thinking)

[Introductie](/ai/introductie)

[Uitleg keuzedeel](/ai/uitleg-keuzedeel)

[Wat is AI](/ai/wat-is-ai)

[Starten met prompting](/ai/starten-met-prompting)

[Studeren met AI](/ai/studeren-met-ai)

[Machine learning](/ai/machine-learning)

[Robotica](/ai/robotica)

[AI en Healthcare](/ai/ai-en-healthcare)

[Zorgrobots](/ai/zorgrobots)

[Realities](/ai/realities)

[Internet of things](/ai/internet-of-things)

[Serious Games](/ai/serious-games)

[Sound and Vision](/ai/sound-and-vision)

[Ethiek en privacy](/ai/ethiek-en-privacy)

[Ethiek en privacy 2](/ai/ethiek-en-privacy-2)

[Design Thinking](/ai/design-thinking)

[AI Opdrachten](/ai/ai-opdrachten)

[Links](/ai/links)

[AI en design thinking](/ai/ai-en-design-thinking)

# Artificial Intelligence

## Wat is AI

- [Turing test](https://www.youtube.com/watch?v=3wLqsRLvV-c&t=10s)
- [Turing test (ibm version)](https://www.youtube.com/watch?v=qLbYrvV7Ma4)
- [Turing test met voorbeelden](https://www.youtube.com/watch?v=GyNaH27lX90)

**In essentie gaat het erom dat computers:**

- Informatie kunnen verwerken: Ze kunnen grote hoeveelheden data analyseren en patronen herkennen.
- Kunnen leren: Door middel van machine learning kunnen ze hun prestaties verbeteren op basis van ervaring.
- Kunnen redeneren: Ze kunnen logische gevolgtrekkingen maken en complexe problemen oplossen.
- Kunnen zich aanpassen: Ze kunnen zich aanpassen aan nieuwe situaties en omstandigheden.

## AI = Kunstmatige intelligentie

Kunstmatige intelligentie is het maken van computers en machines die taken kunnen uitvoeren die normaal gesproken menselijke intelligentie vereisen. Het is als het creëren van een digitaal brein dat kan denken, leren en problemen oplossen.

#### Belangrijke punten:

1. Nabootsen van menselijk denken: AI probeert menselijke denkprocessen na te bootsen, zoals redeneren, leren en begrijpen.
2. Leren uit gegevens: AI-systemen worden 'getraind' met grote hoeveelheden gegevens om patronen te herkennen en beslissingen te nemen.
3. Probleemoplossing: AI kan complexe problemen aanpakken en oplossingen vinden, vaak sneller dan mensen.
4. Aanpassing: Geavanceerde AI-systemen kunnen leren van nieuwe ervaringen en zich aanpassen aan nieuwe situaties.
5. Toepassingen: AI wordt gebruikt in veel gebieden, zoals:
    - [Spraakherkenning](https://www.youtube.com/watch?v=BOUTfUmI8vs) (bijv. Siri of Alexa)
    - [Gezichtsherkenning](https://www.youtube.com/watch?v=LHye0MHFvZk)
    - [Aanbevelingssystemen](https://www.youtube.com/watch?v=q5K6xyyQMFQ) (bijv. Google, Netflix of Spotify)
    - Zelfrijdende auto's
    - Medische diagnostiek
6. Verschillende types: Er zijn verschillende vormen van AI, van eenvoudige systemen die specifieke taken uitvoeren tot meer geavanceerde systemen die kunnen redeneren en leren zoals mensen. (Bron: Claude 3.5 sonnet)

## Wat is generatieve AI

Generatieve AI is een type kunstmatige intelligentie dat nieuwe dingen kan maken, zoals tekst, afbeeldingen of muziek.

Het werkt als volgt:

- Leren: De AI bestudeert enorme hoeveelheden bestaande gegevens, zoals boeken, artikelen of afbeeldingen.
- Patronen herkennen: Het systeem leert patronen en regels te herkennen in deze gegevens.
- Creëren: Wanneer je het iets vraagt te maken, gebruikt het deze geleerde patronen om iets nieuws te genereren.
- Aanpassen: Het past zijn creatie aan op basis van jouw specifieke verzoek.

Enkele voorbeelden:

- Chatbots die mensachtige gesprekken kunnen voeren
- AI die realistische afbeeldingen kan maken op basis van tekstbeschrijvingen
- Programma's die muziek of verhalen kunnen componeren

Het is als een zeer geavanceerde versie van autocomplete, maar dan voor allerlei soorten inhoud.

(Bron: Claude 3.5 sonnet)

## Wat betekent AI voor de wereld

- [Eric Smith former CEO van Google](https://www.youtube.com/watch?v=5qj1VCWmmmA)
- [Gen-3 example video-generation](https://www.youtube.com/watch?v=pGEW7AKcLrg)
- [Gemini Live](https://www.youtube.com/watch?v=OYhQxF_UxNw&t=48s)
- [Gemini Live voorbeelden](https://www.youtube.com/watch?v=tKyFeIZP6xc)
- [Apple Intelligence](https://www.youtube.com/watch?v=PugKQZHPut8) [en nog een](https://www.youtube.com/watch?v=TPe8revsg3k) [en de laatste....](https://www.youtube.com/watch?v=_eJy6QyHaFM)
- [Ted talk over audio computers](https://www.youtube.com/watch?v=L61Kbo3y218)

**Waarom is AI belangrijk?** AI heeft het potentieel om ons leven op vele manieren te verbeteren. Het kan ons helpen om productiever te zijn, betere beslissingen te nemen en nieuwe kennis te ontdekken.

## Links en Tests

- [Is dit door een mens of AI gemaakt?](https://tests.quest.nl/maatschappij-cultuur/test-dit-ai-door-een-mens-gemaakt)
- [Hoeveel weet jij van AI](https://tests.quest.nl/maatschappij-cultuur/test-hoeveel-weet-jij-van-ai)
- [Wat is generatieve AI](https://www.youtube.com/watch?v=rwF-X5STYks)

## Opdracht

- Zoek een groepje van ongeveer 4 personen
- Ga in overleg wat AI eigenlijk betekent:
    - Wat is wel AI en wat niet
    - Wat kan al met AI en wat kan niet of zal nooit kunnen denk je
- Schets een beeld van de toekomst over +/- 5 jaar.

### Onderwerpen

- [Wat is AI](#wat-is-ai)
- [AI = Kunstmatige intelligentie](#ai-%3D-kunstmatige-intelligentie)
- [Wat is generatieve AI](#wat-is-generatieve-ai)
- [Wat betekent AI voor de wereld](#wat-betekent-ai-voor-de-wereld)
- [Links en Tests](#links-en-tests)
- [Opdracht](#opdracht)
### Pagina's

[Introductie](/ai/introductie)

[Uitleg keuzedeel](/ai/uitleg-keuzedeel)

[Wat is AI](/ai/wat-is-ai)

[Starten met prompting](/ai/starten-met-prompting)

[Studeren met AI](/ai/studeren-met-ai)

[Machine learning](/ai/machine-learning)

[Robotica](/ai/robotica)

[AI en Healthcare](/ai/ai-en-healthcare)

[Zorgrobots](/ai/zorgrobots)

[Realities](/ai/realities)

[Internet of things](/ai/internet-of-things)

[Serious Games](/ai/serious-games)

[Sound and Vision](/ai/sound-and-vision)

[Ethiek en privacy](/ai/ethiek-en-privacy)

[Ethiek en privacy 2](/ai/ethiek-en-privacy-2)

[Design Thinking](/ai/design-thinking)

[AI Opdrachten](/ai/ai-opdrachten)

[Links](/ai/links)

[AI en design thinking](/ai/ai-en-design-thinking)

[Introductie](/ai/introductie)

[Uitleg keuzedeel](/ai/uitleg-keuzedeel)

[Wat is AI](/ai/wat-is-ai)

[Starten met prompting](/ai/starten-met-prompting)

[Studeren met AI](/ai/studeren-met-ai)

[Machine learning](/ai/machine-learning)

[Robotica](/ai/robotica)

[AI en Healthcare](/ai/ai-en-healthcare)

[Zorgrobots](/ai/zorgrobots)

[Realities](/ai/realities)

[Internet of things](/ai/internet-of-things)

[Serious Games](/ai/serious-games)

[Sound and Vision](/ai/sound-and-vision)

[Ethiek en privacy](/ai/ethiek-en-privacy)

[Ethiek en privacy 2](/ai/ethiek-en-privacy-2)

[Design Thinking](/ai/design-thinking)

[AI Opdrachten](/ai/ai-opdrachten)

[Links](/ai/links)

[AI en design thinking](/ai/ai-en-design-thinking)

# Artificial Intelligence

## Starten met prompting

Hier is een gestructureerd stappenplan om effectief te leren **prompten** voor AI-modellen zoals ChatGPT, DALL·E en andere generatieve AI-tools.

### **Stap 1: Basisbegrip van Prompting**

✅ **Leer wat een prompt is** Een **prompt** is de input die je geeft aan een AI-model om een gewenst antwoord te krijgen. Goede prompts zijn duidelijk, specifiek en doelgericht.

✅ **Begrijp de invloed van je woorden**

- Hoe specifieker je bent, hoe beter het resultaat.
- Gebruik context om betere antwoorden te krijgen.
- Experimenteer met de lengte: soms werkt een korte prompt beter, soms een langere.

### **Stap 2: Prompting Strategieën**

🔹 **Gebruik duidelijke instructies** 💡 *Voorbeeld (slecht)* : "Vertel iets over AI." 💡 *Voorbeeld (goed)* : "Geef een uitleg over AI voor mbo-studenten zonder technische achtergrond in max. 200 woorden."

🔹 **Voeg context toe** 💡 *Voorbeeld (slecht)* : "Schrijf een artikel over softwareontwikkeling." 💡 *Voorbeeld (goed)* : "Schrijf een artikel van 500 woorden over softwareontwikkeling, gericht op mbo-studenten, met praktische voorbeelden en een afsluitende samenvatting."

🔹 **Bepaal de stijl en toon** 💡 *Voorbeeld* : "Schrijf een informele blogpost over AI alsof je tegen een vriend praat." 💡 *Voorbeeld* : "Geef een academische uitleg over AI zoals in een wetenschappelijk artikel."

🔹 **Vraag om specifieke output formats** 💡 *Voorbeeld* : "Geef me een lijst met 5 tips over AI, elk met een korte uitleg." 💡 *Voorbeeld* : "Genereer een tabel waarin verschillende AI-modellen worden vergeleken op snelheid, nauwkeurigheid en kosten."

### **Stap 3: Testen en Verbeteren**

🔄 **Pas je prompt aan als het resultaat niet is wat je wilt**

- **Te vaag?** Voeg details toe.
- **Te lang antwoord?** Vraag om een kortere versie.
- **Niet relevant?** Geef extra context of herformuleer je vraag.

🎯 **Experimenteer met variaties**

- Probeer dezelfde vraag op verschillende manieren te stellen en bekijk hoe de AI reageert.

### **Stap 4: Geavanceerde Technieken**

🚀 **Chain-of-Thought (stap-voor-stap redenering)** Vraag AI om stap voor stap na te denken. 💡 *Voorbeeld* : "Leg stap voor stap uit hoe een neuraal netwerk werkt, alsof je het aan een beginner uitlegt."

🎭 **Rolgebaseerde prompts** Laat AI een rol aannemen voor betere resultaten. 💡 *Voorbeeld* : "Je bent een ervaren softwareontwikkelaar. Leg uit hoe AI de toekomst van programmeren beïnvloedt."

📌 **Few-shot en Zero-shot prompting**

- **Zero-shot** : Geen voorbeelden geven, AI moet het zelf bedenken.
- **Few-shot** : Een paar voorbeelden geven om de AI te sturen. 💡 *Voorbeeld* : "Hier zijn drie voorbeelden van AI-toepassingen in de zorg. Kun je nog drie nieuwe bedenken?"

### **Stap 5: Oefenen in Verschillende Domeinen**

🔹 **Tekstgeneratie** (ChatGPT)

- Schrijf een verhaal, artikel, samenvatting of dialoog.
- Vraag om alternatieve formuleringen.

🔹 **Afbeeldinggeneratie** (DALL·E)

- Geef een gedetailleerde beschrijving van een scène.
- Voeg stijlen en kleuren toe: *"Een futuristische stad in neonkleuren, cyberpunkstijl, nachtelijke setting."*

🔹 **Codegeneratie**

- Vraag AI om een specifiek script te genereren: *"Schrijf een Python-script om een CSV-bestand te analyseren en de gemiddelde waarde te berekenen."*

🔹 **Data-analyse**

- Vraag AI om tabellen, grafieken of samenvattingen van datasets.

### **Stap 6: Gebruik Prompting voor Onderwijs en Werk**

🎓 **In het onderwijs**

- Maak quizvragen of oefenopdrachten met AI.
- Gebruik AI als sparringpartner voor lesvoorbereiding.
- Laat AI complexe onderwerpen uitleggen op verschillende niveaus.

💼 **In de praktijk**

- Genereer marketingteksten of e-mails.
- Laat AI code debuggen of verbeteren.
- Gebruik AI als brainstormtool voor innovatie.

### **Stap 7: Blijf Verbeteren en Experimenteren**

🔄 **Feedback verwerken**

- Bekijk hoe AI reageert en verbeter je prompt.
- Vergelijk verschillende prompts en leer wat het beste werkt.

🧪 **Experimenteer met nieuwe technieken**

- Test **langere prompts** met meer context.
- Probeer **multimodale AI** (zoals ChatGPT met beeldherkenning).

🌍 **Deel je kennis**

- Bespreek je beste prompts met collega's of studenten.
- Experimenteer met AI in groepsopdrachten.

## **📚 Leren &amp; Begrijpen**

🔹 **Uitleg van moeilijke concepten**

- Vraag om een simpele uitleg alsof je 12 jaar oud bent. 💡 *"Leg uit wat een neuraal netwerk is alsof ik 12 ben."*
- Vraag om meerdere uitlegstijlen (technisch, eenvoudig, met analogieën).

🔹 **Samenvattingen maken**

- Laat ChatGPT een hoofdstuk of artikel samenvatten. 💡 *"Vat deze tekst samen in 5 kernpunten."*
- Vraag om een samenvatting op verschillende niveaus (korte versie, diepgaande versie).

🔹 **Flashcards genereren**

- Laat ChatGPT flashcards maken voor snelle herhaling. 💡 *"Maak 10 flashcards met vragen en antwoorden over de werking van databases."*

🔹 **Snel begrippen opzoeken**

- Gebruik ChatGPT als snelle encyclopedie om definities en context te krijgen. 💡 *"Wat is het verschil tussen supervised en unsupervised learning?"*

## **📝 Schrijven &amp; Structureren**

🔹 **Essays &amp; Scripties verbeteren**

- Laat je tekst nakijken op grammatica en stijl. 💡 *"Verbeter deze paragraaf en maak de zinnen vloeiender."*
- Vraag om een heldere structuur voor je essay. 💡 *"Geef een logische opbouw voor een betoog over AI in het onderwijs."*

🔹 **Herschrijven &amp; Samenvatten**

- Laat een tekst compacter of duidelijker herschrijven. 💡 *"Herschrijf deze alinea korter en krachtiger."*

🔹 **Titels en inleidingen genereren**

- Vraag om pakkende titels of inleidingen. 💡 *"Geef 5 pakkende titels voor een essay over cybersecurity."*

## **🎓 Studeren &amp; Examenvoorbereiding**

🔹 **Oefenvragen maken**

- Laat ChatGPT meerkeuzevragen of open vragen genereren. 💡 *"Maak 5 meerkeuzevragen over de Franse Revolutie."*

🔹 **Tentamens oefenen**

- Simuleer een mondeling examen met AI. 💡 *"Stel me 5 kritische vragen over de werking van een blockchain en geef daarna feedback op mijn antwoorden."*

🔹 **Leren met de Feynman-techniek**

- Laat AI je uitleg checken en verbeteren. 💡 *"Ik ga de wet van Newton uitleggen. Geef feedback op mijn uitleg en stel vragen als ik iets mis."*

🔹 **Samenvattingen laten controleren**

- Vraag AI om te checken of je samenvatting compleet is. 💡 *"Vergelijk deze samenvatting met de originele tekst en geef aan wat ontbreekt."*

## **💻 Coderen &amp; Technische Vaardigheden**

🔹 **Code uitleggen &amp; debuggen**

- Vraag AI om code te verklaren. 💡 *"Leg uit wat deze Python-code doet en verbeter de leesbaarheid."*
- Laat AI bugs vinden en oplossingen voorstellen. 💡 *"Ik krijg een foutmelding in deze code. Wat gaat er mis?"*

🔹 **Code optimaliseren**

- Vraag AI om efficiëntere code te schrijven. 💡 *"Optimaliseer deze SQL-query voor betere prestaties."*

🔹 **Programmeren leren**

- Vraag AI om stap-voor-stap uitleg van programmeerconcepten. 💡 *"Leg uit hoe een for-loop werkt in JavaScript en geef een voorbeeld."*

🔹 **Nieuwe technologieën begrijpen**

- Leer snel over AI, cybersecurity, webdevelopment, etc. 💡 *"Geef een korte introductie over machine learning in de gezondheidszorg."*

## **📊 Onderzoek &amp; Data-analyse**

🔹 **Hypotheses formuleren**

- Vraag AI om onderzoeksvragen of hypothesen. 💡 *"Bedenk 3 onderzoeksvragen over de impact van AI op onderwijs."*

🔹 **Data interpreteren**

- Laat AI datasets analyseren en patronen ontdekken. 💡 *"Analyseer deze data en vat de belangrijkste trends samen."*

🔹 **Grafieken en tabellen genereren**

- Vraag om visuele weergaven van data. 💡 *"Maak een overzichtstabel van de voor- en nadelen van Python versus Java."*

## **🛠️ Productiviteit &amp; Tijdbeheer**

🔹 **Planning en time management**

- Vraag AI om een studieplanning. 💡 *"Maak een 4-weken studieplan voor een tentamen wiskunde."*

🔹 **To-do lijsten genereren**

- Laat AI helpen bij het prioriteren van taken. 💡 *"Maak een takenlijst voor mijn project over AI in de zorg."*

🔹 **Pomodoro-timer en motivatie-tips**

- Vraag AI om focusstrategieën. 💡 *"Hoe kan ik me beter concentreren tijdens het studeren?"*

## **🎤 Presentaties &amp; Creativiteit**

🔹 **Presentaties voorbereiden**

- Vraag AI om een gestructureerde opzet. 💡 *"Maak een PowerPoint-outline over klimaatverandering."*

🔹 **Spreekvaardigheid oefenen**

- Simuleer een publiek en krijg feedback op je pitch. 💡 *"Ik ga een presentatie geven over AI. Kun je kritische vragen stellen?"*

🔹 **Creatieve ideeën genereren**

- Vraag AI om originele invalshoeken voor projecten. 💡 *"Geef 5 unieke projectideeën over duurzame technologie."*

## **🌍 Talen leren**

🔹 **Vertalingen &amp; taalcorrecties**

- Laat AI helpen met vertalingen en grammaticacontrole. 💡 *"Vertaal deze zin naar professioneel Engels."*

🔹 **Conversaties oefenen**

- Simuleer een dialoog in een andere taal. 💡 *"Voer een gesprek met me in het Frans over dagelijkse routines."*

🔹 **Taalregels en nuances leren**

- Vraag om uitleg van grammatica en zinsstructuren. 💡 *"Leg het verschil uit tussen 'ser' en 'estar' in het Spaans."*

## AI en de waarheid

### **Wat is bias? 🧠⚖️**

Bias betekent **vooringenomenheid** of **vertekening** in informatie. Dit kan onbewust in AI-modellen zitten door de manier waarop ze zijn getraind of de datasets die ze gebruiken. Bias kan ervoor zorgen dat bepaalde groepen, perspectieven of informatie worden bevoordeeld of juist worden uitgesloten.

#### **Verschillende soorten bias in AI**

🔹 **Data bias** - Als de dataset waarop AI is getraind scheef is, dan zal het model die scheve informatie weerspiegelen. 💡 *Bijvoorbeeld: Als een AI-model vooral Westerse literatuur heeft gelezen, zal het minder goed presteren op niet-Westerse perspectieven.*

🔹 **Algorithmic bias** - Het model kan bepaalde patronen versterken door de manier waarop het is geprogrammeerd. 💡 *Bijvoorbeeld: Een AI-systeem dat cv's beoordeelt en in het verleden vooral mannelijke kandidaten heeft gezien, kan onbewust vrouwen benadelen.*

🔹 **Selection bias** - Als de inputgegevens niet representatief zijn, kan AI een vertekend beeld geven. 💡 *Bijvoorbeeld: Als een AI voornamelijk nieuwsbronnen uit één politieke hoek gebruikt, kan het model bevooroordeeld lijken.*

🔹 **Confirmation bias** - AI-modellen kunnen patronen versterken die mensen al verwachten of vaak vragen. 💡 *Bijvoorbeeld: Als je AI vaak vraagt om negatieve informatie over een onderwerp, zal het dat ook eerder benadrukken.*

### **Waar moet je op letten bij de juistheid van informatie? 🔍**

Omdat AI-modellen niet zelf nadenken of waarheid controleren, is het belangrijk om kritisch te blijven. Hier zijn enkele **tips om AI-informatie te checken** :

✅ **Dubbelcheck bronnen** AI geeft niet altijd real-time of actuele informatie. Zoek zelf verder in betrouwbare bronnen zoals wetenschappelijke artikelen, nieuwswebsites en officiële documenten.

✅ **Let op de datum** AI kan verouderde informatie geven, omdat het model mogelijk niet is getraind op de nieuwste ontwikkelingen. Gebruik Google of andere zoekmachines om actuele gegevens te bevestigen.

✅ **Vraag om onderbouwing** Als AI een feit presenteert, vraag dan door: 💡 *"Kun je een bron of wetenschappelijk onderzoek noemen dat dit ondersteunt?"* Als AI dat niet kan, moet je extra voorzichtig zijn met de informatie.

✅ **Vergelijk met meerdere bronnen** Check of verschillende betrouwbare bronnen hetzelfde zeggen. Als AI iets beweert wat nergens anders wordt bevestigd, is er mogelijk iets mis.

✅ **Wees alert op absolute claims** Als AI zegt: *"Dit is 100% waar"* of *"Dit is altijd zo"* , wees dan kritisch. Wetenschap en kennis veranderen, en er zijn vaak nuances.

✅ **Pas op met juridische of medische adviezen** AI is geen vervanging voor een advocaat, arts of expert. Voor belangrijke beslissingen moet je altijd een professional raadplegen.

✅ **Check bias in AI's antwoorden** 💡 *Tip: Stel een vraag op verschillende manieren en kijk of het antwoord verandert.* Bijvoorbeeld:

- "Wat zijn de voordelen van AI?"
- "Wat zijn de nadelen van AI?" Door beide kanten te vragen, krijg je een evenwichtiger beeld.

### **Hoe kun je AI bewust gebruiken zonder misleid te worden?**

📌 **Gebruik AI als een assistent, niet als een waarheidmachine.** 📌 **Blijf zelf nadenken en kritisch evalueren.** 📌 **Vraag altijd: "Hoe weet ik dat dit klopt?"** 📌 **Gebruik AI om te brainstormen, niet om de absolute waarheid te krijgen.**

(LLM = Large Language Model zoals chatGPT of Claude etc.)

## Opdracht

- Zoek op [s-bb.nl](https://s-bb.nl/) naar het kwalificatiedossier van jouw opleiding
- Gebruik chatGPT (of een andere LLM) om een stappenplan te maken om je voor te bereiden op je studie.
- Blijf doorvragen zodat je een helder lesplan hebt en weet wat je komende week gaat doen voor je studie.
    - Houdt bij welke vragen je hebt gesteld (meestal doet je LLM dat al voor je).
    - Wat werkte goed en wat werkte minder goed.
- Hoe kan een LLM je helpen iets te leren (i.p.v. alleen maar goede antwoorden geven, waar jij zelf niet wijzer van wordt)

## Links

- [ChatGPT (USA)](https://chatgpt.com/)
- [Perplexity (chatten zonder inloggen!)](https://www.perplexity.ai/)
- [Claude (USA)](https://claude.ai/)
- [Mistral le chat (Uit frankrijk)](https://chat.mistral.ai/chat)
- [DeepSeek (Chinese LLM)](https://chat.deepseek.com/sign_in)
- [Gemini (van Google)](https://gemini.google.com/app?hl=nl)
- [Een eigen large language model installeren met Ollama](https://github.com/ollama/ollama) of via [Ollama](https://ollama.com/)
- [NotebookLM](https://notebooklm.google.com/)

### Onderwerpen

- [Starten met prompting](#starten-met-prompting)
- [📚 Leren &amp; Begrijpen](#%F0%9F%93%9A-leren-%26-begrijpen)
- [📝 Schrijven &amp; Structureren](#%F0%9F%93%9D-schrijven-%26-structureren)
- [🎓 Studeren &amp; Examenvoorbereiding](#%F0%9F%8E%93-studeren-%26-examenvoorbereiding)
- [💻 Coderen &amp; Technische Vaardigheden](#%F0%9F%92%BB-coderen-%26-technische-vaardigheden)
- [📊 Onderzoek &amp; Data-analyse](#%F0%9F%93%8A-onderzoek-%26-data-analyse)
- [🛠️ Productiviteit &amp; Tijdbeheer](#%F0%9F%9B%A0%EF%B8%8F-productiviteit-%26-tijdbeheer)
- [🎤 Presentaties &amp; Creativiteit](#%F0%9F%8E%A4-presentaties-%26-creativiteit)
- [🌍 Talen leren](#%F0%9F%8C%8D-talen-leren)
- [AI en de waarheid](#ai-en-de-waarheid)
- [Opdracht](#opdracht)
- [Links](#links)
### Pagina's

[Introductie](/examen/introductie)

[Examen 25187](/examen/examen-25187)

[Examen 25604](/examen/examen-25604)

[Casus briefing](/examen/casus-briefing)

[Examen 25998](/examen/examen-25998)

[Loopbaanbegeleiding](/examen/loopbaanbegeleiding)

[Introductie](/examen/introductie)

[Examen 25187](/examen/examen-25187)

[Examen 25604](/examen/examen-25604)

[Casus briefing](/examen/casus-briefing)

[Examen 25998](/examen/examen-25998)

[Loopbaanbegeleiding](/examen/loopbaanbegeleiding)

# Examenvoorbereiding

## Examen 25998 Software Developer

## Links

[Beoordelingsformulieren (25998)](https://static.edutorial.nl/examen/Beoordelingsonderleggers_SD_SD24_PF1_B1-K1-2_1v1.pdf)

### Onderwerpen

- [Examen 25998 Software Developer](#examen-25998-software-developer)
- [Links](#links)
### Pagina's

[Introductie](/examen/introductie)

[Examen 25187](/examen/examen-25187)

[Examen 25604](/examen/examen-25604)

[Casus briefing](/examen/casus-briefing)

[Examen 25998](/examen/examen-25998)

[Loopbaanbegeleiding](/examen/loopbaanbegeleiding)

[Introductie](/examen/introductie)

[Examen 25187](/examen/examen-25187)

[Examen 25604](/examen/examen-25604)

[Casus briefing](/examen/casus-briefing)

[Examen 25998](/examen/examen-25998)

[Loopbaanbegeleiding](/examen/loopbaanbegeleiding)

# Examenvoorbereiding

## Casus briefing

### Ontwikkeling van een Reserveringsapplicatie voor Vakantiepark

**Achtergrondinformatie Vakantiepark "De Zeebries"**

**Bedrijfsoverzicht:**

Vakantiepark "De Zeebries" is een middelgroot vakantiepark dat ligt aan de kust van Nederland, nabij het pittoreske dorpje Noordwijk. Het park biedt een ideale ontsnapping voor gezinnen, vrienden en bedrijven die op zoek zijn naar rust, avontuur en natuur. Met uitgestrekte duinen, het strand op loopafstand, en een scala aan faciliteiten, is "De Zeebries" al jaren een populaire bestemming voor vakanties, weekendjes weg, en groepsuitjes.

Het park bestaat uit ruim 50 bungalows, verspreid over een 10 hectare groot terrein, met uitzicht op de zee en omringd door bos. Naast de bungalows heeft het park een zwembad, een wellnesscentrum met sauna en jacuzzi, een restaurant, en een speeltuin voor kinderen. De combinatie van natuur, comfort en luxe maakt het park aantrekkelijk voor zowel jonge gezinnen als oudere stellen die op zoek zijn naar een rustige vakantie.

**Missie:**

De missie van "De Zeebries" is om hun gasten een onvergetelijke vakantie-ervaring te bieden door middel van uitstekende service, diverse en comfortabele accommodaties, en een breed scala aan faciliteiten. Het vakantiepark wil zijn klanten het gevoel geven dat ze echt kunnen ontsnappen aan de drukte van het dagelijks leven, terwijl ze genieten van de schoonheid van de natuur en de gezelligheid van het park.

**Visie:**

De visie van "De Zeebries" is om de komende jaren uit te breiden en een grotere doelgroep aan te trekken, inclusief internationale reizigers. Het park wil investeren in duurzaamheid en het verbeteren van de klantenservice, met als doel om de gasten een unieke ervaring te bieden in zowel het hoogseizoen als het laagseizoen.

### Samenvatting

Vakantiepark "De Zeebries" is een klantgericht vakantiepark met een rijke historie aan het bieden van diverse en comfortabele accommodaties, zowel voor kleine gezinnen als voor grotere groepen. De ontwikkeling van een nieuwe reserveringsapplicatie is essentieel voor het verbeteren van zowel de gastbeleving als de interne bedrijfsprocessen. Met de focus op klanttevredenheid, duurzaamheid en innovatie wil het vakantiepark zijn concurrentiepositie versterken en zich verder uitbreiden in zowel de nationale als internationale markten.

**Doel van de Applicatie**

De beheerder van een vakantiepark wil een gebruiksvriendelijke en efficiënte applicatie ontwikkelen voor het reserveren van vakantiebungalows. De applicatie moet het voor bezoekers eenvoudig maken om een bungalow te reserveren, terwijl het voor de parkbeheerder gemakkelijk moet zijn om de reserveringen en de bijbehorende administratie te beheren. De applicatie moet flexibel zijn om meerdere bungalowtypes en toekomstige uitbreidingen te ondersteunen.

**Bungalowtypes en Kenmerken**

Er zijn drie hoofdcategorieën van bungalows die momenteel beschikbaar zijn:

1. **Garnaal (4 personen, 2 slaapkamers)**
    - Basisprijs per dag: €100
    - Voorzieningen kunnen variëren: open haard, ligbad, etc.
2. **Krab (6 personen, 3 slaapkamers)**
    - Basisprijs per dag: €120
    - Voorzieningen kunnen variëren: sauna, open haard, etc.
3. **Kreeft (8 personen, 3 slaapkamers)**
    - Basisprijs per dag: €150
    - Voorzieningen kunnen variëren: jacuzzi, ligbad, sauna, etc.

Er kunnen later nieuwe bungalowtypes worden toegevoegd. De prijs per dag is afhankelijk van het type bungalow en de extra voorzieningen die aanwezig zijn in de bungalow.

**Voorzieningen**

Voorzieningen kunnen per bungalow verschillen, zelfs binnen hetzelfde type bungalow. Denk hierbij aan:

- **Open haard**
- **Ligbad**
- **Sauna**
- **Jacuzzi**
- **Zwemparadijs toegang** (niet voor alle bungalows beschikbaar)
- **Wifi**
- **Airconditioning**

Deze voorzieningen kunnen invloed hebben op de huurprijs van de bungalow en moeten als optionele keuzes worden opgeslagen voor elke reservering.

**Reserveringen en Beheer**

1. **Hoofdhuurder** Elke reservering heeft één hoofdhuurder, de persoon die de boeking maakt en verantwoordelijk is voor de betaling. De hoofdhuurder kan meerdere bungalows tegelijk huren voor een groep (bijvoorbeeld als een familie meerdere bungalows boekt). Gegevens die voor de hoofdhuurder worden opgeslagen:
    - Naam
    - Adres
    - Postcode
    - Telefoonnummer
    - E-mailadres
2. **Reserveringsdetails** De volgende gegevens moeten worden opgeslagen per reservering:
    - **Reserveringsdatum** : de datum waarop de reservering werd gemaakt.
    - **Aankomst- en vertrekdatum** : de data waarop de hoofdhuurder en zijn gezelschap het park binnenkomen en verlaten.
    - **Bungalows die worden gehuurd** : Dit kan één of meerdere bungalows zijn.
    - **Aantal gasten per bungalow** : Hoeveel mensen er in elke bungalow verblijven. Dit is vooral belangrijk voor grotere groepen die meerdere bungalows reserveren.
3. **Prijsberekening en Betaling** De applicatie moet automatisch de huurprijs berekenen op basis van de bungalowtypes en de gekozen voorzieningen. De prijs moet rekening houden met:
    - Het type bungalow
    - Het aantal gasten
    - De huurperiode (aantal nachten)
    - De gekozen extra voorzieningen

De beheerder moet de mogelijkheid hebben om betalingsstatussen bij te houden: betaald, gedeeltelijk betaald, niet betaald.

**Flexibiliteit en Schaalbaarheid**

De applicatie moet flexibel zijn om nieuwe bungalowtypes toe te voegen, samen met hun specifieke prijsstelling en beschikbare voorzieningen. Ook moeten er makkelijk aanpassingen kunnen worden gedaan voor de prijzen per seizoen, bijvoorbeeld bij feestdagen of vakantieperiodes.

**Functionaliteiten van de Applicatie**

1. **Reserveren**
    - Hoofdhuurder kan een reservering maken door bungalowtype, voorzieningen en het aantal gasten te selecteren.
    - Aankomst- en vertrekdatum selecteren.
    - Overzicht van de prijs per bungalow en de totale prijs van de reservering.
    - Betalingsmogelijkheden via de applicatie (creditcard, iDEAL, etc.).
    - Mogelijkheid voor de hoofdhuurder om meerdere bungalows tegelijk te reserveren voor een grotere groep.
2. **Beheerder's Dashboard**
    - Overzicht van alle reserveringen, inclusief het aantal geboekte bungalows, de huurprijzen en de huurdersinformatie.
    - Mogelijkheid om reserveringen te bewerken (bijvoorbeeld wijziging in het aantal gasten of bungalowtype).
    - Prijsberekeningen voor nieuwe reserveringen (met flexibele prijsopties).
    - Betalingsstatussen bijhouden.
    - Rapportages over het aantal reserveringen per periode en de totale omzet.
3. **Zoeken en Filteren**
    - Gebruikers kunnen zoeken naar bungalows op basis van type, aantal gasten, voorzieningen en beschikbaarheid.
    - Filteren op basis van prijs, type bungalow en voorzieningen.
    - De applicatie moet de beschikbaarheid van bungalows per datum tonen en automatisch reserveringen blokkeren wanneer een bungalow al geboekt is.
4. **Bevestiging en Herinneringen**
    - Na reservering ontvangt de hoofdhuurder een bevestiging per e-mail met alle details van de reservering (aankomst- en vertrekdatum, bungalows, prijs, betalingen).
    - Herinneringen per e-mail of SMS voor aankomende aankomstdata en betalingsherinneringen.
5. **Flexibele Tarieven en Kortingssystemen**
    - De beheerder kan kortingscodes toevoegen, bijvoorbeeld voor last-minute boekingen, seizoenaanbiedingen of groepskortingen.
    - Dynamische prijsstelling voor bepaalde periodes, zoals feestdagen of vakantieperioden.

**Toekomstige Uitbreidingen**

- **Nieuwe Bungalowtypes** : De applicatie moet eenvoudig uitbreidbaar zijn met nieuwe bungalowtypes. Elk nieuw type kan nieuwe eigenschappen en prijzen hebben, evenals eigen voorzieningen.
- **Beheer van Actieve en Beschikbare Voorzieningen** : Voorzieningen kunnen variëren per bungalowtype, maar ook per bungalow zelf. De applicatie moet het mogelijk maken om een lijst van beschikbare voorzieningen bij te werken en toe te voegen aan nieuwe bungalows.
- **Taalkeuze** : De applicatie kan in meerdere talen beschikbaar worden gesteld (bijvoorbeeld Engels, Duits, Nederlands) om het internationale publiek te bedienen.

### Scenario's en Voorbeelden

1. **Familie Jansen Reservering** Jan Jansen boekt een bungalow voor 6 personen. Hij kiest een **Krab** bungalow voor zijn gezin van 4 en boekt daarnaast een **Garnaal** bungalow voor zijn ouders, totaal 2 bungalows. Jan kiest voor voorzieningen zoals een open haard en een ligbad in de bungalow van zijn ouders en een sauna voor de Krab bungalow. De applicatie berekent automatisch de totale prijs en biedt de mogelijkheid om online te betalen.
2. **Groepsboeking van Vriendengroep** Een groep van 10 vrienden boekt 2 **Kreeft** bungalows voor hun vakantie. Ze vragen om een jacuzzi in beide bungalows. De applicatie berekent de prijs per nacht en toont de beschikbaarheid van beide bungalows op de gewenste datums.
3. **Beheerder Instellingen** De parkbeheerder voegt een nieuwe bungalowcategorie **Zeester** toe, met 4 slaapkamers en geschikt voor 8 personen. De beheerder past de prijs per nacht aan op basis van het type en de gekozen voorzieningen zoals een buitenzwembad.

Met deze casus is de toepassing van de applicatie voor reserveringen duidelijk gedefinieerd. Het biedt zowel flexibiliteit voor gebruikers als beheerders, met mogelijkheden voor groei in de toekomst.

### Onderwerpen

- [Casus briefing](#casus-briefing)
### Pagina's

[Introductie](/ai/introductie)

[Uitleg keuzedeel](/ai/uitleg-keuzedeel)

[Wat is AI](/ai/wat-is-ai)

[Starten met prompting](/ai/starten-met-prompting)

[Studeren met AI](/ai/studeren-met-ai)

[Machine learning](/ai/machine-learning)

[Robotica](/ai/robotica)

[AI en Healthcare](/ai/ai-en-healthcare)

[Zorgrobots](/ai/zorgrobots)

[Realities](/ai/realities)

[Internet of things](/ai/internet-of-things)

[Serious Games](/ai/serious-games)

[Sound and Vision](/ai/sound-and-vision)

[Ethiek en privacy](/ai/ethiek-en-privacy)

[Ethiek en privacy 2](/ai/ethiek-en-privacy-2)

[Design Thinking](/ai/design-thinking)

[AI Opdrachten](/ai/ai-opdrachten)

[Links](/ai/links)

[AI en design thinking](/ai/ai-en-design-thinking)

[Introductie](/ai/introductie)

[Uitleg keuzedeel](/ai/uitleg-keuzedeel)

[Wat is AI](/ai/wat-is-ai)

[Starten met prompting](/ai/starten-met-prompting)

[Studeren met AI](/ai/studeren-met-ai)

[Machine learning](/ai/machine-learning)

[Robotica](/ai/robotica)

[AI en Healthcare](/ai/ai-en-healthcare)

[Zorgrobots](/ai/zorgrobots)

[Realities](/ai/realities)

[Internet of things](/ai/internet-of-things)

[Serious Games](/ai/serious-games)

[Sound and Vision](/ai/sound-and-vision)

[Ethiek en privacy](/ai/ethiek-en-privacy)

[Ethiek en privacy 2](/ai/ethiek-en-privacy-2)

[Design Thinking](/ai/design-thinking)

[AI Opdrachten](/ai/ai-opdrachten)

[Links](/ai/links)

[AI en design thinking](/ai/ai-en-design-thinking)

# Artificial Intelligence

## Ethiek en privacy

- [De AI Act en het onderwijs (podcast)](https://podcasts.apple.com/nl/podcast/de-ai-act-en-het-onderwijs/id1661184205?i=1000670002306)

De AI Act is een nieuwe wet die de Europese Unie aan het maken is. AI staat voor Artificial Intelligence, oftewel kunstmatige intelligentie. Dit zijn computersystemen die kunnen leren en zelfstandig beslissingen kunnen nemen.

De belangrijkste punten van de AI Act zijn:

1. Veiligheid: AI-systemen moeten veilig zijn en mensen geen schade toebrengen.
2. Eerlijkheid: AI mag niet discrimineren of oneerlijk zijn tegen bepaalde groepen mensen.
3. Transparantie: Bedrijven moeten uitleggen hoe hun AI werkt en beslissingen neemt.
4. Menselijke controle: Er moet altijd een mens zijn die toezicht houdt op belangrijke beslissingen van AI.

Voor mensen die AI willen gebruiken in hun werk betekent dit:

1. Ze moeten goed nadenken over hoe ze AI inzetten en of het veilig en eerlijk is.
2. Ze moeten kunnen uitleggen hoe hun AI-systeem werkt.
3. Ze moeten zorgen dat er altijd menselijke controle is bij belangrijke beslissingen.
4. Ze moeten zich houden aan de regels van de AI Act, anders kunnen ze boetes krijgen.

starten vanaf 09:06 over AI

## Security

- [AI Bedreigingen](https://www.youtube.com/watch?v=_aSOYtVxbu0)
- [Cloning Fraude - Fake kidnapping](https://www.youtube.com/watch?v=Dfo2MMGZTvU)
- [Scams in 2024](https://www.youtube.com/watch?v=JKNtt_nPmnU)

## Scams 2024

Hier is een overzicht van alle besproken onderwerpen en een korte uitleg over elk onderwerp:

- **Recovery Scams** : Oplichters maken misbruik van mensen die al zijn opgelicht door te doen alsof ze hun geld kunnen terugkrijgen. Dit gebeurt vaak in de commentaarsecties van video's over oplichting.
- **Valse AI-gegenereerde producten** : Oplichters gebruiken AI om realistische afbeeldingen van producten te maken die niet echt zijn. Deze producten worden vaak tegen lage prijzen aangeboden op sites zoals Facebook Marketplace en Etsy.
- **Deepfake Celebrity Endorsements** : Oplichters gebruiken AI om video's te maken waarin beroemdheden producten aanbevelen die nep zijn. Deze video's bevatten vaak voice-cloning om het te laten lijken alsof de beroemdheid echt praat.
- **App Download Phone Scam** : Oplichters bellen mensen en doen zich voor als wetshandhavers. Ze beweren dat er een rechtszaak tegen je loopt en sturen je naar een app om je zaak te bekijken. De app is malware die je bankgegevens steelt.
- **iCloud Lock Removal Scam** : Oplichters richten zich op mensen met een gestolen telefoon en proberen hen te overtuigen de iCloud-vergrendeling te verwijderen. Ze gebruiken intimidatie en bedreigingen om hun slachtoffers te manipuleren.
- **Fysieke postzending** : Oplichters sturen nep-rekeningen en overheidsdocumenten per post om mensen geld af te troggelen.
- **SAT/ACT oplichting** : Oplichters bellen ouders van middelbare scholieren en beweren dat hun kind testvoorbereidingsmateriaal heeft besteld. Ze gebruiken echte namen en informatie om het geloofwaardiger te maken.
- **Jurydienst oplichting** : Oplichters bellen mensen en doen alsof ze van de politie of de overheid zijn. Ze beweren dat er een arrestatiebevel tegen je is omdat je niet bent komen opdagen voor de jurydienst.
- **Pump Switching** : Oplichters op benzinestations bieden aan te helpen met het terugplaatsen van het benzinepistool, maar doen dit niet goed, waardoor de vorige klant voor hun benzine betaalt.
- **Ozempic Verkoper Oplichting** : Oplichters maken misbruik van de schaarste aan Ozempic, een medicijn voor gewichtsverlies, door nepwebsites op te zetten die het medicijn zonder recept aanbieden.

**Algemene waarschuwing voor AI-afbeeldingen** : De technologie achter AI-afbeeldingen verbetert snel. In de toekomst zal het steeds moeilijker worden om nep-AI-afbeeldingen van echte foto's te onderscheiden. Wees voorzichtig met wat je online ziet.

## AI-Klonen: Ethiek en Toepassingen

#### Overzicht

Deze les is ontworpen om je begrip van AI-klonen te verdiepen, zoals besproken in de verstrekte video-transcriptie. We zullen de ethische implicaties en potentiële toepassingen van deze snel evoluerende technologie onderzoeken.

#### Belangrijke Termen

- **AI-kloon:** Een digitale replica van een persoon, getraind op hun publieke profiel en in staat om hun uiterlijk, stem en zelfs gedachten na te bootsen.CEO-fraudeEen vorm van oplichting waarbij criminelen zich voordoen als een CEO of andere hooggeplaatste functionaris om werknemers geld te laten overmaken.
- **Deepfake:** Een video of audio-opname die is gemanipuleerd met behulp van AI om iemand iets te laten zeggen of doen dat ze in werkelijkheid niet hebben gedaan.Bespoke chatbotEen chatbot die is ontworpen en getraind voor een specifiek doel of een specifiek publiek.
- **Digitale tweeling:** Een virtuele representatie van een fysiek object of systeem.

## Auteursrecht

- Kun en mag je GenAI gebruiken voor teksten ? [APA richtlijnen voor generatieve AI](https://auteursrechten.nl/wp-content/uploads/2024/05/De-APA-richtlijnen-uitgelegd-Generatieve-AI-Versie-1.0.pdf)

### Onderwerpen

- [Ethiek en privacy](#ethiek-en-privacy)
- [Security](#security)
- [Scams 2024](#scams-2024)
- [AI-Klonen: Ethiek en Toepassingen](#ai-klonen%3A-ethiek-en-toepassingen)
- [Auteursrecht](#auteursrecht)
### Pagina's

[Introductie](/ai/introductie)

[Uitleg keuzedeel](/ai/uitleg-keuzedeel)

[Wat is AI](/ai/wat-is-ai)

[Starten met prompting](/ai/starten-met-prompting)

[Studeren met AI](/ai/studeren-met-ai)

[Machine learning](/ai/machine-learning)

[Robotica](/ai/robotica)

[AI en Healthcare](/ai/ai-en-healthcare)

[Zorgrobots](/ai/zorgrobots)

[Realities](/ai/realities)

[Internet of things](/ai/internet-of-things)

[Serious Games](/ai/serious-games)

[Sound and Vision](/ai/sound-and-vision)

[Ethiek en privacy](/ai/ethiek-en-privacy)

[Ethiek en privacy 2](/ai/ethiek-en-privacy-2)

[Design Thinking](/ai/design-thinking)

[AI Opdrachten](/ai/ai-opdrachten)

[Links](/ai/links)

[AI en design thinking](/ai/ai-en-design-thinking)

[Introductie](/ai/introductie)

[Uitleg keuzedeel](/ai/uitleg-keuzedeel)

[Wat is AI](/ai/wat-is-ai)

[Starten met prompting](/ai/starten-met-prompting)

[Studeren met AI](/ai/studeren-met-ai)

[Machine learning](/ai/machine-learning)

[Robotica](/ai/robotica)

[AI en Healthcare](/ai/ai-en-healthcare)

[Zorgrobots](/ai/zorgrobots)

[Realities](/ai/realities)

[Internet of things](/ai/internet-of-things)

[Serious Games](/ai/serious-games)

[Sound and Vision](/ai/sound-and-vision)

[Ethiek en privacy](/ai/ethiek-en-privacy)

[Ethiek en privacy 2](/ai/ethiek-en-privacy-2)

[Design Thinking](/ai/design-thinking)

[AI Opdrachten](/ai/ai-opdrachten)

[Links](/ai/links)

[AI en design thinking](/ai/ai-en-design-thinking)

# Artificial Intelligence

## Ethiek en privacy 2

## AI Nightmare

- **Concentratie van macht:** De hoge kosten van het ontwikkelen van AI-modellen maken het voor academici en kleine bedrijven bijna onmogelijk om te concurreren met technologiegiganten. Dit creëert een oligopolie waarin een handvol bedrijven de markt domineren.
- **Stifling van innovatie:** De dominantie van grote bedrijven belemmert innovatie omdat kleinere spelers en alternatieve benaderingen worden verdrongen.
- **Surveillancekapitalisme:** Bedrijven zoals OpenAI lijken zich te richten op surveillancekapitalisme om winst te genereren. Dit roept zorgen op over privacy en de bescherming van auteursrechten.
    - **Integratie van persoonlijke data:** Marcus stelt dat OpenAI probeert toegang te krijgen tot "al je documenten, al je agenda's, al je e-mails". Dit suggereert dat het bedrijf persoonlijke data wil gebruiken om zijn AI-modellen te trainen en te personaliseren, wat kenmerkend is voor surveillancekapitalisme.
    - **Aanschaf van een webcam-bedrijf:** OpenAI's aankoop van een deel van een webcam-bedrijf wordt genoemd als een aanwijzing voor hun mogelijke verschuiving naar surveillance. Hoewel de bronnen niet specificeren welk bedrijf dit is, impliceert het dat OpenAI data van webcams wil verzamelen.
    - **Voormalig NSA-lid in de raad van bestuur:** De benoeming van een voormalig lid van de National Security Agency (NSA) in de raad van bestuur van OpenAI wordt gezien als een teken dat het bedrijf zich richt op surveillance. Dit suggereert een mogelijke samenwerking met overheidsinstanties om toegang te krijgen tot persoonlijke data.
- **Behoefte aan regulering:** Deelnemers aan de discussie pleiten voor overheidsregulering om de macht van technologiebedrijven in te perken en de ontwikkeling van AI te sturen. Ze benadrukken dat regulering innovatie niet noodzakelijkerwijs hindert, zoals de technologie-industrie vaak beweert.
- **Financiële zeepbel:** Er wordt gesuggereerd dat de huidige waardering van AI-bedrijven zoals OpenAI een financiële zeepbel zou kunnen zijn, omdat de beloofde winsten nog niet zijn gerealiseerd.
- **Ethische en maatschappelijke implicaties:** De discussie benadrukt de ethische en maatschappelijke implicaties van AI, zoals de risico's van deepfakes en de mogelijke negatieve gevolgen voor kunstenaars en schrijvers.

**Oplossingen die worden voorgesteld zijn:**

- **Overheidsregulering:** Er is behoefte aan wetgeving die de markt openbreekt, privacy beschermt en ervoor zorgt dat de voordelen van AI opwegen tegen de risico's.
- **Overheidsinvesteringen:** Meer overheidsfinanciering voor onderzoek naar alternatieven voor de huidige AI-modellen kan helpen om innovatie te stimuleren.
- **Boycots:** Consumenten kunnen technologiebedrijven boycotten die onethische praktijken hanteren, zoals het gebruik van auteursrechtelijk beschermd materiaal zonder toestemming.

### Onderwerpen

- [Ethiek en privacy 2](#ethiek-en-privacy-2)
- [AI Nightmare](#ai-nightmare)
### Pagina's

[FarOut Project](/projecten/farout-project)

[Introductie](/projecten/introductie)

[Projectmanagement](/projecten/projectmanagement)

[Documentatie](/projecten/documentatie)

[Userstories](/projecten/userstories)

[Klassediagram](/projecten/klassediagram)

[Activiteitendiagram](/projecten/activiteitendiagram)

[Planning poker](/projecten/planning-poker)

[Retrospective](/projecten/retrospective)

[Poor man's API](/projecten/poor-man's-api)

[Simple Laravel API](/projecten/simple-laravel-api)

[Swaggie](/projecten/swaggie)

[Serial downloader](/projecten/serial-downloader)

[FarOut Project](/projecten/farout-project)

[Introductie](/projecten/introductie)

[Projectmanagement](/projecten/projectmanagement)

[Documentatie](/projecten/documentatie)

[Userstories](/projecten/userstories)

[Klassediagram](/projecten/klassediagram)

[Activiteitendiagram](/projecten/activiteitendiagram)

[Planning poker](/projecten/planning-poker)

[Retrospective](/projecten/retrospective)

[Poor man's API](/projecten/poor-man's-api)

[Simple Laravel API](/projecten/simple-laravel-api)

[Swaggie](/projecten/swaggie)

[Serial downloader](/projecten/serial-downloader)

# Projecten

## Userstories

#### Wat is een user story?

Een user story is een korte, eenvoudige beschrijving van een functie of behoefte, gezien vanuit het perspectief van de eindgebruiker. Het helpt teams te begrijpen wat er moet worden ontwikkeld en waarom. Een typische user story wordt geformuleerd als:

*Als [type gebruiker] wil ik [doel of actie] zodat [reden of voordeel].*

Bijvoorbeeld:

*Als student wil ik mijn opdrachten kunnen inleveren via een online portal zodat ik feedback kan krijgen van mijn docent.*

#### Waarom gebruik je user stories?

1. **Gebruikersgericht werken** - Het dwingt ontwikkelaars om zich te focussen op de echte behoeften van gebruikers.
2. **Communicatie verbeteren** - Teams (ontwikkelaars, product owners, stakeholders) kunnen sneller afstemmen.
3. **Flexibiliteit** - User stories zijn makkelijk aanpasbaar bij veranderende behoeften.
4. **Beter testen en accepteren** - Ze helpen bij het opstellen van acceptatiecriteria, die gebruikt kunnen worden voor testen.

## Testen

Om te testen of je code voldoet aan een user story, doorloop je de volgende stappen:

#### Definieer acceptatiecriteria

Bij elke user story horen **acceptatiecriteria** . Dit zijn concrete voorwaarden waaraan de implementatie moet voldoen.

Voorbeeld acceptatiecriteria voor bovenstaande user story:

- De student kan succesvol een bestand uploaden via het portal.
- De docent kan het ingeleverde werk bekijken en voorzien van feedback.
- Er verschijnt een foutmelding als een bestand groter is dan 10MB.

#### Code testen

Je kunt geautomatiseerde tests schrijven die controleren of de functionaliteit werkt zoals verwacht (unit-testing).

Bijvoorbeeld in **Python met pytest** :

```
def test_file_upload ( ) : response = upload_file ( "test_document.pdf" ) assert response . status_code == 200 assert response . json ( ) [ "message" ] == "Bestand succesvol geüpload"
def test_large_file_rejection ( ) : response = upload_file ( "large_document.pdf" ) # >10MB assert response . status_code == 400 assert "Bestand te groot" in response . json ( ) [ "error" ]
```

of in PHP met PHPUnit

```
<?php
use PHPUnit \ Framework \ TestCase ;
require 'upload.php' ;
class FileUploadTest extends TestCase { public function testFileUpload ( ) { $mockFile = [ "name" => "test_document.pdf" , "tmp_name" => "/tmp/phpYzdqkD" , "size" => 5000000 // 5MB ] ; $response = uploadFile ( $mockFile ) ; $this -> assertEquals ( 200 , $response [ "status" ] ) ; $this -> assertEquals ( "Bestand succesvol geüpload" , $response [ "message" ] ) ; } public function testLargeFileRejection ( ) { $mockFile = [ "name" => "large_document.pdf" , "tmp_name" => "/tmp/phpYzdqkD" , "size" => 11 * 1024 * 1024 // 11MB ] ; $response = uploadFile ( $mockFile ) ; $this -> assertEquals ( 400 , $response [ "status" ] ) ; $this -> assertEquals ( "Bestand te groot" , $response [ "error" ] ) ; }
}
?>
```

en ook in javascript met jest

```
const uploadFile = require ( "./upload" ) ;
test ( "Bestand succesvol geüpload" , ( ) => { const mockFile = { name : "test_document.pdf" , data : Buffer . from ( "Dit is een testbestand" ) , size : 5 * 1024 * 1024 , // 5MB } ; const response = uploadFile ( mockFile ) ; expect ( response . status ) . toBe ( 200 ) ; expect ( response . message ) . toBe ( "Bestand succesvol geüpload" ) ;
} ) ;
test ( "Bestand te groot foutmelding" , ( ) => { const mockFile = { name : "large_document.pdf" , data : Buffer . from ( "Dit is een groot bestand" ) , size : 11 * 1024 * 1024 , // 11MB } ; const response = uploadFile ( mockFile ) ; expect ( response . status ) . toBe ( 400 ) ; expect ( response . error ) . toBe ( "Bestand te groot" ) ;
} ) ;
```

## Samenvatting

- User stories helpen om gebruikersgericht te werken.
- Je test of de applicatie voldoet door acceptatiecriteria vast te stellen.
- Unit- en integratietests helpen om de functionaliteit van je code automatisch te controleren.

### Onderwerpen

- [Userstories](#userstories)
- [Testen](#testen)
- [Samenvatting](#samenvatting)
### Pagina's

[FarOut Project](/projecten/farout-project)

[Introductie](/projecten/introductie)

[Projectmanagement](/projecten/projectmanagement)

[Documentatie](/projecten/documentatie)

[Userstories](/projecten/userstories)

[Klassediagram](/projecten/klassediagram)

[Activiteitendiagram](/projecten/activiteitendiagram)

[Planning poker](/projecten/planning-poker)

[Retrospective](/projecten/retrospective)

[Poor man's API](/projecten/poor-man's-api)

[Simple Laravel API](/projecten/simple-laravel-api)

[Swaggie](/projecten/swaggie)

[Serial downloader](/projecten/serial-downloader)

[FarOut Project](/projecten/farout-project)

[Introductie](/projecten/introductie)

[Projectmanagement](/projecten/projectmanagement)

[Documentatie](/projecten/documentatie)

[Userstories](/projecten/userstories)

[Klassediagram](/projecten/klassediagram)

[Activiteitendiagram](/projecten/activiteitendiagram)

[Planning poker](/projecten/planning-poker)

[Retrospective](/projecten/retrospective)

[Poor man's API](/projecten/poor-man's-api)

[Simple Laravel API](/projecten/simple-laravel-api)

[Swaggie](/projecten/swaggie)

[Serial downloader](/projecten/serial-downloader)

# Projecten

## Klassediagram

#### 1. Duidelijke structuur van het systeem

- Een klassediagram toont welke klassen er zijn, welke eigenschappen ze hebben en hoe ze met elkaar verbonden zijn.
- Dit helpt ontwikkelaars om te begrijpen hoe data wordt beheerd en verwerkt.

#### 2. Ondersteunt Object-Georiënteerd Ontwerp (OOD)

- Het laat encapsulatie, overerving en polymorfisme zien, wat essentieel is voor goed gestructureerde en herbruikbare code.
- Ontwikkelaars kunnen hiermee een duidelijk objectmodel opzetten voordat ze beginnen met coderen.

#### 3. Beter beheer van relaties en afhankelijkheden

- Het diagram maakt onderscheid tussen:
    - Associatie (standaard relatie tussen objecten),
    - Aggregatie (een object bevat een ander, maar ze kunnen onafhankelijk bestaan),
    - Compositie (een object bevat een ander, en ze zijn afhankelijk van elkaar),
    - Generalizatie (overerving) (een subklasse erft eigenschappen en methoden van een superklasse).
- Dit voorkomt te sterke afhankelijkheden, wat onderhoud en uitbreidingen makkelijker maakt.

#### 4. Efficiënte communicatie tussen teams

- Ontwikkelaars, architecten en testers kunnen het klassediagram gebruiken als gemeenschappelijke taal.
- Stakeholders kunnen snel zien hoe het systeem is opgebouwd zonder in de code te duiken.

#### 5. Ondersteunt database-ontwerp

- Klassediagrammen helpen bij het ontwerpen van de relationele database door inzicht te geven in entiteiten en hun relaties.
- Kan direct worden vertaald naar databasestructuren (tabellen, sleutels en relaties).

#### 6. Makkelijk uitbreidbaar en onderhoudbaar

- Door een duidelijke class-based architectuur is het eenvoudiger om later functionaliteiten toe te voegen of te wijzigen zonder het hele systeem te herschrijven.
- Vergemakkelijkt refactoring en modulariteit van code.

Een School heeft Docenten en Studenten.

- Een Docent kan meerdere Studenten begeleiden (associatie).
- Een Student heeft meerdere Vakken (aggregatie, want vakken bestaan ook zonder student).
- Een Vak heeft een Lesmateriaal, dat er altijd bij hoort (compositie).
- Docent en Student erven van de klasse Persoon (generalisatie).
- Overerving (inheritance) → `Persoon` wordt geërfd door `Docent` en `Student` .
- Associatie → `Docent` begeleidt `Student` .
- Aggregatie → `Student` volgt `Vak` (vakken kunnen onafhankelijk bestaan).
- Compositie → `Vak` bevat `Lesmateriaal` (lesmateriaal hoort onlosmakelijk bij een vak).

classdiagram voorbeeld

<!-- image -->

### Onderwerpen

- [Klassediagram](#klassediagram)
### Pagina's

[FarOut Project](/projecten/farout-project)

[Introductie](/projecten/introductie)

[Projectmanagement](/projecten/projectmanagement)

[Documentatie](/projecten/documentatie)

[Userstories](/projecten/userstories)

[Klassediagram](/projecten/klassediagram)

[Activiteitendiagram](/projecten/activiteitendiagram)

[Planning poker](/projecten/planning-poker)

[Retrospective](/projecten/retrospective)

[Poor man's API](/projecten/poor-man's-api)

[Simple Laravel API](/projecten/simple-laravel-api)

[Swaggie](/projecten/swaggie)

[Serial downloader](/projecten/serial-downloader)

[FarOut Project](/projecten/farout-project)

[Introductie](/projecten/introductie)

[Projectmanagement](/projecten/projectmanagement)

[Documentatie](/projecten/documentatie)

[Userstories](/projecten/userstories)

[Klassediagram](/projecten/klassediagram)

[Activiteitendiagram](/projecten/activiteitendiagram)

[Planning poker](/projecten/planning-poker)

[Retrospective](/projecten/retrospective)

[Poor man's API](/projecten/poor-man's-api)

[Simple Laravel API](/projecten/simple-laravel-api)

[Swaggie](/projecten/swaggie)

[Serial downloader](/projecten/serial-downloader)

# Projecten

## Activiteitendiagram

### Wat is het doel van een Activity Diagram (activiteitendiagram)?

Een **Activity Diagram** in UML wordt gebruikt om **de stroom van activiteiten binnen een proces** te visualiseren. Het lijkt op een **flowchart** , maar is specifieker gericht op het modelleren van **processen** en **gedrag** binnen een systeem.

Het doel van een Activity Diagram is om:

1. **Processtromen te begrijpen** - Het maakt duidelijk hoe een proces verloopt en waar beslissingen worden genomen.
2. **Complexe processen visueel te structureren** - Vooral handig bij processen met meerdere stappen, beslissingen en parallelle taken.
3. **Samenwerking te verbeteren** - Teams kunnen het diagram gebruiken om het proces te bespreken en te verfijnen.
4. **Functionaliteit te definiëren** - Het helpt bij het opstellen van functionele eisen en systeemgedrag.
5. **Mogelijke knelpunten te vinden** - Door het diagram te analyseren kunnen inefficiënties en problemen worden geïdentificeerd.

### Waarom is een Activity Diagram een goede aanvulling in een functioneel ontwerp?

Een functioneel ontwerp beschrijft **wat** een systeem moet doen, zonder in te gaan op de technische implementatie. Activity diagrams helpen hierbij door:

- **Visueel duidelijk te maken hoe gebruikers en systemen interageren** (bijvoorbeeld: aanmeldingsproces, betaling, dataverwerking).
- **Beslismomenten en workflows in kaart te brengen** - Dit maakt het makkelijker om regels en uitzonderingen te definiëren.
- **Een gedeeld begrip te creëren tussen stakeholders** - Ontwikkelaars, analisten en opdrachtgevers kunnen het diagram gebruiken als gemeenschappelijke referentie.

In het geval van een **school en studenten** kan een activity diagram bijvoorbeeld helpen om:

- Het **aanmeldingsproces** van een student duidelijk te maken.
- Het **studieproces** (keuze van vakken, deelname aan lessen, examens) te modelleren.
- De **interactie met docenten en systemen** te structureren.

Voorbeeld van een activiteitendiagram

<!-- image -->

### Onderwerpen

- [Activiteitendiagram](#activiteitendiagram)
### Pagina's

[Introductie](/ai/introductie)

[Uitleg keuzedeel](/ai/uitleg-keuzedeel)

[Wat is AI](/ai/wat-is-ai)

[Starten met prompting](/ai/starten-met-prompting)

[Studeren met AI](/ai/studeren-met-ai)

[Machine learning](/ai/machine-learning)

[Robotica](/ai/robotica)

[AI en Healthcare](/ai/ai-en-healthcare)

[Zorgrobots](/ai/zorgrobots)

[Realities](/ai/realities)

[Internet of things](/ai/internet-of-things)

[Serious Games](/ai/serious-games)

[Sound and Vision](/ai/sound-and-vision)

[Ethiek en privacy](/ai/ethiek-en-privacy)

[Ethiek en privacy 2](/ai/ethiek-en-privacy-2)

[Design Thinking](/ai/design-thinking)

[AI Opdrachten](/ai/ai-opdrachten)

[Links](/ai/links)

[AI en design thinking](/ai/ai-en-design-thinking)

[Introductie](/ai/introductie)

[Uitleg keuzedeel](/ai/uitleg-keuzedeel)

[Wat is AI](/ai/wat-is-ai)

[Starten met prompting](/ai/starten-met-prompting)

[Studeren met AI](/ai/studeren-met-ai)

[Machine learning](/ai/machine-learning)

[Robotica](/ai/robotica)

[AI en Healthcare](/ai/ai-en-healthcare)

[Zorgrobots](/ai/zorgrobots)

[Realities](/ai/realities)

[Internet of things](/ai/internet-of-things)

[Serious Games](/ai/serious-games)

[Sound and Vision](/ai/sound-and-vision)

[Ethiek en privacy](/ai/ethiek-en-privacy)

[Ethiek en privacy 2](/ai/ethiek-en-privacy-2)

[Design Thinking](/ai/design-thinking)

[AI Opdrachten](/ai/ai-opdrachten)

[Links](/ai/links)

[AI en design thinking](/ai/ai-en-design-thinking)

# Artificial Intelligence

## Studeren met AI

#### LLM's

- Teksten omzetten naar correct nederlands
    - Vraag aan chatGPT om een tekst of verslag beter leesbaar te maken voor een 16-jarige (of in eenvoudige taal).
- Wanneer kun je wat leren van AI (ChatGPT)
- Wat kan AI goed:
    - Fantaseren
    - AI is goed in taal
- De juiste vragen stellen
- Taal leren
- Rekenen -&gt; Laat chatgpt uitleggen hoe je iets moet doen.
- In stappen iets laten uitleggen
- Samenvatten van teksten: Vraag ChatGPT om lange teksten samen te vatten.
- Flashcards maken: Laat ChatGPT vragen en antwoorden genereren.
- Schema's maken: Vraag om een studieplanning voor een specifieke periode.
- Examenvoorbereiding: Stel vragen zoals "Wat zijn de belangrijkste punten over [onderwerp]?"
- Brononderzoek: Gebruik ChatGPT om gerichte vragen te stellen over een onderwerp.
- Leren door te doen en te plannen
    - "Hoe kan ik wiskunde beter leren met ChatGPT?"
    - "Wat is een goede studieplanning voor [onderwerp]?"
- ChatGPT een quiz laten maken (verschillende moeilijkheidsniveaus)
- Laat ChatGPT een schema maken op basis van jouw beschikbare tijd en doelen.
    - Voorbeeld: "Maak een studieplanning voor 2 weken om een examen geschiedenis voor te bereiden. Ik kan 2 uur per dag studeren."
- ChatGPT of NotebookLM om een pdf of ander document samen te vatten of om een begrippenlijst te maken.
- Laat ChatGPT mindmaps of tabellen maken.
- Laat ChatGPT realistische scenario's creëren om theorie in praktijk te brengen
    - Voorbeeld: "Maak een situatie waarin ik onderhandelingen moet oefenen in het Engels."

## Opdrachten

- Schrijf een verhaal over je hobby!
    - Doelgroep: Je klasgenoten!
    - Start in een LLM met de vraag: "Ik moet een verhaal vertellen van 300 woorden over een hobby. Welke vragen moet ik mezelf stellen om er een interessant verhaal van te maken?"
- Het is carnaval en je wilt met je vrienden de hele straat op zijn kop zetten.
    - Dat kan niet zomaar, dus je gaat je buren in de straat interviewen om te vragen wat ze er van vinden.
    - Een aantal mensen zijn niet thuis, maar je weet wel om wie het gaat en je weet bijvoorbeeld de leeftijd. Hoe kun je AI mee laten helpen met je interviews
    - Wat is de uitkomst: Gaat het straatfeest door?
- Rekenopdracht.
    - Een auto rijdt 1 op 11. Je gaat van Utrecht naar Amersfoort en vervolgens ga je naar Den Haag en dan weer terug naar Utrecht. Bij Gouda bedenk je dat je nog een pakje moet ophalen bij een vriend in Haastrecht. Je rijdt daar nog even langs. Hoeveel benzine heb je uiteindelijk verbruikt en wat kost dat tegen de huidige benzinetarieven.
    - Klopt het antwoord ook echt. AI fantaseert soms maar wat. Hoe kan je het controleren?
    - Laat een Excel-bestand genereren waarin een formule staat waarmee je ook andere afstanden kunt laten uitrekenen.
- Podcasts samenvatten:
    - Kies een favoriete podcast. Je hebt geen zin/tijd om de hele podcast te luisteren, dus je wilt een beknopte samenvatting
    - Maak een transcriptie van de podcast
    - Laat een LLM (bijv. NotebookLM) de transcriptie samenvatten.
- Vragen stellen aan PDF
    - [Download het artikel "Two legs bad?"](https://static.edutorial.nl/ai/two_legs_bad.pdf)
    - Laat een LLM het artikel samenvatten (bijv. met notebookLM)
    - Stel je krijgt een toets over deze tekst. Kun je een LLM jou laten overhoren?
- Vragen stellen over een youtube film
    - [Gebruik de volgende youtube-film](https://www.youtube.com/watch?v=4s7_ng-pSow)
    - Beantwoord de volgende vragen:
        - Wie is spot
        - Wat doet spot
        - Waarom is spot belangrijk voor Ash Grove Cement
- Laat ChatGPT een schema maken op basis van jouw beschikbare tijd en doelen.
    - Voorbeeld: "Maak een studieplanning voor 2 weken om een examen Engels voor te bereiden. Ik kan 2 uur per dag studeren."
- Laat ChatGPT mindmaps of tabellen maken.
- Laat ChatGPT realistische scenario's creëren om theorie in praktijk te brengen
    - Voorbeeld: "Maak een situatie waarin ik onderhandelingen moet oefenen in het Engels."

### Onderwerpen

- [Studeren met AI](#studeren-met-ai)
- [Opdrachten](#opdrachten)
### Pagina's

[Introductie](/ai_engineer/introductie)

[Software Developer](/ai_engineer/software-developer)

[Development Tools](/ai_engineer/development-tools)

[Pydantic](/ai_engineer/pydantic)

[API](/ai_engineer/api)

[Structured Output](/ai_engineer/structured-output)

[Streamlit chatbot](/ai_engineer/streamlit-chatbot)

[RAG](/ai_engineer/rag)

[Agents](/ai_engineer/agents)

[Links](/ai_engineer/links)

[Introductie](/ai_engineer/introductie)

[Software Developer](/ai_engineer/software-developer)

[Development Tools](/ai_engineer/development-tools)

[Pydantic](/ai_engineer/pydantic)

[API](/ai_engineer/api)

[Structured Output](/ai_engineer/structured-output)

[Streamlit chatbot](/ai_engineer/streamlit-chatbot)

[RAG](/ai_engineer/rag)

[Agents](/ai_engineer/agents)

[Links](/ai_engineer/links)

# AI-engineer

## Introductie

Een **AI Engineer** is iemand die ervoor zorgt dat **kunstmatige intelligentie** (AI) goed werkt in software en systemen. In plaats van zelf AI-modellen te maken, gebruikt hij bestaande AI-tools en integreert ze in apps en websites.

<!-- image -->

### Wat doet een AI Engineer?

- **AI gebruiken in software** → Denk aan gezichtsherkenning in een app of een chatbot.
- **Bestaande AI-modellen koppelen** → Bijvoorbeeld via OpenAI (ChatGPT), Google AI of andere systemen.
- **AI sneller en slimmer maken** → Zorgen dat AI niet te veel geheugen gebruikt en goed werkt.
- **AI automatiseren** → Taken laten uitvoeren zonder dat iemand het handmatig hoeft te doen.
- **Samenwerken met programmeurs** → Werken in een team om AI-oplossingen te bouwen.

Het is een **creatief en technisch beroep** waarin je AI toepast om slimme software te maken. 🚀

### Wat is het verschil met een Full Stack developer en een Data Scientist

- **Full-Stack Developer:** Dit is de **alleskunner** . Hij of zij bouwt zowel de voorkant (het scherm dat je ziet) als de achterkant (de server die alles laat werken) van de app. Ze zorgen ervoor dat de app er goed uitziet en goed werkt.
- **Data Scientist:** Dit is de **data-analist** . Ze duiken in grote hoeveelheden data om patronen en trends te vinden. Ze gebruiken wiskunde en statistiek om bijvoorbeeld te voorspellen wat klanten willen of om problemen op te sporen.
- **AI Engineer:** Dit is de **nieuwe speler** in het team. Ze gebruiken **slimme AI-modellen** (die al door anderen zijn gemaakt) om apps nóg slimmer te maken. Ze hoeven niet per se zelf AI-modellen te bouwen, maar ze weten wel hoe ze deze modellen in een app kunnen stoppen.

**Het belangrijkste verschil:**

- De full-stack developer bouwt de **basis** van de app.
- De data scientist analyseert **data** en maakt voorspellingen.
- De AI engineer maakt de app **intelligent** door slimme AI-modellen te gebruiken.

### Onderwerpen

- [Introductie](#introductie)
### Pagina's

[Introductie](/ai/introductie)

[Uitleg keuzedeel](/ai/uitleg-keuzedeel)

[Wat is AI](/ai/wat-is-ai)

[Starten met prompting](/ai/starten-met-prompting)

[Studeren met AI](/ai/studeren-met-ai)

[Machine learning](/ai/machine-learning)

[Robotica](/ai/robotica)

[AI en Healthcare](/ai/ai-en-healthcare)

[Zorgrobots](/ai/zorgrobots)

[Realities](/ai/realities)

[Internet of things](/ai/internet-of-things)

[Serious Games](/ai/serious-games)

[Sound and Vision](/ai/sound-and-vision)

[Ethiek en privacy](/ai/ethiek-en-privacy)

[Ethiek en privacy 2](/ai/ethiek-en-privacy-2)

[Design Thinking](/ai/design-thinking)

[AI Opdrachten](/ai/ai-opdrachten)

[Links](/ai/links)

[AI en design thinking](/ai/ai-en-design-thinking)

[Introductie](/ai/introductie)

[Uitleg keuzedeel](/ai/uitleg-keuzedeel)

[Wat is AI](/ai/wat-is-ai)

[Starten met prompting](/ai/starten-met-prompting)

[Studeren met AI](/ai/studeren-met-ai)

[Machine learning](/ai/machine-learning)

[Robotica](/ai/robotica)

[AI en Healthcare](/ai/ai-en-healthcare)

[Zorgrobots](/ai/zorgrobots)

[Realities](/ai/realities)

[Internet of things](/ai/internet-of-things)

[Serious Games](/ai/serious-games)

[Sound and Vision](/ai/sound-and-vision)

[Ethiek en privacy](/ai/ethiek-en-privacy)

[Ethiek en privacy 2](/ai/ethiek-en-privacy-2)

[Design Thinking](/ai/design-thinking)

[AI Opdrachten](/ai/ai-opdrachten)

[Links](/ai/links)

[AI en design thinking](/ai/ai-en-design-thinking)

# Artificial Intelligence

## Realities

## Augmented Reality

Augmented Reality (AR) is een technologie die digitale beelden, geluiden of andere informatie toevoegt aan de echte wereld om je omgeving interactiever te maken. Je kijkt bijvoorbeeld door je telefoon of een speciale bril, en ziet bovenop wat er echt is, extra informatie zoals 3D-objecten, tekst of animaties. Een bekend voorbeeld is het spel Pokémon GO, waar je via je telefoon virtuele wezens in de echte wereld kunt zien.

- [Pepsi Max bushokje](https://www.youtube.com/watch?v=GB_qT6rAPyY)
- [Fectar AR Anatomy les](https://www.youtube.com/watch?v=SHustgmtcuo)
- [Zelf aan de slag met Fectar studio](https://www.youtube.com/watch?v=gXvGVrrQruA)
- [Maak een city-tour met Wintor](https://www.youtube.com/watch?v=vx6_Sy0pbCk)
- [Adobe Aero](https://www.youtube.com/watch?v=kjZ9KFn61O4) (dunkin donut shop)
- [Aan de slag met Simlab composer](https://www.simlab-soft.com/3d-products/simlab-composer-main.aspx)

## Virtual Reality

Virtual Reality (VR) is een technologie waarmee je volledig in een digitale, computergegenereerde wereld kunt stappen. In plaats van de echte wereld om je heen te zien, zet je een speciale VR-bril op die je het gevoel geeft dat je je in een andere omgeving bevindt, zoals in een spel, een film, of een virtuele ruimte. Alles wat je ziet en soms hoort, is digitaal gemaakt, waardoor je helemaal kunt opgaan in die virtuele wereld.

- [Apple Vision Pro](https://www.apple.com/apple-vision-pro/)
- [Elders VR - ouderenzorg](https://www.youtube.com/watch?v=CTBKG9hxckM)
- [Orion van Meta](https://www.youtube.com/watch?v=pPLWIL64sgQ) met [video-uitleg](https://www.youtube.com/watch?v=fGO0f1Krp4Y)
- [Ray-ban Meta samenwerking](https://www.youtube.com/watch?v=BZeLhUvaIYA)
- [Snow world](https://www.youtube.com/watch?v=Nh4K_dZ7LvQ) . Dit is een game om pijn bij brandwonden te verlichten.

## Extended Reality

XR, oftewel Extended Reality, is een verzamelnaam voor alle technologieën die de fysieke en virtuele wereld combineren. Het omvat zowel Virtual Reality (VR), Augmented Reality (AR) als Mixed Reality (MR). XR verwijst naar alle ervaringen waarbij de grenzen tussen de echte en digitale wereld vervagen, of het nu gaat om volledig digitale werelden (VR), digitale elementen in de echte wereld (AR) of een combinatie van beiden waar digitale objecten interactie hebben met de fysieke wereld (MR). XR wordt gebruikt in games, onderwijs, training en andere toepassingen om een meeslepende ervaring te bieden.

## Opdrachten

- ***Maak een presentatie....***
- Gebruik 2 of meer youtube-video's of podcasts en vul die aan met teksten over een AI onderwerp dat te maken heeft met de branch waarin je werkt of waar je voor wordt opgeleid of voor een hobby of onderwerp dat je aanspreekt.
- Maak transcripties van de podcasts en video's
- Maak eventueel gebruik van schermafbeeldingen uit de video
- Gebruik [Notebook LM](https://notebooklm.google.com/) om de transcriptie als bron te gebruiken
    - Maak een inhoudsopgave over de belangrijkste topics.
    - Werk de verschillende topics uit op de volgende sheets
    - Bereid een presentatie voor
- ***Laat een avatar presenteren***
- Je hoeft die presentatie niet echt zelf te houden, maar je kunt gebruik maken van een avatar (kloon van jezelf!)
    - Gebruik een tool als [HeyGen](https://app.heygen.com/get-started)
    - [Capcut video editing](https://www.capcut.com/nl-nl/) om je video mee te bewerken
    - [Hoe dat allemaal moet vind je hier!](https://www.youtube.com/watch?v=Eh2BkK-zfpM)

### Onderwerpen

- [Realities](#realities)
- [Augmented Reality](#augmented-reality)
- [Virtual Reality](#virtual-reality)
- [Extended Reality](#extended-reality)
- [Opdrachten](#opdrachten)
### Pagina's

[Introductie](/ai_engineer/introductie)

[Software Developer](/ai_engineer/software-developer)

[Development Tools](/ai_engineer/development-tools)

[Pydantic](/ai_engineer/pydantic)

[API](/ai_engineer/api)

[Structured Output](/ai_engineer/structured-output)

[Streamlit chatbot](/ai_engineer/streamlit-chatbot)

[RAG](/ai_engineer/rag)

[Agents](/ai_engineer/agents)

[Links](/ai_engineer/links)

[Introductie](/ai_engineer/introductie)

[Software Developer](/ai_engineer/software-developer)

[Development Tools](/ai_engineer/development-tools)

[Pydantic](/ai_engineer/pydantic)

[API](/ai_engineer/api)

[Structured Output](/ai_engineer/structured-output)

[Streamlit chatbot](/ai_engineer/streamlit-chatbot)

[RAG](/ai_engineer/rag)

[Agents](/ai_engineer/agents)

[Links](/ai_engineer/links)

# AI-engineer

## RAG

Retrieval augmented generation

[RAG-code in python op github](https://github.com/siewers32/rag)

### Wat betekent Retrieval Augmented Generation?

Het is een techniek waarbij een AI extra informatie opzoekt voordat hij een antwoord geeft. Je kunt het vergelijken met een student die een vraag krijgt en eerst even iets opzoekt op internet of in een boek, en daarna pas antwoord geeft.

### Stap voor stap uitgelegd

#### 1. Je stelt een vraag

Bijvoorbeeld: *"Hoe werkt zonne-energie?"*

#### 2. De AI gaat op zoek (retrieval)

In plaats van meteen te antwoorden, zoekt de AI eerst naar betrouwbare teksten of documenten waar iets staat over zonne-energie. Dit kunnen dingen zijn als artikelen, websites, of een interne kennisbank.

#### 3. AI leest en haalt informatie op

De AI kiest stukjes tekst die het meest lijken op wat jij vroeg. Bijvoorbeeld een alinea uit een Wikipedia-pagina over zonne-energie.

#### 4. De AI maakt een antwoord (generation)

Nu gebruikt de AI die gevonden informatie om een nieuw antwoord te maken dat goed past bij jouw vraag.

#### 5. Je krijgt een slimmer antwoord

Omdat de AI eerst informatie heeft opgezocht, krijg je een antwoord dat vaak nauwkeuriger en actueler is dan wanneer de AI het helemaal uit z'n eigen "geheugen" haalt.

### Simpele vergelijking

- Zonder RAG: De AI probeert alles te herinneren, zoals een student zonder aantekeningen.
- Met RAG: De AI zoekt het eerst even op, net zoals een student die in zijn boek kijkt voordat hij antwoordt.

### Wanneer wordt dit gebruikt?

- Bij chatbots van klantenservice
- In zoekmachines met slimme AI-antwoorden
- Voor bedrijven die willen dat AI antwoorden geeft op basis van hun eigen documenten

### Onderwerpen

- [RAG](#rag)
### Pagina's

[Introductie](/ai_engineer/introductie)

[Software Developer](/ai_engineer/software-developer)

[Development Tools](/ai_engineer/development-tools)

[Pydantic](/ai_engineer/pydantic)

[API](/ai_engineer/api)

[Structured Output](/ai_engineer/structured-output)

[Streamlit chatbot](/ai_engineer/streamlit-chatbot)

[RAG](/ai_engineer/rag)

[Agents](/ai_engineer/agents)

[Links](/ai_engineer/links)

[Introductie](/ai_engineer/introductie)

[Software Developer](/ai_engineer/software-developer)

[Development Tools](/ai_engineer/development-tools)

[Pydantic](/ai_engineer/pydantic)

[API](/ai_engineer/api)

[Structured Output](/ai_engineer/structured-output)

[Streamlit chatbot](/ai_engineer/streamlit-chatbot)

[RAG](/ai_engineer/rag)

[Agents](/ai_engineer/agents)

[Links](/ai_engineer/links)

# AI-engineer

## Links

#### Links

- [OpenWebUI](https://github.com/open-webui/open-webui)
    - Open WebUI is an extensible, feature-rich, and user-friendly self-hosted AI platform designed to operate entirely offline. It supports various LLM runners like Ollama and OpenAI-compatible APIs, with built-in inference engine for RAG, making it a powerful AI deployment solution.
- [LiteLLM](https://github.com/BerriAI/litellm)
    - Call all LLM APIs using the OpenAI format [Bedrock, Huggingface, VertexAI, TogetherAI, Azure, OpenAI, Groq etc.]

### Onderwerpen

- [Links](#links)
### Pagina's

[Introductie](/ai/introductie)

[Uitleg keuzedeel](/ai/uitleg-keuzedeel)

[Wat is AI](/ai/wat-is-ai)

[Starten met prompting](/ai/starten-met-prompting)

[Studeren met AI](/ai/studeren-met-ai)

[Machine learning](/ai/machine-learning)

[Robotica](/ai/robotica)

[AI en Healthcare](/ai/ai-en-healthcare)

[Zorgrobots](/ai/zorgrobots)

[Realities](/ai/realities)

[Internet of things](/ai/internet-of-things)

[Serious Games](/ai/serious-games)

[Sound and Vision](/ai/sound-and-vision)

[Ethiek en privacy](/ai/ethiek-en-privacy)

[Ethiek en privacy 2](/ai/ethiek-en-privacy-2)

[Design Thinking](/ai/design-thinking)

[AI Opdrachten](/ai/ai-opdrachten)

[Links](/ai/links)

[AI en design thinking](/ai/ai-en-design-thinking)

[Introductie](/ai/introductie)

[Uitleg keuzedeel](/ai/uitleg-keuzedeel)

[Wat is AI](/ai/wat-is-ai)

[Starten met prompting](/ai/starten-met-prompting)

[Studeren met AI](/ai/studeren-met-ai)

[Machine learning](/ai/machine-learning)

[Robotica](/ai/robotica)

[AI en Healthcare](/ai/ai-en-healthcare)

[Zorgrobots](/ai/zorgrobots)

[Realities](/ai/realities)

[Internet of things](/ai/internet-of-things)

[Serious Games](/ai/serious-games)

[Sound and Vision](/ai/sound-and-vision)

[Ethiek en privacy](/ai/ethiek-en-privacy)

[Ethiek en privacy 2](/ai/ethiek-en-privacy-2)

[Design Thinking](/ai/design-thinking)

[AI Opdrachten](/ai/ai-opdrachten)

[Links](/ai/links)

[AI en design thinking](/ai/ai-en-design-thinking)

# Artificial Intelligence

## Robotica

## Wat verstaan we onder robots

Een robot is een programmeerbare machine die taken zelfstandig of semi-autonoom kan uitvoeren, vaak met sensoren om zijn omgeving waar te nemen en actuatoren om bewegingen of acties te verrichten. Robots worden gebruikt om repetitieve, gevaarlijke of precieze taken uit te voeren in uiteenlopende sectoren, van productie en zorg tot verkenning en huishoudelijk gebruik. Ze kunnen fysiek variëren van industriële robotarmen tot humanoïde robots en drones. *(bron: ChatGPT 4.o1)*

## Typen robots

#### Huishoudelijk gebruik

- Vloeren dweilen en stogzuigen met [Fülin Robots](https://fulinrobots.nl/)
- [Grasmaaiers](https://www.youtube.com/watch?v=2i35XmvbpBs)

#### Zelfrijdende auto's

- [Waymo](https://www.youtube.com/watch?v=hubWIuuz-e4) en [deze](https://www.youtube.com/watch?v=kN0MLclnWa0)
    - [Een ritje met Waymo (bright)](https://www.youtube.com/watch?v=xErZYpzQEXk)
    - [A ride with Waymo](https://www.youtube.com/watch?v=-eGpfNZEpPM)
    - [A ride with Waymo 2](https://www.youtube.com/watch?v=YAVrfVORQws)
    - [A ride with Waymo 3](https://www.youtube.com/watch?v=QZ_h4aEKfak)
- [Nuro](https://www.youtube.com/watch?v=q-PZ6IAYfv8)
    - [The Nuro driver](https://www.youtube.com/watch?v=WDeZ3DTyQTI)
    - [Aggressive driver](https://www.youtube.com/watch?v=3WJnTNynmxI)
    - [Narrow work zone](https://www.youtube.com/watch?v=XtUsR_cdXzM)

#### Humanoids

- [Robots in de bediening](https://www.youtube.com/watch?v=lBvuRpKU9N0&t=2s)
- Boston Dynamics [Atlas](https://www.youtube.com/watch?v=LeeiN9smjjY) en [New Atlas](https://www.youtube.com/watch?v=29ECwExc-_M) en [Sparkles](https://www.youtube.com/watch?v=LeeiN9smjjY)
- Boston Dynamics [New Atlas](https://www.youtube.com/watch?v=50eli-eOPO4) [En nog een nieuwe atlas 2025](https://www.youtube.com/watch?v=v8UaiRgqvlc&t=45s) ]
- [Unitree](https://www.youtube.com/watch?v=FuNFr7V7KFQ)
    - Robot Dogs in [oorlogsgebied](https://www.youtube.com/watch?v=hJ4SRlIbb08)
- Tinybots in de zorg zoals [Tessa](https://www.youtube.com/watch?v=8Q-5Z8IbaRk&t=11s) en [Maatje](https://www.youtube.com/watch?v=rkWAoGQ1fx4&t=1s)
- [Robots in medicine](https://www.youtube.com/watch?v=KY8-WjpvRdk)

#### Dogs (of not-humanoids)

- [Deep](https://www.youtube.com/watch?v=iL833P0Vino)
- [Spot vindt versleten lagers (acoustic leak detection)](https://bostondynamics.com/blog/making-every-step-count-with-spot/?utm_campaign=cy24-spot-industrial-4.1-launch&utm_source=youtube&utm_medium=social&utm_content=whats-new)
- [Boston Dynamics Spot](https://www.youtube.com/watch?v=75-l7kfM64k) in US military
- [Beveiliging Mar-a-Lago](https://www.youtube.com/watch?v=N_MIl5Q84jU)
- [Unitree](https://www.youtube.com/watch?v=iI8UUu9g8iI)

### Onderwerpen

- [Robotica](#robotica)
- [Wat verstaan we onder robots](#wat-verstaan-we-onder-robots)
- [Typen robots](#typen-robots)
### Pagina's

[Introductie](/ai_engineer/introductie)

[Software Developer](/ai_engineer/software-developer)

[Development Tools](/ai_engineer/development-tools)

[Pydantic](/ai_engineer/pydantic)

[API](/ai_engineer/api)

[Structured Output](/ai_engineer/structured-output)

[Streamlit chatbot](/ai_engineer/streamlit-chatbot)

[RAG](/ai_engineer/rag)

[Agents](/ai_engineer/agents)

[Links](/ai_engineer/links)

[Introductie](/ai_engineer/introductie)

[Software Developer](/ai_engineer/software-developer)

[Development Tools](/ai_engineer/development-tools)

[Pydantic](/ai_engineer/pydantic)

[API](/ai_engineer/api)

[Structured Output](/ai_engineer/structured-output)

[Streamlit chatbot](/ai_engineer/streamlit-chatbot)

[RAG](/ai_engineer/rag)

[Agents](/ai_engineer/agents)

[Links](/ai_engineer/links)

# AI-engineer

## Software Developer

Nadat basisprincipes zoals loops, condities, datatypen en variabelen duidelijk en toepasbaar zijn is het belangrijk dat je je als software- en/of ai-engineer verder bekwaamt in de volgende onderdelen.

## Samenwerken in projecten en in de praktijk

### **1. Samenwerken in een team (B1-K2-W1)**

- Werken binnen een projectteam en het nemen van verantwoordelijkheid.
- Actief communiceren over eigen werkzaamheden en de voortgang.
- Feedback geven en ontvangen om samenwerking en resultaten te verbeteren.

### **2. Projectmatig werken en plannen (B1-K1-W1)**

- Het afstemmen van opdrachten met een opdrachtgever.
- Plannen en bewaken van de voortgang van taken en projecten.
- Identificeren van potentiële risico's en tijdig bijsturen.

### **3. Verbeteringsvoorstellen doen en iteratief werken (B1-K1-W5)**

- Analyseren van feedback en testresultaten om verbeteringen door te voeren.
- Actief verbetervoorstellen doen op basis van analyse en overleg met stakeholders.
- Reflecteren op eigen werk en continu leren van fouten.

### **4. Presenteren en verantwoorden van werk (B1-K2-W2)**

- Presenteren van softwareproducten aan opdrachtgevers en teamleden.
- Verantwoorden van ontwerp- en implementatiekeuzes.
- Aansluiten op de doelgroep bij communicatie over technische onderwerpen.

### **5. Reflecteren en doorontwikkelen (B1-K2-W3)**

- Reflecteren op samenwerking en eigen prestaties.
- Verbeterpunten identificeren en gericht werken aan persoonlijke ontwikkeling.
- Leren van feedback en deze toepassen in toekomstige projecten.

## Verdieping in het structureren en bouwen van applicaties

### **6. Softwarearchitectuur en technisch ontwerp (B1-K1-W2)**

- Opstellen van een technisch ontwerp op basis van functionele eisen.
- Toepassen van principes zoals modulariteit, toegankelijkheid en security.
- Gebruik van diagrammen zoals UML en ERD voor een gestructureerde aanpak.

### **7. Softwareontwikkeling op professioneel niveau (B1-K1-W3)**

- Realiseren van software op basis van een technisch ontwerp.
- Werken met softwareontwikkelingstechnieken zoals OOP, ECS en functioneel programmeren.
- Beheren van versiecontrole met tools zoals Git.

### **8. Software testen en kwaliteitsborging (B1-K1-W4)**

- Opstellen en uitvoeren van testscenario's, inclusief unit- en integratietests.
- Interpreteren van testresultaten en verbeteren van code op basis van feedback.
- Documenteren van testresultaten en deze bespreken met het team.

### **9. Werken met frameworks en databases**

- Ontwikkelen van software met gebruik van frameworks en libraries.
- Opzetten en beheren van databases inclusief CRUD-operaties.
- Integreren van backend en frontend binnen een project.

### **10. Begrip van security, privacy en ethiek**

- Toepassen van beveiligingsprincipes zoals SSDLC en OWASP-richtlijnen.
- Werken binnen de kaders van wetgeving omtrent privacy en auteursrecht.
- Bedenken van oplossingen die ethisch verantwoord zijn.

### Onderwerpen

- [Software Developer](#software-developer)
- [Samenwerken in projecten en in de praktijk](#samenwerken-in-projecten-en-in-de-praktijk)
- [Verdieping in het structureren en bouwen van applicaties](#verdieping-in-het-structureren-en-bouwen-van-applicaties)
### Pagina's

[Introductie](/ai_engineer/introductie)

[Software Developer](/ai_engineer/software-developer)

[Development Tools](/ai_engineer/development-tools)

[Pydantic](/ai_engineer/pydantic)

[API](/ai_engineer/api)

[Structured Output](/ai_engineer/structured-output)

[Streamlit chatbot](/ai_engineer/streamlit-chatbot)

[RAG](/ai_engineer/rag)

[Agents](/ai_engineer/agents)

[Links](/ai_engineer/links)

[Introductie](/ai_engineer/introductie)

[Software Developer](/ai_engineer/software-developer)

[Development Tools](/ai_engineer/development-tools)

[Pydantic](/ai_engineer/pydantic)

[API](/ai_engineer/api)

[Structured Output](/ai_engineer/structured-output)

[Streamlit chatbot](/ai_engineer/streamlit-chatbot)

[RAG](/ai_engineer/rag)

[Agents](/ai_engineer/agents)

[Links](/ai_engineer/links)

# AI-engineer

## Development Tools

## AI Tools

- **Python** : Programmeertaal (zie ook cursus [Python](https://www.edutorial.nl/python/introductie/) )
- **Pydantic** : Een data validatie library.
- **Python-dotenv** : Zorgt ervoor dat gevoelige informatie zoals API keys veilig buiten de versiebeheeropslagplaats blijft.
- **Streamlit** : Een Python-framework waarmee je snel interactieve webapplicaties kunt bouwen voor AI. Het maakt het eenvoudig om Python-code om te zetten in een visuele interface.
- **FastAPI** : Een library voor het bouwen van API's, vooral handig vanwege de integratie met Pydantic.
- **Celery** : Voor het bouwen van task queues om werk te verdelen over meerdere threads of machines.
- **PostgreSQL** : Een SQL database. (zie ook cursus [Database queries](https://www.edutorial.nl/dbq/introductie/) en [Database ontwerp](https://www.edutorial.nl/dbo/introductie/) )
- [**Timescale**](https://www.timescale.com/) : Een extensie op PostgreSQL voor vector-opslag (ai-toepassingen)
- **Pycopg** : Python library voor PostgreSQL.
- **SQLAlchemy** : Vereenvoudigt operaties met SQL databases zoals PostgreSQL.
- **Alembic** : Beheert database migraties in combinatie met SQLAlchemy.
- **Pandas** : Voor het structureren en manipuleren van data in rijen en kolommen.
- **OpenAI API, Anthropic API, Google's API** : Verschillende API's van model providers.
- **Instructor** : Wordt gebruikt om gestructureerde uitvoer te halen uit modellen.
- **PG Vector** : Vector databases voor het opslaan en ophalen van context.
- **PiMuPDF, PyPDF2** : Libraries om informatie te extraheren uit documenten of PDFs.
- **Jinja** : Een templating engine voor Python, handig voor het bouwen van dynamische prompts.

#### Links

- [OpenWebUI](https://github.com/open-webui/open-webui)
    - Open WebUI is an extensible, feature-rich, and user-friendly self-hosted AI platform designed to operate entirely offline. It supports various LLM runners like Ollama and OpenAI-compatible APIs, with built-in inference engine for RAG, making it a powerful AI deployment solution.
- [LiteLLM](https://github.com/BerriAI/litellm)
    - Call all LLM APIs using the OpenAI format [Bedrock, Huggingface, VertexAI, TogetherAI, Azure, OpenAI, Groq etc.]

### Onderwerpen

- [Development Tools](#development-tools)
- [AI Tools](#ai-tools)
### Pagina's

[Introductie](/ai_engineer/introductie)

[Software Developer](/ai_engineer/software-developer)

[Development Tools](/ai_engineer/development-tools)

[Pydantic](/ai_engineer/pydantic)

[API](/ai_engineer/api)

[Structured Output](/ai_engineer/structured-output)

[Streamlit chatbot](/ai_engineer/streamlit-chatbot)

[RAG](/ai_engineer/rag)

[Agents](/ai_engineer/agents)

[Links](/ai_engineer/links)

[Introductie](/ai_engineer/introductie)

[Software Developer](/ai_engineer/software-developer)

[Development Tools](/ai_engineer/development-tools)

[Pydantic](/ai_engineer/pydantic)

[API](/ai_engineer/api)

[Structured Output](/ai_engineer/structured-output)

[Streamlit chatbot](/ai_engineer/streamlit-chatbot)

[RAG](/ai_engineer/rag)

[Agents](/ai_engineer/agents)

[Links](/ai_engineer/links)

# AI-engineer

## Pydantic

## SQLModel

### Onderwerpen

- [Pydantic](#pydantic)
- [SQLModel](#sqlmodel)
### Pagina's

[Introductie](/ai_engineer/introductie)

[Software Developer](/ai_engineer/software-developer)

[Development Tools](/ai_engineer/development-tools)

[Pydantic](/ai_engineer/pydantic)

[API](/ai_engineer/api)

[Structured Output](/ai_engineer/structured-output)

[Streamlit chatbot](/ai_engineer/streamlit-chatbot)

[RAG](/ai_engineer/rag)

[Agents](/ai_engineer/agents)

[Links](/ai_engineer/links)

[Introductie](/ai_engineer/introductie)

[Software Developer](/ai_engineer/software-developer)

[Development Tools](/ai_engineer/development-tools)

[Pydantic](/ai_engineer/pydantic)

[API](/ai_engineer/api)

[Structured Output](/ai_engineer/structured-output)

[Streamlit chatbot](/ai_engineer/streamlit-chatbot)

[RAG](/ai_engineer/rag)

[Agents](/ai_engineer/agents)

[Links](/ai_engineer/links)

# AI-engineer

## API

[Github repository](https://github.com/siewers32/fastapi_jwt_security)

### Onderwerpen

- [API](#api)
### Pagina's

[Introductie](/ai_engineer/introductie)

[Software Developer](/ai_engineer/software-developer)

[Development Tools](/ai_engineer/development-tools)

[Pydantic](/ai_engineer/pydantic)

[API](/ai_engineer/api)

[Structured Output](/ai_engineer/structured-output)

[Streamlit chatbot](/ai_engineer/streamlit-chatbot)

[RAG](/ai_engineer/rag)

[Agents](/ai_engineer/agents)

[Links](/ai_engineer/links)

[Introductie](/ai_engineer/introductie)

[Software Developer](/ai_engineer/software-developer)

[Development Tools](/ai_engineer/development-tools)

[Pydantic](/ai_engineer/pydantic)

[API](/ai_engineer/api)

[Structured Output](/ai_engineer/structured-output)

[Streamlit chatbot](/ai_engineer/streamlit-chatbot)

[RAG](/ai_engineer/rag)

[Agents](/ai_engineer/agents)

[Links](/ai_engineer/links)

# AI-engineer

## Structured Output

[Github repo](https://github.com/siewers32/structured_output)

### Onderwerpen

- [Structured Output](#structured-output)
### Pagina's

[Introductie](/ai_engineer/introductie)

[Software Developer](/ai_engineer/software-developer)

[Development Tools](/ai_engineer/development-tools)

[Pydantic](/ai_engineer/pydantic)

[API](/ai_engineer/api)

[Structured Output](/ai_engineer/structured-output)

[Streamlit chatbot](/ai_engineer/streamlit-chatbot)

[RAG](/ai_engineer/rag)

[Agents](/ai_engineer/agents)

[Links](/ai_engineer/links)

[Introductie](/ai_engineer/introductie)

[Software Developer](/ai_engineer/software-developer)

[Development Tools](/ai_engineer/development-tools)

[Pydantic](/ai_engineer/pydantic)

[API](/ai_engineer/api)

[Structured Output](/ai_engineer/structured-output)

[Streamlit chatbot](/ai_engineer/streamlit-chatbot)

[RAG](/ai_engineer/rag)

[Agents](/ai_engineer/agents)

[Links](/ai_engineer/links)

# AI-engineer

## Streamlit chatbot

- Endpoints
- Authenticatie (JWT)
- Authorisatie
- Validatie

[Github repository](https://github.com/siewers32/streamlit_chatbot)

### Onderwerpen

- [Streamlit chatbot](#streamlit-chatbot)
### Pagina's

[Introductie](/ai/introductie)

[Uitleg keuzedeel](/ai/uitleg-keuzedeel)

[Wat is AI](/ai/wat-is-ai)

[Starten met prompting](/ai/starten-met-prompting)

[Studeren met AI](/ai/studeren-met-ai)

[Machine learning](/ai/machine-learning)

[Robotica](/ai/robotica)

[AI en Healthcare](/ai/ai-en-healthcare)

[Zorgrobots](/ai/zorgrobots)

[Realities](/ai/realities)

[Internet of things](/ai/internet-of-things)

[Serious Games](/ai/serious-games)

[Sound and Vision](/ai/sound-and-vision)

[Ethiek en privacy](/ai/ethiek-en-privacy)

[Ethiek en privacy 2](/ai/ethiek-en-privacy-2)

[Design Thinking](/ai/design-thinking)

[AI Opdrachten](/ai/ai-opdrachten)

[Links](/ai/links)

[AI en design thinking](/ai/ai-en-design-thinking)

[Introductie](/ai/introductie)

[Uitleg keuzedeel](/ai/uitleg-keuzedeel)

[Wat is AI](/ai/wat-is-ai)

[Starten met prompting](/ai/starten-met-prompting)

[Studeren met AI](/ai/studeren-met-ai)

[Machine learning](/ai/machine-learning)

[Robotica](/ai/robotica)

[AI en Healthcare](/ai/ai-en-healthcare)

[Zorgrobots](/ai/zorgrobots)

[Realities](/ai/realities)

[Internet of things](/ai/internet-of-things)

[Serious Games](/ai/serious-games)

[Sound and Vision](/ai/sound-and-vision)

[Ethiek en privacy](/ai/ethiek-en-privacy)

[Ethiek en privacy 2](/ai/ethiek-en-privacy-2)

[Design Thinking](/ai/design-thinking)

[AI Opdrachten](/ai/ai-opdrachten)

[Links](/ai/links)

[AI en design thinking](/ai/ai-en-design-thinking)

# Artificial Intelligence

## Internet of things

Hier is een korte uitleg over de invloed van AI op IoT toepassingen:

AI (kunstmatige intelligentie) heeft een grote impact op IoT (Internet of Things) toepassingen:

1. Slimmere data-analyse: AI-algoritmes kunnen enorme hoeveelheden sensordata van IoT-apparaten analyseren en er betekenisvolle inzichten uit halen.
2. Voorspellend onderhoud: [AI kan patronen herkennen in IoT-data om storingen te voorspellen en onderhoud te plannen voordat problemen optreden.](https://www.neuronsw.com/case-studies-success-stories/)
3. Automatisering: [AI maakt het mogelijk dat IoT-systemen zelfstandig beslissingen nemen en acties uitvoeren zonder menselijke tussenkomst.](https://www.youtube.com/watch?v=he5I6ByoaB4)
4. Verbeterde gebruikerservaring: AI kan IoT-apparaten personaliseren en aanpassen aan individuele voorkeuren en gedrag.
5. Efficiënter energieverbruik: AI-gestuurde IoT-systemen kunnen energieverbruik optimaliseren in smart homes en industriële toepassingen.

Deze combinatie van AI en IoT leidt tot slimmere, efficiëntere en meer geautomatiseerde systemen in veel sectoren.

## Smart Cities

- [Smart Cities](https://www.youtube.com/watch?v=bANfnYDTzxE)
- [Smart Trashcans en andere IoT oplossingen in Colorado Springs](https://www.youtube.com/watch?v=eic9EFWDSdo)
- [Smart Cities, the rise of Utopia](https://www.youtube.com/watch?v=G8_unE2HUyA)

### 1. Slim beheer van infrastructuur

- Slimme netwerken (Smart Grids): IoT maakt efficiënt beheer van energiesystemen mogelijk door het monitoren en beheersen van elektriciteitsdistributie. Slimme meters en sensoren optimaliseren energieverbruik, verminderen verspilling en maken dynamische prijzen mogelijk op basis van verbruik.
- Waterbeheer: IoT-sensoren in waterleidingen monitoren de waterstroom, detecteren lekkages en zorgen voor efficiënt watergebruik. Slimme irrigatiesystemen optimaliseren ook het watergebruik in openbare ruimtes.
- Afvalbeheer: IoT-gestuurde afvalbakken kunnen melden wanneer ze vol zijn, wat het optimaliseren van afvalinzamelroutes mogelijk maakt en onnodige ophalingen vermindert.

### 2. Slimme mobiliteit

- Verkeersbeheer: IoT-sensoren en camera's verzamelen realtime verkeersgegevens, wat helpt bij het beheersen van verkeersopstoppingen, het verbeteren van de verkeersstroom en het geven van realtime informatie aan bestuurders en reizigers.
- Optimalisatie van openbaar vervoer: IoT-systemen volgen het openbaar vervoer, bieden live updates over aankomsttijden en passen routes aan op basis van vraag of verkeersomstandigheden.
- Slim parkeren: IoT-gestuurde parkeersystemen helpen bestuurders om beschikbare parkeerplaatsen te vinden, wat de zoektijd verkort en het verkeer in stadscentra vermindert.
- Autonome voertuigen: IoT speelt een cruciale rol bij het verbinden van autonome voertuigen met infrastructuur en andere voertuigen, waardoor veiligheid en coördinatie worden verbeterd.

### 3. Slimme gebouwen

- Energie-efficiëntie: IoT-sensoren in gebouwen kunnen temperatuur, verlichting en bezetting monitoren om verwarming, koeling en verlichting automatisch aan te passen, wat het energieverbruik vermindert.
- Beveiliging van gebouwen: IoT-apparaten zoals camera's, toegangscontrolesystemen en sensoren bewaken realtime de veiligheid en waarschuwen autoriteiten of gebouwbeheerders bij beveiligingsproblemen.
- Onderhoud en monitoring: IoT-gestuurde gebouwsystemen kunnen voorspellen wanneer apparatuur zoals liften of HVAC-systemen onderhoud nodig hebben, waardoor storingen worden voorkomen en onderhoud wordt geoptimaliseerd.

### 4. Milieu monitoring

- Luchtkwaliteitsmonitoring: IoT-sensoren verspreid over een stad kunnen realtime vervuiling en luchtkwaliteit volgen, waardoor steden strategieën kunnen implementeren om de luchtkwaliteit in specifieke gebieden te verbeteren.
- Geluidsvervuiling: IoT-geluidssensoren kunnen geluidsniveaus monitoren, waardoor stadsplanners geluidsoverlast kunnen verminderen in woon- of gevoelige gebieden.
- Weer- en klimaatmonitoring: IoT-apparaten monitoren lokale weersomstandigheden, wat realtime gegevens biedt voor het voorspellen van weerveranderingen, het volgen van stormen en het reageren op natuurrampen.

### 5. Openbare veiligheid en beveiliging

- Slimme straatverlichting: IoT-gestuurde straatverlichting kan de helderheid aanpassen op basis van tijd, weersomstandigheden of nabijgelegen beweging, wat de veiligheid verbetert en energie bespaart.
- Noodresponssystemen: IoT-sensoren kunnen branden, overstromingen of andere noodsituaties detecteren, autoriteiten realtime waarschuwen en geautomatiseerde veiligheidsmaatregelen activeren, zoals het sluiten van kleppen of het inschakelen van alarmen.
- Toezicht en criminaliteitspreventie: IoT-gestuurde camera's en sensoren bieden realtime monitoring van openbare gebieden, waardoor autoriteiten snel kunnen reageren op incidenten en de algehele veiligheid verbeteren.

### 6. Diensten en betrokkenheid van burgers

- Slimme gezondheidszorg: IoT kan de gezondheidszorg in slimme steden verbeteren via externe gezondheidsmonitoring, vooral voor ouderen of kwetsbare bevolkingsgroepen, waardoor tijdige medische hulp mogelijk is.
- Digitale overheidsdiensten: IoT kan integreren met overheidsplatformen om realtime gegevens te leveren voor diensten zoals openbaar vervoer, gezondheid en nutsvoorzieningen, wat stadsbeheer transparanter en efficiënter maakt.
- Verbonden apps en platforms: IoT maakt het mogelijk om apps te creëren waarmee bewoners in realtime met de stad kunnen communiceren, van het melden van problemen (zoals kuilen) tot het ontvangen van gepersonaliseerde informatie over stedelijke diensten.

### 7. Data-gedreven stadsplanning

- Realtime analyse: IoT genereert enorme hoeveelheden gegevens die kunnen worden geanalyseerd om weloverwogen beslissingen te nemen over stadsplanning. Stadsplanners kunnen deze gegevens gebruiken om betere wegen, infrastructuur en openbare ruimtes te ontwerpen op basis van feitelijk gebruik en gedragspatronen.
- Duurzaamheid en middelenbeheer: IoT-gegevens helpen steden om middelen zoals water, energie en ruimte duurzamer te beheren, zodat stedelijke groei in balans is met milieubehoeften.

### 8. Slim bestuur

- Realtime besluitvorming: IoT biedt stadsbestuurders realtime gegevens om snelle, data-gedreven beslissingen te nemen. Dit maakt responsief bestuur mogelijk, waarbij problemen zoals verkeersopstoppingen, vervuiling of noodsituaties proactief kunnen worden aangepakt.
- Burgerparticipatie: IoT-gestuurde platforms kunnen burgers directer betrekken, waardoor ze realtime feedback kunnen geven of deelnemen aan lokale bestuursprocessen.

## Opdrachten

- Welke IoT oplossingen hebben ze nu al geimplementeerd in Colorado Springs.
- Hoe ziet jouw ideale stad er uit als je alles opnieuw mag bedenken. Heb je dan nog openbaar vervoer? Waar ga je wonen, zijn er nog winkels? Geef voor elk van de 8 bovengenoemde onderwerpen jouw ideale oplossing!
- [Raspberry Pi Pico Kit](https://elektronicavoorjou.nl/product/uitgebreide-kit-rpi-pico/) helpt met het beantwoorden van de volgende vragen:
    - Welke ingredienten heb je nodig om een radio te maken die automatisch aan gaat als er mensen in een ruimte komen. De radio gaat automatisch uit als er al langer dan 2 minuten geen mensen meer aanwezig zijn.
    - Wat is het stappenplan om de radio te bouwen
    - Wat heb je nodig om een gieter te maken die automatisch planten water geeft
    - Geef het stappenplan.
- Wat is er voor nodig om een koffieautomaat zo slim te maken dat hij al weet wat jij de lekkerste koffie vind. Welke aanpassingen zijn hier voor nodig.

### Onderwerpen

- [Internet of things](#internet-of-things)
- [Smart Cities](#smart-cities)
- [Opdrachten](#opdrachten)
### Pagina's

[Introductie](/ai/introductie)

[Uitleg keuzedeel](/ai/uitleg-keuzedeel)

[Wat is AI](/ai/wat-is-ai)

[Starten met prompting](/ai/starten-met-prompting)

[Studeren met AI](/ai/studeren-met-ai)

[Machine learning](/ai/machine-learning)

[Robotica](/ai/robotica)

[AI en Healthcare](/ai/ai-en-healthcare)

[Zorgrobots](/ai/zorgrobots)

[Realities](/ai/realities)

[Internet of things](/ai/internet-of-things)

[Serious Games](/ai/serious-games)

[Sound and Vision](/ai/sound-and-vision)

[Ethiek en privacy](/ai/ethiek-en-privacy)

[Ethiek en privacy 2](/ai/ethiek-en-privacy-2)

[Design Thinking](/ai/design-thinking)

[AI Opdrachten](/ai/ai-opdrachten)

[Links](/ai/links)

[AI en design thinking](/ai/ai-en-design-thinking)

[Introductie](/ai/introductie)

[Uitleg keuzedeel](/ai/uitleg-keuzedeel)

[Wat is AI](/ai/wat-is-ai)

[Starten met prompting](/ai/starten-met-prompting)

[Studeren met AI](/ai/studeren-met-ai)

[Machine learning](/ai/machine-learning)

[Robotica](/ai/robotica)

[AI en Healthcare](/ai/ai-en-healthcare)

[Zorgrobots](/ai/zorgrobots)

[Realities](/ai/realities)

[Internet of things](/ai/internet-of-things)

[Serious Games](/ai/serious-games)

[Sound and Vision](/ai/sound-and-vision)

[Ethiek en privacy](/ai/ethiek-en-privacy)

[Ethiek en privacy 2](/ai/ethiek-en-privacy-2)

[Design Thinking](/ai/design-thinking)

[AI Opdrachten](/ai/ai-opdrachten)

[Links](/ai/links)

[AI en design thinking](/ai/ai-en-design-thinking)

# Artificial Intelligence

## AI en Healthcare

### Datascience in de gezondheidszorg

- Beeldherkenning
- Genomics
- Ontwikkeling van medicijnen
- Predictieve analyse
- Monitoring van de gezondheid
- Ziekten opsporen en voorkomen
- Virtuele hulp
    - Voorbeelden van apps

### Wat is Data Science?

Data Science is een manier om grote hoeveelheden gegevens (data) te verzamelen, te organiseren en te analyseren. Hierbij gebruikt men slimme computerprogramma's en wiskunde om patronen en verbanden te ontdekken die mensen misschien niet zo snel zouden zien.

## Beeldherkenning

**Beeldherkenning** betekent dat computers of machines beelden kunnen "lezen" en begrijpen. In de gezondheidszorg wordt dit vooral gebruikt voor **medische beelden** zoals röntgenfoto's, MRI-scans of CT-scans. Dit helpt artsen om snel en nauwkeurig te zien wat er mis is in het lichaam.

### Hoe werkt AI bij diagnostiek en beeldherkenning?

**Diagnostiek** is het proces waarbij artsen proberen uit te vinden wat er met iemand aan de hand is als die ziek is. Dit gebeurt meestal door naar symptomen te kijken, maar artsen gebruiken ook **testen** en **beelden** om een beter beeld te krijgen van wat er in het lichaam gebeurt. Kunstmatige intelligentie (AI) kan artsen helpen om medische beelden te analyseren. Dit werkt als volgt:

1. **Verzamelen van medische beelden:**
    - Artsen gebruiken **apparaten** zoals röntgenfoto's, MRI's of CT-scans om beelden te maken van de binnenkant van je lichaam. Deze beelden laten bijvoorbeeld zien hoe je botten, organen of weefsels eruit zien.
    - De beelden worden digitaal opgeslagen, zodat computers ermee aan de slag kunnen.
2. **AI leert van deze beelden:**
    - AI-programma's worden "getraind" met duizenden of miljoenen medische beelden. Deze beelden worden gecategoriseerd door artsen om te leren welke afwijkingen er te zien zijn (bijvoorbeeld een breuk in een bot of een tumor).
    - Het AI-systeem kijkt naar de beelden en leert hoe het bepaalde patronen kan herkennen. Bijvoorbeeld, het kan leren hoe een gezonde long eruit ziet versus een long met longkanker.
3. **AI maakt voorspellingen:**
    - Zodra AI goed getraind is, kan het nieuwe beelden analyseren.
    - Het systeem kijkt naar het nieuwe beeld en vergelijkt het met wat het heeft geleerd om te zien of er iets mis is. Het kan bijvoorbeeld een kanker in een scan herkennen voordat het zelfs door een arts wordt opgemerkt.
4. **AI helpt artsen sneller en nauwkeuriger te zijn:**
    - AI kan **snel en automatisch** bepaalde afwijkingen aangeven in beelden, zoals een breuk, tumor of bloedingen.
    - Dit helpt artsen om **sneller diagnoses** te stellen en de juiste behandeling te beginnen.

### Voorbeeld van beeldherkenning in de gezondheidszorg

Stel je voor dat een arts een **röntgenfoto van een long** moet bekijken:

- De arts kan de foto zelf analyseren, maar dat kost tijd en soms is het moeilijk om kleine problemen te zien.
- **AI kan helpen** door automatisch te kijken naar de röntgenfoto en te melden of er iets mis is, zoals een verdachte plek die op kanker kan wijzen.
- Als AI een probleem detecteert, kan de arts sneller beslissen of verder onderzoek nodig is.

### Voorbeelden van AI in medische beeldherkenning:

1. **Hersenscans:** AI kan hersenscans analyseren om te kijken naar tumoren, bloedingen of andere afwijkingen in de hersenen.
2. **Kankeropsporing:** In sommige ziekenhuizen gebruikt AI beeldherkenning om **borstkanker** op te sporen via mammogrammen (röntgenfoto's van de borsten).
3. **Botbreuken:** Als iemand een ongeluk heeft gehad, kan AI helpen bij het snel identificeren van **botbreuken** op röntgenfoto's.

## Genomics

### Wat zijn genetische sequenties?

Genen zijn als een soort handleiding in ons lichaam die bepalen hoe we eruitzien, hoe onze organen werken, en hoe we op ziekten reageren. Deze handleiding zit in onze DNA-moleculen, en een genetische sequentie is gewoon een hele lange code gemaakt van vier letters: A, T, C en G. Denk eraan als een superlange zin met alleen deze vier letters.

### Hoe helpt Data Science bij genetica?

Onze genetische code is enorm groot: miljarden van die A's, T's, C's en G's. Zonder computers zou het eeuwen duren om uit te zoeken wat een bepaald stukje code betekent. Data Science versnelt dit proces.

Met speciale technieken kunnen computers:

- **Genen vergelijken:** Bijvoorbeeld kijken welke stukjes DNA vaak voorkomen bij mensen met dezelfde ziekte.
- **Ziekten opsporen:** Bepalen of een bepaald gen een ziekte veroorzaakt.
- **Medicijnen ontwikkelen:** Sneller begrijpen welke genen kunnen worden beïnvloed door een medicijn.

### Waarom is dit belangrijk?

Door Data Science in genetica:

1. **Snellere diagnoses:** Artsen kunnen eerder zien of iemand een genetische aanleg heeft voor een ziekte.
2. **Persoonlijke behandelingen:** Iedereen reageert anders op medicijnen, en met genetische informatie kan een behandeling speciaal op jou worden afgestemd.
3. **Nieuwe ontdekkingen:** Het helpt om verbanden te vinden die we zonder computers misschien nooit zouden ontdekken.

## Ontwikkeling van medicijnen

Bij het ontwikkelen van medicijnen moet je duizenden of zelfs miljoenen chemische stoffen testen om te zien welke goed werken tegen een ziekte. Vroeger deden wetenschappers dit stuk voor stuk in een laboratorium. Dat kostte veel tijd en geld.

Met Data Science en Machine Learning kan het veel sneller en slimmer:

1. **Leren van gegevens:** De computer kijkt naar gegevens over bestaande medicijnen en hoe die werken tegen bepaalde ziektes.
2. **Patronen vinden:** D.m.v. machine learning ontdek je welke eigenschappen een stof effectief maken. Denk aan de vorm, grootte of chemische samenstelling van de moleculen.
3. **Voorspellen:** Met deze kennis kan je met machine learning voorspellen welke nieuwe stoffen waarschijnlijk goed zullen werken.

### Een praktisch voorbeeld:

Stel je voor dat we een medicijn zoeken tegen griep. Wetenschappers hebben al gegevens over duizenden stoffen die ooit zijn getest. De ML-computer leert welke stoffen goed tegen griep werken en welke niet. Daarna kan hij voorspellen welke nieuwe stoffen potentieel succesvol zijn, zonder dat alles handmatig getest hoeft te worden.

### Wat gebeurt daarna?

1. **Kandidaat-geneesmiddelen selecteren:** De computer stelt een lijst voor van stoffen die veelbelovend lijken.
2. **Laboratoriumtesten:** Alleen de meest kansrijke stoffen worden getest in het laboratorium, waardoor veel tijd wordt bespaard.
3. **Effectiviteit voorspellen:** ML kan zelfs voorspellen hoe een stof zich in het lichaam gedraagt, zoals of het bijwerkingen kan veroorzaken.

## Predictieve analyse

Met behulp van Data Science en slimme programma's (algoritmen) kunnen computers heel veel medische gegevens bekijken en analyseren. Hierdoor kunnen ze artsen waarschuwen als er iets niet goed lijkt te gaan met de gezondheid van een patiënt. Denk aan een slimme assistent voor artsen: hij houdt alles in de gaten en geeft een seintje als er iets vreemds gebeurt.

### Hoe werkt dit?

1. **Verzamelen van gegevens:**
    - Computers verzamelen **historische gegevens** : Informatie over hoe ziektes zich bij andere patiënten hebben ontwikkeld.
    - Ze gebruiken ook **realtime gegevens** : Dit is informatie die op dit moment wordt verzameld, zoals bloeddruk, hartslag of suikerniveaus in het bloed.
2. **Patronen herkennen:**
    - Het algoritme leert hoe een normaal patroon eruitziet (bijvoorbeeld een gezonde hartslag of bloeddruk).
    - Het herkent ook hoe een patroon eruitziet vlak voordat iemand bijvoorbeeld een hartaanval krijgt.
3. **Waarschuwing geven:**
    - Als de computer merkt dat de hartslag, bloeddruk of iets anders afwijkend is, kan hij de arts of verpleegkundige waarschuwen.
    - Dit gebeurt vaak via een melding in een computersysteem, zodat ze snel kunnen ingrijpen.

### Een voorbeeld:

Stel dat een patiënt in het ziekenhuis ligt en zijn bloeddruk wordt continu gemeten.

- **Normaal:** De bloeddruk blijft stabiel. Geen probleem.
- **Probleem:** De computer merkt dat de bloeddruk langzaam begint te dalen, en dat dit in het verleden vaak een teken was van een beginnende bloeding.
- **Actie:** Het systeem stuurt een melding naar de arts, zodat hij of zij meteen kan controleren wat er aan de hand is en kan ingrijpen voordat het erger wordt.

## Monitoring van de gezondheid

Thuismonitoring betekent dat artsen en zorgverleners je gezondheid in de gaten kunnen houden terwijl je gewoon thuis bent. Dit gebeurt met behulp van draagbare apparaten, zoals:

- **Smartwatches** (zoals een Apple Watch of Fitbit) die je hartslag meten.
- **Bloeddrukmeters** of **suikermeters** die via een app gegevens doorgeven.
- **Sensoren** die je ademhaling of temperatuur meten.

Deze apparaten sturen gegevens naar een computer of app, zodat je arts ze kan bekijken zonder dat je naar het ziekenhuis hoeft.

### Hoe helpt Data Science hierbij?

Data Science maakt het mogelijk om alle gegevens die deze apparaten verzamelen te analyseren en om belangrijke patronen te ontdekken.

1. **Verzamelen van gegevens:**
    - Een smartwatch meet bijvoorbeeld continu je hartslag.
    - Een suikermeter houdt bij hoe je bloedsuiker verandert na het eten.
    - Al deze gegevens worden naar een database gestuurd.
2. **Analyseren van gegevens:**
    - De computer vergelijkt jouw gegevens met wat normaal is.
    - Als er iets vreemds gebeurt (zoals een hoge hartslag terwijl je stilzit), merkt het systeem dat op.
3. **Waarschuwingen sturen:**
    - Als de computer ziet dat er een probleem kan zijn, stuurt hij een waarschuwing naar jou of je arts.
    - Bijvoorbeeld: "De bloeddruk is te hoog, neem contact op met je dokter."

### Een voorbeeld:

Stel dat iemand met diabetes thuis een apparaat gebruikt dat zijn bloedsuiker meet.

- De computer merkt op dat de bloedsuiker elke ochtend erg laag is.
- Het systeem waarschuwt de arts, die de patiënt kan adviseren om bijvoorbeeld een snack te eten voor het slapen gaan.
- Hierdoor kan een gevaarlijke situatie worden voorkomen, zonder dat de patiënt naar het ziekenhuis hoeft.

## Ziekten opsporen en voorkomen

Chronische ziekten zijn langdurige aandoeningen zoals diabetes, hart- en vaatziekten of astma. Vaak merk je in het begin niet dat je ziek bent, maar later kunnen ze veel problemen veroorzaken. Daarom is het belangrijk om deze ziekten **vroeg op te sporen** , zodat je er iets aan kunt doen.

### Hoe werkt het?

1. **Gegevens verzamelen:**
    - Artsen en onderzoekers verzamelen gegevens van veel mensen, zoals:
        - Hun leeftijd, gewicht en levensstijl (bijvoorbeeld hoeveel ze bewegen of roken).
        - Medische gegevens, zoals bloeddruk, cholesterol of bloedsuikerwaarden.
        - Resultaten van onderzoeken, zoals scans of bloedtesten.
2. **Patronen ontdekken:**
    - De computer kijkt naar deze gegevens en leert hoe chronische ziekten ontstaan.
    - Bijvoorbeeld: "Mensen met een hoge bloeddruk en overgewicht krijgen vaker hartproblemen."
3. **Voorspellen:**
    - De computer vergelijkt jouw gegevens met wat het heeft geleerd.
    - Als jouw profiel lijkt op dat van mensen die een chronische ziekte kregen, geeft het systeem een waarschuwing.
4. **Vroegtijdige waarschuwing:**
    - De tool kan artsen of jou zelf laten weten: "Je hebt een verhoogd risico op diabetes. Zorg dat je gezonder gaat eten en meer beweegt."

### Een voorbeeld:

Stel dat je elk jaar een medische check-up doet:

- De dokter laat je bloed testen en je vult een vragenlijst in over je levensstijl.
- De gegevens worden in een slim systeem gezet.
- Het systeem ziet dat je bloedsuiker elk jaar iets hoger wordt en dat je weinig beweegt.
- Voordat je diabetes krijgt, geeft het systeem een waarschuwing: "Je hebt een risico op diabetes. Pas nu je levensstijl aan!"

### Waarom is dit belangrijk?

1. **Ziekten voorkomen:** Het is beter om gezond te blijven dan ziek te worden en behandeld te moeten worden.
2. **Sneller handelen:** Hoe eerder je een probleem opmerkt, hoe makkelijker het vaak is om het op te lossen.
3. **Persoonlijke gezondheid verbeteren:** Je krijgt advies dat specifiek voor jou is.
4. **Minder kosten:** Als je gezond blijft, hoef je minder vaak naar de dokter en zijn de medische kosten lager.

## Virtuele hulp

Virtuele platforms zijn online hulpmiddelen, zoals websites of apps, die mensen helpen om hun gezondheid te begrijpen en te beheren. Denk bijvoorbeeld aan een app die je vertelt hoe je fit kunt blijven of je waarschuwt voor een gezondheidsprobleem.

### Een praktisch voorbeeld:

Stel je voor dat je een app hebt waar je je dagelijkse activiteiten invoert (zoals hoeveel je sport en wat je eet).

- De app merkt op dat je weinig beweegt en vaak suikerhoudende dranken drinkt.
- De voorspelling is dat je over een paar jaar misschien diabetes kunt ontwikkelen als je zo doorgaat.
- De app geeft een waarschuwing: "Begin met 30 minuten wandelen per dag en drink meer water om je risico te verlagen."

Door dit soort voorspellingen kunnen mensen gezonder blijven **voordat ze echt ziek worden** .

### Waarom is dit handig?

1. **Vroege waarschuwingen:** Je kunt gezondheidsproblemen aanpakken voordat ze echt ontstaan.
2. **Persoonlijke begeleiding:** Het advies is speciaal voor jou, gebaseerd op jouw gegevens.
3. **Meer controle:** Mensen kunnen beter begrijpen wat ze kunnen doen om gezond te blijven.
4. **Minder doktersbezoeken:** Je hoeft niet steeds naar de dokter, want de app helpt je al veel.

## Voorbeelden van apps

Er zijn veel populaire apps in de gezondheidszorg die mensen helpen hun gezondheid te monitoren, verbeteren en beheren. Hier zijn enkele bekende categorieën en voorbeelden:

### **1. Apps voor fitness en welzijn**

Deze apps helpen gebruikers om fitter te worden, gezond te eten en een betere levensstijl te ontwikkelen.

- **MyFitnessPal** : Helpt bij het bijhouden van calorieën en voeding, met een database van miljoenen voedingsmiddelen.
- **Nike Training Club** : Biedt workouts en trainingsplannen voor thuis of in de sportschool.
- **Headspace** : Focus op meditatie en mindfulness om stress te verminderen.

### **2. Apps voor slaapmonitoring**

Deze apps analyseren je slaappatroon en helpen je beter te slapen.

- **Sleep Cycle** : Houdt je slaapritme bij en wekt je op het beste moment in je slaapcyclus.
- **Pillow** : Combineert slaapmonitoring met hartslagmetingen (voor Apple Watch-gebruikers).

### **3. Medische apps**

Deze apps zijn bedoeld voor het beheren van medische gegevens of het krijgen van advies.

- **GoodRx** : Helpt gebruikers goedkope medicijnen te vinden en biedt kortingen op medicijnen.
- **Ada** : Een AI-gestuurde app die je symptomen analyseert en advies geeft over wat je zou kunnen hebben.
- **Pill Reminder - Meds Alarm** : Herinnert je eraan wanneer je je medicijnen moet innemen.

### **4. Apps voor chronische ziektebeheer**

Deze apps helpen mensen met chronische aandoeningen, zoals diabetes of astma.

- **Glooko** : Helpt diabetespatiënten bij het volgen van bloedsuiker, voeding en activiteit.
- **MySugr** : Een dagboek-app speciaal voor mensen met diabetes.
- **AsthmaMD** : Helpt astmapatiënten hun medicatie en symptomen bij te houden.

### **5. Telezorg- en consultatie-apps**

Met deze apps kun je direct contact opnemen met een arts of specialist.

- **Zocdoc** : Een platform waar je afspraken met artsen kunt maken en medische specialisten kunt vinden.
- **Amwell** : Biedt virtuele consultaties met artsen en therapeuten.
- **Babylon Health** : Combineert AI-diagnoses met online consultaties door artsen.

### **6. Gezondheidsmonitoring met wearables**

Deze apps werken samen met apparaten zoals smartwatches of fitness-trackers.

- **Apple Health** : Een alles-in-één app die gegevens van je Apple Watch of andere apparaten verzamelt, zoals hartslag, stappen, slaap en meer.
- **Fitbit** : Combineert fitnessdoelen met gezondheid, zoals het meten van hartslag en slaap.
- **Garmin Connect** : Voor gebruikers van Garmin-wearables, met fitness- en gezondheidsanalyses.

### **7. Vrouwengezondheid en vruchtbaarheid**

Apps gericht op menstruatie, ovulatie en zwangerschap.

- **Clue** : Een menstruatie- en vruchtbaarheidsapp die je cyclus bijhoudt.
- **Flo** : Voor het volgen van de menstruatiecyclus en vruchtbaarheid, met extra gezondheidstips.
- **Ovia Pregnancy** : Ondersteunt vrouwen tijdens hun zwangerschap met dagelijkse tips en updates.

### **8. Geestelijke gezondheidszorg**

Deze apps richten zich op mentale gezondheid, therapie en ontspanning.

- **BetterHelp** : Biedt online therapie via tekst, audio of video.
- **Calm** : Voor meditatie, mindfulness en betere slaap.
- **Woebot** : Een AI-chatbot die helpt bij stress en angst, gebaseerd op cognitieve gedragstherapie (CBT).

## Quantified Self

**Quantified Self** betekent letterlijk "het meten van jezelf." Het is een trend waarbij mensen technologie gebruiken om **gegevens over hun eigen lichaam en gedrag** te verzamelen en te analyseren. Hiermee willen ze meer inzicht krijgen in hun gezondheid, gewoontes en prestaties.

Denk bijvoorbeeld aan het dragen van een smartwatch of het gebruiken van een app om bij te houden hoeveel stappen je zet, hoe goed je slaapt of wat je eet.

### Een voorbeeld:

Stel je hebt een smartwatch:

- Het meet je **stappen** , **hartslag** en **slaap** .
- Aan het eind van de dag zie je dat je maar 4.000 stappen hebt gezet, terwijl het doel 10.000 stappen is.
- Je besluit na het eten een wandeling te maken om je doel alsnog te halen.
- De volgende dag voel je je energieker en blijf je dit doen.

### Waarom is het populair?

- **Meer controle:** Mensen willen meer weten over hun gezondheid en gedrag.
- **Zelfverbetering:** Je kunt jezelf uitdagen om fitter, gezonder of gelukkiger te worden.
- **Technologie is overal:** Door smartphones, apps en wearables is het makkelijker dan ooit om jezelf te meten.
- **Motivatie:** Het bijhouden van je vooruitgang kan je aanmoedigen om door te gaan.

### Waar wordt het voor gebruikt?

- **Gezondheid:** Hartslag, bloeddruk, gewicht, slaap, voeding.
- **Sport:** Hardlooptijden, afstand, krachttraining.
- **Mentale gezondheid:** Stress, stemming, productiviteit.
- **Levensstijl:** Hoeveel water je drinkt, hoeveel schermtijd je hebt, etc.

### Een simpele vergelijking:

Het is alsof je een persoonlijke score bijhoudt in een spel, maar dan voor je echte leven. Je probeert je eigen "high score" te verbeteren, zoals meer stappen zetten, beter slapen of gezonder eten.

### Is het iets voor iedereen?

Het kan heel nuttig zijn, maar het hangt ervan af of je het leuk vindt om dingen te meten. Sommige mensen vinden het motiverend, terwijl anderen het teveel werk vinden. Je kunt de gegevens die je verzamelt met je smartwatch, apps of andere apparaten vaak delen met je arts of in een ziekenhuis gebruiken. Steeds meer ziekenhuizen en artsen staan open voor het bekijken van deze persoonlijke gegevens, omdat ze kunnen helpen bij het stellen van diagnoses en het volgen van je gezondheid.

- [Quantified Self Explained](https://www.youtube.com/watch?v=8wqC6ad1V_Q)

## Youtube

- [7 AI examples in healthcare](https://www.youtube.com/watch?v=mkiDXTS6-mU)
- [The medical futurist website](https://medicalfuturist.com/a-guide-to-the-future-for-medical-students/) en [youtube-channel](https://www.youtube.com/@Medicalfuturist/videos)
- [Stanford Medicine youtube-channel](https://www.youtube.com/@StanfordMedicine/videos)
- [Uitzending van Focus op NPO over AI in de gezondheidszorg](https://www.youtube.com/watch?v=LGyf8qla-vc)

### Onderwerpen

- [AI en Healthcare](#ai-en-healthcare)
- [Beeldherkenning](#beeldherkenning)
- [Genomics](#genomics)
- [Ontwikkeling van medicijnen](#ontwikkeling-van-medicijnen)
- [Predictieve analyse](#predictieve-analyse)
- [Monitoring van de gezondheid](#monitoring-van-de-gezondheid)
- [Ziekten opsporen en voorkomen](#ziekten-opsporen-en-voorkomen)
- [Virtuele hulp](#virtuele-hulp)
- [Voorbeelden van apps](#voorbeelden-van-apps)
- [Quantified Self](#quantified-self)
- [Youtube](#youtube)
### Pagina's

[Introductie](/ai/introductie)

[Uitleg keuzedeel](/ai/uitleg-keuzedeel)

[Wat is AI](/ai/wat-is-ai)

[Starten met prompting](/ai/starten-met-prompting)

[Studeren met AI](/ai/studeren-met-ai)

[Machine learning](/ai/machine-learning)

[Robotica](/ai/robotica)

[AI en Healthcare](/ai/ai-en-healthcare)

[Zorgrobots](/ai/zorgrobots)

[Realities](/ai/realities)

[Internet of things](/ai/internet-of-things)

[Serious Games](/ai/serious-games)

[Sound and Vision](/ai/sound-and-vision)

[Ethiek en privacy](/ai/ethiek-en-privacy)

[Ethiek en privacy 2](/ai/ethiek-en-privacy-2)

[Design Thinking](/ai/design-thinking)

[AI Opdrachten](/ai/ai-opdrachten)

[Links](/ai/links)

[AI en design thinking](/ai/ai-en-design-thinking)

[Introductie](/ai/introductie)

[Uitleg keuzedeel](/ai/uitleg-keuzedeel)

[Wat is AI](/ai/wat-is-ai)

[Starten met prompting](/ai/starten-met-prompting)

[Studeren met AI](/ai/studeren-met-ai)

[Machine learning](/ai/machine-learning)

[Robotica](/ai/robotica)

[AI en Healthcare](/ai/ai-en-healthcare)

[Zorgrobots](/ai/zorgrobots)

[Realities](/ai/realities)

[Internet of things](/ai/internet-of-things)

[Serious Games](/ai/serious-games)

[Sound and Vision](/ai/sound-and-vision)

[Ethiek en privacy](/ai/ethiek-en-privacy)

[Ethiek en privacy 2](/ai/ethiek-en-privacy-2)

[Design Thinking](/ai/design-thinking)

[AI Opdrachten](/ai/ai-opdrachten)

[Links](/ai/links)

[AI en design thinking](/ai/ai-en-design-thinking)

# Artificial Intelligence

## Zorgrobots

**Robots in de zorg** zijn machines die helpen bij verschillende taken in ziekenhuizen, bij behandelingen, of bij het ondersteunen van mensen die zorg nodig hebben. Deze robots kunnen heel veel verschillende dingen doen, van operaties uitvoeren tot mensen helpen met bewegen of zelfs gezelschap houden.

Er zijn **verschillende soorten robots** , en ze worden steeds slimmer. In de toekomst worden ze waarschijnlijk zelfs nog belangrijker voor de zorg. Laten we eens kijken naar de soorten robots die er op dit moment zijn en wat ze doen.

### **1. Chirurgische robots**

Chirurgische robots zijn ontworpen om artsen te helpen bij operaties. Een bekend voorbeeld hiervan is de **Da Vinci-robot** .

- **Wat doen ze?**
    - Ze helpen chirurgen bij **preciesere operaties** . De robot heeft zeer fijne bewegingen, waardoor de arts met een kleine incisie (een klein snijwondje) heel precies kan werken.
    - Dit maakt operaties **minder ingrijpend** , wat betekent dat de patiënt sneller kan herstellen.
- **Voorbeeld:**
    - Als iemand een **blaaskankeroperatie** moet ondergaan, kan de Da Vinci-robot helpen om de tumor met veel precisie te verwijderen zonder dat er geen grote wonden ontstaan.
- **Wat verwachten we in de toekomst?**
    - Chirurgische robots zullen steeds meer **zelfstandig** kunnen werken en artsen helpen bij complexere operaties, zelfs op afstand. Denk aan een robot die via een computerverbinding een operatie uitvoert, terwijl de arts ergens anders is.

### **2. Zorgrobots**

Er zijn robots die speciaal zijn ontworpen om **oudere of verstandelijk gehandicapte mensen** te ondersteunen, vooral als ze niet meer goed voor zichzelf kunnen zorgen. Een bekend voorbeeld is de pepper-robot.

.

- **Wat doen ze?**
    - **Pepper** kan gesprekken voeren, gezelschap bieden, herinneringen geven (zoals medicijnen innemen of afspraken), en zelfs simpele taken uitvoeren, zoals het bedienen van apparatuur.
    - Ze kunnen **sociale interactie** bieden, wat belangrijk is voor ouderen die zich vaak eenzaam voelen.
- **Voorbeeld:**
    - Een zorgrobot kan bij een oudere persoon thuis herinneren dat het tijd is om hun medicijnen in te nemen of kan helpen met het bedienen van de tv.
- **Wat verwachten we in de toekomst?**
    - Zorgrobots zullen **slimmer worden** en kunnen bijvoorbeeld **bewegingen monitoren** , zoals valdetectie (wanneer iemand valt). Ze kunnen ook **gezondheidssignalen** in de gaten houden en waarschuwingen naar de zorgverlener sturen.

### **3. Revalidatierobots**

Deze robots helpen mensen die herstellen van een blessure of operatie om **weer te bewegen** en **sterker te worden** . Ze kunnen bijvoorbeeld helpen na een beroerte, wanneer iemand moeite heeft met lopen.

- **Wat doen ze?**
    - Deze robots helpen patiënten om **bewegingspatronen** te oefenen. Dit kunnen robots zijn die patiënten **helpen bij het lopen** of armbewegingen.
    - Ze passen zich aan aan de **behoeften van de patiënt** , zodat de patiënt in zijn of haar eigen tempo kan herstellen.
- **Voorbeeld:**
    - Een patiënt die een **beroerte** heeft gehad kan een robot gebruiken om **oefeningen** te doen die hen helpen weer te leren lopen.
- **Wat verwachten we in de toekomst?**
    - Revalidatierobots zullen **persoonlijker** worden, waarbij ze rekening houden met de voortgang van de patiënt en het type revalidatie dat ze nodig hebben.

### **4. Logistieke robots in ziekenhuizen**

Ziekenhuizen hebben veel spullen die moeten worden verplaatst, zoals medicijnen, bloedmonsters of schone bedden. Sommige ziekenhuizen gebruiken robots om deze taken te **automatiseren** .

- **Wat doen ze?**
    - Deze robots kunnen bijvoorbeeld medicijnen **afleveren bij de juiste patiënt** of **bloedmonsters naar het laboratorium brengen** .
    - Dit bespaart tijd voor het ziekenhuispersoneel, zodat zij zich kunnen concentreren op andere belangrijke taken.
- **Voorbeeld:**
    - In een ziekenhuis kan een robot bijvoorbeeld een **medicatiekar** door de gangen sturen, zodat de verpleegkundigen geen tijd hoeven te besteden aan het rondbrengen van medicijnen.
- **Wat verwachten we in de toekomst?**
    - Logistieke robots zullen steeds meer kunnen **samenwerken** met andere systemen in het ziekenhuis, zoals automatische voorraadbeheersystemen of patiëntregistraties, en **zelf beslissingen nemen** over waar ze spullen naartoe moeten brengen.

### **5. Gezondheidsmonitoringrobots**

Er zijn ook robots die helpen bij het **monitoren van de gezondheid** van patiënten, vooral op de **intensive care (IC)** of in **verpleegtehuizen** .

- **Wat doen ze?**
    - Deze robots kunnen **leefomstandigheden monitoren** , zoals de hartslag, bloeddruk of ademhaling van een patiënt.
    - Ze kunnen de arts of verpleegkundige **waarschuwen** als er iets mis is.
- **Voorbeeld:**
    - Een robot kan het **bloeddrukapparaat** bedienen en de resultaten automatisch naar het ziekenhuisinformatiesysteem sturen.
- **Wat verwachten we in de toekomst?**
    - Deze robots zullen **slimmer worden** en mogelijk zelfs **gezondheidssignalen analyseren** om voorspellingen te doen over toekomstige gezondheidsproblemen.

### Wat verwachten we van robots in de toekomst?

In de toekomst zullen robots **intelligenter** worden, en kunnen ze **meer taken zelfstandig uitvoeren** . Ze zullen steeds **slimmer** worden in het herkennen van gezondheidsproblemen, het bieden van zorg en het ondersteunen van zorgprofessionals.

- **Samenwerking met artsen:** In plaats van artsen te vervangen, zullen robots **meer samenwerken** met zorgprofessionals om sneller en beter te kunnen werken.
- **Meer autonomie:** Robots zullen **zelfstandig patiënten kunnen monitoren** en zelfs **behandelingen kunnen aanpassen** op basis van gegevens die ze verzamelen.
- **Zelflerende robots:** Robots zullen leren van elke interactie en elke patiënt, zodat ze **personaliseren** wat ze doen voor elke patiënt.

### Samenvatting:

Robots in de zorg helpen al op veel manieren, van het uitvoeren van operaties tot het ondersteunen van ouderen en het monitoren van patiënten. In de toekomst zullen ze nog **slimmer en zelfstandiger** worden, wat zorgprofessionals helpt om sneller en beter zorg te bieden.

## Robots

- [Attendi spraakgestuurd rapporteren](https://www.youtube.com/watch?v=UDV_Kohol5k)
- [Robots om patientenkamers te desinfecteren](https://www.zorgsaam.org/over-ons/nieuws/4161/#:~:text=Ziekenhuis%20ZorgSaam%20test%20robot%20schoonmakers,robots%20dit%20jaar%20nog%20ingevoerd.)
- [Medido medicijndispencer](https://www.youtube.com/watch?v=fvgMWNnyIHQ)
- [Medimo medicijncontrole](https://www.youtube.com/watch?v=JAY_DzwWF2I)
- Tinybots in de zorg zoals [Tessa](https://www.youtube.com/watch?v=8Q-5Z8IbaRk&t=11s) en [Maatje](https://www.youtube.com/watch?v=rkWAoGQ1fx4&t=1s)
- [Smart glasses in de zorg om medicijnen te controleren](https://www.youtube.com/watch?v=_5JQ_QWy0NE) en [om studenten te begeleiden en het mee laten beoordelen tijdens wondzorg](https://www.youtube.com/watch?v=PFpZsSf3FgY)
- Flo. Terugvinden van apparatuur op met airtags

### Onderwerpen

- [Zorgrobots](#zorgrobots)
- [Robots](#robots)
### Pagina's

[Introductie](/ai_engineer/introductie)

[Software Developer](/ai_engineer/software-developer)

[Development Tools](/ai_engineer/development-tools)

[Pydantic](/ai_engineer/pydantic)

[API](/ai_engineer/api)

[Structured Output](/ai_engineer/structured-output)

[Streamlit chatbot](/ai_engineer/streamlit-chatbot)

[RAG](/ai_engineer/rag)

[Agents](/ai_engineer/agents)

[Links](/ai_engineer/links)

[Introductie](/ai_engineer/introductie)

[Software Developer](/ai_engineer/software-developer)

[Development Tools](/ai_engineer/development-tools)

[Pydantic](/ai_engineer/pydantic)

[API](/ai_engineer/api)

[Structured Output](/ai_engineer/structured-output)

[Streamlit chatbot](/ai_engineer/streamlit-chatbot)

[RAG](/ai_engineer/rag)

[Agents](/ai_engineer/agents)

[Links](/ai_engineer/links)

# AI-engineer

## Agents

### Onderwerpen

- [Agents](#agents)
### Pagina's

[Introductie](/ai/introductie)

[Uitleg keuzedeel](/ai/uitleg-keuzedeel)

[Wat is AI](/ai/wat-is-ai)

[Starten met prompting](/ai/starten-met-prompting)

[Studeren met AI](/ai/studeren-met-ai)

[Machine learning](/ai/machine-learning)

[Robotica](/ai/robotica)

[AI en Healthcare](/ai/ai-en-healthcare)

[Zorgrobots](/ai/zorgrobots)

[Realities](/ai/realities)

[Internet of things](/ai/internet-of-things)

[Serious Games](/ai/serious-games)

[Sound and Vision](/ai/sound-and-vision)

[Ethiek en privacy](/ai/ethiek-en-privacy)

[Ethiek en privacy 2](/ai/ethiek-en-privacy-2)

[Design Thinking](/ai/design-thinking)

[AI Opdrachten](/ai/ai-opdrachten)

[Links](/ai/links)

[AI en design thinking](/ai/ai-en-design-thinking)

[Introductie](/ai/introductie)

[Uitleg keuzedeel](/ai/uitleg-keuzedeel)

[Wat is AI](/ai/wat-is-ai)

[Starten met prompting](/ai/starten-met-prompting)

[Studeren met AI](/ai/studeren-met-ai)

[Machine learning](/ai/machine-learning)

[Robotica](/ai/robotica)

[AI en Healthcare](/ai/ai-en-healthcare)

[Zorgrobots](/ai/zorgrobots)

[Realities](/ai/realities)

[Internet of things](/ai/internet-of-things)

[Serious Games](/ai/serious-games)

[Sound and Vision](/ai/sound-and-vision)

[Ethiek en privacy](/ai/ethiek-en-privacy)

[Ethiek en privacy 2](/ai/ethiek-en-privacy-2)

[Design Thinking](/ai/design-thinking)

[AI Opdrachten](/ai/ai-opdrachten)

[Links](/ai/links)

[AI en design thinking](/ai/ai-en-design-thinking)

# Artificial Intelligence

## Sound and Vision

## Video

- [Pika](https://pika.art/login)

## Sound

- [Suno music creation](https://suno.com/create) met [prompting tips en secrets](https://www.youtube.com/watch?v=D5FBP-vv72c)
- [Text to speech en voice-cloning met Elevenlabs](https://elevenlabs.io/)

### Onderwerpen

- [Sound and Vision](#sound-and-vision)
- [Video](#video)
- [Sound](#sound)
### Pagina's

[Introductie](/ai/introductie)

[Uitleg keuzedeel](/ai/uitleg-keuzedeel)

[Wat is AI](/ai/wat-is-ai)

[Starten met prompting](/ai/starten-met-prompting)

[Studeren met AI](/ai/studeren-met-ai)

[Machine learning](/ai/machine-learning)

[Robotica](/ai/robotica)

[AI en Healthcare](/ai/ai-en-healthcare)

[Zorgrobots](/ai/zorgrobots)

[Realities](/ai/realities)

[Internet of things](/ai/internet-of-things)

[Serious Games](/ai/serious-games)

[Sound and Vision](/ai/sound-and-vision)

[Ethiek en privacy](/ai/ethiek-en-privacy)

[Ethiek en privacy 2](/ai/ethiek-en-privacy-2)

[Design Thinking](/ai/design-thinking)

[AI Opdrachten](/ai/ai-opdrachten)

[Links](/ai/links)

[AI en design thinking](/ai/ai-en-design-thinking)

[Introductie](/ai/introductie)

[Uitleg keuzedeel](/ai/uitleg-keuzedeel)

[Wat is AI](/ai/wat-is-ai)

[Starten met prompting](/ai/starten-met-prompting)

[Studeren met AI](/ai/studeren-met-ai)

[Machine learning](/ai/machine-learning)

[Robotica](/ai/robotica)

[AI en Healthcare](/ai/ai-en-healthcare)

[Zorgrobots](/ai/zorgrobots)

[Realities](/ai/realities)

[Internet of things](/ai/internet-of-things)

[Serious Games](/ai/serious-games)

[Sound and Vision](/ai/sound-and-vision)

[Ethiek en privacy](/ai/ethiek-en-privacy)

[Ethiek en privacy 2](/ai/ethiek-en-privacy-2)

[Design Thinking](/ai/design-thinking)

[AI Opdrachten](/ai/ai-opdrachten)

[Links](/ai/links)

[AI en design thinking](/ai/ai-en-design-thinking)

# Artificial Intelligence

## Design Thinking

#### [Waarom design thinking ?](https://designthinkingworkshop.nl/design-thinking-methode/)

In dit onderdeel proberen we een oplossing te vinden voor een 'wicked problem'. Een wicked problem is een ingewikkeld probleem dat niet makkelijk of direct op te lossen is, omdat er veel verschillende dingen bij elkaar komen. Denk aan problemen zoals klimaatverandering, armoede, of ongelijkheid. Wat deze problemen lastig maakt, is dat er geen enkele, simpele oplossing is die iedereen blij maakt. Elke keer dat je iets probeert te verbeteren, heeft het invloed op iets anders - soms zelfs met onverwachte gevolgen.

In design thinking zijn wicked problems juist interessant, omdat de methode bedoeld is om creatief en praktisch te denken over problemen die met traditionele methoden moeilijk op te lossen zijn.

- Bij design thinking ga je eerst heel goed begrijpen wat het probleem is, vanuit verschillende invalshoeken
- Je probeert je te verplaatsen in de mensen die ermee te maken hebben.
- Daarna ga je ideeën bedenken, testen en aanpassen om te zien wat werkt. Dit betekent dat je voortdurend aanpast en bijstelt, omdat je steeds meer leert over wat het probleem precies inhoudt en welke oplossingen helpen.
- [De Design Thinking Methode Uitgelegd](https://designthinkingworkshop.nl/design-thinking-methode/)

## Stap 1: Emphasize

Met welke 'wicked problems' heb je te maken in jouw branch? Soms zijn kleine problemen onderdeel van een groter probleem. Probeer een oplossing te bedenken die niet alleen een kleiner probleem oplost, maar ook onderdeel uitmaakt van de oplossing van een groter probleem.

- [Wicked problems met Don Norman](https://www.youtube.com/watch?v=rmM0kRf8Dbk)

#### Portfolio opdracht

- Organiseer een gesprek met een paar mensen uit de branch waarin jij voor wordt opgeleid.
- Bespreek welke problemen of uitdagingen zich voordoen.
- Probeer verschillende mensen te spreken, die ieder vanuit een ander perspectief met het probleem te maken hebben.

#### Oefening: Role-Playing Carousel

1. **Kies een probleem** : Bijvoorbeeld: "De school wil mobiele telefoons verbieden in de klas".
2. **Identificeer perspectieven** : Welke verschillende mensen of groepen zijn bij dit probleem betrokken.
3. **Verdeel de rollen** :

- Groepjes maken. Elke groep vertegenwoordigt één van deze rollen.

4. **Stel vragen** :
    - Wat zijn onze zorgen in deze situatie?
    - Wat hopen wij te bereiken?
    - Hoe beïnvloedt dit probleem ons?
5. **Dialoog/discussie** :

- Laat elke groep vanuit hun perspectief hun gedachten over het probleem presenteren.
- Wat zouden zij willen dat er gebeurt? Welke oplossingen zien zij?
- Gebruik de [Empathy map template](https://static.edutorial.nl/ai/empathy-map.pdf) en gebruik post-it notes om deze in te vullen

6. **Reflectie** :

- Hoe voelde het om het probleem vanuit een ander perspectief te bekijken.
- Wat heb je geleerd over de complexiteit van het probleem?
- Waren er verrassende inzichten?

## Stap 2: Probleemdefinitie

Geef een duidelijke definitie van het probleem gebaseerd op de input van de stakeholders en het onderzoek dat je hebt gedaan.

**Maak een mindmap** In de mindmap maak je duidelijk wie en wat er allemaal te maken hebben met het probleem. Een mindmap is een handige tool om informatie op een gestructureerde en visueel aantrekkelijke manier te organiseren, zodat je er beter inzicht in krijgt en deze makkelijker kunt onthouden en toepassen.

- Tip: Maak gebruik van chatGPT om een mindmap te maken (die je vervolgens zelf kan aanvullen en aanpassen) Je kunt hiervoor de speciale tools gebruiken (Flowcharts &amp; Mindmaps)
- Bewerk de mindmap in [Miro](https://www.miro.com/) of [Blocks and Arrows](https://blocksandarrows.com/)

**Maak een Bloemassociatie** De bloemassociatie is een brainstormtechniek. Het laat de groep namelijk afstand nemen van het probleem. Bij deze techniek wordt namelijk vanuit de HKW-vraag (Hoe Kunnen We...) toegewerkt naar een woord dat niets meer te maken heeft met de vraag en het probleem. Zodat er vanuit daar nieuwe ideeën ontstaan.

1. Formuleer de HKW-vraag (Hoe kunnem we....)
2. Wat is het belangrijkste woord uit de probleemvraag. Zet die in het midden
3. Associëren - Bedenk woorden die iets te maken hebben met het woord in het midden en plaats ze als bloemblaadjes rondom het midden.
4. Associeer de buitenste blaadjes weer met nieuwe woorden, plaats die weer rondom het woord waarmee ze geassocieerd zijn.
5. Kies nu een woord dat ver uit het midden staat
6. Genereer zo veel mogelijk ideeën op basis van het uitgekozen woord.

bloemassociatie

<!-- image -->

## Stap 3: Ideeën

Uiteindelijk moeten we op het beste idee uitkomen.

- Maak van de ideeën tot nu toe een "Wall of ideas"
- Je kunt daar deze [template](https://static.edutorial.nl/ai/wall-of-ideas.jpg) voor gebruiken

wall of ideas

<!-- image -->

- Van hier uit ga je op zoek naar het beste idee, maar wat is het beste ?
- Pitch je beste idee aan een groep van 6 jury-leden. De juryleden hebben allemaal een gekleurde hoed.

zes hoeden methode

<!-- image -->

- Probeer in gesprek met de juryleden er achter te komen of je het bij het rechte einde hebt.
- Je kunt je idee verder verbeteren door de feedback van de jury in je idee te verwerken.

## Stap 4: Prototype

In de prototype-fase ga je met je team een aantal goedkope en vereenvoudigde versies realiseren van jouw oplossing. Het doel van deze fase is om op experimentele wijze de best mogelijke oplossing te ontdekken. De prototypes worden gedeeld en getest. Het resultaat van deze fase is een goed gevoel bij de beperkingen van de oplossing, bij de open eindjes, en bij hoe betrokkenen zouden reageren als de oplossing geïmplementeerd zou worden.

Je kunt natuurlijk heel goed AI gebruiken bij de ontwikkeling van je prototype. Geef de juiste AI-tools de instructies die nodig zijn om jouw oplossing weer te geven.

## Stap 5: Testen en laten zien dat het werkt

De laatste fase van de Design Thinking Methode is het testen van het product. Ondanks dat dit de laatste fase is, is het vaak niet het einde van het ontwerpproces. Omdat Design Thinking een iteratief proces is genereert de test fase vaak weer veel input voor eerdere fases. Zo kan het probleem opnieuw gedefinieerd worden of je genereert nieuwe gebruikersinzichten, waardoor de oplossing voor het probleem ook aangepast moet worden.

- Leg in een video vast hoe je de stappen van het design thinking proces hebt doorlopen.
- Maak uiteraard gebruik van AI om materiaal te produceren (video, geluid, stemmen, teksten etc.)
- Upload je video naar youtube (privé, maar met deelbare link)

### Onderwerpen

- [Design Thinking](#design-thinking)
- [Stap 1: Emphasize](#stap-1%3A-emphasize)
- [Stap 2: Probleemdefinitie](#stap-2%3A-probleemdefinitie)
- [Stap 3: Ideeën](#stap-3%3A-idee%C3%ABn)
- [Stap 4: Prototype](#stap-4%3A-prototype)
- [Stap 5: Testen en laten zien dat het werkt](#stap-5%3A-testen-en-laten-zien-dat-het-werkt)
### Pagina's

[Introductie](/python_int/introductie)

[Python classes](/python_int/python-classes)

[Python ai](/python_int/python-ai)

[Introductie](/python_int/introductie)

[Python classes](/python_int/python-classes)

[Python ai](/python_int/python-ai)

# Python intermediate

## Introductie

In deze python cursus wordt dieper ingegaan op het werken met modules, classes en ai-toepassingen. Python is de op gebied van AI een van de belangrijkste programmeertalen. Er zijn al veel modules beschikbaar waardoor je kunt werken met populaire LLM's. In deze cursus gaan we dieper in op systemen en applicaties die gebruik maken van AI en LLM's.

## Doel van de cursus

- Leren werken met AI, classes en modules met python
- Leren werken met python als taal om AI applicaties te bouwen.
- Python verdieping op data-analyse
- Python als taal voor IoT-oplossingen

## Voorwaarden om aan deze cursus te beginnen

- Je hebt basiskennis van Python
- Je hebt enige ervaring met prompten en het werken met AI chatsystemen.
- Je hebt ervaring met Git en Github. Je kunt applicatie veilig opslaan en beheren met deze systemen.

### Onderwerpen

- [Introductie](#introductie)
- [Doel van de cursus](#doel-van-de-cursus)
- [Voorwaarden om aan deze cursus te beginnen](#voorwaarden-om-aan-deze-cursus-te-beginnen)
### Pagina's

[Introductie](/python_int/introductie)

[Python classes](/python_int/python-classes)

[Python ai](/python_int/python-ai)

[Introductie](/python_int/introductie)

[Python classes](/python_int/python-classes)

[Python ai](/python_int/python-ai)

# Python intermediate

## Bouwstenen voor je Programma's

Stel je voor dat je een game aan het maken bent. In die game heb je allerlei objecten: spelers, vijanden, wapens, items, enzovoort. Elk van deze objecten heeft bepaalde eigenschappen (bijvoorbeeld: een speler heeft een naam, levenspunten, een score) en kan bepaalde acties uitvoeren (bijvoorbeeld: een speler kan bewegen, aanvallen, items oppakken).

Als je dit allemaal zonder classes zou doen, wordt je code al snel een grote warboel. Je zou dan misschien losse variabelen hebben zoals `speler1_naam` , `speler1_levens` , `speler2_naam` , `speler2_levens` , enzovoort. Dit is niet alleen onoverzichtelijk, maar ook lastig te onderhouden.

Hier komen **classes** om de hoek kijken! Een class is als een blauwdruk of een sjabloon voor het maken van objecten. Het definieert de eigenschappen (data) en de acties (functies) die objecten van dat type zullen hebben.

### Waarom classes gebruiken?

1. **Organisatie** : Je groepeert gerelateerde data en functionaliteit bij elkaar. Dit maakt je code veel overzichtelijker en makkelijker te begrijpen.
2. **Herbruikbaarheid** : Als je eenmaal een class hebt gedefinieerd, kun je er zoveel objecten (ook wel 'instances' genoemd) van maken als je wilt. Je hoeft niet steeds dezelfde code te herhalen.
3. **Modulariteit** : Je kunt complexe programma's opdelen in kleinere, behapbare stukjes. Elke class is verantwoordelijk voor een specifiek deel van de functionaliteit.

### Hoe ziet een class eruit?

Laten we eens kijken naar een simpel voorbeeld van een `Speler` class:

```
# 1. Class definitie
class Speler : # 2. De '__init__' methode (constructor) # Deze methode wordt automatisch aangeroepen wanneer je een nieuw Speler-object maakt. # 'self' verwijst naar het object zelf. def __init__ ( self , naam , levenspunten ) : self . naam = naam # Eigenschap: naam van de speler self . levenspunten = levenspunten # Eigenschap: levenspunten van de speler self . score = 0 # Elke speler begint met een score van 0 # 3. Methoden (functies binnen de class) def beweeg ( self , richting ) : print ( f" { self . naam } beweegt naar { richting } ." ) def neem_schade ( self , schade ) : self . levenspunten -= schade print ( f" { self . naam } heeft { schade } schade geleden. Nog { self . levenspunten } levenspunten over." ) if self . levenspunten <= 0 : print ( f" { self . naam } is verslagen!" ) def verhoog_score ( self , punten ) : self . score += punten print ( f" { self . naam } heeft { punten } punten verdiend. Nieuwe score: { self . score } ." )
# 4. Objecten (instances) maken van de class
print ( "--- Spelers aanmaken ---" ) speler1 = Speler ( "HeroBoy" , 100 ) # We maken een Speler-object genaamd speler1 speler2 = Speler ( "DarkKnight" , 120 ) # We maken een ander Speler-object genaamd speler2
# 5. Eigenschappen van objecten benaderen
print ( f"Speler 1 naam: { speler1 . naam } , Levenspunten: { speler1 . levenspunten } " )
print ( f"Speler 2 naam: { speler2 . naam } , Levenspunten: { speler2 . levenspunten } " )
# 6. Methoden van objecten aanroepen
print ( "\n--- Spelers in actie ---" ) speler1 . beweeg ( "noorden" ) speler2 . beweeg ( "oosten" ) speler1 . neem_schade ( 20 ) speler2 . verhoog_score ( 50 ) speler1 . verhoog_score ( 10 ) speler1 . neem_schade ( 90 ) # Speler 1 wordt verslagen
print ( f"\nUiteindelijke score { speler2 . naam } : { speler2 . score } " )
```

### Uitleg van de code:

1. **`class Speler:`** : Dit is de definitie van onze class. We geven het de naam `Speler` . Classnamen beginnen traditioneel met een hoofdletter.
2. **`def __init__(self, naam, levenspunten):`** : Dit is een speciale methode die de **constructor** wordt genoemd.
    - Het wordt **automatisch aangeroepen** wanneer je een nieuw object van deze class maakt (bijvoorbeeld `Speler("HeroBoy", 100)` ).
    - **`self`** : Dit is een verplichte eerste parameter in elke methode van een class. Het verwijst naar het *object zelf* dat wordt gemaakt. Hiermee kun je eigenschappen aan dat specifieke object toewijzen (bijvoorbeeld `self.naam = naam` ).
    - **`naam`** **en** **`levenspunten`** : Dit zijn parameters die je meegeeft wanneer je een nieuw `Speler` -object maakt. Deze worden gebruikt om de initiële eigenschappen van het object in te stellen.
    - `self.naam = naam` , `self.levenspunten = levenspunten` , `self.score = 0` : Hier worden de eigenschappen ( `naam` , `levenspunten` , `score` ) aan het object toegewezen. Elk `Speler` -object zal zijn eigen unieke waarden voor deze eigenschappen hebben.
3. **`def beweeg(self, richting):`** , **`def neem_schade(self, schade):`** , **`def verhoog_score(self, punten):`** : Dit zijn gewone methoden (functies) die deel uitmaken van de `Speler` -class. Ze definiëren de acties die een `Speler` -object kan uitvoeren. Ook hier is `self` de eerste parameter om toegang te krijgen tot de eigenschappen van het object ( `self.naam` , `self.levenspunten` , etc.).
4. **`speler1 = Speler("HeroBoy", 100)`** : Dit is hoe je een **object** (of **instance** ) van de `Speler` -class maakt. Je 'roept' de class aan als een functie, en de `__init__` methode wordt uitgevoerd om het object te initialiseren. `speler1` is nu een uniek `Speler` -object.
5. **`speler1.naam`** , **`speler2.levenspunten`** : Je kunt toegang krijgen tot de eigenschappen van een object met behulp van de 'punt'-notatie ( `objectnaam.eigenschap` ).
6. **`speler1.beweeg("noorden")`** , **`speler2.neem_schade(30)`** : Je roept de methoden van een object aan met behulp van de 'punt'-notatie ( `objectnaam.methode()` ).

### Conclusie

Classes zijn een fundamenteel concept in objectgeoriënteerd programmeren (OOP), een programmeerparadigma dat heel veel wordt gebruikt in de softwareontwikkeling. Door classes te gebruiken, schrijf je code die:

- Beter georganiseerd is
- Makkelijker te begrijpen en te onderhouden is
- Eenvoudiger uit te breiden is

### Onderwerpen

- [Bouwstenen voor je Programma's](#bouwstenen-voor-je-programma's)
### Pagina's

[Introductie](/python_int/introductie)

[Python classes](/python_int/python-classes)

[Python ai](/python_int/python-ai)

[Introductie](/python_int/introductie)

[Python classes](/python_int/python-classes)

[Python ai](/python_int/python-ai)

# Python intermediate

Je kunt Python heel goed gebruiken om te communiceren en data uit te wisselen met een Large Language Model (LLM). Hieronder zie je hoe je dat kunt doen:

### Stap 1: Kies je LLM API

Er zijn verschillende grote spelers op de markt. Je keuze hangt af van je project, budget en voorkeuren:

1. **OpenAI API** : Dit is de meest populaire keuze. Ze bieden toegang tot modellen zoals GPT-3.5 en GPT-4.
    - **Voordelen** : Zeer krachtige modellen, uitstekende documentatie, grote community.
    - **Nadelen** : Niet gratis, vereist een API-sleutel en betaling (pay-as-you-go).
    - **Startpunt** : [OpenAI API documentatie](https://platform.openai.com/docs/overview)
2. **Google Gemini API (via Google AI Studio)** : Google's antwoord op OpenAI. Biedt toegang tot de Gemini-modellen.
    - **Voordelen** : Krachtige modellen, vaak genereuze gratis-tier limieten voor persoonlijk gebruik, geïntegreerd in het Google-ecosysteem.
    - **Nadelen** : Relatief nieuw, de documentatie en community zijn nog in ontwikkeling vergeleken met OpenAI.
    - **Startpunt** : [Google AI Studio](https://aistudio.google.com/) (hier kun je API-sleutels krijgen en experimenteren) en [Google Cloud Vertex AI](https://cloud.google.com/vertex-ai) (voor meer enterprise-achtige toepassingen).
3. **Hugging Face (Transformers library)** : Dit is geen directe API zoals OpenAI of Google, maar een platform en library voor het hosten en gebruiken van *vele verschillende* open-source LLM's.
    - **Voordelen** : Enorme verscheidenheid aan modellen (gratis en commercieel), flexibiliteit, veel controle als je lokaal modellen wilt draaien.
    - **Nadelen** : Vereist meer technische kennis om modellen lokaal te draaien, prestaties variëren sterk per model.
    - **Startpunt** : [Hugging Face Hub](https://huggingface.co/models) en [Transformers library](https://huggingface.co/docs/transformers/index) .
4. **Anthropic (Claude API)** : Biedt de Claude-modellen aan, bekend om hun veiligheid en nuttigheid.
    - **Voordelen** : Concurrerende modellen, vaak goede prestaties op specifieke taken.
    - **Nadelen** : Minder bekend en kleinere community dan OpenAI/Google.
    - **Startpunt** : [Anthropic API documentatie](https://docs.anthropic.com/en/api)

**Aanbeveling voor beginners:** Start met **OpenAI API** of **Google Gemini API** . Deze zijn het makkelijkst om mee te beginnen vanwege hun heldere documentatie en directe API-toegang.

### Stap 2: Verkrijg een API-sleutel

Voor de commerciële API's (OpenAI, Google Gemini (soms), Anthropic) heb je een API-sleutel nodig. Dit is een unieke code die je toegang geeft tot hun diensten en die vaak gekoppeld is aan je facturering.

- **OpenAI** : Ga naar [platform.openai.com](https://platform.openai.com/) en maak een account aan. Ga dan naar "API Keys" en genereer een nieuwe sleutel.
- **Google Gemini** : Ga naar [aistudio.google.com](https://aistudio.google.com/) . Je kunt hier een API-sleutel genereren. Voor productiegebruik zul je waarschijnlijk ook een Google Cloud project nodig hebben.

**Beveilig je API-sleutel!** Deel deze nooit in je code op GitHub of met anderen. Gebruik omgevingsvariabelen (environment variables) om ze veilig te houden.

### Stap 3: Installeer de Python Library

De meeste LLM API's hebben hun eigen Python client library.

- **OpenAI** : `pip install openai`
- **Google Gemini (Google Generative AI SDK)** : `pip install google-generativeai`
- **Hugging Face (voor de Transformers library)** : `pip install transformers`

### Stap 4: Je eerste API-aanroep (Voorbeeld met OpenAI)

Laten we een eenvoudig voorbeeld nemen met de OpenAI API.

```
import openai import os # 1. Je API-sleutel instellen (ZEER BELANGRIJK: Gebruik geen hardcoded sleutels in echte code!)
# Haal de API-sleutel op uit een omgevingsvariabele
# Je kunt dit instellen in je terminal: export OPENAI_API_KEY='jouw_api_sleutel'
# Of voor Windows (PowerShell): $env:OPENAI_API_KEY='jouw_api_sleutel'
# Voor CMD: set OPENAI_API_KEY='jouw_api_sleutel'
# Voor Jupyter Notebooks/Google Colab: os.environ["OPENAI_API_KEY"] = "jouw_api_sleutel" openai . api_key = os . getenv ( "OPENAI_API_KEY" )
if not openai . api_key : print ( "Fout: OPENAI_API_KEY omgevingsvariabele is niet ingesteld." ) print ( "Stel deze in voordat je het script uitvoert." ) exit ( )
def vraag_llm ( prompt_text ) : """ Stuurt een prompt naar de OpenAI LLM en retourneert het antwoord. """ try : response = openai . chat . completions . create ( model = "gpt-3.5-turbo" , # Of "gpt-4", "gpt-4o" (Omni) etc. messages = [ { "role" : "system" , "content" : "Je bent een behulpzame assistent." } , { "role" : "user" , "content" : prompt_text } ] , max_tokens = 150 , # Maximaal aantal tokens (woorden/stukjes tekst) in het antwoord temperature = 0.7 # Hoe creatief/willekeurig het antwoord is (0.0 = zeer direct, 1.0 = zeer creatief) ) return response . choices [ 0 ] . message . content except Exception as e : return f"Er is een fout opgetreden: { e } "
# Voorbeeldgebruik
if __name__ == "__main__" : gebruikers_prompt = "Geef me drie ideeën voor een korte sci-fi verhaalplot." antwoord = vraag_llm ( gebruikers_prompt ) print ( f"Jouw prompt: { gebruikers_prompt } \n" ) print ( f"LLM Antwoord:\n { antwoord } " ) gebruikers_prompt_2 = "Schrijf een gedicht over de lente." antwoord_2 = vraag_llm ( gebruikers_prompt_2 ) print ( f"\n---\nJouw prompt: { gebruikers_prompt_2 } \n" ) print ( f"LLM Antwoord:\n { antwoord_2 } " )
```

**Uitleg van de OpenAI code:**

- **`import os`** : Om je API-sleutel veilig uit een omgevingsvariabele te halen. **Dit is cruciaal!**
- **`openai.api_key = os.getenv("OPENAI_API_KEY")`** : Haalt de sleutel op. Zorg dat je de omgevingsvariabele `OPENAI_API_KEY` hebt ingesteld in je systeem voordat je het script runt.
- **`openai.chat.completions.create(...)`** : Dit is de functie die de daadwerkelijke aanroep naar het model doet.
    - **`model="gpt-3.5-turbo"`** : Specificeert welk model je wilt gebruiken. Dit is een belangrijk aspect van kosten en prestaties.
    - **`messages`** : Dit is waar je de conversatie definieert.
        - `"role": "system"` : Instructies voor het model over zijn rol/gedrag.
        - `"role": "user"` : De input van de gebruiker (jouw prompt).
        - `"role": "assistant"` : (Optioneel) Eerdere antwoorden van het model om context te bieden voor vervolgvragen.
    - **`max_tokens`** : Beperkt de lengte van het antwoord van de LLM. Handig om kosten te beheersen.
    - **`temperature`** : Bepaalt hoe "creatief" of "willekeurig" het antwoord is.
        - `0.0` : Zeer deterministisch en gefocust.
        - `1.0` : Zeer creatief en divers.

### Stap 5: Experimenteer en bouw verder

- **Lees de documentatie** : De API-documentatie van de gekozen provider is je beste vriend. Daar vind je alle parameters, best practices en voorbeeldcode.
- **Begrijp "Prompts"** : De manier waarop je je vraag (prompt) formuleert, is cruciaal voor de kwaliteit van het antwoord van een LLM. Dit heet "prompt engineering". Experimenteer met verschillende prompts.
- **Fouten afhandelen** : Voeg altijd `try-except` blokken toe om API-fouten af te handelen (bijvoorbeeld netwerkproblemen, limieten overschreden).
- **Kostenbeheer** : Houd rekening met de kosten. Begin klein, gebruik `max_tokens` en monitor je verbruik.
- **Use Cases** : Denk na over wat je wilt bouwen:
    - Een eenvoudige chatbot.
    - Een tool die samenvattingen maakt van teksten.
    - Een programma dat ideeën genereert voor verhalen, code, enz.
    - Een tool die tekst vertaalt of herschrijft.

### Belangrijke concepten voor LLM API's:

- **Token** : Een token is een stukje tekst, vaak een woord of een deel van een woord. LLM's "denken" in tokens. Kosten en `max_tokens` zijn gebaseerd op tokens.
- **Prompt Engineering** : De kunst en wetenschap van het formuleren van effectieve instructies (prompts) voor een LLM om het gewenste resultaat te krijgen.
- **Context Window** : De hoeveelheid tekst (tokens) die een LLM tegelijkertijd kan verwerken. Dit omvat zowel je input prompt als de output van het model. Oudere modellen hadden kleinere context windows.
- **Role-based chat** : Zoals je in het OpenAI voorbeeld zag, definieer je de "rollen" (system, user, assistant) in de conversatie. Dit helpt het model om de context beter te begrijpen.

### Onderwerpen
### Pagina's

[Introductie](/ai/introductie)

[Uitleg keuzedeel](/ai/uitleg-keuzedeel)

[Wat is AI](/ai/wat-is-ai)

[Starten met prompting](/ai/starten-met-prompting)

[Studeren met AI](/ai/studeren-met-ai)

[Machine learning](/ai/machine-learning)

[Robotica](/ai/robotica)

[AI en Healthcare](/ai/ai-en-healthcare)

[Zorgrobots](/ai/zorgrobots)

[Realities](/ai/realities)

[Internet of things](/ai/internet-of-things)

[Serious Games](/ai/serious-games)

[Sound and Vision](/ai/sound-and-vision)

[Ethiek en privacy](/ai/ethiek-en-privacy)

[Ethiek en privacy 2](/ai/ethiek-en-privacy-2)

[Design Thinking](/ai/design-thinking)

[AI Opdrachten](/ai/ai-opdrachten)

[Links](/ai/links)

[AI en design thinking](/ai/ai-en-design-thinking)

[Introductie](/ai/introductie)

[Uitleg keuzedeel](/ai/uitleg-keuzedeel)

[Wat is AI](/ai/wat-is-ai)

[Starten met prompting](/ai/starten-met-prompting)

[Studeren met AI](/ai/studeren-met-ai)

[Machine learning](/ai/machine-learning)

[Robotica](/ai/robotica)

[AI en Healthcare](/ai/ai-en-healthcare)

[Zorgrobots](/ai/zorgrobots)

[Realities](/ai/realities)

[Internet of things](/ai/internet-of-things)

[Serious Games](/ai/serious-games)

[Sound and Vision](/ai/sound-and-vision)

[Ethiek en privacy](/ai/ethiek-en-privacy)

[Ethiek en privacy 2](/ai/ethiek-en-privacy-2)

[Design Thinking](/ai/design-thinking)

[AI Opdrachten](/ai/ai-opdrachten)

[Links](/ai/links)

[AI en design thinking](/ai/ai-en-design-thinking)

# Artificial Intelligence

## Serious Games

#### Kansen van AI in serious gaming

- Adaptief leren: AI maakt games op maat van individuele spelers, wat resulteert in een betere leerervaring door aanpassing aan niveau en vaardigheden.
- Data-gedreven inzichten: AI analyseert grote hoeveelheden speldata, waardoor game-ontwikkelaars games sneller en efficiënter kunnen verbeteren. Dit opent ook nieuwe mogelijkheden voor onderzoek naar menselijk gedrag in bepaalde situaties.
- Meer content = meer impact: AI versnelt de contentcreatie, waardoor er meer content beschikbaar is om de gameplay en leerervaring te verbeteren. Dit zorgt voor meer betrokkenheid en langdurig gebruik door spelers.

#### Risico's bij het gebruik van AI in games

- Afhankelijkheid: Een evenwicht tussen AI en menselijke interactie is cruciaal. Overheersing door AI kan leiden tot een gebrek aan nuance en menselijke interactie, wat essentieel is in sectoren zoals gezondheidszorg en onderwijs.
- Vooringenomenheid en discriminatie: AI-algoritmes kunnen inherent bevooroordeeld zijn, wat kan leiden tot ongelijke behandeling van spelers op basis van geslacht, ras of etniciteit. Menselijke experts zijn nodig om inclusieve en veilige ervaringen te garanderen. Privacy en databeveiliging: Verzameling en verwerking van grote datasets door AI in serious games vereist zorgvuldige omgang met privacy en databeveiliging, vooral in sectoren als gezondheidszorg en onderwijs.

## Verantwoorde AI in de gezondheidszorg

Deze sectie benadrukt het belang van verantwoord gebruik van AI in serious gaming, ELSA Lab Noord-Nederland is een consortium gericht op verantwoorde AI-ontwikkeling en -toepassing in de gezondheidszorg.

- AI+ Hospital bordspel: Ontwikkeld in samenwerking met UMCG's Data Science Center in Health (DASH) om discussies over verantwoord AI-gebruik in de gezondheidszorg te stimuleren.

*(Bron: 8D Games - AI in serious gaming)*

## Succesvolle implementatie van serious games in de zorg

De whitepaper "Waarom serious games voor de zorg de eindgebruiker wel/niet bereiken" verkent de **veelvoorkomende knelpunten bij de ontwikkeling en implementatie van serious games en innovaties in de zorg** .  De paper belicht deze knelpunten vanuit het perspectief van diverse stakeholders, waaronder onderzoekers, innovatiemanagers, zorgprofessionals en gameontwikkelaars.

### Belangrijkste knelpunten en mogelijke oplossingen

**1. Te vroege focus op harde baten:**

- Bestuurders en zorgverzekeraars willen vaak al vroeg in het traject harde bewijzen zien van de baten, terwijl een gedegen effectmeting pas mogelijk is na grootschalige en langdurige implementatie.
- Oplossing: introduceer een **"uitprobeerfase"** waarin zorgmedewerkers en cliënten samen met onderzoekers de innovatie testen en feedback geven. Dit kan door middel van methoden zoals "investigative rehearsal", waarbij zorgmedewerkers de innovatie in hun eigen tempo integreren in hun werk.

**2. Starre fasemodellen:**

- De gebruikelijke fasemodellen van subsidieverstrekkers passen niet goed bij de iteratieve 'trial and error'-aanpak die cruciaal is voor de ontwikkeling van serious games.
- Oplossing: wees **transparant over de iteratieve werkwijze** in subsidieaanvragen. Betrek eindgebruikers stap voor stap in het proces en geef ze een actieve rol in het vormgeven van de innovatie.

**3. Onduidelijk eigenaarschap:**

- Na de initiële ontwikkelingsfase is het vaak onduidelijk wie verantwoordelijk is voor onderhoud, doorontwikkeling en financiering van de game.
- Oplossing: **maak al vroeg in het traject duidelijke afspraken over eigenaarschap en onderhoud** . Zorgorganisaties zouden kunnen overwegen om zelf te investeren in innovatie, waardoor ze meer betrokkenheid en verantwoordelijkheid voelen voor de lange termijn.

**4. Weerstand tegen verandering:**

- Zorgprofessionals kunnen angstig zijn voor de gevolgen van innovaties, zoals veranderingen in hun werkwijze of mogelijke banenverlies.
- Oplossing: **betrek zorgprofessionals vanaf het begin bij het proces** en **wees transparant over het doel en de impact van de innovatie** . Benadruk dat de innovatie bedoeld is om hun werk te ondersteunen en te verbeteren, en niet om hen te vervangen.

**5. Gebrek aan tijd en middelen:**

- Zorgprofessionals hebben een hoge werkdruk en missen vaak de tijd om zich te verdiepen in nieuwe technologieën.
- Oplossing: **bied trainingen en ondersteuning aan** die aansluiten bij hun werktijden en -taken. Benadruk de praktische voordelen van de innovatie en maak het gebruik ervan zo laagdrempelig mogelijk.

**6. Snelle technologische ontwikkelingen:**

- De technologie verandert snel, waardoor serious games soms al verouderd zijn voordat ze volledig geïmplementeerd en gevalideerd zijn.
- Oplossing: focus op het ontwikkelen van **flexibele en modulaire games** die gemakkelijk aangepast kunnen worden aan nieuwe technologieën. Werk samen met technologische partners die op de hoogte zijn van de laatste ontwikkelingen.

**7. Moeilijke vermarkting:**

- Kleine technologiebedrijven vinden het vaak lastig om serious games te vermarkten in de zorgsector, die traditioneel gezien huiverig is om te investeren in innovaties zonder wetenschappelijke validatie.
- Oplossing: **werk samen met onderzoekers om de effectiviteit van serious games te onderzoeken en te valideren** . Betrek familieleden en naasten van cliënten bij de eerste tests om de potentiële impact van de game te laten zien.

### Aanbevelingen voor succesvolle implementatie:

De whitepaper benadrukt het belang van de volgende best practices voor een succesvolle implementatie van serious games in de zorg:

- **Betrek eindgebruikers vroegtijdig en continu bij alle fasen van het proces** , van ideeontwikkeling tot implementatie en evaluatie.
- **Werk samen met onderzoekers** om de effectiviteit van de serious game te onderzoeken en te valideren.
- **Begin met het einde voor ogen** en denk na over praktische bezwaren en benodigde stakeholders.
- **Wees transparant over de ontwikkelingsfase** en benadruk dat feedback van eindgebruikers essentieel is.
- **Maak duidelijke afspraken over onderhoud en eigenaarschap** na de initiële ontwikkelingsfase.
- **Zorg voor organisatiebrede bekendheid van de innovatie** .
- **Betrek familie en naasten van cliënten bij het ontwikkelingsproces** .
- **Verken mogelijkheden voor samenwerking met andere zorginstellingen** om kosten en lasten te delen.
- **Wijs 'super users' aan** die fungeren als eerste aanspreekpunt en interne expert.
- **Integreer laagdrempelige rapportagesystemen** om data te verzamelen over het gebruik en de impact van de game.
- **Deel de ervaringen en successen** met de rest van de organisatie en de buitenwereld.

Door deze aanbevelingen te volgen, kunnen serious games succesvol geïmplementeerd worden in de zorgsector, met als doel de kwaliteit van zorg te verbeteren.

### Onderwerpen

- [Serious Games](#serious-games)
- [Verantwoorde AI in de gezondheidszorg](#verantwoorde-ai-in-de-gezondheidszorg)
- [Succesvolle implementatie van serious games in de zorg](#succesvolle-implementatie-van-serious-games-in-de-zorg)
### Pagina's

[Introductie](/ai/introductie)

[Uitleg keuzedeel](/ai/uitleg-keuzedeel)

[Wat is AI](/ai/wat-is-ai)

[Starten met prompting](/ai/starten-met-prompting)

[Studeren met AI](/ai/studeren-met-ai)

[Machine learning](/ai/machine-learning)

[Robotica](/ai/robotica)

[AI en Healthcare](/ai/ai-en-healthcare)

[Zorgrobots](/ai/zorgrobots)

[Realities](/ai/realities)

[Internet of things](/ai/internet-of-things)

[Serious Games](/ai/serious-games)

[Sound and Vision](/ai/sound-and-vision)

[Ethiek en privacy](/ai/ethiek-en-privacy)

[Ethiek en privacy 2](/ai/ethiek-en-privacy-2)

[Design Thinking](/ai/design-thinking)

[AI Opdrachten](/ai/ai-opdrachten)

[Links](/ai/links)

[AI en design thinking](/ai/ai-en-design-thinking)

[Introductie](/ai/introductie)

[Uitleg keuzedeel](/ai/uitleg-keuzedeel)

[Wat is AI](/ai/wat-is-ai)

[Starten met prompting](/ai/starten-met-prompting)

[Studeren met AI](/ai/studeren-met-ai)

[Machine learning](/ai/machine-learning)

[Robotica](/ai/robotica)

[AI en Healthcare](/ai/ai-en-healthcare)

[Zorgrobots](/ai/zorgrobots)

[Realities](/ai/realities)

[Internet of things](/ai/internet-of-things)

[Serious Games](/ai/serious-games)

[Sound and Vision](/ai/sound-and-vision)

[Ethiek en privacy](/ai/ethiek-en-privacy)

[Ethiek en privacy 2](/ai/ethiek-en-privacy-2)

[Design Thinking](/ai/design-thinking)

[AI Opdrachten](/ai/ai-opdrachten)

[Links](/ai/links)

[AI en design thinking](/ai/ai-en-design-thinking)

# Artificial Intelligence

## Machine learning

**Machine learning** is een tak van kunstmatige intelligentie (AI) waarbij computers leren van data en verbeteren met ervaring, zonder expliciet te worden geprogrammeerd. In plaats van handmatig regels te schrijven, worden algoritmes getraind op grote hoeveelheden data om patronen te herkennen en voorspellingen te doen.

### Voorbeelden van toepassingen

- **Afbeeldingsherkenning:** Gezichtsherkenning, objectdetectie in foto's.
- **Natuurlijke taalverwerking:** Vertaling, sentimentanalyse, chatbots.
- **Aanbevelingssystemen:** Product- of content-aanbevelingen op basis van gebruikersgedrag.
- **Medische diagnose:** Het detecteren van ziektes op basis van medische beelden.
- **Financiële voorspelling:** Voorspellen van aandelenkoersen of fraudedetectie.

### Waarom is machine learning belangrijk?

- **Automatisering:** Veel taken kunnen worden geautomatiseerd, waardoor bedrijven efficiënter kunnen werken.
- **Inzicht in data:** Machine learning kan complexe patronen in grote datasets ontdekken die voor mensen moeilijk te zien zijn.
- **Persoonlijke ervaringen:** Aanbevelingssystemen kunnen gepersonaliseerde ervaringen bieden aan gebruikers.
- **Innovatie:** Machine learning drijft innovatie in veel sectoren aan.

In essentie stelt machine learning computers in staat om te leren en zich aan te passen aan nieuwe informatie, waardoor ze steeds slimmer worden.

## Deep Learning

- **Geïnspireerd door het menselijk brein:** Deep learning maakt gebruik van kunstmatige neurale netwerken, die zijn ontworpen om de werking van het menselijk brein na te bootsen.
- **Feature learning:** In tegenstelling tot machine learning, leren deep learning modellen zelf de relevante kenmerken uit de data.
- **Complexe modellen:** Deep learning modellen zijn vaak complexer en hebben grote hoeveelheden data nodig om te trainen.

**Voorbeeld:** Een zelfrijdende auto die objecten in zijn omgeving herkent en beslissingen neemt over het sturen, remmen en accelereren.

**Wanneer gebruik je wat?**

- **Machine learning:** Geschikt voor kleinere datasets, eenvoudige problemen en wanneer je de kenmerken duidelijk kunt definiëren.
- **Deep learning:** Geschikt voor grote datasets, complexe problemen en wanneer je de relevante kenmerken niet vooraf kunt bepalen.

## Zelf aan de slag met machine learning

Je kunt zelf een computer iets leren. Google biedt [Teachable machine](https://teachablemachine.withgoogle.com/) . Je kunt hier zelf aan de slag met data en modellen, zodat je een AI-bot kunt genereren die bijvoorbeeld:

- Honden van katten kan onderscheiden
- Muziek kan classificeren
- Je stem kan herkennen tussen andere stemmen

Om 'teachable machine' iets te kunnen leren heb je data nodig. Veel data. Toch kun je al met weinig data best goede resultaten bereiken, maar meer is beter. Je kunt testdata vinden op bijvoorbeeld:

- [Teachable machine](https://teachablemachine.withgoogle.com/)
- [Kaggle - datasets en models](https://www.kaggle.com/)
- [Dataset cats and dogs](https://drive.google.com/file/d/1jJqGymhF7l9SGqGXnqySZdMDWfTiswS2/view?usp=drive_link)
- [Dataset music](https://drive.google.com/file/d/1SZz3E7zEOhLU40GOqkbyX31cqK--zG2m/view?usp=drive_link)
- [Dataset medische gegevens](https://drive.google.com/file/d/1XD-X8AeyVtK-9OxYuUUuPebApB_qqiU2/view?usp=sharing) van [Kaggle, thanks to jpmiller](https://www.kaggle.com/datasets/jpmiller/layoutlm)

#### Voorbeelden Teachable machine

- [Cats &amp; Dogs](https://teachablemachine.withgoogle.com/models/VFkAIFkV9/)
- [Rock, reggae en jazz](https://teachablemachine.withgoogle.com/models/pdEt9x-IU/)

## Links en Tests

- [Machine learning uitgelegd](https://www.youtube.com/watch?v=f_uwKZIAeM0)
- [Test over DL, ML en Generatieve AI](https://moodle.edutorial.nl/mod/quiz/view.php?id=16)
- [Hoe werken neurale netwerken](https://www.youtube.com/watch?v=aircAruvnKk)
- [NotebookLM](https://notebooklm.google.com/)

### Onderwerpen

- [Machine learning](#machine-learning)
- [Deep Learning](#deep-learning)
- [Zelf aan de slag met machine learning](#zelf-aan-de-slag-met-machine-learning)
- [Links en Tests](#links-en-tests)
### Pagina's

[Introductie](/ai/introductie)

[Uitleg keuzedeel](/ai/uitleg-keuzedeel)

[Wat is AI](/ai/wat-is-ai)

[Starten met prompting](/ai/starten-met-prompting)

[Studeren met AI](/ai/studeren-met-ai)

[Machine learning](/ai/machine-learning)

[Robotica](/ai/robotica)

[AI en Healthcare](/ai/ai-en-healthcare)

[Zorgrobots](/ai/zorgrobots)

[Realities](/ai/realities)

[Internet of things](/ai/internet-of-things)

[Serious Games](/ai/serious-games)

[Sound and Vision](/ai/sound-and-vision)

[Ethiek en privacy](/ai/ethiek-en-privacy)

[Ethiek en privacy 2](/ai/ethiek-en-privacy-2)

[Design Thinking](/ai/design-thinking)

[AI Opdrachten](/ai/ai-opdrachten)

[Links](/ai/links)

[AI en design thinking](/ai/ai-en-design-thinking)

[Introductie](/ai/introductie)

[Uitleg keuzedeel](/ai/uitleg-keuzedeel)

[Wat is AI](/ai/wat-is-ai)

[Starten met prompting](/ai/starten-met-prompting)

[Studeren met AI](/ai/studeren-met-ai)

[Machine learning](/ai/machine-learning)

[Robotica](/ai/robotica)

[AI en Healthcare](/ai/ai-en-healthcare)

[Zorgrobots](/ai/zorgrobots)

[Realities](/ai/realities)

[Internet of things](/ai/internet-of-things)

[Serious Games](/ai/serious-games)

[Sound and Vision](/ai/sound-and-vision)

[Ethiek en privacy](/ai/ethiek-en-privacy)

[Ethiek en privacy 2](/ai/ethiek-en-privacy-2)

[Design Thinking](/ai/design-thinking)

[AI Opdrachten](/ai/ai-opdrachten)

[Links](/ai/links)

[AI en design thinking](/ai/ai-en-design-thinking)

# Artificial Intelligence

## AI Opdrachten

## Maak een presentatie over een video

- Gebruik 2 of meer youtube-video's of podcasts en vul die eventueel met teksten over een AI onderwerp dat te maken heeft met de branch waarin je werkt of waar je voor wordt opgeleid of voor een hobby of onderwerp dat je aanspreekt.
- Maak transcripties van de podcasts en video's
- Maak eventueel gebruik van schermafbeeldingen uit de video
- Gebruik [Notebook LM](https://notebooklm.google.com/) om de transcriptie als bron te gebruiken
    - Maak een inhoudsopgave over de belangrijkste topics.
    - Werk de verschillende topics uit op de volgende sheets
    - Bereid een presentatie voor
- Je hoeft die presentatie niet echt zelf te houden, maar je kunt gebruik maken van een avatar (kloon van jezelf!)
    - Gebruik een tool als [HeyGen](https://app.heygen.com/get-started)
    - [Capcut video editing](https://www.capcut.com/nl-nl/) om je video mee te bewerken
    - [Hoe dat allemaal moet vind je hier!](https://www.youtube.com/watch?v=Eh2BkK-zfpM)

#### Voorbeeld:

#### AI klonen

### Onderwerpen

- [AI Opdrachten](#ai-opdrachten)
- [Maak een presentatie over een video](#maak-een-presentatie-over-een-video)
### Pagina's

[Introductie](/ai/introductie)

[Uitleg keuzedeel](/ai/uitleg-keuzedeel)

[Wat is AI](/ai/wat-is-ai)

[Starten met prompting](/ai/starten-met-prompting)

[Studeren met AI](/ai/studeren-met-ai)

[Machine learning](/ai/machine-learning)

[Robotica](/ai/robotica)

[AI en Healthcare](/ai/ai-en-healthcare)

[Zorgrobots](/ai/zorgrobots)

[Realities](/ai/realities)

[Internet of things](/ai/internet-of-things)

[Serious Games](/ai/serious-games)

[Sound and Vision](/ai/sound-and-vision)

[Ethiek en privacy](/ai/ethiek-en-privacy)

[Ethiek en privacy 2](/ai/ethiek-en-privacy-2)

[Design Thinking](/ai/design-thinking)

[AI Opdrachten](/ai/ai-opdrachten)

[Links](/ai/links)

[AI en design thinking](/ai/ai-en-design-thinking)

[Introductie](/ai/introductie)

[Uitleg keuzedeel](/ai/uitleg-keuzedeel)

[Wat is AI](/ai/wat-is-ai)

[Starten met prompting](/ai/starten-met-prompting)

[Studeren met AI](/ai/studeren-met-ai)

[Machine learning](/ai/machine-learning)

[Robotica](/ai/robotica)

[AI en Healthcare](/ai/ai-en-healthcare)

[Zorgrobots](/ai/zorgrobots)

[Realities](/ai/realities)

[Internet of things](/ai/internet-of-things)

[Serious Games](/ai/serious-games)

[Sound and Vision](/ai/sound-and-vision)

[Ethiek en privacy](/ai/ethiek-en-privacy)

[Ethiek en privacy 2](/ai/ethiek-en-privacy-2)

[Design Thinking](/ai/design-thinking)

[AI Opdrachten](/ai/ai-opdrachten)

[Links](/ai/links)

[AI en design thinking](/ai/ai-en-design-thinking)

# Artificial Intelligence

## Links

- [GPT Researcher](https://github.com/assafelovic/gpt-researcher)
- [Dave Ebbelaar](https://www.youtube.com/@daveebbelaar)
- [Dave's github repository](https://github.com/daveebbelaar)
- [Flowise AI](https://flowiseai.com/)
- [Langchain](https://python.langchain.com/docs/get_started/introduction)
- [Poki Podcast](https://podcasts.apple.com/nl/podcast/het-einde-van-apps-poki/id1692318247?i=1000639032870)
- [Retrieval Augmented GEneration](https://www.youtube.com/watch?v=T-D1OfcDW1M)
    - [Neural Seek](https://cloud.ibm.com/catalog/services/neuralseek?planId=f3c89bb5-e2ae-48fb-a9bd-4bd610724aa6)
- [Molmo, vragen stellen over afbeeldingen](https://molmo.allenai.org/)
- [Google timemachine](https://www.youtube.com/watch?v=kbSl61vnmBQ)
- [Data voor Gezondheid](https://www.datavoorgezondheid.nl/docuserie-mens--ai-in-de-zorg)
- [Toolkaart waardevolle AI](https://static.edutorial.nl/ai/00ToolkaartProgrammaWaardevolleAIv2.pdf)

## Presentaties

- [Presentatie Introductie](https://static.edutorial.nl/presentaties/index.php?tpl=deltion&md=800_artificial-intelligence/introductie.md#1)

### Onderwerpen

- [Links](#links)
- [Presentaties](#presentaties)
### Pagina's

[Introductie](/ai/introductie)

[Uitleg keuzedeel](/ai/uitleg-keuzedeel)

[Wat is AI](/ai/wat-is-ai)

[Starten met prompting](/ai/starten-met-prompting)

[Studeren met AI](/ai/studeren-met-ai)

[Machine learning](/ai/machine-learning)

[Robotica](/ai/robotica)

[AI en Healthcare](/ai/ai-en-healthcare)

[Zorgrobots](/ai/zorgrobots)

[Realities](/ai/realities)

[Internet of things](/ai/internet-of-things)

[Serious Games](/ai/serious-games)

[Sound and Vision](/ai/sound-and-vision)

[Ethiek en privacy](/ai/ethiek-en-privacy)

[Ethiek en privacy 2](/ai/ethiek-en-privacy-2)

[Design Thinking](/ai/design-thinking)

[AI Opdrachten](/ai/ai-opdrachten)

[Links](/ai/links)

[AI en design thinking](/ai/ai-en-design-thinking)

[Introductie](/ai/introductie)

[Uitleg keuzedeel](/ai/uitleg-keuzedeel)

[Wat is AI](/ai/wat-is-ai)

[Starten met prompting](/ai/starten-met-prompting)

[Studeren met AI](/ai/studeren-met-ai)

[Machine learning](/ai/machine-learning)

[Robotica](/ai/robotica)

[AI en Healthcare](/ai/ai-en-healthcare)

[Zorgrobots](/ai/zorgrobots)

[Realities](/ai/realities)

[Internet of things](/ai/internet-of-things)

[Serious Games](/ai/serious-games)

[Sound and Vision](/ai/sound-and-vision)

[Ethiek en privacy](/ai/ethiek-en-privacy)

[Ethiek en privacy 2](/ai/ethiek-en-privacy-2)

[Design Thinking](/ai/design-thinking)

[AI Opdrachten](/ai/ai-opdrachten)

[Links](/ai/links)

[AI en design thinking](/ai/ai-en-design-thinking)

# Artificial Intelligence

## AI en design thinking

## Links

- [Link naar gamma.app](https://gamma.app/)
- [Link naar gamma.app presentatie](https://mensgerichte-innovatie-m-ovx0qa6.gamma.site/)
- [Stickit-notes voorbereiden in chatGPT](https://chatgpt.com/share/67517bde-e370-8008-8a5f-fb4ada27ced5)
- [Miro empathy board](https://miro.com/app/board/uXjVL8Ck-cc=/)
- [Falende startups tijdens dot-com-crash](https://chatgpt.com/share/67517b75-8758-8008-8076-6ab88f34269c)

<!-- image -->

## Breaking News!

<!-- image -->

## Emphasize fase

#### ChatGPT

- Vraag stakeholders om een formulier in te vullen waarin zij hun gevoelens, denken, zeggen en doen uiten over een bepaald onderwerp of probleem.
- Voeg extra perspectieven toe door chatGPT personages te laten spelen (denk Ubuntu). Stel bijvoorbeeld de vraag: "Welke problemen kun je bedenken als je denkt aan je toekomst met AI en wat zal de invloed van AI zijn op jouw leven denk je? Wat zijn dan mogelijk antwoorden van 18-jarige mbo studenten van de opleiding software development? Kun je per persoon het antwoord geven zonder samen te vatten. Graag de reactie van 7 studenten op de vraag".

**ChatGPT** Hier zijn 7 mogelijke reacties van studenten op de vraag:

**Student 1:** "Ik ben bang dat AI mijn werk als developer overbodig maakt. Wat als straks alle bedrijven AI gebruiken om zelf code te schrijven en ze mensen zoals ons niet meer nodig hebben?"

**Student 2:** "Ik denk dat AI superhandig kan zijn, bijvoorbeeld om saaie stukken code automatisch te schrijven. Maar ik vraag me wel af hoe ik ervoor kan zorgen dat ik meer doe dan alleen AI aansturen."

**Student 3:** "Wat als AI fouten maakt in de code die het genereert en ik niet weet hoe ik die fouten moet oplossen? Ik ben bang dat ik afhankelijk word van tools en mijn eigen skills minder belangrijk worden."

**Student 4:** "Ik zie AI meer als een hulpmiddel dan als een bedreiging. Het kan me helpen om sneller en efficiënter te werken. Misschien kan ik zelfs leren om AI-systemen te ontwikkelen, dat lijkt me gaaf."

**Student 5:** "AI kan vast veel banen automatiseren, maar ik denk dat er ook nieuwe banen komen. Misschien ga ik werken als iemand die AI traint of onderhoudt. Dat klinkt wel interessant."

**Student 6:** "Ik maak me zorgen over ethische problemen. Wat als AI dingen doet die schadelijk zijn, zoals bias in beslissingen? En wie is er dan verantwoordelijk? Dat soort vragen houd ik wel bezig."

**Student 7:** "AI klinkt heel indrukwekkend, maar ik denk niet dat het echt alles kan overnemen. Mensen blijven nodig voor de creatieve en complexe dingen. Ik wil leren hoe ik AI kan gebruiken om zelf betere apps te maken."

"Ik wil van de reacties van de studenten een empathy map maken in miro. Kun je de reacties verdelen naar gevoel en denken, horen en zien en doen."

**Vraag** Ik wil van de reacties van de studenten een empathy map maken in miro. Kun je in miro de post-its maken en de reacties verdelen naar gevoel en denken, horen en zien en doen.

**ChatGPT** Ik kan een structuur maken voor een **empathy map** die je vervolgens kunt kopiëren en in **Miro** kunt gebruiken. De empathy map is verdeeld in vier secties:

1. **Voelen en Denken** (Feel &amp; Think)
2. **Horen** (Hear)
3. **Zien** (See)
4. **Doen** (Say &amp; Do)

Hier is een aanpak:

**1. Reageer met je reacties** Geef me de studentenreacties. Zorg ervoor dat ze duidelijk zijn zodat ik ze kan verdelen in de juiste categorieën.

**2. Output Formaat** Ik kan de reacties structureren in een tekstbestand, tabel, of een visuele map die je eenvoudig in Miro kunt invoeren. Als je afbeeldingen of een diagram wilt gebruiken, kan ik deze ook maken. Laat me weten hoe je verder wilt gaan! 😊

### Miro

- Maak in miro een sticky note en plak daar de gestructureerde tekst vanuit chatGPT.
- Laat miro automatisch nieuwe stick-it notes maken met AI

## Ideate

- [ChatGPT bloemassociatie of mindmap laten maken](https://chatgpt.com/share/67517d42-f0e0-8008-9d00-b0b9ea9a7a60)
- [Diagram op blocks and arrows](https://www.blocksandarrows.com/editor/3sUMtunKeQL3YJAF)

<!-- image -->

- [Tweesporen aanpak om ai niet onze banen over te laten nemen](https://chatgpt.com/c/67517e99-4f78-8008-89e9-666ce39f295c)

### Een idee testen

- Bonobo hats. Laat chatGPT de rollen van de bonobohats spelen.

## Prototype

- Gebruik AI tools om een visuele, 3D, muziek etc. etc. te genereren om je idee over te brengen.

## Testen en herhalen

### Onderwerpen

- [AI en design thinking](#ai-en-design-thinking)
- [Links](#links)
- [Breaking News!](#breaking-news!)
- [Emphasize fase](#emphasize-fase)
- [Ideate](#ideate)
- [Prototype](#prototype)
- [Testen en herhalen](#testen-en-herhalen)
logo

<!-- image -->

[Home](/)

[edit](https://github.com/siewers32/eleventy/blob/master/src/index.md)

[menu](#)

[Blog](/blog/introductie)

Blog

<!-- image -->

[Een overzicht van youtube-movies die zijn opgenomen tijdens online lessen](/blog/introductie)

[HTML 5](/html/introductie)

HTML 5

<!-- image -->

[Absolute basiscursus. De beste plek om te beginnen met software development.](/html/introductie)

[CSS](/css/introductie)

CSS

<!-- image -->

[Beginnen met het ontwerpen en vormgeven van websites en applicaties.](/css/introductie)

[Versiebeheer met Git](/git/introductie)

Versiebeheer met Git

<!-- image -->

[Starten met versiebeheer en het veilig stellen van bestanden met Git. Opstap naar het samenwerken in projecten.](/git/introductie)

[Database queries](/dbq/introductie)

Database queries

<!-- image -->

[Basiscursus voor developers en IT-ers. Alles over het opvragen en opslaan van gegevens in databases.](/dbq/introductie)

[Python](/python/introductie)

Python

<!-- image -->

[Beginnen met Python voor IT-ers.](/python/introductie)

[Starten met PHP](/php/introductie)

Starten met PHP

<!-- image -->

[Starten met 1 van de meest populaire programmeertalen voor het maken van websites en applicaties](/php/introductie)

[PHP Object georiënteerd](/php2/introductie)

PHP Object georiënteerd

<!-- image -->

[Introductie tot object geörienteerd programmeren. Voorbereiding op het werken met frameworks.](/php2/introductie)

[Javascript](/javascript/introductie)

Javascript

<!-- image -->

[Beginnen met javascript. Elementen in de browser interactief maken.](/javascript/introductie)

[Database ontwerp](/dbo/introductie)

Database ontwerp

<!-- image -->

[Efficiënt leren ontwerpen van relationele databases.](/dbo/introductie)

[AI](/ai/introductie)

AI

<!-- image -->

[Effectief gebruik van ChatGPT en bouwen van AI apps](/ai/introductie)

[Python Intermediate](/python_int/introductie)

Python Intermediate

<!-- image -->

[Python voor gevorderden](/python_int/introductie)

[Blockchain](/blockchain/introductie)

Blockchain

<!-- image -->

[Blockchain oriëntatie](/blockchain/introductie)

[Laravel API](/laravel_api/introductie)

Laravel API

<!-- image -->

[Back- en frontend applicaties met Vue en Laravel.](/laravel_api/introductie)

[Laravel](/laravel/introductie)

Laravel

<!-- image -->

[Fullstack applicaties met Laravel maken.](/laravel/introductie)

[Examenvoorbereiding](/examen/introductie)

Examenvoorbereiding

<!-- image -->

[Voorbereiding op het beroepsexamen in de vorm van het examenproject op school.](/examen/introductie)

[Projecten](/projecten/introductie)

Projecten

<!-- image -->

[Samenwerken in projecten.](/projecten/introductie)

[Technologie en zorg](/zt/introductie)

Technologie en zorg

<!-- image -->

[Alles over de activiteiten en bevindingen vanuit het practoraat Technologie en zorg.](/zt/introductie)

[AI engineer](/ai_engineer/introductie)

AI engineer

<!-- image -->

[Wat heb je nodig om AI engineer te worden?](/ai_engineer/introductie)
