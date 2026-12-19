# Lyhyt johdatus tilastotieteeseen ja todennäköisyyteen

|![ Luonnosmuistiinpanon teki [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/fi/04-Statistics-Probability.cfc569d84a9f1867.webp)|
|:---:|
| Tilastotiede ja todennäköisyys – _Luonnosmuistiinpanon teki [@nitya](https://twitter.com/nitya)_ |

Todennäköisyysteoria ja tilastotiede ovat kaksi läheisesti toisiinsa liittyvää matematiikan alaa, joilla on suuri merkitys datatieteessä. Dataa voi käsitellä tuntematta matematiikkaa syvällisesti, mutta ainakin joidenkin peruskäsitteiden tuntemisesta on silti hyötyä. Tässä esittelemme lyhyesti aihetta, jotta pääset alkuun.

[![Johdantovideo](../../../../translated_images/fi/video-prob-and-stats.e4282e5efa2f2543.webp)](https://youtu.be/Z5Zy85g4Yjw)


## Oppimistavoitteet ja esitiedot

Käytä keskiarvoja ja kuvaajia datan tiivistämiseen, tulkitse luottamusvälejä ja p-arvoja huolellisesti ja erota lineaarinen korrelaatio syy-yhteydestä. Oppitunnin 03 ja peruslaskutoimitusten tuntemus riittää tekstin lukemiseen. Python-harjoituksia varten noudata juurihakemiston [asennusohjetta](../../INSTALLATION.md) ja suorita tämän hakemiston päämuistikirja (tehtävän malliratkaisua osoitteesta `solution`).

## [Ennakkotietovisa](https://ff-quizzes.netlify.app/en/ds/quiz/6)

## Todennäköisyys ja satunnaismuuttujat

**Todennäköisyys** on luku väliltä 0–1, joka ilmaisee, kuinka todennäköinen **tapahtuma** on. Se määritellään suotuisten tulosten lukumääränä (eli niiden tulosten, jotka johtavat tapahtumaan), jaettuna kaikkien tulosten lukumäärällä, kun oletetaan, että kaikki tulokset ovat yhtä todennäköisiä. Esimerkiksi noppaa heitettäessä parillisen luvun saamisen todennäköisyys on 3/6 = 0.5.

Tapahtumista puhuessamme käytämme käsitettä **satunnaismuuttuja**. Esimerkiksi noppaa heitettäessä saadun luvun esittävä satunnaismuuttuja voi saada arvoja väliltä 1–6. Lukujen 1–6 joukkoa kutsutaan **perusjoukoksi**. Voimme puhua todennäköisyydestä, että satunnaismuuttuja saa tietyn arvon, esimerkiksi P(X=3)=1/6.

Edellisen esimerkin satunnaismuuttujaa kutsutaan **diskreetiksi**, koska sen perusjoukko on numeroituva eli siinä on erillisiä arvoja, jotka voidaan luetella. Joskus perusjoukkona on jokin reaalilukujen väli tai kaikkien reaalilukujen joukko. Tällaisia muuttujia kutsutaan **jatkuviksi**. Hyvä esimerkki on bussin saapumisaika.

## Todennäköisyysjakauma

Diskreettien satunnaismuuttujien tapauksessa kunkin tapahtuman todennäköisyys on helppo kuvata funktiolla P(X). Jokaiselle arvolle *s* perusjoukosta *S* se antaa luvun väliltä 0–1 siten, että kaikkien P:n arvojen summa(X=s) kaikille tapahtumille on 1.

Tunnetuin diskreetti jakauma on **tasajakauma**, jossa perusjoukossa on N alkiota ja kunkin alkion todennäköisyys on 1/N. 

Jatkuvan muuttujan todennäköisyysjakauman kuvaaminen on vaikeampaa, sillä sen arvot voivat olla jollakin välillä [a,b]tai kaikkien reaalilukujen joukossa &Ropf;. Tarkastellaan bussin saapumisaikaa. Jokaisen täsmällisen saapumisajan *t*, todennäköisyys on 0, sillä bussi ei saavu täsmälleen juuri sillä hetkellä!

> Nyt tiedät, että nollatodennäköiset tapahtumat toteutuvat – ja vieläpä usein! ainakin aina bussin saapuessa!

Voimme puhua vain siitä, kuinka todennäköisesti muuttuja saa arvon tietyltä väliltä, esimerkiksi P(t<sub>1</sub>&le;X&lt;t<sub>2</sub>). Tässä tapauksessa todennäköisyysjakaumaa kuvataan **todennäköisyystiheysfunktiolla** p(x), siten että

![P(t_1\le X<t_2)=\int_{t_1}^{t_2}p(x)dx](../../../../translated_images/fi/probability-density.a8aad29f17a14afb.webp)
  
Jatkuvaa tasajakaumaa vastaa **jatkuva tasajakauma**, joka määritellään äärellisellä välillä. Todennäköisyys sille, että X:n arvo osuu pituudeltaan l:n mittaiselle välille, on verrannollinen l:ään ja kasvaa arvoon 1 asti.

Toinen tärkeä jakauma on **normaalijakauma**, jota käsittelemme tarkemmin jäljempänä.

## Keskiarvo, varianssi ja keskihajonta

Oletetaan, että havaitsemme n satunnaismuuttujan X arvoa: x<sub>1</sub>, x<sub>2</sub>, ..., x<sub>n</sub>. Niiden **keskiarvo** (eli **aritmeettinen keskiarvo**) on (x<sub>1</sub>+x<sub>2</sub>+...+x<sub>n</sub>)/n. Perusjoukon keskiarvoa kutsutaan myös **odotusarvoksi**, ja merkitään **E**(X). Sopivien otantaoletusten vallitessa otoskeskiarvo lähestyy tätä odotusarvoa otoskoon kasvaessa; palaamme näihin oletuksiin suurten lukujen lauseen yhteydessä.

> Voidaan osoittaa, että missä tahansa diskreetissä jakaumassa, jonka arvot ovat {x<sub>1</sub>, x<sub>2</sub>, ..., x<sub>N</sub>} ja niitä vastaavat todennäköisyydet p<sub>1</sub>, p<sub>2</sub>, ..., p<sub>N</sub>, odotusarvo on E(X)=x<sub>1</sub>p<sub>1</sub>+x<sub>2</sub>p<sub>2</sub>+...+x<sub>N</sub>p<sub>N</sub>.

Arvojen hajonnan selvittämiseksi voimme laskea varianssin &sigma;<sup>2</sup> = &sum;(x<sub>i</sub> - &mu;)<sup>2</sup>/n, missä &mu; on lukujonon keskiarvo. Tätä arvoa &sigma; kutsutaan **keskihajonnaksi**, ja arvoa &sigma;<sup>2</sup> kutsutaan **varianssiksi**.

Tämä kaava kuvaa havaittujen arvojen varianssia (NumPyn oletus); kun perusjoukon varianssia estimoidaan otoksen perusteella, käytä otosvarianssia, jonka nimittäjä on `n - 1`pandas `var()` ja `std()` käyttävät oletusarvoisesti tätä käytäntöä. Varianssin yksikkö on yksikkö toiseen potenssiin korotettuna, kun taas keskihajonnan yksikkö on alkuperäinen yksikkö.

## Tyyppiarvo, mediaani ja kvartiilit

Joskus keskiarvo ei kuvaa riittävästi "tyypillistä" arvoa: muutama poikkeuksellisen suuri tai pieni havainto voi muuttaa sitä huomattavasti. **Mediaani** on järjestettyjen arvojen keskimmäinen arvo; jos havaintoja on parillinen määrä, laskemme yleensä kahden keskimmäisen arvon keskiarvon. Vähintään puolet havainnoista on mediaanin suuruisia tai sitä pienempiä ja vähintään puolet sen suuruisia tai suurempia, myös tasatilanteissa.

Datan jakauman ymmärtämiseksi on hyödyllistä tarkastella **kvartiileja**:

* Ensimmäinen kvartiili eli Q1 on arvo, jota pienempiä on 25 % datan arvoista
* Kolmas kvartiili eli Q3 on arvo, jota pienempiä on 75 % datan arvoista

Mediaanin ja kvartiilien välistä suhdetta voidaan havainnollistaa kuvaajalla, jota kutsutaan **laatikkokaavioksi**:

<img src="../../../../translated_images/fi/boxplot_explanation.4039b7de08780fd4.webp" alt="Box Plot Explanation" width="50%">

Tässä lasketaan myös **kvartiiliväli** IQR=Q3-Q1 sekä niin sanotut **poikkeavat havainnot** eli arvot, jotka jäävät rajojen [Q1-1.5*IQR,Q3+1.5*IQR].

ulkopuolelle **Tyyppiarvo** on useimmin esiintyvä arvo, ja se on hyödyllinen luokitteluasteikollisille tiedoille, kuten lempiväreille. Jos punainen koodataan arvolla 1 ja sininen arvolla 2, koodien keskiarvo ei kuvaa mielekästä lempiväriä; koodit ovat mielivaltaisia tunnisteita. Tyyppiarvo on suosituin väri. Jos kaksi tai useampi väri saa yhtä suuren suurimman lukumäärän, tyyppiarvoja on useita.

## Todellisen maailman data

Todellista dataa analysoitaessa se ei usein ole varsinaisesti satunnaismuuttujia, koska emme tee kokeita, joiden tulos ei ole tiedossa etukäteen. Tarkastellaan esimerkiksi baseball-joukkueen pelaajia ja heidän kehoonsa liittyviä tietojaan, kuten pituutta, painoa ja ikää. Nämä luvut eivät ole täsmälleen satunnaisia, mutta voimme silti soveltaa samoja matemaattisia käsitteitä. Esimerkiksi ihmisten painojen jonoa voidaan käsitellä satunnaismuuttujasta saatujen arvojen jonona. Alla on oikeiden baseball-pelaajien painojen jono, joka on peräisin lähteestä [Major League Baseball](http://mlb.mlb.com/index.jsp), ja otettu [tästä aineistosta](http://wiki.stat.ucla.edu/socr/index.php/SOCR_Data_MLB_HeightsWeights) (tarkastelun helpottamiseksi näytetään vain ensimmäiset 20 arvoa):

```text
[180.0, 215.0, 210.0, 210.0, 188.0, 176.0, 209.0, 200.0, 231.0, 180.0, 188.0, 180.0, 185.0, 160.0, 180.0, 185.0, 197.0, 189.0, 185.0, 219.0]
```

> **Huomautus**: Esimerkkiin tämän aineiston käsittelystä voit tutustua [oheisessa muistikirjassa](notebook.ipynb). Oppitunnin aikana on myös useita tehtäviä, joita voit ratkaista lisäämällä koodia kyseiseen muistikirjaan. Jos et ole varma, miten dataa käsitellään, älä huoli – palaamme myöhemmin datan käsittelyyn Pythonilla. Jos et tiedä, miten Jupyter Notebookissa suoritetaan koodia, tutustu [tähän artikkeliin](https://soshnikov.com/education/how-to-execute-notebooks-from-github/).

Tässä laatikkokaaviossa näkyvät aineistomme keskiarvo, mediaani ja kvartiilit:

![Painon laatikkokaavio](../../../../translated_images/fi/weight-boxplot.1dbab1c03af26f8a.webp)

Koska aineistossamme on tietoja pelaajien eri **pelipaikoista**, voimme piirtää laatikkokaavion myös pelipaikoittain. Näin saamme käsityksen siitä, miten parametrien arvot eroavat pelipaikkojen välillä. Tarkastelemme tällä kertaa pituutta:

![Pelipaikoittainen laatikkokaavio](../../../../translated_images/fi/boxplot_byrole.036b27a1c3f52d42.webp)

Kuvaaja viittaa siihen, että tässä otoksessa ykköspesän pelaajat ovat keskimäärin pidempiä kuin kakkospesän pelaajat. Myöhemmin testaamme eron muodollisemmin ja tuomme samalla esiin vertailun oletukset ja rajoitukset.

> Todennäköisyysmalli voi auttaa meitä päättelemään havaintojen perusteella, mutta meidän on huomioitava, miten data on kerätty. Havainnot voivat olla riippuvaisia toisistaan tai epäedustavia. Tilastollisen menetelmän käyttö ei itsessään tee ennusteesta luotettavaa.

Aineiston jakaumaa voi tarkastella piirtämällä kaavion, jota kutsutaan **histogrammiksi**. X-akselilla on eri painovälit (eli niin sanotut **luokat**), ja pystyakseli näyttää, kuinka monta kertaa satunnaismuuttujan otos osui tietylle välille. 

![Todellisen maailman datan histogrammi](../../../../translated_images/fi/weight-histogram.bfd00caf7fc30b14.webp)

Tästä histogrammista näet, että kaikki arvot keskittyvät tietyn keskimääräisen painon ympärille ja että mitä kauemmas siitä mennään, sitä harvemmin kyseisen suuruisia painoja esiintyy. Toisin sanoen baseball-pelaajan paino poikkeaa hyvin epätodennäköisesti huomattavasti keskipainosta. Painojen varianssi kertoo, kuinka paljon painot todennäköisesti poikkeavat keskiarvosta.

> Toisen perusjoukon, kuten yliopisto-opiskelijoiden, keskiarvo, varianssi **ja muoto**. Baseball-pelaajilla koulutettu malli ei automaattisesti sovellu kyseiseen perusjoukkoon. Siksi on tärkeää tarkastella, ketkä ovat edustettuina aineistossa.
>
## Normaalijakauma

Edellä näkemämme painojen jakauma on hyvin tyypillinen, ja monet todellisen maailman mittaukset noudattavat samanlaista jakaumaa, mutta niiden keskiarvo ja varianssi voivat olla erilaisia. Tätä jakaumaa kutsutaan **normaalijakaumaksi**, ja sillä on erittäin tärkeä asema tilastotieteessä.

Normaalijakauma on hyödyllinen approksimaatio joillekin mittauksille, mutta kaikki mittaukset eivät noudata sitä. Kun approksimaation sopivuus on tarkistettu, voimme simuloida painoja havaittua keskiarvoa ja keskihajontaa käyttäen:

```python
samples = np.random.normal(mean,std,1000)
``` 

Jos piirrämme luotujen otosten histogrammin, näemme hyvin samanlaisen kuvan kuin yllä. Jos kasvatamme otoskokoa ja luokkien määrää, voimme luoda ideaalista normaalijakaumaa tarkemmin muistuttavan kuvan:

![Normaalijakauma, keskiarvo=0 ja keskihajonta=1](../../../../translated_images/fi/normal-histogram.dfae0d67c202137d.webp)

*Normaalijakauma, keskiarvo=0 ja keskihajonta=1*

## Luottamusvälit

Baseball-pelaajien painoista puhuessamme oletamme, että on olemassa jokin **satunnaismuuttuja W** joka vastaa kaikkien baseball-pelaajien painojen ideaalista todennäköisyysjakaumaa (niin sanotussa **perusjoukossa**). Painojen jono vastaa osajoukkoa kaikista baseball-pelaajista, ja tätä joukkoa kutsumme **otokseksi**. Mielenkiintoinen kysymys on, voimmeko tuntea W:n jakauman parametrit eli perusjoukon keskiarvon ja varianssin?

Yksinkertaisin vastaus olisi laskea otoksemme keskiarvo ja varianssi. Satunnaisotos ei kuitenkaan välttämättä edusta koko perusjoukkoa tarkasti. Siksi on mielekästä puhua **luottamusvälistä**.

> 95 %:n **luottamusväli** muodostetaan menetelmällä, joka oletustensa vallitessa sisältäisi kiinteän perusjoukon keskiarvon noin 95 prosentissa toisistaan riippumattomista toistetuista otoksista. Se ei tarkoita, että 95 % pelaajista osuisi välille tai että jo lasketun välin todennäköisyys sisältää keskiarvon olisi 95 %.

Toistetuissa otoksissa otoskeskiarvo ja luottamusvälin päätepisteet vaihtelevat; perusjoukon keskiarvo &mu; ei vaihtele. Tarvitaan edustava otantamenetelmä ja asianmukaiset riippumattomuusoletukset. Kapea väli ei korjaa otannan vinoutta.

Muistikirjassa käytetään **Studentin t-luottamusväliä**. Riippumattomista normaalijakautuneista havainnoista laskettu standardoitu otoskeskiarvo noudattaa arvioitua keskihajontaa käytettäessä Studentin t-jakaumaa. Muissa perusjoukoissa kyse voi olla approksimaatiosta; tarkastele otoskokoa, vinoutta ja riippuvuuksia.

> **Mielenkiintoinen tieto**: Studentin jakauma on nimetty matemaatikko William Sealy Gossetin mukaan. Hän julkaisi artikkelinsa salanimellä ”Student”. Gosset työskenteli Guinnessin panimossa, ja erään version mukaan työnantaja ei halunnut suuren yleisön tietävän, että raaka-aineiden laadun määrittämiseen käytettiin tilastollisia testejä.

positiivinen `(1+p)/2` Studentin t-jakauman kvantiili, jonka `n-1` vapausastetta. Väli on X&pm;A*D/&radic;n, jossa X on otoskeskiarvo ja D otoskeskihajonta.

> **Huomautus**: Jätämme myös käsittelemättä tärkeän käsitteen [vapausasteet](https://en.wikipedia.org/wiki/Degrees_of_freedom_(statistics)), joka on tärkeä Studentin jakauman yhteydessä. Voit perehtyä tähän käsitteeseen syvemmin tutustumalla kattavampiin tilastotieteen kirjoihin.

Esimerkki painojen ja pituuksien luottamusvälin laskemisesta on annettu [oheisissa muistikirjoissa](notebook.ipynb).

| p | Painon keskiarvo |
|-----|-----------|
| 0.85 | 201.69±0.94 |
| 0.90 | 201.69±1.08 |
| 0.95 | 201.69±1.28 |

Painot ovat paunoina ja pituudet tuumina. TSV-tiedostossa on tallennettu **pituus ennen painoa**. Jätämme yhden puuttuvan painoarvon pois sen sijaan, että keksisimme arvon edellisen pelaajan perusteella; näihin väleihin sisältyy 1 033 havaittua painoarvoa.

Huomaa, että mitä suurempi luottamustodennäköisyys on, sitä leveämpi luottamusväli on. 

## Hypoteesien testaus 

Baseball-pelaajien aineistossamme on eri pelipaikkoja, jotka voidaan tiivistää alla olevaan taulukkoon (katso [oheisesta muistikirjasta](notebook.ipynb) miten tämä taulukko voidaan laskea):

| Pelipaikka | Pituus | Paino | Lukumäärä |
|------|--------|--------|-------|
| Catcher | 72.723684 | 204.328947 | 76 |
| Designated_Hitter | 74.222222 | 220.888889 | 18 |
| First_Baseman | 74.000000 | 213.109091 | 55 |
| Outfielder | 73.010309 | 199.113402 | 194 |
| Relief_Pitcher | 74.374603 | 203.517460 | 315 |
| Second_Baseman | 71.362069 | 184.344828 | 58 |
| Shortstop | 71.903846 | 182.923077 | 52 |
| Starting_Pitcher | 74.719457 | 205.163636 | 221 |
| Third_Baseman | 73.044444 | 200.955556 | 45 |

Voimme huomata, että ykkösvahtien keskipituus on suurempi kuin kakkosvahtien. Siksi voimme olla taipuvaisia päättelemään, että **ykkösvahdit ovat pidempiä kuin kakkosvahdit**.

> Tätä väitettä kutsutaan **hypoteesiksi**, koska emme tiedä, onko asia todella niin.

Tämän päätelmän tekeminen ei kuitenkaan ole aina yksiselitteistä. Edellä käydyn tarkastelun perusteella tiedämme, että kuhunkin keskiarvoon liittyy luottamusväli, joten tämä ero voi olla pelkkää tilastollista virhettä. Tarvitsemme muodollisemman tavan hypoteesimme testaamiseen.

Lasketaan erikseen ykkös- ja kakkosvahtien pituuksien luottamusvälit:

| Luottamustaso | Ykkösvahdit | Kakkosvahdit |
|------------|---------------|----------------|
| 0.85 | 73.62..74.38 | 71.04..71.69 |
| 0.90 | 73.56..74.44 | 70.99..71.73 |
| 0.95 | 73.47..74.53 | 70.92..71.81 |

Esitetyt välit eivät mene päällekkäin, mikä viittaa eroon. Erillisten välien vertailu ei ole sama asia kuin eron testaaminen, eikä kumpikaan tapa todista väitettä jokaisesta pelaajasta tai koko perusjoukosta.

Muodollisemmin ilmaistuna ratkaistavana ongelmana on selvittää, ovatko **kaksi todennäköisyysjakaumaa samoja**, tai onko niillä ainakin samat parametrit. Testiin on käytettävä eri menetelmiä jakauman mukaan. Jos tiedämme jakaumien olevan normaalijakaumia, voimme käyttää **[Studentin t-testiä](https://en.wikipedia.org/wiki/Student%27s_t-test)**. 

Käytämme tässä **Welchin kahden otoksen t-testiä**, joka ei edellytä perusjoukkojen varianssien olevan yhtä suuret. Sen nollahypoteesina on, että perusjoukkojen keskimääräiset pituudet ovat samat. T-testisuure ilmaisee havaitun keskiarvoeron suhteessa sen arvioituun keskivirheeseen.

SciPyn funktio `ttest_ind(..., equal_var=False)` palauttaa t-testisuureen ja kaksisuuntaisen p-arvon. P-arvo ilmaisee todennäköisyyden, **kun nollahypoteesi ja testin oletukset oletetaan paikkansapitäviksi,**, saada vähintään yhtä äärimmäinen tulos kuin havaittu. Se ei ole todennäköisyys sille, että nollahypoteesi on tosi. Valitse merkitsevyystaso ennen testausta ja ilmoita p-arvon lisäksi ero tuumina.

Esimerkiksi ykkös- ja kakkosvahtien pituuksien vertailu antaa seuraavat tulokset: 

```python
from scipy.stats import ttest_ind

tval, pval = ttest_ind(df.loc[df['Role']=='First_Baseman',['Height']], df.loc[df['Role']=='Second_Baseman',['Height']],equal_var=False)
print(f"T-value = {tval[0]:.2f}\nP-value: {pval[0]}")
```

```text
T-value = 7.65
P-value: 9.137321189738925e-12
```

Pieni p-arvo on testin oletusten vallitessa näyttöä sitä vastaan, että keskimääräiset pituudet olisivat samat. Tässä otoksessa ykkösvahdit ovat keskimäärin noin 2,64 tuumaa pidempiä. Tämä havainnoiva vertailu ei osoita, että pelipaikka aiheuttaisi pituuseron.

On myös monenlaisia muita hypoteeseja, joita voimme haluta testata, esimerkiksi:

* Arvioida, ovatko havaitut tiedot yhteensopivia tietyn jakauman kanssa; nollahypoteesin hylkäämättä jättäminen ei todista, että jakauma olisi oikea.
* Testata perusjoukon keskiarvoa tiettyä arvoa vasten
* Verrata useiden otosten keskiarvoja (esim. miten onnellisuustaso eroaa eri ikäryhmien välillä)

## Suurten lukujen laki ja keskeinen raja-arvolause

Keskeinen **raja-arvolause** selittää, miksi keskiarvojen yhteydessä voidaan käyttää normaalijakauma-approksimaatioita. Kun havainnot ovat riippumattomia ja samoin jakautuneita, niiden keskiarvo on äärellinen &mu; ja varianssi äärellinen ja positiivinen &sigma;<sup>2</sup>, otoskeskiarvon standardoitu arvo lähestyy normaalijakaumaa N:n kasvaessa. Kun N on riittävän suuri, otoskeskiarvo `(X₁ + ... + Xₙ)/N` on likimain normaalijakautunut, ja sen keskiarvo on &mu; ja varianssi &sigma;<sup>2</sup>/N.

> Tämä koskee toistuvien otosten keskiarvojen jakaumaa, ei alkuperäisten havaintojen jakaumaa. Se ei päde mielivaltaisesti riippuvaisiin havaintoihin tai äärettömän varianssin jakaumiin ilman lisäehtoja.

Suurten lukujen **laki** on erillinen tulos: sopivien oletusten vallitessa otoskeskiarvo lähestyy mielivaltaisen tarkasti arvoa &mu; otoskoon kasvaessa. Se ei takaa tarkkaa yhtäsuuruutta äärellisessä otoksessa.

## Kovarianssi ja korrelaatio

Yksi datatieteen tehtävistä on löytää aineistojen välisiä suhteita. Sanomme kahden aikasarjan **korreloivan** kun niiden käyttäytyminen on samankaltaista samaan aikaan eli ne joko nousevat/tai laskevat samanaikaisesti, tai toinen sarja nousee, kun toinen laskee, ja päinvastoin. Toisin sanoen sarjojen välillä näyttää olevan jokin yhteys.

> Korrelaatio yksinään ei osoita syy-yhteyttä. Sekoittavat muuttujat, valikoitumisvaikutukset ja sattuma voivat tuottaa yhteyden. Piirrä aineisto näkyviin ja selvitä, miten se on kerätty, ennen kuin tulkitset korrelaatiota.

 Matemaattisesti kahden satunnaismuuttujan välistä suhdetta kuvaava keskeinen käsite on **kovarianssi**, joka lasketaan näin: Cov(X,Y) = **E**\[(X-**E**(X))(Y-**E**(Y))\]. Laskemme kummankin muuttujan poikkeaman niiden keskiarvosta ja kerromme poikkeamat keskenään. Jos molemmat muuttujat poikkeavat keskiarvostaan samaan suuntaan, tulo on aina positiivinen, jolloin kovarianssista tulee positiivinen. Jos muuttujat poikkeavat eri suuntiin, (eli toinen alittaa keskiarvon, kun toinen ylittää sen), saamme aina negatiivisia lukuja, jolloin kovarianssista tulee negatiivinen. Jos poikkeamat eivät riipu toisistaan, niiden summa on likimain nolla.

Kovarianssi riippuu mittayksiköistä. Jakamalla sen molempien muuttujien keskihajonnoilla saadaan **Pearsonin korrelaatiokerroin**, väliltä -1–1, kun kummankin muuttujan varianssi on nollasta poikkeava. Arvot 1 ja -1 ilmaisevat täydellistä positiivista ja negatiivista lineaarista suhdetta; 0 tarkoittaa, ettei lineaarista suhdetta ole, **ei sitä, etteivät muuttujat olisi riippuvaisia**. Esimerkiksi X:n ja X²:n korrelaatio voi olla nolla, jos X:n jakauma on symmetrinen, vaikka muuttujat ovat riippuvaisia.

**Esimerkki**: Voimme laskea baseball-pelaajien painon ja pituuden välisen korrelaation edellä mainitusta aineistosta:

```python
complete = df[['Weight', 'Height']].dropna()
print(complete.corr().to_numpy())
```

Tulokseksi saamme **korrelaatiomatriisin** kuten tämän:

```text
[[1.         0.53188586]
 [0.53188586 1.        ]]
```

> Korrelaatiomatriisissa C alkio C<sub>ij</sub> on muuttujien S<sub>i</sub> ja S<sub>j</sub>välinen korrelaatio. Diagonaalin alkiot ovat 1, kun muuttujan varianssi ei ole nolla ja kelvollisia havaintoja on riittävästi. Vakioarvoiset sarakkeet tai sarakkeet, joissa havaintoja on liian vähän, voivat tuottaa määrittelemättömiä (`NaN`) alkioita niiden sijaan.

Tässä tapauksessa arvo 0,53 ilmaisee, että henkilön painon ja pituuden välillä on jonkin verran korrelaatiota. Voimme myös havainnollistaa suhdetta piirtämällä toisen arvon toista vasten:

![Painon ja pituuden välinen yhteys](../../../../translated_images/fi/weight-height-relationship.3f06bde4ca2aba99.webp)

> Lisää esimerkkejä korrelaatiosta ja kovarianssista löytyy [oheisesta muistikirjasta](notebook.ipynb).

## Yhteenveto

Tässä osiossa opimme:

* aineiston perustilastollisia ominaisuuksia, kuten keskiarvon, varianssin, moodin ja kvartiilit
* satunnaismuuttujien erilaisia jakaumia, kuten normaalijakauman
* miten eri ominaisuuksien välinen korrelaatio löydetään
* miten tilastollisia testejä käytetään hypoteesien tueksi saatavan näytön arviointiin väittämättä, että ne todistaisivat hypoteesit
* miten satunnaismuuttujan luottamusväli lasketaan otosaineiston perusteella

Tämä ei suinkaan ole kattava luettelo kaikista todennäköisyyslaskennan ja tilastotieteen aiheista, mutta sen pitäisi antaa sinulle hyvä alku kurssia varten.

## 🚀 Haaste

Testaa muistikirjan esimerkkikoodilla myös seuraavia hypoteeseja: 

1. Ykkösvahdit ovat vanhempia kuin kakkosvahdit
2. Ykkösvahdit ovat pidempiä kuin kolmospesän pelaajat
3. Shortstopit ovat pidempiä kuin kakkosvahdit

## [Luentokysely](https://ff-quizzes.netlify.app/en/ds/quiz/7)

## Kertaus ja itsenäinen opiskelu

Todennäköisyyslaskenta ja tilastotiede ovat niin laajoja aiheita, että ne ansaitsevat oman kurssinsa. Jos haluat perehtyä teoriaan syvemmin, voit jatkaa lukemalla esimerkiksi seuraavia kirjoja:

1. [Carlos Fernandez-Granda](https://cims.nyu.edu/~cfgranda/) New Yorkin yliopistosta on laatinut erinomaiset luentomuistiinpanot [Todennäköisyyslaskenta ja tilastotiede datatieteessä](https://cims.nyu.edu/~cfgranda/pages/stuff/probability_stats_for_DS.pdf) (saatavilla verkossa)
1. [Peter ja Andrew Bruce. Practical Statistics for Data Scientists.](https://www.oreilly.com/library/view/practical-statistics-for/9781491952955/) [[R-esimerkkikoodi](https://github.com/andrewgbruce/statistics-for-data-scientists)]. 
1. [James D. Miller. Statistics for Data Science](https://www.packtpub.com/product/statistics-for-data-science/9781788290678) [[R-esimerkkikoodi](https://github.com/PacktPublishing/Statistics-for-Data-Science)]

## Tehtävä

[Pieni diabetestutkimus](assignment.md)

## Tekijätiedot

Tämän oppitunnin on laatinut ♥️ [Dmitry Soshnikov](http://soshnikov.com)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->