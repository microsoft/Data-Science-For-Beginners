# Visualisering af mængder

|![ Sketchnote af [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/da/09-Visualizing-Quantities.5c846edd805a5238.webp)|
|:---:|
| Visualisering af mængder – _Sketchnote af [@nitya](https://twitter.com/nitya)_ |

I denne lektion bruger du Python til at sammenligne målinger og tælle kategorier i et datasæt med fuglearter fra Minnesota. Hver af de 443 rækker beskriver en art, ikke en enkelt fugl eller en populationsundersøgelse. Du undersøger også mistænkelige målinger i stedet for at antage, at et klargjort datasæt er fejlfrit.

## [Quiz før lektionen](https://ff-quizzes.netlify.app/en/ds/quiz/16)

## Observer vingefang med Matplotlib

Et fremragende bibliotek til at lave både enkle og avancerede diagrammer og grafer af forskellige slags er [Matplotlib](https://matplotlib.org/stable/index.html). Generelt omfatter processen med at tegne data ved hjælp af disse biblioteker at finde de dele af din dataframe, du vil fokusere på, udføre de nødvendige transformationer af dataene, tildele værdier til x- og y-akserne, beslutte, hvilken type diagram der skal vises, og derefter vise diagrammet. Matplotlib tilbyder en lang række visualiseringer, men i denne lektion fokuserer vi på dem, der egner sig bedst til at visualisere mængder: linjediagrammer, spredningsdiagrammer og søjlediagrammer.

> ✅ Vælg det diagram, der passer bedst til dine datas struktur og den historie, du vil fortælle. 
>
> - Til analyse af tendenser over tid: linje
> - Til sammenligning af kategoriværdier: søjle eller kolonne
> - Til at vise, hvordan dele forholder sig til helheden: cirkel
> - Til at vise en numerisk fordeling: histogram eller boksplot
> - Til at vise sammenhænge mellem to målinger: spredningsdiagram

Hvis du har et datasæt og vil finde ud af, hvor meget af en bestemt genstand der indgår, er en af de første opgaver at undersøge værdierne. 

✅ Der findes rigtig gode »huskeoversigter« til Matplotlib [her](https://matplotlib.org/cheatsheets/cheatsheets.pdf).

## Lav et linjediagram over fuglenes vingefang

Åbn `notebook.ipynb` filen i roden af denne lektionsmappe, og tilføj en celle.

> Bemærk: dataene er gemt i roden af dette repo i `/data` mappen.

```python
import pandas as pd
import matplotlib.pyplot as plt
birds = pd.read_csv('../../data/birds.csv')
birds.head()
```

Disse data er en blanding af tekst og tal:


|      | Name                         | ScientificName         | Category              | Order        | Family   | Genus       | ConservationStatus | MinLength | MaxLength | MinBodyMass | MaxBodyMass | MinWingspan | MaxWingspan |
| ---: | :--------------------------- | :--------------------- | :-------------------- | :----------- | :------- | :---------- | :----------------- | --------: | --------: | ----------: | ----------: | ----------: | ----------: |
|    0 | Black-bellied whistling-duck | Dendrocygna autumnalis | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        47 |        56 |         652 |        1020 |          76 |          94 |
|    1 | Fulvous whistling-duck       | Dendrocygna bicolor    | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        45 |        53 |         712 |        1050 |          85 |          93 |
|    2 | Snow goose                   | Anser caerulescens     | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        79 |        2050 |        4050 |         135 |         165 |
|    3 | Ross's goose                 | Anser rossii           | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |      57.3 |        64 |        1066 |        1567 |         113 |         116 |
|    4 | Greater white-fronted goose  | Anser albifrons        | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        81 |        1930 |        3310 |         130 |         165 |

Lad os tegne værdierne for det maksimale vingefang. Denne første linje forbinder rækkerne i datasættets rækkefølge, ikke efter tid: forbindelsesstykkerne er blot en demonstration af diagramtegning, ikke tegn på en tendens. Længder og vingefang angives i centimeter (cm), og kropsmasse i gram (g), og mistænkelige værdier undersøges nedenfor.

```python
wingspan = birds['MaxWingspan'] 
wingspan.plot()
```

![Maksimalt vingefang](../../../../translated_images/da/max-wingspan-02.e79fd847b2640b89.webp)

Hvad bemærker du med det samme? Der ser ud til at være mindst én afvigende værdi – det er godt nok et stort vingefang! Et vingefang på 2300 centimeter svarer til 23 meter – strejfer der pterodaktyler rundt i Minnesota? Lad os undersøge det.

Du kunne sortere målingerne i Excel for at finde disse usædvanlige værdier. Fortsæt her med at undersøge dem direkte i diagrammet; ret dem ikke uden at kontrollere kilden og enhederne.

Tilføj etiketter på x-aksen for at vise, hvilke fugle der er tale om:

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

![vingefang med etiketter](../../../../translated_images/da/max-wingspan-labels-02.aa90e826ca49a9d1.webp)

Selv med etiketterne roteret 45 grader er der for mange til, at de kan læses. Lad os prøve en anden fremgangsmåde: mærk kun de afvigende værdier, og placér etiketterne i diagrammet. Du kan bruge et spredningsdiagram for at få bedre plads til etiketterne:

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

Hvad foregår der her? Du brugte `tick_params` til at skjule etiketterne nederst og oprettede derefter en løkke over dit fugledatasæt. Da du tegnede diagrammet med små, runde, blå prikker ved hjælp af `bo`, kontrollerede du, om en fugl havde et maksimalt vingefang over 500, og viste dens etiket ved siden af prikken, hvis den havde. Du forskød etiketterne en smule på y-aksen (`y * (1 - 0.05)`) og brugte fuglens navn som etiket.

Hvad fandt du ud af?

![afvigende værdier](../../../../translated_images/da/labeled-wingspan-02.6110e2d2401cd523.webp)

## Filtrér dine data

Havørnen og præriefalken har usædvanligt store registrerede vingefang. En **afvigende værdi** er en værdi, der ligger langt fra de fleste andre værdier; den kan skyldes en uoverensstemmelse i enhederne, en registreringsfejl eller en ægte observation. Diagrammet alene kan ikke fortælle os hvilken. Tegn et diagram, hvor disse to arter midlertidigt udelades, så du kan sammenligne:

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

Dette diagram udelader midlertidigt to mistænkelige vingefang; det ændrer ikke `birds`. Kontrollér enhederne i forhold til kilden, før du retter målinger. Behold alle fuglene, når du tæller og sammenligner længder, som ikke afhænger af disse vingefang.

![spredningsdiagram over vingefang](../../../../translated_images/da/scatterplot-wingspan-02.1c33790094ce36a7.webp)

Nu hvor de resterende vingefang er lettere at sammenligne, kan du gå tilbage til det fuldstændige datasæt for at besvare andre spørgsmål.

Selvom linje- og spredningsdiagrammer kan vise oplysninger om dataværdier og deres fordelinger, vil vi se på de mængder, der ligger i dette datasæt. Du kan lave visualiseringer for at besvare følgende spørgsmål om mængder:

> - Hvor mange registrerede arter hører til hver fuglekategori?
> - Hvor mange registrerede arter har hver registrerede bevaringsstatus?
> - Hvor mange registrerede arter hører til hver slægt eller orden (biologiske klassifikationsgrupper)?

## Udforsk søjlediagrammer

Søjlediagrammer er praktiske, når du vil vise grupperinger af data. Lad os undersøge de fuglekategorier, der findes i dette datasæt, for at se, hvilken der er mest almindelig målt på antal.

Opret et grundlæggende søjlediagram i notebookfilen.

✅ Brug alle 443 artsregistreringer til at tælle kategorier. Et mistænkeligt vingefang gør ikke en arts kategori ugyldig.

Vælg en mængde med én tydelig enhed. Tæl arterne i hver kategori i stedet for at stable længder og masser, som ikke giver mening at lægge sammen:

```python
category_count = birds['Category'].value_counts()
category_count.plot.bar(title='Birds of Minnesota', ylabel='Number of species')

```

Mange kategorinavne fylder på den vandrette akse. Vend søjlerne vandret, så etiketterne bliver lettere at læse, uden at ændre optællingerne.

✅ Bemærk, at du bruger Pandas til at håndtere dataene og derefter lader Matplotlib tegne diagrammet.

Da der er mange kategorier, skal du placere deres etiketter på den lodrette akse og bruge vandrette søjler:

```python
category_count = birds['Category'].value_counts()
plt.rcParams['figure.figsize'] = [6, 12]
category_count.plot.barh(xlabel='Number of species', ylabel='Category')
```

![kategori og længde](../../../../translated_images/da/category-counts-02.0b9a0a4de42275ae.webp)

Kategorien Ducks/Geese/Waterfowl har flest registrerede arter: 45. Det betyder ikke, at den omfatter flest enkeltfugle i Minnesota; datasættet måler ikke bestandens størrelse. Medtag kategoritællingerne i en tabel ved siden af diagrammet, så læserne kan finde de nøjagtige værdier uden at være afhængige af billedet.

✅ Prøv at foretage andre optællinger i dette datasæt. Er der noget, der overrasker dig?

## Sammenligning af data

Du kan prøve forskellige sammenligninger af grupperede data ved at oprette nye akser. Prøv at sammenligne en fugls MaxLength ud fra dens kategori:

```python
lengths = birds.groupby('Category').agg(MinLength=('MinLength', 'min'),
                                       MaxLength=('MaxLength', 'max'))
plt.barh(y=lengths.index, width=lengths['MaxLength'])
plt.xlabel('Maximum length (cm)')
plt.rcParams['figure.figsize'] = [6, 12]
plt.show()
```

![sammenligning af data](../../../../translated_images/da/category-length-02.7304bf519375c980.webp)

Sammenlign værdierne med dine forventninger til disse fugle, men kontrollér tabellen, før du accepterer resultatet. Et diagram, der ser plausibelt ud, er ikke bevis for, at de underliggende målinger er korrekte.

Du kan lave mere interessante søjlediagrammer ved at lægge data oven på hinanden. Lad os lægge minimums- og maksimumslængden for en given fuglekategori oven på hinanden:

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

Hver kategori har én søjle for dens største maksimum og en anden for dens mindste minimum. Disse yderpunkter kan stamme fra forskellige arter, så forskellen viser ikke vækstintervallet for en enkelt fugl. Historiske billeder viser tidligere versioner; brug den eksplicitte aggregering og signaturforklaring i den aktuelle kode.

![overlejrede værdier](../../../../translated_images/da/superimposed-02.f03058536baeb2ed.webp)

## 🚀 Udfordring

Dette fugledatasæt indeholder et væld af oplysninger om forskellige fugletyper i et bestemt økosystem. Søg på internettet for at finde andre fuglerelaterede datasæt. Øv dig i at lave diagrammer og grafer over disse fugle, så du kan opdage ting, du ikke vidste.

## [Quiz efter lektionen](https://ff-quizzes.netlify.app/en/ds/quiz/17)

## Gennemgang og selvstudium

I denne første lektion har du fået nogle oplysninger om, hvordan du bruger Matplotlib til at visualisere mængder. Undersøg andre måder at arbejde med datasæt til visualisering på. [Plotly](https://github.com/plotly/plotly.py) er et bibliotek, som vi ikke gennemgår i disse lektioner, så undersøg, hvad det kan tilbyde.

## Opgave

[Linjer, spredningsdiagrammer og søjler](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->