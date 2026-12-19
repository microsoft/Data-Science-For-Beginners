# Kiekių vizualizavimas

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/lt/09-Visualizing-Quantities.5c846edd805a5238.webp)|
|:---:|
| Kiekių vizualizavimas – _Sketchnote autorė [@nitya](https://twitter.com/nitya)_ |

Šioje pamokoje naudosite Python, kad palygintumėte matavimus ir suskaičiuotumėte kategorijas Minesotos paukščių rūšių duomenų rinkinyje. Kiekvienoje iš 443 eilučių aprašoma rūšis, o ne atskiras paukštis ar populiacijos tyrimas. Taip pat nagrinėsite įtartinus matavimus, užuot darę prielaidą, kad paruoštame duomenų rinkinyje nėra klaidų.

## [Testas prieš paskaitą](https://ff-quizzes.netlify.app/en/ds/quiz/16)

## Sparnų ilgio stebėjimas naudojant Matplotlib

Puiki biblioteka, skirta kurti ir paprastus, ir sudėtingus įvairių tipų grafikus bei diagramas, yra [Matplotlib](https://matplotlib.org/stable/index.html). Paprastai tariant, duomenų vizualizavimo naudojant šias bibliotekas procesas apima duomenų kadro dalių, kurias norite nagrinėti, pasirinkimą, reikalingų duomenų transformacijų atlikimą, x ir y ašių reikšmių priskyrimą, grafiko tipo pasirinkimą ir jo atvaizdavimą. Matplotlib siūlo daugybę vizualizacijų, tačiau šioje pamokoje aptarsime tas, kurios geriausiai tinka kiekiams vizualizuoti: linijines, sklaidos ir stulpelines diagramas.

> ✅ Pasirinkite diagramą, kuri geriausiai atitinka jūsų duomenų struktūrą ir norimą perteikti mintį. 
>
> - Tendencijoms laikui bėgant analizuoti: linijinė diagrama
> - Kategorijų reikšmėms palyginti: juostinė arba stulpelinė diagrama
> - Dalių ir visumos santykiui parodyti: skritulinė diagrama
> - Skaitinių duomenų pasiskirstymui parodyti: histograma arba dėžutės diagrama
> - Dviejų matavimų tarpusavio ryšiui parodyti: sklaidos diagrama

Jei turite duomenų rinkinį ir norite sužinoti, kiek jame yra tam tikro elemento, viena pirmųjų užduočių bus peržiūrėti jo reikšmes. 

✅ Yra labai gerų Matplotlib „špargalkių“ [čia](https://matplotlib.org/cheatsheets/cheatsheets.pdf).

## Sukurkite linijinę diagramą, vaizduojančią paukščių sparnų ilgio reikšmes

Atidarykite `notebook.ipynb` failą, esantį šios pamokos aplanko šakniniame kataloge, ir pridėkite langelį.

> Pastaba: duomenys saugomi šios saugyklos šakniniame kataloge, aplanke `/data` .

```python
import pandas as pd
import matplotlib.pyplot as plt
birds = pd.read_csv('../../data/birds.csv')
birds.head()
```

Šiuos duomenis sudaro tekstas ir skaičiai:


|      | Name                         | ScientificName         | Category              | Order        | Family   | Genus       | ConservationStatus | MinLength | MaxLength | MinBodyMass | MaxBodyMass | MinWingspan | MaxWingspan |
| ---: | :--------------------------- | :--------------------- | :-------------------- | :----------- | :------- | :---------- | :----------------- | --------: | --------: | ----------: | ----------: | ----------: | ----------: |
|    0 | Black-bellied whistling-duck | Dendrocygna autumnalis | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        47 |        56 |         652 |        1020 |          76 |          94 |
|    1 | Fulvous whistling-duck       | Dendrocygna bicolor    | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        45 |        53 |         712 |        1050 |          85 |          93 |
|    2 | Snow goose                   | Anser caerulescens     | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        79 |        2050 |        4050 |         135 |         165 |
|    3 | Ross's goose                 | Anser rossii           | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |      57.3 |        64 |        1066 |        1567 |         113 |         116 |
|    4 | Greater white-fronted goose  | Anser albifrons        | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        81 |        1930 |        3310 |         130 |         165 |

Pavaizduokime didžiausias sparnų ilgio reikšmes. Ši pirmoji linija jungia eilutes tokia tvarka, kokia jos pateiktos duomenų rinkinyje, o ne pagal laiką: jungiamieji segmentai tėra grafiko demonstracija, o ne tendencijos įrodymas. Ilgius ir sparnų ilgius laikome centimetrais (cm), o kūno masę – gramais (g); įtartinas reikšmes panagrinėsime toliau.

```python
wingspan = birds['MaxWingspan'] 
wingspan.plot()
```

![Didžiausias sparnų ilgis](../../../../translated_images/lt/max-wingspan-02.e79fd847b2640b89.webp)

Ką pastebite iš karto? Atrodo, kad yra bent viena išskirtinė reikšmė – toks sparnų ilgis tikrai įspūdingas! 2300 centimetrų sparnų ilgis lygus 23 metrams – gal Minesotoje klaidžioja pterodaktiliai? Panagrinėkime.

Šias neįprastas reikšmes galite rasti surikiavę matavimus programoje „Excel“. Čia nagrinėkite jas tiesiogiai diagramoje; netaisykite duomenų nepatikrinę šaltinio ir matavimo vienetų.

Pridėkite x ašies žymas, kad būtų aišku, kokie paukščiai pavaizduoti:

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

![sparnų ilgis su žymomis](../../../../translated_images/lt/max-wingspan-labels-02.aa90e826ca49a9d1.webp)

Net pasukus žymas 45 laipsnių kampu jų per daug, kad būtų galima perskaityti. Pabandykime kitą būdą: pažymėkime tik išskirtines reikšmes ir įrašykime žymas pačioje diagramoje. Kad atsirastų daugiau vietos žymoms, galite naudoti sklaidos diagramą:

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

Kas čia vyksta? Panaudojote `tick_params` apatinėms žymoms paslėpti, o tada sukūrėte ciklą, apdorojantį paukščių duomenų rinkinį. Diagramą pavaizdavote mažais mėlynais taškais naudodami `bo`, patikrinote, ar kurio nors paukščio didžiausias sparnų ilgis viršija 500, ir, jei taip, šalia taško parodėte jo žymą. Žymas šiek tiek paslinkote y ašies kryptimi (`y * (1 - 0.05)`) ir kaip žymą panaudojote paukščio pavadinimą.

Ką sužinojote?

![išskirtinės reikšmės](../../../../translated_images/lt/labeled-wingspan-02.6110e2d2401cd523.webp)

## Filtruokite duomenis

Plikasis erelis ir prerinis sakalas turi neįprastai didelius užregistruotus sparnų ilgius. Išskirtinė **reikšmė** gerokai skiriasi nuo daugumos kitų reikšmių; ji gali rodyti nesutampančius matavimo vienetus, registravimo klaidą arba tikrą stebėjimą. Vien diagrama neleidžia nustatyti, kuris variantas teisingas. Palyginimui nubraižykite grafiką laikinai praleisdami šias dvi rūšis:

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

Šioje diagramoje laikinai neįtraukti du įtartini sparnų ilgio matavimai; tai nepakeičia `birds`. Prieš taisydami matavimus, patikrinkite vienetus šaltinyje. Skaičiuodami ir nagrinėdami ilgius palikite visus paukščius, nes šie duomenys nuo sparnų ilgio nepriklauso.

![sparnų ilgio sklaidos diagrama](../../../../translated_images/lt/scatterplot-wingspan-02.1c33790094ce36a7.webp)

Dabar, kai likusius sparnų ilgius lengviau palyginti, grįžkime prie viso duomenų rinkinio ir panagrinėkime kitus klausimus.

Nors linijinėmis ir sklaidos diagramomis galima pateikti informaciją apie duomenų reikšmes bei jų pasiskirstymą, norime panagrinėti šiame duomenų rinkinyje esančius kiekius. Galite kurti vizualizacijas, kurios atsakytų į šiuos kiekybinius klausimus:

> - Kiek į sąrašą įtrauktų rūšių priklauso kiekvienai paukščių kategorijai?
> - Kiek į sąrašą įtrauktų rūšių turi kiekvieną užregistruotą apsaugos būklę?
> - Kiek į sąrašą įtrauktų rūšių priklauso kiekvienai genčiai arba būriui (biologinės klasifikacijos grupės)?

## Išnagrinėkite juostines diagramas

Juostinės diagramos patogios, kai reikia parodyti duomenų grupes. Panagrinėkime šiame duomenų rinkinyje esančias paukščių kategorijas ir sužinokime, kuri iš jų pagal rūšių skaičių dažniausia.

Užrašinės faile sukurkite paprastą juostinę diagramą.

✅ Skaičiuodami kategorijas naudokite visus 443 rūšių įrašus. Įtartinas sparnų ilgio matavimas nepaneigia rūšies kategorijos.

Pasirinkite aiškų matavimo vienetą turintį dydį. Suskaičiuokite kiekvienos kategorijos rūšis, o ne sudėkite ilgius ir mases, kurių prasmingai sudėti negalima:

```python
category_count = birds['Category'].value_counts()
category_count.plot.bar(title='Birds of Minnesota', ylabel='Number of species')

```

Daugybė kategorijų pavadinimų užgriozdina horizontaliąją ašį. Pasukite juostas horizontaliai, kad žymas būtų lengviau perskaityti, nekeisdami skaičių.

✅ Atkreipkite dėmesį: duomenims tvarkyti naudojate Pandas, o diagramoms kurti – Matplotlib.

Kadangi kategorijų daug, pateikite jų žymas vertikaliojoje ašyje ir naudokite horizontalias juostas:

```python
category_count = birds['Category'].value_counts()
plt.rcParams['figure.figsize'] = [6, 12]
category_count.plot.barh(xlabel='Number of species', ylabel='Category')
```

![kategorija ir ilgis](../../../../translated_images/lt/category-counts-02.0b9a0a4de42275ae.webp)

Ančių/žąsų/ir vandens paukščių kategorijoje yra daugiausia į sąrašą įtrauktų rūšių: 45. Tai nereiškia, kad Minesotoje šioje kategorijoje yra daugiausia atskirų paukščių; duomenų rinkinyje jų gausa nematuojama. Pateikite kategorijų skaičius lentelėje šalia diagramos, kad skaitytojai galėtų sužinoti tikslias reikšmes ir nepasikliauti vien paveikslu.

✅ Išbandykite ir kitus šio duomenų rinkinio skaičiavimus. Ar kas nors nustebino?

## Duomenų palyginimas

Galite išbandyti įvairius grupuotų duomenų palyginimus sukurdami naujas ašis. Palyginkite paukščių didžiausią ilgį pagal kategoriją:

```python
lengths = birds.groupby('Category').agg(MinLength=('MinLength', 'min'),
                                       MaxLength=('MaxLength', 'max'))
plt.barh(y=lengths.index, width=lengths['MaxLength'])
plt.xlabel('Maximum length (cm)')
plt.rcParams['figure.figsize'] = [6, 12]
plt.show()
```

![duomenų palyginimas](../../../../translated_images/lt/category-length-02.7304bf519375c980.webp)

Palyginkite reikšmes su tuo, ko tikitės iš šių paukščių, bet prieš priimdami rezultatą patikrinkite lentelę. Įtikinamai atrodanti diagrama neįrodo, kad pradiniai matavimai teisingi.

Galite sukurti įdomesnes juostines diagramas uždėdami duomenis vienus ant kitų. Pavaizduokime konkrečios paukščių kategorijos mažiausią ir didžiausią ilgį:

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

Kiekvienai kategorijai pateikiama viena juosta, rodanti didžiausią ilgio maksimumą, ir kita, rodanti mažiausią minimumą. Šios kraštutinės reikšmės gali būti gautos iš skirtingų rūšių, todėl jų skirtumas nėra vieno paukščio augimo intervalas. Istorinėse iliustracijose matomos ankstesnės versijos; naudokite dabartiniame kode aiškiai nurodytą agregavimo būdą ir legendą.

![viena ant kitos uždėtos reikšmės](../../../../translated_images/lt/superimposed-02.f03058536baeb2ed.webp)

## 🚀 Iššūkis

Šiame paukščių duomenų rinkinyje gausu informacijos apie skirtingus tam tikros ekosistemos paukščius. Paieškokite internete kitų su paukščiais susijusių duomenų rinkinių. Kurkite šių paukščių diagramas ir grafikus, kad atrastumėte netikėtų faktų.

## [Testas po paskaitos](https://ff-quizzes.netlify.app/en/ds/quiz/17)

## Apžvalga ir savarankiškas mokymasis

Šioje pirmojoje pamokoje sužinojote, kaip naudoti Matplotlib kiekiams vizualizuoti. Pasidomėkite kitais duomenų rinkinių vizualizavimo būdais. [Plotly](https://github.com/plotly/plotly.py) yra biblioteka, kurios šiose pamokose neaptarsime, tad susipažinkite su jos galimybėmis.

## Užduotis

[Linijos, sklaidos ir juostos](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->