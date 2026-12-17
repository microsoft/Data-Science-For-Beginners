# समस्या निवारण मार्गदर्शिका

यह मार्गदर्शिका उन सामान्य समस्याओं के समाधान बताती है, जिनका सामना आपको शुरुआती लोगों के लिए डेटा साइंस पाठ्यक्रम के साथ काम करते समय हो सकता है।

## विषय-सूची

- [Python और Jupyter से जुड़ी समस्याएँ](#python-and-jupyter-issues)
- [पैकेज और निर्भरता से जुड़ी समस्याएँ](#package-and-dependency-issues)
- [Jupyter Notebook से जुड़ी समस्याएँ](#jupyter-notebook-issues)
- [क्विज़ ऐप्लिकेशन से जुड़ी समस्याएँ](#quiz-application-issues)
- [Git और GitHub से जुड़ी समस्याएँ](#git-and-github-issues)
- [Docsify दस्तावेज़ीकरण से जुड़ी समस्याएँ](#docsify-documentation-issues)
- [डेटा और फ़ाइल से जुड़ी समस्याएँ](#data-and-file-issues)
- [प्रदर्शन से जुड़ी समस्याएँ](#performance-issues)
- [अतिरिक्त सहायता प्राप्त करना](#getting-additional-help)

## Python और Jupyter से जुड़ी समस्याएँ

### Python नहीं मिला या गलत संस्करण है

**समस्या:** `python: command not found` या Python का गलत संस्करण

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

**Windows के लिए समाधान:**

1. यहाँ से Python फिर से इंस्टॉल करें [python.org](https://www.python.org/)
2. इंस्टॉल करते समय, "Add Python to PATH" चुनें
3. अपना टर्मिनल रीस्टार्ट करें/कमांड प्रॉम्प्ट

### वर्चुअल एनवायरनमेंट सक्रिय करने में समस्या

**समस्या:** वर्चुअल एनवायरनमेंट सक्रिय नहीं हो रहा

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

**सक्रियण की पुष्टि करें:**

```bash
# Your prompt should show (venv)
# Check Python location
python -c "import sys; print(sys.executable)"  # Should point to venv
```

### Jupyter Kernel से जुड़ी समस्याएँ

**समस्या:** "Kernel नहीं मिला" या "Kernel बार-बार बंद हो रहा है"

**समाधान:**

```bash
# Reinstall kernel
python -m ipykernel install --user --name=datascience --display-name="Python (Data Science)"

# Or use the default kernel
python -m ipykernel install --user

# Restart Jupyter
jupyter lab
```

**समस्या:** Jupyter में Python का गलत संस्करण

**समाधान:**

```bash
# Install Jupyter in your virtual environment
source venv/bin/activate  # Activate first
python -m pip install -r requirements.txt

# Register the kernel
python -m ipykernel install --user --name=venv --display-name="Python (venv)"

# In Jupyter, select Kernel -> Change kernel -> Python (venv)
```

## पैकेज और निर्भरता से जुड़ी समस्याएँ

### इम्पोर्ट संबंधी त्रुटियाँ

**समस्या:** `ModuleNotFoundError: No module named 'pandas'` (या अन्य पैकेज)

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

### Pip इंस्टॉल करने में विफलता

**समस्या:** `pip install` अनुमति संबंधी त्रुटियों के साथ विफल होता है

**समाधान:**

```bash
# Use --user flag
pip install --user package-name

# Or use virtual environment (recommended)
python -m venv venv
source venv/bin/activate
pip install package-name
```

**समस्या:** `pip install` SSL प्रमाणपत्र संबंधी त्रुटियों के साथ विफल होता है

**समाधान:**

सिस्टम की घड़ी, प्रॉक्सी सेटिंग और प्रमाणपत्र श्रृंखला जाँचें। प्रबंधित नेटवर्क पर, अपने व्यवस्थापक से अनुमोदित पैकेज कॉन्फ़िगरेशन और CA प्रमाणपत्र माँगें। प्रमाणपत्र सत्यापन चालू रखें; विफल हो रही भरोसा-जाँच को दरकिनार करने के लिए इसका उपयोग न करें। निजी फ़ीड पते या क्रेडेंशियल पाठ्यक्रम की फ़ाइलों में कॉपी न करें। `--trusted-host` पैकेज संस्करणों में टकराव

### समस्या

**असंगत पैकेज संस्करण:** समाधान

**Jupyter Notebook से जुड़ी समस्याएँ:**

```bash
# Create fresh virtual environment
python -m venv venv-new
source venv-new/bin/activate  # or venv-new\Scripts\activate on Windows

# Install the course's resolved profile from the repository root
python -m pip install -r requirements.txt
python -m pip check
```

## Jupyter शुरू नहीं होता

### समस्या

**कमांड नहीं मिला:** `jupyter lab` समाधान

**Notebook लोड या सेव नहीं होता:**

```bash
# Install the course environment
python -m pip install -r requirements.txt

# Or use python -m
python -m jupyter lab
```

### समस्या

**"Notebook लोड नहीं हो पाया" या सेव करने में त्रुटियाँ:** समाधान

**फ़ाइल अनुमतियाँ जाँचें:**

1. फ़ाइल में गड़बड़ी तो नहीं, जाँचें

```bash
# Make sure you have write permissions
ls -l notebook.ipynb
chmod 644 notebook.ipynb  # If needed
```

2. अपने काम की एक प्रति सेव करने के बाद JupyterLab बंद करके फिर खोलें। यदि फ़ाइल स्वयं अमान्य JSON है, तो ब्राउज़र कैश साफ़ करने से वह ठीक नहीं होगी; अपने बिना सेव किए काम को अधिलेखित किए बिना, उसकी तुलना मूल रिपॉज़िटरी संस्करण से करें।

```bash
# Try opening in text editor to check JSON structure
# Copy content to new notebook if corrupted
```

3. सेल निष्पादित नहीं हो रहा

### समस्या

**सेल "In पर अटका हुआ है:** " या बहुत देर लगा रहा है [*]समाधान

**Kernel को रोकें:**

1. **"Interrupt" बटन पर क्लिक करें या दबाएँ**: Kernel रीस्टार्ट करें `I, I`
2. **Kernel मेनू → रीस्टार्ट**: अनंत लूप की जाँच करें
3. **अपने कोड में** आउटपुट साफ़ करें
4. **Cell → All Output → Clear**: प्लॉट दिखाई नहीं दे रहे

### समस्या

**प्लॉट Notebook में दिखाई नहीं देते:** `matplotlib` समाधान

**वैकल्पिक इंटरैक्टिव प्लॉट:**

```python
# Add magic command at the top of notebook
%matplotlib inline

import matplotlib.pyplot as plt

# Create plot
plt.plot([1, 2, 3, 4])
plt.show()  # Make sure to call show()
```

**उपयुक्त इंस्टॉल करें:** अगले Notebook-केवल मैजिक का उपयोग करने से पहले अपने एनवायरनमेंट में बैकएंड इंस्टॉल करें। पाठ्यक्रम की सामान्य जाँच में स्थिर प्लॉट इस्तेमाल होते हैं और इसके लिए इसकी आवश्यकता नहीं है। `ipympl` क्विज़ ऐप्लिकेशन से जुड़ी समस्याएँ

```python
%matplotlib widget
```

## npm ci विफल होता है

### समस्या

**इसे चलाने के दौरान त्रुटियाँ:** समाधान `npm ci`

**रिपॉज़िटरी में शामिल लॉकफ़ाइल को बनाए रखें। निर्भरता के टकराव को छिपाने के लिए इसे मिटाएँ या इसका उपयोग न करें। यदि त्रुटि प्रमाणीकरण या नेटवर्क से जुड़ी है, तो अपने संगठन के अनुमोदित पैकेज सेटअप का उपयोग करें। सहायता अनुरोध में सटीक त्रुटि और रनटाइम संस्करण शामिल करें, लेकिन टोकन और निजी होस्ट की जानकारी हटा दें।:**

```bash
# Check the supported Node/npm versions first
node --version
npm --version
cd quiz-app
npm ci
```

क्विज़ ऐप शुरू नहीं होता `--legacy-peer-deps` समस्या

### विफल होता है

**समाधान:** `npm run serve` पोर्ट पहले से उपयोग में है

**समस्या:**

```bash
# Check Node.js version
node --version  # Check quiz-app/package.json engines; Node 22.24 is a course baseline

# Reinstall dependencies
cd quiz-app
npm ci

# Try different port
npm run serve -- --port 5174
```

### क्विज़ ऐप का डिफ़ॉल्ट पोर्ट, 5173, पहले से उपयोग में है।

**समाधान:** Vite द्वारा दिखाया गया पता इस्तेमाल करें—यह कोई दूसरा पोर्ट चुन सकता है—या स्पष्ट रूप से कोई खाली पोर्ट चुनें। केवल पोर्ट खाली करने के लिए किसी असंबंधित ऐप्लिकेशन को बंद न करें।

**क्विज़ लोड नहीं हो रहा या खाली पृष्ठ दिख रहा है:** समस्या

```bash
# From quiz-app
npm run serve -- --port 5174
```

### क्विज़ ऐप लोड होता है, लेकिन खाली पृष्ठ दिखाता है

**समाधान:** त्रुटियों के लिए ब्राउज़र कंसोल जाँचें

**F12:**

1. ब्राउज़र कैश और कुकीज़ साफ़ करें (कोई दूसरा ब्राउज़र आज़माएँ)
2. सुनिश्चित करें कि JavaScript सक्षम है
3. जाँचें कि विज्ञापन अवरोधक बाधा तो नहीं डाल रहे
4. Git और GitHub से जुड़ी समस्याएँ
5. Git पहचाना नहीं जा रहा

```bash
# Rebuild the app
npm run build
npm run serve
```

## समस्या

### समाधान

**Windows:** `git: command not found`

**यहाँ से Git इंस्टॉल करें:**

**git-scm.com:**

- इंस्टॉलेशन के बाद टर्मिनल रीस्टार्ट करें [macOS](https://git-scm.com/)
- ध्यान दें

**यदि Homebrew इंस्टॉल नहीं है, तो पहले उसे इंस्टॉल करने के निर्देश यहाँ दिए गए हैं:**

> **Linux:** क्लोन विफल होता है [https://brew.sh/](https://brew.sh/) समस्या

```bash
# Install via Homebrew
brew install git

# Or install Xcode Command Line Tools
xcode-select --install
```

**प्रमाणीकरण संबंधी त्रुटियों के साथ विफल होता है:**

```bash
sudo apt-get install git  # Debian/Ubuntu
sudo dnf install git      # Fedora
```

### समाधान

**अनुमति अस्वीकृत:** `git clone` publickey

**समस्या:**

```bash
# Use HTTPS URL
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# If you have 2FA enabled on GitHub, use Personal Access Token
# Create token at: https://github.com/settings/tokens
# Use token as password when prompted
```

### SSH कुंजी प्रमाणीकरण विफल होता है (समाधान)

**Docsify दस्तावेज़ीकरण से जुड़ी समस्याएँ:** Docsify कमांड नहीं मिला

**समस्या:**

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

## समाधान

### दस्तावेज़ लोड नहीं हो रहे

**समस्या:** `docsify: command not found`

**Docsify चलता है, लेकिन सामग्री लोड नहीं होती:**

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

### समाधान

**छवियाँ दिखाई नहीं दे रही हैं:** समस्या

**छवियों के स्थान पर टूटा हुआ लिंक आइकन दिखाई देता है:**

```bash
# Ensure you're in the repository root
cd Data-Science-For-Beginners

# Check for index.html
ls index.html

# Serve with specific port
docsify serve --port 3000

# Check browser console for errors (F12)
```

### समाधान

**जाँचें कि छवियों के पथ सापेक्ष हैं:** सुनिश्चित करें कि छवि फ़ाइलें रिपॉज़िटरी में मौजूद हैं

**ब्राउज़र कैश साफ़ करें:**

1. पुष्टि करें कि फ़ाइल एक्सटेंशन मेल खाते हैं
2. कुछ सिस्टम में अक्षर大小-संवेदी
3. डेटा और फ़ाइल से जुड़ी समस्याएँ
4. फ़ाइल नहीं मिली संबंधी त्रुटियाँ (समस्या)

## डेटा लोड करते समय

### समाधान

**CSV पढ़ने में त्रुटियाँ:** `FileNotFoundError` समस्या

**CSV फ़ाइलें पढ़ने में त्रुटियाँ:**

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

### समाधान

**बड़े डेटासेट के साथ मेमोरी संबंधी त्रुटियाँ:** समस्या

**बड़ी फ़ाइलें लोड करते समय:**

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

### समाधान

**प्रदर्शन से जुड़ी समस्याएँ:** `MemoryError` Notebook धीमा चल रहा है

**समस्या:**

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

## Notebook बहुत धीमे चलते हैं

### समाधान

**Kernel रीस्टार्ट करें और आउटपुट साफ़ करें:** Kernel → Restart & Clear Output

**बिना उपयोग वाले Notebook बंद करें:**

1. **कोड को बेहतर बनाएँ**
   - बड़े डेटासेट का नमूना लें

2. **ब्राउज़र क्रैश हो रहा है**

3. **समस्या:**

```python
# Use vectorized operations instead of loops
# Bad:
result = []
for x in data:
    result.append(x * 2)

# Good:
result = data * 2  # NumPy/Pandas vectorization
```

4. **ब्राउज़र क्रैश हो जाता है या प्रतिक्रिया देना बंद कर देता है:**

```python
# Work with sample during development
df_sample = df.sample(n=min(1000, len(df)), random_state=42)
```

### समाधान

**बिना उपयोग वाले टैब बंद करें:** ब्राउज़र कैश साफ़ करें

**ब्राउज़र की मेमोरी बढ़ाएँ:**

1. Chrome:
2. इसके बजाय JupyterLab इस्तेमाल करें:
3. अतिरिक्त सहायता प्राप्त करना (सहायता माँगने से पहले `chrome://settings/system`)
4. इस समस्या निवारण मार्गदर्शिका को देखें

```bash
pip install jupyterlab
jupyter lab
```

## खोजें

### GitHub Issues

1. INSTALLATION.md देखें
2. और [USAGE.md](https://github.com/microsoft/Data-Science-For-Beginners/issues)
3. त्रुटि संदेश को ऑनलाइन खोजने की कोशिश करें [सहायता कैसे माँगें](INSTALLATION.md) समस्या दर्ज करते या सहायता माँगते समय, ये जानकारी शामिल करें: [ऑपरेटिंग सिस्टम](USAGE.md)
4. Windows, macOS या Linux

### कौन-सा वितरण

Python संस्करण

1. **चलाएँ**: त्रुटि संदेश (पूरा त्रुटि संदेश कॉपी करें)
2. **दोहराने के चरण**: त्रुटि होने से पहले आपने क्या किया `python --version`
3. **आपने क्या-क्या आज़माया है**: वे समाधान जिन्हें आप पहले ही आज़मा चुके हैं
4. **उदाहरण**: समुदाय के संसाधन
5. **GitHub Issues**: दोहराई जा सकने वाली पाठ या नमूना संबंधी बग की रिपोर्ट करें

**Discord:**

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

### पाठ्यक्रम या सेटअप से जुड़े प्रश्न निर्धारित चैनल में पूछें

- **Microsoft Learn**: [प्रश्नोत्तर फ़ोरम](https://github.com/microsoft/Data-Science-For-Beginners/issues/new)
- **संबंधित दस्तावेज़**: [INSTALLATION.md](https://aka.ms/foundry/discord)
- **- सेटअप निर्देश**: [USAGE.md](https://docs.microsoft.com/answers/)

### - पाठ्यक्रम का उपयोग कैसे करें

- [CONTRIBUTING.md](INSTALLATION.md) - योगदान कैसे करें
- [README.md](USAGE.md) - परियोजना का परिचय
- [README.md](CONTRIBUTING.md) - परियोजना का परिचय
- [README.md](README.md) - परियोजना का परिचय

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->