# Visualisering av mengder

|![ Sketchnote av [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/no/09-Visualizing-Quantities.5c846edd805a5238.webp)|
|:---:|
| Visualisering av mengder – _Sketchnote av [@nitya](https://twitter.com/nitya)_ |

I denne leksjonen skal du bruke Python til å sammenligne målinger og telle kategorier i et datasett med fuglearter fra Minnesota. Hver av de 443 radene beskriver en art, ikke en enkelt fugl eller en bestandstelling. Du skal også undersøke mistenkelige målinger i stedet for å anta at et klargjort datasett er feilfritt.

## [Quiz før leksjonen](https://ff-quizzes.netlify.app/en/ds/quiz/16)

## Se på vingespennet med Matplotlib

Et utmerket bibliotek for å lage både enkle og avanserte plott og diagrammer av ulike slag er [Matplotlib](https://matplotlib.org/stable/index.html). Generelt innebærer prosessen med å plotte data ved hjelp av disse bibliotekene å finne delene av datarammen du vil rette oppmerksomheten mot, utføre eventuelle nødvendige transformasjoner av dataene, tilordne verdiene til x- og y-aksene, bestemme hvilken type plott du vil vise, og deretter vise plottet. Matplotlib tilbyr et stort utvalg av visualiseringer, men i denne leksjonen skal vi fokusere på dem som passer best til å visualisere mengder: linjediagrammer, punktdiagrammer og stolpediagrammer.

> ✅ Velg diagrammet som passer best til datastrukturen og historien du vil fortelle. 
>
> - For å analysere trender over tid: linjediagram
> - For å sammenligne kategoriverdier: stolpe- eller søylediagram
> - For å vise hvordan deler forholder seg til en helhet: kakediagram
> - For å vise en numerisk fordeling: histogram eller boksplott
> - For å vise sammenhenger mellom to målinger: punktdiagram

Hvis du har et datasett og vil finne ut hvor mye av en gitt gjenstand som inngår, er en av de første oppgavene å undersøke verdiene. 

✅ Det finnes svært gode «jukseark» for Matplotlib [her](https://matplotlib.org/cheatsheets/cheatsheets.pdf).

## Lag et linjediagram over verdiene for fuglenes vingespenn

Åpne `notebook.ipynb` filen i rotmappen til denne leksjonsmappen, og legg til en celle.

> Merk: dataene er lagret i roten av dette repositoriet, i mappen `/data` .

```python
import pandas as pd
import matplotlib.pyplot as plt
birds = pd.read_csv('../../data/birds.csv')
birds.head()
```

Disse dataene er en blanding av tekst og tall:


|      | Name                         | ScientificName         | Category              | Order        | Family   | Genus       | ConservationStatus | MinLength | MaxLength | MinBodyMass | MaxBodyMass | MinWingspan | MaxWingspan |
| ---: | :--------------------------- | :--------------------- | :-------------------- | :----------- | :------- | :---------- | :----------------- | --------: | --------: | ----------: | ----------: | ----------: | ----------: |
|    0 | Black-bellied whistling-duck | Dendrocygna autumnalis | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        47 |        56 |         652 |        1020 |          76 |          94 |
|    1 | Fulvous whistling-duck       | Dendrocygna bicolor    | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        45 |        53 |         712 |        1050 |          85 |          93 |
|    2 | Snow goose                   | Anser caerulescens     | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        79 |        2050 |        4050 |         135 |         165 |
|    3 | Ross's goose                 | Anser rossii           | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |      57.3 |        64 |        1066 |        1567 |         113 |         116 |
|    4 | Greater white-fronted goose  | Anser albifrons        | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        81 |        1930 |        3310 |         130 |         165 |

La oss plotte verdiene for maksimalt vingespenn. Denne første linjen forbinder radene i rekkefølgen de står i datasettet, ikke i tidsrekkefølge: forbindelseslinjene er bare en demonstrasjon av plotting, ikke tegn på en trend. Lengder og vingespenn behandles som centimeter (cm), og kroppsmasse som gram (g), og mistenkelige verdier undersøkes nedenfor.

```python
wingspan = birds['MaxWingspan'] 
wingspan.plot()
```

![Maksimalt vingespenn](../../../../translated_images/no/max-wingspan-02.e79fd847b2640b89.webp)

Hva legger du merke til med én gang? Det ser ut til å være minst én avvikende verdi – det er et ganske imponerende vingespenn! Et vingespenn på 2300 centimeter tilsvarer 23 meter – streifer det pterodaktyler rundt i Minnesota? La oss undersøke.

Du kan sortere målingene i Excel for å finne disse uvanlige verdiene. Her skal du fortsette å undersøke dem direkte i plottet; ikke korriger dem uten å kontrollere kilden og måleenhetene.

Legg til etiketter på x-aksen for å vise hvilke fugler det gjelder:

```python
plt.title('Max Wingspan in Centimeters')
plt.ylabel('Wingspan (CM)')
plt.xlabel('Birds')
plt.xticks(rotation=45)
x = birds['Name'] 
y = birds['MaxWingspan']

plt.plot(x, y)

plt.show()
```

![vingespenn med etiketter](../../../../translated_images/no/max-wingspan-labels-02.aa90e826ca49a9d1.webp)

Selv om etikettene er rotert 45 grader, er det for mange til at de er lesbare. La oss prøve en annen strategi: merk bare avvikerne, og plasser etikettene inne i diagrammet. Du kan bruke et punktdiagram for å få bedre plass til etikettene:

```python
plt.title('Max Wingspan in Centimeters')
plt.ylabel('Wingspan (CM)')
plt.tick_params(axis='both',which='both',labelbottom=False,bottom=False)

for i in range(len(birds)):
    x = birds['Name'][i]
    y = birds['MaxWingspan'][i]
    plt.plot(x, y, 'bo')
    if birds['MaxWingspan'][i] > 500:
        plt.text(x, y * (1 - 0.05), birds['Name'][i], fontsize=12)
    
plt.show()
```

Hva skjer her? Du brukte `tick_params` til å skjule etikettene nederst, og opprettet deretter en løkke over fugledatasettet. Da du plottet diagrammet med små, runde, blå prikker ved hjelp av `bo`, sjekket du om noen fugler hadde et maksimalt vingespenn på over 500, og viste i så fall etiketten ved siden av prikken. Du forskjøv etikettene litt langs y-aksen (`y * (1 - 0.05)`) og brukte fuglenavnet som etikett.

Hva fant du ut?

![avvikere](../../../../translated_images/no/labeled-wingspan-02.6110e2d2401cd523.webp)

## Filtrer dataene

Bald eagle og Prairie falcon har uvanlig store registrerte vingespenn. En **avvikende verdi** er en verdi som ligger langt fra de fleste andre verdiene; det kan skyldes en forskjell i måleenheter, en registreringsfeil eller en faktisk observasjon. Diagrammet alene kan ikke fortelle oss hvilken forklaring som stemmer. Tegn et plott der disse to artene midlertidig utelates, slik at du kan sammenligne:

```python
plt.title('Max Wingspan in Centimeters')
plt.ylabel('Wingspan (CM)')
plt.xlabel('Birds')
plt.tick_params(axis='both',which='both',labelbottom=False,bottom=False)
for i in range(len(birds)):
    x = birds['Name'][i]
    y = birds['MaxWingspan'][i]
    if birds['Name'][i] not in ['Bald eagle', 'Prairie falcon']:
        plt.plot(x, y, 'bo')
plt.show()
```

Dette plottet utelater midlertidig to mistenkelige vingespenn; det endrer ikke `birds`. Kontroller måleenhetene mot kilden før du korrigerer målinger. Ta med alle fuglene når du teller eller ser på lengder, som ikke er avhengige av disse vingespennene.

![punktdiagram over vingespenn](../../../../translated_images/no/scatterplot-wingspan-02.1c33790094ce36a7.webp)

Nå som det er enklere å sammenligne de gjenværende vingespennene, går vi tilbake til hele datasettet for å undersøke andre spørsmål.

Selv om linje- og punktdiagrammer kan vise informasjon om dataverdier og fordelingene deres, vil vi se nærmere på verdiene som finnes i dette datasettet. Du kan lage visualiseringer for å besvare følgende spørsmål om mengder:

> - Hvor mange av de oppførte artene tilhører hver fuglekategori?
> - Hvor mange av de oppførte artene har hver registrerte bevaringsstatus?
> - Hvor mange av de oppførte artene tilhører hver slekt eller orden (biologiske klassifiseringsgrupper)?

## Utforsk stolpediagrammer

Stolpediagrammer er nyttige når du vil vise grupperinger av data. La oss utforske fuglekategoriene i dette datasettet for å se hvilken som er vanligst målt i antall.

Lag et enkelt stolpediagram i notatblokkfilen.

✅ Bruk alle de 443 artsregistreringene når du teller kategorier. Et mistenkelig vingespenn gjør ikke artens kategori ugyldig.

Velg en størrelse med én tydelig måleenhet. Tell artene i hver kategori i stedet for å stable lengder og masser, som ikke kan summeres på en meningsfull måte:

```python
category_count = birds['Category'].value_counts()
category_count.plot.bar(title='Birds of Minnesota', ylabel='Number of species')

```

Mange kategorinavn får ikke plass på den vannrette aksen. Vend stolpene vannrett, slik at etikettene blir lettere å lese uten å endre tellingene.

✅ Legg merke til at du bruker Pandas til å håndtere dataene, og deretter lar Matplotlib lage diagrammet.

Siden det er mange kategorier, plasserer du etikettene på den loddrette aksen og bruker vannrette stolper:

```python
category_count = birds['Category'].value_counts()
plt.rcParams['figure.figsize'] = [6, 12]
category_count.plot.barh(xlabel='Number of species', ylabel='Category')
```

![kategori og lengde](../../../../translated_images/no/category-counts-02.0b9a0a4de42275ae.webp)

Ande-,/gåse- og/vannfuglkategorien har flest oppførte arter: 45. Dette betyr ikke at den omfatter flest enkeltfugler i Minnesota; datasettet måler ikke bestandsstørrelse. Ta med kategoritellingene i en tabell ved siden av diagrammet, slik at leserne kan finne nøyaktige verdier uten å være avhengige av bildet.

✅ Prøv å telle noe annet i dette datasettet. Er det noe som overrasker deg?

## Sammenligne data

Du kan prøve ulike sammenligninger av grupperte data ved å opprette nye akser. Prøv å sammenligne MaxLength for en fugl basert på kategorien den tilhører:

```python
lengths = birds.groupby('Category').agg(MinLength=('MinLength', 'min'),
                                       MaxLength=('MaxLength', 'max'))
plt.barh(y=lengths.index, width=lengths['MaxLength'])
plt.xlabel('Maximum length (cm)')
plt.rcParams['figure.figsize'] = [6, 12]
plt.show()
```

![sammenligne data](../../../../translated_images/no/category-length-02.7304bf519375c980.webp)

Sammenlign verdiene med det du forventer om disse fuglene, men sjekk tabellen før du godtar resultatet. Et diagram som ser rimelig ut, beviser ikke at de underliggende målingene er riktige.

Du kan lage mer interessante stolpediagrammer ved å legge data oppå hverandre. La oss legge Minimum Length og Maximum Length oppå hverandre for en gitt fuglekategori:

```python
minLength = lengths['MinLength']
maxLength = lengths['MaxLength']
category = lengths.index

plt.barh(category, maxLength, label='Longest maximum')
plt.barh(category, minLength, label='Shortest minimum')
plt.xlabel('Length (cm)')
plt.legend()

plt.show()
```

Hver kategori har én stolpe for den største maksimumslengden og en annen for den minste minimumslengden. Disse ytterverdiene kan komme fra forskjellige arter, så avstanden er ikke et mål på vekstspennet til én enkelt fugl. Historiske bilder viser tidligere versjoner; bruk den uttrykkelige aggregeringen og tegnforklaringen i den gjeldende koden.

![overlappende verdier](../../../../translated_images/no/superimposed-02.f03058536baeb2ed.webp)

## 🚀 Utfordring

Dette fugledatasettet inneholder mye informasjon om ulike typer fugler i et bestemt økosystem. Søk på internett etter andre fuglerelaterte datasett. Øv deg på å lage diagrammer og grafer med disse fuglene for å oppdage fakta du ikke kjente til.

## [Quiz etter leksjonen](https://ff-quizzes.netlify.app/en/ds/quiz/17)

## Repetisjon og selvstudium

Denne første leksjonen har gitt deg litt informasjon om hvordan du bruker Matplotlib til å visualisere mengder. Undersøk andre måter å arbeide med datasett på når du skal visualisere dem. [Plotly](https://github.com/plotly/plotly.py) er et bibliotek vi ikke kommer til å dekke i disse leksjonene, så ta en titt på hva det kan tilby.

## Oppgave

[Linjer, punktdiagrammer og stolper](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->