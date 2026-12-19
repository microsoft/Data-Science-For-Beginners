# Andmeteadus pilves: vähese koodiga/ja koodivaba viis

## Sissejuhatus

Oled harjutanud andmete kogumist, analüüsimist ja esitlemist. Nüüd kasuta neid
samu valikuid **Azure Machine Learning Studios** klassikalise
tabelandmete AutoML-katse seadistamiseks. AutoML proovib algoritme ja sätteid; sina
otsustad endiselt, kas andmed, sihtväärtus ja hindamine on asjakohased.

Kohaliku ettevalmistuse saab teha ilma Azure'i kontota. Treenimiseks ja
valikuliseks juurutamiseks kasutatakse tasulisi ressursse ning need nõuavad selgesõnalist luba.
Andmete loomist, piiratud treenimist, tulemuste kontrollimist ja mudeli registreerimist
on täielikus brauseris kontrollitud. Valikuline teenindamine läbis SDK ja HTTPS-i kontrollid,
kuid brauseri Test-paneel andis võrgutõrke. Allpool olev juurutamise ja
valideerimise kirje selgitab seda piiri. Kasutajaliidese sildid võivad erineda; kasuta
lingitud ametlikke juhendeid ja pane erinevused kirja, selle asemel et tasulise
toiminguga oletamise peale edasi minna.

[Loengueelne test](https://ff-quizzes.netlify.app/en/ds/quiz/34)

## Õpieesmärgid

Kirjeldad klassifitseerimisülesannet, uurid versioonitud andmevara,
seadistad väikese AutoML-otsingu ja tõlgendad selle valideerimistulemusi. Need
oskused kanduvad üle 19. õppetunni Python SDK v2 töövoogu samal platvormil.

Samuti õpid eristama treenimist valikulisest järeldamisest ja pidama
arvestust puhastamise kohta. Edukas kasutajaliidese toiming ei tõenda, et mudel on
kavandatud populatsiooni jaoks ohutu või kasulik.

## Mõistete alus

Katse **katse** koondab seotud treenimistöid. Töö **töö** on konkreetne käivitus
ja selle **alamtööd** on katsed, millega testitakse erinevaid mudeleid. Andme **vara
vara** nimetab andmestiku ja versiooni, et saaksid sisendeid hiljem jälgida.

Meie näites kasutatakse ajaloolist andmestikku Heart Failure Clinical Records.
`DEATH_EVENT` on surm jälgimisperioodi jooksul patsientide seas, kellel oli juba südame
puudulikkus – mitte südameatakk ega südamepuudulikkuse teke. See on üksnes
õppimisharjutus, mitte meditsiiniline ennustusteenus. Jälgimisperioodid erinevad,
kohort on väike ja binaarne klassifitseerimisharjutus ei asenda elulemuse
analüüsi ega kliinilist valideerimist.

```text
Define prediction time → validate data → separate final test rows
→ configure AutoML → inspect validation results → record lineage
→ optionally test HTTPS inference → verify cleanup
```

## 1. Andmete mõistmine ja ettevalmistamine

Alusta sellest, et otsustad, millised andmed oleksid ennustuse tegemise ajal kättesaadavad. Selles
harjutuses kasutame lähteandmeid ja jätame jälgimisperioodi kestuse välja `time`.
Sellise mõõdiku lisamine, mis saab teatavaks alles hiljem, on **ennustamise ajal
andmeleke**: see võib muuta valideerimistulemuse paremaks, aitamata samas päris ennustamisel.

Algses CSV-failis on need 13 veergu. Jäta binaarsed arvveerud kujule 0/1;
ära teisenda neid treenimise ja järeldamise vahel meelevaldselt stringideks või JSON-i tõeväärtusteks.
Kolonn

| Veerg | Tähendus / ühikud |
| --- | --- |
| `age` | Vanus aastates |
| `anaemia` | Punaste vereliblede või hemoglobiini vähenemine, kodeeritud kujul 0/1 |
| `creatinine_phosphokinase` | CPK ensüümi tase, mcg/L allika kirjelduses |
| `diabetes` | Diabeedi näitaja, 0/1 |
| `ejection_fraction` | Südame iga kokkutõmbega väljutatava vere protsent |
| `high_blood_pressure` | Hüpertensiooni näitaja, 0/1 |
| `platelets` | Trombotsüüdid, kilotrombotsüüdid/mL allika kirjelduses |
| `serum_creatinine` | Seerumi kreatiniin, mg/dL |
| `serum_sodium` | Seerumi naatrium, mEq/L |
| `sex` | Allika binaarne soo kodeering; ära järelda sellest kõikehõlmavat soomääratlust |
| `smoking` | Suitsetamise näitaja, 0/1 |
| `time` | Jälgimisperiood päevades; jäta lähteennustajatest välja |
| `DEATH_EVENT` | Surm jälgimisperioodi jooksul, 0/1; sihtväärtus, mitte kunagi sisendtunnus |

Kasuta [UCI andmestikku](https://archive.ics.uci.edu/dataset/519/heart+failure+clinical+records)
([ZIP-faili allalaadimine](https://archive.ics.uci.edu/static/public/519/heart+failure+clinical+records.zip)).
Andmestiku [Kaggle'i koopia](https://www.kaggle.com/andrewmvd/heart-failure-clinical-data)
on alternatiivne allikas ainult siis, kui CSV vastab allpool olevale kontrollsummale.
Säilita [CC BY 4.0 omistus](https://creativecommons.org/licenses/by/4.0/)
ja viita allikale: Chicco ja Jurman (2020), *Masinõpe suudab ennustada
südamepuudulikkusega patsientide elulemust üksnes seerumi kreatiniini ja väljutus
fraktsiooni põhjal*. Algset kliinilist kohorti kirjeldatakse lingitud
andmestiku dokumentatsioonis. Artikli pealkiri ei tähenda kliinilist heakskiitu.

Kontrollitud allikas sisaldab **299 rida, millest 203 sihtväärtust on nullid ja 96 ühed**. Selle CSV-faili
SHA-256 on:

```text
9c73cea7468ff5d517801ec050fe9993da5912fce4b56f296f8df3b38dd75912
```

Kasuta [19. õppetunni kohaliku ettevalmistuse juhiseid](../19-Azure/README.md#acquire-and-prepare-the-data)
täpselt 239-realiseks treening- ja/60-realiseks testiosaks saamiseks. Selle väikese kohaliku abiskripti käivitamine on
selle vähese koodiga õppetunni valikuline ettevalmistus, mitte Azure SDK-ga treenimine.
Juhendaja võib anda valmis kaustad ja manifesti õppijatele, kes
eelistavad täielikult kasutajaliidesel põhinevat lähenemist. Ära asenda andmestikku vaikselt
kontrollimata andmestikuga.

Laadi üles ainult `artifacts/train` kaust. See sisaldab `records.csv`, 11 lähteennustajat ja
ning `DEATH_EVENT`faili. `MLTable` on väike `MLTable` tekstifail lugemisjuhistega: see nimetab CSV-faili ning määrab selle eraldaja,
kodeeringu, päised ja täisarvulise tüübi
jaoks. CSV-tekst ei sisalda `DEATH_EVENT`veerutüüpe. Selgesõnalise täisarvuks teisendamiseta võib Studio tuletada kümnendväärtusega
sildid ja need klassifitseerimiseks tagasi lükata, isegi kui kõik väärtused on 0 või 1.
Studio
Table **mltable (töövoog nõuab seda faili koos andmetega;)** ainult CSV-faili üleslaadimisest ei piisa.
Kontrolli, et selles kaustas oleks ainult need kaks faili ja et

oleks CSV-failist `time` eemaldatud. Jäta
ja `artifacts/test/records.csv` kohalik `request.json` lõplikuks hindamiseks.
Positiivseid testjuhtumeid on 19. Ära laadi üles kogu
artifacts-kausta, mis segaks treeningu- ja testread kokku.

## 2. Väikese Studio katse seadistamine

Enne Studiosse sisenemist lepi kokku olemasolev tööruum, tellimus,/ressursi
rühm, piirkond, administraatori heakskiidetud õigused, protsessori kvoot, rahaline eelarve
ja puhastamise eest vastutaja. Ära loo tööruumi ega küsi laia omanikurolli
ainult õiguste vea vältimiseks. Tellimuse pakkumine või krediit ei
garanteeri, et see katse on tasuta.

Logi sisse [Azure Machine Learning Studiosse](https://ml.azure.com) alles pärast
heakskiidu saamist. Ametlik [koodivaba õpetus](https://learn.microsoft.com/azure/machine-learning/tutorial-first-experiment-automated-ml?view=azureml-api-2)
kirjeldab töö loomise ekraane, kuid kasutab **teistsugust andmestikku**. Mõned selle lehe
juurutamise näited kirjeldavad endiselt ACI-d/autentimine välja lülitatud
teenindusega; **ära kasuta siin neid sätteid**. Meie valikulisel juurutamisel järgitakse selle asemel
kehtivat hallatava MLflow lõpp-punkti juhendit.

Kasuta sisselogimiseks täielikku brauserit ning täida seal kõik Windows Hello,
turvavõtme või mitmikautentimise päringud. Kontrolli jaotisi **Profile** ja **Switch
Directory** veendumaks, et brauser kasutab heakskiidetud kontot, kataloogi ja tellimust.
Azure CLI autentimine on eraldi: töötav CLI seanss ei kinnita,
millist kontot Studio kasutab.

1. Vali heakskiidetud tööruum. Ava **Authoring → Automated ML → New
   Automated ML job**. Kontrollitud viisard rühmitab sätted jaotistesse **Training
   method**, **Basic settings**, **Task type & data**, **Task settings**,
   **Compute** ja **Review**. Kui küsitakse meetodit, vali automaatne treenimine.
2. Jaotises **Basic settings**, pane katsele nimi, näiteks `heart-failure-education`
   ja anna tööle kordumatu nimi, mille üles märgid.
3. Jaotises **Task type & data**, vali **Classification**. Uue vara puhul
   vali **Create** ja pane sellele nimeks `heart-failure-baseline-studio`. Kui see nimi
   on juba kasutusel, jäta töö viisard avatuks ja ava tööruumi **Data**
   loend teises brauseri vahekaardis. Vali olemasolev vara ja seejärel
   **New version** selle asemel, et luua sama nimega duplikaat. Mõlemal juhul jäta
   **Table (mltable)** selle tüübiks ja seejärel vali **From local files**.
4. Vali heakskiidetud andmesalv, seejärel **Upload folder** ja vali ainult
   `artifacts/train`. Selle `MLTable` seadistus peab viitama failile `./records.csv` komaga
   eraldamise, UTF-8 kodeeringu, esimese rea päiste ja täisarvuks teisendamisega
   `DEATH_EVENT`jaoks; ettevalmistusabiprogramm kirjutab need seaded. Kinnita, et mõlema
   faili üleslaadimine lõppes, jättes
   **Overwrite if already exists** välja lülitatuks. Selles töövoos kasutatakse `MLTable`
   lugemisjuhiseid, mitte eraldi CSV-vormingu kuva.
5. Vaata vara üle ja loo see. Uus vara saab algselt versiooninumbri `1`; paranduse korral
   luuakse uus versioon. Pane kirja selle tüüp, ID ja versioon. Mine tagasi töö
   viisardisse, **värskenda** andmete loendit ja vali vara uuesti selgesõnaliselt:
   ainult värskendamine võib jätta varasema valiku alles. Ära kirjuta üle faile,
   millel põhineb varasem versioon. Eraldi nimi väldib selle segiajamist 19. õppetunni
   `heart-failure-baseline-train:1` MLTable'iga. Kontrolli, et lähtefailis oleks 239 rida
   ja 12 arvulist veergu, mõlemad sihtklassid ning poleks `time`-i, ja uuri
   veerge, mida Studio enne treenimist loeb.
6. Vali sihtväärtuseks `DEATH_EVENT` ja kontrolli, et Studio näitaks täisarvulist
   tüüpi, mitte **Decimal**. Vali esmaseks mõõdikuks **AUCWeighted** esmase mõõdikuna
   (SDK kirjapilt: `AUC_weighted`). Vali **k-kordne ristvalideerimine** ja määra
   **Number of cross validations** väärtuseks **3**. Andmete valiku muutmine võib
   selle välja lähtestada, seega kontrolli seda enne esitamist uuesti. Jäta **Test data** väärtuseks
   **None**; ära kasuta eraldatud testfaili mudeli valimiseks.
7. Ava **View additional configuration settings**. Tühjenda **Explain best
   model** ja **Enable ensemble stacking**. Lülita välja **Use all supported
   models**, ja vali seejärel **LogisticRegression** ja **RandomForest** jaotises
   **Allowed models**. Jäta valikuline **Positive class label** tühjaks, et kasutada
   automaatset valikut. See on mudeli säte, mitte sisselogimisväli: sulge
   paroolihalduri soovitused ja eemalda kõik automaatselt täidetud kontoandmed.
   Salvesta need sätted. Pane kirja samaväärne blokeerimisloend, kui kasutajaliides
   pakub selle asemel seda võimalust.
8. Laienda jaotist **Limits**. Määra **Max trials** väärtuseks **3**, **Max concurrent trials**
   väärtuseks **1**, **Max nodes** väärtuseks **1**, **Experiment timeout (minutit)** väärtuseks **20**
   ja **Iteration timeout (minutit)** väärtuseks **15**. Kontrollitud Studio kasutajaliides
   lükkab alla 15-minutilised iteratsiooni ajalõpud tagasi; ära kopeeri SDK näite
   viie minuti piirangut sellele väljale. Enne jätkamist kontrolli, kas kuvatakse
   väljade valideerimise teateid.
9. Vali heakskiidetud protsessori **arvutusklaster**, miinimumiks **0**, maksimumiks **1** üks sõlm,
   ning määra **120 sekundit** jõudeoleku järel skaleerumiseks. Ära kasuta püsivalt töötavat
   arvutusinstantsi ega üle vaatamata serverivabu vaikesätteid. Vali tegelik SKU
   alles pärast mälu, hinna, piirkondliku saadavuse ja kvoodi kontrollimist.
10. Vaata kõik sätted enne üle, kui valid **Submit training job**. Kui praeguses kasutajaliideses ei saa
    piiranguid väljendada, peatu enne esitamist ja kasuta piiranguteta vaikesätete aktsepteerimise asemel
    19. õppetunni selgesõnalist SDK v2 konfiguratsiooni.

Kontrollitud Studio kasutajaliideses on virnastamise lüliti, kuid eraldi hääletamise
lülitit pole. Mõlemad meetodid ühendavad treenitud mudeleid; ainult virnastamise väljalülitamine ei
tõenda, et hääletamine on keelatud. Hääletava ansambli töö võib pärast
otsingukatseid lisatööd teha. 19. õppetunni SDK profiil keelab selgesõnaliselt mõlemad meetodid ja
kasutab viieminutilisi katsete ajalõppe. Vali oma heakskiidetud
eelarvele sobiv profiil, selle asemel et pidada neid kahte konfiguratsiooni identseks.

Jälgi tööd ja kulusid. Kui seinakellaaeg jõuab 30 minutini ja käivitus pole lõppenud,
tühista see Studios, kontrolli tühistamist ja seejärel korista ressursid. Otsingu ajalõpud ei ole
kulude range ülempiir: ettevalmistamine, selgitused ja muud toimingud võivad aega
ja kulusid lisada. Väikese eelarve tõttu võib katse lõppeda õigustatult eduka mudelita.

## 3. Uuri tulemust, mitte ainult edetabelit

Kui ülemastme töö olekuks saab **Completed**, ava **Models + child jobs** ja uuri
valitud katse **Metrics**. Pane kirja ülemastme ja alamtöö ID-d, treeningu
andmeversioon, lahendatud keskkonna versioon, mõõdik ja valideerimismeetod.
Vaata lisaks AUC-le ka segadusmaatriksit ja klassipõhist saagist.

„Parim” tähendab parimat proovitud katset selle mõõdiku järgi – mitte parimat võimalikku,
erapooletut või kliiniliselt valideeritud tulemust. Tunnuste selgitused kirjeldavad sobitatud mudeli
käitumist, mitte põhjuslikke seoseid. Selgituste loomine on valikuline,
eraldi eelarvestatav töö.

Valitud alamtöö jaotises **Outputs + logs**, otsi MLflow mudelikausta,
mis sisaldab `MLmodel`, selle signatuuri, `conda.yaml`, `python_env.yaml`,
`requirements.txt` ja salvestatud mudelit. Loe ka käitusaja metaandmeid, mitte ainult
tunnuste nimesid; treeningu käituskeskkond on sinu kohalikust Pythoni
keskkonnast eraldi.

Ava alamtöö tööriistaribalt **More commands → Register model**. Vali selle kaustaga nimega
väljund, kinnita **MLflow** tüüp ja sisesta mudeli
nimi ning versioon. Vaata enne **Register**. toimingu tegemist kõik üle. Ava edulingi kaudu mudel ja kontrolli
selle tüüpi, versiooni ja **Created by job** linki valitud alamtööga võrreldes.
Kui artefaktid puuduvad, uuri tööd, selle asemel et valida
juhuslik pickle&#46; Võrdle järgmisega
[ametlik registreerimisjuhend](https://learn.microsoft.com/azure/machine-learning/how-to-deploy-mlflow-models-online-endpoints?view=azureml-api-2).

## 4&#46; Valikuline HTTPS&#45;i juurutamine ja puhastamine

Koolitustunni saad lõpetada ka nii, et veebiteenus ei jää tööle&#46;
Juurutamine on valikuline ja sellel on eraldi kvoodi/õiguste/ja eelarve kontrollvärav&#46;
Hallatud võrgus olevad eksemplarid võivad tekitada arveid ka siis, kui päringuid ei saabu&#46;

Järelduse tegemise proovimiseks kasuta valikut **Lõpp&#45;punktid → Reaalajalised lõpp&#45;punktid → Loo** ja vali
registreeritud MLflow mudel&#46; Vali **Rohkem suvandeid** selle asemel, et kohe
kiirjuurutuse paneeli esitada&#58; vaikimisi oli märgitud kolm eksemplari&#46;
Jaotises **Lõpp&#45;punkt**, vali kordumatu nimi, **Hallatud** arvutusressursid ja **Microsoft Entra
põhinev (Azure AD)** autentimine (`aad_token`)&#46; Kontrolli, et sisselogitud
identiteedil oleks skoorimise õigus&#46; Vaata juurutuse ja arvutusressursside sätted üle,
sealhulgas veendu enne esitamist, et heakskiidetud teeninduseksemplare on täpselt üks&#46;

MLflow koodivaba juurutamine saab mudeli põhjal luua skoorimiskeskkonna&#46;
Enne järgu loomise lubamist vaata üle selle sõltuvused ja oma organisatsiooni heakskiidetud paketiallikad&#46;
Õppetund 19 pakub selle asemel Microsofti kureeritud lahendatud
keskkonna koos selgesõnalise skoorimisadapteriga ning kontrollib allalaaditud mudeli
artefakte&#46;

Täpsema viisardi etapis **Kood &#43; keskkond** on lüliti **Keskkonna kohandamine
ja skoorimisskript** Selle selgesõnalise tee puhul vali
[õppetunni 19 skoorimisadapter](../../../../5-Data-Science-In-Cloud/19-Azure/scoring/score.py) ja täpne kureeritud
keskkonna versioon, mis on mudeli jaoks registreeritud&#46; Ära asenda seda valija
uusima versiooniga&#46; Kontrollitud liideses oli loendis `ai-ml-automl:65` aga
mudeli lahendatud versiooni järgi filtreerides `41` ei andnud tulemusi&#46; Kättesaadavaks jäid
versioonitud registri leht ja SDK viide&#46; Kui viisardis pole vajalik versioon või autentimissätted saadaval, peatu enne
kui valid
**Juuruta** ning kasuta heakskiidu korral õppetunni 19 selgesõnalist SDK konfiguratsiooni; ära
keela autentimist ega loo ülevaatamata asenduskeskkonda&#46;

Pane kirja, kas juurutus loodi Studio või SDK kaudu&#46; Seejärel kontrolli
tegelikku teeninduskeskkonda ja mudeli signatuuri 11 tunnusega
päringu alusel&#46; Oota, kuni juurutuse olekuks saab **Õnnestus**; kontrollitud liideses
ei kuvatud valikut **Testi** kuni juurutuse loomine oli veel pooleli&#46; Ava **Testi**,
vali selgesõnaliselt soovitud juurutus ja kleebi ettevalmistatud `request.json`.
See lühem näide näitab sama struktuuri ühe reaga&#58;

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

Ülalolev rida on sünteetiline ja näitab ainult struktuuri&#46; Ära kunagi lisa päringusse sihtmuutujat
ega järelkontrolli kestust&#46; See `input_data` ümbris vastab MLflow
koodivabale teenindamisele ja õppetunni 19 adapterile; teised kohandatud skriptid võivad vajada
teistsugust vormingut&#46; Kontrolli, et
lõpp&#45;punkti URI algab **HTTPS&#45;iga**, TLS&#45;i kontrollimine oleks sisse lülitatud ning ära kunagi
kleebi mandaate salvestatud märkmikku&#46;

Vali **Testi** ja vaata tegelik vastus üle&#46; Kui paneel kuvab teate
**Võrguviga**, ära käsitle seda teadet ennustusena ega muuda
autentimise, TLS&#45;i või brauseri kaitsesätteid selle kadumiseks&#46; Pane kirja
brauseri tõrge eraldi kõigist lubatud SDK/HTTPS&#45;i kontrollidest&#46; Valideerimise käigus õnnestus reserveeritud testhulgast pärit ühe rea päring autentitud
HTTPS&#45;i kaudu, kuid sama päringu puhul kuvati Studios teade
sama päring Studios
**Mudeli testimine nurjus&#58; võrguviga**.

Oota iga rea kohta üht klassisilti, mitte garanteeritud `[true, false]` järjestust&#46; Null
tähendab, et sobitatud mudel valis klassi „järelkontrolli ajal ei registreeritud surma“;
see ei tõenda, et inimene on ohutus või tal ei teki infarkti&#46; Kasuta
täpsuse, saagise ja enamuse klassi baastaseme esitamiseks üks kord tegelikke eraldatud testandmete silte&#46;
Dokumenteeri ebakindlus selle asemel, et lõplikku testhulka häälestamiseks kasutada&#46;

Pärast testimist või nurjunud juurutamist kustuta **ainult selle harjutuse**
lõpp&#45;punkt ja juurutused&#46; Tühista pooleliolevad tööd, kustuta spetsiaalne treeningklaster
ja peata/kustuta kõik eraldi loodud arvutuseksemplarid&#46; Veendu, et need
nimed puuduvad ja ükski sõlm ei tööta&#46; Pane puhastamise kinnitus kirja&#46; Üleslaaditud
andmed, mudeli varad, salvestusruum, registripildid ja logid võivad endiselt tasulised olla;
varade arhiveerimine ei kustuta nende baite&#46; Kogu ressursirühma kustutamiseks
on vaja eraldi kinnitust, et kõik ressursid kuuluvad selle harjutuse juurde&#46;
Azure ML&#45;i pehme kustutamise säilitusaeg võib reserveerida eemaldatud tööruumi nime; kasuta uut nime
uue ühekordse harjutuse jaoks, selle asemel et taastada või tühjendada tööruum, mille omanikku sa pole kontrollinud&#46;
tööruumi, mille omanikku sa pole kontrollinud&#46;

## Kõik kokku

Studio ja SDK v2 väljendavad samu masinõppeotsuseid, isegi kui nende andmevara
viisardid erinevad&#46; Säilita koos algandmete räsi, ettevalmistatud jaotuse manifest, täpsed
vara&#45;ID&#45;d/versioonid, töö/keskkond/mudeli ID&#45;d, hindamine ja puhastamine&#46;

11&#46; detsembril 2026 laaditi kogu brauseris tehtud juhendi käigus ettevalmistatud treening
andmed üles, loodi parandatud täisarvulise sihtmuutujaga vara versioon ja esitati üks piiratud
Studio töö&#46; See valmis umbes 12 minutiga&#46; Edetabelis oli kaks
RandomForesti katset ja üks võitnud VotingEnsemble koos ristvalideerimise
kaalutud AUC&#45;ga **0.7644**. Võitja mõõdikud, MLflow failid ja käitusaja metaandmed
vaadati üle enne selle registreerimist Studio kaudu&#46;

Algne segadusmaatriks liitis kokku kolme valideerimisvoldi tulemused&#46; Read tähistavad tegelikke
silte ja veerud ennustatud silte&#58;

| Tegelik klass | Ennustatud 0 | Ennustatud 1 |
| --- | --- | --- |
| 0 | 143 | 19 |
| 1 | 39 | 38 |

Klassi 1 puhul **saagis** näitab tegelike positiivsete osakaalu, mis leiti&#58;
`38 / (39 + 38)`ehk **49.35%**. See on kasulik meeldetuletus, et
mudelit ei tasu hinnata ainult AUC põhjal&#46; Need arvud kirjeldavad treeningu ristvalideerimise ridu,
mitte 60&#45;realist eraldatud testhulka&#46; Koondatud arvudest arvutatud suhtarvud võivad samuti
erineda Studio voldipõhiste mõõdikute keskmistest&#46;

Lõpp&#45;punkti viisardit uuriti eraldi&#58; Entra autentimine ja kohandatud
skoorimisskript olid saadaval, kuid täpset kureeritud käituskeskkonda loendis polnud&#46;
Heakskiidetud SDK varuvariant juurutas Studios registreeritud mudeli kursuse
adapteri ja täpse käituskeskkonnaga&#46; Nii SDK käivitamine kui ka autentitud HTTPS tagastasid
samad 60 eraldatud testhulga ennustust&#46; Puuduva veeru ja liiga suure täisarvuga päringud
lükati tagasi HTTP 424 ja mudeli olekuga 400; neid ei loetud ennustusteks&#46;

Selle puutumata testhulga puhul oli täpsus **71.67%**, võrreldes **68.33%**
enamuse klassi baastasemega&#46; Surmaklassi saagis oli **26.32%** (5 juhtu 19&#45;st);
mittesurma klassi saagis oli **92.68%** (38 juhtu 41&#45;st)&#46; Need pärinevad ristvalideerimise tulemustest erinevatest ridadest ja
mõõdikutest&#46; Koguti ainult klassisilte, seega eraldatud testhulga AUC&#45;d ei arvutatud&#46;
eraldatud testhulga AUC&#45;d ei arvutatud&#46;

Pärast juurutamist kontrolliti algupärast vahekaarti Test&#46; Kasutaja algatatud päringu puhul
kuvati teade **Mudeli testimine nurjus&#58; võrguviga**, seega jääb brauseris järelduse tegemine
edukatest teenuse kontrollidest hoolimata kontrollimata&#46; See ei tähenda, et juurutus toimis ainult kasutajaliideses või et kogu protsess õnnestus kasutajaliideses&#46; Vaata õppetunnist 19
eraldi SDK&#45;ga treenitud mudeli tulemusi&#46; Sinu enda kvoot, õigused, keskkonna
ühilduvus, juurutus, kulud ja puhastamine tuleb endiselt üle kontrollida; varasem
kontroll ei ole garantii ega kliiniline valideerimine&#46;
varasem kontroll ei ole garantii ega kliiniline valideerimine&#46;

## Harjutamise aeg

Tee ära [ülesanne](assignment.md)&#46; Kui pilvele juurdepääs puudub, esita
andmeleping ja kommenteeritud konfiguratsiooniplaan ning märgi reaalajas tehtavad sammud selgesõnaliselt
takistatuks; ära mõtle välja ekraanipilte ega mõõdikuid&#46;

Klassikalise masinõppe lisateadmiste saamiseks vaata Microsofti
[algajatele mõeldud masinõppe klassifitseerimise õppekava](https://github.com/microsoft/ML-For-Beginners/tree/main/4-Classification).
See täiendab hindamise käsitlusi, kuid ei muuda selle õppetunni platvormi&#46;

Eraldi valikulise teemana tutvu Microsofti
[algajatele mõeldud generatiivse tehisintellekti materjalidega](https://github.com/microsoft/generative-ai-for-beginners).
Selle generatiivse tehisintellekti rakenduste õppetunnid ei asenda seda klassikalist Azure ML&#45;i
Studio katset ega lisa ülesandele nõudeid&#46;

## Lahenduse läbivaatus

Võrdle oma konfiguratsiooni tabeli ja piiratud töö sätetega, mis on kirjas
[õppetunnis 19](../19-Azure/README.md)&#46; Selle näidis sisaldab kohalikke päringukontrolle
ja valikulist kaitsemeetmetega Azure&#39;i töövoogu&#46; Erinev võitnud algoritm või
ennustus pole iseenesest viga&#46;

Kontrolli hoopis, kas sihtmuutuja/tunnused on õiged ja kas testhulka ei kasutatud treenimiseks,
mõõdikud on lõplikud, andmete päritolu on kirjas ja puhastamine kontrollitud&#46; Puuduv kvoot
või ebaõnnestunud treening tuleb ausalt dokumenteerida&#46;

## Teadmiste kontroll

1. Miks tuleks järelkontrolli mõõtmine baastaseme ennustusest välja jätta?
2. Miks ei tõenda kõrge valideerimise AUC kliinilist kasulikkust?

## Peatüki kokkuvõte

Sidusid andmestiku valikud Studio AutoML&#45;i töövooga ja õppisid eristama
väikest õppekatset töösüsteemist&#46; Järgmises õppetunnis väljendad samu otsuseid toetatud SDK v2 abil&#46;
Järgmises õppetunnis väljendad samu otsuseid toetatud SDK v2 abil&#46;

[Loengu järel tehtav viktoriin](https://ff-quizzes.netlify.app/en/ds/quiz/35)

## Ülevaade ja iseseisev õppimine

Allikad vaadati üle 11&#46; detsembril 2026&#58;

- [AutoML&#45;i konfigureerimine](https://learn.microsoft.com/azure/machine-learning/how-to-configure-auto-train?view=azureml-api-2).
- [Hallatud MLflow lõpp&#45;punktid ja sisendvorming](https://learn.microsoft.com/azure/machine-learning/how-to-deploy-mlflow-models-online-endpoints?view=azureml-api-2).
- [Võrgus olevate lõpp&#45;punktide autentimine](https://learn.microsoft.com/azure/machine-learning/how-to-authenticate-online-endpoint?view=azureml-api-2).
- [UCI andmestik ja viitamine](https://archive.ics.uci.edu/dataset/519/heart+failure+clinical+records).

Hoidla vanemad ekraanipildid on ajaloolised näited, mitte tõendid
kasutajaliidese praeguse käitumise kohta&#46; Azure Container Instancesi kasutuselt kõrvaldamist ei väideta;
see kursus kasutab nüüd autentitud hallatud lõpp&#45;punkte&#46;

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->