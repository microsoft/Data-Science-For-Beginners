# Rad s podacima: Python i knjižnica Pandas

| ![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/hr/07-WorkWithPython.8bf4a5013718bef9.webp) |
| :-------------------------------------------------------------------------------------------------------: |
|                 Rad s Pythonom - _Sketchnote od [@nitya](https://twitter.com/nitya)_                 |

[![Uvodni video](../../../../translated_images/hr/video-ds-python.245247dc811db8e4.webp)](https://youtu.be/dZjWOGbsN4Y)

Iako baze podataka nude vrlo učinkovite načine za pohranu podataka i njihovo upitavanje pomoću jezika za upite, najfleksibilniji način obrade podataka je pisanje vlastitog programa za manipulaciju podacima. U mnogim slučajevima, izvršavanje upita u bazi podataka bilo bi učinkovitije. Međutim, u nekim slučajevima kada je potrebna složenija obrada podataka, to se ne može lako napraviti pomoću SQL-a.
Obrada podataka može se programirati u bilo kojem programskom jeziku, ali postoje određeni jezici koji su viša razina u pogledu rada s podacima. Znanstvenici podataka obično preferiraju jedan od sljedećih jezika:

* **[Python](https://www.python.org/)**, programski jezik opće namjene, koji se često smatra jednim od najboljih izbora za početnike zbog svoje jednostavnosti. Python ima mnogo dodatnih biblioteka koje vam mogu pomoći u rješavanju brojnih praktičnih problema, primjerice pri izdvajanju podataka iz ZIP arhive ili pretvaranju slike u sivu skalu. Osim u znanosti o podacima, Python se često upotrebljava i za web-razvoj. 
* **[R](https://www.r-project.org/)** je programski jezik i okruženje osmišljeno za statističko računanje i grafiku. Njegovo CRAN spremište paketa nudi brojne alate za analizu.
* **[Julia](https://julialang.org/)** jezik je opće namjene osmišljen za numeričko računanje visokih performansi. Performanse ovise o implementaciji i radnom opterećenju, a ne samo o jeziku.

U ovoj lekciji fokusirat ćemo se na korištenje Pythona za jednostavnu obradu podataka. Pretpostavit ćemo osnovno poznavanje jezika. Ako želite dublji uvod u Python, možete pogledati jedan od sljedećih izvora:

* [Naučite Python na zabavan način uz Turtle Graphics i Fraktale](https://github.com/shwars/pycourse) - GitHub tijekom brzog uvoda u Python programiranje
* [Uzmite svoje prve korake s Pythonom](https://docs.microsoft.com/en-us/learn/paths/python-first-steps/?WT.mc_id=academic-77958-bethanycheum) Put učenja na [Microsoft Learn](http://learn.microsoft.com/?WT.mc_id=academic-77958-bethanycheum)

Podaci mogu doći u mnogim oblicima. U ovoj lekciji ćemo razmotriti tri oblika podataka - **tablični podaci**, **tekst** i **slike**.

Usredotočit ćemo se na nekoliko primjera obrade podataka, umjesto da vam damo potpuni pregled svih povezanih knjižnica. To će vam omogućiti da steknete glavnu ideju o tome što je moguće i ostavit će vam razumijevanje gdje pronaći rješenja za vaše probleme kad ih zatrebate.

> **Najkorisniji savjet**. Kad trebate izvršiti neku operaciju na podacima za koju ne znate kako, pokušajte je potražiti na internetu. [Stackoverflow](https://stackoverflow.com/) obično sadrži mnogo korisnih primjera koda u Pythonu za mnoge tipične zadatke.



## [Kviz prije lekcije](https://ff-quizzes.netlify.app/en/ds/quiz/12)

## Ciljevi učenja i preduvjeti

Poravnat ćete Series prema indeksu, filtrirati i grupirati DataFrameove, obrađivati vremenski indeksirane brojeve te izdvajati jednostavne supojave pojmova. Osnovno poznavanje Pythona i zahtjevi iz korijenskog direktorija preduvjeti su. Pokrećite bilježnice iz direktorija ove lekcije; koristite lokalne povijesne/sintetičke ulaze prije nego što isprobate neobavezne vanjske podatke.

## Tablični podaci i DataFrameovi

Već ste upoznali tablične podatke kada smo razgovarali o relacijskim bazama podataka. Kada imate puno podataka koji su sadržani u mnogim različitim povezanim tablicama, definitivno ima smisla koristiti SQL za rad s njima. Međutim, postoji mnogo slučajeva kada imamo tablicu podataka i trebamo dobiti neko **razumijevanje** ili **uvid** u te podatke, poput raspodjele, korelacije između vrijednosti i sl. U znanosti o podacima, često trebamo izvršiti neke transformacije izvornog podatka, praćene vizualizacijom. Oba ta koraka lako se mogu napraviti pomoću Pythona.

Postoje dvije najkorisnije knjižnice u Pythonu koje vam mogu pomoći u radu s tabličnim podacima:

* **[Pandas](https://pandas.pydata.org/)** omogućuje manipulaciju tzv. **DataFrameovima**, koji su analogni relacijskim tablicama. Možete imati imenovane stupce i izvoditi različite operacije na redcima, stupcima i DataFrameovima općenito.
* **[Numpy](https://numpy.org/)** je knjižnica za rad s **tenzorima**, tj. višedimenzionalnim **nizovima** (array). Niz sadrži vrijednosti istog temeljnog tipa, i jednostavniji je od DataFramea, ali nudi više matematičkih operacija i stvara manji režijski trošak.

Postoje i druge knjižnice koje biste trebali poznavati:

* **[Matplotlib](https://matplotlib.org/)** je knjižnica koja se koristi za vizualizaciju podataka i crtanje grafova
* **[SciPy](https://www.scipy.org/)** je knjižnica s dodatnim znanstvenim funkcijama. Već smo naišli na ovu knjižnicu kada smo govorili o vjerojatnosti i statistici

Evo komadić koda koji biste obično koristili za uvoz tih knjižnica na početku vašeg Python programa:

```python
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy import stats
``` 

Pandas je usmjeren oko nekoliko osnovnih pojmova.

### Series

**Series** je niz vrijednosti, sličan listi ili numpy nizu. Glavna razlika je da serija također ima **indeks**, i kada na seriji izvodimo operacije (npr., zbrajamo ih), indeks se uzima u obzir. Indeks može biti jednostavan kao redni broj cijelog broja (to je indeks koji se koristi prema zadanim postavkama pri stvaranju serije iz liste ili niza), ili može imati složenu strukturu, kao što je vremenski interval.

> **Napomena**: U pratećem bilježniku [`notebook.ipynb`](notebook.ipynb) nalazi se uvodni Pandas kod. Ovdje samo izlažemo neke primjere, a svakako ste pozvani da proučite cijeli bilježnik.

Razmotrimo primjer: želimo analizirati prodaju našeg mjesta za sladoled. Generirat ćemo niz brojeva prodaje (broj prodanih stavki svaki dan) za neki vremenski period:

```python
start_date = "Jan 1, 2020"
end_date = "Mar 31, 2020"
idx = pd.date_range(start_date,end_date)
print(f"Length of index is {len(idx)}")
items_sold = pd.Series(np.random.randint(25,50,size=len(idx)),index=idx)
items_sold.plot()
```

![Graf vremenske serije](../../../../translated_images/hr/timeseries-1.80de678ab1cf727e.webp)

Sad pretpostavimo da svake sedmice organiziramo zabavu za prijatelje i donosimo dodatnih 10 paketa sladoleda za zabavu. Možemo stvoriti drugu seriju, indeksiranu prema tjednu, da to pokažemo:

```python
additional_items = pd.Series(10,index=pd.date_range(start_date,end_date,freq="W"))
```

Kada zbrojimo dvije serije, dobijemo ukupan broj:

```python
total_items = items_sold.add(additional_items,fill_value=0)
total_items.plot()
```

![Graf vremenske serije](../../../../translated_images/hr/timeseries-2.aae51d575c55181c.webp)

> **Imajte na umu** da `items_sold + additional_items` bi proizvelo `NaN` (*nije broj*) za datume koji nedostaju u `additional_items`. pandas poravnava dvije Series prema njihovim datumskim oznakama. Ovdje `fill_value=0` prikladno je jer tjedni unos znači nula dodatnih paketa, a ne nepoznat broj prodaja.

Kod vremenskih serija također možemo **ponovno uzorkovati** seriju s različitim vremenskim intervalima. Na primjer, pretpostavimo da želimo izračunati prosječnu prodaju mjesečno. Možemo koristiti sljedeći kod:

```python
monthly = total_items.resample("1ME").mean()
ax = monthly.plot(kind='bar')
```

![Mjesečni prosjeci vremenskih serija](../../../../translated_images/hr/timeseries-3.f3147cbc8c624881.webp)

### DataFrame

DataFrame je u biti kolekcija serija s istim indeksom. Možemo kombinirati nekoliko serija u jedan DataFrame:

```python
a = pd.Series(range(1,10))
b = pd.Series(["I","like","to","use","Python","and","Pandas","very","much"],index=range(0,9))
df = pd.DataFrame([a,b])
```

To će stvoriti horizontalnu tablicu poput ove:

|     | 0   | 1    | 2   | 3   | 4      | 5   | 6      | 7    | 8    |
| --- | --- | ---- | --- | --- | ------ | --- | ------ | ---- | ---- |
| 0   | 1   | 2    | 3   | 4   | 5      | 6   | 7      | 8    | 9    |
| 1   | Ja  | volim | koristiti | Python | i | Pandas | jako | puno |

Također možemo koristiti Series kao stupce i navesti imena stupaca pomoću rječnika:

```python
df = pd.DataFrame({ 'A' : a, 'B' : b })
```

To će nam dati tablicu ovakvog izgleda:

|     | A   | B       |
| --- | --- | ------- |
| 0   | 1   | Ja      |
| 1   | 2   | volim   |
| 2   | 3   | koristiti |
| 3   | 4   | Python  |
| 4   | 5   | i       |
| 5   | 6   | Pandas  |
| 6   | 7   | jako    |
| 7   | 8   | puno    |
| 8   | 9   |         |

**Napomena** da ovu strukturu tablice možemo dobiti i transponiranjem prethodne tablice, npr. pisanjem

```python
df = pd.DataFrame([a,b]).T.rename(columns={ 0 : 'A', 1 : 'B' })
```

Ovdje `.T` označava operaciju transponiranja DataFramea, tj. promjenu redaka i stupaca, a `rename` operacija nam omogućava preimenovanje stupaca da odgovaraju prethodnom primjeru.

Evo nekoliko najvažnijih operacija koje možemo izvesti nad DataFrameovima:

**Izbor stupca**. Možemo odabrati pojedinačne stupce pisanjem `df['A']` - ova operacija vraća Series. Također možemo odabrati podskup stupaca u drugi DataFrame pisanjem `df[['B','A']]` - ovo vraća drugi DataFrame.

**Filtriranje** samo određenih redaka prema kriterijima. Na primjer, da ostavimo samo one retke kod kojih je stupac `A` veći od 5, možemo napisati `df[df['A']>5]`.

> **Napomena**: Način na koji filtriranje radi je sljedeći. Izraz `df['A']<5` vraća boolean seriju, koja označava je li izraz `True` ili `False` za svaki element u izvornom nizu `df['A']`. Kad se boolean serija koristi kao indeks, ona vraća podskup redaka u DataFrameu. Stoga nije moguće koristiti proizvoljni Python boolean izraz, na primjer `df[df['A']>5 and df['A']<7]` bilo bi pogrešno. Umjesto toga trebate koristiti posebnu operaciju `&` na boolean serijama, pišući `df[(df['A']>5) & (df['A']<7)]` (*zagrade su važne ovdje*).

**Kreiranje novih izračunljivih stupaca**. Možemo lako stvoriti nove izračunljive stupce za naš DataFrame koristeći intuitivan izraz poput ovog:

```python
df['DivA'] = df['A']-df['A'].mean() 
``` 

Ovaj primjer izračunava odstupanje A od njegove srednje vrijednosti. Ono što se zapravo događa jest da računamo seriju, te zatim dodjeljujemo tu seriju lijevoj strani, stvarajući novi stupac. Stoga ne možemo koristiti operacije koje nisu kompatibilne sa serijama, na primjer, sljedeći kod je pogrešan:

```python
# Pogrešan kod -> df['ADescr'] = "Low" ako je df['A'] < 5, inače "Hi"
df['LenB'] = len(df['B']) # <- Pogrešan rezultat
``` 

Posljednji primjer, iako je sintaktički ispravan, daje nam pogrešan rezultat jer dodjeljuje duljinu serije `B` svim vrijednostima stupca, a ne duljinu pojedinih elemenata kao što smo zamišljali.

Ako trebamo izračunati složene izraze poput ovog, možemo koristiti funkciju `apply`. Zadnji primjer možemo napisati na sljedeći način:

```python
df['LenB'] = df['B'].apply(lambda x : len(x))
# ili
df['LenB'] = df['B'].apply(len)
```

Nakon gore navedenih operacija, dobit ćemo sljedeći DataFrame:

|     | A   | B       | DivA | LenB |
| --- | --- | ------- | ---- | ---- |
| 0   | 1   | Ja      | -4.0 | 1    |
| 1   | 2   | volim   | -3.0 | 4    |
| 2   | 3   | koristiti | -2.0 | 2    |
| 3   | 4   | Python  | -1.0 | 3    |
| 4   | 5   | i       | 0.0  | 1    |
| 5   | 6   | Pandas  | 1.0  | 3    |
| 6   | 7   | jako    | 2.0  | 6    |
| 7   | 8   | puno    | 3.0  | 4    |
| 8   | 9   |         | 4.0  | 4    |

**Odabir redaka prema brojevima** može se napraviti korištenjem konstrukta `iloc`. Na primjer, za odabir prvih 5 redaka iz DataFramea:

```python
df.iloc[:5]
```

**Grupiranje** se često koristi za dobivanje rezultata sličnog *pivot tablicama* u Excelu. Pretpostavimo da želimo izračunati srednju vrijednost stupca `A` za svaki dani broj `LenB`. Zatim možemo grupirati naš DataFrame po `LenB` i pozvati `mean`:

```python
df.groupby(by='LenB')[['A','DivA']].mean()
```

Ako trebamo izračunati srednju vrijednost i broj elemenata u grupi, tada možemo koristiti složeniju funkciju `aggregate`:

```python
df.groupby(by='LenB') \
 .aggregate({ 'DivA' : len, 'A' : lambda x: x.mean() }) \
 .rename(columns={ 'DivA' : 'Count', 'A' : 'Mean'})
```

Ovo nam daje sljedeću tablicu:

| LenB | Count | Mean     |
| ---- | ----- | -------- |
| 1    | 1     | 1.000000 |
| 2    | 1     | 3.000000 |
| 3    | 2     | 5.000000 |
| 4    | 3     | 6.333333 |
| 6    | 2     | 6.000000 |

### Dobivanje podataka

Vidjeli smo kako izgraditi Series i DataFrames iz Python objekata. Podaci mogu dolaziti i iz CSV datoteke. Pokrenite li iz direktorija ove lekcije, učitajte priloženi skup podataka o medu ovako:

```python
df = pd.read_csv('../../data/honey.csv')
```

Vidjet ćemo još primjera učitavanja podataka, uključujući dohvaćanje s vanjskih web stranica, u odjeljku "Izazov"


### Ispisivanje i crtanje

Data Scientist često mora istraživati podatke, stoga je važno moći ih vizualizirati. Kada je DataFrame velik, često želimo samo provjeriti da radimo sve ispravno ispisivanjem prvih nekoliko redaka. To se može napraviti pozivom `df.head()`. Ako to pokrećete iz Jupyter Notebooka, ispisat će DataFrame u lijepom tabličnom obliku.

Također smo vidjeli upotrebu funkcije `plot` za vizualizaciju nekih stupaca. Iako je `plot` vrlo koristan za mnoge zadatke i podržava mnoge različite vrste grafikona preko parametra `kind=`, uvijek možete koristiti sirovu biblioteku `matplotlib` za crtanje nečeg složenijeg. Detaljno ćemo obraditi vizualizaciju podataka u posebnim lekcijama.

Ovaj pregled pokriva najvažnije koncepte Pandas biblioteke, no biblioteka je vrlo bogata i nema ograničenja što sve možete s njom napraviti! Sada primijenimo ovo znanje za rješavanje konkretnog problema.

## 🚀 Izazov 1: Analiza širenja COVID-a

Najprije istražite **povijesne prijavljene slučajeve bolesti COVID-19**, koristeći priloženu snimku Johns Hopkins CSSE-a koja obuhvaća **22. siječnja – 15. lipnja 2020.**. Izvorno [spremište](https://github.com/CSSEGISandData/COVID-19) prestalo je s dnevnim ažuriranjima 10. ožujka 2023. To su prijavljeni brojevi, a ne sve zaraze ni trenutačni nadzor. Bilježnica ispisuje raspon datuma i čita lokalnu tablicu stanovništva, pa zadana analiza funkcionira izvan mreže.

Budući da želimo pokazati kako raditi s podacima, pozivamo vas da otvorite [`notebook-covidspread.ipynb`](notebook-covidspread.ipynb) i pročitate ga od početka do kraja. Također možete izvršavati ćelije i riješiti neke izazove koje smo ostavili za vas na kraju.

![COVID Spread](../../../../translated_images/hr/covidspread.f3d131c4f1d260ab.webp)

> Ako ne znate kako pokrenuti kod u Jupyter Notebooku, pogledajte [ovaj članak](https://soshnikov.com/education/how-to-execute-notebooks-from-github/).

## Rad s nestrukturiranim podacima

Dok podaci vrlo često dolaze u tabličnom obliku, u nekim slučajevima potrebni su nam manje strukturirani podaci, na primjer tekst ili slike. U tom slučaju, da bismo primijenili tehnike obrade podataka koje smo vidjeli gore, trebamo nekako **izvući** strukturirane podatke. Evo nekoliko primjera:

* Izdvajanje ključnih riječi iz teksta i utvrđivanje učestalosti njihova pojavljivanja
* Upotreba neuronskih mreža za izdvajanje informacija o objektima na slici
* Izdvajanje dimenzija slike ili oznaka objekata uz provjeru dopuštenja i nesigurnosti

## 🚀 Izazov 2: Analiza COVID radova

Vježbajte obradu teksta koristeći osam **izmišljenih sažetaka** ugrađenih u bilježnicu. Ovaj mali skup primjera obuhvaćen licencom repozitorija omogućuje ponovljivost zadane vježbe bez potrebe za velikim preuzimanjem. Nije riječ o stvarnom biomedicinskom korpusu i ne može poslužiti kao osnova za preporuke liječenja.

Neobavezni put sa stvarnim podacima koristi povijesni [skup podataka CORD-19](https://github.com/allenai/cord19). Njegovo konačno izdanje bilo je **2. lipnja 2022.**, , s više od milijun indeksiranih radova prema njegovim održavateljima. Nabavite `metadata.csv` iz službenih uputa za izdanje ili s Kagglea (možda je potrebna registracija), pregledajte skup podataka i licence pojedinačnih radova te postavite `CORD19_METADATA` na lokalnu CSV putanju. Zabilježite izvorni URL, datum izdanja, veličinu u bajtovima i sažetak SHA-256. Konačna potpuna arhiva navedena je kao **18,7 GB**; ; izbjegavajte preuzimanje cjelovitih tekstova samo radi dohvaćanja metapodataka. Vanjsko preuzimanje ne odvija se automatski.

Oba puta zahtijevaju `abstract` i `publish_time` stupce. Sažeci koji nedostaju postaju prazan tekst; datumi koji se ne mogu raščlaniti prijavljuju se i izostavljaju iz analiza s datumima, ali ne i iz svih brojanja pojavnica. Bilježnica broji spominjanja cijelih riječi i izrađuje **nenegativnu matricu supojavljivanja dimenzija 11 × 7**. Zajedničko spominjanje nije dokaz da lijek liječi neko stanje; važni su negacija, pristranost objavljivanja i promjene u broju objavljenih radova. Brojanja za siječanj ne brišu se radi zaglađivanja grafikona.

Otvorite [`notebook-papers.ipynb`](notebook-papers.ipynb) i pročitajte ga od početka do kraja. Također možete izvršavati ćelije i riješiti neke izazove koje smo ostavili za vas na kraju.

![Covid Medical Treatment](../../../../translated_images/hr/covidtreat.b2ba59f57ca45fbc.webp)

## Obrada slika

Nedavno su razvijeni vrlo moćni AI modeli koji nam omogućuju razumijevanje slika. Postoji mnogo zadataka koji se mogu riješiti korištenjem unaprijed naučenih neuronskih mreža ili cloud servisa. Neki primjeri uključuju:

* **Klasifikacija slika** dodjeljuje sliku unaprijed definiranoj kategoriji.
* **Detekcija objekata** locira objekte i predviđa njihove kategorije.
* **Detekcija lica** locira lica; razlikuje se od identifikacije osobe i ne utvrđuje njezine emocije, rodni identitet ili dob.

To su neobavezni koncepti, a ne preduvjet za uspostavljanje usluge u oblaku. [Lekcije iz računalnog vida u sklopu tečaja AI za početnike](https://github.com/microsoft/AI-For-Beginners/tree/main/lessons/4-ComputerVision) pružaju dodatni konceptualni put. Ovaj tečaj zadržava klasičnu podatkovnu znanost i Azure Machine Learning za kasnije vježbe u oblaku.

**Napomena o usluzi (pregledano u prosincu 2026.):** Face API-ja [dokumentacija o atributima](https://learn.microsoft.com/en-us/azure/ai-services/face/concept-face-detection) navodi da su mogućnosti prepoznavanja emocija i spola povučene, a mogućnosti povezane s dobi ograničene. Nemojte slijediti starije radionice koje obećavaju neograničeno zaključivanje. Provjerite [aktualni pregled](https://learn.microsoft.com/en-us/azure/ai-services/face/overview-identity) i [pravila o ograničenom pristupu](https://learn.microsoft.com/en-us/legal/cognitive-services/computer-vision/limited-access-identity) prije nego što razmotrite biometrijsku uslugu. Značajke prepoznavanja podliježu uvjetima prihvatljivosti i odobrenja. Pribavite odgovarajući pristanak, svedite zadržavanje podataka na najmanju moguću mjeru i izbjegavajte zaključivati o unutarnjim stanjima ljudi na temelju izgleda.

## Zaključak

Bez obzira imate li već strukturirane ili nestrukturirane podatke, koristeći Python možete izvršiti sve korake vezane uz obradu i razumijevanje podataka. To je vjerojatno najfleksibilniji način obrade podataka, i zato većina data scientista koristi Python kao svoj glavni alat. Dubinsko učenje Pythona dobra je ideja ako ozbiljno pristupate svom Data Science putovanju!

## [Kviz nakon predavanja](https://ff-quizzes.netlify.app/en/ds/quiz/13)

## Pregled i samostalno učenje

**Knjige**

* [Wes McKinney. Python for Data Analysis: Data Wrangling with Pandas, NumPy, and IPython](https://www.amazon.com/gp/product/1491957662)

**Online resursi**

* Službeni [10 minuta do Pandasa](https://pandas.pydata.org/pandas-docs/stable/user_guide/10min.html) vodič
* [Dokumentacija o vizualizaciji u Pandasu](https://pandas.pydata.org/pandas-docs/stable/user_guide/visualization.html)
* [Strojno učenje za početnike: priprema podataka za regresiju](https://github.com/microsoft/ML-For-Beginners/tree/main/2-Regression) povezuje ove tablice i grafikone s klasičnim predviđanjem; riječ je o dodatnom sadržaju, a ne zamjeni za ovu lekciju.

### Postavljanje i referentni rezultati

Koristite korijenski [vodič za instalaciju](../../INSTALLATION.md) i zahtjeve, a zatim pokrenite Pythonove bilježnice iz direktorija ove lekcije. Nijedna bilježnica ne instalira pakete. U osnovnom primjeru grupiranja izričito se odabiru numerički `A` i `DivA` stupci; zbroj broja zapisa po grupama iznosi devet. `ME` predstavlja frekvenciju ponovnog uzorkovanja na kraju mjeseca. Putanje COVID i synthetic-papers ne zahtijevaju mrežnu vezu.

Neobavezna [R bilježnica](R/notebook.ipynb) koristi R kernel i `dplyr`, `ggplot2`, `lubridate`, `xts`, `stringr`, i `repr` pakete. Pokrenite je iz `R`; koristi generirane podatke i nije provjerena pokretanjem Pythona. Instalirajte ovisnosti za R izvan bilježnice prema uputama za svoje R okruženje.

Uz `Rscript` i tih šest paketa koji su već dostupni, pokrenite provjeru bez instalacije iz korijena repozitorija:

```shell
python 2-Working-With-Data/tests/validate_r.py
```

Alat za pokretanje upotrebljava samo standardnu Pythonovu biblioteku za izdvajanje svake ćelije s R-kodom bez izmjena, a zatim poziva `Rscript --vanilla` s direktorijem ove bilježnice `R` kao radnim direktorijem. Provjerava datume prijestupnih godina, 52 dodavanja nedjelje, obradu nedostajućih vrijednosti, mjesečne srednje vrijednosti, grupne srednje vrijednosti/brojeve i pet PDF grafikona na jednoj stranici. Vidljivi ggplot izrazi izričito se ispisuju, što odgovara načinu prikaza bilježnice. Nikad ne rješava zadatke, ne instalira pakete ni ne uređuje bilježnicu.

Artefakti se pohranjuju u jedinstvenom direktoriju ispod `2-Working-With-Data/tests/artifacts`; upotrijebite `--output-dir <directory>` za odabir drugog korijenskog direktorija za artefakte. Ako R ili paketi nedostaju, rezultat je **BLOKIRANO** s nenultim izlaznim statusom, a ne uspjeh. Izvršavanje ima vremensko ograničenje od 180 sekundi. Strukturni testovi mogu se pokrenuti bez R-a pomoću `python -m unittest discover -s 2-Working-With-Data/tests -p test_r_runner.py -v`, ali oni **ne** dokazuju da se primjeri u R-u izvršavaju.

**Učenje Pythona**

* [Nauči Python na zabavan način s Turtle Grafikom i Fraktalima](https://github.com/shwars/pycourse)
* [Prvi koraci s Pythonom](https://docs.microsoft.com/learn/paths/python-first-steps/?WT.mc_id=academic-77958-bethanycheum) Learning Path na [Microsoft Learn](http://learn.microsoft.com/?WT.mc_id=academic-77958-bethanycheum)

## Zadatak

[Izvedite detaljniju analizu podataka za gornje izazove](assignment.md)

## Zasluge

Ovu lekciju je s ljubavlju napisao [Dmitry Soshnikov](http://soshnikov.com)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->