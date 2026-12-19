# Vizualizarea distribuțiilor

|![ Schiță realizată de [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/ro/10-Visualizing-Distributions.8097fd8abd7221a1.webp)|
|:---:|
| Vizualizarea distribuțiilor - _Schiță realizată de [@nitya](https://twitter.com/nitya)_ |

În lecția anterioară, ai investigat valori suspecte ale anvergurii aripilor și ai comparat categoriile de păsări după lungime. Aici vei explora modul în care sunt distribuite măsurătorile pentru speciile enumerate. O valoare suspectă merită investigată; o valoare extremă nu este automat o eroare.

## [Chestionar înainte de lecție](https://ff-quizzes.netlify.app/en/ds/quiz/18)

## Explorează setul de date despre păsări

O altă modalitate de a aprofunda analiza datelor este să le examinezi distribuția sau modul în care sunt organizate de-a lungul unei axe. De exemplu, poate vrei să afli distribuția generală, pentru acest set de date, a anvergurii maxime a aripilor sau a masei corporale maxime a păsărilor din Minnesota. 

Să descoperim câteva lucruri despre distribuțiile datelor din acest set de date. În fișierul _notebook.ipynb_ din rădăcina acestui dosar al lecției, importă Pandas, Matplotlib și datele tale:

```python
import pandas as pd
import matplotlib.pyplot as plt
birds = pd.read_csv('../../data/birds.csv')
birds.head()
```

|      | Nume                         | Nume științific         | Categorie              | Ordin        | Familie   | Gen       | Stare de conservare | Lungime minimă | Lungime maximă | Masă corporală minimă | Masă corporală maximă | Anvergura minimă a aripilor | Anvergura maximă a aripilor |
| ---: | :--------------------------- | :--------------------- | :-------------------- | :----------- | :------- | :---------- | :----------------- | --------: | --------: | ----------: | ----------: | ----------: | ----------: |
|    0 | Rață fluierătoare cu burta neagră | Dendrocygna autumnalis | Rațe/Gâște/Păsări de apă | Anseriformes | Anatidae | Dendrocygna | LC                 |        47 |        56 |         652 |        1020 |          76 |          94 |
|    1 | Rață fluierătoare cu fața albă       | Dendrocygna bicolor    | Rațe/Gâște/Păsări de apă | Anseriformes | Anatidae | Dendrocygna | LC                 |        45 |        53 |         712 |        1050 |          85 |          93 |
|    2 | Gâscă de zăpadă                   | Anser caerulescens     | Rațe/Gâște/Păsări de apă | Anseriformes | Anatidae | Anser       | LC                 |        64 |        79 |        2050 |        4050 |         135 |         165 |
|    3 | Gâscă de Ross                 | Anser rossii           | Rațe/Gâște/Păsări de apă | Anseriformes | Anatidae | Anser       | LC                 |      57.3 |        64 |        1066 |        1567 |         113 |         116 |
|    4 | Gâscă cu frunte albă  | Anser albifrons        | Rațe/Gâște/Păsări de apă | Anseriformes | Anatidae | Anser       | LC                 |        64 |        81 |        1930 |        3310 |         130 |         165 |


În general, poți vedea rapid cum sunt distribuite datele folosind o diagramă de dispersie, așa cum am făcut în lecția anterioară:

```python
birds.plot(kind='scatter',x='MaxLength',y='Order',figsize=(12,8))

plt.title('Max Length per Order')
plt.ylabel('Order')
plt.xlabel('Max Length')

plt.show()
```

![lungimea maximă în funcție de ordin](../../../../translated_images/ro/scatter-wb.9d98b0ed7f0388af.webp)

Fiecare punct reprezintă lungimea maximă, în centimetri, a unei specii, grupată după ordinul biologic. Pentru a vedea câte specii se încadrează în fiecare interval al unei măsurători, folosește o histogramă.

## Lucrul cu histogramele

O **histogramă** împarte valorile numerice în intervale numite **intervale**, apoi numără observațiile din fiecare interval. Spre deosebire de o diagramă cu bare pentru categorii denumite, axa orizontală urmează o scară numerică. Aici, `kind='hist'` desenează o histogramă a masei corporale maxime; fiecare rând numără o specie, nu o pasăre individuală.

```python
birds['MaxBodyMass'].plot(kind='hist', bins=10, figsize=(12,12),
                          xlabel='Maximum body mass (g)', ylabel='Number of species')
plt.show()
```

![distribuția întregului set de date](../../../../translated_images/ro/dist1-wb.0d0cac82e2974fbb.webp)

Majoritatea speciilor enumerate au o masă corporală maximă sub 2.000 g. Încearcă 30 de intervale în loc de 10 pentru a vedea mai multe detalii. Alegerea intervalelor schimbă afișarea, nu observațiile subiacente:

```python
birds['MaxBodyMass'].plot(kind='hist', bins=30, figsize=(12,12),
                          xlabel='Maximum body mass (g)', ylabel='Number of species')
plt.show()
```

![distribuția întregului set de date cu un parametru pentru intervale mai mari](../../../../translated_images/ro/dist2-wb.2c0a7a3499b2fbf5.webp)

Distribuția completă este **asimetrica spre dreapta**: majoritatea observațiilor se află la capătul inferior, cu o coadă lungă spre mase mai mari. Pentru a studia speciile mai mici, selectează un subgrup — dar descrie clar filtrul, deoarece noua diagramă nu mai reprezintă toate speciile.

Selectează speciile a căror masă corporală maximă este mai mare de 1 g și mai mică de 60 g și folosește 40 de intervale:

```python
filteredBirds = birds[(birds['MaxBodyMass'] > 1) & (birds['MaxBodyMass'] < 60)]      
filteredBirds['MaxBodyMass'].plot(kind='hist', bins=40, figsize=(12,12),
                                  xlabel='Maximum body mass (g)', ylabel='Number of species')
plt.show()     
```

![histogramă filtrată](../../../../translated_images/ro/dist3-wb.64b88db7f9780200.webp)

✅ Pentru a reveni la distribuția completă, reprezintă grafic `birds['MaxBodyMass']` în loc de `filteredBirds['MaxBodyMass']`. Selectarea unei coloane și filtrarea rândurilor sunt operații diferite.

Poți încerca și câteva îmbunătățiri plăcute ale culorilor și etichetelor histogramei:

O **histogramă 2D** împarte două axe numerice în intervale dreptunghiulare. Culoarea fiecărui dreptunghi arată câte observații se încadrează în acea pereche de intervale. Compară masa corporală maximă în grame cu lungimea maximă în centimetri:

```python
x = filteredBirds['MaxBodyMass']
y = filteredBirds['MaxLength']

fig, ax = plt.subplots(tight_layout=True)
hist = ax.hist2d(x, y)
ax.set(xlabel='Maximum body mass (g)', ylabel='Maximum length (cm)')
fig.colorbar(hist[3], ax=ax, label='Number of species')
```

Bara de culori indică numărul de specii, nu intensitatea unei corelații. Observă unde se grupează valorile, apoi verifică dacă o relație aparentă persistă când alegi alte intervale.

![diagramă 2D](../../../../translated_images/ro/2D-wb.ae22fdd33936507a.webp)

Histogramele funcționează bine în mod implicit pentru date numerice. Dar dacă trebuie să vezi distribuții în funcție de date textuale? 

## Explorează distribuțiile din setul de date folosind date textuale 

Acest set de date include și informații utile despre categoria păsării, genul, specia și familia acesteia, precum și despre starea sa de conservare. Să aprofundăm aceste informații despre conservare. Care este distribuția păsărilor în funcție de starea lor de conservare?

> ✅ În setul de date sunt folosite mai multe acronime pentru a descrie starea de conservare. Aceste acronime provin din [categoriile Listei roșii a IUCN](https://www.iucnredlist.org/), o organizație care cataloghează starea speciilor.
> 
> - CR: În pericol critic
> - EN: În pericol
> - EX: Disparută
> - LC: Preocupare minimă
> - NT: Aproape amenințată
> - VU: Vulnerabilă

Grupează valorile numerice ale anvergurii minime a aripilor după starea de conservare. Folosește aceleași limite ale intervalelor pentru fiecare grup, astfel încât numărătorile să poată fi comparate. Aici **suprapunem** numărătorile: înălțimea totală reprezintă numărul tuturor speciilor din acel interval. În schimb, o diagramă **suprapusă**, desenează bare transparente unele peste altele, fără să le adune înălțimile. Axa y reprezintă o numărătoare, nu anvergura aripilor sau masa.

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

![compararea anvergurii aripilor și a stării de conservare](../../../../translated_images/ro/histogram-conservation-wb.3c40450eb072c14d.webp)

Eșantionul filtrat conține 179 de specii LC, 10 NT, 3 VU și 1 EN; categoriile EX și CR nu au observații. Prin urmare, numărătorile brute reflectă în principal grupul LC și nu constituie dovezi că anvergura aripilor prezice starea de conservare. Compară proporțiile sau aplică alte filtre înainte de a formula o concluzie. Ilustrația istorică de mai sus este anterioară versiunii cu intervale comune și bare suprapuse; diagrama actuală ar trebui să aibă etichetele și numărătorile specificate în cod.

## Diagrame de densitate

O **estimare a densității prin nucleu (KDE)** desenează o estimare netedă a unei distribuții numerice. Axa verticală reprezintă densitatea de probabilitate, nu o numărătoare: aria de sub o curbă normalizată este 1. Acest lucru nu are legătură cu densitatea populației de păsări, care ar necesita numărarea păsărilor individuale pe unitatea de suprafață.

Pentru a lucra cu diagrame de densitate, familiarizează-te cu o nouă bibliotecă de reprezentare grafică, [Seaborn](https://seaborn.pydata.org/generated/seaborn.kdeplot.html). 

După ce încarci Seaborn, încearcă o diagramă de densitate simplă:

```python
import seaborn as sns
import matplotlib.pyplot as plt
sns.kdeplot(filteredBirds['MinWingspan'])
plt.show()
```

![Diagramă de densitate](../../../../translated_images/ro/density1.8801043bd4af2567.webp)

Curba rezumă aceleași valori ale anvergurii minime a aripilor ca histograma, dar înălțimea sa nu este direct comparabilă cu înălțimea unei bare corespunzătoare unei numărători. După cum explică [documentația Seaborn](https://seaborn.pydata.org/generated/seaborn.kdeplot.html) , netezirea poate ascunde structura sau se poate extinde dincolo de limitele valide. Observațiile neobișnuite sunt un motiv pentru a investiga datele, nu pentru a le elimina automat.

Acum estimează distribuția masei corporale maxime. Aceasta estimează densitatea pornind de la observațiile originale; nu netezește înălțimile unei histograme existente:

```python
sns.kdeplot(filteredBirds['MaxBodyMass'])
plt.show()
```

![curbă netezită a masei corporale](../../../../translated_images/ro/density2.8e7647257060ff54.webp)

Parametrul **lățime de bandă** controlează netezirea. O valoare mai mică `bw_adjust` dezvăluie mai multe variații locale; o valoare mai mare netezește mai mult. Niciuna dintre setări nu este automat mai exactă:

```python
sns.kdeplot(filteredBirds['MaxBodyMass'], bw_adjust=.2)
plt.show()
```

![curbă mai puțin netezită a masei corporale](../../../../translated_images/ro/density3.84ae27da82f31e6b.webp)

✅ Citește despre parametrii disponibili pentru acest tip de diagramă și experimentează!

Compară distribuțiile masei corporale în funcție de ordinul biologic. Cu `common_norm=False`, curba fiecărui grup are aria 1, așa că compari formele, nu dimensiunile grupurilor. Păstrează alături de diagramă un tabel al numărătorilor, pentru a arăta câte date susțin fiecare curbă:

```python
sns.kdeplot(
   data=filteredBirds.groupby('Order').filter(
       lambda group: len(group) >= 5 and group.MaxBodyMass.nunique() > 1),
   x="MaxBodyMass", hue="Order",
   fill=True, common_norm=False, palette="crest",
   alpha=.5, linewidth=0,
)
```

![masa corporală în funcție de ordin](../../../../translated_images/ro/density4.e9d6c033f15c500f.webp)

Poți compara și două variabile. O estimare a densității prin nucleu (KDE) necesită un număr suficient de observații variate. Păstrează toate speciile ca puncte, dar estimează densitatea numai pentru grupurile cu cel puțin cinci observații și cu o covarianță nesingulară (variație în ambele direcții). Această condiție de siguranță didactică nu garantează fiabilitatea statistică.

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

![densități multiple, suprapuse](../../../../translated_images/ro/multi.56548caa9eae8d0f.webp)

Cele trei observații din categoria Vulnerabilă și singura observație din categoria În pericol rămân vizibile ca puncte, nu ca contururi de densitate nesigure. Cercetează dacă un eșantion mai mare ar susține gruparea aparentă înainte de a o interpreta.

## 🚀 Provocare

Găsește exemple de histograme folosite într-un alt domeniu. Ce măsurătoare este reprezentată, ce numără fiecare interval și cum influențează lățimea intervalului interpretarea? O diagramă mai complexă nu este automat mai utilă.

## [Chestionar după lecție](https://ff-quizzes.netlify.app/en/ds/quiz/19)

## Recapitulare și studiu individual

În această lecție, ai folosit Matplotlib și ai început să lucrezi cu Seaborn pentru a crea diagrame mai sofisticate. Documentează-te despre `kdeplot` din Seaborn, o „curbă continuă a densității probabilității în una sau mai multe dimensiuni”. Citește [documentația](https://seaborn.pydata.org/generated/seaborn.kdeplot.html) pentru a înțelege cum funcționează.

## Temă

[Aplică-ți competențele](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->