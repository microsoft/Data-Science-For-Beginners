# Ghid de instalare

Acest ghid vă va ajuta să vă configurați mediul pentru a lucra cu programa Data Science for Beginners.

## Cuprins

- [Cerințe preliminare](#prerequisites)
- [Opțiuni de pornire rapidă](#quick-start-options)
- [Instalare locală](#local-installation)
- [Verificarea instalării](#verify-your-installation)

## Cerințe preliminare

Înainte de a începe, ar trebui să aveți:

- Cunoștințe de bază despre linia de comandă/terminal
- Un cont GitHub (gratuit)
- O conexiune stabilă la internet pentru configurarea inițială

## Opțiuni de pornire rapidă

### Opțiunea 1: GitHub Codespaces

GitHub Codespaces oferă un mediu de dezvoltare în browser. Acest depozit nu furnizează o configurație personalizată Dev Container, așadar deschiderea unui Codespace **nu efectuează** instalarea dependențelor cursului.

1. Accesați [depozitul](https://github.com/microsoft/Data-Science-For-Beginners)
2. Faceți clic pe meniul derulant **Code** (Cod)
3. Selectați fila **Codespaces** (Spații de cod)
4. Faceți clic pe **Create codespace on main**
5. Așteptați inițializarea mediului, apoi urmați pașii 3-5 de mai jos în terminalul acestuia.

Verificați limita de utilizare Codespaces a contului și opriți Codespace-ul când ați terminat. Dezvoltarea în browser este comodă, însă utilizarea resurselor de calcul peste limita alocată poate genera costuri.

### Opțiunea 2: Dezvoltare locală

Dacă lucrați pe propriul computer, urmați instrucțiunile detaliate de mai jos.

## Instalare locală

### Pasul 1: Instalați Git

Git este necesar pentru a clona depozitul și a urmări modificările.

**Windows:**

- Descărcați de la [git-scm.com](https://git-scm.com/download/win)
- Rulați programul de instalare cu setările implicite

**macOS:**

- Instalați prin Homebrew: `brew install git`
- Sau descărcați de la [git-scm.com](https://git-scm.com/download/mac)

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

### Pasul 2: Clonați depozitul

```bash
# Clone the repository
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# Navigate to the directory
cd Data-Science-For-Beginners
```

### Pasul 3: Instalați Python și Jupyter

Configurația reproductibilă de bază pentru predare este **CPython 3.13.5**. Profilul de dependențe al cursului
acceptă și Python 3.12, precum și versiunile de mentenanță curente pentru Python 3.13;
CI verifică aceste versiuni, alături de configurația exactă de bază, pe Linux și Windows.

**Notă de securitate:** 3.13.5 este o versiune mai veche, nu cea mai recentă versiune de securitate.
Nu reveniți la o versiune mai veche dacă aveți deja un mediu întreținut.
Pentru utilizarea zilnică, preferați o versiune 3.13 curentă și acceptată; folosiți un
mediu izolat cu 3.13.5 când reproduceți exact configurația de bază pentru predare.
Pagina versiunii [3.13.5](https://www.python.org/downloads/release/python-3135/)
oferă programele oficiale de instalare.

Nu combinați dependențele cursului cu un mediu Python global vechi.
Lecțiile despre Azure Machine Learning au un mediu separat și o listă de verificare a permisiunilor
în [lecția 19](5-Data-Science-In-Cloud/19-Azure/README.md).

**Windows:**

1. Descărcați un program de instalare acceptat pentru Python 3.13 de la [python.org](https://www.python.org/downloads/)sau folosiți versiunea exactă de bază indicată mai sus.
2. În timpul instalării, bifați „Add Python to PATH”
3. Verificați instalarea:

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

Dacă se află în afara intervalului acceptat, de la 3.12 la/3.13, instalați un interpretor acceptat
urmând instrucțiunile distribuției sau folosind un manager de versiuni aprobat.
Nu înlocuiți versiunea de Python a sistemului de operare. Pe macOS/și
comanda interpretorului verificat (de exemplu `python3.13`) în loc de `python`
pentru a crea mai jos mediul virtual.

### Pasul 4: Configurați mediul Python

Se recomandă utilizarea unui mediu virtual pentru a păstra dependențele izolate.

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

Dacă organizația dvs. restricționează activarea PowerShell, nu modificați politica: folosiți `.\venv\Scripts\python.exe` în loc de `python` în comenzile următoare.

### Pasul 5: Instalați pachetele Python

Instalați profilul de dependențe inclus în depozit în mediul virtual:

```bash
python -m pip install -r requirements.txt
python -m pip check
```

`requirements.in` conține dependențele directe; `requirements.txt` înregistrează versiunile rezolvate. Păstrați configurația de pachete a organizației în afara acestui depozit. Nu copiați tokenuri sau adrese ale registrelor private în fișierele proiectului. Lecțiile R necesită o instalare R separată și pachetele indicate în [ghidul de configurare](3-Data-Visualization/R/README.md); instalarea pachetelor Python nu instalează R.

### Pasul 6: Instalați Node.js și npm (Pentru Quiz App)

Folosiți **Node.js 22.24 sau o versiune LTS mai nouă acceptată, care îndeplinește cerința fiecărei aplicații `engines` specifice**, , împreună cu npm. Node este necesar pentru quiz, proiectul web de vizualizare și exportul PDF, nu pentru scripturile Python introductive.

**Windows/macOS:**

- Descărcați de la [nodejs.org](https://nodejs.org/) (Se recomandă versiunea LTS)
- Rulați programul de instalare

**Linux:**
Urmați [instrucțiunile oficiale de instalare Node.js](https://nodejs.org/en/download)
pentru distribuția dvs. sau folosiți un manager de versiuni aprobat. Verificați dacă versiunea selectată
îndeplinește cerința proiectului; versiunea implicită a distribuției `engines` poate fi mai veche. Nu trimiteți prin pipe o descărcare neverificată către un shell cu privilegii.
Nu trimiteți prin pipe o descărcare neverificată către un shell cu privilegii.

```bash
# Verify installation
node --version
npm --version
```

### Pasul 7: Instalați dependențele Quiz App

```bash
# Navigate to quiz app directory
cd quiz-app

# Install the exact locked dependencies
npm ci

# Return to root directory
cd ..
```

### Pasul 8: Instalați Docsify (Opțional)

Pentru a servi documentația local:

```bash
npm install -g docsify-cli
```

Găzduirea locală nu este același lucru cu funcționarea offline: resursele CDN ale Docsify, videoclipurile, linkurile externe și serviciile cloud necesită în continuare acces la rețea.

## Verificarea instalării

### Testați Python și Jupyter

```bash
# Activate your virtual environment if not already activated
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Start JupyterLab
jupyter lab
```

Browserul ar trebui să se deschidă cu interfața Jupyter. Deschideți un `.ipynb` fișier al unei lecții și selectați nucleul Python al mediului virtual. Reporniți nucleul înainte de a **rula tot**. Urmați instrucțiunile lecției privind directorul de lucru: multe notebookuri încarcă datele în raport cu propriul director.

Din rădăcina depozitului, verificați exemplele introductive:

```bash
python examples/01_hello_world_data_science.py
python examples/02_loading_data.py
python -m unittest discover -s scripts -p "test_*.py"
```

Consultați [VALIDATION.md](VALIDATION.md) pentru limitele de validare ale notebookurilor în engleză, R, web și cloud. O verificare locală reușită nu validează operațiunile Azure contra cost.

### Testați aplicația Quiz

```bash
# Navigate to quiz app
cd quiz-app

# Start development server
npm run serve
```

Deschideți adresa afișată de Vite, de obicei `http://localhost:5173`. Dacă portul este ocupat, Vite poate selecta alt port.

### Testați serverul de documentație

```bash
# From the root directory of the repository
docsify serve
```

Documentația ar trebui să fie disponibilă la `http://localhost:3000`.

## Utilizarea VS Code

Instalați extensiile Python și Jupyter pentru VS Code, deschideți depozitul și selectați interpretorul din `venv`. Puteți folosi aceleași comenzi ca la instalarea locală de mai sus.

Nu există o configurație `.devcontainer` inclusă în depozit. Dacă decideți să creați una, instalați același profil de dependențe și verificați-l înainte de a-l distribui clasei; opțiunea „Reopen in Container” nu este suficientă pentru configurarea completă a cursului.

## Pașii următori

- Explorați [README.md](README.md) pentru o prezentare generală a programei
- Citiți [USAGE.md](USAGE.md) pentru fluxuri de lucru și exemple uzuale
- Consultați [TROUBLESHOOTING.md](TROUBLESHOOTING.md) dacă întâmpinați probleme
- Consultați [CONTRIBUTING.md](CONTRIBUTING.md) dacă doriți să contribuiți

## Obținerea ajutorului

Dacă întâmpinați probleme:

1. Consultați ghidul [TROUBLESHOOTING.md](TROUBLESHOOTING.md) de depanare
2. Căutați în [GitHub Issues](https://github.com/microsoft/Data-Science-For-Beginners/issues)
3. Alăturați-vă comunității noastre de pe [Discord](https://aka.ms/ds4beginners/discord)
4. Creați o problemă nouă, oferind informații detaliate despre problema întâmpinată

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->