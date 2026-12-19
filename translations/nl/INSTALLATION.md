# Installatiehandleiding

Deze handleiding helpt je je omgeving in te stellen om met het curriculum Data Science for Beginners te werken.

## Inhoudsopgave

- [Vereisten](#prerequisites)
- [Opties voor een snelle start](#quick-start-options)
- [Lokale installatie](#local-installation)
- [Je installatie controleren](#verify-your-installation)

## Vereisten

Zorg voordat je begint voor het volgende:

- Basiskennis van de opdrachtregel/terminal
- Een GitHub-account (gratis)
- Een stabiele internetverbinding voor de eerste configuratie

## Opties voor een snelle start

### Optie 1: GitHub Codespaces

GitHub Codespaces biedt een ontwikkelmachine in je browser. Deze repository bevat geen aangepaste Dev Container-configuratie, dus het openen van een Codespace **installeert** de afhankelijkheden van de cursus niet.

1. Ga naar de [repository](https://github.com/microsoft/Data-Science-For-Beginners)
2. Klik op het vervolgkeuzemenu **Code** Selecteer het tabblad
3. Codespaces **Klik op** Wacht tot de omgeving is geïnitialiseerd en voer vervolgens stappen 3–5 hieronder uit in de terminal.
4. Controleer de Codespaces-tegoedlimiet van je account en stop de Codespace wanneer je klaar bent. Ontwikkelen in de browser is handig, maar rekenkracht boven je tegoedlimiet kan kosten met zich meebrengen. **Optie 2: Lokaal ontwikkelen**
5. Volg de gedetailleerde instructies hieronder als je op je eigen computer wilt werken.

Lokale installatie

### Stap 1: Git installeren

Git is nodig om de repository te klonen en je wijzigingen bij te houden.

## Windows

### Download van

Voer het installatieprogramma uit met de standaardinstellingen

**macOS:**

- Installeer via Homebrew: [Of download van](https://git-scm.com/download/win)
- Linux

**Stap 2: De repository klonen:**

- Stap 3: Python en Jupyter installeren `brew install git`
- De reproduceerbare basisconfiguratie voor het lesmateriaal is [CPython 3.13.5](https://git-scm.com/download/mac)

**Het afhankelijkheidsprofiel van de cursus:**

```bash
# Debian/Ubuntu
sudo apt-get update
sudo apt-get install git

# Fedora
sudo dnf install git

# Arch
sudo pacman -S git
```

### ondersteunt ook Python 3.12 en actuele onderhoudsreleases van Python 3.13;

```bash
# Clone the repository
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# Navigate to the directory
cd Data-Science-For-Beginners
```

### CI controleert deze versies naast de exacte basisconfiguratie op Linux en Windows.

Beveiligingsopmerking **3.13.5 is een oudere patchrelease, niet de nieuwste beveiligings**. release. Downgrade een bestaande, onderhouden omgeving niet alleen om de
lessen te volgen. Gebruik voor nieuw dagelijks werk bij voorkeur een actuele, ondersteunde patchversie van 3.13; gebruik een
geïsoleerde 3.13.5-omgeving wanneer je die exacte basisconfiguratie voor het lesmateriaal wilt reproduceren.

**De:** releasepagina van 3.13.5
bevat de officiële installatieprogramma's.
Combineer de afhankelijkheden van de cursus niet met een oude, globale Python-omgeving.
De lessen over Azure Machine Learning hebben een aparte omgeving en een controlelijst voor machtigingen
in [les 19](https://www.python.org/downloads/release/python-3135/)
.

Windows
Download een ondersteund installatieprogramma voor Python 3.13 van
python.org [, of gebruik de hierboven gelinkte exacte basisrelease.](5-Data-Science-In-Cloud/19-Azure/README.md).

**Schakel tijdens de installatie de optie "Add Python to PATH" in:**

1. Controleer de installatie: [macOS](https://www.python.org/downloads/)Linux
2. Als het buiten het ondersteunde bereik van 3.12
3. 3.13 valt, installeer dan een ondersteunde interpreter

```bash
python --version
```

**volgens de instructies van je distributie of met een goedgekeurde versiebeheerder.:**

```bash
# Homebrew installs a maintained 3.13 patch, not necessarily 3.13.5
brew install python@3.13

# Verify installation
python3.13 --version
```

**Vervang de eigen Python-installatie van het besturingssysteem niet. Gebruik op macOS:**

```bash
# Check your distribution's existing Python version
python3 --version
```

Linux de opdracht van de/geverifieerde interpreter
bijvoorbeeld
in plaats van/om hieronder de virtuele omgeving aan te maken.
Stap 4: De Python-omgeving instellen (Het wordt aanbevolen een virtuele omgeving te gebruiken om afhankelijkheden geïsoleerd te houden. `python3.13`) PowerShell `python`
Opdrachtprompt

### macOS

Linux

```bash
# From the repository root, create a virtual environment
python -m venv venv
```

**Als de activering van PowerShell door je organisatie is beperkt, wijzig het beleid dan niet: gebruik:**

```powershell
.\venv\Scripts\Activate.ps1
```

**in plaats van:**

```cmd
venv\Scripts\activate.bat
```

**bij de volgende opdrachten./Stap 5: Python-pakketten installeren:**

```bash
source venv/bin/activate
```

Installeer het vastgelegde afhankelijkheidsprofiel in je virtuele omgeving: `.\venv\Scripts\python.exe` bevat de directe afhankelijkheden; `python` legt de vastgestelde versies vast. Houd de pakketconfiguratie van je organisatie buiten deze repository. Kopieer geen tokens of adressen van privérepositories naar projectbestanden. Voor R-lessen zijn een aparte R-installatie en de pakketten uit hun

### installatiehandleiding

vereist; het installeren van Python-pakketten installeert R niet.

```bash
python -m pip install -r requirements.txt
python -m pip check
```

`requirements.in` Stap 6: Node.js en npm installeren `requirements.txt` voor de Quiz App [Gebruik](3-Data-Visualization/R/README.md)Node.js 22.24 of een ondersteunde nieuwere LTS-versie die voldoet aan de

### vereiste (van elke app, samen met npm. Node is nodig voor de quiz, het webproject voor visualisatie en het exporteren naar PDF, maar niet voor de inleidende Python-scripts.)

Windows **macOS `engines` Download van**, nodejs.org

**De LTS-versie wordt aanbevolen/Voer het installatieprogramma uit:**

- Linux [Volg de](https://nodejs.org/) (officiële installatie-instructies voor Node.js)
- voor je distributie of gebruik een goedgekeurde versiebeheerder. Controleer of de geselecteerde

**versie voldoet aan de:**
vereiste van het project; het standaard [pakket van een distributie kan ouder zijn. Stuur geen niet-gecontroleerde download door naar een shell met verhoogde bevoegdheden.](https://nodejs.org/en/download)
Stap 7: Afhankelijkheden van de Quiz App installeren
Stap 8: Docsify installeren `engines` Optioneel
Om de documentatie lokaal weer te geven:

```bash
# Verify installation
node --version
npm --version
```

### Lokaal hosten is niet hetzelfde als offline werken: de CDN-assets van Docsify, video's, externe links en cloudservices vereisen nog steeds internettoegang.

```bash
# Navigate to quiz app directory
cd quiz-app

# Install the exact locked dependencies
npm ci

# Return to root directory
cd ..
```

### Je installatie controleren (Python en Jupyter testen)

Je browser zou moeten openen met de Jupyter-interface. Open het

```bash
npm install -g docsify-cli
```

bestand van een les en selecteer de Python-kernel van de virtuele omgeving. Start de kernel opnieuw voordat je

## Alles uitvoeren

### Volg de instructies van de les voor de werkmap: veel notebooks laden gegevens relatief aan hun eigen map.

```bash
# Activate your virtual environment if not already activated
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Start JupyterLab
jupyter lab
```

Controleer de inleidende voorbeelden vanuit de hoofdmap van de repository: `.ipynb` Zie **VALIDATION.md**. voor de validatiegrenzen voor het Engelse notebook, R, het web en de cloud. Een geslaagde lokale controle valideert geen betaalde Azure-bewerkingen.

De quizapplicatie testen

```bash
python examples/01_hello_world_data_science.py
python examples/02_loading_data.py
python -m unittest discover -s scripts -p "test_*.py"
```

Open het adres dat Vite weergeeft, meestal [. Als die poort bezet is, kan Vite een andere poort kiezen.](VALIDATION.md) De documentatieserver testen

### De documentatie zou beschikbaar moeten zijn op

```bash
# Navigate to quiz app
cd quiz-app

# Start development server
npm run serve
```

VS Code gebruiken `http://localhost:5173`Installeer de Python- en Jupyter-extensies van VS Code, open de repository en selecteer de interpreter in

### . Je kunt dezelfde opdrachten gebruiken als hierboven voor de lokale installatie.

```bash
# From the root directory of the repository
docsify serve
```

Er is geen `http://localhost:3000`.

## configuratie opgenomen in de repository. Als je er zelf een maakt, installeer dan hetzelfde afhankelijkheidsprofiel en controleer het voordat je het met een klas deelt; alleen "Reopen in Container" is geen volledige configuratie voor de cursus.

Volgende stappen `venv`Bekijk de

README.md `.devcontainer` voor een overzicht van het curriculum

## Lees

- USAGE.md [voor veelvoorkomende workflows en voorbeelden](README.md) Bekijk
- TROUBLESHOOTING.md [als je problemen ondervindt](USAGE.md) Bekijk
- CONTRIBUTING.md [als je wilt bijdragen](TROUBLESHOOTING.md) Hulp krijgen
- Als je problemen ondervindt: [Raadpleeg de handleiding](CONTRIBUTING.md) TROUBLESHOOTING.md

## Zoek in bestaande

GitHub Issues

1. Word lid van onze [Discord-community](TROUBLESHOOTING.md) Maak een nieuw issue aan met gedetailleerde informatie over je probleem.
2. Klik op het tabblad [Codespaces](https://github.com/microsoft/Data-Science-For-Beginners/issues)
3. Create codespace on main [Navigeer naar de](https://aka.ms/ds4beginners/discord)
4. repository

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->