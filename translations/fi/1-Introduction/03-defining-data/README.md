# Datan Määrittely

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/fi/03-DefiningData.f800817186949e07.webp)|
|:---:|
|Datan määrittely - _Sketchnote by [@nitya](https://twitter.com/nitya)_ |

Data koostuu tosiasioista, havainnoista ja mittauksista, joita käytetään kysymysten tutkimiseen ja tietoon perustuvien päätösten tukemiseen. Yksi **datapiste** on yksittäinen havainto tai arvo **tietojoukossa**, toisiinsa liittyvien tietojen kokoelma. Tietojoukkojen muodot ja rakenteet vaihtelevat niiden lähteen ja käyttötarkoituksen mukaan. Esimerkiksi kuukausiansiot voivat olla taulukkolaskentatiedostossa, kun taas älykello voi tallentaa sykemittauksia JavaScript Object Notation -muodossa (**JSON**), joka on nimettyjä arvoja ja sisäkkäisiä objekteja sisältävä tekstimuoto. Yksi tietojoukko voi sisältää useita tietotyyppejä.

Tämä oppitunti keskittyy datan tunnistamiseen ja luokitteluun sen ominaisuuksien ja lähteiden mukaan.

## Oppimistavoitteet ja ennakkovaatimukset

Johdantotuntien jälkeen luokittelet esitystapoja, erotat määrälliset arvot luokkakoodeista ja selität tutkijan näkökulmasta ensi- ja toissijaisen aineiston eron. Ohjelmointia ei tarvita. Harjoittele luokituksen perustelemista tiedostotunnisteiden ulkoa opettelun sijaan.

## [Ennakkotehtävä](https://ff-quizzes.netlify.app/en/ds/quiz/4)

## Kuinka dataa kuvataan

### Raakadatan

Raakadata on dataa, joka säilytetään siinä muodossa, jossa se kerättiin, ennen analyysissä käytettäviä muunnoksia. Sillä voi jo olla rakenne: anturin alkuperäinen CSV-vienti on silti raakadataa. Tarkista lähdemuoto, yksiköt ja puuttuvat arvot ennen tietojen muuttamista ja säilytä alkuperäinen kopio. Rakenteinen, puolirakenteinen ja rakenteeton kuvaavat tietojen järjestystä, eivät sitä, onko dataa analysoitu.

### Kvantitatiivinen Data

Kvantitatiivinen data koostuu numeerisista havainnoista tietoaineistossa, joita voidaan tyypillisesti analysoida, mitata ja käyttää matemaattisesti. Esimerkkejä kvantitatiivisesta datasta ovat: maan väestö, henkilön pituus tai yrityksen neljännesvuositulokset. Jatkoanalyysin avulla kvantitatiivista dataa voidaan käyttää esimerkiksi ilmanlaatuindeksin (AQI) kausivaihteluiden tutkimiseen tai ruuhka-aikojen todennäköisyyden arvioimiseen tyypillisenä arkipäivänä.

### Kvalitatiivinen Data

Laadullinen data kuvaa luokkia tai ominaisuuksia määrien sijaan. Luokat voidaan kirjata objektiivisesti (auton malli) tai subjektiivisesti (henkilön mielipide). Puhelinnumero on tunniste, ei suure: puhelinnumeroiden keskiarvon laskemisella ei ole mielekästä merkitystä. Tallenna tunnisteet merkkijonoina, jotta etunollat ja kansainväliset etuliitteet säilyvät. Aikaleimat ovat ajallista dataa: aikaleimojen välisillä eroilla voidaan mitata kestoja. Vapaamuotoiset kommentit ovat laadullista sisältöä, mutta eivät välttämättä kuulu kiinteään luokkajoukkoon.

### Rakenteellinen Data

Rakenteinen data noudattaa määriteltyä skeemaa, joka koostuu yleensä riveistä ja sarakkeista. Jokaisella sarakkeella on nimetty merkitys ja odotettu tyyppi. Validointisäännöt auttavat varmistamaan arvojen käyttökelpoisuuden: puhelinnumerokenttä voi edellyttää kansainvälistä etuliitettä ja oikeaa numeromerkkien määrää, ja arvo tallennetaan tekstinä, jotta se säilyttää `+` ja alkunollat. Säännön tulisi sopia tarkoitukseen ja ihmisiin, joita tiedot kuvaavat, eikä olettaa, että kaikkien maiden muoto on sama.

Rakenteellisen datan etuna on, että sitä voidaan järjestää siten, että sitä voidaan yhdistää muuhun rakenteelliseen dataan. Koska data on suunniteltu tiettyyn rakenteeseen, rakenteen muuttaminen voi kuitenkin vaatia paljon työtä. Esimerkiksi sähköpostisarakkeen lisääminen asiakastietojen taulukkoon, joka ei saa olla tyhjä, tarkoittaa, että sinun on päätettävä, miten lisäät nämä arvot olemassa oleviin asiakasriveihin datassa.

Esimerkkejä rakenteisesta datasta: johdonmukaisesti taulukkomuotoinen laskentataulukko, relaatiotaulu tai kiinteän skeeman mukaisesti viedyt pankkitapahtumat. Puhelinnumero on kentän arvo, ei aineiston rakenne; skannattu tiliote on kuva eikä taulukko, ennen kuin sen sisältö on poimittu.

### Rakenteeton Data

Jäsentämätön sisältö ei sovi suoraan kiinteään kenttätaulukkoon. Esimerkkejä ovat asiakkaan kommentin teksti, äänitallenne tai valokuva. Näillä tiedostoilla on silti tekniset muodot ja koodaussäännöt; ”jäsentämätön” ei tarkoita ”rakenteetonta”.

Analysoidaksesi tätä sisältöä taulukkona voit ensin poimia ominaisuuksia, kuten sanamääriä tai kuvien mittoja. Säilytä alkuperäinen sisältö ja dokumentoi, miten nämä ominaisuudet on johdettu. Anturitietue, jossa on nimetyt lämpötila- ja painekentät, on yleensä rakenteinen tai puolirakenteinen, vaikka jotkin arvot puuttuisivat tai olisivat virheellisiä.

Esimerkkejä rakenteettomasta datasta: tekstitiedostot, tekstiviestit, videotiedostot

### Puolistrukturoitu Data

Puolistrukturoitu data sisältää piirteitä, jotka yhdistävät rakenteellisen ja rakenteettoman datan ominaisuuksia. Se ei tyypillisesti noudata sarakkeiden ja rivien muotoa, mutta on järjestetty rakenteellisesti ja saattaa noudattaa kiinteää muotoa tai sääntöjä. Rakenne vaihtelee lähteittäin, kuten tarkkaan määritelty hierarkia tai joustavampi rakenne, joka mahdollistaa uuden tiedon helpon integroinnin. Metadata ovat indikaattoreita, jotka auttavat päättämään, miten data on järjestetty ja tallennettu, ja niitä kutsutaan eri nimillä datan tyypistä riippuen. Yleisiä metadatan nimiä ovat tagit, elementit, entiteetit ja attribuutit. Esimerkiksi tyypillisellä sähköpostiviestillä on otsikko, runko ja vastaanottajalista, ja sitä voidaan järjestää lähettäjän tai lähetysajan mukaan.

Esimerkkejä puolistrukturoidusta datasta: HTML ja sisäkkäinen JavaScript Object Notation (JSON). Sarakkeiltaan yhdenmukainen CSV on yleensä rakenteista taulukkomuotoista dataa; JSON-asiakirja voi myös noudattaa tiukkaa skeemaa. Luokittele todellinen esitysmuoto ja kentät, älä pelkkää tiedostopäätettä. Yksi tietojoukko voi sisältää samanaikaisesti määrällisiä arvoja, kategorisia tunnisteita ja jäsentämättömiä kommentteja.

## Datan Lähteet

Tietolähde on paikka, jossa data tuotettiin tai hankittiin. **Ensisijainen data** kerätään suoraan tutkijan nykyistä tutkimusta varten; **toissijainen data** on kerätty aiemmin tai jonkun muun toimesta ja sitä käytetään uudelleen. Ero riippuu siitä, kuka kysymyksen esittää ja miksi data kerättiin, ei siitä, tuliko se API:n vai tiedoston kautta. Sademetsähavainnot voivat olla ensisijaista dataa kenttätutkimusryhmälle ja toissijaista dataa toiselle ryhmälle, joka käyttää niitä uudelleen.

Tietokannat ovat yleinen lähde, ja ne käyttävät tietokannan hallintajärjestelmää datan ylläpitoon, jossa käyttäjät käyttävät kyselyjä tutkiakseen dataa. Tiedostojen datalähteet voivat olla ääni-, kuva- ja videotiedostoja sekä taulukkolaskentatiedostoja, kuten Excel. Internet-lähteet ovat yleinen paikka datan ylläpitoon, jossa sekä tietokannat että tiedostot löytyvät. Sovellusrajapinnat eli API:t antavat kehittäjille keinon jakaa dataa ulkoisille käyttäjille internetin kautta, kun taas verkkosivujen tietojen poiminta eli web scraping kerää dataa verkkosivulta. [Työskentely datan kanssa](../../../../../../../../../2-Working-With-Data) -oppitunnit keskittyvät eri datalähteiden käyttöön.

## Yhteenveto

Tässä oppitunnissa olemme oppineet:

- Mitä data on
- Miten data kuvataan
- Miten data luokitellaan ja luokitellaan
- Mistä dataa löytyy

## 🚀 Haaste

Käytä Kaggle-sivuston [aineistohakutyökalua](https://www.kaggle.com/datasets) löytääksesi 3–5 aineistoa. Tarkista kunkin aineiston lisenssi ja käyttövaatimukset ja luokittele sitten sen todellinen sisältö:

- Mitkä kentät ovat määrällisiä, laadullisia tai ajallisia? Tietojoukko voi sisältää kaikkia kolmea.
- Onko data rakenteista, rakenteetonta vai puolirakenteista?

## [Luentotehtävä](https://ff-quizzes.netlify.app/en/ds/quiz/5)



## Kertausta ja Itseopiskelua

- Tämä Microsoft Learn -yksikkö, nimeltään [Identify data formats](https://learn.microsoft.com/en-us/training/modules/explore-core-data-concepts/2-data-formats?pivots=text), tarjoaa yksityiskohtaisen erittelyn rakenteellisesta, puolistrukturoidusta ja rakenteettomasta datasta.

## Tehtävä

[Datasetien luokittelu](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->