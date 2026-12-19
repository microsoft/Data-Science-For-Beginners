# इंस्टॉलेशन मार्गदर्शिका

यह मार्गदर्शिका Data Science for Beginners पाठ्यक्रम के साथ काम करने के लिए आपका परिवेश सेट अप करने में मदद करेगी।

## विषय-सूची

- [पूर्वापेक्षाएँ](#prerequisites)
- [त्वरित शुरुआत के विकल्प](#quick-start-options)
- [स्थानीय इंस्टॉलेशन](#local-installation)
- [अपने इंस्टॉलेशन की पुष्टि करें](#verify-your-installation)

## पूर्वापेक्षाएँ

शुरू करने से पहले, आपके पास ये चीज़ें होनी चाहिए:

- कमांड लाइन की बुनियादी जानकारी/टर्मिनल
- एक GitHub खाता (निःशुल्क)
- प्रारंभिक सेटअप के लिए स्थिर इंटरनेट कनेक्शन

## त्वरित शुरुआत के विकल्प

### विकल्प 1: GitHub Codespaces

GitHub Codespaces आपके ब्राउज़र में एक विकास मशीन उपलब्ध कराता है। इस रिपॉज़िटरी में कोई कस्टम Dev Container कॉन्फ़िगरेशन शामिल नहीं है, इसलिए Codespace खोलने से पाठ्यक्रम की निर्भरताएँ **इंस्टॉल** नहीं होती हैं।

1. इस पर जाएँ [रिपॉज़िटरी](https://github.com/microsoft/Data-Science-For-Beginners)
2. क्लिक करें **Code** ड्रॉपडाउन मेनू
3. चुनें **Codespaces** टैब
4. क्लिक करें **main पर Codespace बनाएँ**
5. परिवेश के शुरू होने की प्रतीक्षा करें, फिर उसके टर्मिनल में नीचे दिए गए चरण 3-5 का पालन करें।

अपने खाते की Codespaces उपयोग-सीमा जाँचें और काम पूरा होने पर Codespace रोक दें। ब्राउज़र-आधारित विकास सुविधाजनक है, लेकिन आपकी उपयोग-सीमा से अधिक कंप्यूटिंग पर शुल्क लग सकता है।

### विकल्प 2: स्थानीय विकास

अपने कंप्यूटर पर काम करने के लिए, नीचे दिए गए विस्तृत निर्देशों का पालन करें।

## स्थानीय इंस्टॉलेशन

### चरण 1: Git इंस्टॉल करें

रिपॉज़िटरी क्लोन करने और अपने बदलावों को ट्रैक करने के लिए Git आवश्यक है।

**Windows:**

- यहाँ से डाउनलोड करें [git-scm.com](https://git-scm.com/download/win)
- डिफ़ॉल्ट सेटिंग्स के साथ इंस्टॉलर चलाएँ

**macOS:**

- Homebrew के ज़रिए इंस्टॉल करें: `brew install git`
- या यहाँ से डाउनलोड करें [git-scm.com](https://git-scm.com/download/mac)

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

### चरण 2: रिपॉज़िटरी क्लोन करें

```bash
# Clone the repository
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# Navigate to the directory
cd Data-Science-For-Beginners
```

### चरण 3: Python और Jupyter इंस्टॉल करें

पुनरुत्पादित किए जा सकने वाले शिक्षण आधार के लिए उपयोग करें **CPython 3.13.5**. पाठ्यक्रम की निर्भरता
प्रोफ़ाइल Python 3.12 और Python 3.13 के वर्तमान रखरखाव रिलीज़ का भी समर्थन करती है;
CI Linux और Windows पर इनके साथ सटीक आधार संस्करण की भी जाँच करता है।

**सुरक्षा संबंधी सूचना:** 3.13.5 एक पुराना पैच रिलीज़ है, नवीनतम सुरक्षा
रिलीज़ नहीं। केवल पाठों का पालन करने के लिए किसी मौजूदा अनुरक्षित परिवेश को पुराने संस्करण पर न ले जाएँ।
नए रोज़मर्रा के काम के लिए वर्तमान समर्थित 3.13 पैच संस्करण को प्राथमिकता दें;
उस सटीक शिक्षण आधार को दोहराने के लिए अलग-थलग 3.13.5 परिवेश का उपयोग करें।
यह [3.13.5 रिलीज़ पृष्ठ](https://www.python.org/downloads/release/python-3135/)
आधिकारिक इंस्टॉलर उपलब्ध कराता है।

पाठ्यक्रम की निर्भरताओं को पुराने वैश्विक Python परिवेश के साथ न मिलाएँ।
Azure Machine Learning पाठों के लिए अलग परिवेश और अनुमति
जाँच-सूची उपलब्ध है [पाठ 19](5-Data-Science-In-Cloud/19-Azure/README.md).

**Windows:**

1. यहाँ से समर्थित Python 3.13 इंस्टॉलर डाउनलोड करें [python.org](https://www.python.org/downloads/)या ऊपर लिंक किए गए सटीक आधार रिलीज़ का उपयोग करें।
2. इंस्टॉलेशन के दौरान, “Add Python to PATH” चुनें
3. इंस्टॉलेशन की पुष्टि करें:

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

यदि यह समर्थित 3.12/3.13 दायरे से बाहर है, तो समर्थित इंटरप्रेटर इंस्टॉल करें
अपने वितरण के निर्देशों या किसी स्वीकृत संस्करण प्रबंधक के ज़रिए।
ऑपरेटिंग सिस्टम के अपने Python को न बदलें। macOS/Linux पर, नीचे दिया गया वर्चुअल परिवेश बनाने के लिए
सत्यापित इंटरप्रेटर का कमांड (उदाहरण के लिए `python3.13`) के बजाय `python`
का उपयोग करें।

### चरण 4: Python परिवेश सेट अप करें

निर्भरताओं को अलग रखने के लिए वर्चुअल परिवेश का उपयोग करने की अनुशंसा की जाती है।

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

यदि आपका संगठन PowerShell सक्रियण को प्रतिबंधित करता है, तो उसकी नीति न बदलें: आगे के कमांड में `.\venv\Scripts\python.exe` के बजाय `python` का उपयोग करें।

### चरण 5: Python पैकेज इंस्टॉल करें

जाँची हुई निर्भरता प्रोफ़ाइल को अपने वर्चुअल परिवेश में इंस्टॉल करें:

```bash
python -m pip install -r requirements.txt
python -m pip check
```

`requirements.in` प्रत्यक्ष निर्भरताओं की सूची देता है; `requirements.txt` हल किए गए संस्करणों को दर्ज करता है। अपने संगठन का पैकेज कॉन्फ़िगरेशन इस रिपॉज़िटरी से बाहर रखें। प्रोजेक्ट फ़ाइलों में टोकन या निजी रजिस्ट्री पते कॉपी न करें। R पाठों के लिए अलग R इंस्टॉलेशन और उनमें सूचीबद्ध पैकेज आवश्यक हैं [सेटअप मार्गदर्शिका](3-Data-Visualization/R/README.md)में; Python पैकेज इंस्टॉल करने से R इंस्टॉल नहीं होता।

### चरण 6: Node.js और npm इंस्टॉल करें (Quiz App के लिए)

उपयोग करें **Node.js 22.24 या कोई समर्थित नया LTS संस्करण, जो प्रत्येक ऐप की `engines` आवश्यकता**, को पूरा करता हो, npm के साथ। Node की आवश्यकता क्विज़, विज़ुअलाइज़ेशन वेब प्रोजेक्ट और PDF निर्यात के लिए है, शुरुआती Python स्क्रिप्ट के लिए नहीं।

**Windows/macOS:**

- यहाँ से डाउनलोड करें [nodejs.org](https://nodejs.org/) (अनुशंसित LTS संस्करण)
- इंस्टॉलर चलाएँ

**Linux:**
अपने वितरण या किसी स्वीकृत संस्करण प्रबंधक के लिए [आधिकारिक Node.js इंस्टॉलेशन निर्देशों](https://nodejs.org/en/download)
का पालन करें। जाँचें कि चुना गया
संस्करण प्रोजेक्ट की `engines` आवश्यकता पूरी करता है; किसी वितरण का डिफ़ॉल्ट
पैकेज पुराना हो सकता है। बिना जाँचे डाउनलोड को विशेषाधिकार प्राप्त शेल में न भेजें।

```bash
# Verify installation
node --version
npm --version
```

### चरण 7: Quiz App की निर्भरताएँ इंस्टॉल करें

```bash
# Navigate to quiz app directory
cd quiz-app

# Install the exact locked dependencies
npm ci

# Return to root directory
cd ..
```

### चरण 8: Docsify इंस्टॉल करें (वैकल्पिक)

दस्तावेज़ों को स्थानीय रूप से सर्व करने के लिए:

```bash
npm install -g docsify-cli
```

स्थानीय होस्टिंग, ऑफ़लाइन संचालन जैसी नहीं है: Docsify की CDN परिसंपत्तियों, वीडियो, बाहरी लिंक और क्लाउड सेवाओं के लिए अब भी नेटवर्क कनेक्शन चाहिए।

## अपने इंस्टॉलेशन की पुष्टि करें

### Python और Jupyter का परीक्षण करें

```bash
# Activate your virtual environment if not already activated
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Start JupyterLab
jupyter lab
```

आपके ब्राउज़र में Jupyter इंटरफ़ेस खुलना चाहिए। किसी पाठ की `.ipynb` फ़ाइल खोलें और वर्चुअल परिवेश का Python कर्नेल चुनें। इससे पहले कर्नेल रीस्टार्ट करें **सभी चलाएँ**. पाठ में दिए गए कार्यशील-निर्देशिका संबंधी निर्देशों का पालन करें: कई नोटबुक अपने ही फ़ोल्डर के सापेक्ष डेटा लोड करती हैं।

रिपॉज़िटरी के मूल फ़ोल्डर से शुरुआती उदाहरणों की पुष्टि करें:

```bash
python examples/01_hello_world_data_science.py
python examples/02_loading_data.py
python -m unittest discover -s scripts -p "test_*.py"
```

देखें [VALIDATION.md](VALIDATION.md) अंग्रेज़ी नोटबुक, R, वेब और क्लाउड सत्यापन की सीमाओं के लिए। स्थानीय जाँच सफल होने का अर्थ यह नहीं कि भुगतान वाली Azure कार्रवाइयाँ भी सत्यापित हैं।

### Quiz Application का परीक्षण करें

```bash
# Navigate to quiz app
cd quiz-app

# Start development server
npm run serve
```

Vite द्वारा दिखाया गया पता खोलें, आम तौर पर `http://localhost:5173`। यदि वह पोर्ट व्यस्त है, तो Vite कोई दूसरा पोर्ट चुन सकता है।

### दस्तावेज़ सर्वर का परीक्षण करें

```bash
# From the root directory of the repository
docsify serve
```

दस्तावेज़ यहाँ उपलब्ध होने चाहिए `http://localhost:3000`.

## VS Code का उपयोग करना

VS Code के Python और Jupyter एक्सटेंशन इंस्टॉल करें, रिपॉज़िटरी खोलें और भीतर मौजूद इंटरप्रेटर चुनें `venv`। आप ऊपर दिए गए स्थानीय इंस्टॉलेशन के समान कमांड का उपयोग कर सकते हैं।

कोई चेक-इन किया हुआ `.devcontainer` कॉन्फ़िगरेशन नहीं है। यदि आप ऐसा कॉन्फ़िगरेशन बनाना चुनते हैं, तो वही निर्भरता प्रोफ़ाइल इंस्टॉल करें और कक्षा के साथ साझा करने से पहले उसकी पुष्टि करें; केवल “Reopen in Container” करना पाठ्यक्रम का पूरा सेटअप नहीं है।

## अगले कदम

- पाठ्यक्रम के परिचय के लिए [README.md](README.md) देखें
- सामान्य कार्यप्रवाह और उदाहरणों के लिए [USAGE.md](USAGE.md) पढ़ें
- यदि कोई समस्या आती है, तो [TROUBLESHOOTING.md](TROUBLESHOOTING.md) देखें
- योगदान देने के इच्छुक हों, तो [CONTRIBUTING.md](CONTRIBUTING.md) देखें

## सहायता प्राप्त करें

यदि आपको कोई समस्या आती है:

1. देखें [TROUBLESHOOTING.md](TROUBLESHOOTING.md) मार्गदर्शिका
2. मौजूदा खोजें [GitHub Issues](https://github.com/microsoft/Data-Science-For-Beginners/issues)
3. हमारे साथ जुड़ें [Discord समुदाय](https://aka.ms/ds4beginners/discord)
4. अपनी समस्या के बारे में विस्तृत जानकारी के साथ नया इश्यू बनाएँ

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->