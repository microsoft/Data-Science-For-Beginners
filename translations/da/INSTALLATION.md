# Installationsvejledning

Denne vejledning hjælper dig med at konfigurere dit miljø til at arbejde med undervisningsforløbet Data Science for Beginners.

## Indholdsfortegnelse

- [Forudsætninger](#prerequisites)
- [Muligheder for hurtig start](#quick-start-options)
- [Lokal installation](#local-installation)
- [Kontrollér din installation](#verify-your-installation)

## Forudsætninger

Før du begynder, bør du have:

- Grundlæggende kendskab til kommandolinjen/terminalen
- En GitHub-konto (gratis)
- En stabil internetforbindelse til den indledende opsætning

## Muligheder for hurtig start

### Mulighed 1: GitHub Codespaces

GitHub Codespaces stiller en udviklingsmaskine til rådighed i din browser. Dette repository indeholder ikke en tilpasset Dev Container-konfiguration, så når du åbner et Codespace, installeres kursets afhængigheder **ikke** automatisk.

1. Gå til [repositoryet](https://github.com/microsoft/Data-Science-For-Beginners)
2. Klik på rullemenuen **Code** for at åbne den
3. Vælg fanen **Codespaces** i menuen
4. Klik på **Create codespace on main**
5. Vent på, at miljøet initialiseres, og følg derefter trin 3-5 nedenfor i dets terminal.

Kontrollér din kontos Codespaces-kvote, og stop dit Codespace, når du er færdig. Browserbaseret udvikling er praktisk, men beregningsressourcer ud over din kvote kan medføre gebyrer.

### Mulighed 2: Lokal udvikling

Hvis du vil arbejde på din egen computer, skal du følge de detaljerede instruktioner nedenfor.

## Lokal installation

### Trin 1: Installér Git

Git er nødvendigt for at klone repositoryet og holde styr på dine ændringer.

**Windows:**

- Download fra [git-scm.com](https://git-scm.com/download/win)
- Kør installationsprogrammet med standardindstillingerne

**macOS:**

- Installér via Homebrew: `brew install git`
- Eller download fra [git-scm.com](https://git-scm.com/download/mac)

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

### Trin 2: Klon repositoryet

```bash
# Clone the repository
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# Navigate to the directory
cd Data-Science-For-Beginners
```

### Trin 3: Installér Python og Jupyter

Den reproducerbare referenceversion til undervisningen er **CPython 3.13.5**. Kursets afhængighedsprofil
understøtter også Python 3.12 og aktuelle vedligeholdelsesversioner af Python 3.13;
CI kontrollerer disse sammen med den præcise referenceversion på Linux og Windows.

**Sikkerhedsbemærkning:** 3.13.5 er en ældre patchversion, ikke den seneste
sikkerhedsversion. Nedgradér ikke et eksisterende, vedligeholdt miljø alene for at følge
lektionerne. Foretræk en aktuel, understøttet 3.13-patchversion til nyt dagligt arbejde; brug et
isoleret 3.13.5-miljø, når du vil genskabe den præcise referenceversion til undervisningen.
Siden for [3.13.5-udgivelsen](https://www.python.org/downloads/release/python-3135/)
indeholder de officielle installationsprogrammer.

Kombinér ikke kursets afhængigheder med et gammelt globalt Python-miljø.
Lektionerne om Azure Machine Learning har en separat tjekliste for miljø og tilladelser
i [lektion 19](5-Data-Science-In-Cloud/19-Azure/README.md).

**Windows:**

1. Download et understøttet Python 3.13-installationsprogram fra [python.org](https://www.python.org/downloads/), eller brug den præcise referenceversion, der er linket til ovenfor.
2. Markér "Add Python to PATH" under installationen
3. Kontrollér installationen:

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

Hvis den ligger uden for det understøttede 3.12/3.13-interval, skal du installere en understøttet fortolker
ved hjælp af din distributions instruktioner eller en godkendt versionshåndtering.
Erstat ikke operativsystemets egen Python. På macOS/Linux skal du bruge den
kontrollerede fortolkers kommando (for eksempel `python3.13`) i stedet for `python`
til at oprette det virtuelle miljø nedenfor.

### Trin 4: Konfigurér Python-miljøet

Det anbefales at bruge et virtuelt miljø til at holde afhængighederne isoleret.

```bash
# From the repository root, create a virtual environment
python -m venv venv
```

**PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

**Kommandoprompt:**

```cmd
venv\Scripts\activate.bat
```

**macOS/Linux:**

```bash
source venv/bin/activate
```

Hvis din organisation begrænser aktivering i PowerShell, skal du ikke ændre dens politik: Brug `.\venv\Scripts\python.exe` i stedet for `python` i de efterfølgende kommandoer.

### Trin 5: Installér Python-pakker

Installér den indtjekkede afhængighedsprofil i dit virtuelle miljø:

```bash
python -m pip install -r requirements.txt
python -m pip check
```

`requirements.in` angiver de direkte afhængigheder; `requirements.txt` indeholder de fastlagte versioner. Hold din organisations pakkekonfiguration uden for dette repository. Kopiér ikke tokens eller private registry-adresser til projektfiler. R-lektioner kræver en separat R-installation og de pakker, der er angivet i deres [opsætningsvejledning](3-Data-Visualization/R/README.md); installation af Python-pakker installerer ikke R.

### Trin 6: Installér Node.js og npm (Til quizappen)

Brug **Node.js 22.24 eller en nyere understøttet LTS-version, der opfylder hver apps `engines` krav**, sammen med npm. Node er nødvendigt til quizzen, webprojektet til visualisering og PDF-eksport, men ikke til de indledende Python-scripts.

**Windows/macOS:**

- Download fra [nodejs.org](https://nodejs.org/) (LTS-version anbefales)
- Kør installationsprogrammet

**Linux:**
Følg de [officielle installationsinstruktioner for Node.js](https://nodejs.org/en/download)
for din distribution eller en godkendt versionshåndtering. Kontrollér, at den valgte
version opfylder projektets `engines` krav; en distributions standardpakke
kan være ældre. Send ikke et download, der ikke er gennemgået, direkte til en shell med forhøjede rettigheder.

```bash
# Verify installation
node --version
npm --version
```

### Trin 7: Installér quizappens afhængigheder

```bash
# Navigate to quiz app directory
cd quiz-app

# Install the exact locked dependencies
npm ci

# Return to root directory
cd ..
```

### Trin 8: Installér Docsify (Valgfrit)

Sådan serverer du dokumentationen lokalt:

```bash
npm install -g docsify-cli
```

Lokal hosting er ikke det samme som offlinebrug: Docsifys CDN-ressourcer, videoer, eksterne links og cloudtjenester kræver stadig netværksadgang.

## Kontrollér din installation

### Test Python og Jupyter

```bash
# Activate your virtual environment if not already activated
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Start JupyterLab
jupyter lab
```

Din browser bør åbne med Jupyter-grænsefladen. Åbn en lektions `.ipynb` fil, og vælg det virtuelle miljøs Python-kerne. Genstart kernen før **Run All**. Følg lektionens instruktioner om arbejdsmappe: Mange notebooks indlæser data relativt til deres egen mappe.

Kontrollér de indledende eksempler fra repositoryets rodmappe:

```bash
python examples/01_hello_world_data_science.py
python examples/02_loading_data.py
python -m unittest discover -s scripts -p "test_*.py"
```

Se [VALIDATION.md](VALIDATION.md) for afgrænsningerne for validering af engelsksprogede notebooks, R, web og cloud. En vellykket lokal kontrol validerer ikke betalte Azure-operationer.

### Test quizappen

```bash
# Navigate to quiz app
cd quiz-app

# Start development server
npm run serve
```

Åbn den adresse, som Vite viser, normalt `http://localhost:5173`. Hvis porten er optaget, kan Vite vælge en anden port.

### Test dokumentationsserveren

```bash
# From the root directory of the repository
docsify serve
```

Dokumentationen bør være tilgængelig på `http://localhost:3000`.

## Brug af VS Code

Installér VS Codes Python- og Jupyter-udvidelser, åbn repositoryet, og vælg fortolkeren i `venv`. Du kan bruge de samme kommandoer som ved den lokale installation ovenfor.

Der findes ingen indtjekket `.devcontainer` konfiguration. Hvis du vælger at oprette en, skal du installere den samme afhængighedsprofil og kontrollere den, før du deler den med et hold; "Reopen in Container" alene er ikke en komplet kursusopsætning.

## Næste trin

- Udforsk [README.md](README.md) for at få et overblik over undervisningsforløbet
- Læs [USAGE.md](USAGE.md) for almindelige arbejdsgange og eksempler
- Se [TROUBLESHOOTING.md](TROUBLESHOOTING.md) hvis du støder på problemer
- Gennemgå [CONTRIBUTING.md](CONTRIBUTING.md) hvis du vil bidrage

## Få hjælp

Hvis du støder på problemer:

1. Se vejledningen [TROUBLESHOOTING.md](TROUBLESHOOTING.md) for fejlfinding
2. Søg i eksisterende [GitHub Issues](https://github.com/microsoft/Data-Science-For-Beginners/issues)
3. Bliv medlem af vores [Discord-fællesskab](https://aka.ms/ds4beginners/discord)
4. Opret et nyt issue med detaljerede oplysninger om dit problem

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->