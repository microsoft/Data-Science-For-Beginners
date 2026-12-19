# Duomenų mokslas debesijoje: mažo kodo/ir be kodo būdas

## Įvadas

Jau išbandėte duomenų rinkimą, analizę ir rezultatų pateikimą. Dabar pritaikykite tuos
pačius sprendimus naudodami **Azure Machine Learning Studio** ir sukonfigūruokite klasikinį
tabulinį AutoML eksperimentą. AutoML išbando algoritmus ir parametrus, tačiau jūs vis tiek
sprendžiate, ar duomenys, tikslinis kintamasis ir vertinimas yra tinkami.

Vietinį paruošimą galima atlikti neturint Azure paskyros. Mokymui ir
pasirenkamam diegimui naudojami mokami ištekliai, kuriems būtinas aiškus leidimas.
Duomenų kūrimas, ribotos trukmės mokymas, rezultatų peržiūra ir modelio registravimas
patikrinti visavertėje naršyklėje. Pasirenkamas pateikimas patikrintas naudojant SDK ir HTTPS,
tačiau naršyklės skydelyje „Test“ rodoma tinklo klaida. Diegimo ir
patvirtinimo įrašas toliau paaiškina šias ribas. Sąsajos užrašai gali skirtis; naudokitės
pateiktomis oficialių vadovų nuorodomis ir užfiksuokite skirtumus, užuot spėlioję atlikdami
mokamą operaciją.

[Testas prieš paskaitą](https://ff-quizzes.netlify.app/en/ds/quiz/34)

## Mokymosi tikslai

Apibūdinsite klasifikavimo problemą, peržiūrėsite versijuotą duomenų išteklių,
sukonfigūruosite nedidelę AutoML paiešką ir interpretuosite jos patvirtinimo rezultatus. Šie
įgūdžiai pritaikomi 19 pamokos Python SDK v2 darbo eigai toje pačioje platformoje.

Taip pat išmoksite atskirti mokymą nuo pasirenkamo išvadų gavimo ir tvarkyti
išteklių išvalymo įrašą. Sėkmingas veiksmas sąsajoje neįrodo, kad modelis yra
saugus ar naudingas numatytai populiacijai.

## Pagrindinės sąvokos

„ **Eksperimentas** “ apima susijusias mokymo užduotis. „ **Užduotis** “ yra konkretus paleidimas,
o jos **antrinės užduotys** yra bandymai, kuriais išbandomi skirtingi modeliai. „Duomenų **išteklius
“** įvardija duomenų rinkinį ir jo versiją, kad vėliau galėtumėte atsekti įvestis.

Mūsų pavyzdyje naudojamas istorinis „Heart Failure Clinical Records“ duomenų rinkinys.
`DEATH_EVENT` yra mirtis stebėjimo laikotarpiu tarp pacientų, kuriems jau buvo nustatytas širdies
nepakankamumas, o ne širdies priepuolis ir ne širdies nepakankamumo pradžia. Tai tik mokymosi
pratimas, o ne medicininių prognozių paslauga. Stebėjimo laikotarpiai skiriasi,
kohorta nedidelė, o dvejetainio klasifikavimo pratimas nepakeičia išgyvenamumo
analizės ar klinikinio patvirtinimo.

```text
Define prediction time → validate data → separate final test rows
→ configure AutoML → inspect validation results → record lineage
→ optionally test HTTPS inference → verify cleanup
```

## 1. Duomenų supratimas ir paruošimas

Pirmiausia nuspręskite, kokie duomenys būtų prieinami prognozės sudarymo metu. Šiam
pratimui naudojame pradinius matavimus ir neįtraukiame stebėjimo trukmės `time`.
Įtraukus matavimą, kuris paaiškėja tik vėliau, atsiranda **prognozės metu atsirandantis
duomenų nutekėjimas**: – dėl jo patvirtinimo rezultatai gali atrodyti geresni, nors tikros prognozės tai nepadeda.

Pradiniame CSV faile yra šie 13 stulpelių. Dvejetainius skaitinius stulpelius palikite kaip 0/1;
ir 1; tarp mokymo ir išvadų gavimo savavališkai nekeiskite jų į eilutes ar Būlio JSON reikšmes.
.

| Stulpelis | Reikšmė / vienetai |
| --- | --- |
| `age` | Amžius metais |
| `anaemia` | Raudonųjų kraujo kūnelių arba hemoglobino sumažėjimas, koduojama 0/1 |
| `creatinine_phosphokinase` | CPK fermento lygis, mcg/L pagal šaltinio aprašą |
| `diabetes` | Diabeto požymis, 0/1 |
| `ejection_fraction` | Kraujo dalis procentais, išstumiama iš širdies per kiekvieną susitraukimą |
| `high_blood_pressure` | Hipertenzijos požymis, 0/1 |
| `platelets` | Trombocitai, tūkstančiai trombocitų/mL pagal šaltinio aprašą |
| `serum_creatinine` | Kreatinino kiekis serume, mg/dL |
| `serum_sodium` | Natrio kiekis serume, mEq/L |
| `sex` | Šaltinio dvejetainis lyties kodavimas; neinterpretuokite jo kaip išsamaus lyties apibrėžimo |
| `smoking` | Rūkymo požymis, 0/1 |
| `time` | Stebėjimo laikotarpis dienomis; neįtraukite į pradinius prognozės požymius |
| `DEATH_EVENT` | Mirtis stebėjimo laikotarpiu, 0/arba 1; tikslinis kintamasis, niekada ne įvesties požymis |

Naudokite [UCI duomenų rinkinį](https://archive.ics.uci.edu/dataset/519/heart+failure+clinical+records)
([atsisiųstą ZIP failą](https://archive.ics.uci.edu/static/public/519/heart+failure+clinical+records.zip)).
„ [Kaggle“ veidrodis](https://www.kaggle.com/andrewmvd/heart-failure-clinical-data)
yra alternatyvus šaltinis tik tuo atveju, jei CSV failo kontrolinė suma sutampa su toliau pateikta.
Nurodykite [CC BY 4.0 priskyrimą](https://creativecommons.org/licenses/by/4.0/)
ir cituokite šaltinį: Chicco ir Jurman (2020), *„Mašininis mokymasis gali prognozuoti
širdies nepakankamumu sergančių pacientų išgyvenamumą, remiantis vien kreatinino kiekiu serume ir išstūmimo
frakcija“*. Pradinė klinikinė kohorta aprašyta susieto
duomenų rinkinio dokumentacijoje. Straipsnio pavadinimas nėra klinikinis patvirtinimas.

Patikrintame šaltinyje yra **299 eilutės: 203 tikslinio kintamojo nuliai ir 96 vienetai**. Jo CSV failo
SHA-256 kontrolinė suma:

```text
9c73cea7468ff5d517801ec050fe9993da5912fce4b56f296f8df3b38dd75912
```

Norėdami gauti tikslų 239 eilučių mokymo [paruošimo vietoje nurodymus iš 19 pamokos](../19-Azure/README.md#acquire-and-prepare-the-data)
ir 60 eilučių testavimo skaidinį, vadovaukitės jais. Paleisti šį nedidelį vietinį/pagalbinį scenarijų yra pasirenkamas paruošimas šiai mažo kodo pamokai, o ne Azure SDK mokymas.
.
Dėstytojas gali pateikti paruoštus aplankus ir aprašą mokiniams,
kurie renkasi vien sąsaja grįstą darbo eigą. Nekeiskite duomenų rinkinio
nepatikrintu kitu duomenų rinkiniu.

Įkelkite tik `artifacts/train` aplanką. Jame yra `records.csv`, 11
pradinių prognozės požymių ir `DEATH_EVENT`, taip pat `MLTable` failas. `MLTable` yra nedidelis
tekstinis failas su skaitymo instrukcijomis: jame nurodomas CSV failas ir skirtukas,
koduotė, antraštės bei sveikasis tipas, taikomas `DEATH_EVENT`. CSV tekstas neturi
stulpelių tipų. Aiškiai nekonvertavus į sveikąjį tipą, Studio gali nustatyti dešimtaines
etiketes ir atmesti jas klasifikavimui, net jei visos reikšmės yra 0 arba 1.
Studio **„Lentelės“ (mltable)** darbo eigai reikalingas šis failas kartu su duomenimis;
vien CSV failo įkelti nepakanka.

Patikrinkite, ar šiame aplanke yra tik tie du failai ir ar `time` pašalintas iš CSV failo. Palikite
ir `artifacts/test/records.csv` vietoje `request.json` galutiniam vertinimui. Testavimo rinkinyje yra 19 teigiamų atvejų. Neįkelkite viso
aplanko artifacts, nes jame susimaišytų mokymo ir testavimo eilutės.
.

## 2. Nedidelio Studio eksperimento konfigūravimas

Prieš atidarydami Studio, susitarkite dėl esamos darbo srities, prenumeratos/išteklių
grupės, regiono, administratoriaus patvirtintų teisių, procesoriaus kvotos, piniginio biudžeto
ir už išvalymą atsakingo asmens. Nekurkite darbo srities ir neprašykite plačios savininko rolės
vien tam, kad apeitumėte teisių klaidą. Prenumeratos pasiūlymas ar kreditai
negarantuoja, kad šis eksperimentas bus nemokamas.

Prisijunkite prie [Azure Machine Learning Studio](https://ml.azure.com) tik gavę
patvirtinimą. „ [Oficialioje mokymo be kodo instrukcijoje](https://learn.microsoft.com/azure/machine-learning/tutorial-first-experiment-automated-ml?view=azureml-api-2)
aprašyti užduoties kūrimo langai, tačiau naudojamas **kitas duomenų rinkinys**. . Kai kuriuose
to puslapio diegimo pavyzdžiuose vis dar aprašomas ACI/be autentifikavimo
pateikimas; **čia tų parametrų nenaudokite**. . Mūsų pasirenkamas diegimas vadovaujasi
dabartinėmis valdomo MLflow galinio punkto instrukcijomis.

Interaktyviai prisijunkite naudodami visavertę naršyklę ir joje atlikite visus „Windows Hello“,
saugos rakto ar kelių veiksnių autentifikavimo veiksmus. Patikrinkite **profilį** ir **perjunkite
katalogą** taip, kad naršyklėje būtų naudojama patvirtinta paskyra, katalogas ir prenumerata.
Azure CLI autentifikavimas yra atskiras: veikianti CLI sesija nepatvirtina,
kurią paskyrą naudoja Studio.

1. Pasirinkite patvirtintą darbo sritį. Eikite į **Kūrimas → Automatinis ML → Nauja
   Automatinio ML užduotis**. Patikrintame vedlyje parametrai suskirstyti į **Mokymo
   metodą**, **Pagrindinius parametrus**, **Užduoties tipą ir duomenis**, **Užduoties parametrus**,
   **Skaičiavimą** ir **Peržiūrą**. Jei prašoma pasirinkti metodą, rinkitės automatinį mokymą.
2. Skiltyje **Pagrindiniai parametrai**, pavadinkite eksperimentą, pavyzdžiui, `heart-failure-education`
   ir nurodykite unikalų užduoties pavadinimą, kurį užsirašysite.
3. Skiltyje **Užduoties tipas ir duomenys**, pasirinkite **Klasifikavimas**. Jei kuriate naują išteklių,
   pasirinkite **Kurti** ir pavadinkite jį `heart-failure-baseline-studio`. Jei šis pavadinimas
   jau naudojamas, palikite užduoties vedlį atidarytą ir kitame naršyklės skirtuke atverkite darbo srities **Duomenų**
   sąrašą. Pasirinkite esamą išteklių ir spustelėkite
   **Nauja versija** užuot kūrę pasikartojančiu pavadinimu. Abiem atvejais palikite
   **Lentelė (mltable)** kaip tipą, tada pasirinkite **Iš vietinių failų**.
4. Pasirinkite patvirtintą duomenų saugyklą, tada **Įkelti aplanką** ir pasirinkite tik
   `artifacts/train`. Jo `MLTable` turi nurodyti `./records.csv` su kablelio
   skirtuku, UTF-8 koduote, pirmosios eilutės antraštėmis ir sveikojo skaičiaus konvertavimu, skirtu
   `DEATH_EVENT`; šiuos parametrus nustato paruošimo pagalbinė priemonė. Patvirtinkite, kad abu
   failai įkelti, o parinktis
   **Perrašyti, jei jau yra** išjungta. Ši darbo eiga naudoja `MLTable`
   skaitymo instrukcijas, o ne atskirą CSV formato langą.
5. Peržiūrėkite ir sukurkite išteklių. Naujas išteklius pradedamas nuo 1 versijos `1`; pataisius
   sukuriama nauja versija. Užsirašykite jo tipą, ID ir versiją. Grįžkite į užduoties
   vedlį, **atnaujinkite** duomenų sąrašą ir iš naujo aiškiai pasirinkite išteklių:
   vien atnaujinus sąrašą ankstesnis pasirinkimas gali likti. Neperrašykite failų,
   kuriais grindžiama ankstesnė versija. Atskiras pavadinimas padeda nesupainioti jo su 19 pamokos
   `heart-failure-baseline-train:1` MLTable. Patikrinkite, ar šaltinio faile yra 239 eilučių
   ir 12 skaitinių stulpelių, abi tikslinio kintamojo klasės ir nėra `time`, taip pat peržiūrėkite
   stulpelius, kuriuos Studio nuskaitys prieš mokymą.
6. Pasirinkite `DEATH_EVENT` kaip tikslinį kintamąjį ir patikrinkite, ar Studio nurodo sveikojo skaičiaus
   tipą, o ne **dešimtainį**. Pasirinkite **AUCWeighted** kaip pagrindinę metriką
   (SDK rašyba: `AUC_weighted`). Pasirinkite **kryžminį patvirtinimą su k dalimis** ir nustatykite
   **kryžminio patvirtinimo kartojimų skaičių** į **3**. Pakeitus duomenų pasirinkimą, šis laukas gali
   būti nustatytas iš naujo, todėl prieš pateikdami užduotį patikrinkite jį dar kartą. Palikite **Testavimo duomenis** kaip
   **Nėra**; ; nenaudokite atidėto testavimo failo modelio pasirinkimui.
7. Atverkite **Peržiūrėti papildomus konfigūracijos parametrus**. Išvalyti **Paaiškinti geriausią
   modelį** ir **Įjungti ansamblio kaupimą**. Išjunkite **Naudoti visus palaikomus
   modelius**, ir pasirinkite **LogisticRegression** ir **RandomForest** skiltyje
   **Leidžiami modeliai**. Palikite pasirenkamą lauką **Teigiamos klasės žyma** tuščią, kad būtų
   parenkama automatiškai. Tai modelio, o ne prisijungimo parametras: uždarykite
   slaptažodžių tvarkyklės pasiūlymus ir pašalinkite automatiškai užpildytą paskyros informaciją.
   Išsaugokite šiuos parametrus. Jei sąsajoje
   vietoj jų siūlomas draudžiamų modelių sąrašas, užsirašykite lygiavertį sąrašą.
8. Išskleiskite **Ribos**. Nustatykite **maksimalų bandymų skaičių** į **3**, **maksimalų vienu metu vykdomų bandymų skaičių**
   į **1**, **maksimalų mazgų skaičių** į **1**, **eksperimento skirtąjį laiką (minutėmis)** į **20**
   ir **iteracijos skirtąjį laiką (minutėmis)** į **15**. Patikrintoje Studio sąsajoje
   atmetamas trumpesnis nei 15 minučių iteracijos skirtasis laikas; nekopijuokite SDK pavyzdyje nurodytos
   penkių minučių ribos į šį lauką. Prieš tęsdami patikrinkite, ar nėra įterptųjų patvirtinimo
   pranešimų.
9. Pasirinkite patvirtintą procesoriaus **skaičiavimo klasterį**, su mažiausiai **0**, ir daugiausiai **1** mazgu,
   ir nustatykite **120 sekundžių** neveikimo laiką iki automatinio sumažinimo. Nenaudokite nuolat veikiančios
   skaičiavimo instancijos ar nepatikrintų numatytųjų serverless parametrų. Pasirinkite tikrąjį SKU
   tik patikrinę atmintį, kainą, regiono pajėgumą ir kvotą.
10. Prieš pasirinkdami **Pateikti mokymo užduotį**. peržiūrėkite visus parametrus. Jei dabartinėje sąsajoje nepavyksta
    nustatyti ribų, prieš pateikdami užduotį sustokite ir naudokite aiškią SDK v2
    konfigūraciją iš 19 pamokos, užuot sutikę su neribotais numatytaisiais parametrais.

Patikrintoje Studio sąsajoje yra kaupimo jungiklis, bet nėra atskiro balsavimo
jungiklio. Abu metodai sujungia išmokytus modelius; vien išjungus kaupimą neįrodoma,
kad balsavimas išjungtas. Balsavimo ansamblio užduotis gali pareikalauti papildomų veiksmų po
paieškos bandymų. 19 pamokos SDK profilyje aiškiai išjungiami abu metodai ir
naudojamas penkių minučių bandymų skirtasis laikas. Pasirinkite profilį, atitinkantį patvirtintą
biudžetą, o ne laikykite šias dvi konfigūracijas vienodomis.

Stebėkite užduotį ir išlaidas. Jei praėjus 30 minučių ji dar nebaigta, atšaukite
vykdymą Studio, patikrinkite, ar jis atšauktas, tada išvalykite išteklius. Paieškos skirtieji laikai nėra
griežta išlaidų riba: išteklių parengimas, paaiškinimai ir kitos operacijos gali pareikalauti papildomo laiko
ir išlaidų. Dėl nedidelio biudžeto modelis gali būti sėkmingai nesukurtas.

## 3. Vertinkite rezultatą, ne vien lyderių lentelę

Kai pagrindinės užduoties būsena tampa **Užbaigta**, atverkite **Modeliai ir antrinės užduotys** ir peržiūrėkite
pasirinkto bandymo **metrikas**. Užsirašykite pagrindinės ir antrinės užduočių ID, mokymo
duomenų versiją, nustatytą aplinkos versiją, metriką ir patvirtinimo metodą.
Peržiūrėkite painiavos matricą ir kiekvienos klasės atkūrimą, taip pat AUC.

„Geriausias“ reiškia geriausią iš bandytų variantų pagal šią metriką, o ne geriausią įmanomą,
nešališką ar kliniškai pagrįstą. Požymių paaiškinimai apibūdina pritaikyto modelio
elgseną, o ne priežastinius ryšius. Paaiškinimų generavimas yra pasirenkama,
atskirai biudžetuojama užduotis.

Pasirinktos antrinės užduoties skiltyje **Išvestys ir žurnalai**, raskite MLflow modelio aplanką,
kuriame yra `MLmodel`, jo parašas, `conda.yaml`, `python_env.yaml`,
`requirements.txt` ir išsaugotas modelis. Peržiūrėkite vykdymo aplinkos metaduomenis bei
požymių pavadinimus; mokymo vykdymo aplinka skiriasi nuo vietinės Python
aplinkos.

Atverkite antrinės užduoties įrankių juostos meniu **Daugiau komandų → Registruoti modelį**. Pasirinkite įvardytą
išvestį, kurioje yra tas aplankas, patvirtinkite **MLflow** tipą ir įveskite modelio
pavadinimą bei versiją. Prieš pasirinkdami **Registruoti**. peržiūrėkite. Atverkite sėkmės nuorodą ir patikrinkite
modelio tipą, versiją bei **Sukurta pagal užduotį** nuorodą, kad jie atitiktų pasirinktą antrinę užduotį.
Jei artefaktų trūksta, išnagrinėkite užduotį, o ne pasirinkite kitą
atsitiktinį pickle. Palyginkite su
[oficialiu registracijos vadovu](https://learn.microsoft.com/azure/machine-learning/how-to-deploy-mlflow-models-online-endpoints?view=azureml-api-2).

## 4. Pasirinktinis HTTPS diegimas ir išvalymas

Mokymo pamoką galite užbaigti nepalikdami veikti žiniatinklio paslaugos.
Diegimas yra pasirinktinis ir jam taikomos atskiros kvotos/teisės/bei biudžeto apribojimai.
Už valdomus internetinius egzempliorius gali būti skaičiuojamas mokestis net ir negavus užklausų.

Norėdami išbandyti išvadas, naudokite **Endpoints → Real-time endpoints → Create** ir pasirinkite
užregistruotą MLflow modelį. Rinkitės **More options** o ne iš karto
pateikite greitojo diegimo skydelį: pagal numatytuosius nustatymus buvo pažymėti trys egzemplioriai.
Skiltyje **Endpoint**, pasirinkite unikalų pavadinimą, **Managed** compute ir **Microsoft Entra
žetonais pagrįstą (Azure AD)** autentifikavimą (`aad_token`). Patikrinkite, ar prisijungusio vartotojo
tapatybė turi vertinimo leidimą. Prieš pateikdami užklausą peržiūrėkite diegimo ir skaičiavimo parametrus,
įskaitant tiksliai vieną patvirtintą aptarnavimo egzempliorių.

MLflow diegimas be kodo gali pagal modelį sukurti vertinimo aplinką.
Prieš leisdami kompiliuoti, peržiūrėkite jos priklausomybes ir organizacijos patvirtintus paketų šaltinius.
19 pamokoje pateikiama išspręstų priklausomybių „Microsoft“ prižiūrima
aplinka su aiškiai nurodytu vertinimo adapteriu ir patikrinami atsisiųsto modelio
artefaktai.

Išplėstinio vedlio veiksme **Code + environment** yra **Customize environment
and scoring script** perjungiklis. Jei pasirenkate šį aiškų būdą, pasirinkite
[19 pamokos vertinimo adapterį](../../../../5-Data-Science-In-Cloud/19-Azure/scoring/score.py) ir tikslų modelio įrašui nurodytos prižiūrimos
aplinkos versiją. Nepakeiskite jos rinkiklyje siūloma
naujausia versija. Patikrintoje sąsajoje buvo pateikta `ai-ml-automl:65` bet
filtruojant pagal modeliui nustatytą versiją `41` rezultatų nebuvo. Liko pasiekiami versijuoto registro puslapis ir SDK nuoroda. Jei vedlyje nėra reikiamos
versijos arba autentifikavimo parametrų, prieš tęsdami
sustokite
**Deploy** ir, gavę patvirtinimą, naudokite aiškią 19 pamokos SDK konfigūraciją;
neišjunkite autentifikavimo ir nekurkite neperžiūrėtos pakaitinės aplinkos.

Užrašykite, ar diegimas sukurtas naudojant Studio, ar SDK. Tada patikrinkite
faktinę aptarnavimo aplinką ir modelio parašą, palygindami su 11 požymių
užklausa. Palaukite, kol diegimo būsena taps **Succeeded**; patikrintoje sąsajoje
nebuvo rodoma **Test** kol diegimas dar buvo kuriamas. Atidarykite **Test**,
aiškiai pasirinkite norimą diegimą ir įklijuokite paruoštą `request.json`.
Šis trumpesnis pavyzdys rodo tą pačią struktūrą su viena eilute:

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

Aukščiau pateikta eilutė yra sintetinė ir skirta tik struktūrai parodyti. Niekada neįtraukite tikslinės reikšmės
ar tolesnio stebėjimo trukmės į užklausą. Šis `input_data` formatas atitinka MLflow
aptarnavimą be kodo ir 19 pamokos adapterį; kitiems pasirinktiniams scenarijams gali reikėti
kitokio formato. Patikrinkite, ar
galinio punkto URI prasideda **HTTPS**, įjunkite TLS patikrinimą ir niekada
neįklijuokite prisijungimo duomenų į išsaugotą bloknotą.

Pasirinkite **Test** ir patikrinkite tikrąjį atsaką. Jei skydelyje rodoma
**Network Error**, nelaikykite šio pranešimo prognoze ir nekeiskite
autentifikavimo, TLS ar naršyklės apsaugos nustatymų, kad jis dingtų. Užregistruokite
naršyklės klaidą atskirai nuo bet kokių patvirtintų SDK/HTTPS patikrinimų. Atliekant
patvirtinimą, vienos eilutės užklausa iš rezervuoto bandymo rinkinio sėkmingai įvykdyta per
autentifikuotą HTTPS, tačiau ta pati užklausa Studio rodė
**Failed to test model: Network Error**.

Tikėkitės po vieną klasės žymą kiekvienai eilutei, o ne garantuotos `[true, false]` sekos. Nulis
reiškia, kad pritaikytas modelis pasirinko klasę „stebėjimo laikotarpiu neužregistruota mirtis“;
tai nepatvirtina, kad žmogus yra saugus arba nepatirs širdies smūgio. Vieną kartą panaudokite
faktines atidėto testavimo rinkinio žymas, kad pateiktumėte tikslumą, jautrį ir daugumos klasės
bazinį rodiklį. Aprašykite neapibrėžtumą, o ne derinkite modelį pagal galutinį testavimo rinkinį.

Po bandymo arba nepavykus diegti, panaikinkite **tik šios užduoties**
galinį punktą ir diegimus. Atšaukite neužbaigtas užduotis, panaikinkite skirtąjį mokymo
klasterį ir sustabdykite/panaikinkite atskirai sukurtus skaičiavimo egzempliorius. Patikrinkite, ar šių
pavadinimų nebėra ir neveikia jokie mazgai. Užregistruokite išvalymo patvirtinimą. Įkelti
duomenys, modelio ištekliai, saugykla, registro atvaizdai ir žurnalai gali ir toliau būti apmokestinami;
išteklių archyvavimas nereiškia, kad panaikinami jų duomenys. Visą išteklių grupę galima panaikinti tik
atskirai patvirtinus, kad visi ištekliai priklauso šiai užduočiai.
Dėl „Azure ML“ švelniojo panaikinimo saugojimo laikotarpio pašalintos darbo srities pavadinimas gali likti rezervuotas;
naujai vienkartinei užduočiai naudokite naują pavadinimą, o ne atkurkite arba nevalykite
darbo srities, kurios nuosavybės teisės nepatikrinote.

## Viską sujungiant

Studio ir SDK v2 leidžia atlikti tuos pačius ML sprendimus, net jei jų duomenų išteklių
vedliai skiriasi. Kartu saugokite pradinę duomenų maišą, paruošto skaidymo manifestą, tikslius
išteklių ID/versijas, užduoties/aplinką/modelių ID, vertinimą ir išvalymo informaciją.

2026 m. gruodžio 11 d. per visą naršyklę atliktą apžvalgą buvo įkelti paruošti mokymo
duomenys, sukurta pataisyta sveikojo skaičiaus tikslinės reikšmės ištekliaus versija ir pateikta viena apribota
Studio užduotis. Ji baigta maždaug per 12 minučių. Lyderių lentelėje buvo du
RandomForest bandymai ir vienas laimėjęs VotingEnsemble su kryžminiu patvirtinimu, kurio
svertinis AUC buvo **0.7644**. . Prieš registruojant laimėtoją per Studio, buvo peržiūrėta jo metrika, MLflow failai ir vykdymo metaduomenys.
Tada jis buvo užregistruotas per Studio.

Neapdorota klaidų matrica apėmė tris validavimo dalis. Eilutėse pateiktos tikrosios
žymos, o stulpeliuose – prognozuotos žymos:

| Tikroji klasė | Prognozuota 0 | Prognozuota 1 |
| --- | --- | --- |
| 0 | 143 | 19 |
| 1 | 39 | 38 |

1 klasei **jautris** yra tikrųjų teigiamų atvejų, kurie buvo rasti, dalis:
`38 / (39 + 38)`arba **49.35%**. . Tai naudingas įspėjimas, kodėl nederėtų vertinti
modelio vien pagal AUC. Šie skaičiai apibūdina mokymo kryžminio patvirtinimo eilutes,
o ne 60 eilučių atidėto testavimo rinkinį. Iš bendrų skaičių apskaičiuoti santykiai taip pat gali
skirtis nuo Studio pateikiamų kiekvienos dalies metrikų vidurkių.

Galinio punkto vedlys buvo patikrintas atskirai: buvo galima naudoti Entra autentifikavimą ir pasirinktinį
vertinimo scenarijų, tačiau tiksli prižiūrima vykdymo aplinka nebuvo nurodyta.
Patvirtinus SDK atsarginį variantą, Studio užregistruotas modelis buvo įdiegtas su kurso
adapteriu ir tikslia vykdymo aplinka. Tiek SDK iškvietimas, tiek autentifikuotas HTTPS grąžino
tas pačias 60 atidėto testavimo rinkinio prognozių. Užklausos su trūkstamais stulpeliais ir per dideliais sveikaisiais skaičiais
buvo atmestos su HTTP 424 ir modelio būsena 400; jos nebuvo laikomos prognozėmis.

Šiame nepaliestame atidėto testavimo rinkinyje tikslumas buvo **71.67%**, , palyginti su **68.33%**
daugumos klasės baziniu rodikliu. Mirties klasės jautris buvo **26.32%** (5 iš 19 atvejų);
ne mirties klasės jautris buvo **92.68%** (38 iš 41). Tai yra skirtingos eilutės ir
metrikos nei pirmiau pateikti kryžminio patvirtinimo rezultatai. Buvo surinktos tik klasių žymos,
todėl atidėto testavimo rinkinio AUC nebuvo apskaičiuotas.

Įdiegus modelį buvo patikrintas savasis skirtukas Test. Naudotojo inicijuota užklausa
parodė **Failed to test model: Network Error**, todėl išvados per naršyklę lieka
nepatvirtintos, nepaisant sėkmingų paslaugos patikrinimų. Tai nėra teiginys, kad
diegta tik per naudotojo sąsają arba kad naudotojo sąsajos bandymas sėkmingas nuo pradžios iki pabaigos. Skirtingo
SDK apmokyto modelio rezultatus žr. 19 pamokoje. Vis tiek turite patikrinti savo kvotą, teises, aplinkos
suderinamumą, diegimą, išlaidas ir išvalymą; ankstesnis patikrinimas nėra garantija ar klinikinis patvirtinimas.
ankstesnis patikrinimas nėra garantija ar klinikinis patvirtinimas.

## Praktikos laikas

Atlikite [užduotį](assignment.md). Jei debesijos pasiekti negalite, pateikite
duomenų sutartį ir komentuotą konfigūracijos planą, aiškiai pažymėdami neveiksnius tiesioginius veiksmus;
nekurkite išgalvotų ekrano kopijų ar metrikų.

Daugiau informacijos apie klasikinį ML rasite „Microsoft“
[pradedantiesiems skirtame klasifikavimo kurse „ML for Beginners“](https://github.com/microsoft/ML-For-Beginners/tree/main/4-Classification).
. Jis papildo vertinimo sąvokas, nekeisdamas šios pamokos platformos.

Jei norite atskiros pasirenkamos temos, peržiūrėkite „Microsoft“ kursą
[„Generative AI for Beginners“](https://github.com/microsoft/generative-ai-for-beginners).
. Jo generatyvinio DI taikomųjų programų pamokos nepakeičia šio klasikinio Azure ML
Studio eksperimento ir nepapildo užduoties reikalavimų.

## Sprendimo apžvalga

Palyginkite savo konfigūraciją su lentele ir apribotais užduoties parametrais, pateiktais
[19 pamokoje](../19-Azure/README.md). Joje taip pat pateikiami vietiniai užklausų patikrinimai
ir pasirenkama kontroliuojama Azure darbo eiga. Kitoks laimėjęs algoritmas arba
prognozė savaime nėra klaida.

Vietoj to patikrinkite, ar tikslinė reikšmė/ir požymiai yra teisingi, testavimo rinkinys buvo atidėtas,
metrikos yra baigtinės, kilmės informacija užregistruota, o išvalymas patikrintas. Trūkstamą kvotą
arba nesėkmingą mokymo bandymą reikia sąžiningai užregistruoti.

## Žinių patikrinimas

1. Kodėl stebėjimo laikotarpio matavimą reikėtų neįtraukti į bazinę prognozę?
2. Kodėl aukštas validavimo AUC neįrodo klinikinio naudingumo?

## Skyriaus apžvalga

Susiejote duomenų rinkinio pasirinkimus su Studio AutoML darbo eiga ir išmokote
atskirti nedidelį mokomąjį eksperimentą nuo veikiančios sistemos. Kitoje
pamokoje tuos pačius sprendimus išreikšite naudodami palaikomą SDK v2.

[Paskaitos testas](https://ff-quizzes.netlify.app/en/ds/quiz/35)

## Apžvalga ir savarankiškas mokymasis

Šaltiniai peržiūrėti 2026 m. gruodžio 11 d.:

- [AutoML konfigūravimas](https://learn.microsoft.com/azure/machine-learning/how-to-configure-auto-train?view=azureml-api-2).
- [Valdomi MLflow galiniai punktai ir įvesties formatas](https://learn.microsoft.com/azure/machine-learning/how-to-deploy-mlflow-models-online-endpoints?view=azureml-api-2).
- [Internetinių galinių punktų autentifikavimas](https://learn.microsoft.com/azure/machine-learning/how-to-authenticate-online-endpoint?view=azureml-api-2).
- [UCI duomenų rinkinys ir autorystės nurodymas](https://archive.ics.uci.edu/dataset/519/heart+failure+clinical+records).

Senesnės saugyklos ekrano kopijos yra istorinės iliustracijos, o ne dabartinės naudotojo sąsajos veikimo įrodymai.
Neteigiama, kad Azure Container Instances yra nebepalaikoma;
šiame kurse dabar pasirenkami autentifikuoti valdomi galiniai punktai.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->