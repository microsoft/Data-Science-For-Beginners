# Johdanto dataetiikkaan

|![ Sketchnote-kuvitus: [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/fi/02-Ethics.728d166895302ab0.webp)|
|:---:|
| Datatieteen etiikka – _Sketchnote-kuvitus: [@nitya](https://twitter.com/nitya)_ |

---

Elämme kaikki dataistuneessa maailmassa data-kansalaisina.

Datamarkkinapaikkojen avulla organisaatiot voivat vaihtaa tietoaineistoja. Kun **sovelluskehittäjät**, voimme integroida dataan perustuvia oivalluksia ja algoritmeihin perustuvaa automaatiota käyttökokemuksiin, mutta tietojen saatavuus ei tarkoita, että niiden käyttö olisi sallittua, että ne olisivat laadukkaita tai että ne soveltuisivat tarkoitukseen. Meidän on myös pohdittava mahdollisia haittoja, kun algoritmeja käytetään laajassa mittakaavassa.

Tietotieteilijöille **datatieteilijät**, suuret henkilö- ja käyttäytymisdataa sisältävät kokoelmat mahdollistavat yksityiskohtaisten profiilien luomisen. Tällaiset profiilit voivat vaikuttaa päätöksiin ilman, että ihmiset ymmärtävät miten. Tämä herättää kysymyksiä yksityisyydestä, itsemääräämisoikeudesta, tietoon perustuvasta suostumuksesta ja siitä, onko tietojen kerääminen lainkaan tarpeellista. Tässä esitetyt periaatteet eivät riipu mistään tietystä ennusteesta maailmanlaajuisen datan määrästä.

Dataetiikka on _välttämätön suojakaide_ datatieteelle ja -tekniikalle, ja se auttaa meitä minimoimaan mahdolliset haitat ja tahattomat seuraukset. Seuraava Gartnerin vuoden 2020 kuvitus on historiallinen esimerkki alan kiinnostuksesta näihin kysymyksiin, ei ajankohtainen ennuste.

![Gartnerin tekoälyn hypekäyrä – 2020](https://images-cdn.newscred.com/Zz1mOWJhNzlkNDA2ZTMxMWViYjRiOGFiM2IyMjQ1YmMwZQ==)

Tällä oppitunnilla tutustumme dataetiikan kiehtovaan alueeseen: peruskäsitteistä ja haasteista tapaustutkimuksiin ja sovellettuihin tekoälyn käsitteisiin, kuten hallintamalleihin. Näiden avulla edistetään eettistä kulttuuria datan ja tekoälyn parissa työskentelevissä tiimeissä ja organisaatioissa.




## Oppimistavoitteet ja ennakkovaatimukset

Hyödynnä oppitunnin 01 datatieteen prosessia tunnistaaksesi vaikutusten kohteena olevat ihmiset, erottaaksesi eettiset huolenaiheet oikeudellisista ratkaisuista ja ehdottaaksesi käytännön suojatoimia. Ohjelmointia tai käyttäjätiliä ei tarvita. Historialliset esimerkit havainnollistavat periaatteita; ne eivät ole ajankohtaista oikeudellista neuvontaa.

## [Ennakkotietovisa](https://ff-quizzes.netlify.app/en/ds/quiz/2) 🎯

## Perusmääritelmät

Aloitetaan tutustumalla keskeiseen terminologiaan.

Sana ”etiikka” tulee [kreikan sanasta ”ethikos”](https://en.wikipedia.org/wiki/Ethics) (ja sen kantasanasta ”ethos”) joka tarkoittaa _luonnetta tai moraalista olemusta_. 

**Etiikka** koskee yhteisiä arvoja ja moraalisia periaatteita, jotka ohjaavat käyttäytymistämme yhteiskunnassa. Etiikka ei perustu lakeihin vaan
laajalti hyväksyttyihin käsityksiin siitä, mikä on ”oikein ja väärin”. Eettiset näkökohdat voivat kuitenkin vaikuttaa yritysten hallintokäytäntöihin ja viranomaisten sääntelyyn, joilla kannustetaan sääntöjen noudattamiseen.

**Dataetiikka** on [uusi etiikan osa-alue](https://royalsocietypublishing.org/doi/full/10.1098/rsta.2016.0360#sec-1) joka ”tutkii ja arvioi dataan, algoritmeihin ja niihin liittyviin käytäntöihin _liittyviä moraalisia ongelmia_". Tässä **"data"** viittaa tiedon tuottamiseen, tallentamiseen, kuratointiin, käsittelyyn, levittämiseen, jakamiseen ja käyttöön liittyviin toimiin, **"algoritmit"** viittaavat tekoälyyn, agentteihin, koneoppimiseen ja robotteihin, ja **"käytännöt"** viittaavat aiheisiin, kuten vastuulliseen innovointiin, ohjelmointiin, hakkerointiin ja eettisiin ohjeistoihin.

**Sovellettu etiikka** tarkoittaa [moraalisten näkökohtien käytännön soveltamista](https://en.wikipedia.org/wiki/Applied_ethics). Se on prosessi, jossa selvitetään eettisiä kysymyksiä _todellisen maailman toimissa, tuotteissa ja prosesseissa_, ja tehdään sitten korjaavia toimenpiteitä niiden pitämiseksi eettisten arvojemme mukaisina.

**Eettinen kulttuuri** tarkoittaa [_sovelletun etiikan_ juurruttamista käytäntöön](https://hbr.org/2019/05/how-to-design-an-ethical-organization) jotta eettiset periaatteemme ja käytäntömme omaksutaan yhdenmukaisesti ja laajennettavasti koko organisaatiossa. Onnistunut eettinen kulttuuri määrittelee koko organisaatiota koskevat eettiset periaatteet, tarjoaa merkityksellisiä kannustimia niiden noudattamiseen ja vahvistaa eettisiä normeja kannustamalla toivottuun toimintaan ja tuomalla sitä esiin organisaation kaikilla tasoilla.


## Etiikan käsitteet

Tässä osiossa käsittelemme käsitteitä, kuten **yhteiset arvot** (periaatteet) ja **eettiset haasteet** (ongelmat) dataetiikan näkökulmasta sekä tarkastelemme **tapaustutkimuksia** jotka auttavat ymmärtämään näitä käsitteitä todellisen maailman yhteyksissä.

### 1. Eettiset periaatteet

Jokainen dataetiikan strategia alkaa määrittelemällä _eettiset periaatteet_ eli ”yhteiset arvot”, jotka kuvaavat hyväksyttävää toimintaa ja ohjaavat sääntöjen mukaiseen toimintaan data- ja tekoälyhankkeissamme. Ne voidaan määritellä yksilö- tai tiimitasolla. Useimmat suuret organisaatiot määrittelevät ne kuitenkin _eettisen tekoälyn_ toimintaperiaatteissa tai viitekehyksessä, jotka määritellään yritystasolla ja joita sovelletaan yhdenmukaisesti kaikissa tiimeissä.

**Esimerkki:** Microsoftin [Vastuullisen tekoälyn](https://www.microsoft.com/en-us/ai/responsible-ai) toimintaperiaatteissa todetaan: _"Olemme sitoutuneet kehittämään tekoälyä eettisten periaatteiden pohjalta ja asettamaan ihmiset etusijalle"_ – alla olevassa viitekehyksessä määritellään kuusi eettistä periaatetta:

![Vastuullinen tekoäly Microsoftilla](https://docs.microsoft.com/en-gb/azure/cognitive-services/personalizer/media/ethics-and-responsible-use/ai-values-future-computed.png)

Tutustutaan lyhyesti näihin periaatteisiin. _Läpinäkyvyys_ ja _vastuullisuus_ ovat perusarvoja, joille muut periaatteet rakentuvat – aloitetaan siis niistä:

* [**Vastuullisuus**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) velvoittaa ammattilaiset _vastaamaan_ data- ja tekoälytoiminnastaan sekä näiden eettisten periaatteiden noudattamisesta.
* [**Läpinäkyvyys**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) varmistaa, että dataan ja tekoälyyn liittyvät toimet ovat _ymmärrettäviä_ (tulkittavia) käyttäjille ja että päätösten taustalla olevat syyt ja toimintatavat selitetään.
* [**Oikeudenmukaisuus**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1%3aprimaryr6) – sen tavoitteena on varmistaa, että tekoäly kohtelee _kaikkia ihmisiä_ oikeudenmukaisesti ja puuttuu dataan ja järjestelmiin liittyviin systeemisiin tai piileviin sosioteknisiin vinoumiin.
* [**Luotettavuus ja turvallisuus**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) – varmistavat, että tekoäly toimii _johdonmukaisesti_ määriteltyjen arvojen mukaisesti ja minimoi mahdolliset haitat tai tahattomat seuraukset.
* [**Yksityisyys ja tietoturva**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) – niissä on kyse datan alkuperän ymmärtämisestä sekä siitä, että käyttäjille tarjotaan _tietosuojaa ja siihen liittyviä suojatoimia_ .
* [**Osallistavuus**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) – siinä on kyse tekoälyratkaisujen tietoisesta suunnittelusta ja niiden mukauttamisesta vastaamaan _monenlaisiin ihmisten tarpeisiin_ ja kyvykkyyksiin.

> 🚨 Pohdi, millainen dataetiikan toimintaperiaate teillä voisi olla. Tutustu muiden organisaatioiden eettisen tekoälyn viitekehyksiin – tässä muutamia esimerkkejä: [IBM](https://www.ibm.com/cloud/learn/ai-ethics), [Google](https://ai.google/principles)ja [Facebook](https://ai.facebook.com/blog/facebooks-five-pillars-of-responsible-ai/). Mitä yhteisiä arvoja niillä on? Miten nämä periaatteet liittyvät niiden tekoälytuotteisiin tai toimialaan?

### 2. Eettiset haasteet

Kun eettiset periaatteet on määritelty, seuraavaksi arvioimme dataan ja tekoälyyn liittyviä toimiamme nähdäksemme, ovatko ne yhteisten arvojemme mukaisia. Pohdi toimintaasi kahdessa kategoriassa: _datan keruu_ ja _algoritmien suunnittelu_. 

Datan keruuseen liittyvät toimet koskevat todennäköisesti **henkilötietoja** eli henkilön tunnistamiseen liittyviä tietoja ((PII)) tunnistettavissa olevista elävistä henkilöistä. Tähän sisältyy [monenlaista ei-henkilökohtaista dataa](https://ec.europa.eu/info/law/law-topic/data-protection/reform/what-personal-data_en) joka _yhdessä_ voi tunnistaa henkilön. Eettiset haasteet voivat liittyä _tietosuojaan_, _datan omistajuuteen_, sekä niihin liittyviin aiheisiin, kuten _tietoon perustuvaan suostumukseen_ ja _immateriaalioikeuksiin_ käyttäjien näkökulmasta.

Algoritmien suunnitteluun liittyvät toimet koskevat **tietoaineistojen**, keräämistä ja kuratointia sekä niiden käyttöä **datamallien** kouluttamiseen ja käyttöönottoon, jotta ne ennustavat tuloksia tai automatisoivat päätöksiä todellisen maailman tilanteissa. Eettisiä haasteita voi syntyä _tietoaineiston vinoumista_, _datan laatuun_ liittyvistä ongelmista, _epäoikeudenmukaisuudesta_ ja _vääristelyistä_ algoritmeissa – mukaan lukien eräät luonteeltaan systeemiset ongelmat.

Molemmissa tapauksissa eettiset haasteet tuovat esiin alueita, joilla toimintamme voi olla ristiriidassa yhteisten arvojemme kanssa. Näiden huolenaiheiden havaitsemiseksi, lieventämiseksi, minimoimiseksi tai poistamiseksi meidän on kysyttävä toimistamme moraalisia ”kyllä vai/ei” -kysymyksiä ja ryhdyttävä tarvittaessa korjaaviin toimiin. Tarkastellaan joitakin eettisiä haasteita ja niiden herättämiä moraalisia kysymyksiä:


#### 2.1 Datan omistajuus

Datan kerääminen koskee usein henkilötietoja, joiden avulla voidaan tunnistaa rekisteröidyt. [Datan omistajuudessa](https://permission.io/blog/data-ownership) on kyse _hallinnasta_ ja [_käyttäjän oikeuksista_](https://permission.io/blog/data-ownership) datan luomiseen, käsittelyyn ja levittämiseen liittyen. 

Meidän on kysyttävä seuraavat moraaliset kysymykset: 

 * Kuka omistaa datan? (käyttäjä vai organisaatio)
 * Mitä oikeuksia rekisteröidyillä on? (esim. pääsy tietoihin, tietojen poistaminen ja siirrettävyys)
 * Mitä oikeuksia organisaatioilla on? (esim. haitallisten käyttäjäarvostelujen oikaiseminen)

#### 2.2 Tietoon perustuva suostumus

[Tietoon perustuva suostumus](https://legaldictionary.net/informed-consent/) tarkoittaa sitä, että käyttäjät hyväksyvät jonkin toimenpiteen (kuten datan keräämisen) niin, että heillä on _täysi ymmärrys_ asiaan liittyvistä seikoista, kuten tarkoituksesta, mahdollisista riskeistä ja vaihtoehdoista. 

Tässä pohdittavia kysymyksiä ovat:

 * Antoiko käyttäjä eli (rekisteröity) luvan tietojen keräämiseen ja käyttöön?
 * Ymmärsikö käyttäjä, mihin tarkoitukseen tiedot kerättiin?
 * Ymmärsikö käyttäjä osallistumisensa mahdolliset riskit?

#### 2.3 Immateriaalioikeudet

[Immateriaalioikeus](https://en.wikipedia.org/wiki/Intellectual_property) tarkoittaa ihmisen luovan toiminnan tuloksena syntyvää aineetonta omaisuutta, jolla voi _olla taloudellista arvoa_ yksityishenkilöille tai yrityksille. 

Tässä pohdittavia kysymyksiä ovat:

 * Oliko kerätyllä datalla taloudellista arvoa käyttäjälle tai yritykselle?
 * Onko **käyttäjällä** tässä immateriaalioikeuksia?
 * Onko **organisaatiolla** tässä immateriaalioikeuksia?
 * Jos tällaisia oikeuksia on, miten suojaamme niitä?

#### 2.4 Tietosuoja

[Tietosuoja](https://www.northeastern.edu/graduate/blog/what-is-data-privacy/) eli tietojen yksityisyys tarkoittaa käyttäjän yksityisyyden ja henkilöllisyyden suojaamista henkilötietojen osalta. 

Tässä pohdittavia kysymyksiä ovat:

 * Onko käyttäjien (henkilökohtainen) data suojattu murroilta ja vuodoilta?
 * Onko käyttäjien data vain valtuutettujen käyttäjien saatavilla ja vain asianmukaisissa tilanteissa?
 * Säilyykö käyttäjien anonymiteetti, kun dataa jaetaan tai levitetään?
 * Voisiko jonkun henkilöllisyyden selvittää yhdistämällä tämän tietoaineiston muihin tietoihin?


#### 2.5 Oikeus tulla unohdetuksi

Oikeus [tulla unohdetuksi](https://en.wikipedia.org/wiki/Right_to_be_forgotten) eli [oikeus tietojen poistamiseen](https://www.gdpreu.org/right-to-be-forgotten/) tarjoaa käyttäjille lisäsuojaa henkilötiedoille. Se antaa käyttäjille erityisesti oikeuden pyytää henkilötietojensa poistamista internet-hauista ja muista paikoista _tietyissä olosuhteissa_ – näin he voivat aloittaa verkossa alusta ilman, että menneitä tekoja käytetään heitä vastaan.

Tässä pohdittavia kysymyksiä ovat:

 * Voivatko rekisteröidyt pyytää tietojensa poistamista järjestelmässä?
 * Pitäisikö käyttäjän suostumuksen peruuttamisen käynnistää tietojen automaattinen poistaminen?
 * Kerättiinkö tietoja ilman suostumusta tai laittomin keinoin?
 * Noudatammeko viranomaisten tietosuojasäädöksiä?


#### 2.6 Tietoaineiston vinouma

Tietoaineiston eli [keruun vinouma](http://researcharticles.com/index.php/bias-in-data-collection-in-research/) tarkoittaa sitä, että algoritmin kehittämiseen valitaan _epäedustava_ osa datasta, mikä voi johtaa epäoikeudenmukaisiin tuloksiin eri ryhmien kohdalla. Vinouman tyyppejä ovat valinta- tai otantavinouma, vapaaehtoisuuteen liittyvä vinouma ja mittausvälineen vinouma. 

Tässä pohdittavia kysymyksiä ovat:

 * Rekrytoimmeko edustavan joukon rekisteröityjä?
 * Testasimmeko keräämämme tai kuratoimamme tietoaineiston erilaisten vinoumien varalta?
 * Voimmeko lieventää tai poistaa havaitut vinoumat?

#### 2.7 Datan laatu

[Datan laadussa](https://lakefs.io/data-quality-testing/) tarkastellaan algoritmien kehittämiseen käytetyn kuratoidun tietoaineiston kelpoisuutta ja varmistetaan, että sen piirteet ja tietueet täyttävät tekoälytarkoituksemme edellyttämän tarkkuuden ja yhdenmukaisuuden vaatimukset.

Tässä pohdittavia kysymyksiä ovat:

 * Tallensimmeko käyttötapaustamme varten kelvollisia _piirteitä_ ?
 * Tallennettiinko data _johdonmukaisesti_ eri tietolähteissä?
 * Onko tietoaineisto _kattava_ erilaisissa olosuhteissa tai tilanteissa?
 * Onko tieto tallennettu _tarkasti_ todellisuutta vastaavalla tavalla?

#### 2.8 Algoritmien oikeudenmukaisuus

[Algoritmien oikeudenmukaisuuden arvioinnissa](https://towardsdatascience.com/what-is-algorithm-fairness-3182e161cf9f) tarkistetaan, syrjiikö algoritmin suunnittelu järjestelmällisesti tiettyjä rekisteröityjen alaryhmiä, mikä voi aiheuttaa [mahdollisia haittoja](https://docs.microsoft.com/en-us/azure/machine-learning/concept-fairness-ml) resurssien _jakamisessa_ (eli kun kyseiseltä ryhmältä evätään tai pidätetään resursseja) sekä _palvelun laadussa_ (eli kun tekoäly ei ole yhtä tarkka joidenkin alaryhmien kohdalla kuin muiden.). 

Tässä pohdittavia kysymyksiä ovat:

 * Arvioimmeko mallin tarkkuutta eri alaryhmien ja olosuhteiden kohdalla?
 * Tarkastelimmeko järjestelmää mahdollisten haittojen, (esim. stereotypioiden,)?
 * varalta? Voimmeko muokata dataa tai kouluttaa malleja uudelleen havaittujen haittojen lieventämiseksi?

Tutustu esimerkiksi [tekoälyn oikeudenmukaisuuden tarkistuslistoihin](https://query.prod.cms.rt.microsoft.com/cms/api/am/binary/RE4t6dA) saadaksesi lisätietoja.

#### 2.9 Vääristely

[Datan vääristelyssä](https://www.sciencedirect.com/topics/computer-science/misrepresentation) pohditaan, esitämmekö rehellisesti raportoidusta datasta saatuja oivalluksia harhaanjohtavasti halutun kertomuksen tukemiseksi. 

Tässä pohdittavia kysymyksiä ovat:

 * Raportoimmeko puutteellisia tai virheellisiä tietoja?
 * Visualisoimmeko dataa tavalla, joka johtaa harhaanjohtaviin päätelmiin?
 * Käytämmekö valikoituja tilastollisia menetelmiä tulosten manipulointiin?
 * Onko olemassa vaihtoehtoisia selityksiä, jotka voivat johtaa erilaiseen päätelmään?

#### 2.10 Vapaa valinta

Vapaan valinnan [illuusio](https://www.datasciencecentral.com/profiles/blogs/the-illusion-of-choice) syntyy, kun järjestelmän ”valinta-arkkitehtuurit” ohjaavat päätöksentekoalgoritmien avulla ihmisiä haluttuun lopputulokseen, vaikka heille näyttää jäävän vaihtoehtoja ja päätösvaltaa. Tällaiset [pimeät suunnittelumallit](https://www.darkpatterns.org/) voivat aiheuttaa käyttäjille sosiaalista ja taloudellista haittaa. Koska käyttäjien päätökset vaikuttavat käyttäytymisprofiileihin, nämä toimet voivat ohjata tulevia valintoja ja vahvistaa tai laajentaa haittojen vaikutuksia.

Tässä pohdittavia kysymyksiä ovat:

 * Ymmärsikö käyttäjä valintansa seuraukset?
 * Oliko käyttäjä tietoinen (vaihtoehtoisista) valinnoista sekä niiden eduista ja haitoista?
 * Voiko käyttäjä myöhemmin perua automatisoidun tai vaikutetun valinnan?

### 3. Tapaustutkimukset

Näiden eettisten haasteiden tarkasteleminen todellisen maailman konteksteissa onnistuu hyvin tapaustutkimusten avulla. Ne tuovat esiin mahdolliset haitat ja seuraukset yksilöille ja yhteiskunnalle silloin, kun tällaiset eettiset rikkomukset sivuutetaan. 

Tässä muutamia esimerkkejä:

| Eettinen haaste | Tapaustutkimus  | 
|--- |--- |
| **Tietoon perustuva suostumus** | 1972 - [Tuskegeen kuppatutkimus](https://en.wikipedia.org/wiki/Tuskegee_Syphilis_Study) Tutkimukseen osallistuneille afroamerikkalaisille miehille luvattiin maksutonta sairaanhoitoa _mutta heitä johdettiin harhaan_ tutkijoiden toimesta, sillä he eivät kertoneet osallistujille näiden diagnoosista tai hoidon saatavuudesta. Monet osallistujat kuolivat, ja myös heidän kumppaninsa tai lapsensa kärsivät; tutkimus kesti 40 vuotta. | 
| **Tietosuoja** |  2007 – [Netflixin Data Prize -kilpailussa](https://www.wired.com/2007/12/why-anonymous-data-sometimes-isnt/) tutkijoille annettiin _10 miljoonaa anonymisoitua elokuva-arviota 50 000 asiakkaalta_ suosittelualgoritmien parantamiseksi. Tutkijat pystyivät kuitenkin yhdistämään anonymisoidut tiedot henkilöitä yksilöiviin tietoihin _ulkoisissa tietoaineistoissa_ (esimerkiksi IMDb-kommenteissa) ja siten käytännössä poistamaan joidenkin Netflix-tilaajien anonymiteetin.|
| **Aineistonkeruun vinouma**  | 2013 – Bostonin kaupunki [kehitti Street Bump -sovelluksen](https://www.boston.gov/transportation/street-bump), jonka avulla asukkaat saattoivat ilmoittaa kuopista ja kaupunki sai parempia tietoja teistä ongelmien löytämiseksi ja korjaamiseksi. Pienituloisilla [ihmisillä oli kuitenkin harvemmin autoja ja puhelimia](https://hbr.org/2013/04/the-hidden-biases-in-big-data), minkä vuoksi heidän katujensa ongelmat jäivät sovelluksessa näkymättömiin. Kehittäjät työskentelivät tutkijoiden kanssa _yhdenvertaisen pääsyn ja digitaalisen kuilun_ oikeudenmukaisuuteen liittyvien ongelmien parissa. |
| **Algoritminen oikeudenmukaisuus** | 2018 – [Gender Shades -tutkimuksessa](http://gendershades.org/overview.html) mitattiin kaupallisten luokittelijoiden virheprosenttien eroja arvioiduissa ihonsävy- ja binäärisissä sukupuoliryhmissä. Apple Cardista vuonna 2019 esitetyt erilliset valitukset herättivät oikeudenmukaisuuteen liittyviä huolia; [New Yorkin viranomaisen vuonna 2021 tekemässä tutkinnassa](https://www.dfs.ny.gov/reports_and_publications/press_releases/pr202103231) ei **havaittu** näyttöä lainvastaisesta syrjinnästä, mutta siinä tunnistettiin puutteita läpinäkyvyydessä ja asiakaspalvelussa. Erota toisistaan väite, havaittu ero ja oikeudellinen ratkaisu. |
| **Tietojen harhaanjohtava esittäminen** | 2020 – [Georgian kansanterveysvirasto julkaisi COVID-19-kaavioita](https://www.vox.com/covid-19-coronavirus-us-response-trump/2020/5/18/21262265/georgia-covid-19-cases-declining-reopening) jotka vaikuttivat johtavan kansalaisia harhaan vahvistettujen tapausten kehityksestä, sillä vaaka-akselin tiedot eivät olleet aikajärjestyksessä. Tämä havainnollistaa harhaanjohtamista visualisointikikoilla. |
| **Vapaan valinnan illuusio** | 2020 – Oppimissovellus [ABCmouse maksoi $10 miljoonaa dollaria päästäkseen sovintoon FTC:n kantelussa](https://www.washingtonpost.com/business/2020/09/04/abcmouse-10-million-ftc-settlement/) jossa vanhemmat oli saatu maksamaan tilauksista, joita he eivät pystyneet peruuttamaan. Tämä havainnollistaa valinta-arkkitehtuurin synkkiä suunnittelumalleja, joissa käyttäjiä ohjattiin mahdollisesti haitallisiin valintoihin. |
| **Tietosuoja ja käyttäjien oikeudet** | 2021 – Uutisointi [Facebookin tiedoista, jotka paljastuivat yli 530 miljoonalta käyttäjältä](https://www.npr.org/2021/04/09/986005820/after-data-breach-exposes-530-million-facebook-says-it-will-not-notify-users) herätti kysymyksiä ilmoituskäytännöistä ja läpinäkyvyydestä. Tämä ei ollut erillisen [2019 $5 miljardin dollarin FTC:n tietosuojasovinnon](https://www.ftc.gov/news-events/news/press-releases/2019/07/ftc-imposes-5-billion-penalty-sweeping-new-privacy-restrictions-facebook)syy. Erota dokumentoidut tapahtumat, oikeudelliset ratkaisut ja oma eettinen arviosi. |

Haluatko tutustua useampiin tapaustutkimuksiin? Katso nämä resurssit:

* [Ethics Unwrapped](https://ethicsunwrapped.utexas.edu/case-studies) – eettisiä pulmia monilta eri toimialoilta. 
* [Data Science Ethics -kurssi](https://www.coursera.org/learn/data-science-ethics#syllabus) – käsittelee merkittäviä tapaustutkimuksia.
* [Missä on menty pieleen](https://deon.drivendata.org/examples/) – Deon-tarkistuslista esimerkkeineen

> 🚨 Pohdi näkemiäsi tapaustutkimuksia: oletko kohdannut elämässäsi vastaavan eettisen haasteen tai kärsinyt siitä? Keksitkö ainakin yhden muun tapaustutkimuksen, joka havainnollistaa jotakin tässä osiossa käsiteltyä eettistä haastetta?

## Soveltava etiikka

Olemme käsitelleet etiikan käsitteitä ja haasteita sekä tapaustutkimuksia todellisen maailman konteksteissa. Mutta miten aloitamme _eettisten periaatteiden ja käytäntöjen soveltamisen_ hankkeissamme? Ja miten _teemme_ näistä käytännöistä toimivia paremman hallinnon saavuttamiseksi? Tutustutaan joihinkin todellisen maailman ratkaisuihin: 

### 1. Ammattieettiset ohjeistot

Ammattieettiset ohjeistot ovat yksi keino, jolla organisaatiot voivat ”kannustaa” jäseniään noudattamaan eettisiä periaatteitaan ja toiminta-ajatustaan. Ohjeistot ovat _moraalisia suuntaviivoja_ ammatilliseen käyttäytymiseen, ja ne auttavat työntekijöitä tai jäseniä tekemään organisaationsa periaatteiden mukaisia päätöksiä. Niiden toimivuus riippuu jäsenten vapaaehtoisesta noudattamisesta; monet organisaatiot tarjoavat kuitenkin lisäpalkkioita ja määräävät seuraamuksia kannustaakseen jäseniä noudattamaan ohjeistoa.

Esimerkkejä:

 * [Oxford Munich](http://www.code-of-ethics.org/code-of-conduct/) eettinen ohjeisto
 * [Data Science Associationin](http://datascienceassn.org/code-of-conduct.html) toimintaohjeisto (laadittu vuonna 2013)
 * [ACM:n eettinen ohjeisto ja ammatillinen toimintaohje](https://www.acm.org/code-of-ethics) (vuodesta 1993)

> 🚨 Kuulutko ammatilliseen tekniikan tai datatieteen järjestöön? Tutustu sen verkkosivustoon ja selvitä, onko sillä määritelty ammattieettinen ohjeisto. Mitä tämä kertoo järjestön eettisistä periaatteista? Miten se ”kannustaa” jäseniään noudattamaan ohjeistoa?

### 2. Eettiset tarkistuslistat

Ammattieettiset ohjeistot määrittelevät ammatinharjoittajilta edellytettävän _eettisen toiminnan_ , mutta niiden [tunnetut rajoitukset](https://resources.oreilly.com/examples/0636920203964/blob/master/of_oaths_and_checklists.md) vaikeuttavat niiden valvontaa erityisesti suurissa hankkeissa. Siksi monet datatieteen asiantuntijat [suosittelevat tarkistuslistoja](https://resources.oreilly.com/examples/0636920203964/blob/master/of_oaths_and_checklists.md), joilla voidaan **yhdistää periaatteet käytäntöihin** määrätietoisemmin ja käytännönläheisemmin. 

Tarkistuslistat muuntavat kysymykset ”kyllä/tai ei” -tehtäviksi, jotka voidaan ottaa käyttöön ja joita voidaan seurata osana tuotteen tavanomaista julkaisuprosessia. 

Esimerkkejä:

 * [Deon](https://deon.drivendata.org/) – yleiskäyttöinen datan etiikan tarkistuslista, joka perustuu [alan suosituksiin](https://deon.drivendata.org/#checklist-citations) ja jonka komentorivityökalu helpottaa sen käyttöönottoa.
 * [Tietosuojan auditoinnin tarkistuslista](https://cyber.harvard.edu/ecommerce/privacyaudit.html) – antaa yleisiä ohjeita tietojen käsittelyyn oikeudellisen ja yhteiskunnallisen altistumisen näkökulmista.
 * [Tekoälyn oikeudenmukaisuuden tarkistuslista](https://www.microsoft.com/en-us/research/project/ai-fairness-checklist/) – tekoälyn ammattilaisten laatima apuväline oikeudenmukaisuustarkistusten käyttöönottoon ja integroimiseen tekoälyn kehityssykleihin.
 * [22 kysymystä datan ja tekoälyn etiikasta](https://medium.com/the-organization/22-questions-for-ethics-in-data-and-ai-efb68fd19429) – väljempi viitekehys, joka on jäsennelty eettisten kysymysten alustavaan tarkasteluun suunnittelussa, toteutuksessa ja organisaation toiminnassa.

### 3. Etiikkaa koskeva sääntely

Etiikassa määritellään yhteisiä arvoja ja pyritään toimimaan oikein _vapaaehtoisesti_. **Vaatimustenmukaisuus** tarkoittaa _lain noudattamista_ siellä, missä siitä on säädetty, ja siltä osin kuin siitä on säädetty. **Hallinto** kattaa laajasti kaikki ne keinot, joilla organisaatiot toimivat eettisten periaatteiden valvomiseksi ja voimassa olevien lakien noudattamiseksi.

Nykyään hallinto ilmenee organisaatioissa kahdella tavalla. Ensinnäkin siinä määritellään **eettisen tekoälyn** periaatteet ja otetaan käyttöön käytäntöjä niiden toteuttamiseksi organisaation kaikissa tekoälyyn liittyvissä hankkeissa. Toiseksi siinä varmistetaan kaikkien hallituksen määräämien **tietosuojasäännösten** noudattaminen niillä alueilla, joilla organisaatio toimii.

Esimerkkejä tietosuojaa ja yksityisyyttä koskevasta sääntelystä:

 * `1974`, [Yhdysvaltain Privacy Act](https://www.justice.gov/opcl/privacy-act-1974) – säätelee _liittovaltion hallinnon._ henkilötietojen keräämistä, käyttöä ja luovuttamista.
 * `1996`, [Yhdysvaltain sairausvakuutusten siirrettävyyttä ja vastuuvelvollisuutta koskeva laki (HIPAA)](https://www.cdc.gov/phlp/publications/topic/hipaa.html) – suojaa terveystietoja.
 * `1998`, [Yhdysvaltain lasten verkkoyksityisyyden suojaa koskeva laki (COPPA)](https://www.ftc.gov/enforcement/rules/rulemaking-regulatory-reform-proceedings/childrens-online-privacy-protection-rule) – suojaa alle 13-vuotiaiden lasten tietosuojaa.
 * `2018`, [Yleinen tietosuoja-asetus (GDPR)](https://gdpr-info.eu/) – määrittelee käyttäjien oikeudet sekä tietosuojaa ja yksityisyyttä koskevat säännöt.
 * `2018`, [Kalifornian kuluttajien tietosuojalaki (CCPA)](https://www.oag.ca.gov/privacy/ccpa) antaa kuluttajille lisää _oikeuksia_ omiin (henkilökohtaisiin) tietoihinsa.
 * `2021`, Kiinan [henkilötietojen suojalaki](https://www.reuters.com/world/china/china-passes-new-personal-data-privacy-law-take-effect-nov-1-2021-08-20/) hyväksyttiin, ja se tuli voimaan 1. marraskuuta 2021. Kyseessä on historiallinen merkkipaalu, ei yhteenveto kaikista nykyisistä velvoitteista. Tarkista sovellettava laki ja viranomaisohjeet oman lainkäyttöalueesi ja ajankohdan mukaan.

> 🚨 Euroopan unionin määrittelemä GDPR eli (yleinen tietosuoja-asetus) on yhä yksi vaikutusvaltaisimmista tietosuojasäädöksistä. Tiesitkö, että siinä määritellään myös [kahdeksan käyttäjän oikeutta](https://www.freeprivacypolicy.com/blog/8-user-rights-gdpr) kansalaisten digitaalisen yksityisyyden ja henkilötietojen suojaamiseksi? Lue, mitä nämä oikeudet ovat ja miksi ne ovat tärkeitä.


### 4. Eettinen kulttuuri

Huomaa, että seuraavien välillä on yhä aineeton kuilu: _vaatimustenmukaisuuden_ (eli sen, että tehdään riittävästi ”lain kirjaimen” täyttämiseksi,) ja [rakenteellisiin ongelmiin](https://www.coursera.org/learn/data-science-ethics/home/week/4) (puuttumisen, kuten jähmettymiseen, tiedon epäsymmetriaan ja jakautumisen epäoikeudenmukaisuuteen,) jotka voivat nopeuttaa tekoälyn aseellistamista. 

Viimeksi mainittu edellyttää [yhteistyöhön perustuvia lähestymistapoja eettisen kulttuurin määrittelyyn](https://towardsdatascience.com/why-ai-ethics-requires-a-culture-driven-approach-26f451afa29f) niin, että ne luovat tunnesiteitä ja johdonmukaisia yhteisiä arvoja _organisaatioiden_ lisäksi myös alalle. Tämä edellyttää entistä [virallisempia datan eettisiä kulttuureja](https://www.codeforamerica.org/news/formalizing-an-ethical-data-culture/) organisaatioissa – ja mahdollisuutta, että _kuka tahansa_ voi [vetää Andon-narusta](https://en.wikipedia.org/wiki/Andon_(manufacturing)) (ja ottaa eettiset huolenaiheet esiin jo prosessin alkuvaiheessa) sekä tehdä _eettisistä arvioinneista_ (esimerkiksi rekrytoinnissa) keskeisen kriteerin tekoälyhankkeiden tiimien muodostamiselle.

---

## [Luennon jälkeinen tietovisa](https://ff-quizzes.netlify.app/en/ds/quiz/3) 🎯

## Kertaus ja itseopiskelu 

Kurssit ja kirjat auttavat ymmärtämään etiikan keskeisiä käsitteitä ja haasteita, kun taas tapaustutkimukset ja työkalut tukevat etiikan soveltamista todellisen maailman tilanteissa. Tässä muutamia aloitukseen sopivia resursseja.

* [Machine Learning For Beginners](https://github.com/microsoft/ML-For-Beginners/blob/main/1-Introduction/3-fairness/README.md) – Microsoftin oppitunti oikeudenmukaisuudesta.
* [Principles of Responsible AI](https://docs.microsoft.com/en-us/learn/modules/responsible-ai-principles/) – Microsoft Learnin maksuton oppimispolku.
* [Ethics and Data Science](https://resources.oreilly.com/examples/0636920203964) – O'Reillyn e-kirja (M. Loukides, H. Mason ym.)
* [Data Science Ethics](https://www.coursera.org/learn/data-science-ethics#syllabus) – Michiganin yliopiston verkkokurssi.
* [Ethics Unwrapped](https://ethicsunwrapped.utexas.edu/case-studies) – tapaustutkimuksia Texasin yliopistolta.

## Tehtävä

[Kirjoita tapaustutkimus datan etiikasta](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->