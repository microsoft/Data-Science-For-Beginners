# Pradedantiesiems skirti duomenų mokslo pavyzdžiai

Sveiki atvykę į pavyzdžių katalogą! Šis paprastų, išsamiai komentuotų pavyzdžių rinkinys padės pradėti mokytis duomenų mokslo, net jei esate visiškas pradedantysis.

## 📚 Ką čia rasite

Kiekvienas pavyzdys yra savarankiškas ir jame rasite:

- **Aiškius komentarus** paaiškinančius kiekvieną žingsnį
- **Paprastą, lengvai skaitomą kodą** kuris vienu metu parodo vieną sąvoką
- **Tikrovišką kontekstą** kad suprastumėte, kada ir kodėl taikyti šiuos metodus
- **Numatomą rezultatą** kad žinotumėte, ko tikėtis

## 🚀 Kaip pradėti

### Būtinosios sąlygos

Prieš paleisdami šiuos pavyzdžius įsitikinkite, kad turite:

- Aplinką iš [diegimo vadovo](../INSTALLATION.md): CPython 3.13.5 yra atkuriama mokymosi bazinė versija, taip pat palaikomos Python 3.12 ir prižiūrimos 3.13 pataisų versijos. Prieš pasirinkdami senesnę tikslią pataisų versiją, perskaitykite vadove pateiktą įspėjimą dėl saugumo.
- Pagrindinius įgūdžius, kaip paleisti Python scenarijus

### Reikiamų bibliotekų diegimas

```bash
# From the repository root, with the virtual environment active:
python -m pip install -r requirements.txt
```

### Paleiskite pavyzdžius

Scenarijai susietus duomenų rinkinius randa pagal savo failų vietą, todėl veikia ir iš saugyklos šakninio katalogo, ir iš `examples`. Pavyzdžiui:

```bash
python examples/01_hello_world_data_science.py
python examples/02_loading_data.py
python examples/03_simple_analysis.py
python examples/04_basic_visualization.py --output-dir example-output
python examples/05_real_world_example.py --output-dir example-output
```

Pavyzdys 05 pristabdomas pateikus jame esančius klausimus. Jei norite paleisti be priežiūros, naudokite `--no-pause` atitinkamai sugeneruoja keturias medaus diagramas ir dvi paukščių diagramas; nenurodžius `--output-dir`, vaizdai įrašomi į dabartinį katalogą. Negalima įtraukti sugeneruotų diagramų į saugyklą. Jei naudojate kompiuterį be grafinės sąsajos, prieš paleisdami nustatykite `MPLBACKEND=Agg` savo apvalkale.

Tikėtini kontroliniai rezultatai: 01 pavyzdys pateikia vidurkį **87.60** ir aukščiausią Dianos įvertinimą – **95**; 02 pavyzdys įkelia **443 eilutes ir 13 stulpelių**; 03 pavyzdys nustato, kad **ND** sudaro **33 120 000 svarų** 2012 m. Pavyzdyje 05, naudojant pridėtus duomenis, sunkiausiu paukščiu nustatoma nebylė gulbė, o didžiausią sparnų ilgį turinčiu – plikasis erelis. Tai istoriniai duomenų rinkinio rezultatai, o ne dabartiniai populiacijos ar gamybos įverčiai.

Paleiskite `python -m unittest discover -s scripts -p "test_examples.py"` iš saugyklos šakninio katalogo, kad patikrintumėte scenarijus, darbinius katalogus, nukreiptą išvestį ir sugeneruotus PNG failus.

## 📖 Pavyzdžių apžvalga

### 1. „Hello World“ – duomenų mokslo stiliumi

**Failas:** `01_hello_world_data_science.py`

Jūsų pirmoji duomenų mokslo programa! Sužinokite, kaip:

- Įkelti paprastą duomenų rinkinį
- Parodyti pagrindinę informaciją apie duomenis
- Atspausdinti pirmąją duomenų mokslo išvestį

Puikiai tinka visiškiems pradedantiesiems, norintiems pamatyti, kaip veikia jų pirmoji duomenų mokslo programa.

---

### 2. Duomenų įkėlimas ir tyrinėjimas

**Failas:** `02_loading_data.py`

Išmokite darbo su duomenimis pagrindus:

- Skaityti duomenis iš CSV failų
- Peržiūrėti pirmąsias kelias duomenų rinkinio eilutes
- Gauti pagrindinę duomenų statistiką
- Suprasti duomenų tipus

Tai dažnai yra pirmasis bet kurio duomenų mokslo projekto žingsnis!

---

### 3. Paprasta duomenų analizė

**Failas:** `03_simple_analysis.py`

Atlikite pirmąją duomenų analizę:

- Apskaičiuoti pagrindines statistines reikšmes (vidurkį, medianą, modą)
- Rasti didžiausias ir mažiausias reikšmes
- Suskaičiuoti reikšmių pasikartojimus
- Filtruoti duomenis pagal sąlygas

Sužinokite, kaip atsakyti į paprastus klausimus apie savo duomenis.

---

### 4. Duomenų vizualizavimo pagrindai

**Failas:** `04_basic_visualization.py`

Sukurkite pirmąsias vizualizacijas:

- Sudaryti paprastą stulpelinę diagramą
- Sukurti linijinę diagramą
- Sugeneruoti skritulinę diagramą
- Išsaugoti vizualizacijas kaip vaizdus

Išmokite vizualiai perteikti savo išvadas!

---

### 5. Darbas su realiais duomenimis

**Failas:** `05_real_world_example.py`

Sujunkite viską į vieną visavertį pavyzdį:

- Įkelti realius duomenis iš saugyklos
- Patikrinti trūkstamus duomenis ir paaiškinti tinkamus jų valymo būdus
- Atlikti analizę
- Sukurti prasmingas vizualizacijas
- Padaryti išvadas

Šiame pavyzdyje parodoma visa darbo eiga nuo pradžios iki pabaigos.

---

## 🎯 Kaip naudoti šiuos pavyzdžius

1. **Pradėkite nuo pradžių**: Pavyzdžiai sunumeruoti pagal sudėtingumą. Pradėkite nuo `01_hello_world_data_science.py` ir nuosekliai pereikite prie kitų.

2. **Skaitykite komentarus**: Kiekviename faile pateikiami išsamūs komentarai, paaiškinantys, ką kodas daro ir kodėl. Atidžiai juos perskaitykite!

3. **Eksperimentuokite**: Pabandykite keisti kodą. Kas nutiks, jei pakeisite reikšmę? Sugadinkite ir pataisykite – taip mokomasi!

4. **Paleiskite kodą**: Paleiskite kiekvieną pavyzdį ir stebėkite išvestį. Palyginkite ją su tuo, ko tikėjotės.

5. **Tobulinkite pavyzdį**: Kai suprasite pavyzdį, pabandykite jį papildyti savo idėjomis.

## 💡 Patarimai pradedantiesiems

- **Neskubėkite**: Prieš pereidami prie kito pavyzdžio, skirkite laiko kiekvienam iš jų suprasti
- **Patys surinkite kodą**: Neapsiribokite kopijavimu ir įklijavimu. Rašydami kodą išmoksite ir geriau jį įsiminsite
- **Pasidomėkite nepažįstamomis sąvokomis**: Jei pamatysite ką nors nesuprantamo, paieškokite informacijos internete arba pagrindinėse pamokose
- **Užduokite klausimų**: Prisijunkite prie [specialaus „Discord“ kanalo](https://aka.ms/foundry/discord) jei prireiktų pagalbos
- **Praktikuokitės reguliariai**: Stenkitės kasdien bent šiek tiek programuoti, užuot kartą per savaitę dirbę ilgą laiką

## 🔗 Tolesni žingsniai

Atlikę šiuos pavyzdžius, galėsite:

- Mokytis pagal pagrindinės programos pamokas
- Išbandyti užduotis kiekvienos pamokos aplanke
- Nuodugniau mokytis naudojantis Jupyter bloknotais
- Kurti savo duomenų mokslo projektus

## 📚 Papildomi ištekliai

- [Pagrindinė mokymo programa](../README.md) – visas 20 pamokų kursas
- [Mokytojams](../for-teachers.md) – kaip naudoti šią mokymo programą klasėje
- [„Microsoft Learn“](https://docs.microsoft.com/learn/) – nemokami internetiniai mokymosi ištekliai
- [Python dokumentacija](https://docs.python.org/3/) – oficiali Python nuorodinė medžiaga

## 🤝 Prisidėjimas

Radote klaidą arba turite idėją naujam pavyzdžiui? Kviečiame prisidėti! Žr. [prisidėjimo vadovą](../CONTRIBUTING.md).

---

**Sėkmingo mokymosi! 🎉**

Atminkite: kiekvienas ekspertas kadaise buvo pradedantysis. Ženkite po vieną žingsnį ir nebijokite klysti – klaidos yra mokymosi proceso dalis!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->