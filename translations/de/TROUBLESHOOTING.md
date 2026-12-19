# Leitfaden zur Fehlerbehebung

Dieser Leitfaden bietet Lösungen für häufige Probleme, auf die Sie bei der Arbeit mit dem Lehrplan „Data Science for Beginners“ stoßen können.

## Inhaltsverzeichnis

- [Probleme mit Python und Jupyter](#python-and-jupyter-issues)
- [Probleme mit Paketen und Abhängigkeiten](#package-and-dependency-issues)
- [Probleme mit Jupyter-Notebooks](#jupyter-notebook-issues)
- [Probleme mit der Quiz-Anwendung](#quiz-application-issues)
- [Probleme mit Git und GitHub](#git-and-github-issues)
- [Probleme mit der Docsify-Dokumentation](#docsify-documentation-issues)
- [Probleme mit Daten und Dateien](#data-and-file-issues)
- [Leistungsprobleme](#performance-issues)
- [Weitere Hilfe erhalten](#getting-additional-help)

## Probleme mit Python und Jupyter

### Python nicht gefunden oder falsche Version

**Problem:** `python: command not found` oder falsche Python-Version

**Lösung:**

```bash
# Check Python version
python --version
python3 --version

# If Python 3 is installed as 'python3', create an alias
# On macOS/Linux, add to ~/.bashrc or ~/.zshrc:
alias python=python3
alias pip=pip3

# Or use python3 explicitly
python3 -m pip install jupyter
```

**Lösung für Windows:**

1. Installieren Sie Python erneut von [python.org](https://www.python.org/)
2. Aktivieren Sie während der Installation die Option „Add Python to PATH“
3. Starten Sie Ihr Terminal neu// die Eingabeaufforderung

### Probleme beim Aktivieren der virtuellen Umgebung

**Problem:** Die virtuelle Umgebung lässt sich nicht aktivieren

**Lösung:**

**Windows:**

```powershell
# Activate if your organization's policy permits it
.\venv\Scripts\Activate.ps1

# Otherwise invoke the environment directly; no policy change is needed
.\venv\Scripts\python.exe -m pip check
```

**macOS/Linux:**

```bash
# Source the activation file; it does not need executable permission
source venv/bin/activate
```

**Aktivierung überprüfen:**

```bash
# Your prompt should show (venv)
# Check Python location
python -c "import sys; print(sys.executable)"  # Should point to venv
```

### Probleme mit dem Jupyter-Kernel

**Problem:** „Kernel nicht gefunden“ oder „Kernel stürzt ständig ab“

**Lösung:**

```bash
# Reinstall kernel
python -m ipykernel install --user --name=datascience --display-name="Python (Data Science)"

# Or use the default kernel
python -m ipykernel install --user

# Restart Jupyter
jupyter lab
```

**Problem:** Falsche Python-Version in Jupyter

**Lösung:**

```bash
# Install Jupyter in your virtual environment
source venv/bin/activate  # Activate first
python -m pip install -r requirements.txt

# Register the kernel
python -m ipykernel install --user --name=venv --display-name="Python (venv)"

# In Jupyter, select Kernel -> Change kernel -> Python (venv)
```

## Probleme mit Paketen und Abhängigkeiten

### Importfehler

**Problem:** `ModuleNotFoundError: No module named 'pandas'` (oder anderen Paketen)

**Lösung:**

```bash
# Ensure virtual environment is activated
source venv/bin/activate  # macOS/Linux
venv\Scripts\activate     # Windows

# Install missing package
pip install pandas

# Install all common packages
python -m pip install -r requirements.txt

# Verify installation
python -c "import pandas; print(pandas.__version__)"
```

### Fehler bei der Pip-Installation

**Problem:** `pip install` schlägt aufgrund von Berechtigungsfehlern fehl

**Lösung:**

```bash
# Use --user flag
pip install --user package-name

# Or use virtual environment (recommended)
python -m venv venv
source venv/bin/activate
pip install package-name
```

**Problem:** `pip install` schlägt aufgrund von SSL-Zertifikatsfehlern fehl

**Lösung:**

Überprüfen Sie die Systemuhr, die Proxy-Einstellungen und die Zertifikatskette. Fragen Sie in einem verwalteten Netzwerk Ihre Administratorin oder Ihren Administrator nach der genehmigten Paketkonfiguration und dem CA-Zertifikat. Lassen Sie die Zertifikatsüberprüfung aktiviert; verwenden Sie nicht `--trusted-host` um eine fehlgeschlagene Vertrauensprüfung zu umgehen. Kopieren Sie keine privaten Feed-Adressen oder Zugangsdaten in Kursdateien.

### Konflikte zwischen Paketversionen

**Problem:** Nicht kompatible Paketversionen

**Lösung:**

```bash
# Create fresh virtual environment
python -m venv venv-new
source venv-new/bin/activate  # or venv-new\Scripts\activate on Windows

# Install the course's resolved profile from the repository root
python -m pip install -r requirements.txt
python -m pip check
```

## Probleme mit Jupyter-Notebooks

### Jupyter startet nicht

**Problem:** `jupyter lab` Befehl nicht gefunden

**Lösung:**

```bash
# Install the course environment
python -m pip install -r requirements.txt

# Or use python -m
python -m jupyter lab
```

### Notebook lässt sich nicht laden oder speichern

**Problem:** Fehler beim Laden des Notebooks oder beim Speichern

**Lösung:**

1. Überprüfen Sie die Dateiberechtigungen

```bash
# Make sure you have write permissions
ls -l notebook.ipynb
chmod 644 notebook.ipynb  # If needed
```

2. Überprüfen Sie, ob die Datei beschädigt ist

```bash
# Try opening in text editor to check JSON structure
# Copy content to new notebook if corrupted
```

3. Schließen Sie JupyterLab und öffnen Sie es nach dem Speichern einer Kopie Ihrer Arbeit erneut. Wenn die Datei selbst ungültiges JSON enthält, lässt sich das Problem nicht durch Leeren des Browser-Caches beheben; vergleichen Sie die Datei mit der Version im ursprünglichen Repository, ohne Ihre nicht gespeicherte Arbeit zu überschreiben.

### Zelle wird nicht ausgeführt

**Problem:** Zelle hängt bei „In [*]“ oder die Ausführung dauert ewig

**Lösung:**

1. **Unterbrechen Sie den Kernel**: Klicken Sie auf die Schaltfläche „Unterbrechen“ oder drücken Sie `I, I`
2. **Starten Sie den Kernel neu**: Menü „Kernel“ → „Neu starten“
3. **Überprüfen Sie, ob es Endlosschleifen gibt** in Ihrem Code
4. **Ausgabe löschen**: Zelle → Alle Ausgaben → Löschen

### Diagramme werden nicht angezeigt

**Problem:** `matplotlib` Diagramme werden im Notebook nicht angezeigt

**Lösung:**

```python
# Add magic command at the top of notebook
%matplotlib inline

import matplotlib.pyplot as plt

# Create plot
plt.plot([1, 2, 3, 4])
plt.show()  # Make sure to call show()
```

**Optionale interaktive Diagramme:** Installieren Sie das kompatible `ipympl` Backend in Ihrer Umgebung, bevor Sie die folgende nur für Notebooks geeignete Magic-Funktion verwenden. Für die üblichen Kursprüfungen werden statische Diagramme verwendet; ein interaktives Backend ist dafür nicht erforderlich.

```python
%matplotlib widget
```

## Probleme mit der Quiz-Anwendung

### npm ci schlägt fehl

**Problem:** Fehler bei `npm ci`

**Lösung:**

```bash
# Check the supported Node/npm versions first
node --version
npm --version
cd quiz-app
npm ci
```

Behalten Sie die eingecheckte Lockdatei bei. Löschen Sie sie nicht und verwenden Sie nicht `--legacy-peer-deps` um einen Abhängigkeitskonflikt zu verschleiern. Bei Authentifizierungs- oder Netzwerkfehlern verwenden Sie die von Ihrer Organisation genehmigte Paketkonfiguration. Geben Sie in einer Supportanfrage den genauen Fehler und die Laufzeitversionen an, entfernen Sie jedoch Token und Angaben zu privaten Hosts.

### Quiz-App startet nicht

**Problem:** `npm run serve` schlägt fehl

**Lösung:**

```bash
# Check Node.js version
node --version  # Check quiz-app/package.json engines; Node 22.24 is a course baseline

# Reinstall dependencies
cd quiz-app
npm ci

# Try different port
npm run serve -- --port 5174
```

### Port wird bereits verwendet

**Problem:** Der Standardport der Quiz-App, 5173, wird bereits verwendet.

**Lösung:** Verwenden Sie die von Vite ausgegebene Adresse, das gegebenenfalls einen anderen Port auswählt, oder wählen Sie ausdrücklich einen nicht belegten Port aus. Beenden Sie keine andere Anwendung, nur um einen Port freizugeben.

```bash
# From quiz-app
npm run serve -- --port 5174
```

### Quiz wird nicht geladen oder Seite bleibt leer

**Problem:** Die Quiz-App wird geladen, zeigt aber eine leere Seite

**Lösung:**

1. Überprüfen Sie die Browserkonsole auf Fehler (F12)
2. Leeren Sie den Browser-Cache und löschen Sie die Cookies
3. Versuchen Sie es mit einem anderen Browser
4. Stellen Sie sicher, dass JavaScript aktiviert ist
5. Prüfen Sie, ob Werbeblocker die Funktion beeinträchtigen

```bash
# Rebuild the app
npm run build
npm run serve
```

## Probleme mit Git und GitHub

### Git wird nicht erkannt

**Problem:** `git: command not found`

**Lösung:**

**Windows:**

- Installieren Sie Git von [git-scm.com](https://git-scm.com/)
- Starten Sie das Terminal nach der Installation neu

**macOS:**

> **Hinweis:** Wenn Homebrew noch nicht installiert ist, folgen Sie den Anweisungen unter [https://brew.sh/](https://brew.sh/) um es zuerst zu installieren.

```bash
# Install via Homebrew
brew install git

# Or install Xcode Command Line Tools
xcode-select --install
```

**Linux:**

```bash
sudo apt-get install git  # Debian/Ubuntu
sudo dnf install git      # Fedora
```

### Klonen schlägt fehl

**Problem:** `git clone` schlägt aufgrund von Authentifizierungsfehlern fehl

**Lösung:**

```bash
# Use HTTPS URL
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# If you have 2FA enabled on GitHub, use Personal Access Token
# Create token at: https://github.com/settings/tokens
# Use token as password when prompted
```

### Zugriff verweigert (publickey)

**Problem:** SSH-Schlüsselauthentifizierung schlägt fehl

**Lösung:**

```bash
# Generate SSH key
ssh-keygen -t ed25519 -C "your_email@example.com"

# Add key to ssh-agent
eval "$(ssh-agent -s)"
ssh-add ~/.ssh/id_ed25519

# Add public key to GitHub
# Copy key: cat ~/.ssh/id_ed25519.pub
# Add at: https://github.com/settings/keys
```

## Probleme mit der Docsify-Dokumentation

### Docsify-Befehl nicht gefunden

**Problem:** `docsify: command not found`

**Lösung:**

```bash
# Install globally
npm install -g docsify-cli

# If permission error on macOS/Linux
sudo npm install -g docsify-cli

# Verify installation
docsify --version

# If still not found, add npm global path
# Find npm global path
npm config get prefix

# Add to PATH (add to ~/.bashrc or ~/.zshrc)
export PATH="$PATH:/usr/local/bin"
```

### Dokumentation wird nicht geladen

**Problem:** Docsify stellt die Dokumentation bereit, aber der Inhalt wird nicht geladen

**Lösung:**

```bash
# Ensure you're in the repository root
cd Data-Science-For-Beginners

# Check for index.html
ls index.html

# Serve with specific port
docsify serve --port 3000

# Check browser console for errors (F12)
```

### Bilder werden nicht angezeigt

**Problem:** Bilder werden als defektes Link-Symbol angezeigt

**Lösung:**

1. Überprüfen Sie, ob die Bildpfade relativ sind
2. Stellen Sie sicher, dass die Bilddateien im Repository vorhanden sind
3. Leeren Sie den Browser-Cache
4. Überprüfen Sie, ob die Dateierweiterungen übereinstimmen (Bei manchen Systemen wird zwischen Groß- und Kleinschreibung unterschieden)

## Probleme mit Daten und Dateien

### Fehler: Datei nicht gefunden

**Problem:** `FileNotFoundError` beim Laden von Daten

**Lösung:**

```python
import os

# Check current working directory
print(os.getcwd())

# Use absolute path
data_path = os.path.join(os.getcwd(), 'data', 'filename.csv')
df = pd.read_csv(data_path)

# Or use relative path from notebook location
df = pd.read_csv('../data/filename.csv')

# Verify file exists
print(os.path.exists('data/filename.csv'))
```

### Fehler beim Lesen von CSV-Dateien

**Problem:** Fehler beim Lesen von CSV-Dateien

**Lösung:**

```python
import pandas as pd

# Try different encodings
df = pd.read_csv('file.csv', encoding='utf-8')
# or
df = pd.read_csv('file.csv', encoding='latin-1')
# or
df = pd.read_csv('file.csv', encoding='ISO-8859-1')

# Handle missing values
df = pd.read_csv('file.csv', na_values=['NA', 'N/A', ''])

# Specify delimiter if not comma
df = pd.read_csv('file.csv', delimiter=';')
```

### Speicherfehler bei großen Datensätzen

**Problem:** `MemoryError` beim Laden großer Dateien

**Lösung:**

```python
# Aggregate each chunk without keeping the whole file in memory
chunk_size = 10000
row_count = 0
value_total = 0.0
for chunk in pd.read_csv('large_file.csv', usecols=['value'], chunksize=chunk_size):
    row_count += len(chunk)
    value_total += chunk['value'].sum()
print(f"Rows: {row_count}; total value: {value_total}")

# Or read specific columns only
df = pd.read_csv('file.csv', usecols=['col1', 'col2'])

# Use more efficient data types
df = pd.read_csv('file.csv', dtype={'column_name': 'int32'})
```

## Leistungsprobleme

### Notebook läuft langsam

**Problem:** Notebooks laufen sehr langsam

**Lösung:**

1. **Starten Sie den Kernel neu und löschen Sie die Ausgabe**
   - Kernel → Neu starten und Ausgabe löschen

2. **Schließen Sie nicht verwendete Notebooks**

3. **Optimieren Sie den Code:**

```python
# Use vectorized operations instead of loops
# Bad:
result = []
for x in data:
    result.append(x * 2)

# Good:
result = data * 2  # NumPy/Pandas vectorization
```

4. **Verwenden Sie Stichproben großer Datensätze:**

```python
# Work with sample during development
df_sample = df.sample(n=min(1000, len(df)), random_state=42)
```

### Browser stürzt ab

**Problem:** Der Browser stürzt ab oder reagiert nicht mehr

**Lösung:**

1. Schließen Sie nicht verwendete Tabs
2. Leeren Sie den Browser-Cache
3. Erhöhen Sie den verfügbaren Browserspeicher (Chrome: `chrome://settings/system`)
4. Verwenden Sie stattdessen JupyterLab:

```bash
pip install jupyterlab
jupyter lab
```

## Weitere Hilfe erhalten

### Bevor Sie um Hilfe bitten

1. Lesen Sie diesen Leitfaden zur Fehlerbehebung
2. Suchen Sie in [GitHub-Issues](https://github.com/microsoft/Data-Science-For-Beginners/issues)
3. Lesen Sie [INSTALLATION.md](INSTALLATION.md) und [USAGE.md](USAGE.md)
4. Suchen Sie online nach der Fehlermeldung

### So bitten Sie um Hilfe

Wenn Sie ein Issue erstellen oder um Hilfe bitten, geben Sie Folgendes an:

1. **Betriebssystem**: Windows, macOS oder Linux (welche Distribution)
2. **Python-Version**: Führen Sie `python --version`
3. **Fehlermeldung**: Kopieren Sie die vollständige Fehlermeldung
4. **Schritte zur Reproduktion**: Was Sie unmittelbar vor dem Auftreten des Fehlers getan haben
5. **Was Sie bereits versucht haben**: Lösungen, die Sie bereits ausprobiert haben

**Beispiel:**

```markdown
**Operating System:** Paste your operating system name and version
**Python Version:** Paste the output of `python --version`
**Error Message:** ModuleNotFoundError: No module named 'pandas'
**Steps to Reproduce:**
1. Activated virtual environment
2. Started Jupyter notebook
3. Tried to import pandas

**What I've Tried:**
- Installed the course requirements in the active environment
- Restarted Jupyter
```

### Community-Ressourcen

- **GitHub-Issues**: [Melden Sie einen reproduzierbaren Fehler in einer Lektion oder einem Beispiel](https://github.com/microsoft/Data-Science-For-Beginners/issues/new)
- **Discord**: [Stellen Sie Fragen zum Kurs oder zur Einrichtung im dafür vorgesehenen Kanal](https://aka.ms/foundry/discord)
- **Microsoft Learn**: [Q&A-Foren](https://docs.microsoft.com/answers/)

### Weiterführende Dokumentation

- [INSTALLATION.md](INSTALLATION.md) - Einrichtungsanweisungen
- [USAGE.md](USAGE.md) - Verwendung des Lehrplans
- [CONTRIBUTING.md](CONTRIBUTING.md) - Mitwirken
- [README.md](README.md) - Projektübersicht

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->