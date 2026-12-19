# Mwongozo wa Usakinishaji

Mwongozo huu utakusaidia kusanidi mazingira yako ili kufanya kazi na mtaala wa Data Science for Beginners.

## Yaliyomo

- [Mahitaji ya Awali](#prerequisites)
- [Chaguo za Kuanza Haraka](#quick-start-options)
- [Usakinishaji kwenye Kompyuta Yako](#local-installation)
- [Thibitisha Usakinishaji Wako](#verify-your-installation)

## Mahitaji ya Awali

Kabla ya kuanza, unapaswa kuwa na:

- Ujuzi wa msingi wa kutumia mstari wa amri/terminali
- Akaunti ya GitHub (bila malipo)
- Muunganisho thabiti wa intaneti kwa usanidi wa awali

## Chaguo za Kuanza Haraka

### Chaguo la 1: GitHub Codespaces

GitHub Codespaces hutoa mashine ya maendeleo katika kivinjari chako. Repositori hii haitoi usanidi maalum wa Dev Container, kwa hiyo kufungua Codespace **hakufanyi** usakinishaji wa vitegemezi vya kozi.

1. Nenda kwenye [repositori](https://github.com/microsoft/Data-Science-For-Beginners)
2. Bofya menyu kunjuzi ya **Code** ili kuifungua
3. Chagua kichupo cha **Codespaces** kwenye menyu
4. Bofya **Create codespace on main**
5. Subiri mazingira yaanzishwe, kisha fuata hatua ya 3 hadi 5 hapa chini katika terminali yake.

Angalia kiwango cha matumizi ya Codespaces kinachoruhusiwa kwa akaunti yako na usimamishe Codespace ukimaliza. Maendeleo kupitia kivinjari ni rahisi, lakini matumizi ya kompyuta yanayozidi kiwango chako yanaweza kutozwa.

### Chaguo la 2: Maendeleo kwenye Kompyuta Yako

Ili kufanya kazi kwenye kompyuta yako mwenyewe, fuata maelekezo ya kina hapa chini.

## Usakinishaji kwenye Kompyuta Yako

### Hatua ya 1: Sakinisha Git

Git inahitajika ili kuunda nakala ya repositori na kufuatilia mabadiliko yako.

**Windows:**

- Pakua kutoka [git-scm.com](https://git-scm.com/download/win)
- Endesha kisakinishi kwa mipangilio chaguomsingi

**macOS:**

- Sakinisha kupitia Homebrew: `brew install git`
- Au pakua kutoka [git-scm.com](https://git-scm.com/download/mac)

**Linux:**

```bash
# Debian/Ubuntu
sudo apt-get update
sudo apt-get install git

# Fedora
sudo dnf install git

# Arch
sudo pacman -S git
```

### Hatua ya 2: Unda Nakala ya Repositori

```bash
# Clone the repository
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# Navigate to the directory
cd Data-Science-For-Beginners
```

### Hatua ya 3: Sakinisha Python na Jupyter

Toleo la msingi la kufundishia linaloweza kutumika tena kwa matokeo sawa ni **CPython 3.13.5**. Wasifu wa vitegemezi vya kozi
pia unaunga mkono Python 3.12 na matoleo ya sasa ya matengenezo ya Python 3.13;
CI huyakagua pamoja na toleo hilo la msingi kwenye Linux na Windows.

**Dokezo la usalama:** 3.13.5 ni toleo la zamani la viraka, si toleo la hivi karibuni
la usalama. Usishushe toleo la mazingira yaliyopo yanayodumishwa ili tu kufuata
masomo. Kwa kazi mpya za kila siku, pendelea toleo la sasa la kiraka cha 3.13 linaloungwa mkono; tumia
mazingira yaliyotengwa ya 3.13.5 unapohitaji kutumia toleo hilo la msingi la kufundishia.
Ukurasa wa [toleo la 3.13.5](https://www.python.org/downloads/release/python-3135/)
unatoa visakinishi vyake rasmi.

Usichanganye vitegemezi vya kozi na mazingira ya zamani ya Python ya mfumo mzima.
Masomo ya Azure Machine Learning yana orodha tofauti ya kukagua mazingira na ruhusa
katika [somo la 19](5-Data-Science-In-Cloud/19-Azure/README.md).

**Windows:**

1. Pakua kisakinishi cha Python 3.13 kinachoungwa mkono kutoka [python.org](https://www.python.org/downloads/), au tumia toleo la msingi lenyewe lililounganishwa hapo juu.
2. Wakati wa usakinishaji, weka tiki kwenye "Add Python to PATH"
3. Thibitisha usakinishaji:

```bash
python --version
```

**macOS:**

```bash
# Homebrew installs a maintained 3.13 patch, not necessarily 3.13.5
brew install python@3.13

# Verify installation
python3.13 --version
```

**Linux:**

```bash
# Check your distribution's existing Python version
python3 --version
```

Ikiwa iko nje ya masafa ya 3.12/3.13 yanayoungwa mkono, sakinisha kikalimani kinachoungwa mkono
kwa kufuata maelekezo ya usambazaji wako au kutumia kidhibiti cha matoleo kilichoidhinishwa.
Usibadilishe Python ya mfumo wa uendeshaji wenyewe. Kwenye macOS/Linux, tumia
amri ya kikalimani kilichothibitishwa (kwa mfano `python3.13`) badala ya `python`
kuunda mazingira pepe hapa chini.

### Hatua ya 4: Sanidi Mazingira ya Python

Inapendekezwa kutumia mazingira pepe ili kutenga vitegemezi.

```bash
# From the repository root, create a virtual environment
python -m venv venv
```

**PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

**Command Prompt:**

```cmd
venv\Scripts\activate.bat
```

**macOS/Linux:**

```bash
source venv/bin/activate
```

Ikiwa shirika lako limezuia uanzishaji kupitia PowerShell, usibadilishe sera yake: tumia `.\venv\Scripts\python.exe` badala ya `python` katika amri zinazofuata.

### Hatua ya 5: Sakinisha Vifurushi vya Python

Sakinisha wasifu wa vitegemezi uliowekwa kwenye repositori katika mazingira yako pepe:

```bash
python -m pip install -r requirements.txt
python -m pip check
```

`requirements.in` huorodhesha vitegemezi vya moja kwa moja; `requirements.txt` hurekodi matoleo yaliyotatuliwa. Weka usanidi wa vifurushi vya shirika lako nje ya repositori hii. Usinakili tokeni au anwani za rejista binafsi kwenye faili za mradi. Masomo ya R yanahitaji usakinishaji tofauti wa R na vifurushi vilivyoorodheshwa katika [mwongozo wao wa usanidi](3-Data-Visualization/R/README.md); kusakinisha vifurushi vya Python hakusakinishi R.

### Hatua ya 6: Sakinisha Node.js na npm (Kwa Programu ya Maswali)

Tumia **Node.js 22.24 au LTS mpya zaidi inayoungwa mkono na kutimiza sharti la `engines` la kila programu**, pamoja na npm. Node inahitajika kwa programu ya maswali, mradi wa wavuti wa taswira na uhamishaji kwenda PDF, si kwa skripti za utangulizi za Python.

**Windows/macOS:**

- Pakua kutoka [nodejs.org](https://nodejs.org/) (toleo la LTS linapendekezwa)
- Endesha kisakinishi

**Linux:**
Fuata [maelekezo rasmi ya usakinishaji wa Node.js](https://nodejs.org/en/download)
kwa usambazaji wako au kidhibiti cha matoleo kilichoidhinishwa. Hakikisha kwamba
toleo lililochaguliwa linatimiza sharti la `engines` la mradi; kifurushi chaguomsingi
cha usambazaji kinaweza kuwa cha zamani. Usiingize maudhui yaliyopakuliwa bila kukaguliwa moja kwa moja kwenye shell yenye ruhusa za juu.

```bash
# Verify installation
node --version
npm --version
```

### Hatua ya 7: Sakinisha Vitegemezi vya Programu ya Maswali

```bash
# Navigate to quiz app directory
cd quiz-app

# Install the exact locked dependencies
npm ci

# Return to root directory
cd ..
```

### Hatua ya 8: Sakinisha Docsify (Si lazima)

Ili kuhudumia nyaraka kwenye kompyuta yako:

```bash
npm install -g docsify-cli
```

Kuhudumia kwenye kompyuta yako si sawa na kufanya kazi bila intaneti: rasilimali za CDN za Docsify, video, viungo vya nje na huduma za wingu bado zinahitaji muunganisho wa mtandao.

## Thibitisha Usakinishaji Wako

### Jaribu Python na Jupyter

```bash
# Activate your virtual environment if not already activated
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Start JupyterLab
jupyter lab
```

Kivinjari chako kinapaswa kufunguka na kuonyesha kiolesura cha Jupyter. Fungua faili ya `.ipynb` ya somo na uchague kernel ya Python ya mazingira pepe. Anzisha upya kernel kabla ya **Run All**. Fuata maelekezo ya somo kuhusu saraka ya kazi: daftari nyingi hupakia data kulingana na saraka zao wenyewe.

Kutoka kwenye saraka kuu ya repositori, thibitisha mifano ya utangulizi:

```bash
python examples/01_hello_world_data_science.py
python examples/02_loading_data.py
python -m unittest discover -s scripts -p "test_*.py"
```

Tazama [VALIDATION.md](VALIDATION.md) kwa mipaka ya uthibitishaji wa daftari za Kiingereza, R, wavuti na wingu. Ukaguzi wa ndani unaofaulu hauthibitishi utendaji wa Azure unaolipiwa.

### Jaribu Programu ya Maswali

```bash
# Navigate to quiz app
cd quiz-app

# Start development server
npm run serve
```

Fungua anwani iliyoonyeshwa na Vite, kwa kawaida `http://localhost:5173`. Ikiwa porti hiyo inatumika, Vite inaweza kuchagua porti nyingine.

### Jaribu Seva ya Nyaraka

```bash
# From the root directory of the repository
docsify serve
```

Nyaraka zinapaswa kupatikana kwenye `http://localhost:3000`.

## Kutumia VS Code

Sakinisha viendelezi vya Python na Jupyter vya VS Code, fungua repositori, na uchague kikalimani kilicho ndani ya `venv`. Unaweza kutumia amri zilezile za usakinishaji kwenye kompyuta yako zilizo hapo juu.

Hakuna usanidi wa `.devcontainer` uliowekwa kwenye repositori. Ukichagua kuunda mmoja, sakinisha wasifu huohuo wa vitegemezi na uuthibitishe kabla ya kuushiriki na darasa; “Reopen in Container” pekee si usanidi kamili wa kozi.

## Hatua Zinazofuata

- Soma [README.md](README.md) kwa muhtasari wa mtaala
- Soma [USAGE.md](USAGE.md) kwa mtiririko wa kazi wa kawaida na mifano
- Angalia [TROUBLESHOOTING.md](TROUBLESHOOTING.md) ukikumbana na matatizo
- Pitia [CONTRIBUTING.md](CONTRIBUTING.md) ikiwa unataka kuchangia

## Kupata Msaada

Ukikumbana na matatizo:

1. Angalia mwongozo wa [TROUBLESHOOTING.md](TROUBLESHOOTING.md) kwa msaada
2. Tafuta katika [GitHub Issues zilizopo](https://github.com/microsoft/Data-Science-For-Beginners/issues)
3. Jiunge na [jumuiya yetu ya Discord](https://aka.ms/ds4beginners/discord)
4. Fungua issue mpya yenye maelezo ya kina kuhusu tatizo lako

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->