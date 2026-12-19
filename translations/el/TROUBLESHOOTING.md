# Οδηγός αντιμετώπισης προβλημάτων

Αυτός ο οδηγός παρέχει λύσεις σε συνηθισμένα προβλήματα που ενδέχεται να αντιμετωπίσετε κατά την εργασία με το πρόγραμμα σπουδών Data Science for Beginners.

## Πίνακας περιεχομένων

- [Προβλήματα με την Python και το Jupyter](#python-and-jupyter-issues)
- [Προβλήματα με πακέτα και εξαρτήσεις](#package-and-dependency-issues)
- [Προβλήματα με τα Jupyter Notebook](#jupyter-notebook-issues)
- [Προβλήματα με την εφαρμογή κουίζ](#quiz-application-issues)
- [Προβλήματα με το Git και το GitHub](#git-and-github-issues)
- [Προβλήματα με την τεκμηρίωση Docsify](#docsify-documentation-issues)
- [Προβλήματα με δεδομένα και αρχεία](#data-and-file-issues)
- [Προβλήματα απόδοσης](#performance-issues)
- [Λήψη πρόσθετης βοήθειας](#getting-additional-help)

## Προβλήματα με την Python και το Jupyter

### Δεν βρέθηκε η Python ή χρησιμοποιείται λάθος έκδοση

**Πρόβλημα:** `python: command not found` ή λάθος έκδοση της Python

**Λύση:**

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

**Λύση για Windows:**

1. Εγκαταστήστε ξανά την Python από [python.org](https://www.python.org/)
2. Κατά την εγκατάσταση, επιλέξτε «Add Python to PATH»
3. Επανεκκινήστε το τερματικό σας/τη γραμμή εντολών

### Προβλήματα ενεργοποίησης εικονικού περιβάλλοντος

**Πρόβλημα:** Το εικονικό περιβάλλον δεν ενεργοποιείται

**Λύση:**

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

**Επαληθεύστε την ενεργοποίηση:**

```bash
# Your prompt should show (venv)
# Check Python location
python -c "import sys; print(sys.executable)"  # Should point to venv
```

### Προβλήματα με τον πυρήνα του Jupyter

**Πρόβλημα:** «Δεν βρέθηκε ο πυρήνας» ή «Ο πυρήνας σταματά συνεχώς να λειτουργεί»

**Λύση:**

```bash
# Reinstall kernel
python -m ipykernel install --user --name=datascience --display-name="Python (Data Science)"

# Or use the default kernel
python -m ipykernel install --user

# Restart Jupyter
jupyter lab
```

**Πρόβλημα:** Λάθος έκδοση της Python στο Jupyter

**Λύση:**

```bash
# Install Jupyter in your virtual environment
source venv/bin/activate  # Activate first
python -m pip install -r requirements.txt

# Register the kernel
python -m ipykernel install --user --name=venv --display-name="Python (venv)"

# In Jupyter, select Kernel -> Change kernel -> Python (venv)
```

## Προβλήματα με πακέτα και εξαρτήσεις

### Σφάλματα εισαγωγής

**Πρόβλημα:** `ModuleNotFoundError: No module named 'pandas'` (ή άλλα πακέτα)

**Λύση:**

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

### Αποτυχίες εγκατάστασης με pip

**Πρόβλημα:** `pip install` αποτυγχάνει λόγω σφαλμάτων δικαιωμάτων

**Λύση:**

```bash
# Use --user flag
pip install --user package-name

# Or use virtual environment (recommended)
python -m venv venv
source venv/bin/activate
pip install package-name
```

**Πρόβλημα:** `pip install` αποτυγχάνει λόγω σφαλμάτων πιστοποιητικού SSL

**Λύση:**

Ελέγξτε το ρολόι του συστήματος, τις ρυθμίσεις διακομιστή μεσολάβησης και την αλυσίδα πιστοποιητικών. Σε διαχειριζόμενο δίκτυο, ζητήστε από τον διαχειριστή σας τις εγκεκριμένες ρυθμίσεις πακέτων και το πιστοποιητικό CA. Διατηρήστε ενεργοποιημένη την επαλήθευση πιστοποιητικών· μην χρησιμοποιείτε `--trusted-host` για να παρακάμψετε έναν αποτυχημένο έλεγχο αξιοπιστίας. Μην αντιγράφετε διευθύνσεις ιδιωτικών τροφοδοσιών ή διαπιστευτήρια σε αρχεία μαθημάτων.

### Συγκρούσεις εκδόσεων πακέτων

**Πρόβλημα:** Μη συμβατές εκδόσεις πακέτων

**Λύση:**

```bash
# Create fresh virtual environment
python -m venv venv-new
source venv-new/bin/activate  # or venv-new\Scripts\activate on Windows

# Install the course's resolved profile from the repository root
python -m pip install -r requirements.txt
python -m pip check
```

## Προβλήματα με τα Jupyter Notebook

### Το Jupyter δεν ξεκινά

**Πρόβλημα:** `jupyter lab` η εντολή δεν βρέθηκε

**Λύση:**

```bash
# Install the course environment
python -m pip install -r requirements.txt

# Or use python -m
python -m jupyter lab
```

### Το Notebook δεν φορτώνεται ή δεν αποθηκεύεται

**Πρόβλημα:** «Αποτυχία φόρτωσης του Notebook» ή σφάλματα αποθήκευσης

**Λύση:**

1. Ελέγξτε τα δικαιώματα του αρχείου

```bash
# Make sure you have write permissions
ls -l notebook.ipynb
chmod 644 notebook.ipynb  # If needed
```

2. Ελέγξτε αν το αρχείο έχει καταστραφεί

```bash
# Try opening in text editor to check JSON structure
# Copy content to new notebook if corrupted
```

3. Κλείστε και ανοίξτε ξανά το JupyterLab αφού αποθηκεύσετε ένα αντίγραφο της εργασίας σας. Αν το ίδιο το αρχείο δεν είναι έγκυρο JSON, η εκκαθάριση της προσωρινής μνήμης του προγράμματος περιήγησης δεν θα το επιδιορθώσει· συγκρίνετέ το με την αρχική έκδοση του αποθετηρίου χωρίς να αντικαταστήσετε την εργασία που δεν έχετε αποθηκεύσει.

### Το κελί δεν εκτελείται

**Πρόβλημα:** Το κελί έχει κολλήσει στο «In [*]» ή εκτελείται για πάντα

**Λύση:**

1. **Διακόψτε τον πυρήνα**: Κάντε κλικ στο κουμπί «Interrupt» ή πατήστε `I, I`
2. **Επανεκκινήστε τον πυρήνα**: Μενού πυρήνα → Επανεκκίνηση
3. **Ελέγξτε για ατέρμονους βρόχους** στον κώδικά σας
4. **Εκκαθαρίστε την έξοδο**: Cell → All Output → Clear

### Τα γραφήματα δεν εμφανίζονται

**Πρόβλημα:** `matplotlib` τα γραφήματα δεν εμφανίζονται στο notebook

**Λύση:**

```python
# Add magic command at the top of notebook
%matplotlib inline

import matplotlib.pyplot as plt

# Create plot
plt.plot([1, 2, 3, 4])
plt.show()  # Make sure to call show()
```

**Προαιρετικά διαδραστικά γραφήματα:** εγκαταστήστε το συμβατό `ipympl` backend στο περιβάλλον σας πριν χρησιμοποιήσετε την παρακάτω εντολή magic, η οποία λειτουργεί μόνο σε notebook. Οι συνήθεις έλεγχοι του μαθήματος χρησιμοποιούν στατικά γραφήματα και δεν το απαιτούν.

```python
%matplotlib widget
```

## Προβλήματα με την εφαρμογή κουίζ

### Αποτυχία του npm ci

**Πρόβλημα:** Σφάλματα κατά την εκτέλεση του `npm ci`

**Λύση:**

```bash
# Check the supported Node/npm versions first
node --version
npm --version
cd quiz-app
npm ci
```

Διατηρήστε το αρχείο κλειδώματος που βρίσκεται στο αποθετήριο. Μην το διαγράφετε και μην χρησιμοποιείτε `--legacy-peer-deps` για να αποκρύψετε μια σύγκρουση εξαρτήσεων. Αν το σφάλμα σχετίζεται με τον έλεγχο ταυτότητας ή το δίκτυο, χρησιμοποιήστε την εγκεκριμένη ρύθμιση πακέτων του οργανισμού σας. Συμπεριλάβετε στο αίτημα υποστήριξης το ακριβές σφάλμα και τις εκδόσεις του περιβάλλοντος εκτέλεσης, αλλά αφαιρέστε τα διακριτικά και τα στοιχεία ιδιωτικών κεντρικών υπολογιστών.

### Η εφαρμογή κουίζ δεν ξεκινά

**Πρόβλημα:** `npm run serve` αποτυγχάνει

**Λύση:**

```bash
# Check Node.js version
node --version  # Check quiz-app/package.json engines; Node 22.24 is a course baseline

# Reinstall dependencies
cd quiz-app
npm ci

# Try different port
npm run serve -- --port 5174
```

### Η θύρα χρησιμοποιείται ήδη

**Πρόβλημα:** Η προεπιλεγμένη θύρα της εφαρμογής κουίζ, 5173, χρησιμοποιείται ήδη.

**Λύση:** Χρησιμοποιήστε τη διεύθυνση που εμφανίζει το Vite, το οποίο μπορεί να επιλέξει άλλη θύρα, ή επιλέξτε ρητά μια μη χρησιμοποιούμενη θύρα. Μην τερματίζετε μια άσχετη εφαρμογή απλώς και μόνο για να ελευθερώσετε μια θύρα.

```bash
# From quiz-app
npm run serve -- --port 5174
```

### Το κουίζ δεν φορτώνεται ή εμφανίζεται κενή σελίδα

**Πρόβλημα:** Η εφαρμογή κουίζ φορτώνεται, αλλά εμφανίζεται κενή σελίδα

**Λύση:**

1. Ελέγξτε την κονσόλα του προγράμματος περιήγησης για σφάλματα (F12)
2. Εκκαθαρίστε την προσωρινή μνήμη και τα cookie του προγράμματος περιήγησης
3. Δοκιμάστε άλλο πρόγραμμα περιήγησης
4. Βεβαιωθείτε ότι η JavaScript είναι ενεργοποιημένη
5. Ελέγξτε αν παρεμβαίνουν προγράμματα αποκλεισμού διαφημίσεων

```bash
# Rebuild the app
npm run build
npm run serve
```

## Προβλήματα με το Git και το GitHub

### Το Git δεν αναγνωρίζεται

**Πρόβλημα:** `git: command not found`

**Λύση:**

**Windows:**

- Εγκαταστήστε το Git από [git-scm.com](https://git-scm.com/)
- Επανεκκινήστε το τερματικό μετά την εγκατάσταση

**macOS:**

> **Σημείωση:** Αν δεν έχετε εγκαταστήσει το Homebrew, ακολουθήστε τις οδηγίες στη διεύθυνση [https://brew.sh/](https://brew.sh/) για να το εγκαταστήσετε πρώτα.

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

### Αποτυχία κλωνοποίησης

**Πρόβλημα:** `git clone` αποτυγχάνει λόγω σφαλμάτων ελέγχου ταυτότητας

**Λύση:**

```bash
# Use HTTPS URL
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# If you have 2FA enabled on GitHub, use Personal Access Token
# Create token at: https://github.com/settings/tokens
# Use token as password when prompted
```

### Απαγόρευση πρόσβασης (publickey)

**Πρόβλημα:** Αποτυχία ελέγχου ταυτότητας με κλειδί SSH

**Λύση:**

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

## Προβλήματα με την τεκμηρίωση Docsify

### Δεν βρέθηκε η εντολή Docsify

**Πρόβλημα:** `docsify: command not found`

**Λύση:**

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

### Η τεκμηρίωση δεν φορτώνεται

**Πρόβλημα:** Το Docsify λειτουργεί, αλλά το περιεχόμενο δεν φορτώνεται

**Λύση:**

```bash
# Ensure you're in the repository root
cd Data-Science-For-Beginners

# Check for index.html
ls index.html

# Serve with specific port
docsify serve --port 3000

# Check browser console for errors (F12)
```

### Οι εικόνες δεν εμφανίζονται

**Πρόβλημα:** Οι εικόνες εμφανίζουν εικονίδιο κατεστραμμένου συνδέσμου

**Λύση:**

1. Ελέγξτε ότι οι διαδρομές των εικόνων είναι σχετικές
2. Βεβαιωθείτε ότι τα αρχεία εικόνων υπάρχουν στο αποθετήριο
3. Εκκαθαρίστε την προσωρινή μνήμη του προγράμματος περιήγησης
4. Βεβαιωθείτε ότι οι επεκτάσεις των αρχείων αντιστοιχούν (η διάκριση πεζών-κεφαλαίων ισχύει σε ορισμένα συστήματα)

## Προβλήματα με δεδομένα και αρχεία

### Σφάλματα μη εύρεσης αρχείου

**Πρόβλημα:** `FileNotFoundError` κατά τη φόρτωση δεδομένων

**Λύση:**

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

### Σφάλματα ανάγνωσης CSV

**Πρόβλημα:** Σφάλματα κατά την ανάγνωση αρχείων CSV

**Λύση:**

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

### Σφάλματα μνήμης με μεγάλα σύνολα δεδομένων

**Πρόβλημα:** `MemoryError` κατά τη φόρτωση μεγάλων αρχείων

**Λύση:**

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

## Προβλήματα απόδοσης

### Αργή απόδοση του Notebook

**Πρόβλημα:** Τα notebook εκτελούνται πολύ αργά

**Λύση:**

1. **Επανεκκινήστε τον πυρήνα και εκκαθαρίστε την έξοδο**
   - Kernel → Restart & Clear Output

2. **Κλείστε τα notebook που δεν χρησιμοποιείτε**

3. **Βελτιστοποιήστε τον κώδικα:**

```python
# Use vectorized operations instead of loops
# Bad:
result = []
for x in data:
    result.append(x * 2)

# Good:
result = data * 2  # NumPy/Pandas vectorization
```

4. **Χρησιμοποιήστε δείγματα μεγάλων συνόλων δεδομένων:**

```python
# Work with sample during development
df_sample = df.sample(n=min(1000, len(df)), random_state=42)
```

### Κατάρρευση του προγράμματος περιήγησης

**Πρόβλημα:** Το πρόγραμμα περιήγησης καταρρέει ή δεν ανταποκρίνεται

**Λύση:**

1. Κλείστε τις καρτέλες που δεν χρησιμοποιείτε
2. Εκκαθαρίστε την προσωρινή μνήμη του προγράμματος περιήγησης
3. Αυξήστε τη μνήμη του προγράμματος περιήγησης (Chrome: `chrome://settings/system`)
4. Χρησιμοποιήστε το JupyterLab αντί γι' αυτό:

```bash
pip install jupyterlab
jupyter lab
```

## Λήψη πρόσθετης βοήθειας

### Πριν ζητήσετε βοήθεια

1. Ελέγξτε αυτόν τον οδηγό αντιμετώπισης προβλημάτων
2. Αναζητήστε στα [GitHub Issues](https://github.com/microsoft/Data-Science-For-Beginners/issues)
3. Δείτε τα αρχεία [INSTALLATION.md](INSTALLATION.md) και [USAGE.md](USAGE.md)
4. Δοκιμάστε να αναζητήσετε το μήνυμα σφάλματος στο διαδίκτυο

### Πώς να ζητήσετε βοήθεια

Όταν δημιουργείτε ένα issue ή ζητάτε βοήθεια, συμπεριλάβετε:

1. **Λειτουργικό σύστημα**: Windows, macOS ή Linux (ποια διανομή)
2. **Έκδοση Python**: Εκτελέστε την εντολή `python --version`
3. **Μήνυμα σφάλματος**: Αντιγράψτε ολόκληρο το μήνυμα σφάλματος
4. **Βήματα για την αναπαραγωγή**: Τι κάνατε πριν εμφανιστεί το σφάλμα
5. **Τι έχετε δοκιμάσει**: Λύσεις που έχετε ήδη δοκιμάσει

**Παράδειγμα:**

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

### Πόροι κοινότητας

- **GitHub Issues**: [Αναφέρετε ένα σφάλμα σε μάθημα ή δείγμα που μπορεί να αναπαραχθεί](https://github.com/microsoft/Data-Science-For-Beginners/issues/new)
- **Discord**: [Υποβάλετε ερωτήσεις για το μάθημα ή τη ρύθμιση στο ειδικό κανάλι](https://aka.ms/foundry/discord)
- **Microsoft Learn**: [Φόρουμ ερωτήσεων και απαντήσεων](https://docs.microsoft.com/answers/)

### Σχετική τεκμηρίωση

- [INSTALLATION.md](INSTALLATION.md) - Οδηγίες εγκατάστασης
- [USAGE.md](USAGE.md) - Πώς να χρησιμοποιήσετε το πρόγραμμα σπουδών
- [CONTRIBUTING.md](CONTRIBUTING.md) - Πώς να συνεισφέρετε
- [README.md](README.md) - Επισκόπηση του έργου

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Αποποίηση ευθυνών**:
Αυτό το έγγραφο έχει μεταφραστεί χρησιμοποιώντας την υπηρεσία μετάφρασης με τεχνητή νοημοσύνη [Co-op Translator](https://github.com/Azure/co-op-translator). Ενώ επιδιώκουμε την ακρίβεια, παρακαλούμε να έχετε υπόψη ότι οι αυτοματοποιημένες μεταφράσεις ενδέχεται να περιέχουν λάθη ή ανακρίβειες. Το πρωτότυπο έγγραφο στη μητρική του γλώσσα πρέπει να θεωρείται η αυθεντική πηγή. Για κρίσιμες πληροφορίες, συνιστάται επαγγελματική ανθρώπινη μετάφραση. Δεν φέρουμε ευθύνη για τυχόν παρεξηγήσεις ή λανθασμένες ερμηνείες που προκύπτουν από τη χρήση αυτής της μετάφρασης.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->