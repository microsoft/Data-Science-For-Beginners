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
Keskeinen huomioon otettava seikka on <b>datan tallentaminen</b> eli sen jäsentäminen tavalla, joka nopeuttaa käsittelyä. On olemassa erityyppisiä tietokantoja, joihin tallennetaan jäsenneltyä ja jäsentämätöntä dataa ja joita <a href="../../2-Working-With-Data/README.md">käsittelemme kurssillamme</a>.
</dd>
<dt>Suurdata</dt>
<dd>
Usein meidän on tallennettava ja käsiteltävä erittäin suuria tietomääriä, joiden rakenne on suhteellisen yksinkertainen. Tällaisen datan hajautettuun tallentamiseen tietokoneklusterissa ja tehokkaaseen käsittelyyn on kehitetty erityisiä menetelmiä ja työkaluja.
</dd>
<dt>Koneoppiminen</dt>
<dd>
Yksi tapa ymmärtää dataa on <b>rakentaa malli</b> joka pystyy ennustamaan halutun lopputuloksen. Mallien kehittämistä datasta kutsutaan <b>koneoppimiseksi</b>. Voit tutustua tarkemmin <a href="https://aka.ms/ml-beginners">Koneoppiminen aloittelijoille</a> -opetussuunnitelmaan saadaksesi lisätietoja aiheesta.
</dd>
<dt>Tekoäly</dt>
<dd>
Tekoäly (AI) kehittää järjestelmiä, jotka suorittavat esimerkiksi päättelyyn, havainnointiin ja kielen käsittelyyn liittyviä tehtäviä. Joissakin lähestymistavoissa käytetään opittuja malleja, toisissa taas eksplisiittisiä sääntöjä. Koneoppiminen on yksi tekoälyn osa-alue. Nämä järjestelmät voivat auttaa poimimaan jäsenneltyä tietoa tekstistä tai kuvista, mutta niiden ennusteet eivät osoita ihmisen kaltaista ymmärrystä.
</dd>
<dt>Visualisointi</dt>
<dd>
Valtavia datamääriä on vaikea ymmärtää, mutta kun luomme datan avulla hyödyllisiä visualisointeja, pystymme hahmottamaan dataa paremmin ja tekemään siitä johtopäätöksiä. Siksi on tärkeää tuntea monia tapoja visualisoida tietoa – aihetta käsittelemme kurssimme <a href="../../3-Data-Visualization/README.md">osiossa 3</a> . Aiheeseen liittyviä aloja ovat myös <b>infografiikka</b>sekä <b>ihmisen ja tietokoneen välinen vuorovaikutus</b> yleisesti. 
</dd>
</dl>

## Datan tyypit

Kuten olemme jo maininneet, dataa on kaikkialla. On hyödyllistä erottaa toisistaan **rakenteiset** ja **rakenteettomat** esitysmuodot. Rakenteinen data noudattaa määriteltyä skeemaa, usein taulukkona tai taulukkojen kokoelmana. Rakenteeton sisältö, kuten proosa tai kuva, ei noudata suoraan taulukkomuotoista skeemaa. **Puolirakenteinen** data käyttää esimerkiksi nimettyjä kenttiä tai tunnisteita, vaikka sillä ei välttämättä ole yhtä kiinteää taulukkoasettelua. Tiedosto voi sisältää mitä tahansa näistä esitysmuodoista.

| Rakenteinen                                                                   | Puolirakenteinen                                                                                | Rakenteeton                            |
| ---------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------- | --------------------------------------- |
| Luettelo henkilöistä ja heidän puhelinnumeroistaan                                      | Linkkejä sisältävät Wikipedia-sivut                                                                     | Encyclopædia Britannican teksti        |
| Rakennuksen kaikkien huoneiden lämpötila joka minuutti viimeisten 20 vuoden ajalta | Tieteellisten julkaisujen kokoelma JSON-muodossa, jossa on kirjoittajat, julkaisupäivä ja tiivistelmä | Yritysasiakirjoja sisältävä tiedostojako     |
| Rakennukseen tunneittain saapuvien kävijöiden määrä                              | Internet-sivut                                                                                 | Kuvat, joiden käyttöön on lupa             |

## Mistä dataa saa?

Mahdollisia datalähteitä on lukuisia, eikä niitä kaikkia ole mahdollista luetella! Mainitaan kuitenkin joitakin tyypillisiä paikkoja, joista dataa voi saada:

* **Rakenteinen**
  - **Esineiden internet** (IoT), joka tuottaa paljon hyödyllistä tietoa eri antureista, kuten lämpötila- tai paineantureista. Esimerkiksi jos toimistorakennus on varustettu IoT-antureilla, voimme ohjata lämmitystä ja valaistusta automaattisesti kustannusten minimoimiseksi. 
  - **Kyselyt** joita pyydämme käyttäjiä täyttämään ostoksen jälkeen tai verkkosivustolla vierailun jälkeen.
  - **Käyttäytymisen analysointi** voi esimerkiksi auttaa meitä ymmärtämään, kuinka pitkälle käyttäjä etenee sivustolla ja mikä on tyypillinen syy sivustolta poistumiseen.
* **Rakenteeton**
  - **Tekstit** voivat olla runsas oivallusten lähde, kuten yleinen **sentimenttipistemäärä**, tai avainsanojen poimiminen ja semanttisen merkityksen tunnistaminen.
  - **Kuvat** tai **videot**. Valvontakameran videota voidaan käyttää tiellä olevan liikenteen määrän arvioimiseen ja ihmisten tiedottamiseen mahdollisista ruuhkista.
* **Puolistrukturoitu**
  - Verkkopalvelimen **lokit**, kuten JSON-tietueet, voivat auttaa laskemaan eri sivuille tulevien pyyntöjen määrän. Pelkkä pyynnön aikaleima ei kerro, kuinka kauan joku luki sivua.
  - **Sosiaalisen verkoston tietueet** voivat kuvata yhteyksiä ja vuorovaikutusta. Ne eivät osoita henkilön persoonallisuutta tai aikomuksia. Kerää ja analysoi henkilötietoja vain asianmukaiseen tarkoitukseen ja luvalla.

Kun tunnet erilaisia datalähteitä, voit pohtia erilaisia tilanteita, joissa datatieteen menetelmien avulla voidaan ymmärtää tilannetta paremmin ja tehostaa liiketoimintaprosesseja. 

## Mitä datalla voi tehdä?

Datatieteessä keskitymme datan elinkaaren seuraaviin vaiheisiin:

<dl>
<dt>1) Datan kerääminen</dt>
<dd>
Ensimmäinen vaihe on datan kerääminen. Monissa tapauksissa se voi olla suoraviivaista, esimerkiksi kun dataa siirtyy verkkosovelluksesta tietokantaan, mutta joskus on käytettävä erityisiä menetelmiä. Esimerkiksi IoT-antureista voi tulla valtavia määriä dataa, joten on hyvä käyttää IoT Hubin kaltaisia puskurointipäätepisteitä kaiken datan keräämiseen ennen jatkokäsittelyä.
</dd>
<dt>2) Datan tallennus</dt>
<dd>
Datan tallentaminen voi olla haastavaa, varsinkin kun kyse on big datasta. Tallennustapaa valittaessa kannattaa ennakoida, miten dataa halutaan myöhemmin kysellä. Dataa voidaan tallentaa useilla eri tavoilla:
<ul>
<li>Relaatiotietokanta tallentaa kokoelman tauluja ja käyttää niiden kyselyyn SQL-nimistä erikoiskieltä. Taulut on yleensä järjestetty eri ryhmiin, joita kutsutaan skeemoiksi. Monissa tapauksissa data on muunnettava alkuperäisestä muodosta skeemaan sopivaksi.</li>
<li><a href="https://en.wikipedia.org/wiki/NoSQL">NoSQL</a> järjestelmät voivat tallentaa dokumentteja, avain-arvo-pareja, graafeja tai muita tietomalleja. Esimerkiksi Azure Cosmos DB for NoSQL tallentaa JSON-dokumentteja ja tukee SQL-tyyppisiä kyselyjä. Skeemavalidointi, liitokset ja suhteiden rajoitteet vaihtelevat tuotteittain; joustava skeema ei poista datan validoinnin tarvetta.</li>
<li>Eräs <a href="https://en.wikipedia.org/wiki/Data_lake">datajärvi</a> voi sisältää rakenteista, puolirakenteista ja rakenteetonta dataa alkuperäisessä tai käsitellyssä muodossa. Suurten kokoelmien käsittely voi edellyttää hajautettua prosessointia. <a href="https://en.wikipedia.org/wiki/Apache_Parquet">Parquet</a>, joka on esimerkiksi sarakepohjainen muoto rakenteiselle taulukkomuotoiselle datalle, jota tallennetaan usein datajärveen.</li>
</ul>
</dd>
<dt>3) Datan käsittely</dt>
<dd>
Tämä on datan matkan jännittävin vaihe, jossa data muunnetaan alkuperäisestä muodostaan muotoon, jota voidaan käyttää visualisointiin/ja mallin koulutukseen. Kun käsitellään rakenteetonta dataa, kuten tekstiä tai kuvia, voidaan tarvita tekoälymenetelmiä, joilla datasta poimitaan <b>piirteitä</b> ja muunnetaan se siten rakenteiseen muotoon.
</dd>
<dt>4) Visualisointi / Ihmisen oivallukset</dt>
<dd>
Usein dataa on visualisoitava, jotta sitä voidaan ymmärtää. Erilaiset visualisoinnit voivat paljastaa malleja, puutteita tai yllättäviä arvoja. Tilastolliset menetelmät auttavat arvioimaan hypoteeseja ja mittaamaan yhteyksiä, mutta havaittu korrelaatio ei osoita syy-seuraussuhdetta.
</dd>
<dt>5) Ennustavan mallin kouluttaminen</dt>
<dd>
Koska datatieteen perimmäisenä tavoitteena on tehdä päätöksiä datan perusteella, voimme haluta käyttää <a href="http://github.com/microsoft/ml-for-beginners">koneoppimisen</a> menetelmiä ennustavan mallin rakentamiseen. Sen avulla voimme sitten tehdä ennusteita uusista, rakenteeltaan samankaltaisista tietojoukoista.
</dd>
</dl>

Todellisen datan mukaan joitakin vaiheita voi tietenkin puuttua (esimerkiksi silloin, kun data on jo tietokannassa tai kun mallia ei tarvitse kouluttaa), tai joitakin vaiheita voidaan toistaa useita kertoja (kuten datan käsittelyä).

## Digitalisaatio ja digitaalinen transformaatio

Viime vuosikymmenen aikana monet yritykset ovat alkaneet ymmärtää datan merkityksen liiketoimintapäätösten tekemisessä. Jotta datatieteen periaatteita voidaan soveltaa liiketoimintaan, dataa on ensin kerättävä eli liiketoimintaprosessit on muutettava digitaaliseen muotoon. Tätä kutsutaan **digitalisaatioksi**.  Kun dataan sovelletaan datatieteen menetelmiä päätöksenteon tueksi, tuottavuus voi kasvaa merkittävästi (tai yritys voi jopa suunnata toimintaansa uudelleen), mitä kutsutaan **digitaaliseksi transformaatioksi**.

Tarkastellaan esimerkkiä. Oletetaan, että meillä on datatieteen kurssi (kuten tämä) jonka järjestämme verkossa opiskelijoille ja jota haluamme kehittää datatieteen avulla. Miten voisimme tehdä sen?

Voimme aloittaa kysymällä: ”Mitä voidaan digitalisoida?” Yksinkertaisinta olisi mitata, kuinka kauan kullakin opiskelijalla kestää suorittaa kukin moduuli, ja mitata opittua järjestämällä kunkin moduulin lopuksi monivalintakoe. Kun laskemme kaikkien opiskelijoiden suoritusajat yhteen ja keskiarvon, saamme selville, mitkä moduulit tuottavat eniten vaikeuksia, ja voimme pyrkiä yksinkertaistamaan niitä.

> Voit väittää, ettei tämä lähestymistapa ole ihanteellinen, sillä moduulit voivat olla eripituisia. Reilumpaa olisi luultavasti jakaa aika moduulin pituudella (merkkimäärällä mitattuna)ja vertailla sen sijaan näitä arvoja.

Kun alamme analysoida monivalintatestien tuloksia, voimme yrittää selvittää, mitkä käsitteet tuottavat opiskelijoille vaikeuksia, ja käyttää tätä tietoa sisällön parantamiseen. Tätä varten meidän on suunniteltava testit niin, että jokainen kysymys liittyy tiettyyn käsitteeseen tai tietokokonaisuuteen.

Voisimme myös vertailla suoritusten valmistumismalleja eri oppimisolosuhteissa, kuten laitetyypin tai rauhallisen opiskelutilan saatavuuden mukaan, jos nämä tiedot voidaan kerätä asianmukaisesti. Pelkkä suoritusaika ei mittaa osaamista: aiempi kokemus, saavutettavuus, keskeytykset ja verkkoyhteys voivat kaikki vaikuttaa siihen. Yhdistä mittaukset oppijoiden vapaaehtoiseen palautteeseen ennen kurssin muuttamista sen sijaan, että oppijoita suljettaisiin pois iän tai muun demografisen luokan perusteella.

## Oppimistavoitteet ja esitiedot

Kuvailet data-analyysin prosessin, erotat havainnon perustellusta johtopäätöksestä ja seuraat tekstiesimerkkiä aineiston hankinnasta visualisointiin. Aiempi tilastotietämys ei ole tarpeen; Pythonin perusteista on hyötyä valinnaisen muistikirjan kanssa. Käytä juurihakemiston [asennusopasta](../../INSTALLATION.md).

Määrittele tarkoitus, käyttöoikeudet ja säilytysaika ennen tietojen keräämistä. Hyödyllinen analyysi voi päättyä selkeään visualisointiin tai päätökseen; ennustavan mallin kouluttaminen ei ole aina tarpeen.

## 🚀 Haaste

### Asennus ja odotettu lopputulos

Noudata juurihakemiston [asennusopasta](../../INSTALLATION.md) ja asenna sen riippuvuudet ennen muistikirjan ytimen valitsemista. Suorita kukin muistikirja omasta hakemistostaan. Wikipediaan on oletusarvoisesti oltava reaaliaikainen yhteys; muistikirja selittää, miten tallennettu HTML-artikkeli annetaan valitsimella `WIKIPEDIA_HTML` offline-tilassa. Artikkelin puuttuminen estää aineiston hankintavaiheen eikä tarkoita onnistunutta tyhjää analyysiä.

Muistikirja tuottaa ei-tyhjää artikkelitekstiä, avainsanapisteitä, pylväskaavion ja sanapilven hakemistossa `outputs` (tai `COURSE_OUTPUT_DIR`). Se ei koskaan korvaa versionhallintaan seurattua kuvitusta. Tämä [vertailumuistikirja](solution/notebook.ipynb) analysoi koneoppimista; sijoitukset riippuvat noudetusta artikkelista. Vertaa vähintään kolmea ilmausta ja selitä, miksi avainsanapisteet eivät ole tieteellinen johtopäätös.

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