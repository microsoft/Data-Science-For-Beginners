# Visualisering av fordelinger

|![ Sketchnote av [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/no/10-Visualizing-Distributions.8097fd8abd7221a1.webp)|
|:---:|
| Visualisering av fordelinger – _Sketchnote av [@nitya](https://twitter.com/nitya)_ |

I forrige leksjon undersøkte du mistenkelige vingespennverdier og sammenlignet fuglekategorier etter lengde. Her skal du utforske hvordan målingene er fordelt blant de oppførte artene. En mistenkelig verdi bør undersøkes; en utligger er ikke automatisk en feil.

## [Quiz før leksjonen](https://ff-quizzes.netlify.app/en/ds/quiz/18)

## Utforsk fugledatasettet

En annen måte å utforske data på er å se på fordelingen, altså hvordan dataene er organisert langs en akse. Kanskje du for eksempel vil lære om den generelle fordelingen av maksimalt vingespenn eller maksimal kroppsmasse for Minnesotas fugler i dette datasettet. 

La oss finne ut litt om fordelingene i dataene i dette datasettet. I _notebook.ipynb_ -filen i rotmappen til denne leksjonsmappen importerer du Pandas, Matplotlib og dataene dine:

```python
import pandas as pd
import matplotlib.pyplot as plt
birds = pd.read_csv('../../data/birds.csv')
birds.head()
```

|      | Navn                         | Vitenskapelig navn         | Kategori              | Orden        | Familie   | Slekt       | Bevaringsstatus | Minste lengde | Største lengde | Minste kroppsmasse | Største kroppsmasse | Minste vingespenn | Største vingespenn |
| ---: | :--------------------------- | :--------------------- | :-------------------- | :----------- | :------- | :---------- | :----------------- | --------: | --------: | ----------: | ----------: | ----------: | ----------: |
|    0 | Svartbukfløyteand | Dendrocygna autumnalis | Ender/Gjess/Vannfugler | Anseriformes | Anatidae | Dendrocygna | LC                 |        47 |        56 |         652 |        1020 |          76 |          94 |
|    1 | Rødbrun fløyteand       | Dendrocygna bicolor    | Ender/Gjess/Vannfugler | Anseriformes | Anatidae | Dendrocygna | LC                 |        45 |        53 |         712 |        1050 |          85 |          93 |
|    2 | Snøgås                   | Anser caerulescens     | Ender/Gjess/Vannfugler | Anseriformes | Anatidae | Anser       | LC                 |        64 |        79 |        2050 |        4050 |         135 |         165 |
|    3 | Rossgås                 | Anser rossii           | Ender/Gjess/Vannfugler | Anseriformes | Anatidae | Anser       | LC                 |      57.3 |        64 |        1066 |        1567 |         113 |         116 |
|    4 | Stor kanadagås  | Anser albifrons        | Ender/Gjess/Vannfugler | Anseriformes | Anatidae | Anser       | LC                 |        64 |        81 |        1930 |        3310 |         130 |         165 |


Generelt kan du raskt få et inntrykk av hvordan dataene er fordelt ved å bruke et spredningsdiagram, slik vi gjorde i forrige leksjon:

```python
birds.plot(kind='scatter',x='MaxLength',y='Order',figsize=(12,8))

plt.title('Max Length per Order')
plt.ylabel('Order')
plt.xlabel('Max Length')

plt.show()
```

![maksimal lengde per orden](../../../../translated_images/no/scatter-wb.9d98b0ed7f0388af.webp)

Hvert punkt representerer den maksimale lengden i centimeter for én art, gruppert etter biologisk orden. Bruk et histogram for å se hvor mange arter som faller innenfor hvert måleintervall.

## Arbeid med histogrammer

Et **histogram** deler tallverdier inn i intervaller som kalles **binger**, og teller deretter observasjonene i hvert intervall. I motsetning til et stolpediagram med navngitte kategorier følger den horisontale aksen her en tallskala. Her `kind='hist'` tegner et histogram over maksimal kroppsmasse; hver rad teller én art, ikke én enkelt fugl.

```python
birds['MaxBodyMass'].plot(kind='hist', bins=10, figsize=(12,12),
                          xlabel='Maximum body mass (g)', ylabel='Number of species')
plt.show()
```

![fordeling over hele datasettet](../../../../translated_images/no/dist1-wb.0d0cac82e2974fbb.webp)

De fleste oppførte artene har en maksimal kroppsmasse på under 2 000 g. Prøv 30 binger i stedet for 10 for å se flere detaljer. Valg av binger endrer visningen, ikke de underliggende observasjonene:

```python
birds['MaxBodyMass'].plot(kind='hist', bins=30, figsize=(12,12),
                          xlabel='Maximum body mass (g)', ylabel='Number of species')
plt.show()
```

![fordeling over hele datasettet med en større verdi for bins](../../../../translated_images/no/dist2-wb.2c0a7a3499b2fbf5.webp)

Hele fordelingen er **høyreskjev**: de fleste observasjonene ligger i den lave enden, med en lang hale mot større masser. Hvis du vil studere mindre arter, velger du et delsett – men beskriv filteret tydelig, for det nye diagrammet representerer ikke lenger alle artene.

Velg arter med maksimal kroppsmasse på mer enn 1 g og mindre enn 60 g, og bruk 40 binger:

```python
filteredBirds = birds[(birds['MaxBodyMass'] > 1) & (birds['MaxBodyMass'] < 60)]      
filteredBirds['MaxBodyMass'].plot(kind='hist', bins=40, figsize=(12,12),
                                  xlabel='Maximum body mass (g)', ylabel='Number of species')
plt.show()     
```

![filtrert histogram](../../../../translated_images/no/dist3-wb.64b88db7f9780200.webp)

✅ Gå tilbake til hele fordelingen ved å plotte `birds['MaxBodyMass']` i stedet for `filteredBirds['MaxBodyMass']`. Å velge en kolonne og filtrere rader er to forskjellige operasjoner.

Histogrammet har også noen fine farge- og etikettforbedringer du kan prøve:

Et **2D-histogram** deler to tallakser inn i rektangulære binger. Fargen på hvert rektangel viser hvor mange observasjoner som faller innenfor det aktuelle paret av intervaller. Sammenlign maksimal kroppsmasse i gram med maksimal lengde i centimeter:

```python
x = filteredBirds['MaxBodyMass']
y = filteredBirds['MaxLength']

fig, ax = plt.subplots(tight_layout=True)
hist = ax.hist2d(x, y)
ax.set(xlabel='Maximum body mass (g)', ylabel='Maximum length (cm)')
fig.colorbar(hist[3], ax=ax, label='Number of species')
```

Fargeskalaen viser antall arter, ikke styrken på en korrelasjon. Se hvor observasjonene samler seg, og undersøk deretter om en tilsynelatende sammenheng vedvarer med andre valg av binger.

![2D-diagram](../../../../translated_images/no/2D-wb.ae22fdd33936507a.webp)

Histogrammer fungerer som regel godt for numeriske data. Hva om du vil se fordelinger basert på tekstdata? 

## Utforsk fordelinger i datasettet ved hjelp av tekstdata 

Dette datasettet inneholder også nyttig informasjon om fuglenes kategori, slekt, art og familie, i tillegg til bevaringsstatus. La oss utforske denne informasjonen om bevaring. Hvordan er fuglene fordelt etter bevaringsstatus?

> ✅ I datasettet brukes flere forkortelser for å beskrive bevaringsstatus. Disse forkortelsene kommer fra [IUCNs rødlistekategorier](https://www.iucnredlist.org/), en organisasjon som registrerer artenes status.
> 
> - CR: Kritisk truet
> - EN: Truet
> - EX: Utryddet
> - LC: Livskraftig
> - NT: Nær truet
> - VU: Sårbar

Grupper de numeriske minimumsverdiene for vingespenn etter bevaringsstatus. Bruk de samme klassegrensene for alle gruppene, slik at antallene kan sammenlignes. Her **stabler vi** antallene: den samlede høyden viser hvor mange arter som er i den aktuelle bingen. En **overlagring**, tegner derimot gjennomsiktige stolper oppå hverandre uten å summere høydene. Y-aksen viser antall, ikke vingespenn eller masse.

```python
import numpy as np
statuses = {'EX': 'Extinct', 'CR': 'Critically Endangered', 'EN': 'Endangered',
            'NT': 'Near Threatened', 'VU': 'Vulnerable', 'LC': 'Least Concern'}
wingspans = [filteredBirds.loc[filteredBirds.ConservationStatus == code, 'MinWingspan'].dropna()
             for code in statuses]
bins = np.linspace(filteredBirds.MinWingspan.min(), filteredBirds.MinWingspan.max(), 21)
fig, ax = plt.subplots()
counts, edges, patches = ax.hist(wingspans, bins=bins, stacked=True, label=list(statuses.values()))
ax.set(title='Conservation status', xlabel='Minimum wingspan (cm)', ylabel='Number of species')
ax.legend()
plt.show()
```

![vingespenn og bevaringsstatus samlet](../../../../translated_images/no/histogram-conservation-wb.3c40450eb072c14d.webp)

Det filtrerte utvalget har 179 LC-arter, 10 NT-arter, 3 VU-arter og 1 EN-art; EX og CR har ingen observasjoner. Rå antall gjenspeiler derfor hovedsakelig LC-gruppen, og er ikke bevis for at vingespenn forutsier bevaringsstatus. Sammenlign andeler eller prøv andre filtre før du trekker en konklusjon. Illustrasjonen ovenfor er fra før versjonen med felles klassegrenser og stablede stolper; diagrammet du lager nå, bør ha etikettene og antallene som er angitt i koden.

## Tetthetsdiagrammer

Et **kjerntetthetsestimat ((KDE))** tegner et jevnet estimat av en numerisk fordeling. Den vertikale aksen viser sannsynlighetstetthet, ikke antall: arealet under en normalisert kurve er 1. Dette har ingenting med fuglebestandens tetthet å gjøre, som ville krevd antall enkeltfugler per arealenhet.

Gjør deg kjent med et nytt visualiseringsbibliotek for å lage tetthetsdiagrammer: [Seaborn](https://seaborn.pydata.org/generated/seaborn.kdeplot.html). 

Når du har lastet inn Seaborn, kan du prøve et enkelt tetthetsdiagram:

```python
import seaborn as sns
import matplotlib.pyplot as plt
sns.kdeplot(filteredBirds['MinWingspan'])
plt.show()
```

![Tetthetsdiagram](../../../../translated_images/no/density1.8801043bd4af2567.webp)

Kurven oppsummerer de samme minimumsverdiene for vingespenn som histogrammet, men høyden kan ikke sammenlignes direkte med høyden på en stolpe som viser antall. Som [Seaborn-dokumentasjonen](https://seaborn.pydata.org/generated/seaborn.kdeplot.html) forklarer, kan utjevning skjule struktur eller gå utenfor gyldige grenser. Uvanlige observasjoner er en grunn til å undersøke dataene, ikke til automatisk å fjerne dem.

Estimer nå fordelingen av maksimal kroppsmasse. Dette estimerer tettheten ut fra de opprinnelige observasjonene; det jevner ikke ut høydene i et eksisterende histogram:

```python
sns.kdeplot(filteredBirds['MaxBodyMass'])
plt.show()
```

![jevn kroppsmassekurve](../../../../translated_images/no/density2.8e7647257060ff54.webp)

Parameteren **båndbredde** styrer utjevningen. En mindre `bw_adjust` viser mer lokal variasjon; en større verdi gir mer utjevning. Ingen av innstillingene er automatisk mer nøyaktig:

```python
sns.kdeplot(filteredBirds['MaxBodyMass'], bw_adjust=.2)
plt.show()
```

![mindre jevn kroppsmassekurve](../../../../translated_images/no/density3.84ae27da82f31e6b.webp)

✅ Les om parameterne som er tilgjengelige for denne typen diagram, og prøv deg fram!

Sammenlign fordelingene av kroppsmasse etter biologisk orden. Med `common_norm=False`har kurven for hver gruppe et areal på 1, slik at du sammenligner formene snarere enn gruppestørrelsene. Ha en tabell med antall ved siden av diagrammet for å vise hvor mye data hver kurve bygger på:

```python
sns.kdeplot(
   data=filteredBirds.groupby('Order').filter(
       lambda group: len(group) >= 5 and group.MaxBodyMass.nunique() > 1),
   x="MaxBodyMass", hue="Order",
   fill=True, common_norm=False, palette="crest",
   alpha=.5, linewidth=0,
)
```

![kroppsmasse per orden](../../../../translated_images/no/density4.e9d6c033f15c500f.webp)

Du kan også sammenligne to variabler. Et kjerntetthetsestimat ((KDE)) krever et tilstrekkelig antall observasjoner med variasjon. Behold alle artene som punkter, men estimer tetthet bare for grupper med minst fem observasjoner og ikke-singulær kovarians (variasjon i begge retninger). Dette kontrolltiltaket i undervisningen garanterer ikke statistisk pålitelighet.

```python
pairs = filteredBirds.dropna(subset=['MinLength', 'MaxLength'])
kde_birds = pairs.groupby('ConservationStatus').filter(
    lambda group: len(group) >= 5 and
    np.linalg.matrix_rank(group[['MinLength', 'MaxLength']].cov()) == 2)
fig, ax = plt.subplots()
sns.scatterplot(data=pairs, x='MinLength', y='MaxLength', hue='ConservationStatus', ax=ax)
sns.kdeplot(data=kde_birds, x='MinLength', y='MaxLength', hue='ConservationStatus',
            common_norm=False, legend=False, ax=ax)
ax.set(xlabel='Minimum length (cm)', ylabel='Maximum length (cm)')
plt.show()
```

![flere tettheter lagt oppå hverandre](../../../../translated_images/no/multi.56548caa9eae8d0f.webp)

De tre sårbare observasjonene og den ene truede observasjonen vises fortsatt som punkter, ikke som upålitelige tetthetskonturer. Undersøk om et større utvalg ville gitt grunnlag for den tilsynelatende grupperingen før du tolker den.

## 🚀 Utfordring

Finn eksempler på histogrammer brukt innen et annet fagfelt. Hvilken måling vises, hva teller hver binge, og hvordan påvirker bingebredden fortellingen? Et mer komplisert diagram er ikke automatisk mer nyttig.

## [Quiz etter leksjonen](https://ff-quizzes.netlify.app/en/ds/quiz/19)

## Repetisjon og selvstudium

I denne leksjonen brukte du Matplotlib og begynte å arbeide med Seaborn for å lage mer avanserte diagrammer. Undersøk `kdeplot` i Seaborn, en «kontinuerlig sannsynlighetstetthetskurve i én eller flere dimensjoner». Les gjennom [dokumentasjonen](https://seaborn.pydata.org/generated/seaborn.kdeplot.html) for å forstå hvordan det fungerer.

## Oppgave

[Bruk ferdighetene dine](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->