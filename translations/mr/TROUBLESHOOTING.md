# समस्या निवारण मार्गदर्शक

Data Science for Beginners अभ्यासक्रमासोबत काम करताना उद्भवू शकणाऱ्या सामान्य समस्यांवरील उपाय या मार्गदर्शकामध्ये दिले आहेत.

## अनुक्रमणिका

- [Python आणि Jupyter मधील समस्या](#python-and-jupyter-issues)
- [पॅकेज आणि अवलंबित्वांशी संबंधित समस्या](#package-and-dependency-issues)
- [Jupyter Notebook मधील समस्या](#jupyter-notebook-issues)
- [क्विझ अनुप्रयोगातील समस्या](#quiz-application-issues)
- [Git आणि GitHub मधील समस्या](#git-and-github-issues)
- [Docsify दस्तऐवजीकरणातील समस्या](#docsify-documentation-issues)
- [डेटा आणि फाइलशी संबंधित समस्या](#data-and-file-issues)
- [कार्यक्षमतेशी संबंधित समस्या](#performance-issues)
- [अतिरिक्त मदत मिळवणे](#getting-additional-help)

## Python आणि Jupyter मधील समस्या

### Python सापडत नाही किंवा चुकीची आवृत्ती आहे

**समस्या:** `python: command not found` किंवा Python ची चुकीची आवृत्ती

**उपाय:**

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

**Windows साठी उपाय:**

1. येथून Python पुन्हा स्थापित करा [python.org](https://www.python.org/)
2. स्थापनेदरम्यान, "Add Python to PATH" निवडा
3. तुमचे टर्मिनल पुन्हा सुरू करा/कमांड प्रॉम्प्ट

### व्हर्च्युअल एन्व्हायर्नमेंट सक्रिय करताना समस्या

**समस्या:** व्हर्च्युअल एन्व्हायर्नमेंट सक्रिय होत नाही

**उपाय:**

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

**सक्रियता पडताळा:**

```bash
# Your prompt should show (venv)
# Check Python location
python -c "import sys; print(sys.executable)"  # Should point to venv
```

### Jupyter कर्नलमधील समस्या

**समस्या:** "Kernel not found" किंवा "Kernel keeps dying"

**उपाय:**

```bash
# Reinstall kernel
python -m ipykernel install --user --name=datascience --display-name="Python (Data Science)"

# Or use the default kernel
python -m ipykernel install --user

# Restart Jupyter
jupyter lab
```

**समस्या:** Jupyter मध्ये Python ची चुकीची आवृत्ती

**उपाय:**

```bash
# Install Jupyter in your virtual environment
source venv/bin/activate  # Activate first
python -m pip install -r requirements.txt

# Register the kernel
python -m ipykernel install --user --name=venv --display-name="Python (venv)"

# In Jupyter, select Kernel -> Change kernel -> Python (venv)
```

## पॅकेज आणि अवलंबित्वांशी संबंधित समस्या

### इम्पोर्ट करताना त्रुटी

**समस्या:** `ModuleNotFoundError: No module named 'pandas'` (किंवा इतर पॅकेजेस)

**उपाय:**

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

### Pip स्थापना अयशस्वी

**समस्या:** `pip install` परवानगीच्या त्रुटींमुळे अयशस्वी होते

**उपाय:**

```bash
# Use --user flag
pip install --user package-name

# Or use virtual environment (recommended)
python -m venv venv
source venv/bin/activate
pip install package-name
```

**समस्या:** `pip install` SSL प्रमाणपत्राच्या त्रुटींमुळे अयशस्वी होते

**उपाय:**

सिस्टमचे घड्याळ, प्रॉक्सी सेटिंग्ज आणि प्रमाणपत्रांची साखळी तपासा. व्यवस्थापित नेटवर्कवर असल्यास, मंजूर पॅकेज कॉन्फिगरेशन आणि CA प्रमाणपत्रासाठी तुमच्या प्रशासकाशी संपर्क साधा. प्रमाणपत्र पडताळणी सुरू ठेवा; अयशस्वी विश्वास-पडताळणी टाळण्यासाठी `--trusted-host` वापरू नका. खाजगी फीडचे पत्ते किंवा क्रेडेन्शियल्स अभ्यासक्रमाच्या फाइल्समध्ये कॉपी करू नका.

### पॅकेज आवृत्त्यांमधील विसंगती

**समस्या:** पॅकेजच्या विसंगत आवृत्त्या

**उपाय:**

```bash
# Create fresh virtual environment
python -m venv venv-new
source venv-new/bin/activate  # or venv-new\Scripts\activate on Windows

# Install the course's resolved profile from the repository root
python -m pip install -r requirements.txt
python -m pip check
```

## Jupyter Notebook मधील समस्या

### Jupyter सुरू होत नाही

**समस्या:** `jupyter lab` कमांड सापडत नाही

**उपाय:**

```bash
# Install the course environment
python -m pip install -r requirements.txt

# Or use python -m
python -m jupyter lab
```

### Notebook लोड किंवा सेव्ह होत नाही

**समस्या:** "Notebook failed to load" किंवा सेव्ह करताना त्रुटी

**उपाय:**

1. फाइलच्या परवानग्या तपासा

```bash
# Make sure you have write permissions
ls -l notebook.ipynb
chmod 644 notebook.ipynb  # If needed
```

2. फाइल खराब झाली आहे का ते तपासा

```bash
# Try opening in text editor to check JSON structure
# Copy content to new notebook if corrupted
```

3. तुमच्या कामाची प्रत सेव्ह केल्यानंतर JupyterLab बंद करून पुन्हा उघडा. फाइलमध्येच अवैध JSON असल्यास, ब्राउझर कॅशे रिकामी केल्याने ती दुरुस्त होणार नाही; तुमचे सेव्ह न केलेले काम अधिलिखित न करता तिची मूळ रिपॉझिटरी आवृत्तीशी तुलना करा.

### सेल कार्यान्वित होत नाही

**समस्या:** सेल "In [*]" मध्ये अडकतो किंवा खूप वेळ घेतो

**उपाय:**

1. **कर्नलमध्ये व्यत्यय आणा**: "Interrupt" बटणावर क्लिक करा किंवा दाबा `I, I`
2. **कर्नल पुन्हा सुरू करा**: Kernel मेनू → Restart
3. **अनंत लूप आहेत का ते तपासा** तुमच्या कोडमध्ये
4. **आउटपुट साफ करा**: Cell → All Output → Clear

### आलेख दिसत नाहीत

**समस्या:** `matplotlib` आलेख नोटबुकमध्ये दिसत नाहीत

**उपाय:**

```python
# Add magic command at the top of notebook
%matplotlib inline

import matplotlib.pyplot as plt

# Create plot
plt.plot([1, 2, 3, 4])
plt.show()  # Make sure to call show()
```

**पर्यायी परस्परसंवादी आलेख:** सुसंगत हे स्थापित करा `ipympl` खालील फक्त-नोटबुक मॅजिक वापरण्यापूर्वी तुमच्या एन्व्हायर्नमेंटमध्ये बॅकएंड. अभ्यासक्रमातील मानक तपासण्यांसाठी स्थिर आलेख वापरले जातात आणि याची आवश्यकता नसते.

```python
%matplotlib widget
```

## क्विझ अनुप्रयोगातील समस्या

### npm ci अयशस्वी होते

**समस्या:** यादरम्यान त्रुटी `npm ci`

**उपाय:**

```bash
# Check the supported Node/npm versions first
node --version
npm --version
cd quiz-app
npm ci
```

रिपॉझिटरीत तपासून समाविष्ट केलेली लॉकफाइल तशीच ठेवा. अवलंबित्वांमधील विसंगती लपवण्यासाठी ती हटवू नका किंवा `--legacy-peer-deps` वापरू नका. त्रुटी प्रमाणीकरणाशी किंवा नेटवर्कशी संबंधित असल्यास, तुमच्या संस्थेची मंजूर पॅकेज सेटअप पद्धत वापरा. मदतीसाठी विनंती करताना अचूक त्रुटी आणि रनटाइम आवृत्त्या द्या; मात्र टोकन्स आणि खाजगी होस्टची माहिती काढून टाका.

### क्विझ अॅप सुरू होत नाही

**समस्या:** `npm run serve` अयशस्वी होते

**उपाय:**

```bash
# Check Node.js version
node --version  # Check quiz-app/package.json engines; Node 22.24 is a course baseline

# Reinstall dependencies
cd quiz-app
npm ci

# Try different port
npm run serve -- --port 5174
```

### पोर्ट आधीच वापरात आहे

**समस्या:** क्विझ अॅपचा डीफॉल्ट पोर्ट, 5173, आधीच वापरात आहे.

**उपाय:** Vite ने दाखवलेला पत्ता वापरा; तो कदाचित दुसरा पोर्ट निवडेल. किंवा स्पष्टपणे वापरात नसलेला पोर्ट निवडा. पोर्ट मोकळा करण्यासाठी असंबंधित अॅप्लिकेशन बंद करू नका.

```bash
# From quiz-app
npm run serve -- --port 5174
```

### क्विझ लोड होत नाही किंवा पृष्ठ रिकामे दिसते

**समस्या:** क्विझ अॅप लोड होते, पण पृष्ठ रिकामे दिसते

**उपाय:**

1. ब्राउझर कन्सोलमध्ये त्रुटी आहेत का ते तपासा (F12)
2. ब्राउझरची कॅशे आणि कुकीज साफ करा
3. दुसरा ब्राउझर वापरून पाहा
4. JavaScript सुरू असल्याची खात्री करा
5. जाहिरात-अवरोधकांमुळे अडथळा येत आहे का ते तपासा

```bash
# Rebuild the app
npm run build
npm run serve
```

## Git आणि GitHub मधील समस्या

### Git ओळखले जात नाही

**समस्या:** `git: command not found`

**उपाय:**

**Windows:**

- येथून Git स्थापित करा [git-scm.com](https://git-scm.com/)
- स्थापनेनंतर टर्मिनल पुन्हा सुरू करा

**macOS:**

> **टीप:** तुमच्याकडे Homebrew स्थापित नसल्यास, ते आधी स्थापित करण्यासाठी [https://brew.sh/](https://brew.sh/) येथील सूचनांचे अनुसरण करा.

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

### क्लोन करणे अयशस्वी होते

**समस्या:** `git clone` प्रमाणीकरणाच्या त्रुटींमुळे अयशस्वी होते

**उपाय:**

```bash
# Use HTTPS URL
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# If you have 2FA enabled on GitHub, use Personal Access Token
# Create token at: https://github.com/settings/tokens
# Use token as password when prompted
```

### परवानगी नाकारली (publickey)

**समस्या:** SSH की प्रमाणीकरण अयशस्वी होते

**उपाय:**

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

## Docsify दस्तऐवजीकरणातील समस्या

### Docsify कमांड सापडत नाही

**समस्या:** `docsify: command not found`

**उपाय:**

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

### दस्तऐवजीकरण लोड होत नाही

**समस्या:** Docsify सर्व्ह करते, पण मजकूर लोड होत नाही

**उपाय:**

```bash
# Ensure you're in the repository root
cd Data-Science-For-Beginners

# Check for index.html
ls index.html

# Serve with specific port
docsify serve --port 3000

# Check browser console for errors (F12)
```

### प्रतिमा दिसत नाहीत

**समस्या:** प्रतिमेऐवजी तुटलेल्या लिंकचे चिन्ह दिसते

**उपाय:**

1. प्रतिमांचे पथ सापेक्ष आहेत याची खात्री करा
2. रिपॉझिटरीमध्ये प्रतिमांच्या फाइल्स आहेत याची खात्री करा
3. ब्राउझरची कॅशे साफ करा
4. फाइलचे एक्स्टेन्शन जुळतात याची खात्री करा (काही सिस्टमवर अक्षरांचे केस महत्त्वाचे असतात)

## डेटा आणि फाइलशी संबंधित समस्या

### फाइल सापडत नसल्याच्या त्रुटी

**समस्या:** `FileNotFoundError` डेटा लोड करताना

**उपाय:**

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

### CSV वाचताना त्रुटी

**समस्या:** CSV फाइल्स वाचताना त्रुटी

**उपाय:**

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

### मोठ्या डेटासेटमुळे मेमरीच्या समस्या

**समस्या:** `MemoryError` मोठ्या फाइल्स लोड करताना

**उपाय:**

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

## कार्यक्षमतेशी संबंधित समस्या

### Notebook ची कार्यक्षमता मंदावणे

**समस्या:** Notebook खूप हळू चालतात

**उपाय:**

1. **कर्नल पुन्हा सुरू करा आणि आउटपुट साफ करा**
   - Kernel → Restart & Clear Output

2. **वापरात नसलेली Notebook बंद करा**

3. **कोड अनुकूलित करा:**

```python
# Use vectorized operations instead of loops
# Bad:
result = []
for x in data:
    result.append(x * 2)

# Good:
result = data * 2  # NumPy/Pandas vectorization
```

4. **मोठ्या डेटासेटचे नमुने वापरा:**

```python
# Work with sample during development
df_sample = df.sample(n=min(1000, len(df)), random_state=42)
```

### ब्राउझर बंद पडतो

**समस्या:** ब्राउझर बंद पडतो किंवा प्रतिसाद देणे थांबवतो

**उपाय:**

1. वापरात नसलेले टॅब बंद करा
2. ब्राउझरची कॅशे साफ करा
3. ब्राउझरची मेमरी वाढवा (Chrome: `chrome://settings/system`)
4. त्याऐवजी JupyterLab वापरा:

```bash
pip install jupyterlab
jupyter lab
```

## अतिरिक्त मदत मिळवणे

### मदत मागण्यापूर्वी

1. हे समस्या निवारण मार्गदर्शक तपासा
2. शोधा [GitHub Issues](https://github.com/microsoft/Data-Science-For-Beginners/issues)
3. पहा [INSTALLATION.md](INSTALLATION.md) आणि [USAGE.md](USAGE.md)
4. त्रुटीचा संदेश ऑनलाइन शोधून पाहा

### मदत कशी मागावी

इश्यू तयार करताना किंवा मदत मागताना, पुढील माहिती द्या:

1. **ऑपरेटिंग सिस्टम**: Windows, macOS किंवा Linux (कोणते वितरण)
2. **Python आवृत्ती**: चालवा `python --version`
3. **त्रुटीचा संदेश**: संपूर्ण त्रुटीचा संदेश कॉपी करा
4. **पुन्हा तयार करण्यासाठीच्या पायऱ्या**: त्रुटी येण्यापूर्वी तुम्ही काय केले
5. **तुम्ही करून पाहिलेले उपाय**: तुम्ही आधीच करून पाहिलेले उपाय

**उदाहरण:**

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

### समुदाय संसाधने

- **GitHub Issues**: [पुन्हा निर्माण करता येणाऱ्या धड्यातील किंवा नमुन्यातील बगची नोंद करा](https://github.com/microsoft/Data-Science-For-Beginners/issues/new)
- **Discord**: [अभ्यासक्रम किंवा सेटअपविषयीचे प्रश्न समर्पित चॅनेलमध्ये विचारा](https://aka.ms/foundry/discord)
- **Microsoft Learn**: [प्रश्नोत्तर मंच](https://docs.microsoft.com/answers/)

### संबंधित दस्तऐवजीकरण

- [INSTALLATION.md](INSTALLATION.md) - सेटअपच्या सूचना
- [USAGE.md](USAGE.md) - अभ्यासक्रम कसा वापरावा
- [CONTRIBUTING.md](CONTRIBUTING.md) - योगदान कसे द्यावे
- [README.md](README.md) - प्रकल्पाचा आढावा

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->