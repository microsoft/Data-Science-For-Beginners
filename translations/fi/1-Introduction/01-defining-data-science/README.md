# Datatieteen määrittely

| ![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/fi/01-Definitions.1b14ddc9525dc0d9.webp) |
| :----------------------------------------------------------------------------------------------------: |
|              Datatieteen määrittely – _Sketchnote-kuvitus: [@nitya](https://twitter.com/nitya)_               |

---

[![Datatieteen määrittely -video](../../../../translated_images/fi/video-def-ds.6623ee2392ef1abf.webp)](https://youtu.be/beZ7Mb_oz9I)

## [Ennakkokysely](https://ff-quizzes.netlify.app/en/ds/quiz/0)

## Mitä data on?
Arkielämässämme olemme jatkuvasti datan ympäröimiä. Tämä teksti, jota parhaillaan luet, on dataa. Älypuhelimeesi tallennettu ystäviesi puhelinnumeroiden luettelo on dataa, samoin kellossasi näkyvä kellonaika. Ihmisinä käsittelemme luonnostamme dataa esimerkiksi laskemalla, paljonko meillä on rahaa, tai kirjoittamalla kirjeitä ystävillemme.

Tietokoneiden keksimisen myötä datan merkitys kuitenkin kasvoi. Tietokoneiden päätehtävä on suorittaa laskutoimituksia, mutta ne tarvitsevat dataa toimiakseen. Siksi meidän on ymmärrettävä, miten tietokoneet tallentavat ja käsittelevät dataa.

Internetin yleistyessä tietokoneiden rooli datan käsittelylaitteina kasvoi. Jos asiaa ajattelee, käytämme nykyään tietokoneita yhä enemmän datan käsittelyyn ja viestintään varsinaisten laskutoimitusten sijaan. Kun kirjoitamme ystävälle sähköpostia tai etsimme tietoa internetistä, luomme, tallennamme, välitämme ja muokkaamme dataa.
> Muistatko, milloin viimeksi käytit tietokonetta jonkin asian varsinaiseen laskemiseen? 

## Mitä datatiede on?

Kuten [Wikipedia](https://en.wikipedia.org/wiki/Data_science), **datatiede** määritellään *tieteelliseksi alaksi, joka käyttää tieteellisiä menetelmiä tiedon ja oivallusten johtamiseen rakenteisesta ja rakenteettomasta datasta sekä soveltaa dataan perustuvaa tietoa ja käytännössä hyödynnettäviä oivalluksia monilla eri sovellusalueilla*. 

Tämä määritelmä tuo esiin datatieteen seuraavat tärkeät piirteet:

* Datatieteen päätavoitteena on **johtaa tietoa** datasta eli toisin sanoen **ymmärtää** dataa, löytää siitä piileviä yhteyksiä ja rakentaa **malli**.
* Datatieteessä käytetään **tieteellisiä menetelmiä**, kuten todennäköisyyslaskentaa ja tilastotiedettä. Kun termi *datatiede* otettiin ensimmäisen kerran käyttöön, jotkut väittivätkin datatieteen olevan vain uusi hienompi nimitys tilastotieteelle. Nykyään on selvää, että ala on paljon laajempi.    
* Saatua tietoa tulisi soveltaa, jotta saadaan aikaan **käytännössä hyödynnettäviä oivalluksia**, eli käytännöllisiä havaintoja, joita voit soveltaa todellisissa liiketoimintatilanteissa.
* Meidän tulisi pystyä käsittelemään sekä **rakenteista** että **rakenteetonta** dataa. Palaamme datan eri tyyppeihin myöhemmin tällä kurssilla.
* **Sovellusalue** on tärkeä käsite, ja datatieteilijät tarvitsevat usein ainakin jonkin verran asiantuntemusta ongelma-alueesta, esimerkiksi rahoituksesta, lääketieteestä tai markkinoinnista.

> Toinen datatieteen tärkeä piirre on sen tutkiminen, miten dataa voidaan kerätä, tallentaa ja käsitellä tietokoneilla. Tilastotiede tarjoaa matemaattisen perustan, ja datatieteessä matemaattisia käsitteitä sovelletaan oivallusten johtamiseen datasta.

Yksi tavoista (jonka kerrotaan olevan peräisin [Jim Graylta](https://en.wikipedia.org/wiki/Jim_Gray_(computer_scientist))) hahmottaa datatiedettä on pitää sitä erillisenä tieteen tekemisen paradigmana:
* **Empiirinen**, jossa luotamme pääasiassa havaintoihin ja kokeiden tuloksiin
* **Teoreettinen**, jossa uusia käsitteitä syntyy olemassa olevan tieteellisen tiedon pohjalta
* **Laskennallinen**, jossa löydämme uusia periaatteita laskennallisten kokeiden avulla
* **Dataohjautuva**, joka perustuu datan yhteyksien ja säännönmukaisuuksien löytämiseen  

## Muita aiheeseen liittyviä aloja

Koska dataa on kaikkialla, datatiede on itsekin laaja ala, joka liittyy moniin muihin tieteenaloihin.

<dl>
<dt>Tietokannat</dt>
<dd>
Tärkeä kysymys on <b>miten data tallennetaan</b> eli miten se jäsennetään niin, että sitä voidaan käsitellä nopeammin. On olemassa erilaisia tietokantoja, joihin tallennetaan rakenteista ja rakenteetonta dataa ja joita <a href="../../2-Working-With-Data/README.md">tarkastelemme kurssillamme</a>.
</dd>
<dt>Massadata</dt>
<dd>
Usein meidän on tallennettava ja käsiteltävä erittäin suuria määriä dataa, jonka rakenne on suhteellisen yksinkertainen. Tällaisen datan hajautettuun tallentamiseen tietokoneklusteriin ja tehokkaaseen käsittelyyn on olemassa erityisiä menetelmiä ja työkaluja.
</dd>
<dt>Koneoppiminen</dt>
<dd>
Yksi tapa ymmärtää dataa on <b>rakentaa malli</b> joka pystyy ennustamaan halutun lopputuloksen. Datan pohjalta mallien kehittämistä kutsutaan <b>koneoppimiseksi</b>. Voit tutustua myös <a href="https://aka.ms/ml-beginners">Aloittelijan koneoppimiskurssiin</a> saadaksesi aiheesta lisää tietoa.
</dd>
<dt>Tekoäly</dt>
<dd>
Tekoäly (AI) perustuu myös dataan, ja siinä rakennetaan erittäin monimutkaisia malleja, jotka jäljittelevät ihmisen ajatteluprosesseja. Koneoppiminen on yksi tekoälyn osa-alue. Tekoälymenetelmien avulla rakenteeton data, kuten (esimerkiksi luonnollinen kieli) , voidaan usein muuntaa rakenteisiksi oivalluksiksi.
</dd>
<dt>Visualisointi</dt>
<dd>
Ihminen ei pysty hahmottamaan valtavia datamääriä, mutta kun luomme datasta hyödyllisiä visualisointeja, pystymme ymmärtämään sitä paremmin ja tekemään siitä johtopäätöksiä. Siksi on tärkeää tuntea monia tapoja visualisoida tietoa – käsittelemme niitä kurssin <a href="../../3-Data-Visualization/README.md">osiossa 3</a> . Aiheeseen liittyviin aloihin kuuluvat myös <b>infografiikka</b>, sekä <b>ihmisen ja tietokoneen vuorovaikutus</b> yleisesti. 
</dd>
</dl>

## Datan tyypit

Kuten jo mainitsimme, dataa on kaikkialla. Meidän tarvitsee vain kerätä sitä oikealla tavalla!  On hyödyllistä erottaa toisistaan **rakenteinen** ja **rakenteeton** data. Ensin mainittu esitetään yleensä selkeästi jäsennellyssä muodossa, usein taulukkona tai useina taulukkoina, kun taas jälkimmäinen on vain kokoelma tiedostoja. Joskus voidaan puhua myös **puolirakenteisesta** datasta, jossa on jonkinlainen rakenne, mutta se voi vaihdella suuresti.

| Rakenteinen                                                                   | Puolirakenteinen                                                                                | Rakenteeton                            |
| ---------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------- | --------------------------------------- |
| Luettelo henkilöistä ja heidän puhelinnumeroistaan                                      | Wikipedia-sivut linkkeineen                                                                     | Encyclopedia Britannican teksti        |
| Rakennuksen kaikkien huoneiden lämpötila minuutin välein viimeisten 20 vuoden ajalta | Kokoelma JSON-muotoisia tieteellisiä artikkeleita, joissa on kirjoittajat, julkaisupäivä ja tiivistelmä | Yrityksen asiakirjoja sisältävä tiedostojako     |
| Rakennukseen saapuvien henkilöiden ikää ja sukupuolta koskevat tiedot                  | Internet-sivut                                                                                 | Valvontakameran raakavideokuva |

## Mistä dataa saa?

Mahdollisia datalähteitä on lukuisia, eikä niitä kaikkia ole mahdollista luetella! Mainitaan kuitenkin joitakin tyypillisiä paikkoja, joista dataa voi saada:

* **Rakenteinen**
  - **esineiden internet** (IoT), johon sisältyy eri antureiden, kuten lämpötila- tai paineanturien, tuottamaa dataa, tarjoaa paljon hyödyllistä tietoa. Jos esimerkiksi toimistorakennuksessa on IoT-antureita, voimme ohjata lämmitystä ja valaistusta automaattisesti kustannusten minimoimiseksi. 
  - **Kyselyt** joihin pyydämme käyttäjiä vastaamaan ostoksen jälkeen tai verkkosivustolla vierailtuaan.
  - **Käyttäytymisen analysointi** voi esimerkiksi auttaa meitä ymmärtämään, miten pitkälle käyttäjä etenee sivustolla ja mikä on tyypillisin syy sivustolta poistumiseen.
* **Rakenteeton**
  - **Tekstit** voivat tarjota runsaasti oivalluksia, kuten yleisen **tunnelmasävyarvion**, tai avainsanojen ja semanttisen merkityksen poimimisen.
  - **Kuvat** tai **videot**. Valvontakameran kuvaa voidaan käyttää tieliikenteen määrän arviointiin ja ihmisten varoittamiseen mahdollisista ruuhkista.
  - Verkkopalvelimen **lokeista** voidaan selvittää, millä sivuillamme vieraillaan useimmin ja kuinka kauan.
* Puolirakenteinen
  - **Sosiaalisen verkoston** graafit voivat tarjota hyödyllistä tietoa käyttäjien persoonallisuudesta ja heidän kyvystään levittää tietoa.
  - Kun meillä on kokoelma juhlista otettuja valokuvia, voimme yrittää johtaa niistä **ryhmädynamiikkaa koskevaa** dataa muodostamalla graafin ihmisistä, jotka ottavat toisistaan kuvia.

Kun tunnet erilaisia datalähteitä, voit pohtia erilaisia tilanteita, joissa datatieteen menetelmien avulla voidaan ymmärtää tilannetta paremmin ja tehostaa liiketoimintaprosesseja. 

## Mitä datalla voi tehdä?

Datatieteessä keskitymme datan elinkaaren seuraaviin vaiheisiin:

<dl>
<dt>1) Datan hankinta</dt>
<dd>
Ensimmäinen vaihe on datan kerääminen. Monissa tapauksissa tämä voi olla yksinkertainen prosessi, jossa data siirtyy verkkosovelluksesta tietokantaan. Joskus meidän on kuitenkin käytettävä erityisiä menetelmiä. Esimerkiksi IoT-antureista voi tulla niin paljon dataa, että kaikki kannattaa kerätä ensin puskuroivaan päätepisteeseen, kuten IoT Hubiin, ennen jatkokäsittelyä.
</dd>
<dt>2) Datan tallennus</dt>
<dd>
Datan tallentaminen voi olla haastavaa, etenkin jos puhumme massadatasta. Tallennustapaa valittaessa kannattaa ennakoida, miten dataa halutaan myöhemmin kysellä. Dataa voidaan tallentaa useilla tavoilla:
<ul>
<li>Relaatiotietokanta tallentaa kokoelman tauluja, joista tietoja haetaan SQL-nimisellä erikoiskielellä. Taulut järjestetään yleensä ryhmiin, joita kutsutaan skeemoiksi. Usein data on muunnettava alkuperäisestä muodosta skeemaan sopivaksi.</li>
<li><a href="https://en.wikipedia.org/wiki/NoSQL">NoSQL-</a> tietokanta, kuten <a href="https://azure.microsoft.com/services/cosmos-db/?WT.mc_id=academic-77958-bethanycheum">CosmosDB</a>, ei pakota käyttämään datassa skeemaa ja sallii monimutkaisempien tietojen tallentamisen, kuten hierarkkiset JSON-dokumentit tai graafit. NoSQL-tietokantojen kyselyominaisuudet eivät kuitenkaan ole yhtä monipuolisia kuin SQL:n, eivätkä ne voi valvoa viite-eheyttä eli sääntöjä siitä, miten data jäsennetään taulukoihin ja miten taulukoiden väliset suhteet määritellään.</li>
<li><a href="https://en.wikipedia.org/wiki/Data_lake">Data Lake -</a> tallennusta käytetään suurten, raakana ja rakenteettomana tallennettujen datakokoelmien säilyttämiseen. Data lake -ratkaisuja käytetään usein massadatan kanssa, kun kaikki data ei mahdu yhdelle koneelle ja se on tallennettava ja käsiteltävä palvelinklusterissa. <a href="https://en.wikipedia.org/wiki/Apache_Parquet">Parquet</a> on datamuoto, jota käytetään usein massadatan yhteydessä.</li> 
</ul>
</dd>
<dt>3) Datan käsittely</dt>
<dd>
Tämä on datan elinkaaren kiinnostavin vaihe. Siinä data muunnetaan alkuperäisestä muodosta visualisointiin tai/mallin kouluttamiseen sopivaan muotoon. Kun käsittelemme rakenteetonta dataa, kuten tekstiä tai kuvia, saatamme joutua käyttämään tekoälymenetelmiä datan <b>piirteiden</b> poimimiseen, jolloin data muunnetaan rakenteiseen muotoon.
</dd>
<dt>4) Visualisointi / Ihmiselle tuotettavat oivallukset</dt>
<dd>
Usein meidän on visualisoitava dataa, jotta ymmärtäisimme sitä. Kun käytössämme on erilaisia visualisointitekniikoita, voimme löytää oikean näkymän oivalluksen saamiseksi. Datatieteilijän on usein ”leikittävä datalla”: visualisoitava sitä monta kertaa ja etsittävä yhteyksiä. Voimme myös käyttää tilastollisia menetelmiä hypoteesin testaamiseen tai eri datakohteiden välisen korrelaation osoittamiseen.   
</dd>
<dt>5) Ennustavan mallin kouluttaminen</dt>
<dd>
Koska datatieteen perimmäisenä tavoitteena on pystyä tekemään päätöksiä datan perusteella, voimme käyttää <a href="http://github.com/microsoft/ml-for-beginners">koneoppimisen</a> menetelmiä ennustavan mallin rakentamiseen. Sen avulla voimme tehdä ennusteita uusista, rakenteeltaan samankaltaisista aineistoista.
</dd>
</dl>

Todellisen datan mukaan joitakin vaiheita voi tietenkin puuttua (esimerkiksi silloin, kun data on jo tietokannassa tai kun mallia ei tarvitse kouluttaa), tai joitakin vaiheita voidaan toistaa useita kertoja (kuten datan käsittelyä).

## Digitalisaatio ja digitaalinen transformaatio

Viime vuosikymmenen aikana monet yritykset ovat alkaneet ymmärtää datan merkityksen liiketoimintapäätösten tekemisessä. Jotta datatieteen periaatteita voidaan soveltaa liiketoimintaan, dataa on ensin kerättävä eli liiketoimintaprosessit on muutettava digitaaliseen muotoon. Tätä kutsutaan **digitalisaatioksi**.  Kun dataan sovelletaan datatieteen menetelmiä päätöksenteon tueksi, tuottavuus voi kasvaa merkittävästi (tai yritys voi jopa suunnata toimintaansa uudelleen), mitä kutsutaan **digitaaliseksi transformaatioksi**.

Tarkastellaan esimerkkiä. Oletetaan, että meillä on datatieteen kurssi (kuten tämä) jonka järjestämme verkossa opiskelijoille ja jota haluamme kehittää datatieteen avulla. Miten voisimme tehdä sen?

Voimme aloittaa kysymällä: ”Mitä voidaan digitalisoida?” Yksinkertaisinta olisi mitata, kuinka kauan kullakin opiskelijalla kestää suorittaa kukin moduuli, ja mitata opittua järjestämällä kunkin moduulin lopuksi monivalintakoe. Kun laskemme kaikkien opiskelijoiden suoritusajat yhteen ja keskiarvon, saamme selville, mitkä moduulit tuottavat eniten vaikeuksia, ja voimme pyrkiä yksinkertaistamaan niitä.

> Voit väittää, ettei tämä lähestymistapa ole ihanteellinen, sillä moduulit voivat olla eripituisia. Reilumpaa olisi luultavasti jakaa aika moduulin pituudella (merkkimäärällä mitattuna)ja vertailla sen sijaan näitä arvoja.

Kun alamme analysoida monivalintatestien tuloksia, voimme yrittää selvittää, mitkä käsitteet tuottavat opiskelijoille vaikeuksia, ja käyttää tätä tietoa sisällön parantamiseen. Tätä varten meidän on suunniteltava testit niin, että jokainen kysymys liittyy tiettyyn käsitteeseen tai tietokokonaisuuteen.

Jos haluamme tehdä analyysista vielä monimutkaisemman, voimme verrata kunkin moduulin suorittamiseen käytettyä aikaa opiskelijoiden ikäryhmään. Saatamme huomata, että joissakin ikäryhmissä moduulin suorittaminen kestää kohtuuttoman kauan tai että opiskelijat keskeyttävät ennen sen suorittamista. Tämä voi auttaa meitä antamaan moduulille ikäsuosituksia ja vähentämään ihmisten tyytymättömyyttä, jota väärät odotukset aiheuttavat.

## 🚀 Haaste

Tässä haasteessa yritämme löytää datatieteen alaan liittyviä käsitteitä tekstien avulla. Otamme Wikipedia-artikkelin datatieteestä, lataamme ja käsittelemme tekstin ja luomme sitten tällaisen sanapilven:

![Datatieteen sanapilvi](../../../../translated_images/fi/ds_wordcloud.664a7c07dca57de0.webp)

Käy osoitteessa [`notebook.ipynb`](../../../../1-Introduction/01-defining-data-science/notebook.ipynb ':ignore') tutustumassa koodiin. Voit myös suorittaa koodin ja nähdä, miten se tekee kaikki datamuunnokset reaaliajassa.

> Jos et tiedä, miten koodia suoritetaan Jupyter Notebookissa, tutustu [tähän artikkeliin](https://soshnikov.com/education/how-to-execute-notebooks-from-github/).



## [Luentoa seuraava tietovisa](https://ff-quizzes.netlify.app/en/ds/quiz/1)

## Tehtävät

* **Tehtävä 1**: Muokkaa yllä olevaa koodia niin, että löydät **massadataan** ja **koneoppimiseen** liittyviä käsitteitä
* **Tehtävä 2**: [Pohdi datatieteen tilanteita](assignment.md)

## Kiitokset

Tämän oppitunnin on kirjoittanut ♥️ [Dmitry Soshnikov](http://soshnikov.com)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->