# Installasjonsveiledning

Denne veiledningen hjelper deg med å sette opp miljøet ditt for å arbeide med læreplanen Data Science for Beginners.

## Innholdsfortegnelse

- [Forutsetninger](#prerequisites)
- [Hurtigstartalternativer](#quick-start-options)
- [Lokal installasjon](#local-installation)
- [Bekreft installasjonen](#verify-your-installation)

## Forutsetninger

Før du begynner, bør du ha:

- Grunnleggende kjennskap til kommandolinjen/terminalen
- En GitHub-konto (gratis)
- Stabil internettilkobling for det første oppsettet

## Hurtigstartalternativer

### Alternativ 1: GitHub Codespaces

GitHub Codespaces gir deg en utviklingsmaskin i nettleseren. Dette repositoriet inneholder ingen egendefinert Dev Container-konfigurasjon, så når du åpner et Codespace, **installeres ikke** avhengighetene for kurset.

1. Gå til [repositoriet](https://github.com/microsoft/Data-Science-For-Beginners)
2. Klikk på rullegardinmenyen **Code** Klikk på fanen
3. Velg fanen **Codespaces** Klikk på
4. Klikk på **Create codespace on main**
5. Vent til miljøet er klart, og følg deretter trinn 3–5 nedenfor i terminalen.

Sjekk Codespaces-kvoten for kontoen din, og stopp Codespace når du er ferdig. Nettleserbasert utvikling er praktisk, men databehandling utover kvoten kan medføre kostnader.

### Alternativ 2: Lokal utvikling

Hvis du vil arbeide på din egen datamaskin, følger du de detaljerte instruksjonene nedenfor.

## Lokal installasjon

### Trinn 1: Installer Git

Git er nødvendig for å klone repositoriet og holde oversikt over endringene dine.

**Windows:**

- Last ned fra [git-scm.com](https://git-scm.com/download/win)
- Kjør installasjonsprogrammet med standardinnstillingene

**macOS:**

- Installer med Homebrew: `brew install git`
- Eller last ned fra [git-scm.com](https://git-scm.com/download/mac)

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

### Trinn 2: Klon repositoriet

```bash
# Clone the repository
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# Navigate to the directory
cd Data-Science-For-Beginners
```

### Trinn 3: Installer Python og Jupyter

Den reproduserbare grunnversjonen for undervisningen er **CPython 3.13.5**. Avhengighets
profilen for kurset støtter også Python 3.12 og gjeldende vedlikeholdsutgivelser av Python 3.13;
CI tester disse sammen med den nøyaktige grunnversjonen på Linux og Windows.

**Sikkerhetsmerknad:** 3.13.5 er en eldre oppdateringsversjon, ikke den nyeste sikkerhets
utgivelsen. Ikke nedgrader et eksisterende, vedlikeholdt miljø bare for å følge
leksjonene. Bruk helst en nyere, støttet 3.13-oppdateringsversjon til vanlig arbeid; bruk et
isolert 3.13.5-miljø når du skal gjenskape akkurat denne grunnversjonen for undervisningen.
På [utgivelsessiden for 3.13.5](https://www.python.org/downloads/release/python-3135/)
finner du de offisielle installasjonsprogrammene.

Ikke kombiner kursavhengighetene med et gammelt, globalt Python-miljø.
Leksjonene om Azure Machine Learning har et eget miljø og en egen
sjekkliste i [leksjon 19](5-Data-Science-In-Cloud/19-Azure/README.md).

**Windows:**

1. Last ned et støttet Python 3.13-installasjonsprogram fra [python.org](https://www.python.org/downloads/), eller bruk den nøyaktige grunnversjonen som er lenket til ovenfor.
2. Merk av for «Add Python to PATH» under installasjonen
3. Bekreft installasjonen:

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

Hvis det er utenfor det støttede området 3.12/–3.13, installerer du en støttet tolk
ved å følge instruksjonene for distribusjonen din eller bruke en godkjent versjonsbehandler.
Ikke erstatt operativsystemets egen Python. På macOS/og Linux bruker du
kommandoen til den bekreftede tolken (for eksempel `python3.13`) i stedet for `python`
når du oppretter det virtuelle miljøet nedenfor.

### Trinn 4: Sett opp Python-miljøet

Det anbefales å bruke et virtuelt miljø for å holde avhengighetene atskilt.

```bash
# From the repository root, create a virtual environment
python -m venv venv
```

**PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

**Ledetekst:**

```cmd
venv\Scripts\activate.bat
```

**macOS/Linux:**

```bash
source venv/bin/activate
```

Hvis organisasjonen din begrenser aktivering i PowerShell, må du ikke endre policyen: bruk `.\venv\Scripts\python.exe` i stedet for `python` i de påfølgende kommandoene.

### Trinn 5: Installer Python-pakker

Installer den inkluderte avhengighetsprofilen i det virtuelle miljøet:

```bash
python -m pip install -r requirements.txt
python -m pip check
```

`requirements.in` viser de direkte avhengighetene; `requirements.txt` registrerer de fastsatte versjonene. Hold organisasjonens pakkekonfigurasjon utenfor dette repositoriet. Ikke kopier tokener eller private registeradresser til prosjektfiler. R-leksjoner krever en separat R-installasjon og pakkene som er oppført i deres [installasjonsveiledning](3-Data-Visualization/R/README.md); installasjon av Python-pakker installerer ikke R.

### Trinn 6: Installer Node.js og npm (For Quiz App)

Bruk **Node.js 22.24 eller en nyere, støttet LTS-versjon som oppfyller kravene til hver app `engines` krav**, med npm. Node trengs for quizen, visualiseringsnettprosjektet og PDF-eksporten, ikke for de innledende Python-skriptene.

**Windows/macOS:**

- Last ned fra [nodejs.org](https://nodejs.org/) (Anbefalt LTS-versjon)
- Kjør installasjonsprogrammet

**Linux:**
Følg de [offisielle installasjonsinstruksjonene for Node.js](https://nodejs.org/en/download)
for distribusjonen din, eller bruk en godkjent versjonsbehandler. Kontroller at den valgte
versjonen oppfyller prosjektets `engines` krav; standardversjonen i en distribusjon
kan være eldre. Ikke send en nedlasting du ikke har kontrollert, direkte til et privilegert skall.

```bash
# Verify installation
node --version
npm --version
```

### Trinn 7: Installer avhengighetene for Quiz App

```bash
# Navigate to quiz app directory
cd quiz-app

# Install the exact locked dependencies
npm ci

# Return to root directory
cd ..
```

### Trinn 8: Installer Docsify (Valgfritt)

Slik kjører du dokumentasjonen lokalt:

```bash
npm install -g docsify-cli
```

Lokal vertstjeneste er ikke det samme som offline-bruk: Docsifys CDN-ressurser, videoer, eksterne lenker og skytjenester krever fortsatt nettverkstilgang.

## Bekreft installasjonen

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

Nettleseren skal åpne Jupyter-grensesnittet. Åpne en leksjons `.ipynb` fil og velg Python-kjernen i det virtuelle miljøet. Start kjernen på nytt før du velger **Run All**. Følg instruksjonene i leksjonen for arbeidskatalogen: mange notatbøker laster inn data relativt til sin egen katalog.

Bekreft de innledende eksemplene fra roten av repositoriet:

```bash
python examples/01_hello_world_data_science.py
python examples/02_loading_data.py
python -m unittest discover -s scripts -p "test_*.py"
```

Se [VALIDATION.md](VALIDATION.md) for grensene for validering av engelske notatbøker, R, web og sky. En vellykket lokal kontroll validerer ikke betalte Azure-operasjoner.

### Test Quiz-applikasjonen

```bash
# Navigate to quiz app
cd quiz-app

# Start development server
npm run serve
```

Åpne adressen som Vite skriver ut, vanligvis `http://localhost:5173`. Hvis porten er opptatt, kan Vite velge en annen port.

### Test dokumentasjonsserveren

```bash
# From the root directory of the repository
docsify serve
```

Dokumentasjonen skal være tilgjengelig på `http://localhost:3000`.

## Bruke VS Code

Installer VS Codes Python- og Jupyter-utvidelser, åpne repositoriet og velg tolken i `venv`. Du kan bruke de samme kommandoene som for den lokale installasjonen ovenfor.

Det finnes ingen inkludert `.devcontainer` konfigurasjon. Hvis du velger å opprette en, installerer du den samme avhengighetsprofilen og bekrefter den før du deler den med en klasse. «Reopen in Container» alene er ikke et fullstendig kursoppsett.

## Neste trinn

- Utforsk [README.md](README.md) for en oversikt over læreplanen
- Les [USAGE.md](USAGE.md) for vanlige arbeidsflyter og eksempler
- Se i [TROUBLESHOOTING.md](TROUBLESHOOTING.md) hvis du støter på problemer
- Les gjennom [CONTRIBUTING.md](CONTRIBUTING.md) hvis du vil bidra

## Få hjelp

Hvis du støter på problemer:

1. Se i [TROUBLESHOOTING.md](TROUBLESHOOTING.md) veiledningen
2. Søk i eksisterende [GitHub Issues](https://github.com/microsoft/Data-Science-For-Beginners/issues)
3. Bli med i [Discord-fellesskapet vårt](https://aka.ms/ds4beginners/discord)
4. Opprett en ny sak med detaljert informasjon om problemet

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->