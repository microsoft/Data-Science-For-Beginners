# इंस्टॉलेशन मार्गदर्शक

Data Science for Beginners अभ्यासक्रमासोबत काम करण्यासाठी तुमचे वातावरण तयार करण्यात हा मार्गदर्शक मदत करेल.

## अनुक्रमणिका

- [पूर्वतयारी](#prerequisites)
- [त्वरित सुरुवातीचे पर्याय](#quick-start-options)
- [स्थानिक इंस्टॉलेशन](#local-installation)
- [इंस्टॉलेशनची पडताळणी करा](#verify-your-installation)

## पूर्वतयारी

सुरुवात करण्यापूर्वी तुमच्याकडे पुढील गोष्टी असाव्यात:

- कमांड लाइनची/टर्मिनलची प्राथमिक ओळख
- GitHub खाते (मोफत)
- सुरुवातीच्या सेटअपसाठी स्थिर इंटरनेट कनेक्शन

## त्वरित सुरुवातीचे पर्याय

### पर्याय 1: GitHub Codespaces

GitHub Codespaces तुमच्या ब्राउझरमध्ये विकासासाठी मशीन उपलब्ध करून देते. या रेपॉझिटरीमध्ये सानुकूल Dev Container कॉन्फिगरेशन दिलेले नाही, त्यामुळे Codespace उघडल्याने अभ्यासक्रमासाठी आवश्यक डिपेंडन्सीज **इंस्टॉल होत नाहीत** .

1. या रेपॉझिटरीवर जा: [रेपॉझिटरी](https://github.com/microsoft/Data-Science-For-Beginners)
2. पुढील ड्रॉपडाउन मेनूवर क्लिक करा: **Code** मेनू
3. पुढील टॅब निवडा: **Codespaces** टॅब
4. यावर क्लिक करा: **Create codespace on main**
5. वातावरण सुरू होण्याची प्रतीक्षा करा, नंतर त्याच्या टर्मिनलमध्ये खालील पायऱ्या 3-5 पूर्ण करा.

तुमच्या खात्याची Codespaces वापरमर्यादा तपासा आणि काम पूर्ण झाल्यावर Codespace थांबवा. ब्राउझरमधील विकास सोयीस्कर असला तरी वापरमर्यादेपलीकडील संगणकीय वापरासाठी शुल्क लागू शकते.

### पर्याय 2: स्थानिक विकास

तुमच्या स्वतःच्या संगणकावर काम करण्यासाठी खालील सविस्तर सूचना पाळा.

## स्थानिक इंस्टॉलेशन

### पायरी 1: Git इंस्टॉल करा

रेपॉझिटरी क्लोन करण्यासाठी आणि तुमच्या बदलांचा मागोवा घेण्यासाठी Git आवश्यक आहे.

**Windows:**

- येथून डाउनलोड करा: [git-scm.com](https://git-scm.com/download/win)
- डिफॉल्ट सेटिंग्जसह इंस्टॉलर चालवा

**macOS:**

- Homebrew द्वारे इंस्टॉल करा: `brew install git`
- किंवा येथून डाउनलोड करा: [git-scm.com](https://git-scm.com/download/mac)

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

### पायरी 2: रेपॉझिटरी क्लोन करा

```bash
# Clone the repository
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# Navigate to the directory
cd Data-Science-For-Beginners
```

### पायरी 3: Python आणि Jupyter इंस्टॉल करा

पुन्हा तयार करता येणारी अध्यापनासाठीची मूलभूत आवृत्ती आहे **CPython 3.13.5**. अभ्यासक्रमाचे डिपेंडन्सी
प्रोफाइल Python 3.12 आणि Python 3.13 च्या सध्याच्या देखभाल आवृत्त्यांनाही समर्थन देते;
CI Linux आणि Windows वर या आवृत्त्यांसह नेमकी मूलभूत आवृत्तीही तपासते.

**सुरक्षा सूचना:** 3.13.5 ही जुनी पॅच आवृत्ती आहे, नवीनतम सुरक्षा
आवृत्ती नाही. केवळ धड्यांचे अनुसरण करण्यासाठी सध्या देखभाल होत असलेल्या वातावरणाची आवृत्ती
मागे नेऊ नका. नवीन दैनंदिन कामासाठी सध्या समर्थित 3.13 पॅचला प्राधान्य द्या;
ती नेमकी अध्यापन मूलभूत आवृत्ती पुन्हा तयार करताना वेगळे 3.13.5 वातावरण वापरा.
येथे [3.13.5 आवृत्तीच्या पानावर](https://www.python.org/downloads/release/python-3135/)
त्याचे अधिकृत इंस्टॉलर उपलब्ध आहेत.

अभ्यासक्रमाच्या डिपेंडन्सीज जुन्या जागतिक Python वातावरणासोबत एकत्र करू नका.
Azure Machine Learning धड्यांसाठी वातावरण आणि परवानग्यांची स्वतंत्र
तपासणी यादी येथे आहे: [धडा 19](5-Data-Science-In-Cloud/19-Azure/README.md).

**Windows:**

1. समर्थित Python 3.13 इंस्टॉलर येथून डाउनलोड करा: [python.org](https://www.python.org/downloads/), किंवा वर लिंक केलेली नेमकी मूलभूत आवृत्ती वापरा.
2. इंस्टॉलेशनदरम्यान "Add Python to PATH" निवडा
3. इंस्टॉलेशनची पडताळणी करा:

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

ती समर्थित 3.12/3.13 श्रेणीबाहेर असल्यास, समर्थित इंटरप्रेटर इंस्टॉल करा
तुमच्या वितरणाच्या सूचनांद्वारे किंवा मंजूर आवृत्ती व्यवस्थापकाद्वारे.
ऑपरेटिंग सिस्टमचे स्वतःचे Python बदलू नका. macOS/Linux वर
पडताळलेल्या इंटरप्रेटरची कमांड वापरा (उदाहरणार्थ `python3.13`) याऐवजी `python`
खालील व्हर्च्युअल वातावरण तयार करण्यासाठी.

### पायरी 4: Python वातावरण सेट करा

डिपेंडन्सीज वेगळ्या ठेवण्यासाठी व्हर्च्युअल वातावरण वापरण्याची शिफारस केली जाते.

```bash
# From the repository root, create a virtual environment
python -m venv venv
```

**PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

**Command Prompt:**

```cmd
venv\Scripts\activate.bat
```

**macOS/Linux:**

```bash
source venv/bin/activate
```

तुमच्या संस्थेने PowerShell सक्रिय करण्यावर निर्बंध घातले असल्यास, त्याचे धोरण बदलू नका: `.\venv\Scripts\python.exe` याऐवजी वापरा `python` पुढील कमांडमध्ये.

### पायरी 5: Python पॅकेजेस इंस्टॉल करा

रेपॉझिटरीमध्ये समाविष्ट केलेले डिपेंडन्सी प्रोफाइल तुमच्या व्हर्च्युअल वातावरणात इंस्टॉल करा:

```bash
python -m pip install -r requirements.txt
python -m pip check
```

`requirements.in` मध्ये थेट डिपेंडन्सीजची यादी आहे; `requirements.txt` मध्ये निश्चित केलेल्या आवृत्त्यांची नोंद आहे. तुमच्या संस्थेचे पॅकेज कॉन्फिगरेशन या रेपॉझिटरीबाहेर ठेवा. प्रोजेक्ट फाइल्समध्ये टोकन किंवा खाजगी रेजिस्ट्रीचे पत्ते कॉपी करू नका. R धड्यांसाठी स्वतंत्र R इंस्टॉलेशन आणि त्यांच्या [सेटअप मार्गदर्शकात](3-Data-Visualization/R/README.md)दिलेली पॅकेजेस आवश्यक आहेत; Python पॅकेजेस इंस्टॉल केल्याने R इंस्टॉल होत नाही.

### पायरी 6: Node.js आणि npm इंस्टॉल करा (Quiz App साठी)

वापरा **Node.js 22.24 किंवा प्रत्येक अॅपची `engines` आवश्यकता पूर्ण करणारी समर्थित नवीन LTS आवृत्ती**, npm सह. Node हे क्विझ, व्हिज्युअलायझेशन वेब प्रोजेक्ट आणि PDF एक्सपोर्टसाठी आवश्यक आहे; प्रास्ताविक Python स्क्रिप्ट्ससाठी नाही.

**Windows/macOS:**

- येथून डाउनलोड करा: [nodejs.org](https://nodejs.org/) (LTS आवृत्तीची शिफारस केली जाते)
- इंस्टॉलर चालवा

**Linux:**
खालील सूचनांचे अनुसरण करा: [अधिकृत Node.js इंस्टॉलेशन सूचना](https://nodejs.org/en/download)
तुमच्या वितरणासाठी किंवा मंजूर आवृत्ती व्यवस्थापकासाठी. निवडलेली
आवृत्ती प्रोजेक्टची `engines` आवश्यकता पूर्ण करते याची खात्री करा; वितरणाचे डिफॉल्ट
पॅकेज जुने असू शकते. तपासणी न केलेले डाउनलोड पाइपद्वारे विशेषाधिकारप्राप्त शेलमध्ये पाठवू नका.

```bash
# Verify installation
node --version
npm --version
```

### पायरी 7: Quiz App डिपेंडन्सीज इंस्टॉल करा

```bash
# Navigate to quiz app directory
cd quiz-app

# Install the exact locked dependencies
npm ci

# Return to root directory
cd ..
```

### पायरी 8: Docsify इंस्टॉल करा (ऐच्छिक)

दस्तऐवजीकरण स्थानिक पातळीवर सर्व्ह करण्यासाठी:

```bash
npm install -g docsify-cli
```

स्थानिक होस्टिंग म्हणजे ऑफलाइन वापर नव्हे: Docsify चे CDN अॅसेट्स, व्हिडिओ, बाह्य लिंक्स आणि क्लाउड सेवांसाठी अजूनही नेटवर्क प्रवेश आवश्यक आहे.

## इंस्टॉलेशनची पडताळणी करा

### Python आणि Jupyter तपासा

```bash
# Activate your virtual environment if not already activated
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Start JupyterLab
jupyter lab
```

तुमचा ब्राउझर Jupyter इंटरफेससह उघडला पाहिजे. धड्याची `.ipynb` फाइल उघडा आणि व्हर्च्युअल वातावरणाचा Python कर्नल निवडा. यापूर्वी कर्नल रीस्टार्ट करा: **Run All**. धड्यातील कार्यरत डिरेक्टरीसंबंधी सूचनांचे पालन करा: अनेक नोटबुक्स त्यांच्या स्वतःच्या डिरेक्टरीच्या संदर्भात डेटा लोड करतात.

रेपॉझिटरीच्या रूटमधून प्रास्ताविक उदाहरणांची पडताळणी करा:

```bash
python examples/01_hello_world_data_science.py
python examples/02_loading_data.py
python -m unittest discover -s scripts -p "test_*.py"
```

पहा: [VALIDATION.md](VALIDATION.md) इंग्रजी नोटबुक, R, वेब आणि क्लाउड पडताळणीच्या मर्यादांसाठी. स्थानिक तपासणी यशस्वी झाल्याने सशुल्क Azure ऑपरेशन्सची पडताळणी होत नाही.

### Quiz Application तपासा

```bash
# Navigate to quiz app
cd quiz-app

# Start development server
npm run serve
```

Vite ने दाखवलेला पत्ता उघडा, सामान्यतः `http://localhost:5173`. तो पोर्ट व्यस्त असल्यास Vite दुसरा पोर्ट निवडू शकते.

### दस्तऐवजीकरण सर्व्हर तपासा

```bash
# From the root directory of the repository
docsify serve
```

दस्तऐवजीकरण येथे उपलब्ध असावे: `http://localhost:3000`.

## VS Code वापरणे

VS Code चे Python आणि Jupyter एक्स्टेंशन्स इंस्टॉल करा, रेपॉझिटरी उघडा आणि यामधील इंटरप्रेटर निवडा: `venv`. तुम्ही वरील स्थानिक इंस्टॉलेशनमधील कमांड्स वापरू शकता.

रेपॉझिटरीमध्ये `.devcontainer` कॉन्फिगरेशन समाविष्ट केलेले नाही. तुम्ही ते तयार करण्याचे ठरवल्यास, तेच डिपेंडन्सी प्रोफाइल इंस्टॉल करा आणि वर्गासोबत शेअर करण्यापूर्वी त्याची पडताळणी करा; केवळ “Reopen in Container” हा संपूर्ण अभ्यासक्रम सेटअप नाही.

## पुढील पायऱ्या

- पहा: [README.md](README.md) अभ्यासक्रमाच्या आढाव्यासाठी
- वाचा: [USAGE.md](USAGE.md) सामान्य कार्यपद्धती आणि उदाहरणांसाठी
- तपासा: [TROUBLESHOOTING.md](TROUBLESHOOTING.md) समस्या आल्यास
- पहा: [CONTRIBUTING.md](CONTRIBUTING.md) योगदान द्यायचे असल्यास

## मदत मिळवणे

तुम्हाला समस्या आल्यास:

1. तपासा: [TROUBLESHOOTING.md](TROUBLESHOOTING.md) मार्गदर्शक
2. विद्यमान समस्यांमध्ये शोधा: [GitHub Issues](https://github.com/microsoft/Data-Science-For-Beginners/issues)
3. आमच्या समुदायात सामील व्हा: [Discord समुदाय](https://aka.ms/ds4beginners/discord)
4. तुमच्या समस्येची सविस्तर माहिती देऊन नवीन इश्यू तयार करा

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->