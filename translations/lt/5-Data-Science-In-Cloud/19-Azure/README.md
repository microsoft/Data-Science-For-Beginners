# Duomenų mokslas debesijoje: Azure Machine Learning SDK v2

## Įvadas

18-oje pamokoje naudojote Azure Machine Learning Studio mokymo
eksperimentui aprašyti. Čia tą pačią klasikinę lentelinio klasifikavimo užduotį aprašysite
Python kalba. Platforma vis dar yra **Azure Machine Learning**, o ne kita DI
paslauga.

Pradėkite lokaliai: galite tikrinti duomenis ir kurti SDK objektus neprisijungę
ir nepatirdami išlaidų. Mokymas ir pasirenkamas diegimas yra atskiri, aiškiai
patvirtinami žingsniai. **Neprisijungus atliekami patikrinimai neįrodo, kad debesijos užduotis ar galinis punktas
veikia.**

[Testas prieš paskaitą](https://ff-quizzes.netlify.app/en/ds/quiz/36)

## Mokymosi tikslai

Susiesite gyvavimo ciklo duomenų fiksavimo, analizės ir priežiūros etapus su
versijuotais Azure ML ištekliais. Versija yra pavadinta momentinė kopija, leidžianti
nustatyti, kokios įvestys davė rezultatą.

Baigę galėsite paruošti duomenų nutekėjimo riziką įvertinantį skaidinį, aprašyti ribotos apimties AutoML
užduotį, atsekti duomenų/užduoties/aplinkos/ir modelio kilmę bei paaiškinti, kaip išbandyti ir
pašalinti pasirenkamą autentifikuotą valdomą galinį punktą.

## Pagrindinės sąvokos

Tikslinė reikšmė `DEATH_EVENT` reiškia **mirtį stebėjimo laikotarpiu tarp pacientų, sergančių širdies
nepakankamumu**. Tai nereiškia širdies smūgio ar širdies nepakankamumo pradžios. Šis
nedidelis istorinis duomenų rinkinys skirtas mokymuisi, o ne diagnostikai, skubiam rūšiavimui ar gydymui.
Skirtinga stebėjimo trukmė ir atrinkta populiacija riboja rezultatų pritaikomumą.

Neįtraukiame `time` (stebėjimo trukmės) į prognozuojamuosius kintamuosius, nes jos nežinoma
numatomu pradinės prognozės metu. Pašalinus šį kintamąjį, pratimas netampa
patvirtintu klinikiniu modeliu. Žr. [18-ą pamoką](../18-Low-Code/README.md) apie
požymių reikšmes, šaltinio nurodymą ir atitinkamus Studio parametrus.

```text
source CSV + checksum → fixed train/test split → versioned training data
                                            → AutoML parent/child jobs
                                            → resolved training environment
                                            → versioned MLflow model
                                            → optional HTTPS deployment
```

## 1. Paruoškite vietinę aplinką

Užrašinėms naudokite kurso Python aplinką. Įdiekite papildomą
[debesijos profilį](../../../../5-Data-Science-In-Cloud/19-Azure/requirements.txt) atskiroje izoliuotoje aplinkoje, o ne
aplinkoje, kurioje veikia gamybinė programa. Python 3.10–3.13 atitinka šiuos
kliento paketo reikalavimus; nuotoliniu būdu valdoma AutoML mokymo aplinka
yra kita aplinka.

Stabilios viešosios versijos, patikrintos **2026 m. gruodžio 11 d.** yra
`azure-ai-ml==1.35.2` ir `azure-identity==1.27.1`. „SDK v2“ nurodo API kartą;
paketo `1.x` versija **nepaverčia jo** SDK v1. Nebenaudojamas
`azureml.core`/`azureml-sdk` kelias nenaudojamas. Nekopijuokite jo `AutoMLConfig`,
`AciWebservice` arba `Model.deploy` pavyzdžių į šią užrašinę.

Vykdykite iš `5-Data-Science-In-Cloud/19-Azure`:

```console
python -m pip install -r requirements.txt
python -m unittest discover -s . -p test_cloud_workflow.py -v
```

Šie testai kuria ir serializuoja tikrus SDK objektus, kai tinklas užblokuotas.
Jie taip pat atmeta netinkamai suformuotas vertinimo įvestis. Jie neautentifikuoja, nepateikia
užduočių ir netikrina paslaugos teisių.

### Gaukite ir paruoškite duomenis

Atsisiųskite [UCI širdies nepakankamumo klinikinių įrašų ZIP archyvą](https://archive.ics.uci.edu/static/public/519/heart+failure+clinical+records.zip)
ir išskleiskite `heart_failure_clinical_records_dataset.csv` į `artifacts/source`.
Arba gaukite tuos pačius baitus iš [kurso Kaggle veidrodinės kopijos](https://www.kaggle.com/andrewmvd/heart-failure-clinical-data).
Nesiųskite asmens pacientų duomenų. Šaltinio baitai patikrinti pagal šią SHA-256 sumą:

```text
9c73cea7468ff5d517801ec050fe9993da5912fce4b56f296f8df3b38dd75912
```

Paruošimo [scenarijus](../../../../5-Data-Science-In-Cloud/19-Azure/cloud_workflow.py) tikrina šią kontrolinę sumą, 13 šaltinio
stulpelių, baigtines skaitines reikšmes, 299 eilutes ir tikslinės reikšmės skaičius (203 nuliai, 96 vienetai).
Kitoks atsisiųstas failas turi būti ištirtas, o ne tyliai priimtas kaip 1 versija.

```console
python cloud_workflow.py artifacts/source/heart_failure_clinical_records_dataset.csv --output artifacts
```

Jis įrašo 239 mokymo ir 60 atidėtųjų eilučių, po failą `MLTable` šalia kiekvieno CSV failo,
`request.json` ir `data-manifest.json`. MLTable aprašo, kaip skaityti lentelę.
Kiekviename faile aiškiai konvertuojama `DEATH_EVENT` į sveikąjį skaičių: CSV tekstas
nenurodo stulpelių tipų, o Studio klasifikavimui atmeta numanomas dešimtaines tikslines reikšmes.
Ši skaitymo instrukcija nekeičia CSV reikšmių.
SDK įkelia aplanką tik tada, kai aiškiai užregistruojate duomenis.

Duomenų skaidinys sudaromas naudojant pradinę reikšmę 42 kiekvienoje tikslinės reikšmės klasėje; testavimo imtyje yra 19 teigiamų atvejų.
Nenaudokite šio testavimo rinkinio modelio parinkimui. Paruoštuose CSV failuose yra 11 pradinių
prognozuojamųjų kintamųjų ir tikslinė reikšmė; nei viename nėra `time`.

### Atidarykite užrašines

Paleiskite [nuosekliai parengtą užrašinę](notebook.ipynb) iš šios pamokos katalogo. Ji pradedama
sintetinėmis įvestimis tik užklausos formatui išbandyti, o ne klinikiniams
įrodymams imituoti. Paleiskite [etaloninę užrašinę](solution/notebook.ipynb) iš `solution`;
joje aiškiai nurodomas pirminis pagalbinis failas ir artefaktai.

Visi etaloninės užrašinės debesijos jungikliai pagal numatytuosius nustatymus yra `False`. Palikite juos išjungtus, kol nebus įvykdyti
toliau nurodyti reikalavimai. Įjungę debesijos operacijas nenaudokite „Run all“.

## 2. Suteikite leidimą nedideliam mokymo vykdymui

Naudokite esamą, aiškiai patvirtintą Azure ML darbo sritį. Prieš prisijungdami suderinkite jos prenumeratą,
išteklių grupę, regioną, administratoriaus patvirtintas teises, procesoriaus kvotą ir
piniginį biudžetą. Užrašinė niekada nesukuria darbo srities ir
nepriskiria vaidmenų. Paprašykite administratoriaus suteikti tik reikiamas darbo srities duomenų/užduoties,
skaičiavimo ir (jei reikia,) galinio punkto operacijų teises, o ne visos prenumeratos savininko prieigą.

Gavę leidimą, autentifikuokitės savo kompiuteryje naudodami Azure CLI ir pasirinkite
patvirtintą prenumeratą. Etaloninėje užrašinėje naudojama `AzureCliCredential` kad būtų
naudojamas šis sąmoningai pasirinktas prisijungimo būdas, o ne bandomi kiti prisijungimo duomenys. Nustatykite
`AZURE_SUBSCRIPTION_ID`, `AZURE_RESOURCE_GROUP`, `AZUREML_WORKSPACE_NAME` ir
`AZUREML_TRAINING_SKU` vietiniame apvalkale. Šie identifikatoriai yra konfigūracijos,
o ne paslaptys; niekada nedėkite žetonų ar prisijungimo duomenų į užrašinę.

SKU pasirenkamas sąmoningai, patikrinus prieinamumą regione, atmintį,
kainą ir kvotą. Pavyzdžiui, procesoriaus dydis, toks kaip `Standard_DS3_v2` yra tik pavyzdys, o ne
pajėgumo ar fiksuotos kainos garantija.

| Parametras | Numatytoji kurso reikšmė | Kodėl |
| --- | --- | --- |
| Mokymo mazgai | Mažiausiai 0, daugiausiai 1 | Neaktyvūs mokymo skaičiavimo ištekliai sumažinami. |
| Neaktyvumo mažinimo laikas | 120 sekundžių | Neleidžiama nuolat veikti mažiausiam mazgų skaičiui. |
| Lygiagretus bandomųjų vykdymų skaičius | 1 | Ribojamas vienu metu vykdomų mokymų skaičius. |
| AutoML skirtasis laikas / bandomojo vykdymo skirtasis laikas | 20 / 5 minutės | Paieška apribojama; negarantuojama, kad bus rastas naudingas modelis. |
| Bandomieji vykdymai / patvirtinimo skaidiniai | 3 / 3 | Nedidelė paieška su kryžminiu patvirtinimu, naudojant tik mokymo duomenis. |
| Ansamblis / paaiškinamumo užduotys | Iš pradžių išjungta | Vengiama papildomo darbo, nepatenkančio į pagrindinį skirtąjį laiką. |
| Užrašinės skaičiavimo egzempliorius | Nereikalingas | Orkestruokite lokaliai, o ne nuomokitės kitą virtualiąją mašiną. |
| Internetinis diegimas | Išjungtas | Parengti išvedimo ištekliai gali kainuoti net ir neveikdami. |

Skirtojo laiko ribos nėra piniginė išlaidų riba: eilė,/išteklių parengimas, saugykla ir valymas gali
pailginti bendrą trukmę. Etaloninė užrašinė taip pat atšaukia neužbaigtą mokymo
užduotį po 30 minučių vietinio stebėjimo. Stebėkite išlaidas Cost Management ir
užduotį Studio; atjungus užrašinę **ne** atšaukiamas nuotolinis darbas.

## 3. Sukurkite užduotį, ją patikrinkite ir atsekite

Pagalbinė funkcija sukuria užduotį jos nesiųsdama į Azure. Pradėkite nuo nedidelio objekto:

```python
from cloud_workflow import build_training_job
job = build_training_job("approved-compute", "azureml:heart-failure-baseline-train:1", "ds19-example")
```

Etaloninė užrašinė užregistruoja paruoštą aplanką kaip aiškiai versijuotą MLTable,
tada šiai funkcijai perduoda gautą ištekliaus ID. Ji naudoja klasifikavimą,
`AUC_weighted` ir trijų dalių kryžminį patvirtinimą. AUC matuoja rikiavimą pagal
slenksčius; tai nėra kalibruota individuali tikimybė ar klinikinis patvirtinimas.
Taip pat patikrinkite klasių tikslumą, painiavos matricą ir populiacijos apribojimus.

Kai pagrindinė **Completed** užduotis baigta, Studio skiltyje **Models + child jobs** patikrinkite
pasirinktą bandomąjį vykdymą. Užrašykite tikslų antrinės užduoties pavadinimą ir baigtinę pirminio rodiklio reikšmę
nuo 0 iki 1. Nesirinkite modelio peržiūrėdami atidėtojo testavimo rinkinio rezultatus. Etaloninėje
užrašinėje sąmoningai prašoma peržiūrėti tą antrinę užduotį, o ne įtraukti
antrą vietinę AutoML/MLflow vykdymo aplinką.

Skiltyje **Outputs + logs**, patikrinkite, ar `outputs/mlflow-model` aplanke yra
`MLmodel`, modelio parašas ir jo `conda.yaml`. Užrašinė užregistruoja
tą aplanką, o ne spėjamą pickle failą, nurodydama aiškų modelio pavadinimą ir versiją.
Tuomet ji atsisiunčia užregistruotą modelį per modelio ištekliaus API ir patikrina
požymių parašą, priklausomybių failo vietą ir failų maišas,
neatlikdama modelio išpakavimo. Taip pat išvengiama `jobs.download()`, kuri viduje iškviečia
kai kuriems AutoML vykdymams nepalaikomą antrinės užduoties gavimo funkciją.
Patikrinama, ar pasirinkta užduotis yra užbaigta antrinė užduotis, pateikta tarp šios pagrindinės užduoties vykdymų.
Kai kurios AutoML antrinės užduotys pateikiamos SDK sąraše, bet jų negalima gauti naudojant
`jobs.get(child_name)`. Etaloninėje užrašinėje naudojamas sąrašas, o ne šis nepalaikomas
gavimo būdas. Jei sąraše aplinka nenurodyta, nukopijuokite pasirinktos užduoties išspręstą
versijuotą **Environment** nuorodą iš Studio į `REVIEWED_ENVIRONMENT_ID`.
Nenaudokite spėjamos versijos ar `latest` žymos.

Etaloninė užrašinė ieško būtent tos aplinkos versijos savo registre arba
dabartinėje darbo srityje; vien tinkamai suformuoto, bet neegzistuojančio ID nepakanka.
Ji įrašo išspręstą aplinkos ID ir jos kilmę kartu su duomenų,
pagrindinės užduoties, antrinės užduoties ir modelio ID į `lineage.json`. Išsaugokite aplinkos
apibrėžtį, sugeneruotą mokymo kodą ir modelio priklausomybių failus kaip vykdymo
įrodymus. Neteigiama, kad rankiniu būdu peržiūrėta aplinkos nuoroda buvo
automatiškai nustatyta iš SDK.

Etaloninė užrašinė atsisako perrašyti esamą `lineage.json`. Prieš pradėdami
kitą vykdymą, užbaikite ir patikrinkite išvalymą, tada išsaugokite valymo patvirtinimą vykdymo
ID aplanke su įrodymais. Niekada nepašalinkite neužbaigto patvirtinimo vien tam, kad apeitumėte
šį tikrinimą; pagal jį po nesėkmingo užrašinės seanso surasite išteklius.

AutoML pasirenka valdomą mokymo aplinką; lokaliai užfiksuota SDK versija
neužfiksuoja tos nuotolinės vykdymo aplinkos. Neperrašykite jos išgalvotu „latest“ atvaizdu.
Jei reikia griežto mokymo pakartojamumo, peržiūrėkite eksportuotą mokymo kodą ir
išspręstą aplinką prieš kurdami atskirą komandų užduotį.

## 4. Pasirenkamas valdomas HTTPS išvedimas ir išvalymas

Etaloninėje užrašinėje užregistruotas MLflow `python_function` modelis susiejamas su
[aiškiai nurodytu vertinimo adapteriu](../../../../5-Data-Science-In-Cloud/19-Azure/scoring/score.py) ir išspręsta mokymo
aplinka. Šiame AutoML pavyzdyje naudokite atitinkamą Microsoft kuruojamą
aplinką ir patikrinkite, ar ji palaiko eksportuotą modelį ir išvedimo
serverį. Nekurkite išgalvotos atvaizdo žymos ir nediekite paketų neperžiūrėtame
konteinerio komponavime.

Tai dokumentuotas pasirinktinio vertinimo būdas, o ne automatinis aplinkos
generavimas be kodo. Adapteris vieną kartą įkelia patikrintą modelį, gauna požymių pavadinimus
iš modelio parašo, tikrina užklausas ir grąžina skaitines klasių žymas.
Jis nediegia paketų. Vien mokymo aplinkos pateikimas
neįrodo, kad automatiškai sugeneruotas išvedimo konteineris bus paleistas.

Patikrinkite [valdomo galinio punkto kvotos rezervavimą](https://learn.microsoft.com/azure/machine-learning/reference-managed-online-endpoints-vm-sku-list?view=azureml-api-2),
o ne vienos virtualiosios mašinos branduolių skaičių. SKU, kuriems taikomas 20 % egzempliorių rezervas,
vienam egzemplioriui reikia kvotos dviem, suapvalinus aukštyn. Todėl keturių branduolių DS3_v2
egzemplioriui patvirtinimo metu reikėjo aštuonių laisvų tos šeimos branduolių, o ne šešių. Pasirinkite
patvirtintą SKU, atitinkantį ir vykdymo atminties poreikius, ir tikrąją kvotą;
neapeikite šio patikrinimo ir nemanykite, kad mažesnis egzempliorius visada veiks.

Prieš diegimą pagalbinė funkcija dar kartą patikrina atsisiųstų artefaktų maišas. Patikrinkite
modelio parašą prieš siųsdami paruoštą `input_data` JSON. Sugeneruoto
vertinimo scenarijaus `Inputs` apvalkalas yra **kitokia** sutartis.

Kai teikimo kvota yra patvirtinta atskirai,/biudžetas, nustatykite `AZUREML_SERVING_SKU` ir
įjunkite diegimą. Valdomas galinis punktas naudoja Microsoft Entra autentifikavimą,
(`aad_token`)vieną egzempliorių ir HTTPS. Iškviečiančiai tapatybei taip pat reikia
atitinkamos galinio punkto vertinimo teisės. Neišjunkite TLS patikros ir
nespausdinkite nešiklio žetonų. Užrašinė patikrina HTTPS vertinimo URI, iškviečia
konkretų diegimą ir patikrina, ar kiekvienai įvesčiai pateiktas vienas 0–/1 rezultatas. Ji negarantuoja
konkrečių žymų. Užklausos su trūkstamais stulpeliais turi būti atmestos tikrinant; Azure gali
tiesiogiai grąžinti HTTP 400/arba 422, arba HTTP 424 su modelio klaidą nurodančia antrašte
400/422. Autentifikavimo klaidos nėra sėkmingi netinkamų įvesčių testai.
Nepavykus diegti, pagalbinė funkcija bando prieš išvalymą lokaliai išsaugoti diagnostikos žurnalus.
Laikykite juos privačiai. Konteinerio paleisties gedimui reikia vykdymo aplinkos
diagnostikos, o ne silpnesnio autentifikavimo ar prielaidos, kad priežastis yra kvota.

Vieną kartą naudokite atidėtojo testavimo žymas, kad pateiktumėte tikslumą ir klasių atpažinimo išsamumą,
įskaitant daugumos klasės bazinį įvertį ir nedidelį testavimo imties dydį. Nuolat
derinant modelį pagal šį testavimo rinkinį, jis taptų dar vienu patvirtinimo rinkiniu. Pasirenkami modelio
paaiškinimai pareikalauja papildomo darbo ir paaiškina pritaikytą modelį, o ne priežastinį ryšį.

Net ir įvykus klaidai, atlikite etaloninėje užrašinėje aiškiai patvirtintą išvalymą. Jis
pašalina tik šio vykdymo unikalius pavadinimus ir nuosavybės žymas turintį galinį punktą bei mokymo klasterį.
Pašalinus galinį punktą, pašalinami ir jo diegimai. Patvirtinkite pašalinimą
ir Studio patikrinkite, ar neliko vykdomų užduočių, mazgų ar atskirai sukurtų skaičiavimo
egzempliorių. Modelio/duomenų ištekliai, įkelti objektai, registro atvaizdai ir žurnalai gali
likti ir kainuoti. Išteklių archyvavimas nereiškia, kad saugomi baitai ištrinami.
Visą išteklių grupę šalinkite tik vykdydami atskirai patvirtintą,
specialiai ištekliams skirtą išvalymo procesą, o ne naudodami šią užrašinę.

Azure ML [darbo srities švelnusis ištrynimas](https://learn.microsoft.com/azure/machine-learning/concept-soft-delete?view=azureml-api-2)
gali išsaugoti metaduomenis ir 14 dienų rezervuoti ištrintos darbo srities pavadinimą. Pašalinus
išteklių grupę, pavadinimas nebūtinai iškart taps prieinamas. Atskirai
patvirtintai, vienkartinei darbo sričiai peržiūrėkite galutinio ištrynimo veiksmus **prieš** pašalindami
jos išteklių grupę; niekada nevalykite esamos/bendrinamos darbo srities vien tam, kad apeitumėte pavadinimų
konfliktą.

## Viską sujungiant

Dabar turite dviejų skirtingų rūšių įrodymų: vietinės schemos/API patikras ir,
tik po autorizuoto vykdymo – veikiančios paslaugos rezultatus. Fiksuokite juos atskirai.
Kartu saugokite šaltinio maišą, išvestinių skaidinių maišas, tikslius išteklių/aplinkos/užduočių ID,
metriką, modelio parašą, atsakymo struktūrą ir išteklių išvalymo patvirtinimą.

2026 m. gruodžio 11 d. izoliuotos klasikinės Azure ML patikros baigėsi duomenų registravimu,
visais trimis ribotos apimties AutoML bandymais, modelio registravimu ir penkių
atsisiųstų modelio failų patikra. Aiškiai apibrėžtas vertinimo adapteris buvo įdiegtas DS2_v2
egzemplioriuje su parinkta Microsoft kuruojama aplinka ir grąžino 60
skaitinių prognozių per autentifikuotą HTTPS galinį punktą.

Tikslumas atidėtoje imtyje buvo **70%**, palyginti su **68.3%** daugumos klasės
atskaitos rezultatu. Mirties klasės atkūrimo rodiklis buvo tik **36.8%**; nemirties klasės atkūrimo rodiklis buvo
**85.4%**. Mokymo kryžminio patvirtinimo AUC, lygus **0.7738** yra kita metrika, apskaičiuota
kitoms eilutėms. Šie nedidelės imties rezultatai nėra klinikinis patvirtinimas.

Pirmoji netinkamos užklausos patikra atskleidė SDK klaidų analizavimo triktį, nes
adapteris grąžino klaidos eilutę, o ne objektą su kodu ir
pranešimu. Ištaisius šią problemą, ribotos apimties tiesioginė pakartotinė patikra patvirtino ir SDK
iškvietimą, ir tiesioginį autentifikuotą HTTPS ryšį. Abu būdai grąžino tas pačias 60
prognozių, kai įvestis buvo tinkama. Užklausos su trūkstamu stulpeliu ir per dideliu sveikuoju skaičiumi grąžino
HTTP 424, modelio būseną 400 ir struktūrizuotą `InvalidRequest` klaidą. Šiuo atveju
424 nurodo, kad modelis atmetė įvestį; tai numatytos atmetimo
patikros, o ne sėkmingos prognozės ar autentifikavimo klaidos.

Pakartotinei patikrai naudotas patikrintas modelis ir tiksli iš anksto paruošta aplinka, modelis
nebuvo mokomas iš naujo, o vertinimo šaltinio maiša sutapo su paskelbto adapterio maiša. Galinis
punktas ir specialiai jam skirta darbo sritis buvo pašalinti, o išteklių grupės nebuvimas
patikrintas nepriklausomai. Ankstesnės konteinerio paleidimo ir aptarnavimo kvotos klaidos
išlieka tikromis ankstesnėmis klaidomis, o ne numatytomis neigiamomis patikromis.

Vėliau atskirai atliktoje visoje naršyklėje vykdytoje apžvalgoje buvo sukurtas versijuotas mokymo
išteklius, baigta ribotos apimties per Studio pateikta užduotis ir peržiūrėtos jos metrikos,
klaidų matrica, penki MLflow failai ir vykdymo metaduomenys. Geriausiai veikęs
VotingEnsemble buvo užregistruotas per Studio. Jo kryžminio patvirtinimo AUC buvo
**0.7644**; Nepainiokite šio vykdymo su pirmiau įvertintu SDK išmokytu modeliu.
Žr. [18 pamokos apžvalgą](../18-Low-Code/README.md#putting-it-together)
apie naudotojo sąsajos konfigūraciją ir rezultatų interpretavimą.

Išplėstiniame galinio punkto vedlyje buvo siūlomas Entra autentifikavimas ir pasirinktinis vertinimas,
tačiau modelio parinktos versijos nebuvo kuruojamų aplinkų parinkiklyje.
Versijuoto registro puslapis liko pasiekiamas. Patvirtinta SDK atsarginė parinktis
įdiegė būtent tą aplinką ir nepakeistą adapterį kartu su
per Studio užregistruotu modeliu. SDK iškvietimas ir autentifikuotas HTTPS ryšys vėl grąžino
60 sutampančių prognozių, o abiem netinkamos įvesties atvejais grąžintas HTTP 424 su
modelio būsena 400 ir `InvalidRequest`.

Šio per Studio išmokyto modelio tikslumas atidėtoje imtyje buvo **71.67%** palyginti su
ta pačia **68.33%** atskaitos reikšme. Mirties klasės atkūrimo rodiklis buvo **26.32%** o nemirties klasės
atkūrimo rodiklis buvo **92.68%**. Didesnis tikslumas nereiškė, kad mirties klasė atpažįstama geriau.
Šie rezultatai gauti atskirai vykdant VotingEnsemble,
o ne ankstesnį SDK išmokytą RandomForest. AUC atidėtoje imtyje nebuvo apskaičiuotas pagal
surinktas klasių žymas.

Gimtoji Studio **Testavimo** skiltis atsirado baigus diegimą. Joje
naudotojo inicijuota vienos eilutės užklausa rodė **Nepavyko išbandyti modelio: tinklo klaida**,
nors ta pati užklausa sėkmingai veikė per autentifikuotą HTTPS ryšį. Taigi naršyklės
išvadų generavimas nepatvirtintas; paslaugos sėkmė nepanaikina naudotojo sąsajos
trikties. Tyliai nekeiskite vykdymo aplinkos, neišjunkite autentifikavimo ir nesusilpninkite
naršyklės apsaugos priemonių. Saugokite kiekvieno vykdymo apribotos apimties išteklių išvalymo patvirtinimus; galutinės
debesijos sąskaitos dar nepatikrintos.

## Praktika

Atlikite [užduotį](assignment.md). Jei neturite prieigos prie Azure, pateikite vietines
patikras ir peržiūrėtą užduoties specifikaciją, aiškiai nurodydami, kad tiesioginio vykdymo veiksmai užblokuoti.
Tai vertingi įrodymai, bet ne teiginys apie įdiegtą modelį.

Palyginkite savo paaiškinimą apie klasifikavimą ir vertinimą su Microsoft
[„ML for Beginners“ klasifikavimo pamokomis](https://github.com/microsoft/ML-For-Beginners/tree/main/4-Classification).
Ši papildoma medžiaga apie klasikinį mašininį mokymąsi nepakeičia Azure ML platformos.

Jei vėliau norėsite kurti generatyvinio DI programas, Microsoft
[„Generative AI for Beginners“](https://github.com/microsoft/generative-ai-for-beginners)
yra atskiras pasirenkamas mokymosi kelias. Jo modeliai ir programų darbo eigos
nepakeičia šioje pamokoje nagrinėjamo klasikinio Azure ML SDK v2 eksperimento.

## Sprendimo apžvalga

Šis [pavyzdinis bloknotas](solution/notebook.ipynb) atskiria paruošimą, mokymą,
parinkimą,/registravimą, diegimą ir išteklių išvalymą. Prieš įjungdami kiekvieną etapą perskaitykite paaiškinamąjį langelį.
Pagalbinė funkcija naudojama kartu su vedamuoju bloknotu, todėl
jų užklausų duomenų schema ir saugūs užduoties parametrai negali skirtis.

Tikėtini vietiniai rezultatai: 239/mokymo ir 60/testavimo eilučių, nėra tikslinio/tolesnių veiksmų stulpelių
užklausose ir sėkmingai atlikti autonominiai testai. Geriausi tiesioginiai modeliai, metrikos ir prognozių
žymos priklauso nuo vykdymo; apie klaidas ir nepasiekiamą kvotą būtina pranešti.

## Žinių patikra

1. Kodėl pašalinus `time` sumažėja informacijos nutekėjimo į prognozavimo laiką rizika, bet neįrodomas klinikinis tinkamumas?
2. Kokios išlaidos gali išlikti, kai neveikiančio mokymo klasterio minimali talpa tampa lygi nuliui?

## Skyriaus apibendrinimas

Susiejote duomenų sutartį su ribotos apimties versijuota AutoML darbo eiga ir sužinojote,
kur baigiasi vietinių patikrų įrodomoji vertė. Kitoje, 20-oje pamokoje, nagrinėsime, kaip kritiškai vertinti įrodymus
realaus pasaulio programose.

[Testas po paskaitos](https://ff-quizzes.netlify.app/en/ds/quiz/37)

## Šaltiniai ir versijų peržiūra

Peržiūrėta 2026 m. gruodžio 11 d.:

- [Azure ML leidimų istorija](https://github.com/Azure/azure-sdk-for-python/blob/main/sdk/ml/azure-ai-ml/CHANGELOG.md) ir [Azure Identity leidimų istorija](https://github.com/Azure/azure-sdk-for-python/blob/main/sdk/identity/azure-identity/CHANGELOG.md): aukščiau nurodyti dabartiniai stabilūs klientų bibliotekų versijų apribojimai; dar neišleistos versijos nėra skirtos diegti.
- [PyYAML leidimai](https://github.com/yaml/pyyaml/releases): nurodyta analizatoriaus versija nuskaito eksportuotus modelio metaduomenis su `safe_load`; profilis nėra visas pereinamųjų priklausomybių užrakinimo failas.
- [AutoML konfigūravimas naudojant SDK v2](https://learn.microsoft.com/azure/machine-learning/how-to-configure-auto-train?view=azureml-api-2): MLTable, klasifikavimas ir apribojimai.
- [Oficialus lentelinių duomenų AutoML pavyzdys](https://github.com/Azure/azureml-examples/tree/main/sdk/python/jobs/automl-standalone-jobs/automl-classification-task-bankmarketing): antrinės užduotys ir sugeneruoti artefaktai; jo duomenų rinkinys skiriasi nuo mūsų.
- [MLflow valdomo galinio punkto vadovas](https://learn.microsoft.com/azure/machine-learning/how-to-deploy-mlflow-models-online-endpoints?view=azureml-api-2): registruoti modeliai, kodavimo nereikalaujantis ir aiškiai apibrėžtas pasirinktinis vertinimas bei `input_data`.
- [Galinio punkto autentifikavimas](https://learn.microsoft.com/azure/machine-learning/how-to-authenticate-online-endpoint?view=azureml-api-2) ir [darbo srities teisės](https://learn.microsoft.com/azure/machine-learning/how-to-assign-roles?view=azureml-api-2).
- [SDK v1 palaikymo pranešimas](https://learn.microsoft.com/previous-versions/azure/machine-learning/how-to-deploy-azure-container-instance?view=azureml-api-1): palaikymas baigėsi 2026 m. birželio 30 d.; tai nereiškia, kad nustojo veikti kiekviena esama v1 užduotis.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->