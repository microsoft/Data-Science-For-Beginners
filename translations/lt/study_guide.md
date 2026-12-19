# Mokymosi vadovas: ugdykite pasitikėjimą dirbdami su duomenimis

Sveiki! Nereikia išmanyti visos duomenų mokslo srities, kad
galėtumėte pradėti. Pradėkite nuo jums rūpimo klausimo, išnagrinėkite vieną nedidelį pavyzdį,
o tai, ką sužinosite, panaudokite geresniam klausimui suformuluoti.

Šis vadovas padės jums susiorientuoti [20 pamokų programoje](README.md#lessons).
Tai pamokų priedas, o ne jų paaiškinimų pakaitalas,
duomenų rinkinių, viktorinų ar užduočių pakaitalas. Mokydamiesi užsirašinėkite.

## Įvadas

Duomenų moksle stebėjimai naudojami klausimams nagrinėti. Pavyzdžiui, dienos temperatūrų sąrašas
gali padėti apibūdinti savaitę, bet negali paaiškinti visų priežasčių, dėl kurių pasikeitė
orai. Išmokti atskirti, ką rodo duomenys ir ko jie neleidžia nustatyti,
taip pat svarbu, kaip išmokti rašyti kodą.

Nuo klausimų ir atsakingo duomenų naudojimo pereisite prie duomenų paruošimo, diagramų
ir rezultatų perteikimo. Vėlesnėse pamokose pristatomos debesijos paslaugos ir mašininis
mokymasis – kai programa iš pavyzdžių išmoksta atpažinti dėsningumus. Pirmiausia atlikite vietines
užduotis; norint pradėti, Azure paskyros nereikia.

## Mokymosi tikslai

Tikslas – paaiškinti savo pasirinkimus, o ne vien atkartoti rezultatą. Naudingas
rezultatas apima klausimą, naudotus duomenis, atliktus veiksmus ir išvadų
ribas.

Naudokitės šiais tikslais, kad įvertintumėte pažangą. Jei kuris nors dar atrodo nepažįstamas,
grįžkite į atitinkamą pamoką ir prieš tęsdami išbandykite paprastesnį pavyzdį.

- **Užduokite prasmingą klausimą**: Nustatykite, ką norite sužinoti ir ar
  turimi stebėjimų duomenys gali padėti į tai atsakyti.
- **Atsakingai dirbkite su duomenimis**: Patikrinkite leidimus, privatumą ir galimą šališkumą,
  t. y. sistemingą duomenų ar jų interpretavimo iškraipymą.
- **Paruoškite ir tyrinėkite stebėjimų duomenis**: Ieškokite trūkstamų reikšmių, palyginkite grupes ir
  pasirinkite klausimui tinkamus skaičiavimus.
- **Aiškiai paaiškinkite rezultatą**: Pasirinkite tinkamą diagramą, nurodykite jos vienetus
  ir neteigkite, kad ryšys įrodo priežastinį poveikį.
- **Užtikrinkite savo darbo atkuriamumą**: Užrašykite pakankamai informacijos, kad kitas žmogus
  galėtų pakartoti jūsų veiksmus su tais pačiais duomenimis ir programine įranga.

## Svarbiausios pradinės žinios

Pradėkite nuo [diegimo vadovo](INSTALLATION.md), tada paleiskite vieną iš
[įvadinių pavyzdžių](examples/README.md). Šios nedidelės programos suteiks
galimybę patikrinti aplinkos sąranką prieš atveriant ilgesnį bloknotą.

Bloknote paaiškinimai derinami su vykdomo kodo langeliais. Jo *branduolys* yra
procesas, kuris vykdo kodą ir išsaugo reikšmes tarp langelių. Paleidus branduolį iš naujo
ir nuosekliai vykdant langelius lengviau pastebėti veiksmus, kurie netyčia
priklauso nuo ankstesnio bandymo.

- **Python pagrindai**: Praktikuokitės saugoti reikšmes, naudoti elementų sąrašą ir iškviesti
  funkciją – pavadintą operaciją, kuri gali priimti įvesties duomenis ir pateikti
  rezultatą. 07 pamoka remiasi šiomis idėjomis, o ne moko viso Python.
- **Atskira aplinka**: Naudokite kurse aprašytą Python aplinką –
  paketų rinkinį, laikomą atskirai nuo kitų jūsų projektų. Vadovaukitės
  diegimo vadove nurodytomis palaikomomis versijomis ir saugos pastaba, o ne
  diekite bet kokias tuo metu prieinamas versijas.
- **Vieta darbui**: Užrašus ir pratybų kopijas laikykite atskirai nuo
  pavyzdinių sprendimų. Bendrindami šakotą saugyklą neįtraukite prisijungimo duomenų, privačių įrašų ar sugeneruotų
  rezultatų.

## Suplanuokite savo kelią

Kurso plane numatyta dešimt savaičių, po dvi pamokas per savaitę. Laikykite tai
planavimo priemone, o ne terminu: statistikai ar naujam programavimo įrankiui gali
prireikti papildomo mokymosi užsiėmimo.

Lentelėje kiekvienam etapui pateiktas nedidelis siektinas rezultatas. Taip pat atlikite
pačios pamokos užduotis; šie trumpi patikrinimai nepakeičia jos
užduoties ar vertinimo gairių.

| Savaitė | Pamokos | Naudingas tarpinis tikslas |
| --- | --- | --- |
| 1 | [01: Duomenų mokslo apibrėžimas](1-Introduction/01-defining-data-science/README.md) ir [02: Etika](1-Introduction/02-ethics/README.md) | Suformuluokite klausimą ir nustatykite, kam gali turėti įtakos duomenų naudojimas. |
| 2 | [03: Duomenų apibrėžimas](1-Introduction/03-defining-data/README.md) ir [04: Statistika ir tikimybės teorija](1-Introduction/04-stats-and-probability/README.md) | Apibūdinkite duomenų rinkinio reikšmių tipus ir paaiškinkite vieną apibendrinamąjį rodiklį, nedarydami priežastinių išvadų. |
| 3 | [05: Reliaciniai duomenys](2-Working-With-Data/05-relational-databases/README.md) ir [06: Nereliaciniai duomenys](2-Working-With-Data/06-non-relational/README.md) | Paaiškinkite, kada klausimui tinka susietos lentelės, o kada – dokumentų struktūros įrašai. |
| 4 | [07: Python](2-Working-With-Data/07-python/README.md) ir [08: Paruošimas](2-Working-With-Data/08-data-preparation/README.md) | Įkelkite lentelę, patikrinkite trūkstamas reikšmes ir paaiškinkite vieną duomenų valymo sprendimą. |
| 5 | [09: Kiekybiniai duomenys](3-Data-Visualization/09-visualization-quantities/README.md) ir [10: Pasiskirstymai](3-Data-Visualization/10-visualization-distributions/README.md) | Palyginkite grupes ir parodykite, kaip pasiskirsčiusios matavimo reikšmės. |
| 6 | [11: Proporcijos](3-Data-Visualization/11-visualization-proportions/README.md) ir [12: Ryšiai](3-Data-Visualization/12-visualization-relationships/README.md) | Pažymėkite visumos dalių palyginimą ir paaiškinkite, kodėl koreliacija neįrodo priežastingumo. |
| 7 | [13: Prasmingos vizualizacijos](3-Data-Visualization/13-meaningful-visualizations/README.md) ir [14: Duomenų mokslo ciklas](4-Data-Science-Lifecycle/14-Introduction/README.md) | Pasirinkite auditorijai tinkamą diagramą ir užrašykite, iš kur gauti duomenys. |
| 8 | [15: Analizė](4-Data-Science-Lifecycle/15-analyzing/README.md) ir [16: Komunikacija](4-Data-Science-Lifecycle/16-communication/README.md) | Pristatykite vieną išvadą ir ją pagrindžiančius įrodymus bei apribojimus. |
| 9 | [17: Debesijos koncepcijos](5-Data-Science-In-Cloud/17-Introduction/README.md) ir [18: Mašininis mokymasis naudojant mažai kodo](5-Data-Science-In-Cloud/18-Low-Code/README.md) | Paaiškinkite, kada naudingi debesijos ištekliai, ir nurodykite jų leidimus, išlaidas bei atlaisvinimo poreikį. |
| 10 | [19: Azure Machine Learning](5-Data-Science-In-Cloud/19-Azure/README.md) ir [20: Pavyzdžiai iš realaus pasaulio](6-Data-Science-In-Wild/20-Real-World-Examples/README.md) | Atskirkite mokymą – (dėsningumų atpažinimą) nuo išvadų darymo – (prognozių kūrimo naudojant išmokytą modelį), ir įvertinkite teiginį apie realų pasaulį. |

Jei norite naudoti kitą braižymo kalbą,
[vizualizacijų kūrimo naudojant R kursas](3-Data-Visualization/R/README.md) apima 09–12 pamokas.
Vadovaukitės atskiromis jo sąrankos instrukcijomis; veikianti Python aplinka neįdiegia R.

## Susikurkite mokymosi rutiną

Dabar turite kurso planą. Pasikartojanti rutina padeda lengviau
nustatyti, ar sunkumų kyla dėl naujos idėjos, duomenų ar aplinkos sąrankos.

Kiekvienoje pamokoje išbandykite tą pačią veiksmų seką. Viktorinos padeda pastebėti,
ką reikėtų peržiūrėti dar kartą, o ne skatina skubėti ar lyginti savo tempą
su kitų žmonių tempu.

1. **Išbandykite viktoriną prieš pamoką** ir pasižymėkite nepažįstamus terminus.
2. **Skaitykite pamoką nedidelėmis dalimis**, ir savais žodžiais paaiškinkite kiekvieną naują idėją
   prieš kopijuodami jos kodą.
3. **Paleiskite pavyzdį nurodytoje aplinkoje ir darbiniame kataloge**.
   Darbinis katalogas – aplankas, kuriame ieškoma santykinių failų kelių.
4. **Pakeiskite vieną įvesties reikšmę ir nuspėkite rezultatą**. Palyginkite savo prognozę su
   tikruoju rezultatu, tada išbandykite užduotį prieš atverdami jos sprendimą.
5. **Atlikite viktoriną po pamokos ir užrašykite trumpą apmąstymą**: kas pavyko,
   kas nustebino ir ką norite peržiūrėti dar kartą.

Neužpildytas užduoties langelis kartais paliekamas tyčia. Vadovaukitės pamokos
instrukcijomis ir [tikrinimo vadovu](VALIDATION.md) kad atskirtumėte besimokančiajam skirtą
TODO nuo pavyzdinio sprendimo, kuris turėtų veikti be pakeitimų.

## Praktikuokitės atlikti nesudėtingą skaičiavimą

Prieš dirbdami su didesniu duomenų rinkiniu išbandykite skaičiavimą, kurį galite patikrinti ranka.
Toliau pateiktos trys paukščių masės yra **išgalvotos praktinės reikšmės gramais,**, o ne
kurso paukščių duomenų rinkinio stebėjimai ar tikros populiacijos imtis.

Kiekvieną pavyzdį paleiskite atskirame Python langelyje. Kiekviename bloke pateiktos jam reikalingos įvesties reikšmės,
todėl jį galite paleisti ir atskirai. Pirmiausia suskaičiuosime stebėjimus,
tada apskaičiuosime jų vidurkį ir galiausiai padarysime skaičiavimą pakartotinai naudojamą.

### 1 žingsnis: suskaičiuokite stebėjimus

```python
bird_masses = [20, 35, 45]
bird_count = len(bird_masses)
print(bird_count)
```

Laužtiniai skliaustai sukuria *sąrašą*, – sutvarkytą reikšmių rinkinį.
`len` suskaičiuoja jo elementus ir `print` parodo rezultatą: `3`. Tai tas pats, kas
prieš apibendrinant patikrinti, kiek matavimų užrašyta registravimo lape.

### 2 žingsnis: apskaičiuokite vidurkį

```python
bird_masses = [20, 35, 45]
total_mass = sum(bird_masses)
bird_count = len(bird_masses)
average_mass = total_mass / bird_count
print(f"Mean mass: {average_mass:.1f} g")
```

Vidurkis *yra* matavimų suma, padalyta iš jų skaičiaus.
Čia `20 + 35 + 45` yra `100`, o `100 / 3` yra maždaug `33.3` gramų.
Taip pat galite įsivaizduoti, kad bendra masė po lygiai padalijama trims stebėjimams.

Programa išveda `Mean mass: 33.3 g`. Prieš kabutes esantis `f` ženklas
leidžia tekste pateikti reikšmę, įrašytą riestiniuose skliaustuose; `:.1f` atvaizduoja vieną skaitmenį po kablelio
. Atvaizdavimo metu suapvalinus, apskaičiuota reikšmė nepasikeičia.

### 3 žingsnis: naudokite skaičiavimą pakartotinai

```python
def mean_mass(masses):
    if not masses:
        raise ValueError("Provide at least one mass in grams.")
    return sum(masses) / len(masses)

bird_masses = [20, 35, 45]
average_mass = mean_mass(bird_masses)
print(f"Mean mass: {average_mass:.1f} g")
```

`def` apibrėžia funkciją, o `masses` pavadina pateiktą sąrašą, kai funkcija
iškviečiama. `return` grąžina apskaičiuotą vidurkį iškvietusiai programos daliai. Rezultatas vis dar
yra `Mean mass: 33.3 g`, tačiau dabar tą pačią operaciją galite pakartotinai naudoti su kitu
skaitinių matavimų gramais sąrašu.

`if not masses` patikrina, ar sąrašas tuščias. Tokiu atveju
`raise ValueError(...)` sustabdo vykdymą ir pateikia aiškų pranešimą, užuot dalijus iš nulio.
Tuščio sąrašo vidurkis nėra nulis; tai reiškia, kad iš pateiktų
stebėjimų vidurkio apskaičiuoti negalima.

## Viską sujunkime

Šis nedidelis pavyzdys atitinka didesnės analizės eigą: suformuluokite
klausimą, išnagrinėkite stebėjimus, atlikite tinkamą skaičiavimą ir paaiškinkite,
ką reiškia rezultatas. Diagrama ar išmokytas modelis papildo šį procesą naujomis priemonėmis;
tačiau nepanaikina būtinybės vertinti situaciją.

Šia seka susiekite kurso dalis. Leidimai, privatumas ir galimas
šališkumas svarbūs viso proceso metu, o netikėtas rezultatas gali paskatinti grįžti prie
pradinio klausimo.

```mermaid
flowchart LR
    Q["Ask a question"] --> D["Find appropriate data"]
    D --> P["Prepare and check"]
    P --> A["Analyze and visualize"]
    A --> C["Communicate evidence and limits"]
    C --> Q
```

Diagramoje naudojama Mermaid – GitHub palaikomas tekstinis diagramų formatas.
Jei jūsų peržiūros programa rodo šaltinio tekstą, o ne diagramą, veiksmus skaitykite taip:
klausimas, duomenys, paruošimas, analizė, komunikacija, tada – naujas klausimas.

## Praktika su gairėmis

Jau suskaičiavote stebėjimus ir apskaičiavote vidurkį. Dabar pakeiskite įvesties reikšmes,
kad pamatytumėte, kurios rezultato dalys priklauso nuo duomenų, o kurios – nuo jų
eiliškumo.

Prieš kiekvieną pakeitimą numatykite rezultatą, tada dar kartą paleiskite trečiąjį pavyzdį.
Užrašuose išsaugokite pradines reikšmes, kad galėtumėte palyginti rezultatus, o ne
bandytumėte juos prisiminti.

1. Pridėkite `100` prie praktinio sąrašo. Nuspėkite, ar vidurkis padidės, ar sumažės.
2. Atkurkite pradines reikšmes ir išdėstykite jas kita tvarka kaip `[45, 20, 35]`. Nuspėkite,
   ar pakeitus eiliškumą pasikeis vidurkis.
3. Išbandykite `mean_mass([])` apibrėžę funkciją. Perskaitykite klaidos pranešimą
   ir paaiškinkite, kodėl būtų klaidinga grąžinti nulį.
4. Parašykite du sakinius: viename apibūdinkite apskaičiuotą vidurkį, kitame
   paaiškinkite, kodėl šie išgalvoti stebėjimai negali apibūdinti visų paukščių.

Jei norite toliau dirbti su tikrais kurso duomenimis, išbandykite
[duomenų įkėlimo ir analizės pavyzdžius](examples/README.md). Prieš interpretuodami reikšmę, patikrinkite duomenų šaltinį,
stulpelių aprašus ir matavimo vienetus.

## Sprendimo paaiškinimas

Išbandę užduotis, palyginkite savo samprotavimus su šiais paaiškinimais.
Netikėtas rezultatas yra naudinga informacija: patikrinkite įvesties reikšmes ir
operaciją, prieš nuspręsdami, kad reikia sudėtingesnio metodo.

Ta pati funkcija tinka pirmiems dviem pakeitimams, nes jos įvestis yra
sąrašas. Trečiasis pakeitimas tyčia patikrina, kaip veikia tuščios įvesties tikrinimas; ta
klaida yra tikėtina ir nereiškia, kad netinkamai įdiegėte programinę įrangą.

- **Pridėjus didesnę reikšmę**: suma tampa `200` o elementų skaičius –
  tad vidurkis yra `4`, taigi vidurkis `50.0 g`padidėja. Didesnė reikšmė gali gerokai pakeisti vidurkį; tai viena iš priežasčių, kodėl verta patikrinti ir pasiskirstymą.
  taip pat.
- **Eiliškumo pakeitimas**: Suma ir elementų skaičius lieka `100` ir `3`, todėl
  rodomas vidurkis lieka nepakitęs. `33.3 g`.
- **Visų stebėjimų pašalinimas**: Funkcija pateikia klaidą `ValueError` su pranešimu
  `Provide at least one mass in grams.` Prieš skaičiuodami vidurkį surinkite arba pateikite galiojančius stebėjimus
  .
- **Paaiškinkite apribojimą**: Galite parašyti: „Šių trijų praktinių
  reikšmių vidurkis yra apie 33,3 g. Jos išgalvotos šiai užduočiai, todėl neleidžia
  nustatyti jokios paukščių populiacijos vidutinės masės.“

## Žinių patikrinimas

Sustokite ir savais žodžiais paaiškinkite šias idėjas nežiūrėdami į kodą. Gebėjimas
paaiškinti paprastai yra geras būdas patikrinti, ar skaičiavimas jums
atrodo prasmingas.

Jei atsakymas neaiškus, grįžkite prie nedidelio pavyzdžio, o ne pridėkite daugiau
įrankių. Toliau pateiktus siūlomus atsakymus galite palyginti su savo samprotavimais.

1. Kodėl tuščio sąrašo vidurkis neturėtų būti nulis?
2. Jei dviejų matavimų reikšmės paprastai didėja kartu, ar tai įrodo, kad viena sukelia
   kitos pokytį?

<details>
<summary>Palyginkite savo samprotavimus</summary>

Tuščiame sąraše nėra stebėjimų. Nulis yra galima išmatuota reikšmė,
nėra trūkstamų įrodymų pakaitalas.

Ne. Ryšį gali lemti kiti veiksniai, stebėjimų atranka arba atsitiktinumas. Priežastiniam ryšiui nustatyti reikia papildomų įrodymų ir
tinkamo tyrimo plano.
tinkamo tyrimo plano.

</details>

## Pasidžiaukite savo pažanga ir pasirinkite kitą žingsnį

Turite mokymosi maršrutą, nuoseklią pamokų rutiną ir nedidelį skaičiavimą,
kurį galite paaiškinti ir pritaikyti. Išlaikykite šiuos įpročius, kai duomenų rinkiniai taps didesni:
patikrinkite įvestį, operaciją ir nurodykite rezultato ribotumus.

Prieš pridėdami kitą platformą, tęskite mokymąsi kitoje mokymo programos pamokoje.
Debesijos veikloms reikia atskirų leidimų ir išteklių išvalymo, o sėkmingas
vietinis arba automatizuotas patikrinimas nereiškia, kad visos priglobtos paslaugos
pasiekiamos jūsų paskyrai.

- **Gilinkitės į klasikinį mašininį mokymąsi**: Tęskite
  [Machine Learning for Beginners](https://github.com/microsoft/ML-For-Beginners)
  jei norite daugiau praktikos rinkdamiesi ir vertindami modelius.
- **Susipažinkite su platesnėmis dirbtinio intelekto sąvokomis**: Naudokite
  [AI for Beginners](https://github.com/microsoft/AI-For-Beginners) norėdami nagrinėti
  metodus, kurie neaptariami šiame duomenų mokslo kurse.
- **Atskirai susipažinkite su generatyviniu DI**: Naudokite
  [Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners)
  kurso medžiagą apie turinį generuojančias sistemas. Šis pasirenkamas tęsinys nepakeičia
  klasikinio Azure Machine Learning kurso dalies.

Jei kuris nors veiksmas nepavyksta, peržiūrėkite [trikčių šalinimo informaciją](TROUBLESHOOTING.md) ir
[pagalbą](SUPPORT.md), arba paklauskite
[tam skirtame „Discord“ kanale](https://aka.ms/foundry/discord).
Prašydami pagalbos, nurodykite pamoką, komandą,
programinės įrangos versijas ir klaidos pranešimą, tačiau pašalinkite prisijungimo duomenis ir asmens duomenis.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->