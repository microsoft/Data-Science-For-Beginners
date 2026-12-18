# Andmeteadus pilves&#58; Azure Machine Learning SDK v2

## Sissejuhatus

18&#46; õppetunnis kasutasid Azure Machine Learning Studiot treeningu
eksperimendi kirjeldamiseks&#46; Siin kirjeldad sama klassikalist tabelandmetel põhinevat klassifitseerimisülesannet
Pythonis&#46; Platvorm on endiselt **Azure Machine Learning**, mitte mõni muu tehisintellekti
teenus&#46;

Alusta kohapeal&#58; saad andmeid valideerida ja SDK&#45;objekte luua ilma sisse logimata
või raha kulutamata&#46; Treenimine ja valikuline juurutamine on eraldi, selgesõnaliselt
autoriseeritavad sammud&#46; **Võrguühenduseta kontrollid ei tõesta, et pilvetöö või lõpp&#45;punkt
töötab.**

[Loengueelne viktoriin](https://ff-quizzes.netlify.app/en/ds/quiz/36)

## Õpieesmärgid

Seostad elutsükli andmehõive, analüüsi ja hoolduse etapid
versioonitud Azure ML&#45;i varadega&#46; Versioon on nimega hetktõmmis, mille abil saab
tuvastada, millised sisendid tulemuse andsid&#46;

Õppetunni lõpuks oskad koostada andmeleket arvestava jaotuse, kirjeldada piiratud AutoML&#45;i
töö kirjeldamisel jälgida andmete/töö/keskkonna/ja mudeli põlvnemist ning selgitada, kuidas testida ja
eemaldada valikuline autentitud hallatav lõpp&#45;punkt&#46;

## Mõistete alus

Sihtmuutuja `DEATH_EVENT` tähistab **järelkontrolli ajal südamepuudulikkusega patsientide seas toimunud
surma**. See ei tähenda südameinfarkti ega südamepuudulikkuse teket&#46; See
väike ajalooline andmestik on mõeldud õppimiseks, mitte diagnoosimiseks, triaažiks ega raviks&#46;
Järelkontrolli kestuste varieeruvus ja valitud populatsioon piiravad üldistatavust&#46;

Jätame välja `time` (järelkontrolli kestuse) ennustajatest, sest see pole teada
kavandatud baasennustuse tegemise ajal&#46; Selle eemaldamine ei muuda harjutust
valideeritud kliiniliseks mudeliks&#46; Vt [18&#46; õppetund](../18-Low-Code/README.md) lisateabe saamiseks
tunnuste tähenduste, allika omistamise ja Studio vastavate sätete kohta&#46;

```text
source CSV + checksum → fixed train/test split → versioned training data
                                            → AutoML parent/child jobs
                                            → resolved training environment
                                            → versioned MLflow model
                                            → optional HTTPS deployment
```

## 1&#46; Valmista ette kohalik keskkond

Kasuta märkmike jaoks kursuse Pythoni keskkonda&#46; Paigalda täiendav
[pilveprofiil](../../../../5-Data-Science-In-Cloud/19-Azure/requirements.txt) isoleeritud keskkonda, mitte
tootmisrakendust käitavasse keskkonda&#46; Python 3&#46;10–3&#46;13 vastab nendele
kliendipaketi nõuetele; kaugjuhitav AutoML&#45;i treeningkeskkond
on eraldi keskkond&#46;

Stabiilsed avalikud versioonid, mida kontrolliti **11&#46; detsembril 2026,** on
`azure-ai-ml==1.35.2` ja `azure-identity==1.27.1`&#46; „SDK v2” tähistab API põlvkonda;
paketi `1.x` versioon **ei** muuda seda SDK v1&#45;ks&#46; Aegunud
`azureml.core`/`azureml-sdk` teed ei kasutata&#46; Ära kopeeri selle `AutoMLConfig`,
`AciWebservice` ega `Model.deploy` näiteid sellesse märkmikku&#46;

Käivita `5-Data-Science-In-Cloud/19-Azure`:

```console
python -m pip install -r requirements.txt
python -m unittest discover -s . -p test_cloud_workflow.py -v
```

Need testid loovad ja serialiseerivad tegelikke SDK&#45;olemeid, kui võrguühendus on blokeeritud&#46;
Samuti lükkavad need tagasi vigase vorminguga hindamissisendid&#46; Need ei autendi, esita
töid ega valideeri teenuseõigusi&#46;

### Hangi ja valmista andmed ette

Laadi alla [UCI südamepuudulikkuse kliiniliste andmete ZIP&#45;fail](https://archive.ics.uci.edu/static/public/519/heart+failure+clinical+records.zip)
ja paki see lahti `heart_failure_clinical_records_dataset.csv` kausta `artifacts/source`.
Teine võimalus on hankida samad baidid [kursuse Kaggle&#39;i peeglist](https://www.kaggle.com/andrewmvd/heart-failure-clinical-data).
Ära laadi üles patsientide isikuandmeid&#46; Lähtebaidid kontrolliti selle SHA&#45;256 räsi alusel&#58;

```text
9c73cea7468ff5d517801ec050fe9993da5912fce4b56f296f8df3b38dd75912
```

Andmete [ettevalmistamise skript](../../../../5-Data-Science-In-Cloud/19-Azure/cloud_workflow.py) kontrollib seda kontrollsummat, 13 lähteveeru,
lõplikke arvväärtusi, 299 rida ja sihtmuutuja väärtuste arvu (203 nulli, 96 ühte).
Teistsugust allalaaditud faili tuleb uurida, mitte seda vaikimisi 1&#46; versioonina aktsepteerida&#46;

```console
python cloud_workflow.py artifacts/source/heart_failure_clinical_records_dataset.csv --output artifacts
```

See kirjutab 239 treeningurida ja 60 eraldatud testirida ning paigutab iga CSV&#45;faili kõrvale `MLTable` MLTable
`request.json` faili `data-manifest.json`&#46; MLTable kirjeldab tabeli lugemisviisi&#46;
Iga fail teisendab sõnaselgelt `DEATH_EVENT` sihtmuutuja täisarvuks&#58; CSV&#45;tekst ei
määra veergude tüüpe ning Studio lükkab klassifitseerimiseks tuletatud kümnendarvulised sihtmuutujad tagasi&#46;
See lugemisjuhis ei kirjuta CSV&#45;väärtusi ümber&#46;
SDK laadib kausta üles ainult siis, kui registreerid andmed selgesõnaliselt&#46;

Jaotus kasutab seemet 42 iga sihtklassi piires; testandmetes on 19 positiivset juhtumit&#46;
Hoia see testikomplekt mudeli valimisest eemal&#46; Ettevalmistatud CSV&#45;failid sisaldavad 11 baasennustajat
pluss sihtmuutujat; kumbki ei sisalda `time`.

### Ava märkmikud

Käivita [juhendatud märkmik](notebook.ipynb) sellest õppetunni kataloogist&#46; See alustab
sünteetiliste sisenditega, et testida üksnes päringu vormingut, mitte simuleerida kliinilisi
tõendeid&#46; Käivita [võrdlusmärkmik](solution/notebook.ipynb) asukohast `solution`;
see leiab ülemkataloogis asuva abifaili ja artefaktid selgesõnaliselt&#46;

Kõik võrdlusmaterjali pilveteenuse lülitid on vaikimisi `False`välja lülitatud&#46; Hoia need väljas, kuni
järgmine värav on läbitud&#46; Ära kasuta pärast pilvetoimingute lubamist käsku „Käivita kõik”&#46;

## 2&#46; Volita väike treeningkäivitus

Kasuta olemasolevat selgesõnaliselt heaks kiidetud Azure ML&#45;i tööruumi&#46; Leppige enne sisselogimist kokku tellimus,
ressursirühm, regioon, administraatori heaks kiidetud õigused, protsessori kvoot ja
rahaline eelarve&#46; Märkmik ei loo tööruumi ega
määra rolle&#46; Küsi administraatorilt ainult vajalikke tööruumi andmete/töö,
arvutuse ja (vajaduse korral) lõpp&#45;punkti toimingute õigusi, mitte kogu tellimuse ulatuses omanikuõigust&#46;

Pärast volituse saamist autendi oma masinas Azure CLI abil ja vali
heaks kiidetud tellimus&#46; Võrdlusmaterjal kasutab `AzureCliCredential` seda
tahtlikult tehtud sisselogimise kasutamiseks, selle asemel et proovida mitteseotud mandaate&#46; Määra
`AZURE_SUBSCRIPTION_ID`, `AZURE_RESOURCE_GROUP`, `AZUREML_WORKSPACE_NAME` ja
`AZUREML_TRAINING_SKU` kohalikus shellis&#46; Need identifikaatorid on konfiguratsioon,
mitte saladused; ära kunagi pane märkmikku tokeneid ega mandaate&#46;

SKU valitakse teadlikult pärast regiooni saadavuse, mälu,
hinna ja kvoodi kontrollimist&#46; Näiteks sobib protsessorimaht `Standard_DS3_v2` — see on näide, mitte
lubadus saadaoleva võimsuse või kindla hinna kohta&#46;

| Seade | Kursuse vaikeväärtus | Põhjus |
| --- | --- | --- |
| Treeningusõlmed | Vähemalt 0, kõige rohkem 1 | Vähendab jõudeoleva treeninguarvutuse mahtu&#46; |
| Jõudeoleku automaatne vähendamine | 120 sekundit | Väldib pidevalt töötavat miinimumsõlme&#46; |
| Katsete samaaegsus | 1 | Piirab samaaegset treenimist&#46; |
| AutoML&#45;i ajalõpp / katse ajalõpp | 20 / 5 minutit | Piirab otsingut; kasuliku mudeli leidmine pole garanteeritud&#46; |
| Katsed / valideerimisvoldid | 3 / 3 | Väike otsing ristvalideerimisega, kasutades ainult treeningandmeid&#46; |
| Ansambel / selgitatavuse tööd | Esialgu keelatud | Väldib lisatööd väljaspool põhiajalõppu&#46; |
| Märkmiku arvutusinstants | Pole vajalik | Korralda töö kohapeal, selle asemel et rentida veel üks virtuaalmasin&#46; |
| Veebipõhine juurutus | Väljas | Eraldatud järeldusteenus võib arvestada tasu ka jõudeoleku ajal&#46; |

Ajalõpud ei piira rahalist kulu&#58; järjekorras ootamine,/ressursside eraldamine, salvestusruum ja koristamine võivad
kogu kuluvat aega pikendada&#46; Võrdlusmaterjal tühistab lisaks pooleli oleva treeningu
pärast 30&#45;minutilist kohalikku jälgimisakent&#46; Jälgi Cost Managementi ja
Studio töö käiku; märkmiku ühenduse katkestamine **ei** tühista kaugkäivitust&#46;

## 3&#46; Koosta, uuri ja jälgi töö põlvnemist

Abifunktsioon koostab töö Azure&#39;ile saatmata&#46; Alusta väikese objektiga&#58;

```python
from cloud_workflow import build_training_job
job = build_training_job("approved-compute", "azureml:heart-failure-baseline-train:1", "ds19-example")
```

Võrdlusmaterjal registreerib ettevalmistatud kausta selgesõnaliselt versioonitud MLTable&#39;ina,
seejärel annab sellele funktsioonile tagastatud vara ID&#46; See kasutab klassifitseerimist,
`AUC_weighted` ja kolme voldiga ristvalideerimist&#46; AUC mõõdab järjestust üle
lävendite; see pole kalibreeritud individuaalne tõenäosus ega kliiniline heakskiit&#46;
Uuri ka klassipõhist saagist, segadusmaatriksit ja populatsiooni piiranguid&#46;

Pärast **lõpetatud** ülem&#45;tööd kasuta Studio jaotist **Mudelid &#43; alam&#45;tööd** valitud katse uurimiseks&#46;
Salvesta selle täpne alam&#45;töö nimi ja lõplik põhimõõdik vahemikus 0 kuni 1&#46;
Ära vali mudelit eraldatud testandmete tulemusi vaadates&#46; Võrdlusmaterjal
palub sul valitud alam&#45;töö üle vaadata, selle asemel et lisada
teine kohalik AutoML&#45;i/MLflow käituskeskkond&#46;

Jaotises **Väljundid &#43; logid**, kontrolli, et `outputs/mlflow-model` kaust sisaldab
`MLmodel`, mudeli signatuuri ja selle `conda.yaml`&#46; Märkmik registreerib
selle kausta, mitte oletatava pickle&#45;faili, kasutades selgesõnalist mudelinime ja versiooni&#46;
Seejärel laadib see registreeritud mudeli mudeli vara API kaudu alla ning kontrollib
tunnuste signatuuri, sõltuvusfaili asukohta ja failide räsi mudelit
lahti võtmata&#46; See väldib ka `jobs.download()`, mis kutsub sisemiselt välja
mõne AutoML&#45;i käivituse puhul toetamata alam&#45;töö hankimise&#46;
See kontrollib, et valitud töö on lõpetatud alam&#45;töö ja on selle ülem&#45;töö all loetletud&#46;
Mõned AutoML&#45;i alam&#45;tööd on SDK kaudu loetletavad, kuid neid ei saa hankida funktsiooniga
`jobs.get(child_name)`&#46; Võrdlusmaterjal kasutab loendit, mitte seda toetamata
hankimist&#46; Kui loendist puudub keskkond, kopeeri valitud töö lahendatud versiooniga
versioonitud **keskkonna** viide Studiost `REVIEWED_ENVIRONMENT_ID`.
Ära asenda seda oletatava versiooni ega `latest` sildiga&#46;

Võrdlusmaterjal otsib täpselt selle keskkonnaversiooni registrist või
praegusest tööruumist; korrektses vormingus, kuid olematu ID&#45;st ei piisa&#46;
See salvestab lahendatud keskkonna ID ja päritolu koos andmete,
ülem&#45;töö, alam&#45;töö ja mudeli ID&#45;dega faili `lineage.json`&#46; Säilita keskkonna
määratlus, loodud treeningkood ja mudeli sõltuvusfailid oma töö tõendmaterjalina&#46;
Käsitsi üle vaadatud keskkonnaviidet ei väideta olevat
automaatselt SDK põhjal tuletatud&#46;

Võrdlusmaterjal keeldub olemasolevat faili üle kirjutamast `lineage.json`&#46; Enne
järgmise käivituse alustamist vii koristamine lõpule ja kontrolli seda; seejärel säilita kinnitus tõendite kataloogis
selle käivituse ID all&#46; Ära eemalda lõpetamata kinnitust lihtsalt selle kontrolli vältimiseks;
just selle abil leiad ressursid pärast märkmikuseansi nurjumist&#46;

AutoML valib hallatava treeningkeskkonna; kohapeal fikseeritud SDK ei
fikseeri seda kaugkäituskeskkonda&#46; Ära asenda seda väljamõeldud „latest”&#45;tõmmisega&#46;
Range kordustreeningu korratavuse jaoks vaata üle eksporditud treeningkood ja
lahendatud keskkond enne eraldi käsutöö koostamist&#46;

## 4&#46; Valikuline hallatav HTTPS&#45;järeldusteenus ja koristamine

Võrdlusmaterjal seostab registreeritud MLflow `python_function` mudeli
[selgesõnalise hindamisadapteriga](../../../../5-Data-Science-In-Cloud/19-Azure/scoring/score.py) ja lahendatud treening
keskkonnaga&#46; Selle AutoML&#45;i näite puhul kasuta sobivat Microsofti kureeritud
keskkonda ja kontrolli, et see toetab eksporditud mudelit ning järelduste
serverit&#46; Ära mõtle välja tõmmise silti ega paigalda pakette ülevaatamata
konteinerikoostesse&#46;

See on dokumenteeritud kohandatud hindamise viis, mitte automaatne koodivaba keskkonna
loomine&#46; Adapter laadib kontrollitud mudeli ühe korra, loeb selle tunnuste nimed
mudeli signatuurist, valideerib päringuid ja tagastab arvulised klassisildid&#46;
See ei paigalda pakette&#46; Ainult treeningkeskkonna määramine ei
tõesta, et automaatselt loodud järelduskonteiner käivitub&#46;

Kontrolli [hallatava lõpp&#45;punkti kvoodireservatsiooni](https://learn.microsoft.com/azure/machine-learning/reference-managed-online-endpoints-vm-sku-list?view=azureml-api-2),
mitte ainult ühe virtuaalmasina tuumade arvu&#46; SKU&#45;de puhul, millele kehtib 20% instantsireserv,
vajab üks instants ülespoole ümardamise järel kvooti kahele&#46; Neljatuumaline DS3_v2
instants vajas valideerimisel seega kaheksa vaba perekonna tuuma, mitte kuut&#46; Vali
heaks kiidetud SKU, mis vastab nii käitusaja mälunõuetele kui ka tegelikule kvoodile;
ära jäta seda kontrolli vahele ega eelda, et väiksem instants alati töötab&#46;

Abifunktsioon kontrollib enne juurutamist allalaaditud artefaktide räsisid uuesti&#46; Kontrolli
mudeli signatuuri enne ettevalmistatud `input_data` JSON&#45;i saatmist&#46; Loodud
hindamisskripti `Inputs` ümbris on **teistsugune** leping&#46;

Kui teeninduskvoot on eraldi heaks kiidetud/ja eelarve olemas, määra `AZUREML_SERVING_SKU` ning
luba juurutamine&#46; Hallatav lõpp&#45;punkt kasutab Microsoft Entra autentimist
(`aad_token`), üht instantsi ja HTTPS&#45;i&#46; Kutsuv identiteet vajab ka
sobivat lõpp&#45;punkti hindamise õigust&#46; Ära keela TLS&#45;i kontrollimist ega
prindi kandjatokeneid&#46; Märkmik kontrollib HTTPS&#45;i hindamis&#45;URI&#45;d, kutsub välja
konkreetse juurutuse ja kontrollib iga sisendi kohta üht 0–/1 tulemust&#46; See ei luba kindlaid
silte&#46; Puuduvate veergudega päringud peavad valideerimisel läbi kukkuma; Azure võib
tagastada HTTP 400/või 422 otse, või HTTP 424 koos mudeli veast teavitava päisega, mis osutab koodile
400/422&#46; Autentimise tõrked ei ole edukad vigase sisendi testid&#46;
Kui juurutamine ebaõnnestub, proovib abifunktsioon enne koristamist diagnostikalogid kohapeal salvestada&#46;
Hoia need privaatsena&#46; Konteineri käivitustõrge vajab käitusaja
diagnostikat, mitte nõrgemat autentimist ega eeldust, et põhjuseks on kvoot&#46;

Kasuta eraldatud testandmete silte üks kord täpsuse ja klassipõhise saagise esitamiseks,
sealhulgas enamuse klassi baastaseme ja väikese testimahu arvestamiseks&#46; Korduvalt
sellele testikomplektile mudelit kohandades muudaksid selle järjekordseks valideerimiskogumiks&#46; Valikulised mudeli
selgitused nõuavad lisatööd ja selgitavad sobitatud mudelit, mitte põhjuslikkust&#46;

Käivita võrdlusmaterjali selgesõnaliselt kinnitatud koristus ka pärast tõrkeid&#46; See
kustutab ainult lõpp&#45;punkti ja treeninguklastri, millel on selle käivituse kordumatud nimed
ja omandisildid&#46; Lõpp&#45;punkti kustutamine eemaldab selle juurutused&#46; Kinnita kustutamine
ning kontrolli Studiost töötavaid töid, sõlmi ja eraldi loodud arvutus
instantside/olemasolu&#46; Andmevarad, üles laaditud plekid, registripildid ja logid võivad
alles jääda ja kulusid tekitada&#46; Vara arhiveerimine ei kustuta salvestatud
baite&#46; Kustuta terve ressursirühm ainult eraldi heaks kiidetud
spetsiaalse ressursi koristusprotsessi kaudu, mitte selle märkmikuga&#46;

Azure ML&#45;i [tööruumi pehme kustutamine](https://learn.microsoft.com/azure/machine-learning/concept-soft-delete?view=azureml-api-2)
võib säilitada metaandmeid ja hoida kustutatud tööruumi nime 14 päeva reserveerituna&#46; Ressursirühma eemaldamine
ei tähenda, et nime saab kohe uuesti kasutada&#46; Eraldi
volitatud ühekordselt kasutatava tööruumi puhul vaata üle püsiv kustutamine **enne** eemaldamist
selle ressursirühmast; ära kunagi puhasta olemasolevat/ühiskasutatavat tööruumi, et vältida nime
konflikti&#46;

## Kõik kokku

Nüüd on sul kahte selgelt eristatavat tüüpi tõendeid&#58; kohaliku skeemi/API&#45;kontrollid ja
alles pärast volitatud käivitamist saadud reaalajas teenusetulemused&#46; Pane need eraldi kirja&#46;
Hoia koos lähtefaili räsi, tuletatud osade räsid, täpse vara/keskkonna/tööde ID&#45;d,
mõõdik, mudeli signatuur, vastuse struktuur ja puhastamise kinnitus&#46;

11&#46; detsembril 2026 viidi isoleeritud klassikalise Azure ML&#45;i kontrollidega lõpule andmete registreerimine,
kõik kolm piiratud AutoML&#45;i katset, mudeli registreerimine ja viie
allalaaditud mudelifaili kontrollimine&#46; Selgesõnaline skoorimisadapter juurutati DS2_v2
lahendatud Microsofti kureeritud keskkonnaga eksemplaris ning tagastas 60
arvulist ennustust autentitud HTTPS&#45;i lõpp&#45;punkti kaudu&#46;

Testandmestiku täpsus oli **70%**, võrreldes **68.3%** enamusklassi
baastasemega&#46; Surmaklassi saagis oli vaid **36.8%**; mittesurmava klassi saagis oli
**85.4%**. Treeningu ristvalideerimise AUC **0.7738** on teistsugune mõõdik
teistel andmeridadel&#46; Need väikese kohordi tulemused ei ole kliiniline valideerimine&#46;

Esimene vigase päringu kontroll tõi esile SDK tõrke sõelumise vea, sest
adapter tagastas veateate stringina, mitte koodi ja
sõnumit sisaldava objektina&#46; Pärast parandust kontrolliti piiratud järeltestiga nii SDK
väljakutset kui ka otse autentitud HTTPS&#45;i&#46; Mõlemad tagastasid korrektse sisendi korral samad 60 ennustust&#46;
Puuduva veeru ja liiga suure täisarvuga päringud tagastasid kumbki
HTTP 424 koos mudeli olekuga 400 ja struktureeritud `InvalidRequest` vea&#46; Siin
näitab 424, et mudel lükkas sisendi tagasi; need on eeldatud tagasilükkamise
kontrollid, mitte edukad ennustused ega autentimisvead&#46;

Järeltestis kasutati uuesti kontrollitud mudelit ja täpselt sama eelehitatud keskkonda, ilma et
mudelit oleks uuesti treenitud; skoorimisallika räsi ühtis avaldatud adapteri omaga&#46; Lõpp&#45;punkt ja spetsiaalne tööruum eemaldati ning
ressursirühma puudumine kontrolliti sõltumatult&#46; Varasemad konteineri käivitamise ja teeninduskvoodi tõrked
on endiselt tegelikud ajaloolised tõrked, mitte eeldatud negatiivsed testid&#46;
Hiljem loodi eraldi täieliku brauseri läbikäigu käigus versioonitud treeningvara,

lõpetati piiratud Studio kaudu esitatud töö ja uuriti selle mõõdikuid,
segadusmaatriksit, viit MLflow faili ja käitusaja metaandmeid&#46; Võitnud
VotingEnsemble registreeriti Studio kaudu&#46; Selle ristvalideerimise AUC oli
0&#46;7644;
**0.7644**; ära aja seda käivitust segi eespool hinnatud SDK&#45;ga treenitud mudeliga&#46;
Vaata [18&#46; õppetunni läbikäiku](../18-Low-Code/README.md#putting-it-together)
kasutajaliidese seadistuse ja tõlgenduse kohta&#46;

Täiustatud lõpp&#45;punkti viisard tõi esile Entra autentimise ja kohandatud skoorimise,
kuid kureeritud keskkonna valijas ei olnud mudeli lahendatud versiooni&#46;
Versioonitud registrileht jäi siiski kättesaadavaks&#46; Heakskiidetud SDK varuvariant
juurutas täpselt selle keskkonna ja muutmata adapteri koos
Studio kaudu registreeritud mudeliga&#46; SDK väljakutse ja autentitud HTTPS tagastasid taas
60 kattuvat ennustust ning mõlemad vigase sisendi juhud tagastasid HTTP 424 koos
mudeli olekuga 400 ja `InvalidRequest`.

Selle Studio kaudu treenitud mudeli testandmestiku täpsus oli **71.67%** võrreldes
sama **68.33%** baastasemega&#46; Surmaklassi saagis oli **26.32%** ning mittesurmava klassi
saagis oli **92.68%**. Suurem täpsus ei tähendanud surmaklassi paremat äratundmist&#46; Need tulemused kuuluvad eraldi VotingEnsemble&#39;i käivitusele,
mitte varasemale SDK&#45;ga treenitud RandomForesti mudelile&#46; Kogutud klassisiltide põhjal testandmestiku AUC&#45;d
ei arvutatud&#46;
Studio algupärane

Test **vahekaart ilmus pärast juurutamise lõpetamist&#46; Sellel** kuvati kasutaja algatatud ühe reaga päringu tulemusena
Mudeli testimine nurjus&#58; võrgutõrge **kuigi sama päring õnnestus autentitud HTTPS&#45;i kaudu&#46; Brauseris**,
tehtavat järeldamist ei ole seega kontrollitud; teenuse edu ei kustuta kasutajaliidese
tõrget&#46; Ära vaheta käitusaja keskkonda vaikselt, lülita autentimist välja ega nõrgenda
brauseri kaitsemeetmeid&#46; Säilita iga käivituse piiratud puhastamise kinnitused; lõplik
pilvearve pole veel kontrollitud&#46;
Harjutamise aeg

## Tee

ülesanne [&#46; Azure&#39;i juurdepääsu puudumisel esita kohalikud](assignment.md)kontrollid ja üle vaadatud töö spetsifikatsioon ning märgi selgesõnaliselt, et reaalajas toimingud on blokeeritud&#46;
See on kasulik tõendusmaterjal, mitte väide juurutatud mudeli kohta&#46;
Võrdle oma klassifitseerimise ja hindamise selgitust Microsofti

algajatele mõeldud masinõppe klassifitseerimise õppetundidega
[See täiendav klassikalise masinõppe materjal ei asenda Azure ML&#45;i platvormi&#46;](https://github.com/microsoft/ML-For-Beginners/tree/main/4-Classification).
Kui soovid hiljem luua generatiivse tehisintellekti rakendusi, on Microsofti

Generatiivse tehisintellekti algajatele
[valikuline eraldiseisev õpitee&#46; Selle mudelid ja rakenduste töövood ei](https://github.com/microsoft/generative-ai-for-beginners)
asenda selle õppetunni klassikalist Azure ML SDK v2 katset&#46;
Lahenduse läbikäik

## Viite

märkmik [eraldab ettevalmistuse, treenimise,](solution/notebook.ipynb) valiku,
registreerimise, juurutamise ja puhastamise&#46; Loe enne iga etapi lubamist/selgitavat lahtrit&#46; Abifunktsiooni jagatakse juhendatud märkmikuga, nii et
nende päringute skeem ja turvalised tööseaded ei saa üksteisest lahkneda&#46;
Eeldatavad kohalikud tulemused on 239

treeningu&#45; ja 60/testirida, sihtmuutuja/järeltesti veergudeta/päringutes ning edukalt läbitud võrguühenduseta testid&#46; Reaalajas võidumudelid, mõõdikud ja ennustussildid
sõltuvad käivitusest; tõrgetest ja kvoodi puudumisest tuleb teada anda&#46;
Teadmiste kontroll

## Miks vähendab

1. välistamine ennustamise ajal andmeleket, kuid ei tõesta kliinilist kehtivust? `time` Millised kulud võivad alles jääda pärast seda, kui nullmiinimumiga treeningklaster jääb jõude?
2. Peatüki kokkuvõte

## Sidusid andmelepingud piiratud ja versioonitud AutoML&#45;i töövooga ning said teada,

kus kohaliku tõendusmaterjali piirid asuvad&#46; Järgmises, 20&#46; õppetunnis uurime, kuidas
hinnata tõendusmaterjali pärismaailma rakendustes&#46;
Loengu järelviktoriin

[Allikad ja versioonide ülevaade](https://ff-quizzes.netlify.app/en/ds/quiz/37)

## Üle vaadatud 11&#46; detsembril 2026&#58;

Azure ML&#45;i väljalaskeajalugu

- [ja](https://github.com/Azure/azure-sdk-for-python/blob/main/sdk/ml/azure-ai-ml/CHANGELOG.md) Azure Identity väljalaskeajalugu [&#58; ülal on praegused stabiilsed klienditeegi versioonipiirangud; avaldamata versioone ei saa paigaldamiseks kasutada&#46;](https://github.com/Azure/azure-sdk-for-python/blob/main/sdk/identity/azure-identity/CHANGELOG.md)PyYAML&#45;i väljalasked
- [&#58; kinnitatud parser loeb eksporditud mudeli metaandmeid kasutades](https://github.com/yaml/pyyaml/releases); profiil ei ole täielik transitiivsete sõltuvuste lukufail&#46; `safe_load`AutoML&#45;i seadistamine SDK v2 abil
- [&#58; MLTable, klassifitseerimine ja piirangud&#46;](https://learn.microsoft.com/azure/machine-learning/how-to-configure-auto-train?view=azureml-api-2)Ametlik tabelandmete AutoML&#45;i näide
- [&#58; alamülesanded ja loodud artefaktid; selle andmestik erineb meie omast&#46;](https://github.com/Azure/azureml-examples/tree/main/sdk/python/jobs/automl-standalone-jobs/automl-classification-task-bankmarketing)MLflow hallatava lõpp&#45;punkti juhend
- [&#58; registreeritud mudelid, koodivaba ja selgesõnaline kohandatud skoorimine ning](https://learn.microsoft.com/azure/machine-learning/how-to-deploy-mlflow-models-online-endpoints?view=azureml-api-2)Lõpp&#45;punkti autentimine `input_data`.
- [ja](https://learn.microsoft.com/azure/machine-learning/how-to-authenticate-online-endpoint?view=azureml-api-2) tööruumi õigused [SDK v1 toe teatis](https://learn.microsoft.com/azure/machine-learning/how-to-assign-roles?view=azureml-api-2).
- [&#58; tugi lõppes 30&#46; juunil 2026; see ei tähenda, et iga olemasolev v1 töö lõpetas töötamise&#46;](https://learn.microsoft.com/previous-versions/azure/machine-learning/how-to-deploy-azure-container-instance?view=azureml-api-1)&#46;

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->