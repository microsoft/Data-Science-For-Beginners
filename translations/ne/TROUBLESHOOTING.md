# समस्या समाधान मार्गदर्शिका

यो मार्गदर्शिकाले Data Science for Beginners पाठ्यक्रमसँग काम गर्दा सामना हुन सक्ने सामान्य समस्याहरूका समाधानहरू प्रदान गर्छ।

## विषयसूची

- [Python र Jupyter सम्बन्धी समस्याहरू](#python-and-jupyter-issues)
- [प्याकेज र निर्भरता सम्बन्धी समस्याहरू](#package-and-dependency-issues)
- [Jupyter Notebook सम्बन्धी समस्याहरू](#jupyter-notebook-issues)
- [क्विज अनुप्रयोग सम्बन्धी समस्याहरू](#quiz-application-issues)
- [Git र GitHub सम्बन्धी समस्याहरू](#git-and-github-issues)
- [Docsify कागजात सम्बन्धी समस्याहरू](#docsify-documentation-issues)
- [डेटा र फाइल सम्बन्धी समस्याहरू](#data-and-file-issues)
- [कार्यक्षमता सम्बन्धी समस्याहरू](#performance-issues)
- [थप सहायता प्राप्त गर्ने](#getting-additional-help)

## Python र Jupyter सम्बन्धी समस्याहरू

### Python फेला नपरेको वा गलत संस्करण

**समस्या:** `python: command not found` वा गलत Python संस्करण

**समाधान:**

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

**Windows समाधान:**

1. Python लाई यहाँबाट पुनः स्थापना गर्नुहोस् [python.org](https://www.python.org/)
2. स्थापनाको क्रममा, “Add Python to PATH” चयन गर्नुहोस्
3. आफ्नो टर्मिनल पुनः सुरु गर्नुहोस्/कमाण्ड प्रम्प्ट

### भर्चुअल वातावरण सक्रिय गर्ने समस्या

**समस्या:** भर्चुअल वातावरण सक्रिय हुँदैन

**समाधान:**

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

**सक्रिय भएको पुष्टि गर्नुहोस्:**

```bash
# Your prompt should show (venv)
# Check Python location
python -c "import sys; print(sys.executable)"  # Should point to venv
```

### Jupyter कर्नेल सम्बन्धी समस्याहरू

**समस्या:** “कर्नेल फेला परेन” वा “कर्नेल बारम्बार बन्द भइरहेको छ”

**समाधान:**

```bash
# Reinstall kernel
python -m ipykernel install --user --name=datascience --display-name="Python (Data Science)"

# Or use the default kernel
python -m ipykernel install --user

# Restart Jupyter
jupyter lab
```

**समस्या:** Jupyter मा गलत Python संस्करण

**समाधान:**

```bash
# Install Jupyter in your virtual environment
source venv/bin/activate  # Activate first
python -m pip install -r requirements.txt

# Register the kernel
python -m ipykernel install --user --name=venv --display-name="Python (venv)"

# In Jupyter, select Kernel -> Change kernel -> Python (venv)
```

## प्याकेज र निर्भरता सम्बन्धी समस्याहरू

### आयातसम्बन्धी त्रुटिहरू

**समस्या:** `ModuleNotFoundError: No module named 'pandas'` (वा अन्य प्याकेजहरू)

**समाधान:**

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

### Pip स्थापना असफल

**समस्या:** `pip install` अनुमतिसम्बन्धी त्रुटिहरू आउँछन्

**समाधान:**

```bash
# Use --user flag
pip install --user package-name

# Or use virtual environment (recommended)
python -m venv venv
source venv/bin/activate
pip install package-name
```

**समस्या:** `pip install` SSL प्रमाणपत्रसम्बन्धी त्रुटिहरू आउँछन्

**समाधान:**

प्रणालीको घडी, प्रोक्सी सेटिङहरू र प्रमाणपत्र शृङ्खला जाँच गर्नुहोस्। व्यवस्थापन गरिएको नेटवर्कमा हुनुहुन्छ भने, स्वीकृत प्याकेज कन्फिगरेसन र CA प्रमाणपत्रका लागि आफ्नो प्रशासकलाई सोध्नुहोस्। प्रमाणपत्र प्रमाणीकरण सक्षम राख्नुहोस्; असफल विश्वास जाँचलाई छल्न `--trusted-host` प्रयोग नगर्नुहोस्। निजी फिडका ठेगाना वा प्रमाणहरू पाठ्यक्रमका फाइलहरूमा प्रतिलिपि नगर्नुहोस्।

### प्याकेज संस्करणहरूबीचको द्वन्द्व

**समस्या:** एकअर्कासँग नमिल्ने प्याकेज संस्करणहरू

**समाधान:**

```bash
# Create fresh virtual environment
python -m venv venv-new
source venv-new/bin/activate  # or venv-new\Scripts\activate on Windows

# Install the course's resolved profile from the repository root
python -m pip install -r requirements.txt
python -m pip check
```

## Jupyter Notebook सम्बन्धी समस्याहरू

### Jupyter सुरु हुँदैन

**समस्या:** `jupyter lab` कमाण्ड फेला परेन

**समाधान:**

```bash
# Install the course environment
python -m pip install -r requirements.txt

# Or use python -m
python -m jupyter lab
```

### Notebook लोड वा सेभ हुँदैन

**समस्या:** “Notebook लोड गर्न असफल भयो” वा सेभसम्बन्धी त्रुटिहरू

**समाधान:**

1. फाइलका अनुमतिहरू जाँच गर्नुहोस्

```bash
# Make sure you have write permissions
ls -l notebook.ipynb
chmod 644 notebook.ipynb  # If needed
```

2. फाइल बिग्रिएको छ कि जाँच गर्नुहोस्

```bash
# Try opening in text editor to check JSON structure
# Copy content to new notebook if corrupted
```

3. आफ्नो कामको प्रतिलिपि सेभ गरेपछि JupyterLab बन्द गरेर पुनः खोल्नुहोस्। फाइल नै अमान्य JSON छ भने, ब्राउजरको क्यास खाली गर्दा समस्या समाधान हुँदैन; सेभ नगरिएको काममाथि लेख्नबाट जोगिँदै मूल रिपोजिटरी संस्करणसँग तुलना गर्नुहोस्।

### सेल कार्यान्वयन हुँदैन

**समस्या:** सेल “In [*]” मा अड्किएको छ वा निकै समय लाग्छ

**समाधान:**

1. **कर्नेल रोक्नुहोस्**: “Interrupt” बटनमा क्लिक गर्नुहोस् वा थिच्नुहोस् `I, I`
2. **कर्नेल पुनः सुरु गर्नुहोस्**: कर्नेल मेनु → पुनः सुरु गर्नुहोस्
3. **अनन्त लूपहरू छन् कि जाँच गर्नुहोस्** आफ्नो कोडमा
4. **आउटपुट खाली गर्नुहोस्**: सेल → सबै आउटपुट → खाली गर्नुहोस्

### प्लटहरू देखिँदैनन्

**समस्या:** `matplotlib` Notebook मा प्लटहरू देखिँदैनन्

**समाधान:**

```python
# Add magic command at the top of notebook
%matplotlib inline

import matplotlib.pyplot as plt

# Create plot
plt.plot([1, 2, 3, 4])
plt.show()  # Make sure to call show()
```

**वैकल्पिक अन्तरक्रियात्मक प्लटहरू:** निम्न Notebook-मात्र लागू हुने म्याजिक प्रयोग गर्नुअघि आफ्नो वातावरणमा उपयुक्त `ipympl` ब्याकएन्ड स्थापना गर्नुहोस्। पाठ्यक्रमका सामान्य जाँचहरूले स्थिर प्लटहरू प्रयोग गर्छन् र यसका लागि यो आवश्यक पर्दैन।

```python
%matplotlib widget
```

## क्विज अनुप्रयोग सम्बन्धी समस्याहरू

### npm ci असफल

**समस्या:** यस क्रममा त्रुटिहरू `npm ci`

**समाधान:**

```bash
# Check the supported Node/npm versions first
node --version
npm --version
cd quiz-app
npm ci
```

रिपोजिटरीमा समावेश गरिएको lockfile जस्ताको तस्तै राख्नुहोस्। निर्भरताको द्वन्द्व लुकाउन यसलाई नमेट्नुहोस् वा `--legacy-peer-deps` प्रयोग नगर्नुहोस्। त्रुटि प्रमाणीकरण वा नेटवर्कसम्बन्धी हो भने, आफ्नो संस्थाले स्वीकृत गरेको प्याकेज सेटअप प्रयोग गर्नुहोस्। सहायता माग्दा ठ्याक्कै आएको त्रुटि र रनटाइम संस्करणहरू समावेश गर्नुहोस्, तर टोकन र निजी होस्टका विवरण हटाउनुहोस्।

### क्विज अनुप्रयोग सुरु हुँदैन

**समस्या:** `npm run serve` असफल हुन्छ

**समाधान:**

```bash
# Check Node.js version
node --version  # Check quiz-app/package.json engines; Node 22.24 is a course baseline

# Reinstall dependencies
cd quiz-app
npm ci

# Try different port
npm run serve -- --port 5174
```

### पोर्ट पहिले नै प्रयोगमा छ

**समस्या:** क्विज अनुप्रयोगको पूर्वनिर्धारित पोर्ट 5173 पहिले नै प्रयोगमा छ।

**समाधान:** Vite ले देखाएको ठेगाना प्रयोग गर्नुहोस्; यसले अर्को पोर्ट रोज्न सक्छ। वा प्रयोगमा नरहेको पोर्ट स्पष्ट रूपमा छान्नुहोस्। पोर्ट खाली गर्न असम्बन्धित अनुप्रयोग बन्द नगर्नुहोस्।

```bash
# From quiz-app
npm run serve -- --port 5174
```

### क्विज लोड हुँदैन वा पृष्ठ खाली छ

**समस्या:** क्विज अनुप्रयोग लोड हुन्छ तर पृष्ठ खाली देखिन्छ

**समाधान:**

1. त्रुटिहरूका लागि ब्राउजर कन्सोल जाँच गर्नुहोस् (F12)
2. ब्राउजरको क्यास र कुकीहरू खाली गर्नुहोस्
3. अर्को ब्राउजर प्रयोग गर्नुहोस्
4. JavaScript सक्षम छ भनी सुनिश्चित गर्नुहोस्
5. विज्ञापन रोक्ने उपकरणहरूले अवरोध गरेका छन् कि जाँच गर्नुहोस्

```bash
# Rebuild the app
npm run build
npm run serve
```

## Git र GitHub सम्बन्धी समस्याहरू

### Git चिनिँदैन

**समस्या:** `git: command not found`

**समाधान:**

**Windows:**

- Git यहाँबाट स्थापना गर्नुहोस् [git-scm.com](https://git-scm.com/)
- स्थापना पछि टर्मिनल पुनः सुरु गर्नुहोस्

**macOS:**

> **टिप्पणी:** यदि Homebrew स्थापना गर्नुभएको छैन भने, यसलाई पहिले स्थापना गर्न [https://brew.sh/](https://brew.sh/) यहाँका निर्देशनहरू पालना गर्नुहोस्।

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

### क्लोन गर्न असफल

**समस्या:** `git clone` प्रमाणीकरणसम्बन्धी त्रुटिहरू आउँछन्

**समाधान:**

```bash
# Use HTTPS URL
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# If you have 2FA enabled on GitHub, use Personal Access Token
# Create token at: https://github.com/settings/tokens
# Use token as password when prompted
```

### अनुमति अस्वीकृत (publickey)

**समस्या:** SSH कुञ्जी प्रमाणीकरण असफल हुन्छ

**समाधान:**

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

## Docsify कागजात सम्बन्धी समस्याहरू

### Docsify कमाण्ड फेला परेन

**समस्या:** `docsify: command not found`

**समाधान:**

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

### कागजात लोड हुँदैन

**समस्या:** Docsify चल्छ तर सामग्री लोड हुँदैन

**समाधान:**

```bash
# Ensure you're in the repository root
cd Data-Science-For-Beginners

# Check for index.html
ls index.html

# Serve with specific port
docsify serve --port 3000

# Check browser console for errors (F12)
```

### तस्बिरहरू देखिँदैनन्

**समस्या:** तस्बिरहरूमा टुटेको लिङ्कको चिह्न देखिन्छ

**समाधान:**

1. तस्बिरका पथहरू सापेक्ष छन् भनी जाँच गर्नुहोस्
2. रिपोजिटरीमा तस्बिर फाइलहरू छन् भनी सुनिश्चित गर्नुहोस्
3. ब्राउजरको क्यास खाली गर्नुहोस्
4. फाइलका एक्सटेन्सनहरू मिल्छन् भनी पुष्टि गर्नुहोस् (केही प्रणालीहरूमा अक्षरको ठूला-साना रूप छुट्याइन्छ)

## डेटा र फाइल सम्बन्धी समस्याहरू

### फाइल फेला नपरेका त्रुटिहरू

**समस्या:** `FileNotFoundError` डेटा लोड गर्दा

**समाधान:**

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

### CSV पढ्ने त्रुटिहरू

**समस्या:** CSV फाइलहरू पढ्दा त्रुटिहरू

**समाधान:**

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

### ठूला डेटासेटका कारण मेमोरी त्रुटिहरू

**समस्या:** `MemoryError` ठूला फाइलहरू लोड गर्दा

**समाधान:**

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

## कार्यक्षमता सम्बन्धी समस्याहरू

### Notebook को कार्यक्षमता सुस्त

**समस्या:** Notebook हरू निकै सुस्त चल्छन्

**समाधान:**

1. **कर्नेल पुनः सुरु गर्नुहोस् र आउटपुट खाली गर्नुहोस्**
   - कर्नेल → पुनः सुरु गर्नुहोस् र आउटपुट खाली गर्नुहोस्

2. **प्रयोगमा नरहेका Notebook बन्द गर्नुहोस्**

3. **कोडलाई अझ प्रभावकारी बनाउनुहोस्:**

```python
# Use vectorized operations instead of loops
# Bad:
result = []
for x in data:
    result.append(x * 2)

# Good:
result = data * 2  # NumPy/Pandas vectorization
```

4. **ठूला डेटासेटको नमुना लिनुहोस्:**

```python
# Work with sample during development
df_sample = df.sample(n=min(1000, len(df)), random_state=42)
```

### ब्राउजर बन्द हुन्छ

**समस्या:** ब्राउजर बन्द हुन्छ वा प्रतिक्रिया दिन छोड्छ

**समाधान:**

1. प्रयोगमा नरहेका ट्याबहरू बन्द गर्नुहोस्
2. ब्राउजरको क्यास खाली गर्नुहोस्
3. ब्राउजरको मेमोरी बढाउनुहोस् (Chrome: `chrome://settings/system`)
4. यसको सट्टा JupyterLab प्रयोग गर्नुहोस्:

```bash
pip install jupyterlab
jupyter lab
```

## थप सहायता प्राप्त गर्ने

### सहायता माग्नुअघि

1. यो समस्या समाधान मार्गदर्शिका हेर्नुहोस्
2. खोज्नुहोस् [GitHub Issues](https://github.com/microsoft/Data-Science-For-Beginners/issues)
3. समीक्षा गर्नुहोस् [INSTALLATION.md](INSTALLATION.md) र [USAGE.md](USAGE.md)
4. त्रुटि सन्देश अनलाइन खोज्ने प्रयास गर्नुहोस्

### सहायता कसरी माग्ने

Issue खोल्दा वा सहायता माग्दा यी विवरण समावेश गर्नुहोस्:

1. **अपरेटिङ सिस्टम**: Windows, macOS, वा Linux (कुन वितरण)
2. **Python संस्करण**: चलाउनुहोस् `python --version`
3. **त्रुटि सन्देश**: पूरा त्रुटि सन्देश प्रतिलिपि गर्नुहोस्
4. **त्रुटि दोहोर्‍याउने चरणहरू**: त्रुटि आउनुअघि तपाईंले के गर्नुभयो
5. **तपाईंले प्रयास गरेका उपायहरू**: तपाईंले पहिल्यै प्रयास गरेका समाधानहरू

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

### समुदायका स्रोतहरू

- **GitHub Issues**: [दोहोर्‍याउन सकिने पाठ वा नमुनासम्बन्धी बग रिपोर्ट गर्नुहोस्](https://github.com/microsoft/Data-Science-For-Beginners/issues/new)
- **Discord**: [पाठ्यक्रम वा सेटअपसम्बन्धी प्रश्नहरू तोकिएको च्यानलमा सोध्नुहोस्](https://aka.ms/foundry/discord)
- **Microsoft Learn**: [प्रश्नोत्तर फोरमहरू](https://docs.microsoft.com/answers/)

### सम्बन्धित कागजातहरू

- [INSTALLATION.md](INSTALLATION.md) - सेटअपका निर्देशनहरू
- [USAGE.md](USAGE.md) - पाठ्यक्रम कसरी प्रयोग गर्ने
- [CONTRIBUTING.md](CONTRIBUTING.md) - योगदान कसरी गर्ने
- [README.md](README.md) - परियोजनाको सारांश

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->