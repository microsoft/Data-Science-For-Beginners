# Muutosloki

Tässä muutoslokissa kirjataan englanninkieliseen opetussuunnitelmaan tehdyt oppijoille näkyvät muutokset ja
sen ylläpitämiseen käytetyt tarkistukset. Jos palaat kurssille,
aloita uusimmasta merkinnästä.

Oppituntien etenemisreitti löytyy [opinto-oppaasta](study_guide.md).
Toistettavat komennot ja kunkin tarkistuksen rajoitukset löytyvät tiedostosta
[VALIDATION.md](VALIDATION.md). Julkaisemattoman osion merkintä ei tarkoita, että
muutokset olisi jo yhdistetty tai otettu käyttöön.

## Julkaisematon

Kurssia ja käyttöönottoa koskevat kysymykset käsitellään nyt
[erillisellä Discord-kanavalla](https://aka.ms/foundry/discord).
Toistettavat virheilmoitukset ja ominaisuuspyynnöt kuuluvat edelleen GitHub Issues -palveluun, ja tietoturvaan liittyvät
ilmoitukset käsitellään edelleen yksityisesti ohjeiden mukaisesti, jotka on kuvattu tiedostossa `SECURITY.md`.

Näitä Studio-seurantakorjauksia ja validointihuomioita ei sisällytetty
alla olevaan yhdistettyyn päivitykseen.

### Studion seuranta

- **PDF-asettelu**: Lisättiin sivumarginaalit ja otsikot pidettiin yhdessä niitä seuraavan
  sisällön kanssa, jotta viedyn kurssin luettavuus paranisi.
- **Studion kirjautumisohjeet**: Lisättiin ohjeet kirjautumiseen koko selaimessa sekä tarkistukset,
  joilla varmistetaan, että Studio käyttää hyväksyttyä tiliä eikä oleteta sen jakavan komentorivin
  käyttäjätunnusta.
- **Palvelun validointia koskeva näyttö**: Korjatussa seurantaraportissa vahvistettiin onnistuneet
  ja virheelliset pyynnöt sekä SDK:n että tunnistautumista käyttävän HTTPS:n kautta, ja rajatun siivouksen onnistuminen varmistettiin. Studion käyttöliittymästä saatu näyttö pidetään erillään näistä
  palvelun toiminnan tarkistuksista ja offline-tilan virheenkäsittelyn regressiotesteistä.
  palvelun toiminnan tarkistuksista ja offline-tilan virheenkäsittelyn regressiotesteistä.
- **Datan lataaminen Studioon**: Korjattiin vain CSV-tiedostoja koskevat ohjeet vastaamaan nykyistä
  Table (mltable) -ohjattua toimintoa. Lataa vain valmisteltu koulutuskansio, joka sisältää
  CSV-tiedoston ja sen `MLTable` lukuohjeet; pidä holdout-data paikallisena.
- **Luokittelun kohdeskeema**: Esikäsittelyapuri nyt nimenomaisesti
  muuntaa `DEATH_EVENT` kokonaisluvuksi MLTable-ohjeissa. Studio
  hylkäsi päätellyt desimaalimuotoiset luokat, vaikka niiden arvot olivat 0 ja 1.
  Korjaus säilyttää CSV-tavut ja erillään pidetyn jaon; aiemmin luodut aineistot
  on versioitava uudelleen sen sijaan, että taustalla olevat tiedostot ylikirjoitettaisiin. Studio vahvisti
  korjatun Integer-kohteen. Opas valitsee myös päivitetyt aineistot uudelleen
  ja tarkistaa validointifoldit uudelleen datavalinnan muuttamisen jälkeen.
- **Studion työn rajoitukset**: Dokumentoitiin käyttöliittymän 15 minuutin vähimmäisarvo kokeilun
  aikakatkaisulle sekä erillinen pinoamisen ohjaus. SDK:n viiden minuutin kokeilut ja
  molempien ensemble-menetelmien nimenomainen käytöstä poistaminen muodostavat eri profiilin;
  hakujen aikakatkaisut tai nollan vähimmäisarvo klusterille eivät takaa kulutusrajaa.
- **Studion tulosten tarkastelu**: Pelkkään navigointiin perustuva näyttö korvattiin
  valmiilla selaimella lähetetyllä kokeella, sekaannusmatriisin tulkinnalla,
  MLflow-ajonaikaisen ympäristön tarkastelulla ja mallin rekisteröinnillä. Edistyneen käyttöönoton
  ohjeissa erotetaan nyt Entran/mukautetun pisteytyksen tuki saatavuudesta
  täsmälliselle kuratoidun ympäristön versiolle; luetteloimaton versio edellyttää
  nimenomaista SDK-varamenettelyä, ei tarkistamatonta uudempaa ajonaikaista ympäristöä.
- **Studion tarjoilua koskeva näyttö**: Studio-koulutettu malli varmistettiin SDK:n
  ja tunnistautumista käyttävän HTTPS:n avulla oikeilla ja virheellisillä pyynnöillä. Selaimen
  Test-paneeli näytti sen sijaan verkkovirheen; opas kirjaa tämän
  ratkaisemattoman käyttöliittymäpolun väittämättä, että palvelutarkistukset todistaisivat selaimessa tapahtuvan
  päättelyn tai ehdottamatta heikompaa tunnistautumista.

## 2026-12-11

Englanninkielinen päivitys yhdistettiin
[#877](https://github.com/microsoft/Data-Science-For-Beginners/pull/877).
Se säilyttää nykyisen 20 oppitunnin rakenteen ja perinteisen Azure Machine Learning
-oppimispolun, mutta päivittää esimerkkejä, selityksiä ja validointia.

Käännökset ja automaattisesti luodut käännösosiot eivät kuulu tähän päivitykseen.
Oppijoiden nykyiset harjoitukset säilyvät harjoituksina: tarkoituksellisia TODO-kohtia ei täytetä
vain automaattisten tarkistusten läpäisemiseksi.

### Lisättiin

- **Aloittelijan opinto-opas**: Kymmenen viikon etenemisreitti, oppituntien tarkistuspisteet, vaiheittaiset
  Python-esimerkit, harjoitusten selitykset ja valinnaiset jatkokurssit Microsoftin
  aloittelijoille suunnatuista kursseista.
- **Nimenomainen validointikattavuus**: Luetteloissa erotellaan suoritettavat
  viittaukset, harjoitusten aloitusasetukset, tyhjät aloituspohjat ja erilliset R-/pilvipolut.
  Muistikirjat suoritetaan uusilla ytimillä, ja tulokset kirjoitetaan
  checkout-hakemiston ulkopuolelle.
- **Regressiotarkistukset**: Testit kattavat johdantoskriptit, paikalliset SQL-testiaineistot,
  tilastot, pandas-esikäsittelyn, R-laskutoimitukset, kaaviot, tietovisat, selainreitit,
  kaavioiden toiminnan, PDF-tiedostojen toimituksen ja Azure SDK:n offline-sopimukset.
- **Markdownin ja työnkulkujen laadunvarmistusportit**: Vain englanninkieliset tarkistukset kattavat dokumenttien
  rakenteen ja paikalliset viittaukset. PR-tarkistuksissa varmistetaan myös työnkulkujen sopimukset,
  työnkulkujen syntaksi ja selaimen siivous virhetilanteissa.
- **Todelliseen taulukkolaskentaohjelmaan perustuvat tarkistukset**: Väliaikaisista työkirjakopioista
  lasketaan kaavat uudelleen ja niiden kaaviot renderöidään Linuxin CI-profiilissa; muutetun syötteen
  tapauksilla havaitaan vanhentuneet kaavatulokset ja kaaviosarjat.
- **Valinnainen NoSQL-validointi**: Erillinen Cosmos SDK -profiili ja suoritusympäristö tarkistavat
  oppitunnin tuonnit, kyselyt ja hylkäystapaukset. PR:t suorittavat vain offline-tilan
  testiaineiston/eristystarkistukset; reaaliaikainen testaus edellyttää valtuutettua erillistä
  kohdetta ja nimenomaisesti sovittua siivousvastuuta.
- **Toistettavat profiilit**: Linux- ja Windows-tarkistukset kattavat Python-versiot 3.12 ja 3.13
  sekä täsmälleen opetusympäristössä käytetyn version 3.13.5, minkä lisäksi tarkistetaan erikseen pandas 3:n
  yhteensopivuus. Vanhempi täsmällinen perusversio ei ole suositus olla
  asentamatta uusimpia tietoturvapäivityksiä.

### Muutettiin

- **Perinteiset Azure ML -oppitunnit**: Vanhentunut SDK v1 -työnkulku korvattiin
  SDK v2 -asiakasohjelmilla, versioiduilla datasyötteillä, rajatuilla AutoML-töillä ja tunnistautumista käyttävillä
  päätepistesopimuksilla. Pilvipalvelun käyttöoikeudet, kiintiöt, ajonaikaiset rajoitukset ja
  siivous pidettiin selkeästi esillä.
- **Oppimisohjeet**: Päivitettiin käyttöönotto-, vianmääritys- ja opettajan
  ohjeet, mukaan lukien tieto siitä, ettei Dev Container -määritystä ole tallennettu versionhallintaan,
  tietovisan nykyinen kehitystoiminta sekä Docsifyn verkkoyhteystarpeet.
- **Työkalujen ja palveluiden tausta**: Historialliset resurssit ja käytöstä
  poistuneet palvelut erotettiin tuetuista oppimispoluista. Aiheeseen liittyvä generatiivisen tekoälyn
  materiaali on valinnainen jatko, ei perinteisen koneoppimisen korvaaja.
- **Ylläpito-ohjeet**: Päivitettiin `AGENTS.md` kuvaamaan todellisia
  ympäristöjä, vain englanninkielisiä rajauksia, lähdeluetteloita ja validointiin liittyviä
  vastuita.

### Korjattiin

- **Analyysi ja valmistelu**: Korjattiin tilastollisia selityksiä, SQL-
  esimerkkejä, pandas-koosteiden/puuttuvien arvojen täydennystoimintaa, kalenterikäsittelyä ja
  polkuja, jotka riippuivat päätteen aloitushakemistosta. Keskiarvolla täydennys
  selittää nyt oikein sarakekohtaiset keskiarvot ja kokonaan puuttuvat sarakkeet.
- **Datan tulkinta**: Erotettiin lajien lukumäärä populaation
  tiheydestä, silmälläpidettävät lajit uhanalaisista luokista, yhteys
  syy-seuraussuhteesta ja tekstin tunnelma henkilön mielentilaa koskevasta näytöstä.
- **Visualisointi ja tietovisat**: Korjattiin viitekaavion yhteydet,
  kaavioiden tulkinta sekä monitulkintaiset tai virheelliset englanninkieliset vastausavaimet säilyttäen samalla
  tietovisan tunnisteet ja tarkoituksellinen aloitustila.
- **Julkaisu**: Vanhentunut Static Web Apps -reititysmääritys korvattiin,
  versionhallinnassa oleva tietovisan tuloste rakennettiin uudelleen ja PDF-/linkkitarkistuksia vahvistettiin.
- **Lähteiden luettelo**: Automaattisesti luodut `artifacts` hakemistot jätettiin pois, jotta paikallista
  validointitulostetta ei erehdytä pitämään opetussuunnitelman lähteenä.
- **Tarjoilusopimukset**: Lisättiin mallin allekirjoituksen huomioiva pisteytyssovitin,
  jäsennellyt vastaukset virheellisiin pyyntöihin, varmennetut mallin artefaktien metatiedot
  ja rajatut Azure-toimintojen odotusajat. Reaaliaikainen näyttö pidetään erillään
  offline-tilan virheenkäsittelyn regressiotesteistä.

### Tietoturvan perustaso ja yhdistäminen

- **Tietoturvan edellytys**: Tähän työhön sisältyy aiempi tietoturvapäivitys
  kohdassa [#876](https://github.com/microsoft/Data-Science-For-Beginners/pull/876),
  mukaan lukien `css-what` ohitus. Päivitys on edellytys, ei uusi
  tämän muutoslokin myötä tehty tietoturvakorjaus.
- **Markdown-riippuvuuksien turvallisuus**: Validatorin matematiikkariippuvuus rajattiin
  korjattuun KaTeX 0.18.2 -versioon, ja perittyjä luottamusasetuksia varten lisättiin regressiotarkistukset
  muuttamatta nykyistä käyttöliittymän yhteensopivuusprofiilia.
- **Yksi päivitys-PR**: Täydentäviä parannuksia valittiin
  [#878](https://github.com/microsoft/Data-Science-For-Beginners/pull/878)
  ja sisällytettiin PR:ään #877. Kaksoiskappale suljettiin säilyttäen sen haara ja
  historia.
- **Avustajien korjaukset säilytettiin**: Hyödyllinen tarkoitus PR:ssä
  [#840](https://github.com/microsoft/Data-Science-For-Beginners/pull/840)
  tekijältä @kmsudhir ja
  [#842](https://github.com/microsoft/Data-Science-For-Beginners/pull/842) /
  [#843](https://github.com/microsoft/Data-Science-For-Beginners/pull/843)
  tekijältä @aman7052 sisältyy yhdistettyyn päivitykseen, mukaan lukien
  sarakekohtainen keskiarvoselitys. Nämä PR:t suljettiin vanhentuneina
  tarkistuksen ja vahvistuksen jälkeen, ja niiden haarat säilytettiin.

### Validoinnin rajat

- **Paikalliset tarkistukset ja reaaliaikaiset palvelut ovat eri asioita**: Onnistunut koonti tai
  offline SDK -testi ei osoita Azure-käyttöoikeuksia, mallin rekisteröintiä,
  käyttöönotettua päättelyä tai Studion nykyistä käyttöliittymää.
- **Taulukkolaskentaohjelman ja selaimen toiminta edellyttää suorittamista**: Työkirjan rakenne
  ei todista kaavojen uudelleenlaskentaa, eikä onnistunut tyhjä selainikkuna todista,
  että kurssin reitit ja vuorovaikutukset toimivat.
- **Näyttö koskee tiettyä revisiota**: Kirjaa testattua toimitusta varten täsmälliset komennot, ohjelmistojen
  versiot, tulokset ja ratkaisemattomat tarkistukset. Käytä
  PR:n ajantasaista näyttöä sen sijaan, että pitäisit vanhempaa onnistunutta ajoa todisteena
  myöhemmistä muokkauksista.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->