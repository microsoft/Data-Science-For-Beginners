# Datatiede pilvessä: Azure Machine Learning SDK v2

## Johdanto

Oppitunnilla 18 käytit Azure Machine Learning Studiota koulutus-
kokeen kuvaamiseen. Tässä kuvaat saman perinteisen taulukkomuotoisen luokittelutehtävän
Pythonissa. Alusta on edelleen **Azure Machine Learning**, eikä kyse ole eri tekoäly-
palvelusta.

Aloita paikallisesti: voit validoida dataa ja muodostaa SDK-olioita kirjautumatta
sisään tai käyttämättä rahaa. Koulutus ja valinnainen käyttöönotto ovat erillisiä, nimenomaisesti
valtuutusta edellyttäviä vaiheita. **Offline-tarkistukset eivät todista, että pilvityö tai päätepiste
toimii.**

[Ennakkokysely](https://ff-quizzes.netlify.app/en/ds/quiz/36)

## Oppimistavoitteet

Yhdistät elinkaaren tallennus-, analysointi- ja ylläpitovaiheet
versioituihin Azure ML -resursseihin. Versio on nimetty tilannevedos, jonka avulla voidaan
tunnistaa, mitkä syötteet tuottivat tuloksen.

Oppitunnin lopussa osaat tehdä tietovuodot huomioivan jaon, kuvata rajatun AutoML-
työn, jäljittää data-/työn/ympäristön/ja mallin alkuperän sekä selittää, miten valinnainen todennettu hallittu päätepiste testataan ja
poistetaan.

## Käsitteellinen perusta

Kohdemuuttuja `DEATH_EVENT` tarkoittaa **kuolemaa seuranta-aikana sydämen vajaatoimintaa sairastavilla potilailla
vajaatoiminta**. Se ei tarkoita sydänkohtausta tai sydämen vajaatoiminnan puhkeamista. Tämä
pieni historiallinen tietojoukko on opetuskäyttöön, ei diagnosointiin, kiireellisyyden arviointiin tai hoitoon.
Seuranta-aikojen vaihtelu ja valikoitunut väestö rajoittavat tulosten yleistettävyyttä.

Jätämme muuttujista pois `time` (seurannan keston) koska sitä ei tiedetä
ehdotetun lähtötilanteen ennustamishetkellä. Sen poistaminen ei tee tästä harjoituksesta
validoitua kliinistä mallia. Katso [oppitunti 18](../18-Low-Code/README.md) sieltä
muuttujien merkitykset, lähdetiedot ja vastaavat Studion asetukset.

```text
source CSV + checksum → fixed train/test split → versioned training data
                                            → AutoML parent/child jobs
                                            → resolved training environment
                                            → versioned MLflow model
                                            → optional HTTPS deployment
```

## 1. Valmistele paikallinen ympäristö

Käytä muistikirjoissa kurssin Python-ympäristöä. Asenna lisäksi
[pilviprofiili](../../../../5-Data-Science-In-Cloud/19-Azure/requirements.txt) eristettyyn ympäristöön, älä
tuotantosovellusta suorittavaan ympäristöön. Python 3.10–3.13 täyttää nämä
asiakasohjelmapaketin vaatimukset; etähallittu AutoML-koulutusympäristö
on eri ympäristö.

Tarkistetut vakaat julkiset julkaisut päivältä **11. joulukuuta 2026** ovat
`azure-ai-ml==1.35.2` ja `azure-identity==1.27.1`. ”SDK v2” tarkoittaa API-sukupolvea;
paketin `1.x` versio ei **tee siitä** SDK v1:tä. Käytöstä poistettua
`azureml.core`/`azureml-sdk` polkua ei käytetä. Älä kopioi sen `AutoMLConfig`,
`AciWebservice` tai `Model.deploy` esimerkkejä tähän muistikirjaan.

Suorita komento `5-Data-Science-In-Cloud/19-Azure`:

```console
python -m pip install -r requirements.txt
python -m unittest discover -s . -p test_cloud_workflow.py -v
```

Nämä testit muodostavat ja sarjoittavat todellisia SDK-entiteettejä verkkoyhteydet estettyinä.
Ne myös hylkäävät virheelliset pisteytyssyötteet. Ne eivät todenna käyttäjää, lähetä
töitä eivätkä validoi palvelun käyttöoikeuksia.

### Hanki ja valmistele data

Lataa [UCI Heart Failure Clinical Records ZIP](https://archive.ics.uci.edu/static/public/519/heart+failure+clinical+records.zip)
ja pura se `heart_failure_clinical_records_dataset.csv` hakemistoon `artifacts/source`.
Vaihtoehtoisesti hanki samat tavut [kurssin Kaggle-peilistä](https://www.kaggle.com/andrewmvd/heart-failure-clinical-data).
Älä lataa potilaiden henkilötietoja. Lähdetavujen SHA-256-tarkistussumma on tarkistettu:

```text
9c73cea7468ff5d517801ec050fe9993da5912fce4b56f296f8df3b38dd75912
```

Valmistelu- [komentosarja](../../../../5-Data-Science-In-Cloud/19-Azure/cloud_workflow.py) tarkistaa tämän tarkistussumman, lähteen 13
saraketta, äärelliset numeeriset arvot, 299 riviä ja kohdemuuttujan lukumäärät (203 nollaa, 96 ykköstä).
Eri lataus on tutkittava; sitä ei pidä hyväksyä hiljaisesti versioksi 1.

```console
python cloud_workflow.py artifacts/source/heart_failure_clinical_records_dataset.csv --output artifacts
```

Se kirjoittaa 239 koulutusriviä ja 60 pidätettyä testiriviä, `MLTable` tiedoston kummankin CSV-tiedoston viereen
`request.json` sekä `data-manifest.json`. MLTable kuvaa, miten taulukko luetaan.
Kumpikin tiedosto muuntaa nimenomaisesti `DEATH_EVENT` kokonaisluvuksi: CSV-teksti ei
määritä saraketyyppejä, ja Studio hylkää luokittelussa päätellyt desimaalimuotoiset kohdemuuttujat.
Tämä lukuohje ei kirjoita CSV-arvoja uudelleen.
SDK lataa kansion vain, kun rekisteröit datan nimenomaisesti.

Jako käyttää siementä 42 kunkin kohdeluokan sisällä; positiivisia testitapauksia on 19.
Pidä kyseinen testijoukko mallivalinnan ulkopuolella. Valmistelluissa CSV-tiedostoissa on 11 lähtötilanteen
ennustetta sekä kohdemuuttuja; kummassakaan ei ole `time`.

### Avaa muistikirjat

Suorita [ohjattu muistikirja](notebook.ipynb) tästä oppitunnin hakemistosta. Se aloittaa
synteettisellä syötteellä ainoastaan pyyntömuodon testaamiseksi, ei kliinisen
näytön jäljittelemiseksi. Suorita [viitemuistikirja](solution/notebook.ipynb) hakemistosta `solution`;
se löytää ylätason apufunktion ja tuotokset nimenomaisesti.

Kaikkien viitemuistikirjan pilvikytkinten oletusarvo on `False`. Jätä ne pois käytöstä, kunnes
seuraava ehto täyttyy. Älä käytä ”Suorita kaikki” -toimintoa pilvitoimintojen käyttöönoton jälkeen.

## 2. Valtuuta pieni koulutusajo

Käytä olemassa olevaa, nimenomaisesti hyväksyttyä Azure ML -työtilaa. Sovi tilauksesta,
resurssiryhmästä, alueesta, järjestelmänvalvojan hyväksymistä käyttöoikeuksista, suoritinytimestä ja
budjetista ennen sisäänkirjautumista. Muistikirja ei luo työtilaa eikä
määritä rooleja. Pyydä järjestelmänvalvojalta vain tarvittavat työtilan data-/ja työhallintaoikeudet,
laskenta- ja (tarvittaessa) päätepistetoiminnot, ei tilauksen laajuisia Owner-oikeuksia.

Kun käyttö on valtuutettu, todenna itsesi koneellasi Azure CLI:llä ja valitse
hyväksytty tilaus. Viite käyttää komentoa `AzureCliCredential` jotta
se käyttää tätä tarkoituksellista kirjautumistapaa eikä yritä muita tunnistetietoja. Aseta
`AZURE_SUBSCRIPTION_ID`, `AZURE_RESOURCE_GROUP`, `AZUREML_WORKSPACE_NAME` ja
`AZUREML_TRAINING_SKU` paikallisessa komentotulkissa. Nämä tunnisteet ovat määrityksiä,
eivät salaisuuksia; älä koskaan lisää muistikirjaan tunnisteita tai tunnistetietoja.

SKU valitaan harkiten sen jälkeen, kun alueellinen saatavuus, muisti,
hinta ja kiintiö on tarkistettu. Suoritinkoko, kuten `Standard_DS3_v2` , on esimerkki, ei
lupaus kapasiteetista tai kiinteästä hinnasta.

| Asetus | Kurssin oletusarvo | Syy |
| --- | --- | --- |
| Koulutussolmut | Vähintään 0, enintään 1 | Skaalaa käyttämätön koulutuslaskenta alas. |
| Käyttämättömän laskennan alasajo | 120 sekuntia | Vältä aina päällä olevaa vähimmäissolmua. |
| Kokeilujen samanaikaisuus | 1 | Rajoita samanaikaista koulutusta. |
| AutoML-aikakatkaisu / kokeilun aikakatkaisu | 20 / 5 minuuttia | Rajaa hakua; hyödyllistä mallia ei taata. |
| Kokeilut / validointitaitokset | 3 / 3 | Pieni haku, jossa ristiinvalidointi tehdään vain koulutusdatalla. |
| Yhdistelmä / selitettävyystyöt | Aluksi pois käytöstä | Vältä lisätyötä pääasiallisen aikakatkaisun ulkopuolella. |
| Muistikirjan laskentaympäristö | Ei vaadita | Orkestroi paikallisesti sen sijaan, että vuokraisit toisen virtuaalikoneen. |
| Verkkokäyttöönotto | Pois käytöstä | Käyttöönotettu päättely voi aiheuttaa kuluja myös käyttämättömänä. |

Aikakatkaisut eivät ole rahallinen yläraja: jonotus,/käyttöönotto, tallennus ja siivous voivat
pidentää kulunutta aikaa. Viite myös peruuttaa keskeneräisen koulutus-
työn 30 minuutin paikallisen valvontaikkunan jälkeen. Seuraa Cost Managementia ja
työtä Studiossa; muistikirjan yhteyden katkaiseminen ei **peruuta** etätyötä.

## 3. Muodosta, tarkastele ja jäljitä työ

Apufunktio muodostaa työn lähettämättä sitä Azureen. Aloita pienellä oliolla:

```python
from cloud_workflow import build_training_job
job = build_training_job("approved-compute", "azureml:heart-failure-baseline-train:1", "ds19-example")
```

Viite rekisteröi valmistellun kansion nimenomaisesti versioituna MLTable-resurssina,
ja antaa sitten palautetun resurssitunnuksen tälle funktiolle. Se käyttää luokittelua,
`AUC_weighted` ja kolmen taitoksen ristiinvalidointia. AUC mittaa järjestystä eri
kynnysarvoilla; se ei ole yksilöllinen kalibroitu todennäköisyys eikä kliininen hyväksyntä.
Tarkastele myös luokkakohtaista herkkyyttä, sekaannusmatriisia ja väestöön liittyviä rajoituksia.

Kun **Completed** ylätason työ on valmis, tarkastele Studion kohtaa **Models + child jobs** valitun
kokeilun tarkastelua varten. Kirjaa sen tarkka alityön nimi ja äärellinen ensisijainen mittari
väliltä 0–1. Älä tee valintaa tarkastelemalla pidätetyn testijoukon tuloksia. Viite
pyytää tarkoituksella tarkastelemaan kyseistä alityötä sen sijaan, että lisättäisiin
toinen paikallinen AutoML-/MLflow-ajoympäristö.

Kohdassa **Outputs + logs**, varmista, että `outputs/mlflow-model` kansio sisältää
`MLmodel`, mallin allekirjoituksen ja sen `conda.yaml`tiedoston. Muistikirja rekisteröi
kyseisen kansion, ei arvattua pickle-tiedostoa, käyttäen nimenomaista mallinimeä ja versiota.
Sen jälkeen se lataa rekisteröidyn mallin malliresurssin API:n kautta ja tarkistaa
ominaisuuksien allekirjoituksen, riippuvuustiedoston sijainnin ja tiedostojen tiivisteet
avaamatta mallia pickle-menetelmällä. Näin vältetään myös `jobs.download()`, joka kutsuu sisäisesti
joidenkin AutoML-ajojen kohdalla tuettua alityön hakutoimintoa.
Se tarkistaa, että valittu työ on valmis ylätason työn alla lueteltu alityö.
Jotkin AutoML-alityöt voidaan luetella SDK:n kautta, mutta niitä ei voida hakea komennolla
`jobs.get(child_name)`. Viite käyttää luetteloa, ei kyseistä tuettua olematonta
hakua. Jos luettelosta puuttuu ympäristö, kopioi valitun työn ratkaistu, versioitu
viittaus **Environment** Studiosta kohtaan `REVIEWED_ENVIRONMENT_ID`.
Älä korvaa sitä arvatulla versiolla tai `latest` tunnisteella.

Viite etsii kyseisen tarkan ympäristöversion rekisteristään tai
nykyisestä työtilasta; oikein muotoiltu mutta olematon tunnus ei riitä.
Se tallentaa ratkaistun ympäristötunnuksen ja sen alkuperätiedot data-,
ylätason työ-, alityö- ja mallitunnusten rinnalle tiedostoon `lineage.json`. Säilytä ympäristön
määritys, luotu koulutuskoodi ja mallin riippuvuustiedostot ajon
todisteiden mukana. Manuaalisesti tarkistettua ympäristöviittausta ei väitetä
päätellyksi automaattisesti SDK:n perusteella.

Viite kieltäytyy korvaamasta olemassa olevaa `lineage.json`. Ennen kuin käynnistät
uuden ajon, viimeistele ja varmista siivous, ja säilytä sitten kuitti ajon
tunnuksella todistehakemistossasi. Älä koskaan poista keskeneräistä kuittia vain tämän tarkistuksen ohittamiseksi;
sen avulla löydät resurssit epäonnistuneen muistikirjaistunnon jälkeen.

AutoML valitsee hallitun koulutusympäristönsä; paikallisesti lukittu SDK ei
lukitse etäajoympäristöä. Älä korvaa sitä keksityllä ”latest”-näköistiedostolla.
Jos koulutuksen toistettavuus on ehdottoman tärkeää, tarkista viety koulutuskoodi ja
ratkaistu ympäristö ennen erillisen komentotyön muodostamista.

## 4. Valinnainen hallittu HTTPS-päättely ja siivous

Viite yhdistää rekisteröidyn MLflow- `python_function` mallin
[nimenomaiseen pisteytyssovittimeen](../../../../5-Data-Science-In-Cloud/19-Azure/scoring/score.py) ja ratkaistuun koulutus-
ympäristöön. Tässä AutoML-esimerkissä käytä vastaavaa Microsoftin kuratoimaa
ympäristöä ja varmista, että se tukee vietyä mallia ja päättely-
palvelinta. Älä keksi näköistiedoston tunnistetta tai asenna paketteja tarkistamattomaan
säilön koontiin.

Tämä on dokumentoitu mukautetun pisteytyksen tapa, ei automaattinen kooditon ympäristön
luonti. Sovitin lataa varmennetun mallin kerran, lukee sen ominaisuuksien nimet
mallin allekirjoituksesta, validoi pyynnöt ja palauttaa numeeriset luokkatunnisteet.
Se ei asenna paketteja. Pelkän koulutusympäristön antaminen ei
todista, että automaattisesti luotu päättelysäilö käynnistyy.

Tarkista [hallittujen päätepisteiden kiintiövaraus](https://learn.microsoft.com/azure/machine-learning/reference-managed-online-endpoints-vm-sku-list?view=azureml-api-2),
äläkä pelkästään yhden virtuaalikoneen ydinmäärää. SKU:issa, joihin sovelletaan 20 prosentin instanssivarausta,
yksi instanssi edellyttää pyöristyksen jälkeen kiintiötä kahdelle. Neliytiminen DS3_v2
tarvitsi siis validoinnissa kahdeksan käytettävissä olevaa perheen ydintä, ei kuutta. Valitse
hyväksytty SKU, joka täyttää sekä ajonaikaisen muistin tarpeen että todellisen kiintiön;
älä ohita tätä tarkistusta tai oleta, että pienempi instanssi toimii aina.

Apufunktio tarkistaa ladattujen artefaktien tiivisteet uudelleen ennen käyttöönottoa. Tarkista
mallin allekirjoitus ennen valmistellun `input_data` JSON-tiedoston lähettämistä. Luodun
pisteytyskomentosarjan `Inputs` kääre on **erilainen** sopimus.

Kun tarjoilukiintiö on hyväksytty erikseen ja/budjetti varmistettu, aseta `AZUREML_SERVING_SKU` ja
ota käyttöönotto käyttöön. Hallittu päätepiste käyttää Microsoft Entra -todennusta
(`aad_token`), yhtä instanssia ja HTTPS-yhteyttä. Kutsuvalla identiteetillä on myös oltava
asianmukainen päätepisteen pisteytysoikeus. Älä poista TLS-varmennusta käytöstä tai
tulosta bearer-tunnuksia. Muistikirja varmistaa HTTPS-pisteytys-URI:n, kutsuu
tiettyä käyttöönottoa ja tarkistaa, että kutakin syötettä kohti saadaan yksi tulos väliltä 0–/1. Se ei lupaa
tiettyjä tunnisteita. Puuttuvien sarakkeiden pyyntöjen on epäonnistuttava validoinnissa; Azure voi
palauttaa suoraan HTTP 400-/tai 422-virheen tai HTTP 424 -virheen, jonka mallivirheotsake ilmoittaa
400/422-virheeksi. Todennusvirheet eivät ole onnistuneita virheellisten syötteiden testejä.
Kun käyttöönotto epäonnistuu, apufunktio yrittää tallentaa diagnostiikkalokit paikallisesti
ennen siivousta. Pidä ne yksityisinä. Säilön käynnistysvirhe vaatii ajonaikaista
diagnostiikkaa, ei heikompaa todennusta tai oletusta, että syynä on kiintiö.

Käytä pidätettyjä testimerkintöjä kerran tarkkuuden ja luokkakohtaisen herkkyyden raportointiin,
mukaan lukien enemmistöluokan lähtötaso ja testijoukon pieni koko. Toistuva
virittäminen tämän testijoukon perusteella tekisi siitä toisen validointijoukon. Valinnaiset mallin
selitykset aiheuttavat lisätyötä ja selittävät sovitettua mallia, eivät syy-yhteyksiä.

Suorita viitteen nimenomaisesti vahvistettu siivous myös virhetilanteiden jälkeen. Se
poistaa vain tämän ajon yksilöllisillä nimillä ja omistajuustunnisteilla luodun päätepisteen ja koulutusklusterin.
Päätepisteen poistaminen poistaa sen käyttöönotot. Varmista poisto ja tarkista Studiosta käynnissä olevat työt, solmut ja erikseen luodut
laskentaympäristöt.
Malli- ja/dataresurssit, ladatut blob-objektit, rekisterin näköistiedostot ja lokit voivat
jäädä jäljelle ja aiheuttaa kuluja. Resurssin arkistointi ei poista sen tallennettuja
tavuja. Poista kokonainen resurssiryhmä vain erikseen hyväksytyn,
dedikoitujen resurssien siivousprosessin kautta – älä tämän muistikirjan avulla.

Azure ML [-työtilan pehmeä poistaminen](https://learn.microsoft.com/azure/machine-learning/concept-soft-delete?view=azureml-api-2)
voi säilyttää metatiedot ja varata poistetun työtilan nimen 14 päiväksi. Poistaminen
resurssiryhmästä ei tarkoita, että nimen voi käyttää heti uudelleen. Jos kyseessä on erikseen
valtuutettu kertakäyttöinen työtila, tarkista pysyvä poistaminen **ennen** kuin poistat
sen resurssiryhmän; älä koskaan tyhjennä olemassa olevan/jaetun työtilan sisältöä nimiristiriidan
ohittamiseksi.

## Kootaan kokonaisuus

paikalliset skeema/API&#45;tarkistukset ja,
vasta valtuutetun suorituksen jälkeen saadut reaaliaikaiset palvelutulokset&#46; Kirjaa ne erikseen&#46;
Pidä lähteen tiiviste, johdettujen jakojen tiivisteet, täsmällinen aineisto/ympäristö/työn tunnukset,
mittari, mallin allekirjoitus, vastauksen rakenne ja siivouskuitti yhdessä&#46;

11&#46; joulukuuta 2026 eristetyt klassisen Azure ML&#58;n tarkistukset suorittivat aineiston rekisteröinnin,
kaikki kolme rajattua AutoML&#45;kokeilua, mallin rekisteröinnin ja viiden
ladatun mallitiedoston tarkistuksen&#46; Nimenomainen pisteytyssovitin otettiin käyttöön DS2_v2
esiintymässä, jossa oli selvitetty Microsoftin kuratoima ympäristö, ja se palautti 60
numeerista ennustetta todennetun HTTPS&#45;päätepisteen kautta&#46;

Pidätetyn aineiston tarkkuus oli **70%**, verrattuna arvoon **68.3%** enemmistöluokan
vertailutaso&#46; Kuolemaluokan herkkyys oli vain **36.8%**; ei&#45;kuolemaluokan herkkyys oli
**85.4%**. Koulutuksen ristiinvalidoinnin AUC&#45;arvo **0.7738** on eri mittari
eri riveiltä&#46; Nämä pienen kohortin tulokset eivät ole kliinistä validointia&#46;

Ensimmäinen virheellisen pyynnön tarkistus paljasti SDK&#58;n virheen jäsennysongelman, koska
sovitin palautti virhemerkkijonon objektin sijaan, jossa olisi koodi ja
viesti&#46; Korjauksen jälkeen rajattu reaaliaikainen jatkotesti varmisti sekä SDK&#58;n
kutsun että suoran todennetun HTTPS&#45;yhteyden&#46; Molemmat palauttivat samat 60 ennustetta
kelvolliselle syötteelle&#46; Puuttuvan sarakkeen ja liian suuren kokonaisluvun pyynnöt palauttivat kumpikin
HTTP 424&#58;n, mallin tilan 400 ja jäsennellyn `InvalidRequest` virheen&#46; Tässä
424 tarkoittaa, että malli hylkäsi syötteen; nämä ovat odotettuja hylkäys
tarkistuksia, eivät onnistuneita ennusteita tai todennusvirheitä&#46;

Jatkotestissä käytettiin uudelleen varmennettua mallia ja täsmälleen samaa valmiiksi luotua ympäristöä ilman
uudelleenkoulutusta, ja sen pisteytyslähteen tiiviste vastasi julkaistua sovitinta&#46; Päätepiste ja
erillinen työtila poistettiin, ja resurssiryhmän puuttuminen varmistettiin
riippumattomasti&#46; Aiemmat säilön käynnistys&#45; ja palvelukiintiövirheet
ovat edelleen todellisia aiempia virheitä, eivät odotettuja negatiivisia testejä&#46;

Erillisessä kattavassa selaimen kautta tehdyssä läpikäynnissä luotiin myöhemmin versioitu koulutus
aineisto, suoritettiin rajattu Studiossa lähetetty työ ja tarkasteltiin sen mittareita,
sekaannusmatriisia, viittä MLflow&#45;tiedostoa ja suorituksen aikaisia metatietoja&#46; Voittanut
VotingEnsemble rekisteröitiin Studion kautta&#46; Sen ristiinvalidoinnin AUC&#45;arvo oli
**0.7644**; älä sekoita tätä ajoa edellä arvioituun SDK&#58;lla koulutettuun malliin&#46;
Katso [oppitunnin 18 läpikäynti](../18-Low-Code/README.md#putting-it-together)
käyttöliittymän määrityksistä ja tulkinnasta&#46;

Edistyneen päätepisteen ohjattu määritys toi esiin Entra&#45;todennuksen ja mukautetun pisteytyksen,
mutta sen kuratoitujen ympäristöjen valitsimessa ei näkynyt mallille selvitettyä versiota&#46;
Versioitu rekisterisivu pysyi käytettävissä&#46; Hyväksytyllä SDK&#45;varamenetelmällä
otettiin käyttöön juuri tämä ympäristö ja muuttamaton sovitin yhdessä
Studiossa rekisteröidyn mallin kanssa&#46; SDK&#45;kutsu ja todennettu HTTPS palauttivat jälleen
60 täsmäävää ennustetta, ja molemmat virheellisiä syötteitä sisältävät tapaukset palauttivat HTTP 424&#58;n sekä
mallin tilan 400 ja `InvalidRequest`.

Tämän Studiossa koulutetun mallin pidätetyn aineiston tarkkuus oli **71.67%** verrattuna
samaan **68.33%** vertailutasoon&#46; Kuolemaluokan herkkyys oli **26.32%** ja ei&#45;kuolemaluokan
herkkyys oli **92.68%**. Suurempi tarkkuus ei tarkoittanut kuolemaluokan parempaa tunnistamista&#46;
Nämä tulokset kuuluvat erilliseen VotingEnsemble&#45;ajoon,
eivät aiempaan SDK&#58;lla koulutettuun RandomForestiin&#46; Kerätyistä luokkatunnisteista ei laskettu
pidätetyn aineiston AUC&#45;arvoa&#46;

Studion alkuperäinen **Testi** &#45;välilehti tuli näkyviin, kun käyttöönotto oli valmis&#46; Sen
käyttäjän käynnistämä yhden rivin pyyntö näytti ilmoituksen **Mallin testaaminen epäonnistui&#58; verkkovirhe**,
vaikka sama pyyntö onnistui todennetun HTTPS&#45;yhteyden kautta&#46; Selaimessa
tehtävää päättelyä ei siis ole varmennettu; palvelun onnistuminen ei poista käyttöliittymän
virhettä&#46; Älä vaihda huomaamatta suoritusalustaa, poista todennusta käytöstä tai heikennä
selaimen suojauksia&#46; Säilytä jokaisen ajon rajatun siivouksen kuitit; lopullista
pilvilaskutusta ei ole vielä varmennettu&#46;

## Harjoitusaika

Suorita [tehtävä](assignment.md)&#46; Jos sinulla ei ole Azure&#45;käyttöoikeutta, toimita paikalliset
tarkistukset ja tarkistettu työmääritys sekä merkitse reaaliaikaiset vaiheet nimenomaisesti estetyiksi&#46;
Se on hyödyllistä näyttöä, ei väite käyttöönotetusta mallista&#46;

Vertaa luokittelua ja arviointia koskevaa selitystäsi Microsoftin
[ML for Beginners &#45;luokittelutunteihin](https://github.com/microsoft/ML-For-Beginners/tree/main/4-Classification).
Tämä klassisen koneoppimisen lisämateriaali ei korvaa Azure ML &#45;alustaa&#46;

Jos haluat myöhemmin rakentaa generatiivisen tekoälyn sovelluksia, Microsoftin
[Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners)
on erillinen valinnainen oppimispolku&#46; Sen mallit ja sovellusten työnkulut
eivät korvaa tämän oppitunnin klassisen Azure ML SDK v2 &#45;kokeilua&#46;

## Ratkaisun läpikäynti

Viite [muistikirja](solution/notebook.ipynb) erottelee valmistelun, koulutuksen,
valinnan,/rekisteröinnin, käyttöönoton ja siivouksen&#46; Lue selittävä solu
ennen kunkin vaiheen käyttöönottoa&#46; Aputoiminto on yhteinen ohjatun muistikirjan kanssa, joten
niiden tietosisällön skeemat ja turvalliset työasetukset eivät voi eriytyä toisistaan&#46;

Odotetut paikalliset tulokset ovat 239/60 koulutus&#45;/ja testiriviä, ei kohteen/jatkokäsittelysarakkeita
pyynnöissä sekä läpäistyt offline&#45;testit&#46; Reaaliaikaiset voittajat, mittarit ja ennustetunnisteet
riippuvat ajosta; virheistä ja puuttuvista kiintiöistä on raportoitava&#46;

## Tietotesti

1. Miksi ominaisuuden `time` pois jättäminen estää ennustusvaiheen tietovuodon todistamatta kuitenkaan kliinistä kelpoisuutta?
2. Mitä kustannuksia voi jäädä, kun nollaminimillä toimiva koulutusklusteri siirtyy käyttämättömäksi?

## Luvun yhteenveto

Yhdistit tietosopimuksen rajattuun, versioituun AutoML&#45;työnkulkuun ja opit,
missä paikallisen näytön rajat tulevat vastaan&#46; Seuraavaksi oppitunnilla 20 tarkastellaan, miten todellisten sovellusten näyttöä
voi arvioida kriittisesti&#46;

[Luennon jälkeinen tietovisa](https://ff-quizzes.netlify.app/en/ds/quiz/37)

## Lähteet ja versiotarkistus

Tarkistettu 11&#46; joulukuuta 2026&#58;

- [Azure ML&#58;n julkaisutiedot](https://github.com/Azure/azure-sdk-for-python/blob/main/sdk/ml/azure-ai-ml/CHANGELOG.md) ja [Azure Identityn julkaisutiedot](https://github.com/Azure/azure-sdk-for-python/blob/main/sdk/identity/azure-identity/CHANGELOG.md)&#58; yllä nykyiset vakaiden versioiden asiakasohjelmapinnit; julkaisemattomia versioita ei pidä käyttää asennuskohteina&#46;
- [PyYAML&#45;julkaisut](https://github.com/yaml/pyyaml/releases)&#58; kiinnitetty jäsennin lukee viedyt mallin metatiedot `safe_load`&#58; profiili ei ole täydellinen transitiivisten riippuvuuksien lukitustiedosto&#46;
- [AutoML&#58;n määrittäminen SDK v2&#58;lla](https://learn.microsoft.com/azure/machine-learning/how-to-configure-auto-train?view=azureml-api-2)&#58; MLTable, luokittelu ja rajoitukset&#46;
- [Virallinen taulukkomuotoisen AutoML&#58;n esimerkki](https://github.com/Azure/azureml-examples/tree/main/sdk/python/jobs/automl-standalone-jobs/automl-classification-task-bankmarketing)&#58; alityöt ja luodut artefaktit; sen aineisto poikkeaa meidän aineistostamme&#46;
- [MLflow&#45;hallittujen päätepisteiden opas](https://learn.microsoft.com/azure/machine-learning/how-to-deploy-mlflow-models-online-endpoints?view=azureml-api-2)&#58; rekisteröidyt mallit, kooditon ja nimenomainen mukautettu pisteytys sekä `input_data`.
- [Päätepisteiden todennus](https://learn.microsoft.com/azure/machine-learning/how-to-authenticate-online-endpoint?view=azureml-api-2) ja [työtilan käyttöoikeudet](https://learn.microsoft.com/azure/machine-learning/how-to-assign-roles?view=azureml-api-2).
- [SDK v1&#58;n tukitiedote](https://learn.microsoft.com/previous-versions/azure/machine-learning/how-to-deploy-azure-container-instance?view=azureml-api-1)&#58; tuki päättyi 30&#46; kesäkuuta 2026; tämä ei tarkoita, että jokaisen olemassa olevan v1&#45;työn suoritus olisi päättynyt&#46;

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->