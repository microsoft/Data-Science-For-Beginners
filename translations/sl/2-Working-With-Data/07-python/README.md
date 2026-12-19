# Delo z podatki: Python in knjižnica Pandas

| ![ Sketchnote avtorja [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/sl/07-WorkWithPython.8bf4a5013718bef9.webp) |
| :-------------------------------------------------------------------------------------------------------: |
|                 Delo s Pythonom - _Sketchnote avtorja [@nitya](https://twitter.com/nitya)_                 |

[![Uvodni video](../../../../translated_images/sl/video-ds-python.245247dc811db8e4.webp)](https://youtu.be/dZjWOGbsN4Y)

Medtem ko baze podatkov ponujajo zelo učinkovite načine shranjevanja podatkov in poizvedovanja z uporabo poizvedovalnih jezikov, je najbolj prilagodljiv način obdelave podatkov pisanje lastnega programa za manipulacijo s podatki. V mnogih primerih je izvedba poizvedbe v bazi podatkov učinkovitejši način. Vendar pa v nekaterih primerih, ko je potrebna bolj kompleksna obdelava podatkov, tega ni mogoče enostavno narediti z uporabo SQL.
Obdelavo podatkov je mogoče programirati v kateremkoli programskem jeziku, vendar obstajajo določeni jeziki, ki so na višji ravni glede dela s podatki. Podatkovni znanstveniki običajno dajejo prednost enemu od naslednjih jezikov:

* **[Python](https://www.python.org/)**, je večnamenski programski jezik, ki pogosto velja za eno najboljših izbir za začetnike zaradi svoje preprostosti. Python ima veliko dodatnih knjižnic, ki vam lahko pomagajo rešiti številne praktične težave, na primer pridobiti podatke iz arhiva ZIP ali pretvoriti sliko v sivinsko. Poleg podatkovne znanosti se Python pogosto uporablja tudi za spletni razvoj. 
* **[R](https://www.r-project.org/)** je programski jezik in okolje, zasnovano za statistično računanje in grafiko. Njegov repozitorij paketov CRAN ponuja številna orodja za analizo.
* **[Julia](https://julialang.org/)** je večnamenski jezik, zasnovan za visoko zmogljivo numerično računanje. Zmogljivost je odvisna od implementacije in delovne obremenitve, ne le od jezika.

V tej lekciji se bomo osredotočili na uporabo Pythona za preprosto obdelavo podatkov. Predpostavljamo osnovno seznanjenost z jezikom. Če želite bolj poglobljen pregled Pythona, se lahko obrnete na enega od naslednjih virov:

* [Nauči se Python na zabaven način z želkasto grafiko in fraktali](https://github.com/shwars/pycourse) - hitri uvodni tečaj programiranja v Pythonu na GitHubu
* [Naredi prve korake s Pythonom](https://docs.microsoft.com/en-us/learn/paths/python-first-steps/?WT.mc_id=academic-77958-bethanycheum) - učna pot na [Microsoft Learn](http://learn.microsoft.com/?WT.mc_id=academic-77958-bethanycheum)

Podatki so lahko v različnih oblikah. V tej lekciji bomo obravnavali tri oblike podatkov - **tabelarične podatke**, **besedilo** in **slike**.

Osredotočili se bomo na nekaj primerov obdelave podatkov, namesto da bi vam dali celovit pregled vseh povezanih knjižnic. To vam bo omogočilo, da dobite osnovno predstavo o tem, kaj je mogoče, in vam dalo razumevanje, kje najti rešitve za vaše težave, ko jih boste potrebovali.

> **Najbolj uporaben nasvet**. Ko morate izvesti določeno operacijo na podatkih, ki ne veste, kako jo narediti, poskusite to poiskati na internetu. [Stackoverflow](https://stackoverflow.com/) običajno vsebuje veliko koristnih primerov kode v Pythonu za številne tipične naloge.



## [Predpredavanje kviz](https://ff-quizzes.netlify.app/en/ds/quiz/12)

## Učni cilji in predpogoji

Poravnali boste Series po indeksu, filtrirali in združevali DataFrames, obravnavali časovno indeksirana štetja ter izluščili preproste sočasne pojavitve izrazov. Predpogoj sta osnovno znanje Pythona in datoteka requirements v korenski mapi. Beležnice zaženite iz imenika te lekcije; uporabite lokalne zgodovinske/sintetične vhode, preden poskusite uporabiti neobvezne zunanje podatke.

## Tabelarni podatki in podatkovni okviri (Dataframes)

Tabelarne podatke ste že srečali, ko smo govorili o relacijskih bazah podatkov. Ko imate veliko podatkov, ki so vsebovani v mnogih različnih povezanih tabelah, ima zagotovo smisel uporabljati SQL za delo z njimi. Vendar pa je veliko primerov, ko imamo tabelo podatkov in želimo pridobiti nekaj **razumevanja** ali **vpogledov** v te podatke, kot so porazdelitev, korelacija med vrednostmi itd. V podatkovni znanosti je veliko primerov, ko moramo izvesti nekatere transformacije izvornih podatkov, ki ji sledita vizualizacija. Obe koraki lahko enostavno izvedemo z uporabo Pythona.

Obstajata dve najbolj uporabni knjižnici v Pythonu, ki vam lahko pomagata pri delu s tabelarnimi podatki:

* **[Pandas](https://pandas.pydata.org/)** omogoča manipulacijo s t.i. **Dataframes** (podatkovnimi okviri), ki so analogni relacijskim tabelam. Lahko imate imenovane stolpce in izvajate različne operacije na vrsticah, stolpcih in podatkovnih okvirih na splošno.
* **[Numpy](https://numpy.org/)** je knjižnica za delo s **tenzorji**, tj. večdimenzionalnimi **tabelami** (array). Tabela ima vrednosti istega osnovnega tipa in je preprostejša od podatkovnega okvira, vendar ponuja več matematičnih operacij in ustvarja manj režijskih stroškov.

Obstaja tudi še nekaj drugih knjižnic, ki jih je dobro poznati:

* **[Matplotlib](https://matplotlib.org/)** je knjižnica za vizualizacijo podatkov in risanje grafov
* **[SciPy](https://www.scipy.org/)** je knjižnica z dodatnimi znanstvenimi funkcijami. S to knjižnico smo se že srečali pri obravnavi verjetnosti in statistike

Tukaj je kos kode, ki ga običajno uporabljate za uvoz teh knjižnic na začetku vašega Python programa:

```python
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy import stats
``` 

Pandas temelji na nekaj osnovnih konceptih.

### Serija (Series)

**Series** je zaporedje vrednosti, podobno kot seznam ali numpy tabela. Glavna razlika je, da ima serija tudi **indeks** in ko izvajamo operacije na serijah (npr. seštevanje), se indeks upošteva. Indeks je lahko preprosto število vrstice (to je indeks, ki se privzeto uporablja pri ustvarjanju serije iz seznama ali tabele), ali pa ima kompleksno strukturo, kot je časovni interval.

> **Opomba**: Nekaj uvodne Pandas kode najdete v pripadajoči beležnici [`notebook.ipynb`](notebook.ipynb). Tukaj navedemo le nekaj primerov in zagotovo ste vabljeni, da si ogledate celotno beležnico.

Vzemimo primer: želimo analizirati prodajo naše sladoledne trgovine. Ustvarimo serijo prodajnih številk (število prodanih enot na dan) za določeno časovno obdobje:

```python
start_date = "Jan 1, 2020"
end_date = "Mar 31, 2020"
idx = pd.date_range(start_date,end_date)
print(f"Length of index is {len(idx)}")
items_sold = pd.Series(np.random.randint(25,50,size=len(idx)),index=idx)
items_sold.plot()
```

![Graf časovne serije](../../../../translated_images/sl/timeseries-1.80de678ab1cf727e.webp)

Recimo, da vsako soboto priredimo zabavo za prijatelje in vzamemo dodatnih 10 paketov sladoleda za zabavo. Lahko ustvarimo drugo serijo, indeksirano po tednih, da to pokažemo:

```python
additional_items = pd.Series(10,index=pd.date_range(start_date,end_date,freq="W"))
```

Ko seštejemo dve seriji, dobimo skupno število:

```python
total_items = items_sold.add(additional_items,fill_value=0)
total_items.plot()
```

![Graf časovne serije](../../../../translated_images/sl/timeseries-2.aae51d575c55181c.webp)

> **Upoštevajte,** da `items_sold + additional_items` bi ustvaril `NaN` (*ni število*) za datume, ki manjkajo v `additional_items`. pandas poravna obe seriji glede na njune datumske oznake. Tukaj `fill_value=0` je ustrezno, ker tedenski zapis pomeni nič dodatnih paketov, ne pa neznanega števila prodaj.

Pri časovnih serijah lahko tudi **ponovno vzorčimo** serijo z različnimi časovnimi intervali. Na primer, če želimo izračunati povprečni prodajni volumen mesečno, lahko uporabimo naslednjo kodo:

```python
monthly = total_items.resample("1ME").mean()
ax = monthly.plot(kind='bar')
```

![Mesečna povprečja časovne serije](../../../../translated_images/sl/timeseries-3.f3147cbc8c624881.webp)

### Podatkovni okvir (DataFrame)

Podatkovni okvir je v bistvu zbirka serij s istim indeksom. Lahko združimo več serij v en podatkovni okvir:

```python
a = pd.Series(range(1,10))
b = pd.Series(["I","like","to","use","Python","and","Pandas","very","much"],index=range(0,9))
df = pd.DataFrame([a,b])
```

To bo ustvarilo horizontalno tabelo, kot je ta:

|     | 0   | 1    | 2   | 3   | 4      | 5   | 6      | 7    | 8    |
| --- | --- | ---- | --- | --- | ------ | --- | ------ | ---- | ---- |
| 0   | 1   | 2    | 3   | 4   | 5      | 6   | 7      | 8    | 9    |
| 1   | I   | like | to  | use | Python | and | Pandas | very | much |

Lahko uporabimo tudi Series kot stolpce in določimo imena stolpcev z uporabo slovarja:

```python
df = pd.DataFrame({ 'A' : a, 'B' : b })
```

To nam bo dalo tabelo, kot je ta:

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

**Opomba**, da lahko to postavitev tabele dobimo tudi z transponiranjem prejšnje tabele, npr. s pisanjem 

```python
df = pd.DataFrame([a,b]).T.rename(columns={ 0 : 'A', 1 : 'B' })
```

Tu `.T` pomeni operacijo transponiranja podatkovnega okvira, tj. menjavo vrstic in stolpcev, in operacija `rename` nam omogoča preimenovanje stolpcev, da se ujame prejšnji primer.

Tukaj je nekaj najpomembnejših operacij, ki jih lahko izvajamo na podatkovnih okvirih:

**Izbira stolpcev**. Posamezne stolpce lahko izberemo z zapisom `df['A']` - ta operacija vrne Series. Lahko tudi izberemo podmnožico stolpcev v drug DataFrame z zapisom `df[['B','A']]` - to vrne drugi DataFrame.

**Filtriranje** samo določenih vrstic glede na kriterije. Na primer, da pustimo le vrstice, kjer je stolpec `A` večji od 5, napišemo `df[df['A']>5]`.

> **Opomba**: Filtriranje deluje tako. Izraz `df['A']<5` vrne logično serijo, ki kaže, ali je izraz `True` ali `False` za vsak element izvorne serije `df['A']`. Ko se logična serija uporabi kot indeks, vrne podmnožico vrstic v podatkovnem okviru. Zato ni mogoče uporabiti poljubnih Python logičnih izrazov, na primer `df[df['A']>5 and df['A']<7]` bi bilo napačno. Namesto tega morate uporabiti poseben operator `&` za logične serije, npr. `df[(df['A']>5) & (df['A']<7)]` (*oklepaji so tukaj pomembni*).

**Ustvarjanje novih izračunljivih stolpcev**. Zlahka ustvarimo nove izračunljive stolpce za naš DataFrame z uporabo intuitivnih izrazov, kot je ta:

```python
df['DivA'] = df['A']-df['A'].mean() 
``` 

Ta primer izračuna odklon A od njegove povprečne vrednosti. Dejstvo je, da izračunamo serijo in jo nato dodelimo na levo stran, s čimer ustvarimo nov stolpec. Zato ne moremo uporabljati operacij, ki niso združljive s serijami, na primer spodnja koda je napačna:

```python
# Napačna koda -> df['ADescr'] = "Nizka" če je df['A'] < 5 sicer "Visoka"
df['LenB'] = len(df['B']) # <- Napačen rezultat
``` 

Zadnji primer, čeprav sintaktično pravilen, da napačen rezultat, ker dodeli dolžino serije `B` vsem vrednostim stolpca in ne dolžine posameznih elementov, kot smo želeli.

Če moramo izračunati kompleksne izraze, lahko uporabimo funkcijo `apply`. Zadnji primer lahko napišemo takole:

```python
df['LenB'] = df['B'].apply(lambda x : len(x))
# ali
df['LenB'] = df['B'].apply(len)
```

Po zgornjih operacijah bomo dobili naslednji podatkovni okvir:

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

**Izbira vrstic glede na številke** lahko poteka z uporabo konstrukta `iloc`. Na primer, da izberemo prvih 5 vrstic iz podatkovnega okvira:

```python
df.iloc[:5]
```

**Grupiranje** se pogosto uporablja za dosego rezultata, podobnega *vrtiljam* (pivot tables) v Excelu. Recimo, da želimo izračunati povprečno vrednost stolpca `A` za vsako dano število `LenB`. Potem lahko združimo naš DataFrame po `LenB` in pokličemo `mean`:

```python
df.groupby(by='LenB')[['A','DivA']].mean()
```

Če moramo izračunati tako povprečje kot število elementov v skupini, lahko uporabimo kompleksnejšo funkcijo `aggregate`:

```python
df.groupby(by='LenB') \
 .aggregate({ 'DivA' : len, 'A' : lambda x: x.mean() }) \
 .rename(columns={ 'DivA' : 'Count', 'A' : 'Mean'})
```

To nam daje naslednjo tabelo:

| LenB | Count | Mean     |
| ---- | ----- | -------- |
| 1    | 1     | 1.000000 |
| 2    | 1     | 3.000000 |
| 3    | 2     | 5.000000 |
| 4    | 3     | 6.333333 |
| 6    | 2     | 6.000000 |

### Pridobivanje podatkov

Videli smo, kako ustvariti Series in DataFrames iz objektov Python. Podatki lahko izvirajo tudi iz datoteke CSV. V tem imeniku lekcije naložite priloženi nabor podatkov o medu z ukazom:

```python
df = pd.read_csv('../../data/honey.csv')
```

Videli bomo še več primerov nalaganja podatkov, vključno s pridobivanjem s spletnih strani, v razdelku "Izziv"


### Izpisovanje in Risanje grafov

Data Scientist pogosto mora raziskovati podatke, zato je pomembno, da jih lahko vizualizira. Ko je DataFrame velik, si pogosto želimo samo preveriti, ali delamo pravilno, tako da izpišemo prvih nekaj vrstic. To lahko storimo z klicem `df.head()`. Če to izvajate v Jupyter Notebook, bo izpisal DataFrame v lepi tabelarični obliki.

Videli smo tudi uporabo funkcije `plot` za vizualizacijo nekaterih stolpcev. Medtem ko je `plot` zelo uporaben za mnoge naloge in podpira različne tipe grafov preko parametra `kind=`, lahko vedno uporabite surovo knjižnico `matplotlib` za risanje nekaj bolj zapletenega. Vizualizacijo podatkov bomo podrobno obravnavali v ločenih lekcijah.

Ta pregled pokriva najpomembnejše koncepte PANDAS-a, vendar je knjižnica zelo bogata in ni omejitev, kaj vse lahko z njo naredite! Zdaj pa uporabimo to znanje za reševanje specifične težave.

## 🚀 Izziv 1: Analiza širjenja COVID-a

Najprej raziščite **zgodovinsko prijavljene primere COVID-19**, z uporabo priloženega posnetka podatkov Johns Hopkins CSSE, ki zajema obdobje **22. januar–15. junij 2020**. Ta [izvorni repozitorij](https://github.com/CSSEGISandData/COVID-19) je 10. marca 2023 prenehal objavljati dnevne posodobitve. To so prijavljena števila, ne vsi primeri okužb ali podatki o trenutnem epidemiološkem spremljanju. Beležnica izpiše časovno obdobje in prebere lokalno preglednico prebivalstva, zato privzeta analiza deluje brez povezave.

Ker želimo prikazati, kako ravnati s podatki, vas vabimo, da odprete [`notebook-covidspread.ipynb`](notebook-covidspread.ipynb) in ga preberete od začetka do konca. Lahko tudi izvedete celice in naredite nekaj izzivov, ki smo jih za vas pripravili na koncu.

![COVID Spread](../../../../translated_images/sl/covidspread.f3d131c4f1d260ab.webp)

> Če ne veste, kako zagnati kodo v Jupyter Notebook, si oglejte [ta članek](https://soshnikov.com/education/how-to-execute-notebooks-from-github/).

## Delo z nestrukturiranimi podatki

Čeprav podatki zelo pogosto prihajajo v tabelarični obliki, v nekaterih primerih moramo delati z manj strukturiranimi podatki, na primer z besedilom ali slikami. V tem primeru, da bi uporabili tehnike obdelave podatkov, ki smo jih videli zgoraj, moramo nekako **izluščiti** strukturirane podatke. Tukaj je nekaj primerov:

* Pridobivanje ključnih besed iz besedila in ugotavljanje, kako pogosto se pojavljajo
* Uporaba nevronskih mrež za pridobivanje informacij o predmetih na sliki
* Pridobivanje dimenzij slike ali oznak predmetov ob preverjanju dovoljenj in negotovosti

## 🚀 Izziv 2: Analiza COVID publikacij

Vadite obdelavo besedila z uporabo osmih **izmišljenih povzetkov** vdelanih v zvezek. Ta majhen testni nabor z licenco repozitorija omogoča ponovljivost privzete vaje brez velikega prenosa. Ne gre za pravi biomedicinski korpus in ne more biti podlaga za priporočila glede zdravljenja.

Izbirna pot z resničnimi podatki uporablja zgodovinski [nabor podatkov CORD-19](https://github.com/allenai/cord19). Njegova zadnja izdaja je bila **2. junija 2022**, z več kot milijonom indeksiranih člankov po navedbah njegovih vzdrževalcev. Prenesite `metadata.csv` po uradnih navodilih za izdajo ali prek Kaggle (morda je potrebna registracija), preglejte licence nabora podatkov in posameznih člankov ter nastavite `CORD19_METADATA` na lokalno pot do datoteke CSV. Zabeležite izvorni URL, datum izdaje, velikost v bajtih in zgoščeno vrednost SHA-256. Zadnji celotni arhiv je naveden kot **18,7 GB**; izogibajte se prenašanju celotnih besedil zgolj zaradi pridobivanja metapodatkov. Zunanji prenos se ne izvede samodejno.

Obe poti zahtevata `abstract` in `publish_time` stolpce. Manjkajoči povzetki postanejo prazno besedilo; datumi, ki jih ni mogoče razčleniti, so navedeni in izpuščeni iz časovno omejenih analiz, ne pa tudi iz vseh štetij izrazov. Beležnica šteje omembe celih besed in ustvari **matriko sopojavljanja velikosti 11 × 7 z nenegativnimi vrednostmi**. Sočasna omemba ni dokaz, da zdravilo zdravi bolezen; pomembni so negacija, pristranskost pri objavljanju in spreminjanje obsega objav. Števila za januar se ne brišejo, da bi bili grafi bolj gladki.

Odprite [`notebook-papers.ipynb`](notebook-papers.ipynb) in ga preberite od začetka do konca. Prav tako lahko izvedete celice in naredite nekaj izzivov, ki smo jih za vas pripravili na koncu.

![Covid Medical Treatment](../../../../translated_images/sl/covidtreat.b2ba59f57ca45fbc.webp)

## Obdelava slikovnih podatkov

Nedavno so bili razviti zelo zmogljivi modeli umetne inteligence, ki nam omogočajo razumevanje slik. Obstaja veliko nalog, ki jih lahko rešimo z uporabo predtreniranih nevronskih mrež ali oblačnih storitev. Nekaj primerov vključuje:

* **Razvrščanje slik** sliko uvrsti v vnaprej določeno kategorijo.
* **Zaznavanje predmetov** poišče predmete in napove njihove kategorije.
* **Zaznavanje obrazov** poišče obraze; razlikuje se od prepoznavanja osebe in ne ugotavlja njenega čustvenega stanja, spolne identitete ali starosti.

To so neobvezni koncepti, ne pa zahteva za vzpostavitev storitve v oblaku. Te [lekcije računalniškega vida za začetnike na področju umetne inteligence](https://github.com/microsoft/AI-For-Beginners/tree/main/lessons/4-ComputerVision) zagotavljajo dodatno konceptualno pot. Ta tečaj ohranja klasično podatkovno znanost in Azure Machine Learning za poznejše vaje v oblaku.

**Servisno obvestilo (pregledano decembra 2026):** Face API-jeva [dokumentacija o atributih](https://learn.microsoft.com/en-us/azure/ai-services/face/concept-face-detection) navaja, da so zmogljivosti za prepoznavanje čustev in spola ukinjene, zmogljivosti, povezane s starostjo, pa so omejene. Ne zanašajte se na starejše delavnice, ki obljubljajo neomejeno sklepanje. Preden razmislite o uporabi biometrične storitve, preverite [trenutni pregled](https://learn.microsoft.com/en-us/azure/ai-services/face/overview-identity) in [politiko omejenega dostopa](https://learn.microsoft.com/en-us/legal/cognitive-services/computer-vision/limited-access-identity) . Funkcije prepoznavanja imajo zahteve glede upravičenosti in odobritve. Pridobite ustrezno privolitev, čim bolj omejite hrambo podatkov in se izogibajte sklepanju o notranjih stanjih ljudi na podlagi njihovega videza.

## Zaključek

Ne glede na to, ali že imate strukturirane ali nestrukturirane podatke, lahko z uporabo Pythona izvedete vse korake, povezane z obdelavo in razumevanjem podatkov. Verjetno je to najbolj prilagodljiv način obdelave podatkov in zato večina data scientistov uporablja Python kot svoje glavno orodje. Poglobljeno učenje Pythona je verjetno dobra ideja, če torej mislite resno o svoji poti v data science!

## [Kvizz po predavanju](https://ff-quizzes.netlify.app/en/ds/quiz/13)

## Pregled & Samostojno učenje

**Knjige**

* [Wes McKinney. Python for Data Analysis: Data Wrangling with Pandas, NumPy, and IPython](https://www.amazon.com/gp/product/1491957662)

**Spletni viri**

* Uradni [10 minut do Pandas](https://pandas.pydata.org/pandas-docs/stable/user_guide/10min.html) vodič
* [Dokumentacija o vizualizaciji v Pandas](https://pandas.pydata.org/pandas-docs/stable/user_guide/visualization.html)
* [Strojno učenje za začetnike: priprava podatkov za regresijo](https://github.com/microsoft/ML-For-Beginners/tree/main/2-Regression) povezuje te tabele in grafe s klasičnim napovedovanjem; je dopolnilo, ne nadomestilo za to lekcijo.

### Nastavitev in referenčni rezultati

Uporabite korenska [navodila za namestitev](../../INSTALLATION.md) in zahteve, nato zaženite Pythonove zvezke iz imenika te lekcije. Noben zvezek ne namešča paketov. Osnovni primer združevanja izbere številske `A` in `DivA` stolpce izrecno; število skupin skupaj znaša devet. `ME` je frekvenca ponovnega vzorčenja ob koncu meseca. Poti COVID in synthetic-papers ne zahtevajo omrežne povezave.

Izbirni [zvezek R](R/notebook.ipynb) uporablja jedro R in `dplyr`, `ggplot2`, `lubridate`, `xts`, `stringr`, ter `repr` pakete. Zaženite ga iz `R`; uporablja ustvarjene podatke in ni preverjen z izvajanjem v Pythonu. Odvisnosti R namestite zunaj zvezka po navodilih za svoje okolje R.

Ko imate `Rscript` in je teh šest paketov že na voljo, zaženite preverjanje brez namestitve iz korena repozitorija:

```shell
python 2-Working-With-Data/tests/validate_r.py
```

Zaganjalnik uporablja samo standardno knjižnico Pythona, da nespremenjeno izvleče vsako kodno celico R, nato pa zažene `Rscript --vanilla` z imenikom tega zvezka `R` kot delovnim imenikom. Preverja datume v prestopnih letih, 52 dodajanj nedelj, obravnavo manjkajočih vrednosti, mesečna povprečja, povprečja po skupinah/števila in pet grafov PDF, vsak na eni strani. Vidne izraze ggplot izrecno izpiše, s čimer posnema prikazovanje v zvezku. Nikoli ne rešuje vaj, namešča paketov ali ureja zvezka.

Artefakti so shranjeni v enoličnem imeniku pod `2-Working-With-Data/tests/artifacts`; uporabite `--output-dir <directory>` za izbiro druge korenske mape za artefakte. Če R ali paketi manjkajo, se poroča o stanju **BLOKIRANO** z neničelnim statusom, kar ne pomeni uspeha. Časovna omejitev izvajanja je 180 sekund. Strukturne teste je mogoče zagnati brez R z uporabo `python -m unittest discover -s 2-Working-With-Data/tests -p test_r_runner.py -v`, vendar ti **ne** dokazujejo, da se primeri R izvajajo.

**Učenje Pythona**

* [Nauči se Python na zabaven način z nepremošljanjem želve in fraktali](https://github.com/shwars/pycourse)
* [Naredi prve korake s Pythonom](https://docs.microsoft.com/learn/paths/python-first-steps/?WT.mc_id=academic-77958-bethanycheum) učno pot na [Microsoft Learn](http://learn.microsoft.com/?WT.mc_id=academic-77958-bethanycheum)

## Naloga

[Izvedi podrobnejšo analizo podatkov za zgoraj navedene izzive](assignment.md)

## Zahvale

To lekcijo je z ljubeznijo avtoriral [Dmitry Soshnikov](http://soshnikov.com)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->