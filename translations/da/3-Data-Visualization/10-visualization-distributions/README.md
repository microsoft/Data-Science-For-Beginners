# Visualisering af fordelinger

|![ Sketchnote af [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/da/10-Visualizing-Distributions.8097fd8abd7221a1.webp)|
|:---:|
| Visualisering af fordelinger – _Sketchnote af [@nitya](https://twitter.com/nitya)_ |

I den foregående lektion undersøgte du mistænkelige vingefangsværdier og sammenlignede fuglekategorier efter længde. Her undersøger du, hvordan målingerne fordeler sig på de angivne arter. En mistænkelig værdi bør undersøges; en afvigende værdi er ikke automatisk en fejl.

## [Quiz før lektionen](https://ff-quizzes.netlify.app/en/ds/quiz/18)

## Udforsk datasættet med fugle

En anden måde at gå i dybden med data på er at se på fordelingen, altså hvordan dataene er organiseret langs en akse. Måske vil du for eksempel gerne lære om den generelle fordeling af fuglenes maksimale vingefang eller maksimale kropsmasse i dette datasæt. 

Lad os finde nogle fakta om dataenes fordelinger i dette datasæt. I filen _notebook.ipynb_ i roden af denne lektionsmappe kan du importere Pandas, Matplotlib og dine data:

```python
import pandas as pd
import matplotlib.pyplot as plt
birds = pd.read_csv('../../data/birds.csv')
birds.head()
```

|      | Name                         | ScientificName         | Category              | Order        | Family   | Genus       | ConservationStatus | MinLength | MaxLength | MinBodyMass | MaxBodyMass | MinWingspan | MaxWingspan |
| ---: | :--------------------------- | :--------------------- | :-------------------- | :----------- | :------- | :---------- | :----------------- | --------: | --------: | ----------: | ----------: | ----------: | ----------: |
|    0 | Black-bellied whistling-duck | Dendrocygna autumnalis | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        47 |        56 |         652 |        1020 |          76 |          94 |
|    1 | Fulvous whistling-duck       | Dendrocygna bicolor    | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        45 |        53 |         712 |        1050 |          85 |          93 |
|    2 | Snow goose                   | Anser caerulescens     | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        79 |        2050 |        4050 |         135 |         165 |
|    3 | Ross's goose                 | Anser rossii           | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |      57.3 |        64 |        1066 |        1567 |         113 |         116 |
|    4 | Greater white-fronted goose  | Anser albifrons        | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        81 |        1930 |        3310 |         130 |         165 |


Generelt kan du hurtigt få et overblik over, hvordan dataene fordeler sig, ved at bruge et punktdiagram, som vi gjorde i den foregående lektion:

```python
birds.plot(kind='scatter',x='MaxLength',y='Order',figsize=(12,8))

plt.title('Max Length per Order')
plt.ylabel('Order')
plt.xlabel('Max Length')

plt.show()
```

![maksimal længde pr. orden](../../../../translated_images/da/scatter-wb.9d98b0ed7f0388af.webp)

Hvert punkt repræsenterer den maksimale længde i centimeter for én art, grupperet efter biologisk orden. Hvis du vil se, hvor mange arter der falder inden for hvert måleinterval, kan du bruge et histogram.

## Arbejde med histogrammer

Et **histogram** inddeler numeriske værdier i intervaller, der kaldes **intervaller**, og tæller derefter observationerne i hvert interval. I modsætning til et søjlediagram med navngivne kategorier følger den vandrette akse her en numerisk skala. Her tegner `kind='hist'` et histogram over den maksimale kropsmasse; hver søjle tæller én art, ikke én enkelt fugl.

```python
birds['MaxBodyMass'].plot(kind='hist', bins=10, figsize=(12,12),
                          xlabel='Maximum body mass (g)', ylabel='Number of species')
plt.show()
```

![fordeling i hele datasættet](../../../../translated_images/da/dist1-wb.0d0cac82e2974fbb.webp)

De fleste af de angivne arter har en maksimal kropsmasse på under 2.000 g. Prøv 30 intervaller i stedet for 10 for at se flere detaljer. Valget af intervaller ændrer visningen, ikke de underliggende observationer:

```python
birds['MaxBodyMass'].plot(kind='hist', bins=30, figsize=(12,12),
                          xlabel='Maximum body mass (g)', ylabel='Number of species')
plt.show()
```

![fordeling i hele datasættet med en større intervallestørrelse](../../../../translated_images/da/dist2-wb.2c0a7a3499b2fbf5.webp)

Hele fordelingen er **højreskæv**: de fleste observationer ligger i den lave ende, med en lang hale mod større masser. Hvis du vil undersøge mindre arter, skal du vælge et udsnit – men beskrive filteret tydeligt, fordi det nye diagram ikke længere repræsenterer alle arter.

Vælg arter, hvis maksimale kropsmasse er større end 1 g og mindre end 60 g, og brug 40 intervaller:

```python
filteredBirds = birds[(birds['MaxBodyMass'] > 1) & (birds['MaxBodyMass'] < 60)]      
filteredBirds['MaxBodyMass'].plot(kind='hist', bins=40, figsize=(12,12),
                                  xlabel='Maximum body mass (g)', ylabel='Number of species')
plt.show()     
```

![filtreret histogram](../../../../translated_images/da/dist3-wb.64b88db7f9780200.webp)

✅ Plot `birds['MaxBodyMass']` i stedet for `filteredBirds['MaxBodyMass']`for at vende tilbage til hele fordelingen. Det er to forskellige handlinger at vælge en kolonne og filtrere rækker.

Histogrammet giver også mulighed for at prøve nogle fine forbedringer af farver og etiketter:

Et **2D-histogram** inddeler to numeriske akser i rektangulære intervaller. Farven på hvert rektangel viser, hvor mange observationer der falder inden for det pågældende par af intervaller. Sammenlign maksimal kropsmasse i gram med maksimal længde i centimeter:

```python
x = filteredBirds['MaxBodyMass']
y = filteredBirds['MaxLength']

fig, ax = plt.subplots(tight_layout=True)
hist = ax.hist2d(x, y)
ax.set(xlabel='Maximum body mass (g)', ylabel='Maximum length (cm)')
fig.colorbar(hist[3], ax=ax, label='Number of species')
```

Farveskalaen viser antallet af arter, ikke styrken af en korrelation. Undersøg, hvor observationerne samler sig, og kontrollér derefter, om en tilsyneladende sammenhæng stadig ses med andre valg af intervaller.

![2D-diagram](../../../../translated_images/da/2D-wb.ae22fdd33936507a.webp)

Histogrammer fungerer som standard godt til numeriske data. Hvad gør du, hvis du vil se fordelinger baseret på tekstdata? 

## Udforsk fordelinger i datasættet baseret på tekstdata 

Dette datasæt indeholder også gode oplysninger om fuglenes kategori, slægt, art og familie samt deres bevaringsstatus. Lad os undersøge oplysningerne om bevaringsstatus. Hvordan fordeler fuglene sig efter deres bevaringsstatus?

> ✅ I datasættet bruges flere forkortelser til at beskrive bevaringsstatus. Forkortelserne stammer fra [IUCN's rødlistekategorier](https://www.iucnredlist.org/), en organisation, der registrerer arternes status.
> 
> - CR: Kritisk truet
> - EN: Truet
> - EX: Uddød
> - LC: Ikke truet
> - NT: Næsten truet
> - VU: Sårbar

Gruppér de numeriske minimumsvingefang efter bevaringsstatus. Brug de samme intervalgrænser for alle grupper, så antallene kan sammenlignes. Her **stable** vi antallene: Den samlede højde viser antallet af alle arter i det pågældende interval. En **overlejring**, tegner derimod gennemsigtige søjler oven på hinanden uden at lægge deres højder sammen. Y-aksen viser antal, ikke vingefang eller masse.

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

![vingefang og bevaringsstatus samlet](../../../../translated_images/da/histogram-conservation-wb.3c40450eb072c14d.webp)

Det filtrerede udsnit indeholder 179 LC-, 10 NT-, 3 VU- og 1 EN-art; EX og CR har ingen observationer. Rå antal afspejler derfor for det meste LC-gruppen og er ikke evidens for, at vingefang forudsiger bevaringsstatus. Sammenlign andele eller brug andre filtre, før du drager en konklusion. Den historiske illustration ovenfor er ældre end versionen med fælles intervaller og stablede søjler; dit aktuelle diagram bør have de etiketter og antal, der er angivet i koden.

## Tæthedsdiagrammer

Et **kernebaseret tæthedsestimat ((KDE))** tegner et glattet estimat af en numerisk fordeling. Den lodrette akse viser sandsynlighedstæthed, ikke antal: Arealet under en normaliseret kurve er 1. Dette har intet at gøre med fuglenes bestandstæthed, som ville kræve optælling af individuelle fugle pr. arealenhed.

Hvis du vil arbejde med tæthedsdiagrammer, skal du sætte dig ind i et nyt plottebibliotek, [Seaborn](https://seaborn.pydata.org/generated/seaborn.kdeplot.html). 

Når du har indlæst Seaborn, kan du prøve et grundlæggende tæthedsdiagram:

```python
import seaborn as sns
import matplotlib.pyplot as plt
sns.kdeplot(filteredBirds['MinWingspan'])
plt.show()
```

![Tæthedsdiagram](../../../../translated_images/da/density1.8801043bd4af2567.webp)

Kurven opsummerer de samme værdier for minimumsvingefang som histogrammet, men dens højde kan ikke sammenlignes direkte med en søjle, der viser antal. Som [Seaborn-dokumentationen](https://seaborn.pydata.org/generated/seaborn.kdeplot.html) forklarer, kan udglatning skjule strukturer eller strække sig ud over gyldige grænser. Usædvanlige observationer er en grund til at undersøge dataene, ikke automatisk til at fjerne dem.

Estimér nu fordelingen af maksimal kropsmasse. Dette estimerer tætheden ud fra de oprindelige observationer; det udglatter ikke højderne i et eksisterende histogram:

```python
sns.kdeplot(filteredBirds['MaxBodyMass'])
plt.show()
```

![glattet kropsmassekurve](../../../../translated_images/da/density2.8e7647257060ff54.webp)

Båndbredden **styrer udglatningen. En mindre** båndbredde `bw_adjust` viser flere lokale variationer; en større værdi udglatter mere. Ingen af indstillingerne er automatisk mere præcis:

```python
sns.kdeplot(filteredBirds['MaxBodyMass'], bw_adjust=.2)
plt.show()
```

![mindre glattet kropsmassekurve](../../../../translated_images/da/density3.84ae27da82f31e6b.webp)

✅ Læs om de tilgængelige parametre for denne type diagram, og eksperimentér!

Sammenlign fordelingerne af kropsmasse efter biologisk orden. Med `common_norm=False`har hver gruppes kurve et areal på 1, så du sammenligner former snarere end gruppestørrelser. Vis en optællingstabel ved siden af diagrammet, så man kan se, hvor mange data der ligger til grund for hver kurve:

```python
sns.kdeplot(
   data=filteredBirds.groupby('Order').filter(
       lambda group: len(group) >= 5 and group.MaxBodyMass.nunique() > 1),
   x="MaxBodyMass", hue="Order",
   fill=True, common_norm=False, palette="crest",
   alpha=.5, linewidth=0,
)
```

![kropsmasse pr. orden](../../../../translated_images/da/density4.e9d6c033f15c500f.webp)

Du kan også sammenligne to variabler. Et kernebaseret tæthedsestimat ((KDE)) kræver tilstrækkeligt mange observationer med variation. Vis alle arter som punkter, men estimér kun tætheden for grupper med mindst fem observationer og ikke-singulær kovarians (og variation i begge retninger). Denne sikkerhedsforanstaltning i undervisningen garanterer ikke statistisk pålidelighed.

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

![flere overlejrede tæthedsdiagrammer](../../../../translated_images/da/multi.56548caa9eae8d0f.webp)

De tre sårbare observationer og den ene truede observation vises stadig som punkter, ikke som upålidelige tæthedskonturer. Undersøg, om et større udsnit vil kunne understøtte den tilsyneladende gruppering, før du fortolker den.

## 🚀 Udfordring

Find eksempler på histogrammer, der bruges inden for et andet fagområde. Hvilken måling vises, hvad tæller hvert interval, og hvordan påvirker intervalbredden fortællingen? Et mere komplekst diagram er ikke automatisk mere nyttigt.

## [Quiz efter lektionen](https://ff-quizzes.netlify.app/en/ds/quiz/19)

## Opsummering og selvstudium

I denne lektion brugte du Matplotlib og begyndte at arbejde med Seaborn for at lave mere avancerede diagrammer. Undersøg `kdeplot` i Seaborn, en »kontinuerlig sandsynlighedstæthedskurve i én eller flere dimensioner«. Læs [dokumentationen](https://seaborn.pydata.org/generated/seaborn.kdeplot.html) for at forstå, hvordan det fungerer.

## Opgave

[Brug dine færdigheder](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->