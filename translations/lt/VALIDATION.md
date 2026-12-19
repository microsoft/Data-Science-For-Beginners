# Angliško kurso tikrinimas

Kurse yra vykdomų pavyzdžių, tyčia neužbaigtų studentų
užduočių ir veiklų, kurioms reikia naršyklės, skaičiuoklės, R arba Azure paskyros.
Joms reikia skirtingų patikrų. Sėkmingas Python importavimas arba JavaScript kūrimas
neįrodo, kad veikia kiekviena pamoka.

Pirmiausia vadovaukitės [INSTALLATION.md](INSTALLATION.md) nurodymais. Naudokite izoliuotą Python aplinką
ir įtrauktą priklausomybių profilį. Vietinis profilis atskirtas nuo
[Azure Machine Learning SDK profilio](../../5-Data-Science-In-Cloud/19-Azure/requirements.txt).
Debesijos dalyje ir toliau nagrinėjamas klasikinis lentelinių duomenų mašininis mokymasis Azure ML Studio
ir SDK v2 aplinkoje, o ne pereinama prie kitos DI platformos.

## Tik anglų kalbos turinys

`scripts/english-manifest.json` nurodo angliškas pamokas ir pateikimo
šaltinius. `scripts/python-assets.json` klasifikuoja užrašines pagal paskirtį ir vykdymo
reikalavimus. Įtraukite parengtą anglų kalbos viktorinų katalogą, esantį po
`quiz-app/src/assets/translations/en`; neįtraukite jokių kitų kalbų katalogų,
šakninio/ar įdėtinio vertimų medžio ir `translated_images`.
generuojamų `artifacts` katalogų, kad vietinio tikrinimo išvestis nebūtų
priskaičiuota prie mokymo programos šaltinių.

Neužpildykite studentų TODO vien tam, kad vykdymas būtų sėkmingas. Netaisykite
tyčia sugadintos HTML formos parengiamojoje užduotyje taip, tarsi ji būtų
etaloninis sprendimas. Nekeiskite generuojamų vertimo sekcijų šakniniuose failuose.
Pridėdami anglišką išteklių, atnaujinkite jo inventorių ir priėmimo patikras.

## Vietiniai Python pavyzdžiai

Iš saugyklos šakninio katalogo:

```console
python -m pip install -r requirements.txt
python -m pip check
python -m unittest discover -s scripts -p "test_*.py" -v
```

Pavyzdžių testai paleidžia scenarijus iš saugyklos šakninio katalogo, savo katalogo
ir nesusijusio katalogo; jie tikrina prasmingus rezultatus ir šešis tikrus PNG
failus. Taip pat tikrinama į failą nukreipta Windows išvestis ir paukščių darbo eiga
interaktyviu/ir neinteraktyviu režimais. Generuojami failai laikomi laikiname kataloge.

Fiksuotas profilis buvo išspręstas Windows aplinkoje, naudojant/Python 3.13; tik Windows skirtos priklausomybės
atitinkamai pažymėtos. CI įdiegia profilį naujose Linux ir Windows aplinkose
naudodamas tikslų mokomąjį CPython 3.13.5 pagrindą ir dabartines 3.12/bei 3.13 priežiūros
versijas. Senesnis pagrindas nėra rekomendacija saugumo naujinimams; žr.
[INSTALLATION.md](INSTALLATION.md). Užrašykite tikrąją interpretatoriaus versiją ir
kiekvieno darbo rezultatą, užuot sprendę apie suderinamumą pagal kitą vietinį vykdymą.
`requirements.in` dokumentuojami tiesioginių priklausomybių intervalai; prižiūrėtojai turėtų apgalvotai išspręsti
ir išbandyti pakeitimus, o ne atsegti visą aplinką bandydami pataisyti
vieną paketą. Šiame mokomajame profilyje fiksuota pandas 2.3 versija. Atskiras Linux/CPython 3.13.5
suderinamumo darbas atnaujina tik pandas į naujausią 3.x laidą ir vykdo tas pačias
patikras nekeisdamas mokomosios užrakintos priklausomybių versijų rinkmenos. Atskirai pateikite tikrąją šio darbo
pandas versiją ir rezultatą.

## Užrašinės naujame branduolyje

Pirmiausia patikrinkite struktūrą ir nurodykite kiekvieno ištekliaus paskirtį:

```console
python scripts/validate_notebooks.py
```

Vykdykite peržiūrėtas vietines Python etalonines užrašines:

```console
python scripts/validate_notebooks.py --execute --output-dir <absolute-directory-outside-the-repository>
```

Naudokite `--only <path-fragment>` tiksliniam pakartotiniam vykdymui. Vykdyklė naudoja šio interpretatoriaus
branduolį, o ne bet kurį naudotojo įdiegtą Jupyter branduolį. Ji nukopijuoja pagalbinius
išteklius į laikiną katalogą, vykdo iš kiekvienos užrašinės nurodytos vietos,
riboja langelio vykdymo laiką ir išsaugotus vykdytus užrašinių failus bei ataskaitas rašo `notebook-results.json`
už saugyklos ribų. Vykdymo išvestis niekada neįrašoma į pamokų šaltinius.

Netikėtos klaidos sustabdo vykdymą. Duomenų paruošimo pamokos tyčinė
mokomoji išimtis nurodoma pagal langelį ir išimties tipą; tai nereiškia, kad galima
leisti visas klaidas. Diegimo/apvalkalo langeliai vietiniame vykdymo
kelyje atmetami. Prieš analizę įdiekite priklausomybes.

Tiksliai nurodykite **sėkmingai įvykusius**, **nesėkmingus**, **užblokuotus**, **tyčinės užduoties**, arba
**struktūros patikros** rezultatus. Struktūros patikra nėra vykdymo įrodymas.
Debesijos ir R užrašinių įrašai Python vykdyklėje lieka užblokuoti, kol atliekamos atskiros
patikros. `--require-all` grąžina nesėkmę, jei etaloninis
įrašas vis dar užblokuotas; įprasta vietinė komanda tyčia tikrina tik
nurodytą vietinę apimtį.

## Diagramos, R, duomenų bazės ir užduotys

Paleidę braižymo užrašinę, peržiūrėkite diagramas ir vykdymo būseną:
duomenų vienetai, žymos, agregavimas, legenda, įspėjimai apie retas grupes ir išvados turi
atitikti duomenis. Vien netuščias paveikslėlis neįrodo, kad diagrama teisinga.

Vadovaukitės [anglišku R vadovu](3-Data-Visualization/R/README.md) tikroje R
aplinkoje. Python rezultatai ir anksčiau sugeneruoti paveikslėliai R kodo nepatvirtina. Vykdykite
diegimo nereikalaujančius pavyzdžius su `Rscript --vanilla`ir peržiūrėkite sugeneruotus grafikus.

SQL pavyzdžius tikrinkite su naujomis vietinėmis duomenų bazėmis ir pateikta oro uostų
duomenų baze, įskaitant tikėtiną sujungimų eilučių skaičių. Skaičiuoklių užduotims reikia tikros
skaičiuoklių programos arba suderinamo skaičiavimo variklio; ZIP vientisumas
neįrodo, kad formulės ar diagramos teisingos. Neįjunkite darbaknygės makrokomandų vien tam,
kad peržiūrėtumėte formulių pamoką. Atvirą analizę vertinkite pagal kiekvienos užduoties
kriterijus, o ne reikalaudami vienodų besimokančiųjų išvadų.

### Skaičiuoklių perskaičiavimas ir atvaizdavimas

Pakartojamai skaičiuoklių patikrai būtina įdiegti LibreOffice Calc ir
Poppler įrankius (`pdftotext` bei `pdftoppm`). Naudojamos atskiros laikinos
6 pamokos finansų darbaknygės ir 16 pamokos komunikacijos darbaknygės kopijos:

```console
python -m unittest discover -s 2-Working-With-Data/tests -p "test_spreadsheets.py" -v
python 2-Working-With-Data/tests/validate_spreadsheets.py
```

Vykdyklė pašalina talpykloje saugomus formulių atsakymus, paprašo Calc perskaičiuoti ir patikrina
bendrojo pelno bei vidurkio skaičiavimus. Atskirose kopijose pakeičiamos įvesties
reikšmės, kad būtų patikrinta, ar atnaujinamos formulės ir diagramų duomenų sekos. Taip pat komunikacijos
diagramos atvaizduojamos PDF ir PNG formatais, patikrinamos tikėtinos diagramų žymos.
Ataskaitos ir laikinos darbaknygės saugomos kataloge
`2-Working-With-Data/tests/artifacts/spreadsheets-<run-id>`; šaltinio darbaknygės
maišos reikšmės turi likti nepakitusios.

Jei variklio nėra, grąžinamas išėjimo kodas 2, o būsena yra **užblokuota**, ne sėkminga. Patikra, atlikta naudojant Calc be grafinės sąsajos,
patvirtina suderinamą skaičiavimą ir atvaizdavimą, bet ne Microsoft
Excel naudotojo sąsajos veikimą. Atskirai užfiksuokite Excel peržiūrą: formulių įvedimą,
diagramos duomenų keitimą ir gautų reikšmių bei žymų stebėjimą.

### Cosmos DB for NoSQL

Pasirinktinis Cosmos profilis atskirtas nuo vietinės Python aplinkos:

```console
python -m pip install -r 2-Working-With-Data/tests/requirements-cosmos.txt
python -m unittest discover -s 2-Working-With-Data/tests -p "test_cosmos.py" -v
```

Šie vienetiniai testai tikrina duomenų pavyzdžius, galinių taškų apribojimus, išteklių išvalymo nuosavybę ir
klaidų apdorojimą neprisijungiant prie paslaugos. Jie nepatvirtina, kad
emuliatorius ar Azure paskyra veikia.

Esamam vietiniam emuliatoriui nustatykite `COSMOS_KEY` privačiai ir prireikus patikėkite jo
sertifikatu per `COSMOS_CA_BUNDLE` . Neišjunkite TLS
tikrinimo. Numatytasis galinis taškas yra `https://localhost:8081/`:

```console
python 2-Working-With-Data/tests/validate_cosmos.py --run --report <artifact-directory>/cosmos.json
```

Tiesioginiam Azure bandymui taip pat reikia aiškiai autorizuotos specialiai tam skirtos
`dsbeg-validate-*` paskyros, `dsbeg-validation-*` duomenų bazės ir `Persons` bei
`Tweets` konteinerių su skaidinio raktu `/id`. Juos paruoškite naudodami valdymo
API, naudokite mažiausias reikiamas duomenų plokštumos teises ir privačiai nustatykite `COSMOS_ENDPOINT`
šios paskyros HTTPS galinį tašką. Toliau pateiktas vietažymes
pakeiskite patikrinta testavimo prenumerata ir duomenų baze:

```console
python 2-Working-With-Data/tests/validate_cosmos.py --run --allow-cloud --entra --subscription <subscription-id> --database <database-id> --report <artifact-directory>/cosmos.json
```

Vykdyklė tikrina šešis žmones, keturis jaunesnius nei 40 metų žmones, dešimt tviterio įrašų ir šešias
didžiųjų bei mažųjų raidžių atžvilgiu tikslias Microsoft atitiktis. Tikimasi HTTP 409 atsakymo už pasikartojantį elementą
ir HTTP 400 atsakymo už netaisyklingą užklausą; taip pat patikrinama, kad duomenų pavyzdžių failai
nepasikeitė. Ataskaitose nėra prisijungimo duomenų ir neapdoroto teikėjo klaidos teksto.

Debesijos pagalbinė priemonė neparuošia ir neištrina parengtos paskyros/duomenų bazės:
autorizuotos išteklių grupės savininkas turi pašalinti šiuos testavimo išteklius ir patvirtinti
išvalymą, net jei įvyko klaida. Vietinio emuliatoriaus kelias pašalina tik savo
laikiną duomenų bazę. Trūkstamos priklausomybės arba neįjungtos parinktys reiškia, kad patikra yra **užblokuota,**, o ne
sėkminga. Tiesioginio NoSQL SDK veikimo įrodymai nėra emuliatoriaus sąsajos veikimo įrodymai.

## Angliškos viktorinos, svetainė ir PDF

Įdiekite šaknines ir viktorinų priklausomybes pagal atitinkamus užrakinimo failus:

```console
npm ci
npm --prefix quiz-app ci
npm --prefix quiz-app test
npm --prefix quiz-app run build
npm run test:pdf
npm run convert
```

Naudokite šakninėje dalyje `package.json` nurodytas anglų kalbos tikrinimo komandas, skirtas
katalogui, vietinėms nuorodoms ir naršyklės patikroms. Vykdykite 13 pamokos lint/kūrimo ir grafų
elgsenos patikras jos pradinio kodo/ir sprendimo kataloguose. Tyčia taip ir turi būti, jei pradinio kodo versijoje iki užduoties atlikimo nėra briaunų;
o etaloniniame sprendime priskirti briauną netinkamam simboliui nėra tyčinis dalykas.
Neteisingas sprendimas nėra tyčinis.

Keisdami Markdown, vykdykite:

```console
npm run test:markdown
npm run validate:markdown
```

Kokybės patikra naudoja anglų kalbos inventorių ir taip pat apima šakninį
`AGENTS.md`. Ji tikrina antraščių struktūrą, pažymėtus ir uždarus kodo blokus,
lentelių stulpelius, skaitomiems blokams reikalingus tarpus, tuščias nuorodas ir vietinius
taikinius/bei žymas. Generuojami vertimų blokai neįtraukiami, nekeičiant
nurodomų šaltinio eilučių numerių. Vis tiek būtina žmogui peržiūrėti paaiškinimo
prasmę, prieinamą diagramos aprašą ar mokslinį
teiginį; tikrintuvas negali nustatyti faktinio tikslumo.

Įvadinis Python testų rinkinys taip pat atskirai vykdo tris peržiūrėtus pavyzdžius
esant `study_guide.md` ir tikrina jų skaičiavimus bei veikimą su tuščia įvestimi.
Jis nevykdo savavališkų apvalkalo komandų, nukopijuotų iš Markdown.

Naršyklės priėmimo patikros apima pirmąją ir paskutinę angliškas viktorinas, netinkamus ID,
taškų skaičiavimą,/užbaigimą, tiesioginį pakartotinį įkėlimą ir dokumentuotą diegimo bazinį kelią. Svetainės
patikros apima naršymą ir reprezentatyvius vietinius paveikslėlius. Išsaugokite ne anglų kalbos
veikimą nekeisdami generuojamo turinio.

PDF priėmimo patikra turi apimti visus 20 skyrių, reprezentatyvų tekstą ir
paveikslėlius bei nuorodų paskirties vietas, o ne vien `%PDF-` parašą. Platinamo
PDF nuorodose neturi būti atskleidžiamas kūrėjo vietinės saugyklos kelias. Sugeneruoti PDF ir izoliuoti
testavimo kūriniai nėra šaltinio pakeitimai; jų neįtraukite į versijų valdymą. Esamas sekamas
`quiz-app/dist` failas yra tyčinė išimtis: sugeneruokite jį iš galutinio šaltinio
naudodami `npm --prefix quiz-app run build`, niekada nenukopijuokite paketo iš kitos šakos.

## Tiesioginė Azure Machine Learning patikra

Prieš prašydami debesijos darbo, paleiskite [19 pamokos testus be interneto](5-Data-Science-In-Cloud/19-Azure/README.md)
. Jie sukuria tikrus SDK objektus be tinklo prieigos ir patvirtina šaltinio schemą, deterministinį duomenų padalijimą bei vertinimo duomenų turinį.
Taip pat patikrina vertinimo duomenų turinį.
Jie **ne** įrodo Azure teises, mokymą, modelio registravimą ar išvadas.

Tiesioginiam priėmimui aiškiai pasirinkite prenumeratą, darbo srities/išteklių
grupę ir regioną, tada patikrinkite teises, kvotą, SKU prieinamumą ir biudžetą.
Naudokite unikalų, žymomis pažymėtą bandomąjį vykdymą; mokymo mazgų minimumas – nulis, maksimumas – vienas; ribokite
AutoML bandymų skaičių ir vykdymo laiką; pasirinktinai naudokite trumpalaikę autentifikuotą HTTPS išvadų sąsają.
Niekada nenaudokite kito asmens galinio taško ir nesusilpninkite organizacijos politikos vien tam, kad
testas būtų sėkmingas.

Užfiksuokite šaltinio ir išvestinių duomenų maišas, duomenų/modelio/aplinkos versijas, pirminio/ir antrinio
darbo ID, baigtines vertinimo metrikas, vertinimo atsakymo struktūrą ir tikėtiną netinkamos
įvesties elgseną. Prognozės nėra garantuotos žymos ar klinikinės rekomendacijos. Dabartinę Studio eigą tikrinkite
atskirai nuo SDK orkestravimo.

Pamokos vertinimo adapteris vykdomas peržiūrėtoje, versijuotoje nuotolinėje aplinkoje,
o ne vietinėje SDK aplinkoje. Patikrinkite ir tinkamas prognozes, ir netaisyklingą
užklausą tikrame įdiegtame adapteryje. Tikėtinas atmetimas – HTTP 400/422,
arba HTTP 424, o modelio klaidos antraštėje nurodomas 400/ar 422. Autentifikavimo
klaida, SDK analizės išimtis arba HTTP 404 po išteklių pašalinimo neįrodo, kad
įvesties sutartis veikia. Prieš išvalydami užfiksuokite atsakymą ir nurodykite
tikslią vertinimo šaltinio maišą, kad vėlesnis vietinis taisymas nebūtų palaikytas tiesioginės patikros sėkme.

Atšaukite nebaigtus darbus, pašalinkite tik autorizuotus testavimo išteklius
ir patikrinkite, ar jie pašalinti. Saugykla, atvaizdai ir žurnalai gali toliau kainuoti net sustabdžius
skaičiavimus. Ištrinkite visą išteklių grupę tik jei ji buvo aiškiai skirta šiam
vykdymui ir jos ištrynimas patvirtintas. Išlaidų tikslas nėra privaloma Azure
sąskaitos riba.

## Traukos užklausų automatizavimas

Anglų kalbos mokymo programos darbo eiga vykdoma keičiant anglų kalbos pamokas, pagalbinius
duomenis, pavyzdžius, pateikimo kodą ir pačias patikras. Tik vertimų keliai
neįtraukiami; parengtas anglų kalbos viktorinų katalogas įtraukiamas aiškiai.

Darbo eiga tikrina Markdown ir vietines nuorodas, viktorinas, naršyklės veikimą, grafų
sąveikas, PDF pateikimą, Python pavyzdžius ir užrašines naujame branduolyje. Atskiri
darbai tikrina R ir Azure SDK sutartis neprisijungę. SDK darbas įdiegia ir
tikrina atskirus ML ir Cosmos profilius bei vykdo Cosmos duomenų pavyzdžių ir
izoliavimo testus be autentifikavimo. Vienas užrakintas Linux/Python 3.13
darbas įdiegia tikrą skaičiuoklių variklį ir išsaugo jo perskaičiavimo bei
atvaizdavimo įrodymus, įskaitant nepavykusių vykdymų ataskaitas.

Darbo eigos sutarčių testai ir kontrolinėmis sumomis prisegtas actionlint tikrina pačią automatizaciją.
Veiksmai naudoja nekintamas versijas, checkout neišsaugo prisijungimo duomenų,
o traukos užklausų teisės yra tik skaitymo. Įprasti traukos užklausų vykdymai negauna Azure
prisijungimo duomenų ir nekuria mokamų debesijos išteklių. Tiesioginės Azure patikros ir autentifikuotos
portalo peržiūros lieka atskirai autorizuojamais priėmimo etapais.

## Užbaigimo įrodymai

Užrašykite interpretatoriaus,/Node,/R,/naršyklės/ir SDK versijas, tikslias komandas, rezultatus, prasmingas
patikras ir likusias kliūtis traukos užklausoje arba tikrinimo ataskaitoje.
Neįtraukite prisijungimo duomenų, privačių paketų URL, konkrečiai prenumeratai skirtos konfigūracijos,
vykdytų užrašinių triukšmo ar generuojamų duomenų rinkinių/ir modelių.

Visoms 20 pamokų turi būti peržiūrėtas praktinės veiklos rezultatas ir aiški tikrinimo
būsena. Neprieinamos R, skaičiuoklių, Studio ar tiesioginės debesijos patikros lieka aiškiai matomos
kaip kliūtys teiginiui, kad visas kursas „veikia visiškai“, net jei vietinis CI patikrinimas sėkmingas.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->