# Darbas su Duomenimis: Python ir Pandas Biblioteka

| ![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/lt/07-WorkWithPython.8bf4a5013718bef9.webp) |
| :-------------------------------------------------------------------------------------------------------: |
|                 Darbas su Python - _Sketchnote by [@nitya](https://twitter.com/nitya)_                 |

[![Intro Video](../../../../translated_images/lt/video-ds-python.245247dc811db8e4.webp)](https://youtu.be/dZjWOGbsN4Y)

Nors duomenų bazės siūlo labai efektyvius būdus duomenims saugoti ir juos užklausinėti naudojant užklausų kalbas, lanksčiausias būdas duomenų apdorojimui yra rašyti savo programą duomenims manipuliuoti. Daugeliu atvejų duomenų bazės užklausa būtų veiksmingesnis būdas. Tačiau kai kuriais atvejais, kai reikia sudėtingesnio duomenų apdorojimo, to negalima lengvai atlikti naudojant SQL.
Duomenų apdorojimas gali būti programuojamas bet kuria programavimo kalba, tačiau yra tam tikros kalbos, kurios yra aukštesnio lygio dirbant su duomenimis. Duomenų mokslininkai paprastai renkasi vieną iš šių kalbų:

* **[Python](https://www.python.org/)**, bendrosios paskirties programavimo kalba, dažnai laikoma vienu geriausių pasirinkimų pradedantiesiems dėl savo paprastumo. Python turi daug papildomų bibliotekų, kurios gali padėti išspręsti įvairias praktines problemas, pavyzdžiui, išgauti duomenis iš ZIP archyvo arba paversti paveikslėlį pilkų atspalvių vaizdu. Be duomenų mokslo, Python taip pat dažnai naudojama žiniatinklio svetainių kūrimui. 
* **[R](https://www.r-project.org/)** yra programavimo kalba ir aplinka, skirta statistiniams skaičiavimams ir grafikai. Jos CRAN paketų saugykloje pateikiama daug analizės įrankių.
* **[Julia](https://julialang.org/)** yra bendrosios paskirties kalba, skirta didelio našumo skaitiniams skaičiavimams. Našumas priklauso nuo įgyvendinimo ir darbo krūvio, o ne vien nuo kalbos.

Šiame pamokoje mes sutelksime dėmesį į Python naudojimą paprastam duomenų apdorojimui. Mes prielaidžiai laikome, kad turite pagrindines kalbos žinias. Jei norite išsamesnio Python pažinimo, galite pasinaudoti vienu iš šių šaltinių:

* [Mokykitės Python linksmai su Turtle grafika ir fraktalais](https://github.com/shwars/pycourse) - greita įžanga į Python programavimą GitHub platformoje
* [Pirmieji žingsniai su Python](https://docs.microsoft.com/en-us/learn/paths/python-first-steps/?WT.mc_id=academic-77958-bethanycheum) mokymosi kelias platformoje [Microsoft Learn](http://learn.microsoft.com/?WT.mc_id=academic-77958-bethanycheum)

Duomenys gali būti įvairių formų. Šioje pamokoje mes apsvarstysime tris duomenų formas - **lentelinius duomenis**, **tekstą** ir **paveikslėlius**.

Mes sutelksime dėmesį į keletą duomenų apdorojimo pavyzdžių vietoje to, kad pateiktume pilną visų susijusių bibliotekų apžvalgą. Tai leis jums suprasti pagrindinę idėją, kas įmanoma, ir suteiks supratimą, kur rasti sprendimų savo problemoms, kai jų reikės.

> **Naudingiausias patarimas**. Kai jums reikia atlikti tam tikrą veiksmą su duomenimis ir nežinote, kaip tai padaryti, pabandykite ieškoti internete. [Stackoverflow](https://stackoverflow.com/) dažnai turi daug naudingų Python kodo pavyzdžių daugeliui tipinių užduočių.



## [Prieš paskaitą testas](https://ff-quizzes.netlify.app/en/ds/quiz/12)

## Mokymosi tikslai ir būtinosios sąlygos

Sulyginsite Series pagal indeksą, filtruosite ir grupuosite DataFrames, tvarkysite laiko indeksuotas skaičių reikšmes ir išskirsite paprastus terminų bendro pasitaikymo atvejus. Būtinos sąlygos – pagrindinės Python žinios ir šakniniame kataloge nurodyti reikalavimai. Paleiskite užrašines iš šios pamokos katalogo; naudokite vietinius istorinius/sintetinius duomenis prieš bandydami naudoti pasirenkamus išorinius duomenis.

## Lenteliniai duomenys ir Dataframe'ai

Jūs jau susipažinote su lenteliniais duomenimis, kai kalbėjome apie reliacines duomenų bazes. Kai turite daug duomenų, ir jie yra daugelyje skirtingų susietų lentelių, tikrai prasminga naudoti SQL darbui su jais. Tačiau yra daug atvejų, kai turime duomenų lentelę ir norime gauti **supratimą** arba **įžvalgas** apie šiuos duomenis, pavyzdžiui, pasiskirstymą, reikšmių koreliaciją ir pan. Duomenų moksle dažnai reikia atlikti tam tikras originalių duomenų transformacijas, kurioms seka vizualizacija. Abu šie žingsniai yra lengvai atlikti naudojant Python.

Python yra dvi naudingiausios bibliotekos, kurios gali padėti dirbti su lenteliniais duomenimis:

* **[Pandas](https://pandas.pydata.org/)** leidžia manipuliuoti vadinamaisiais **Dataframe'ais**, kurie yra analogiški reliacinėms lentelėms. Galima turėti pavadintas stulpelius ir atlikti įvairias operacijas su eilutėmis, stulpeliais ir visais data frame'ais apskritai.
* **[Numpy](https://numpy.org/)** yra biblioteka darbui su **tenzorais**, t. y. daugiamatėmis **matricomis**. Matrica turi vienodos pagrindinės rūšies reikšmes, ir ji yra paprastesnė už dataframe, tačiau siūlo daugiau matematinių operacijų bei sukuria mažiau papildomos naštos.

Taip pat yra keletas kitų žinomų bibliotekų:

* **[Matplotlib](https://matplotlib.org/)** yra biblioteka, skirta duomenų vizualizacijai ir grafikų darymui
* **[SciPy](https://www.scipy.org/)** yra biblioteka su papildomomis mokslinėmis funkcijomis. Jau susidūrėme su šia biblioteka kalbėdami apie tikimybę ir statistiką

Štai kodo fragmentas, kurį paprastai naudotumėte importuoti šias bibliotekas savo Python programos pradžioje:

```python
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy import stats
``` 

Pandas pagrindiniai konceptai yra keli.

### Serijos (Series)

**Series** yra reikšmių seka, panaši į sąrašą arba numpy matricą. Pagrindinis skirtumas yra tas, kad serija taip pat turi **indeksą**, ir kai operuojame su serijomis (pvz., jas sudedame), indeksas yra atsižvelgiamas. Indeksas gali būti toks paprastas kaip sveikasis eilutės numeris (pagal nutylėjimą naudojamas generuojant seriją iš sąrašo ar matricos), arba jis gali turėti sudėtingesnę struktūrą, pvz., datos intervalą.

> **Pastaba**: Yra šiek tiek įvadinio Pandas kodo pridėtame sąsiuvinyje [`notebook.ipynb`](notebook.ipynb). Čia mes tik apibendriname keletą pavyzdžių, tačiau jūs galite drąsiai peržiūrėti visą sąsiuvinį.

Pavyzdžiui, norime analizuoti ledų prekybos rezultatus. Sugeneruokime seriją pardavimų skaičių (vienetų, parduotų kiekvieną dieną) tam tikram laiko tarpui:

```python
start_date = "Jan 1, 2020"
end_date = "Mar 31, 2020"
idx = pd.date_range(start_date,end_date)
print(f"Length of index is {len(idx)}")
items_sold = pd.Series(np.random.randint(25,50,size=len(idx)),index=idx)
items_sold.plot()
```

![Laiko serijos grafikas](../../../../translated_images/lt/timeseries-1.80de678ab1cf727e.webp)

Tarkime, kad kiekvieną savaitę rengiame draugų vakarėlį ir pasiimame papildomus 10 ledų pakelių. Galime sukurti kitą seriją, indeksuotą pagal savaites, kad tai parodytume:

```python
additional_items = pd.Series(10,index=pd.date_range(start_date,end_date,freq="W"))
```

Kai sudedame dvi serijas, gauname bendrą skaičių:

```python
total_items = items_sold.add(additional_items,fill_value=0)
total_items.plot()
```

![Laiko serijos grafikas](../../../../translated_images/lt/timeseries-2.aae51d575c55181c.webp)

> **Atkreipkite dėmesį,** kad `items_sold + additional_items` sukurtų `NaN` (*ne skaičius*) tomis datomis, kurių nėra `additional_items`. pandas sulygiuoja dvi Series pagal jų datų žymas. Čia `fill_value=0` tinka, nes savaitinio įrašo nebuvimas reiškia nulį papildomų pakuočių, o ne nežinomą pardavimų skaičių.

Su laiko serijomis galime taip pat **persampling** seriją su skirtingais laiko intervalais. Pavyzdžiui, norime apskaičiuoti vidutinius mėnesinius pardavimus. Galime naudoti šį kodą:

```python
monthly = total_items.resample("1ME").mean()
ax = monthly.plot(kind='bar')
```

![Mėnesiniai laiko serijos vidurkiai](../../../../translated_images/lt/timeseries-3.f3147cbc8c624881.webp)

### DataFrame

DataFrame iš esmės yra kelių serijų rinkinys su tuo pačiu indeksu. Galime sujungti kelias serijas į vieną DataFrame:

```python
a = pd.Series(range(1,10))
b = pd.Series(["I","like","to","use","Python","and","Pandas","very","much"],index=range(0,9))
df = pd.DataFrame([a,b])
```

Tai sukurs horizontalų lentelės vaizdą:

|     | 0   | 1    | 2   | 3   | 4      | 5   | 6      | 7    | 8    |
| --- | --- | ---- | --- | --- | ------ | --- | ------ | ---- | ---- |
| 0   | 1   | 2    | 3   | 4   | 5      | 6   | 7      | 8    | 9    |
| 1   | I   | like | to  | use | Python | and | Pandas | very | much |

Taip pat galime naudoti Series kaip stulpelius ir nurodyti stulpelių pavadinimus naudojant žodyną:

```python
df = pd.DataFrame({ 'A' : a, 'B' : b })
```

Tai duos tokį lentelės vaizdą:

|     | A   | B      |
| --- | --- | ------ |
| 0   | 1   | I      |
| 1   | 2   | like   |
| 2   | 3   | to     |
| 3   | 4   | use    |
| 4   | 5   | Python |
| 5   | 6   | and    |
| 6   | 7   | Pandas |
| 7   | 8   | very   |
| 8   | 9   | much   |

**Pastaba**, kad tokią lentelės išdėstymą galime gauti ir transponuodami ankstesnę lentelę, pvz. rašydami

```python
df = pd.DataFrame([a,b]).T.rename(columns={ 0 : 'A', 1 : 'B' })
```

Čia `.T` reiškia DataFrame transponavimo operaciją, t. y. eilučių ir stulpelių keitimą vietomis, o `rename` operacija leidžia pervadinti stulpelius, kad atitiktų ankstesnio pavyzdžio išdėstymą.

Štai keletas svarbiausių operacijų, kurias galime atlikti su DataFrame:

**Stulpelių parinkimas**. Galime pasirinkti atskirus stulpelius rašydami `df['A']` - ši operacija grąžina Series. Taip pat galime pasirinkti stulpelių pogrupį į kitą DataFrame rašydami `df[['B','A']]` - tai grąžina kitą DataFrame.

**Filtravimas** pagal tam tikras eilutes pagal sąlygas. Pavyzdžiui, norėdami palikti tik eiles, kur stulpelis `A` yra didesnis nei 5, galime rašyti `df[df['A']>5]`.

> **Pastaba**: Filtravimo veikimo principas yra toks. Išraiška `df['A']<5` grąžina loginę seriją (boolean), kuri nurodo, ar išraiška yra `True` ar `False` kiekvienam pradinės serijos `df['A']` elementui. Kai loginė serija naudojama kaip indeksas, ji grąžina eilučių poaibį DataFrame. Todėl nėra galima naudoti bet kokios Python loginės išraiškos, pavyzdžiui, rašymas `df[df['A']>5 and df['A']<7]` būtų klaidingas. Vietoje to, reiktų naudoti specialų `&` veiksmą su loginėmis serijomis, rašant `df[(df['A']>5) & (df['A']<7)]` (*skliaustai čia yra svarbūs*).

**Naujų apskaičiuojamų stulpelių kūrimas**. Lengvai galime sukurti naujus apskaičiuojamus stulpelius savo DataFrame naudodami intuityvias išraiškas kaip šią:

```python
df['DivA'] = df['A']-df['A'].mean() 
``` 

Šis pavyzdys apskaičiuoja A nukrypimą nuo jo vidutinės reikšmės. Iš esmės čia mes skaičiuojame seriją ir priskiriame šią seriją kairiajai pusei, sukuriant kitą stulpelį. Todėl negalime naudoti jokių operacijų, kurios nėra suderinamos su serijomis, pavyzdžiui, žemiau pateiktas kodas yra klaidingas:

```python
# Neteisingas kodas -> df['ADescr'] = "Low" jei df['A'] < 5 kitaip "Hi"
df['LenB'] = len(df['B']) # <- Neteisinga rezultatas
``` 

Pastarasis pavyzdys, nors ir sintaksiškai teisingas, duoda klaidingą rezultatą, nes priskiria serijos `B` ilgį visoms reikšmėms stulpelyje, o ne atskirų elementų ilgį, kaip norėjome.

Jei reikia apskaičiuoti sudėtingas išraiškas, galime naudoti funkciją `apply`. Paskutinį pavyzdį galima užrašyti taip:

```python
df['LenB'] = df['B'].apply(lambda x : len(x))
# arba
df['LenB'] = df['B'].apply(len)
```

Po aukščiau nurodytų operacijų gausime tokį DataFrame:

|     | A   | B      | DivA | LenB |
| --- | --- | ------ | ---- | ---- |
| 0   | 1   | I      | -4.0 | 1    |
| 1   | 2   | like   | -3.0 | 4    |
| 2   | 3   | to     | -2.0 | 2    |
| 3   | 4   | use    | -1.0 | 3    |
| 4   | 5   | Python | 0.0  | 6    |
| 5   | 6   | and    | 1.0  | 3    |
| 6   | 7   | Pandas | 2.0  | 6    |
| 7   | 8   | very   | 3.0  | 4    |
| 8   | 9   | much   | 4.0  | 4    |

**Eilučių pasirinkimas pagal numerius** atliekamas naudojant konstruktą `iloc`. Pavyzdžiui, norėdami pasirinkti pirmas 5 eilutes iš DataFrame:

```python
df.iloc[:5]
```

**Grupavimas** dažnai naudojamas gauti rezultatą, panašų į *pivot lenteles* Excel programoje. Tarkime, norime apskaičiuoti stulpelio `A` vidurkį kiekvienam konkrečiam `LenB` skaičiui. Tada galime grupuoti DataFrame pagal `LenB` ir kviesti `mean`:

```python
df.groupby(by='LenB')[['A','DivA']].mean()
```

Jei reikia apskaičiuoti vidurkį ir grupės elementų skaičių, galime naudoti sudėtingesnę funkciją `aggregate`:

```python
df.groupby(by='LenB') \
 .aggregate({ 'DivA' : len, 'A' : lambda x: x.mean() }) \
 .rename(columns={ 'DivA' : 'Count', 'A' : 'Mean'})
```

Tai duoda tokią lentelę:

| LenB | Count | Mean     |
| ---- | ----- | -------- |
| 1    | 1     | 1.000000 |
| 2    | 1     | 3.000000 |
| 3    | 2     | 5.000000 |
| 4    | 3     | 6.333333 |
| 6    | 2     | 6.000000 |

### Duomenų gavimas

Matėme, kaip sukurti „Series“ ir „DataFrames“ iš Python objektų. Duomenys taip pat gali būti gaunami iš CSV failo. Šios pamokos kataloge paleiskite ir įkelkite kartu pateiktą medaus duomenų rinkinį naudodami:

```python
df = pd.read_csv('../../data/honey.csv')
```

Daugiau duomenų įkėlimo pavyzdžių, įskaitant jų gavimą iš išorinių svetainių, pamatysime skyriuje „Iššūkis“


### Spausdinimas ir braižymas

Duomenų mokslininkas dažnai turi tirti duomenis, todėl svarbu sugebėti juos vizualizuoti. Kai DataFrame yra didelis, dažnai norime tiesiog įsitikinti, kad viską darome teisingai, išspausdinę kelias pirmąsias eilutes. Tai galima padaryti iškviečiant `df.head()`. Jei vykdote kodą Jupyter Notebook'e, jis atspausdins DataFrame gražia lentelės forma.

Taip pat matėme, kaip naudoti `plot` funkciją kažkurių stulpelių vizualizavimui. Nors `plot` yra labai naudingas daugeliu užduočių ir palaiko daug įvairių grafiko tipus per `kind=` parametrą, visuomet galite naudoti žaliąją `matplotlib` biblioteką, jeigu norite nubraižyti kažką sudėtingesnio. Duomenų vizualizaciją išsamiai aptarsime atskiruose kurso pamokose.

Šis apžvalginis turinys apima svarbiausias Pandas sąvokas, tačiau biblioteka yra labai turtinga ir nėra ribų tam, ką su ja galite nuveikti! Dabar pritaikykime šias žinias sprendžiant konkrečią problemą.

## 🚀 Iššūkis 1: COVID plitimo analizė

Pirmiausia išnagrinėkite **istorinius užregistruotus COVID-19 atvejus**, naudodami pridėtą Johns Hopkins CSSE momentinę kopiją, apimančią **2020 m. sausio 22 d.–birželio 15 d.**. Pirminė [saugykla](https://github.com/CSSEGISandData/COVID-19) nustojo kasdien atnaujinti duomenis 2023 m. kovo 10 d. Tai praneštų atvejų skaičiai, o ne visos infekcijos ar dabartinės epidemiologinės stebėsenos duomenys. Užrašų knygelė parodo datų intervalą ir nuskaito vietinę gyventojų skaičiaus lentelę, todėl numatytoji analizė veikia neprisijungus prie interneto.

Kadangi norime parodyti, kaip dirbti su duomenimis, kviečiame atidaryti [`notebook-covidspread.ipynb`](notebook-covidspread.ipynb) ir perskaityti jį nuo pradžios iki pabaigos. Taip pat galite vykdyti langelius ir atlikti kai kuriuos iššūkius, kuriuos palikome pabaigoje.

![COVID Spread](../../../../translated_images/lt/covidspread.f3d131c4f1d260ab.webp)

> Jei nežinote, kaip paleisti kodą Jupyter Notebook'e, žiūrėkite [į šį straipsnį](https://soshnikov.com/education/how-to-execute-notebooks-from-github/).

## Darbas su nestruktūrizuotais duomenimis

Nors duomenys dažnai būna lentelinės formos, kartais reikia dirbti su mažiau struktūrizuotais duomenimis, pavyzdžiui, tekstu ar vaizdais. Tokiu atveju, taikydami aukščiau matytas duomenų apdorojimo technikas, turime kažkaip **išgauti** struktūrizuotą informaciją. Štai keletas pavyzdžių:

* Raktinių žodžių ištraukimas iš teksto ir tikrinimas, kaip dažnai tie raktiniai žodžiai pasitaiko
* Neuralinių tinklų naudojimas informacijai apie paveikslėlyje esančius objektus išgauti
* Vaizdo matmenų arba objektų žymų ištraukimas, tikrinant leidimus ir neapibrėžtumą

## 🚀 Iššūkis 2: COVID mokslinių straipsnių analizė

Praktikuokite teksto apdorojimą naudodami aštuonias **išgalvotas santraukas** įterptas į užrašinę. Šis nedidelis pagal saugyklos licenciją platinamas pavyzdinis rinkinys leidžia pakartojamai atlikti numatytąją užduotį be didelio atsisiuntimo. Tai nėra tikras biomedicininis korpusas ir jis negali būti naudojamas gydymo rekomendacijoms teikti.

Pasirinktinis kelias su realiais duomenimis naudoja istorinį [CORD-19 duomenų rinkinį](https://github.com/allenai/cord19). Galutinis jo leidimas buvo **2022 m. birželio 2 d.**, o jo prižiūrėtojų duomenimis, jame indeksuota daugiau nei milijonas straipsnių. Atsisiųskite `metadata.csv` pagal oficialias leidimo instrukcijas arba iš Kaggle ((gali reikėti registruotis)), peržiūrėkite duomenų rinkinio ir atskirų straipsnių licencijas ir nustatykite `CORD19_METADATA` į vietinio CSV failo kelią. Užsirašykite šaltinio URL, leidimo datą, dydį baitais ir SHA-256 kontrolinę sumą. Galutinio pilno archyvo dydis nurodomas kaip **18,7 GB**; venkite atsisiųsti visus tekstus vien tam, kad gautumėte metaduomenis. Išoriniai duomenys automatiškai neatsisiunčiami.

Abiem keliams reikia `abstract` ir `publish_time` stulpelių. Trūkstamos santraukos paverčiamos tuščiu tekstu; neišparsintos datos nurodomos ir neįtraukiamos į datomis grindžiamas analizes, bet įtraukiamos į visus terminų skaičiavimus. Užrašinė skaičiuoja ištisų žodžių paminėjimus ir sukuria **11 × 7 neneigiamą bendrų paminėjimų matricą**. Bendras paminėjimas nėra įrodymas, kad vaistas gydo būklę; svarbu atsižvelgti į neiginius, publikavimo šališkumumą ir kintantį publikacijų skaičių. Sausio mėnesio skaičiai neištrinami, kad diagramos atrodytų sklandesnės.

Atidarykite [`notebook-papers.ipynb`](notebook-papers.ipynb) ir perskaitykite jį nuo pradžios iki pabaigos. Taip pat galite vykdyti langelius ir atlikti kai kuriuos iššūkius, kuriuos palikome pabaigoje.

![Covid Medical Treatment](../../../../translated_images/lt/covidtreat.b2ba59f57ca45fbc.webp)

## Vaizdinių duomenų apdorojimas

Pastaruoju metu sukurti labai galingi AI modeliai, leidžiantys mums suprasti vaizdus. Yra daug užduočių, kurias galima spręsti naudojant iš anksto apmokytus neuroninius tinklus ar debesies paslaugas. Keletas pavyzdžių:

* **Vaizdų klasifikavimas** priskiria vaizdą iš anksto nustatytai kategorijai.
* **Objektų aptikimas** aptinka objektus ir numato jų kategorijas.
* **Veidų aptikimas** aptinka veidus; tai skiriasi nuo asmens tapatybės nustatymo ir nenustato jo emocijų, lytinės tapatybės ar amžiaus.

Tai neprivalomos sąvokos, o ne reikalavimas sukurti debesijos paslaugą. Šios [AI for Beginners kurso kompiuterinės regos pamokos](https://github.com/microsoft/AI-For-Beginners/tree/main/lessons/4-ComputerVision) sudaro papildomą konceptualų mokymosi kelią. Šiame kurse išlaikomas dėmesys klasikiniam duomenų mokslui ir „Azure Machine Learning“ vėlesnėse debesijos pratybose.

**Paslaugos pastaba (peržiūrėta 2026 m. gruodį):** Face API [atributų dokumentacijoje](https://learn.microsoft.com/en-us/azure/ai-services/face/concept-face-detection) nurodoma, kad emocijų ir lyties nustatymo galimybės nebeteikiamos, o su amžiumi susijusios galimybės yra ribotos. Nesivadovaukite senesniais seminarais, kuriuose žadama neribota išvadų darymo galimybė. Peržiūrėkite [dabartinę apžvalgą](https://learn.microsoft.com/en-us/azure/ai-services/face/overview-identity) ir [ribotos prieigos politiką](https://learn.microsoft.com/en-us/legal/cognitive-services/computer-vision/limited-access-identity) prieš svarstydami biometrinę paslaugą. Atpažinimo funkcijoms taikomi tinkamumo ir patvirtinimo reikalavimai. Gaukite tinkamą sutikimą, kuo labiau apribokite duomenų saugojimo trukmę ir nedarykite išvadų apie žmonių vidines būsenas pagal jų išvaizdą.

## Išvados

Nesvarbu, ar jau turite struktūrizuotų, ar nestruktūrizuotų duomenų, naudodami Python galite atlikti visus su duomenų apdorojimu ir supratimu susijusius veiksmus. Tai tikriausiai lankstčiausias duomenų apdorojimo būdas, todėl dauguma duomenų mokslininkų naudoja Python kaip pagrindinį įrankį. Gilus Python mokymasis tikriausiai yra gera idėja, jei rimtai ketinate savo duomenų mokslo kelionę!

## [Po paskaitos viktorina](https://ff-quizzes.netlify.app/en/ds/quiz/13)

## Apžvalga ir savarankiškas mokymasis

**Knygos**

* [Wes McKinney. Python for Data Analysis: Data Wrangling with Pandas, NumPy, and IPython](https://www.amazon.com/gp/product/1491957662)

**Internetiniai ištekliai**

* Oficialus [10 minučių su Pandas](https://pandas.pydata.org/pandas-docs/stable/user_guide/10min.html) vadovėlis
* [Pandas vizualizavimo dokumentacija](https://pandas.pydata.org/pandas-docs/stable/user_guide/visualization.html)
* [Mašininis mokymasis pradedantiesiems: duomenų paruošimas regresijai](https://github.com/microsoft/ML-For-Beginners/tree/main/2-Regression) susieja šias lenteles ir diagramas su klasikiniu prognozavimu; tai papildoma medžiaga, o ne šios pamokos pakaitalas.

### Sąranka ir etaloniniai rezultatai

Vadovaukitės pagrindiniu [diegimo vadovu](../../INSTALLATION.md) ir reikalavimais, tada paleiskite Python bloknotus iš šio pamokos katalogo. Jokiame bloknote paketai neįdiegiami. Pagrindiniame grupavimo pavyzdyje pasirenkami skaitiniai `A` ir `DivA` stulpeliai aiškiai; grupių skaičių suma yra devyni. `ME` yra mėnesio pabaigos perskaičiavimo dažnis. COVID ir synthetic-papers keliams tinklo ryšio nereikia.

Pasirenkamoji [R užrašinė](R/notebook.ipynb) naudoja R branduolį ir `dplyr`, `ggplot2`, `lubridate`, `xts`, `stringr`, ir `repr` paketus. Paleiskite ją iš `R`; joje naudojami sugeneruoti duomenys, o jos veikimas nepatikrintas paleidus su Python. Įdiekite R priklausomybes ne užrašinėje, vadovaudamiesi savo R aplinkos instrukcijomis.

Kai `Rscript` ir tie šeši paketai jau pasiekiami, vykdykite diegimo nereikalaujantį patikros etapą iš saugyklos šakninio katalogo:

```shell
python 2-Working-With-Data/tests/validate_r.py
```

Vykdytojas naudoja tik standartinę Python biblioteką, kad ištrauktų kiekvieną R kodo langelį nepakeistą, tada iškviečia `Rscript --vanilla` su šio bloknoto `R` katalogą kaip darbinį katalogą. Tikrinamos keliamųjų metų datos, 52 sekmadienių pridėjimai, trūkstamų reikšmių tvarkymas, mėnesio vidurkiai, grupių vidurkiai/skaičiai ir penki vieno puslapio PDF grafikai. Matomos ggplot išraiškos aiškiai išspausdinamos, taip atkartojant bloknoto atvaizdavimą. Jis niekada neužpildo užduočių, neįdiegia paketų ir neredaguoja bloknoto.

Artefaktai saugomi unikaliame kataloge, esančiame po `2-Working-With-Data/tests/artifacts`; naudokite `--output-dir <directory>` norėdami pasirinkti kitą artefaktų šakninį katalogą. Jei trūksta R arba paketų, pranešama apie būseną **BLOCKED** su nenuline būsena, o ne kaip apie sėkmingą rezultatą. Vykdymui skirtas 180 sekundžių skirtasis laikas. Struktūrinius testus galima vykdyti be R naudojant `python -m unittest discover -s 2-Working-With-Data/tests -p test_r_runner.py -v`, tačiau jie **ne** patvirtina, kad R pavyzdžiai vykdomi.

**Python mokymasis**

* [Mokykitės Python smagiai su Turtle grafika ir fraktalais](https://github.com/shwars/pycourse)
* [Pirmieji žingsniai su Python](https://docs.microsoft.com/learn/paths/python-first-steps/?WT.mc_id=academic-77958-bethanycheum) mokymosi kelias [Microsoft Learn](http://learn.microsoft.com/?WT.mc_id=academic-77958-bethanycheum)

## Užduotis

[Atlikite išsamesnę duomenų studiją aukščiau pateiktiems iššūkiams](assignment.md)

## Autoriai

Šią pamoką su ♥️ parašė [Dmitry Soshnikov](http://soshnikov.com)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->