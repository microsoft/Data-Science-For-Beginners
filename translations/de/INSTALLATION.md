# Installationshandbuch

Diese Anleitung hilft Ihnen dabei, Ihre Umgebung für die Arbeit mit dem Lehrplan Data Science for Beginners einzurichten.

## Inhaltsverzeichnis

- [Voraussetzungen](#prerequisites)
- [Schnellstartoptionen](#quick-start-options)
- [Lokale Installation](#local-installation)
- [Installation überprüfen](#verify-your-installation)

## Voraussetzungen

Bevor Sie beginnen, benötigen Sie:

- Grundlegende Vertrautheit mit der Befehlszeile/Terminal
- Ein GitHub-Konto (kostenlos)
- Eine stabile Internetverbindung für die Ersteinrichtung

## Schnellstartoptionen

### Option 1: GitHub Codespaces

GitHub Codespaces stellt eine Entwicklungsmaschine in Ihrem Browser bereit. Dieses Repository enthält keine benutzerdefinierte Dev-Container-Konfiguration. Wenn Sie also einen Codespace öffnen, werden die Abhängigkeiten des Kurses **nicht** installiert.

1. Navigieren Sie zum [Repository](https://github.com/microsoft/Data-Science-For-Beginners)
2. Klicken Sie auf das Dropdown-Menü **Code** Dropdown-Menü
3. Wählen Sie den Tab **Codespaces** aus
4. Klicken Sie auf **Codespace auf main erstellen**
5. Warten Sie, bis die Umgebung initialisiert ist, und führen Sie dann die Schritte 3–5 unten in ihrem Terminal aus.

Prüfen Sie das Codespaces-Kontingent Ihres Kontos und beenden Sie den Codespace, wenn Sie fertig sind. Die Entwicklung im Browser ist praktisch, aber Rechenleistung, die Ihr Kontingent überschreitet, kann Kosten verursachen.

### Option 2: Lokale Entwicklung

Wenn Sie auf Ihrem eigenen Computer arbeiten möchten, folgen Sie den ausführlichen Anweisungen weiter unten.

## Lokale Installation

### Schritt 1: Git installieren

Git wird benötigt, um das Repository zu klonen und Ihre Änderungen nachzuverfolgen.

**Windows:**

- Herunterladen von [git-scm.com](https://git-scm.com/download/win)
- Führen Sie das Installationsprogramm mit den Standardeinstellungen aus

**macOS:**

- Installation mit Homebrew: `brew install git`
- Oder herunterladen von [git-scm.com](https://git-scm.com/download/mac)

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

### Schritt 2: Repository klonen

```bash
# Clone the repository
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# Navigate to the directory
cd Data-Science-For-Beginners
```

### Schritt 3: Python und Jupyter installieren

Die reproduzierbare Lehrumgebung basiert auf **CPython 3.13.5**. Das Abhängigkeitsprofil des Kurses
unterstützt außerdem Python 3.12 und aktuelle Wartungsversionen von Python 3.13;
CI prüft diese unter Linux und Windows zusätzlich zur exakten Basisversion.

**Sicherheitshinweis:** 3.13.5 ist eine ältere Patch-Version und nicht die neueste Sicherheitsversion.
Führen Sie kein Downgrade einer bestehenden, gewarteten Umgebung durch, nur um den
Lektionen zu folgen. Verwenden Sie für neue alltägliche Arbeiten vorzugsweise eine
aktuelle unterstützte Patch-Version von 3.13; verwenden Sie eine isolierte 3.13.5-Umgebung, wenn Sie genau diese Lehrumgebung reproduzieren möchten.
Die [Release-Seite von 3.13.5](https://www.python.org/downloads/release/python-3135/)
stellt die offiziellen Installationsprogramme bereit.

Kombinieren Sie die Kursabhängigkeiten nicht mit einer alten globalen Python-Umgebung.
Die Lektionen zu Azure Machine Learning haben eine separate Umgebung und eine
Checkliste zu Berechtigungen in [Lektion 19](5-Data-Science-In-Cloud/19-Azure/README.md).

**Windows:**

1. Laden Sie ein unterstütztes Python-3.13-Installationsprogramm herunter von [python.org](https://www.python.org/downloads/)oder verwenden Sie die oben verlinkte exakte Basisversion.
2. Aktivieren Sie während der Installation die Option „Add Python to PATH“
3. Überprüfen Sie die Installation:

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

Wenn sie außerhalb des unterstützten Bereichs von 3.12/bis 3.13 liegt, installieren Sie einen unterstützten Interpreter
gemäß den Anweisungen Ihrer Distribution oder mit einem zugelassenen Versionsmanager.
Ersetzen Sie nicht das Python der/Betriebssysteme. Verwenden Sie unter macOS und
Linux den Befehl des verifizierten Interpreters (zum Beispiel `python3.13`) anstelle von `python`
um die virtuelle Umgebung weiter unten zu erstellen.

### Schritt 4: Python-Umgebung einrichten

Es wird empfohlen, eine virtuelle Umgebung zu verwenden, damit die Abhängigkeiten isoliert bleiben.

```bash
# From the repository root, create a virtual environment
python -m venv venv
```

**PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

**Eingabeaufforderung:**

```cmd
venv\Scripts\activate.bat
```

**macOS/Linux:**

```bash
source venv/bin/activate
```

Wenn die Aktivierung in PowerShell durch Ihre Organisation eingeschränkt ist, ändern Sie die Richtlinie nicht, sondern verwenden Sie `.\venv\Scripts\python.exe` anstelle von `python` in den folgenden Befehlen.

### Schritt 5: Python-Pakete installieren

Installieren Sie das im Repository enthaltene Abhängigkeitsprofil in Ihrer virtuellen Umgebung:

```bash
python -m pip install -r requirements.txt
python -m pip check
```

`requirements.in` listet die direkten Abhängigkeiten auf; `requirements.txt` hält die aufgelösten Versionen fest. Belassen Sie die Paketkonfiguration Ihrer Organisation außerhalb dieses Repositorys. Kopieren Sie keine Tokens oder Adressen privater Paketregister in Projektdateien. Für R-Lektionen sind eine separate R-Installation und die in ihrer [Einrichtungsanleitung](3-Data-Visualization/R/README.md)aufgeführten Pakete erforderlich; durch die Installation von Python-Paketen wird R nicht installiert.

### Schritt 6: Node.js und npm installieren (für die Quiz-App)

Verwenden Sie **Node.js 22.24 oder eine unterstützte neuere LTS-Version, die die Anforderungen jeder App `engines` erfüllt**, sowie npm. Node wird für das Quiz, das Webprojekt zur Visualisierung und den PDF-Export benötigt, nicht jedoch für die einführenden Python-Skripte.

**Windows/macOS:**

- Herunterladen von [nodejs.org](https://nodejs.org/) (Empfohlene LTS-Version)
- Führen Sie das Installationsprogramm aus

**Linux:**
Folgen Sie den [offiziellen Installationsanweisungen für Node.js](https://nodejs.org/en/download)
für Ihre Distribution oder verwenden Sie einen zugelassenen Versionsmanager. Prüfen Sie, ob die ausgewählte
Version die Projektanforderung `engines` erfüllt; die Standardversion einer Distribution
kann älter sein. Leiten Sie keine ungeprüften Downloads in eine Shell mit erhöhten Berechtigungen weiter.

```bash
# Verify installation
node --version
npm --version
```

### Schritt 7: Abhängigkeiten der Quiz-App installieren

```bash
# Navigate to quiz app directory
cd quiz-app

# Install the exact locked dependencies
npm ci

# Return to root directory
cd ..
```

### Schritt 8: Docsify installieren (Optional)

So stellen Sie die Dokumentation lokal bereit:

```bash
npm install -g docsify-cli
```

Lokales Hosting ist nicht dasselbe wie Offlinebetrieb: Für die CDN-Ressourcen von Docsify, Videos, externe Links und Cloud-Dienste ist weiterhin eine Netzwerkverbindung erforderlich.

## Installation überprüfen

### Python und Jupyter testen

```bash
# Activate your virtual environment if not already activated
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Start JupyterLab
jupyter lab
```

Ihr Browser sollte sich mit der Jupyter-Oberfläche öffnen. Öffnen Sie die `.ipynb` Datei einer Lektion und wählen Sie den Python-Kernel der virtuellen Umgebung aus. Starten Sie den Kernel neu, bevor Sie **Alle ausführen**. befolgen. Halten Sie sich an die Anweisungen der Lektion zum Arbeitsverzeichnis: Viele Notebooks laden Daten relativ zu ihrem eigenen Verzeichnis.

Überprüfen Sie die einführenden Beispiele vom Stammverzeichnis des Repositorys aus:

```bash
python examples/01_hello_world_data_science.py
python examples/02_loading_data.py
python -m unittest discover -s scripts -p "test_*.py"
```

Weitere Informationen finden Sie in [VALIDATION.md](VALIDATION.md) zu den Validierungsgrenzen für das englische Notebook, R, Web und Cloud. Eine erfolgreiche lokale Prüfung validiert keine kostenpflichtigen Azure-Vorgänge.

### Quiz-Anwendung testen

```bash
# Navigate to quiz app
cd quiz-app

# Start development server
npm run serve
```

Öffnen Sie die von Vite ausgegebene Adresse, normalerweise `http://localhost:5173`. Wenn dieser Port belegt ist, kann Vite einen anderen Port auswählen.

### Dokumentationsserver testen

```bash
# From the root directory of the repository
docsify serve
```

Die Dokumentation sollte verfügbar sein unter `http://localhost:3000`.

## VS Code verwenden

Installieren Sie die Python- und Jupyter-Erweiterungen von VS Code, öffnen Sie das Repository und wählen Sie den Interpreter innerhalb von `venv`aus. Sie können dieselben Befehle wie bei der obigen lokalen Installation verwenden.

Es gibt keine enthaltene `.devcontainer` Konfiguration. Wenn Sie eine erstellen möchten, installieren Sie dasselbe Abhängigkeitsprofil und überprüfen Sie es, bevor Sie es mit einer Klasse teilen. „Reopen in Container“ allein ist keine vollständige Kurseinrichtung.

## Nächste Schritte

- Sehen Sie sich die [README.md](README.md) an, um einen Überblick über den Lehrplan zu erhalten
- Lesen Sie [USAGE.md](USAGE.md) für gängige Arbeitsabläufe und Beispiele
- Sehen Sie in [TROUBLESHOOTING.md](TROUBLESHOOTING.md) nach, wenn Probleme auftreten
- Lesen Sie [CONTRIBUTING.md](CONTRIBUTING.md) wenn Sie einen Beitrag leisten möchten

## Hilfe erhalten

Wenn Probleme auftreten:

1. Lesen Sie die Anleitung [TROUBLESHOOTING.md](TROUBLESHOOTING.md) zur Fehlerbehebung
2. Suchen Sie in bestehenden [GitHub-Issues](https://github.com/microsoft/Data-Science-For-Beginners/issues)
3. Treten Sie unserer [Discord-Community](https://aka.ms/ds4beginners/discord)
4. bei oder erstellen Sie ein neues Issue mit ausführlichen Informationen zu Ihrem Problem

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->