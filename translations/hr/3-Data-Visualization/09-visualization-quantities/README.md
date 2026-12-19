# Vizualizacija količina

|![ Sketchnote izradio/la [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/hr/09-Visualizing-Quantities.5c846edd805a5238.webp)|
|:---:|
| Vizualizacija količina – _Sketchnote izradio/la [@nitya](https://twitter.com/nitya)_ |

U ovoj ćete lekciji upotrijebiti Python za usporedbu mjerenja i prebrojavanje kategorija u skupu podataka o vrstama ptica u Minnesoti. Svaki od 443 retka opisuje jednu vrstu, a ne pojedinu pticu ili popis populacije. Istražit ćete i sumnjiva mjerenja umjesto da pretpostavite kako je pripremljeni skup podataka bez pogrešaka.

## [Kviz prije predavanja](https://ff-quizzes.netlify.app/en/ds/quiz/16)

## Promatranje raspona krila pomoću Matplotliba

Izvrsna biblioteka za izradu jednostavnih i složenih dijagrama i grafikona raznih vrsta jest [Matplotlib](https://matplotlib.org/stable/index.html). Općenito, postupak prikazivanja podataka pomoću tih biblioteka obuhvaća prepoznavanje dijelova podatkovnog okvira koje želite obraditi, izvođenje potrebnih transformacija tih podataka, dodjeljivanje vrijednosti osi x i y, odabir vrste grafikona te njegovo prikazivanje. Matplotlib nudi velik izbor vizualizacija, no u ovoj ćemo se lekciji usredotočiti na one najprikladnije za prikazivanje količina: linijske grafikone, raspršene dijagrame i stupčaste grafikone.

> ✅ Odaberite grafikon koji najbolje odgovara strukturi podataka i priči koju želite ispričati. 
>
> - Za analizu trendova tijekom vremena: linijski grafikon
> - Za usporedbu vrijednosti kategorija: trakasti ili stupčasti grafikon
> - Za prikaz odnosa dijelova prema cjelini: tortni grafikon
> - Za prikaz brojčane distribucije: histogram ili okvirni dijagram
> - Za prikaz odnosa između dvaju mjerenja: raspršeni dijagram

Ako imate skup podataka i želite saznati kolika je zastupljenost neke stavke, jedan od prvih koraka jest pregled njezinih vrijednosti. 

✅ Za Matplotlib su dostupni vrlo dobri „podsjetnici” [ovdje](https://matplotlib.org/cheatsheets/cheatsheets.pdf).

## Izradite linijski grafikon vrijednosti raspona krila ptica

Otvorite `notebook.ipynb` datoteku u korijenskoj mapi mape ove lekcije i dodajte ćeliju.

> Napomena: podaci su pohranjeni u korijenskoj mapi ovog repozitorija, u mapi `/data` .

```python
import pandas as pd
import matplotlib.pyplot as plt
birds = pd.read_csv('../../data/birds.csv')
birds.head()
```

Ovi su podaci mješavina teksta i brojeva:


|      | Name                         | ScientificName         | Category              | Order        | Family   | Genus       | ConservationStatus | MinLength | MaxLength | MinBodyMass | MaxBodyMass | MinWingspan | MaxWingspan |
| ---: | :--------------------------- | :--------------------- | :-------------------- | :----------- | :------- | :---------- | :----------------- | --------: | --------: | ----------: | ----------: | ----------: | ----------: |
|    0 | Crnotrbi zviždak | Dendrocygna autumnalis | Patke/Guske/Vodene ptice | Anseriformes | Anatidae | Dendrocygna | LC                 |        47 |        56 |         652 |        1020 |          76 |          94 |
|    1 | Smeđi zviždak       | Dendrocygna bicolor    | Patke/Guske/Vodene ptice | Anseriformes | Anatidae | Dendrocygna | LC                 |        45 |        53 |         712 |        1050 |          85 |          93 |
|    2 | Snježna guska                   | Anser caerulescens     | Patke/Guske/Vodene ptice | Anseriformes | Anatidae | Anser       | LC                 |        64 |        79 |        2050 |        4050 |         135 |         165 |
|    3 | Rossova guska                 | Anser rossii           | Patke/Guske/Vodene ptice | Anseriformes | Anatidae | Anser       | LC                 |      57.3 |        64 |        1066 |        1567 |         113 |         116 |
|    4 | Velika bijeločela guska  | Anser albifrons        | Patke/Guske/Vodene ptice | Anseriformes | Anatidae | Anser       | LC                 |        64 |        81 |        1930 |        3310 |         130 |         165 |

Prikažimo vrijednosti najvećeg raspona krila. Ova prva linija povezuje retke redoslijedom kojim su navedeni u skupu podataka, a ne kronološki: spojni segmenti služe samo za demonstraciju crtanja i ne predstavljaju dokaz trenda. Duljine i rasponi krila izraženi su u centimetrima (cm), a masa tijela u gramima (g), a sumnjive vrijednosti istražit ćemo u nastavku.

```python
wingspan = birds['MaxWingspan'] 
wingspan.plot()
```

![Najveći raspon krila](../../../../translated_images/hr/max-wingspan-02.e79fd847b2640b89.webp)

Što odmah primjećujete? Čini se da postoji barem jedna odstupajuća vrijednost – raspon krila prilično je velik! Raspon krila od 2300 centimetara jednak je 23 metra – lutaju li Minnesotom pterodaktili? Istražimo.

Ta neobična mjerenja mogli biste pronaći sortiranjem u Excelu. Ovdje ih nastavite istraživati izravno na grafikonu; nemojte ih ispravljati bez provjere izvora i mjernih jedinica.

Dodajte oznake osi x kako biste prikazali o kakvim je pticama riječ:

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

![raspon krila s oznakama](../../../../translated_images/hr/max-wingspan-labels-02.aa90e826ca49a9d1.webp)

Čak i kada su oznake zakrenute za 45 stupnjeva, ima ih previše da bi se mogle pročitati. Pokušajmo drukčije: označimo samo odstupajuće vrijednosti i smjestimo oznake unutar grafikona. Za više prostora za oznake možete upotrijebiti raspršeni dijagram:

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

Što se ovdje događa? Upotrijebili ste `tick_params` kako biste sakrili oznake pri dnu, a zatim napravili petlju preko skupa podataka o pticama. Crtajući grafikon malim plavim kružnim točkama pomoću `bo`, provjerili ste ima li koja ptica najveći raspon krila veći od 500 te, ako ima, prikazali njezinu oznaku pokraj točke. Oznake ste malo pomaknuli uz os y (`y * (1 - 0.05)`) i kao oznaku upotrijebili ime ptice.

Što ste otkrili?

![odstupajuće vrijednosti](../../../../translated_images/hr/labeled-wingspan-02.6110e2d2401cd523.webp)

## Filtrirajte podatke

Za bjeloglavog orla i stepskog sokola zabilježeni su neuobičajeno veliki rasponi krila. **Odstupajuća vrijednost** vrijednost je koja se znatno razlikuje od većine ostalih; može biti posljedica nepodudaranja mjernih jedinica, pogreške pri bilježenju ili stvarnog opažanja. Sam grafikon ne može nam reći o čemu je riječ. Radi usporedbe nacrtajte grafikon na kojem su ove dvije vrste privremeno izostavljene:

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

Ovaj grafikon privremeno izostavlja dva sumnjiva raspona krila; ne mijenja `birds`. Prije ispravljanja mjerenja provjerite mjerne jedinice u izvoru. Zadržite sve ptice pri brojanju i analizi duljina, na koje ti rasponi krila ne utječu.

![raspršeni dijagram raspona krila](../../../../translated_images/hr/scatterplot-wingspan-02.1c33790094ce36a7.webp)

Sada kada je preostale raspone krila lakše usporediti, vratite se na cijeli skup podataka kako biste istražili druga pitanja.

Iako linijski grafikoni i raspršeni dijagrami mogu prikazati informacije o vrijednostima podataka i njihovim distribucijama, želimo razmotriti vrijednosti svojstvene ovom skupu podataka. Možete izraditi vizualizacije kojima ćete odgovoriti na sljedeća pitanja o količinama:

> - Koliko navedenih vrsta pripada svakoj kategoriji ptica?
> - Koliko navedenih vrsta ima svaki zabilježeni status očuvanosti?
> - Koliko navedenih vrsta pripada svakom rodu ili redu (skupinama biološke klasifikacije)?

## Istražite stupčaste grafikone

Stupčasti su grafikoni praktični kada želite prikazati skupine podataka. Istražimo kategorije ptica u ovom skupu podataka kako bismo vidjeli koja je najzastupljenija po broju vrsta.

U datoteci bilježnice izradite jednostavan stupčasti grafikon.

✅ Za prebrojavanje kategorija upotrijebite zapise o svih 443 vrste. Sumnjiv raspon krila ne čini kategoriju vrste nevaljanom.

Odaberite količinu s jednom jasnom mjernom jedinicom. Prebrojite vrste u svakoj kategoriji umjesto da zbrajate duljine i mase, koje nema smisla zbrajati:

```python
category_count = birds['Category'].value_counts()
category_count.plot.bar(title='Birds of Minnesota', ylabel='Number of species')

```

Na vodoravnoj osi nagomilalo se mnogo naziva kategorija. Okrenite stupce vodoravno kako bi se oznake lakše čitale, a brojevi ostali nepromijenjeni.

✅ Primijetite da Pandas upotrebljavate za upravljanje podacima, a zatim crtanje grafikona prepuštate Matplotlibu.

Budući da ima mnogo kategorija, postavite njihove oznake na okomitu os i upotrijebite vodoravne stupce:

```python
category_count = birds['Category'].value_counts()
plt.rcParams['figure.figsize'] = [6, 12]
category_count.plot.barh(xlabel='Number of species', ylabel='Category')
```

![kategorija i duljina](../../../../translated_images/hr/category-counts-02.0b9a0a4de42275ae.webp)

Kategorija pataka,/gusaka/i vodenih ptica ima najviše navedenih vrsta: 45. To ne znači da u Minnesoti ima najviše pojedinačnih ptica iz te kategorije; skup podataka ne mjeri brojnost. Uz grafikon dodajte tablicu s brojem vrsta u svakoj kategoriji kako bi čitatelji mogli pronaći točne vrijednosti bez oslanjanja na sliku.

✅ Pokušajte prebrojiti i druge vrijednosti u ovom skupu podataka. Iznenađuje li vas nešto?

## Usporedba podataka

Možete isprobati različite usporedbe grupiranih podataka izradom novih osi. Usporedite MaxLength ptice prema njezinoj kategoriji:

```python
lengths = birds.groupby('Category').agg(MinLength=('MinLength', 'min'),
                                       MaxLength=('MaxLength', 'max'))
plt.barh(y=lengths.index, width=lengths['MaxLength'])
plt.xlabel('Maximum length (cm)')
plt.rcParams['figure.figsize'] = [6, 12]
plt.show()
```

![usporedba podataka](../../../../translated_images/hr/category-length-02.7304bf519375c980.webp)

Usporedite vrijednosti s onim što očekujete za ove ptice, ali prije prihvaćanja rezultata provjerite tablicu. To što grafikon izgleda uvjerljivo ne dokazuje da su mjerenja u njemu točna.

Možete izraditi zanimljivije stupčaste grafikone preklapanjem podataka. Preklopimo minimalnu i maksimalnu duljinu za pojedinu kategoriju ptica:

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

Za svaku kategoriju prikazan je jedan stupac za najveću maksimalnu duljinu, a drugi za najmanju minimalnu duljinu. Te se krajnje vrijednosti mogu odnositi na različite vrste, pa razlika između njih ne predstavlja raspon rasta pojedine ptice. Starije slike prikazuju prethodne verzije; upotrijebite izričito agregiranje i legendu iz trenutačnog koda.

![preklopljene vrijednosti](../../../../translated_images/hr/superimposed-02.f03058536baeb2ed.webp)

## 🚀 Izazov

Ovaj skup podataka o pticama sadrži mnoštvo informacija o različitim vrstama ptica u određenom ekosustavu. Potražite na internetu druge skupove podataka o pticama. Vježbajte izradu grafikona i dijagrama o tim pticama kako biste otkrili činjenice koje niste znali.

## [Kviz nakon predavanja](https://ff-quizzes.netlify.app/en/ds/quiz/17)

## Ponavljanje i samostalno učenje

U ovoj prvoj lekciji saznali ste kako Matplotlibom vizualizirati količine. Istražite druge načine upotrebe skupova podataka za vizualizaciju. [Plotly](https://github.com/plotly/plotly.py) jedna je od biblioteka koju nećemo obrađivati u ovim lekcijama, pa pogledajte što nudi.

## Zadatak

[Linije, raspršeni dijagrami i stupci](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->