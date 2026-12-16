# Installationsguide

Den här guiden hjälper dig att konfigurera din miljö för att arbeta med kursen Data Science for Beginners.

## Innehållsförteckning

- [Förkunskaper och krav](#prerequisites)
- [Alternativ för snabbstart](#quick-start-options)
- [Lokal installation](#local-installation)
- [Verifiera installationen](#verify-your-installation)

## Förkunskaper och krav

Innan du börjar bör du ha:

- Grundläggande kunskaper om kommandoraden/terminalen
- Ett GitHub-konto (kostnadsfritt)
- Stabil internetanslutning för den första konfigurationen

## Alternativ för snabbstart

### Alternativ 1: GitHub Codespaces

GitHub Codespaces tillhandahåller en utvecklingsmiljö i webbläsaren. Det här repositoriet innehåller ingen anpassad Dev Container-konfiguration, så när du öppnar en Codespace installeras **inte** kursens beroenden.

1. Gå till [repositoriet](https://github.com/microsoft/Data-Science-For-Beginners)
2. Klicka på rullgardinsmenyn **Code** för att öppna den
3. Välj fliken **Codespaces** i menyn
4. Klicka på **Create codespace on main**
5. Vänta tills miljön har initierats och följ sedan steg 3–5 nedan i dess terminal.

Kontrollera ditt kontos Codespaces-kvot och stoppa din Codespace när du är klar. Webbläsarbaserad utveckling är praktisk, men beräkningsresurser utöver kvoten kan medföra kostnader.

### Alternativ 2: Lokal utveckling

Om du vill arbeta på din egen dator följer du de detaljerade anvisningarna nedan.

## Lokal installation

### Steg 1: Installera Git

Git krävs för att klona repositoriet och spåra dina ändringar.

**Windows:**

- Ladda ner från [git-scm.com](https://git-scm.com/download/win)
- Kör installationsprogrammet med standardinställningarna

**macOS:**

- Installera via Homebrew: `brew install git`
- Eller ladda ner från [git-scm.com](https://git-scm.com/download/mac)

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

### Steg 2: Klona repositoriet

```bash
# Clone the repository
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# Navigate to the directory
cd Data-Science-For-Beginners
```

### Steg 3: Installera Python och Jupyter

Den reproducerbara basversionen för undervisningen är **CPython 3.13.5**. Kursens beroendeprofil
stöder även Python 3.12 och aktuella underhållsversioner av Python 3.13;
CI kontrollerar dessa tillsammans med den exakta basversionen på Linux och Windows.

**Säkerhetsinformation:** 3.13.5 är en äldre patchversion, inte den senaste
säkerhetsversionen. Nedgradera inte en befintlig miljö som underhålls bara för att följa
lektionerna. Välj en aktuell patchversion av 3.13 som stöds för nytt dagligt arbete; använd en
isolerad 3.13.5-miljö när du vill reproducera just den här basversionen för undervisningen.
På [versionssidan för 3.13.5](https://www.python.org/downloads/release/python-3135/)
finns de officiella installationsprogrammen.

Kombinera inte kursens beroenden med en gammal global Python-miljö.
Azure Machine Learning-lektionerna har en separat checklista för miljö och behörigheter
i [lektion 19](5-Data-Science-In-Cloud/19-Azure/README.md).

**Windows:**

1. Ladda ner ett installationsprogram för en Python 3.13-version som stöds från [python.org](https://www.python.org/downloads/), eller använd den exakta basversionen som länkas ovan.
2. Markera "Add Python to PATH" under installationen
3. Verifiera installationen:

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

Om den ligger utanför det stödda versionsintervallet 3.12/3.13, installera en tolk som stöds
enligt distributionens anvisningar eller med en godkänd versionshanterare.
Ersätt inte operativsystemets egen Python. På macOS/Linux använder du
kommandot för den verifierade tolken (till exempel `python3.13`) i stället för `python`
för att skapa den virtuella miljön nedan.

### Steg 4: Konfigurera Python-miljön

Vi rekommenderar att du använder en virtuell miljö för att hålla beroendena isolerade.

```bash
# From the repository root, create a virtual environment
python -m venv venv
```

**PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

**Kommandotolken:**

```cmd
venv\Scripts\activate.bat
```

**macOS/Linux:**

```bash
source venv/bin/activate
```

Om din organisation begränsar aktivering i PowerShell ska du inte ändra dess policy: använd `.\venv\Scripts\python.exe` i stället för `python` i efterföljande kommandon.

### Steg 5: Installera Python-paket

Installera den incheckade beroendeprofilen i din virtuella miljö:

```bash
python -m pip install -r requirements.txt
python -m pip check
```

`requirements.in` listar de direkta beroendena; `requirements.txt` anger de fastställda versionerna. Håll organisationens paketkonfiguration utanför detta repositorium. Kopiera inte token eller adresser till privata register till projektfiler. R-lektionerna kräver en separat R-installation och de paket som anges i deras [installationsguide](3-Data-Visualization/R/README.md); installation av Python-paket installerar inte R.

### Steg 6: Installera Node.js och npm (För quizappen)

Använd **Node.js 22.24 eller en nyare LTS-version som stöds och uppfyller varje apps `engines` krav**, tillsammans med npm. Node behövs för quizet, visualiseringsprojektet för webben och PDF-export, men inte för de inledande Python-skripten.

**Windows/macOS:**

- Ladda ner från [nodejs.org](https://nodejs.org/) (LTS-version rekommenderas)
- Kör installationsprogrammet

**Linux:**
Följ de [officiella installationsanvisningarna för Node.js](https://nodejs.org/en/download)
för din distribution eller en godkänd versionshanterare. Kontrollera att den valda
versionen uppfyller projektets `engines` krav; en distributions standardpaket
kan vara äldre. Skicka inte en ogranskad nedladdning via en pipe till ett skal med utökade behörigheter.

```bash
# Verify installation
node --version
npm --version
```

### Steg 7: Installera quizappens beroenden

```bash
# Navigate to quiz app directory
cd quiz-app

# Install the exact locked dependencies
npm ci

# Return to root directory
cd ..
```

### Steg 8: Installera Docsify (Valfritt)

Så här tillhandahåller du dokumentationen lokalt:

```bash
npm install -g docsify-cli
```

Lokal hosting är inte samma sak som offlineanvändning: Docsifys CDN-resurser, videor, externa länkar och molntjänster behöver fortfarande nätverksåtkomst.

## Verifiera installationen

### Testa Python och Jupyter

```bash
# Activate your virtual environment if not already activated
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Start JupyterLab
jupyter lab
```

Webbläsaren bör öppnas med Jupyters gränssnitt. Öppna en lektions `.ipynb` fil och välj Python-kärnan från den virtuella miljön. Starta om kärnan före **Run All**. Följ lektionens anvisningar för arbetskatalogen: många notebook-filer läser in data relativt till sin egen katalog.

Verifiera de inledande exemplen från repositoriets rotkatalog:

```bash
python examples/01_hello_world_data_science.py
python examples/02_loading_data.py
python -m unittest discover -s scripts -p "test_*.py"
```

Se [VALIDATION.md](VALIDATION.md) för gränserna för validering av engelskspråkiga notebook-filer, R, webb och moln. En godkänd lokal kontroll validerar inte avgiftsbelagda Azure-åtgärder.

### Testa quizappen

```bash
# Navigate to quiz app
cd quiz-app

# Start development server
npm run serve
```

Öppna adressen som Vite visar, normalt `http://localhost:5173`. Om den porten är upptagen kan Vite välja en annan port.

### Testa dokumentationsservern

```bash
# From the root directory of the repository
docsify serve
```

Dokumentationen bör vara tillgänglig på `http://localhost:3000`.

## Använda VS Code

Installera VS Codes Python- och Jupyter-tillägg, öppna repositoriet och välj tolken i `venv`. Du kan använda samma kommandon som vid den lokala installationen ovan.

Det finns ingen incheckad `.devcontainer` konfiguration. Om du väljer att skapa en sådan ska du installera samma beroendeprofil och verifiera den innan du delar den med en klass; enbart ”Reopen in Container” är inte en fullständig kurskonfiguration.

## Nästa steg

- Läs [README.md](README.md) för en översikt över kursen
- Läs [USAGE.md](USAGE.md) för vanliga arbetsflöden och exempel
- Kontrollera [TROUBLESHOOTING.md](TROUBLESHOOTING.md) om du stöter på problem
- Läs [CONTRIBUTING.md](CONTRIBUTING.md) om du vill bidra

## Få hjälp

Om du stöter på problem:

1. Läs guiden [TROUBLESHOOTING.md](TROUBLESHOOTING.md) för felsökning
2. Sök bland befintliga [GitHub Issues](https://github.com/microsoft/Data-Science-For-Beginners/issues)
3. Gå med i vår [Discord-community](https://aka.ms/ds4beginners/discord)
4. Skapa ett nytt ärende med detaljerad information om problemet

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->