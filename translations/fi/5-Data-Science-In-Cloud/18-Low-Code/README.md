# Datatiede pilvessä: vähäkoodinen/kooditon tapa

## Johdanto

Olet harjoitellut tietojen tallentamista, analysointia ja viestintää. Käytä nyt näitä
samoja päätöksiä **Azure Machine Learning Studiossa** klassisen
taulukkomuotoisen AutoML-kokeilun määrittämiseen. AutoML kokeilee algoritmeja ja asetuksia; sinä edelleen
päätät, ovatko tiedot, kohde ja arviointi asianmukaisia.

Paikallinen valmistelu voidaan tehdä ilman Azure-tiliä. Koulutus ja
valinnainen käyttöönotto käyttävät maksullisia resursseja ja vaativat nimenomaisen luvan.
Tietojen luonti, rajattu koulutus, tulosten tarkastelu ja mallin rekisteröinti on
tarkistettu kokonaisuudessaan selaimessa. Valinnainen tarjoilu läpäisi SDK- ja HTTPS-tarkistukset,
mutta selaimen Test-paneeli ilmoitti verkkovirheestä. Käyttöönoton ja
validoinnin tiedot selittävät alla tämän rajan. Käyttöliittymän tekstit voivat vaihdella; käytä
linkitettyjä virallisia oppaita ja kirjaa erot sen sijaan, että arvailisit maksullisessa
toiminnossa.

[Ennakkokysely](https://ff-quizzes.netlify.app/en/ds/quiz/34)

## Oppimistavoitteet

Kuvailet luokitteluongelman, tarkastelet versioitua tietoresurssia,
määrität pienen AutoML-haun ja tulkitset sen validointituloksia. Nämä
taidot soveltuvat myös oppitunnin 19 Python SDK v2 -työnkulkuun samalla alustalla.

Opit myös erottamaan koulutuksen valinnaisesta päättelystä ja pitämään
siivoustiedot tallessa. Onnistunut käyttöliittymätoiminto ei todista mallia
turvalliseksi tai hyödylliseksi sille ehdotetulle kohdejoukolle.

## Käsitteiden perusteet

Kokeilu **koe** ryhmittelee toisiinsa liittyvät koulutustyöt. Työ **ajo** on tietty suoritus,
ja sen **alikokeet** ovat kokeiluja, joilla testataan eri malleja. Tieto- **resurssi
nimeää tietojoukon ja version, jotta voit jäljittää syötteet myöhemmin.** on nimeltään tietoresurssi.

Esimerkissämme käytetään historiallista Heart Failure Clinical Records -tietojoukkoa.
`DEATH_EVENT` on kuolema seurannan aikana potilailla, joilla oli jo sydämen
vajaatoiminta – ei sydänkohtaus eikä sydämen vajaatoiminnan puhkeaminen. Tämä on oppimis-
harjoitus, ei lääketieteellinen ennustepalvelu. Seuranta-ajat vaihtelevat,
kohortti on pieni, eikä binäärinen luokitteluharjoitus korvaa elinaika-analyysiä
tai kliinistä validointia.

```text
Define prediction time → validate data → separate final test rows
→ configure AutoML → inspect validation results → record lineage
→ optionally test HTTPS inference → verify cleanup
```

## 1. Ymmärrä ja valmistele tiedot

Aloita pohtimalla, mitä tietoja olisi käytettävissä ennustetta tehtäessä. Tässä
harjoituksessa käytämme lähtötilanteen mittauksia ja jätämme seurannan keston pois `time`.
Myöhemmin saatavaksi tulevan mittauksen sisällyttäminen on **ennustushetken
tietovuotoa**: se voi saada validoinnin näyttämään paremmalta parantamatta todellista ennustetta.

Alkuperäisessä CSV-tiedostossa on nämä 13 saraketta. Säilytä numeeriset binäärisarakkeet arvoina 0/1;
äläkä muuta niitä mielivaltaisesti merkkijonoiksi tai Boolean-JSON-arvoiksi koulutuksen ja
päättelyn välillä.

| Sarake | Merkitys / yksikkö |
| --- | --- |
| `age` | Ikä vuosina |
| `anaemia` | Punasolujen tai hemoglobiinin vähenemä, koodattuna arvoksi 0/1 |
| `creatinine_phosphokinase` | CPK-entsyymitaso, mcg/L lähteen kuvauksessa |
| `diabetes` | Diabetesindikaattori, 0/1 |
| `ejection_fraction` | Sydämestä kunkin supistuksen yhteydessä poistuvan veren prosenttiosuus |
| `high_blood_pressure` | Verenpainetaudin indikaattori, 0/1 |
| `platelets` | Verihiutaleet, kiloverihiutaleita/mL lähteen kuvauksessa |
| `serum_creatinine` | Seerumin kreatiniini, mg/dL |
| `serum_sodium` | Seerumin natrium, mEq/L |
| `sex` | Lähteen binäärinen sukupuolikoodaus; älä päättele siitä kattavaa sukupuolen määritelmää |
| `smoking` | Tupakointi-indikaattori, 0/1 |
| `time` | Seurantajakso päivinä; jätä pois lähtötilanteen ennustemuuttujista |
| `DEATH_EVENT` | Kuolema seurannan aikana, 0/1; kohde, ei koskaan syöteominaisuus |

Käytä [UCI-tietojoukkoa](https://archive.ics.uci.edu/dataset/519/heart+failure+clinical+records)
([lataa ZIP-tiedosto](https://archive.ics.uci.edu/static/public/519/heart+failure+clinical+records.zip)).
Kaggle-peili [Kaggle-peili](https://www.kaggle.com/andrewmvd/heart-failure-clinical-data)
on vaihtoehtoinen lähde vain, jos CSV vastaa alla olevaa tarkistussummaa.
Säilytä [CC BY 4.0 -nimeämistiedot](https://creativecommons.org/licenses/by/4.0/)
ja viittaa lähteeseen: Chicco ja Jurman (2020), *Koneoppiminen voi ennustaa
sydämen vajaatoimintaa sairastavien potilaiden eloonjäämistä pelkän seerumin kreatiniinin ja ejektio-
fraktion perusteella*. Alkuperäinen kliininen kohortti on kuvattu linkitetyssä
tietojoukon dokumentaatiossa. Artikkelin otsikko ei ole kliininen suositus.

Tarkistetussa lähteessä on **299 riviä, joista kohdearvo on 203 rivillä nolla ja 96 rivillä yksi**. Sen CSV-tiedoston
SHA-256-tarkistussumma on:

```text
9c73cea7468ff5d517801ec050fe9993da5912fce4b56f296f8df3b38dd75912
```

Noudata [oppitunnin 19 paikallisen valmistelun ohjeita](../19-Azure/README.md#acquire-and-prepare-the-data)
saadaksesi täsmälleen 239 rivin koulutus-/ja 60 rivin testijako. Tämän pienen paikallisen
aputyökalun suorittaminen on valinnaista valmistelua tähän vähäkoodiseen oppituntiin, ei Azure SDK -koulutusta.
Opettaja voi antaa valmiit kansiot ja manifestin oppijoille, jotka
haluavat käyttää kokonaan käyttöliittymään perustuvaa polkua. Älä vaihda huomaamatta
vahvistamatonta tietojoukkoa tilalle.

Lataa vain `artifacts/train` kansio. Se sisältää `records.csv`, jossa on 11
lähtötilanteen ennustemuuttujaa, sekä `DEATH_EVENT`ja `MLTable` tiedoston. `MLTable` on pieni
tekstitiedosto, jossa on lukuohjeet: siinä nimetään CSV-tiedosto ja määritetään sen erotin,
koodaus, otsakkeet ja kokonaislukutyyppi `DEATH_EVENT`. CSV-teksti ei sisällä
saraketyyppejä. Ilman nimenomaista kokonaislukumuunnosta Studio voi päätellä desimaalimuotoiset
luokat ja hylätä ne luokittelussa, vaikka jokainen arvo olisi 0 tai 1.
Studion **Taulukko (mltable)** -työnkulku edellyttää tätä tiedostoa tietojen yhteydessä;
pelkän CSV-tiedoston lataaminen ei riitä.

Tarkista, että kansiossa on vain nämä kaksi tiedostoa ja että `time` on
poistettu CSV-tiedostosta. Säilytä `artifacts/test/records.csv` ja `request.json` paikallisesti
lopullista arviointia varten. Testijoukossa on 19 positiivista tapausta. Älä lataa koko
artifacts-kansiota, sillä se sekoittaisi koulutus- ja testirivit.

## 2. Määritä pieni Studio-kokeilu

Sovi ennen Studioon siirtymistä käytettävästä työtilasta, tilauksesta ja/resurssi-
ryhmästä, alueesta, järjestelmänvalvojan hyväksymistä käyttöoikeuksista, suorittimen kiintiöstä, rahabudjetista
ja siivouksen vastuuhenkilöstä. Älä luo työtilaa tai pyydä laajaa Owner-roolia
vain käyttöoikeusvirheen kiertämiseksi. Tilaustarjous tai hyvitys ei
takaa, että tämä kokeilu on maksuton.

Kirjaudu [Azure Machine Learning Studioon](https://ml.azure.com) vasta
hyväksynnän jälkeen. Virallinen [kooditon opas](https://learn.microsoft.com/azure/machine-learning/tutorial-first-experiment-automated-ml?view=azureml-api-2)
kuvaa työn luontinäyttöjä, mutta siinä käytetään **eri tietojoukkoa**. Osa
sivun käyttöönottoesimerkeistä kuvaa edelleen ACI-/todennuksen poistavaa
tarjoilua; **älä käytä näitä asetuksia tässä**. Valinnainen käyttöönotto noudattaa sen sijaan
ajantasaista hallitun MLflow-päätepisteen opasta.

Käytä vuorovaikutteiseen kirjautumiseen täysimittaista selainta ja suorita siinä kaikki Windows Hello-,
suojausavain- tai monivaiheisen tunnistautumisen kehotteet. Tarkista **Profiili** ja **Vaihda
hakemistoa** varmistaaksesi, että selain käyttää hyväksyttyä tiliä, hakemistoa ja tilausta.
Azure CLI -todennus on erillinen: toimiva CLI-istunto ei vahvista,
mitä tiliä Studio käyttää.

1. Valitse hyväksytty työtila. Siirry kohtaan **Tekijätyökalut → Automatisoitu ML → Uusi
   automatisoidun ML:n työ**. Tarkistetussa ohjatussa toiminnossa asetukset on ryhmitelty kohtiin **Koulutus
   menetelmä**, **Perusasetukset**, **Tehtävän tyyppi ja tiedot**, **Tehtävän asetukset**,
   **Laskenta** ja **Tarkista**. Valitse pyydettäessä automatisoitu koulutusmenetelmä.
2. Kohdassa **Perusasetukset**, nimeä kokeilu esimerkiksi `heart-failure-education`
   ja anna työlle yksilöllinen nimi, jonka kirjaat muistiin.
3. Kohdassa **Tehtävän tyyppi ja tiedot**, valitse **Luokittelu**. Valitse uutta tietoresurssia varten
   Luo **Luo** ja nimeä se `heart-failure-baseline-studio`. Jos kyseinen nimi
   on jo käytössä, jätä työn ohjattu toiminto auki ja avaa työtilan **Tiedot**
   luettelo toisessa selaimen välilehdessä. Valitse olemassa oleva tietoresurssi ja valitse
   **Uusi versio** sen sijaan, että loisit samalla nimellä kaksoiskappaleen. Kummassakin työnkulussa säilytä
   **Taulukko (mltable)** sen tyyppinä ja valitse sitten **Paikallisista tiedostoista**.
4. Valitse hyväksytty tietovarasto ja sitten **Lataa kansio** ja valitse vain
   `artifacts/train`. Sen `MLTable` on viitattava tiedostoon `./records.csv` käyttäen pilkkua
   erottimena, UTF-8-koodausta, ensimmäisen rivin otsakkeita ja kokonaislukumuunnosta
   `DEATH_EVENT`varten; valmisteluapuohjelma kirjoittaa nämä asetukset. Varmista, että molempien
   tiedostojen lataus valmistuu ja että
   **Korvaa, jos jo olemassa** ei ole valittuna. Tässä työnkulussa käytetään `MLTable`
   lukuohjeita erillisen CSV-muotoilunäytön sijaan.
5. Tarkista asetukset ja luo tietoresurssi. Uusi tietoresurssi alkaa versiosta `1`; korjaus
   luo uuden version. Kirjaa sen tyyppi, tunnus ja versio. Palaa työn
   ohjattuun toimintoon, **päivitä** tietoluettelo ja valitse tietoresurssi uudelleen nimenomaisesti:
   pelkkä päivittäminen voi jättää aiemman valinnan voimaan. Älä korvaa tiedostoja,
   joihin aiempi versio perustuu. Eri nimi estää sekoittamasta sitä oppitunnin 19
   `heart-failure-baseline-train:1` MLTableen. Tarkista, että lähdetiedostossa on 239 riviä
   ja 12 numeerista saraketta, molemmat kohdeluokat eikä `time`, ja tarkastele
   sarakkeita, jotka Studio lukee ennen koulutusta.
6. Valitse `DEATH_EVENT` kohteeksi ja tarkista, että Studio ilmoittaa tyypiksi kokonaisluvun
   eikä **desimaalia**. Valitse **AUCWeighted** ensisijaiseksi mittariksi
   (SDK:n kirjoitusasu: `AUC_weighted`). Valitse **k-kertainen ristiinvalidointi** ja aseta
   **Ristiinvalidointien määrä** arvoon **3**. Tietojen valinnan muuttaminen voi
   nollata tämän kentän, joten tarkista se uudelleen ennen lähettämistä. Jätä **Testitiedot** arvoon
   **Ei mitään**; älä käytä pois jätettyä testitiedostoa mallin valintaan.
7. Avaa **Näytä lisäasetukset**. Poista valinta **Selitä paras
   malli** ja **Ota käyttöön ensemble-pinoaminen**. Poista käytöstä **Käytä kaikkia tuettuja
   malleja**, ja valitse sitten **LogisticRegression** ja **RandomForest** kohdasta
   **Sallitut mallit**. Jätä valinnainen **Positiivisen luokan tunniste** tyhjäksi, jolloin käytetään
   automaattista valintaa. Kyseessä on malliasetus, ei kirjautumiskenttä: sulje
   salasananhallinnan ehdotukset ja poista automaattisesti täytetyt tilitiedot.
   Tallenna nämä asetukset. Kirjaa vastaava estolista, jos käyttöliittymässäsi
   on sen sijaan tällainen vaihtoehto.
8. Avaa **Rajoitukset**. Aseta **Kokeilujen enimmäismääräksi** arvo **3**, **Samanaikaisten kokeilujen enimmäismääräksi**
   arvo **1**, **Solmujen enimmäismääräksi** arvo **1**, **Kokeilun aikakatkaisuksi (minuuttia)** arvo **20**
   ja **iteraation aikakatkaisuksi (minuuttia)** arvo **15**. Tarkistetussa Studio-käyttöliittymässä
   iteraation aikakatkaisuksi ei voi asettaa alle 15 minuuttia; älä kopioi SDK-esimerkin
   viiden minuutin rajaa tähän kenttään. Tarkista mahdolliset kentän sisäiset validointiviestit
   ennen jatkamista.
9. Valitse hyväksytty suoritin- **laskentaklusteri**, vähimmäis- **0**, enimmäismääräksi **1** solmu,
   ja aseta **120 sekuntia** käyttämättömänä olon jälkeiseksi alasajon viiveeksi. Älä käytä pysyvästi käynnissä olevaa
   laskentainstanssia tai tarkistamattomia palvelimetonta laskentaa koskevia oletuksia. Valitse todellinen SKU
   vasta muistin, hinnan, alueellisen kapasiteetin ja kiintiön tarkistamisen jälkeen.
10. Tarkista kaikki asetukset ennen valintaa **Lähetä koulutustyö**. Jos nykyisessä käyttöliittymässä ei voi
    määrittää rajoituksia, keskeytä ennen lähettämistä ja käytä oppitunnin 19 nimenomaista SDK v2 -
    määritystä sen sijaan, että hyväksyisit rajoittamattomat oletusarvot.

Tarkistetussa Studio-käyttöliittymässä on pinoamisen valitsin, mutta erillistä äänestys-
valitsinta ei ole. Molemmat menetelmät yhdistävät koulutettuja malleja; pelkkä pinoamisen poistaminen käytöstä ei
todista, että äänestys olisi poissa käytöstä. Äänestysensembleä käyttävä työ voi lisätä työtä
hakukokeilujen jälkeen. Oppitunnin 19 SDK-profiili poistaa nimenomaisesti käytöstä molemmat menetelmät ja
käyttää kokeilujen viiden minuutin aikakatkaisuja. Valitse hyväksyttyyn
budjettiisi sopiva profiili sen sijaan, että pitäisit näitä kahta määritystä samanlaisina.

Seuraa työtä ja kustannuksia. Jos työ ei ole valmis 30 minuutin seinäkelloajan kuluessa, peruuta
se Studiossa, varmista peruutus ja siivoa sitten. Haun aikakatkaisut eivät ole
ehdoton kulutusraja: resurssien valmistelu, selitykset ja muut toiminnot voivat lisätä aikaa
ja kustannuksia. Pieni budjetti voi aivan perustellusti päättyä ilman onnistunutta mallia.

## 3. Tarkastele tulosta, älä vain tulostaulukkoa

Kun ylätason työ on tilassa **Valmis**, avaa **Mallit ja alityöt** ja tarkastele
valitun kokeilun **mittareita**. Kirjaa ylös ylätason työn ja alityön tunnukset, koulutus-
tietojen versio, ratkaistu ympäristöversio, mittari ja validointimenetelmä.
Tarkastele sekaannusmatriisia ja luokkakohtaista saantia AUC-arvon lisäksi.

”Paras” tarkoittaa parasta kokeilluista malleista tämän mittarin perusteella – ei parasta mahdollista,
harhatonta tai kliinisesti kelvollista. Ominaisuuksien selitykset kuvaavat sovitetun mallin
toimintaa, eivät syy-yhteyksiä. Selitysten luominen on valinnaista ja
erikseen budjetoitavaa työtä.

Valitun alityön kohdasta **Tulosteet ja lokit**, etsi MLflow-mallikansio,
joka sisältää `MLmodel`, sen allekirjoituksen, `conda.yaml`, `python_env.yaml`,
`requirements.txt` ja tallennetun mallin. Tarkastele ajonaikaisia metatietoja sekä
ominaisuuksien nimiä; koulutuksen suoritusympäristö on erillinen paikallisesta Python-
ympäristöstäsi.

Avaa alityön työkalupalkista **Lisää komentoja → Rekisteröi malli**. Valitse nimetty
tuloste, joka sisältää kansion, vahvista **MLflow-** tyyppi ja anna mallille
nimi ja versio. Tarkista ennen valintaa **Rekisteröi**. Siirry onnistumislinkin kautta ja tarkista
mallin tyyppi, versio ja **Luonut työ** -linkki valittuun alityöhön.
Jos artefaktit puuttuvat, tutki työtä sen sijaan, että valitsisit
satunnainen pickle. Vertaa ohjeeseen
[virallisessa rekisteröintioppaassa](https://learn.microsoft.com/azure/machine-learning/how-to-deploy-mlflow-models-online-endpoints?view=azureml-api-2).

## 4. Valinnainen HTTPS-käyttöönotto ja siivous

Voit suorittaa harjoituksen loppuun jättämättä verkkopalvelua käyntiin.
Käyttöönotto on valinnaista, ja sillä on erillinen kiintiö/käyttöoikeus-/ja budjettirajoitus.
Hallinnoiduista verkkoinstansseista voi kertyä laskutettavia kuluja, vaikka niihin ei saapuisi pyyntöjä.

Jos haluat kokeilla päättelyä, käytä **Päätepisteet → Reaaliaikaiset päätepisteet → Luo** ja valitse
rekisteröity MLflow-malli. Valitse **Lisää vaihtoehtoja** sen sijaan, että
lähettäisit heti pikakäyttöönoton paneelin: oletuksena oli valittuna kolme instanssia.
Kohdassa **Päätepiste**, valitse yksilöllinen nimi, **Hallinnoitu** laskenta ja **Microsoft Entra
tunnuspohjainen (Azure AD)** todennus (`aad_token`). Varmista, että sisäänkirjautuneella
identiteetillä on pisteytysoikeus. Tarkista käyttöönotto- ja laskenta-asetukset,
mukaan lukien se, että käytössä on täsmälleen yksi hyväksytty palveluinstanssi, ennen lähettämistä.

MLflow'n kooditon käyttöönotto voi luoda mallista pisteytysympäristön.
Tarkista sen riippuvuudet ja organisaatiosi hyväksymät pakettien lähteet ennen
koontiversion sallimista. Oppitunnissa 19 käytetään sen sijaan ratkaistua, Microsoftin kuratoimaa
ympäristöä, jossa on eksplisiittinen pisteytyssovitin, ja tarkistetaan ladatut mallin
artefaktit.

Edistyneen ohjatun toiminnon **Koodi + ympäristö** -vaiheessa on **Mukauta ympäristöä
ja pisteytyskomentosarjaa** -valitsin. Valitse tässä eksplisiittisessä polussa
[oppitunnin 19 pisteytyssovitin](../../../../5-Data-Science-In-Cloud/19-Azure/scoring/score.py) ja mallille täsmälleen määritetty kuratoitu
ympäristöversio. Älä korvaa sitä valitsimen uusimmalla versiolla. Tarkistetussa käyttöliittymässä
oli lueteltu, mutta `ai-ml-automl:65` oli lueteltu, mutta
mallin ratkaistua versiota suodattamalla `41` ei löytynyt tuloksia. Versioitu
rekisterisivu ja SDK-viite olivat edelleen saatavilla. Jos ohjatussa toiminnossa ei ole tarvittavaa
versiota tai todennusasetuksia, keskeytä ennen
**Käyttöönottoa** ja käytä hyväksynnän kanssa oppitunnin 19 eksplisiittistä SDK-määritystä; älä
poista todennusta käytöstä tai luo tarkistamatonta korvaavaa ympäristöä.

Kirjaa, luotiinko käyttöönotto Studion vai SDK:n kautta. Tarkista sitten
todellinen palveluympäristö ja mallin allekirjoitus 11 ominaisuuden
pyyntöä vasten. Odota, kunnes käyttöönoton tilana on **Onnistui**; tarkistetussa käyttöliittymässä
ei näkynyt **Testaa** käyttöönoton luonnin aikana. Avaa **Testaa**,
valitse tarkoitettu käyttöönotto erikseen ja liitä valmisteltu `request.json`.
Tässä lyhyemmässä esimerkissä on sama rakenne yhdellä rivillä:

```json
{
  "input_data": {
    "columns": [
      "age", "anaemia", "creatinine_phosphokinase",
      "diabetes", "ejection_fraction", "high_blood_pressure",
      "platelets", "serum_creatinine", "serum_sodium", "sex", "smoking"
    ],
    "index": [0],
    "data": [[60, 0, 582, 0, 35, 1, 265000, 1.2, 137, 1, 0]]
  }
}
```

Yllä oleva rivi on synteettinen ja havainnollistaa vain rakennetta. Älä koskaan sisällytä kohde-
tai seuranta-aikaa pyyntöön. Tämä `input_data` kirjekuori vastaa MLflow'n kooditonta palvelua ja oppitunnin 19 sovitinta;
muut mukautetut komentosarjat voivat edellyttää eri muotoa. Tarkista, että
päätepisteen URI alkaa merkkijonolla
HTTPS **ja pidä TLS-varmennus käytössä. Älä koskaan**, liitä tunnistetietoja tallennettuun muistikirjaan.
Valitse

Testaa **ja tarkista todellinen vastaus. Jos paneelissa näkyy** Verkkovirhe
**älä pidä tätä viestiä ennusteena äläkä muuta**, todennusta, TLS:ää tai selaimen suojauksia saadaksesi sen katoamaan. Kirjaa
selaimen virhe erikseen kaikista sallituista SDK:n
HTTPS-tarkistuksista. Validoinnin aikana/yksirivinen pyyntö varatusta testijoukosta onnistui
todennetun HTTPS-yhteyden kautta, mutta sama pyyntö Studiossa näytti
Testin suorittaminen mallille epäonnistui: verkkovirhe
**Odotusarvona on yksi luokkatunniste riviä kohti, ei taattua**.

järjestystä. Nolla `[true, false]` tarkoittaa, että sovitettu malli valitsi luokan ”seurannan aikana ei kirjattua kuolemaa”;
se ei takaa, että henkilö on turvassa tai ettei hän saa sydänkohtausta. Käytä
todellisia testijoukon ulkopuolisia luokkia kerran tarkkuuden, palautuksen ja enemmistöluokan
vertailutason raportointiin. Dokumentoi epävarmuus sen sijaan, että virittäisit mallia lopulliseen testijoukkoon.
Testauksen jälkeen — tai epäonnistuneen käyttöönoton jälkeen — poista

vain tähän harjoitukseen kuuluvat **päätepiste ja käyttöönotot. Peruuta keskeneräiset työt, poista erillinen koulutusklusteri ja pysäytä**
sekä
poista kaikki erikseen luodut laskentainstanssit. Varmista, etteivät nämä/nimet enää esiinny eikä solmuja ole käynnissä. Kirjaa siivouksen kuittaus. Ladatuista
tiedoista, malliresursseista, tallennustilasta, rekisterin kuvista ja lokeista voi edelleen kertyä kuluja;
resurssien arkistointi ei poista niiden tavuja. Koko resurssiryhmän poistaminen
edellyttää erillistä vahvistusta siitä, että kaikki resurssit kuuluvat tähän harjoitukseen.
Azure ML:n pehmeän poiston säilytysaika voi varata poistetun työtilan nimen; käytä
uutta nimeä uutta kertakäyttöistä harjoitusta varten sen sijaan, että palauttaisit tai tyhjentäisit
työtilan, jonka omistajuutta et ole varmistanut.
Kokonaisuuden yhdistäminen

## Studio ja SDK v2 ilmaisevat samat ML-päätökset, vaikka niiden aineistoresurssien

ohjatut toiminnot eroavat. Säilytä alkuperäisen aineiston tiiviste, valmistellun jaon manifesti, tarkat
resurssitunnukset
versiot, työn/ympäristö,/mallien tunnukset, arviointi ja siivous yhdessä./11. joulukuuta 2026 koko selaimessa tehty läpikäynti latasi valmistellut koulutus-

aineistot, loi korjatun kokonaislukukohteen aineistoresurssiversion ja lähetti yhden rajatun
Studio-työn. Se valmistui noin 12 minuutissa. Tulostaulukossa oli kaksi
RandomForest-kokeilua ja yksi voittanut VotingEnsemble, jonka ristivalidoinnin
painotettu AUC oli
0.7644. Voittajan mittarit, MLflow-tiedostot ja suoritusajan metatiedot **0.7644**. tarkistettiin ennen mallin rekisteröimistä Studion kautta.
Raaka sekaannusmatriisi yhdisti kolme validointipoimua. Rivit ovat todellisia

luokkia ja sarakkeet ennustettuja luokkia:
Todellinen luokka

| Ennustettu 0 | Ennustettu 1 | Luokalle 1 |
| --- | --- | --- |
| 0 | 143 | 19 |
| 1 | 39 | 38 |

palautus **on niiden todellisten positiivisten osuus, jotka löydettiin:** 49.35 % eli
`38 / (39 + 38)`. Tämä on hyödyllinen varoitus siitä, ettei **49.35%**. mallia pidä arvioida pelkän AUC:n perusteella. Nämä määrät kuvaavat koulutuksen ristivalidointirivejä,
eivät testijoukon ulkopuolista 60 rivin joukkoa. Yhdistetyistä määristä lasketut osuudet voivat myös
poiketa Studion poimukohtaisten mittarien keskiarvoista.
Päätepisteen ohjattu toiminto tarkistettiin erikseen: Entra-todennus ja mukautettu

pisteytyskomentosarja olivat käytettävissä, mutta täsmällistä kuratoitua ajonaikaista ympäristöä ei ollut luettelossa.
Hyväksytty SDK-varamenetelmä otti käyttöön Studion rekisteröimän mallin kurssin
sovittimella ja täsmällisellä ajonaikaisella ympäristöllä. Sekä SDK-kutsu että todennettu HTTPS palauttivat
samat 60 testijoukon ulkopuolista ennustetta. Puuttuvan sarakkeen ja liian suuren kokonaisluvun sisältävät pyynnöt
hylättiin HTTP-tilalla 424 ja mallin tilalla 400, eikä niitä laskettu ennusteiksi.
Koskemattomassa testijoukon ulkopuolisessa aineistossa tarkkuus oli

71.67 %, **71.67%**, kun taas **68.33%**
enemmistöluokan vertailutaso oli **26.32%** (26.32 % (5 tapausta 19:stä););
kuolemaluokan palautus oli **92.68%** (92.68 % (38 tapausta 41:stä)). Nämä ovat eri rivejä ja
mittareita kuin edellä esitetyt ristivalidoinnin tulokset. Kerättiin vain luokkatunnisteet,
joten testijoukon ulkopuolista AUC-arvoa ei laskettu.

Käyttöönoton jälkeen tarkistettiin natiivi Test-välilehti. Käyttäjän käynnistämä pyyntö
näytti ilmoituksen **Testin suorittaminen mallille epäonnistui: verkkovirhe**, joten päättelyä selaimessa ei ole
vahvistettu palvelun onnistuneista tarkistuksista huolimatta. Tämä ei tarkoita, että
käyttöönotto onnistuisi vain käyttöliittymässä tai että käyttöliittymä toimisi päästä päähän. Oppitunnissa 19 käsitellään erillisen
SDK:lla koulutetun mallin tuloksia. Myös omat kiintiösi, käyttöoikeutesi, ympäristöjen
yhteensopivuus, käyttöönotto, kustannukset ja siivous on vielä tarkistettava;
aiempi tarkistus ei ole takuu eikä kliininen validointi.

## Harjoittele

Suorita [tehtävä](assignment.md). Jos pilvipalvelun käyttö ei ole mahdollista, palauta
aineistosopimus ja kommentoitu määrityssuunnitelma, jossa käytännön vaiheet on nimenomaisesti
merkitty estyneiksi; älä keksi kuvakaappauksia tai mittareita.

Lisätietoja perinteisestä koneoppimisesta saat Microsoftin
[ML for Beginners -luokittelukurssista](https://github.com/microsoft/ML-For-Beginners/tree/main/4-Classification).
. Se täydentää arviointiin liittyviä käsitteitä muuttamatta tämän oppitunnin alustaa.

Erillisenä valinnaisena aiheena voit tutustua Microsoftin
[Generative AI for Beginners -kurssiin](https://github.com/microsoft/generative-ai-for-beginners).
. Sen generatiivisen tekoälyn sovellusoppitunnit eivät korvaa tätä perinteistä Azure ML
Studio -koetta eivätkä lisää tehtävän vaatimuksia.

## Ratkaisun läpikäynti

Vertaa määrityksiäsi oppitunnin 19 taulukkoon ja rajatun työn asetuksiin
[oppitunnissa 19](../19-Azure/README.md). Sen viiteaineistossa on paikallisten pyyntöjen tarkistuksia
ja valinnainen suojattu Azure-työnkulku. Eri voittava algoritmi tai
ennuste ei itsessään ole virhe.

Tarkista sen sijaan, että kohde ja/ominaisuudet ovat oikein, testijoukko pidettiin erillään,
mittarit ovat äärellisiä, tietojen alkuperä on kirjattu ja siivous on varmennettu. Puuttuva kiintiö
tai epäonnistunut koulutusajo tulee dokumentoida rehellisesti.

## Tietovisa

1. Miksi seurantamittaus on jätettävä pois perustason ennusteesta?
2. Miksi korkea validoinnin AUC ei osoita kliinistä hyödyllisyyttä?

## Luvun kertaus

Yhdistit aineistoa koskevat päätökset Studion AutoML-työnkulkuun ja opit
erottamaan pienen opetuskokeilun operatiivisesta järjestelmästä. Seuraavalla
oppitunnilla toteutat samat päätökset tuetulla SDK v2:lla.

[Luentoa seuraava tietovisa](https://ff-quizzes.netlify.app/en/ds/quiz/35)

## Kertaus ja itseopiskelu

Lähteet tarkistettu 11. joulukuuta 2026:

- [AutoML:n määrittäminen](https://learn.microsoft.com/azure/machine-learning/how-to-configure-auto-train?view=azureml-api-2).
- [Hallinnoidut MLflow-päätepisteet ja syötemuoto](https://learn.microsoft.com/azure/machine-learning/how-to-deploy-mlflow-models-online-endpoints?view=azureml-api-2).
- [Todentaminen verkkopäätepisteissä](https://learn.microsoft.com/azure/machine-learning/how-to-authenticate-online-endpoint?view=azureml-api-2).
- [UCI-aineisto ja lähdemerkintä](https://archive.ics.uci.edu/dataset/519/heart+failure+clinical+records).

Tietovaraston vanhemmat kuvakaappaukset ovat historiallisia esimerkkejä, eivät todisteita
käyttöliittymän nykyisestä toiminnasta. Azure Container Instances -palvelun poistamisesta käytöstä ei väitetä mitään;
tällä kurssilla valitaan nyt todennetut hallinnoidut päätepisteet.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->