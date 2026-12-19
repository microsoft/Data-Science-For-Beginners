# ਇੰਸਟਾਲੇਸ਼ਨ ਗਾਈਡ

ਇਹ ਗਾਈਡ Data Science for Beginners ਪਾਠਕ੍ਰਮ ਨਾਲ ਕੰਮ ਕਰਨ ਲਈ ਤੁਹਾਡਾ ਵਾਤਾਵਰਣ ਸੈੱਟ ਅੱਪ ਕਰਨ ਵਿੱਚ ਮਦਦ ਕਰੇਗੀ।

## ਵਿਸ਼ਾ-ਸੂਚੀ

- [ਪੂਰਵ-ਲੋੜਾਂ](#prerequisites)
- [ਤੁਰੰਤ ਸ਼ੁਰੂਆਤ ਦੇ ਵਿਕਲਪ](#quick-start-options)
- [ਸਥਾਨਕ ਇੰਸਟਾਲੇਸ਼ਨ](#local-installation)
- [ਆਪਣੀ ਇੰਸਟਾਲੇਸ਼ਨ ਦੀ ਜਾਂਚ ਕਰੋ](#verify-your-installation)

## ਪੂਰਵ-ਲੋੜਾਂ

ਸ਼ੁਰੂ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ, ਤੁਹਾਡੇ ਕੋਲ ਇਹ ਹੋਣਾ ਚਾਹੀਦਾ ਹੈ:

- ਕਮਾਂਡ ਲਾਈਨ ਨਾਲ ਮੁੱਢਲੀ ਜਾਣ-ਪਛਾਣ/ਟਰਮੀਨਲ
- ਇੱਕ GitHub ਖਾਤਾ (ਮੁਫ਼ਤ)
- ਸ਼ੁਰੂਆਤੀ ਸੈੱਟਅੱਪ ਲਈ ਸਥਿਰ ਇੰਟਰਨੈੱਟ ਕਨੈਕਸ਼ਨ

## ਤੁਰੰਤ ਸ਼ੁਰੂਆਤ ਦੇ ਵਿਕਲਪ

### ਵਿਕਲਪ 1: GitHub Codespaces

GitHub Codespaces ਤੁਹਾਡੇ ਬ੍ਰਾਊਜ਼ਰ ਵਿੱਚ ਇੱਕ ਵਿਕਾਸ ਮਸ਼ੀਨ ਮੁਹੱਈਆ ਕਰਦਾ ਹੈ। ਇਹ ਰਿਪੋਜ਼ਟਰੀ ਕੋਈ ਕਸਟਮ Dev Container ਸੰਰਚਨਾ ਨਹੀਂ ਦਿੰਦੀ, ਇਸ ਲਈ Codespace ਖੋਲ੍ਹਣ ਨਾਲ ਕੋਰਸ ਦੀਆਂ ਨਿਰਭਰਤਾਵਾਂ **ਨਹੀਂ** ਇੰਸਟਾਲ ਹੁੰਦੀਆਂ।

1. ਇਸ ਉੱਤੇ ਜਾਓ [ਰਿਪੋਜ਼ਟਰੀ](https://github.com/microsoft/Data-Science-For-Beginners)
2. ਕਲਿੱਕ ਕਰੋ **ਕੋਡ** ਡ੍ਰੌਪਡਾਊਨ ਮੀਨੂ
3. ਚੁਣੋ **Codespaces** ਟੈਬ
4. ਕਲਿੱਕ ਕਰੋ **main ਉੱਤੇ ਕੋਡਸਪੇਸ ਬਣਾਓ**
5. ਵਾਤਾਵਰਣ ਦੇ ਸ਼ੁਰੂ ਹੋਣ ਦੀ ਉਡੀਕ ਕਰੋ, ਫਿਰ ਇਸਦੇ ਟਰਮੀਨਲ ਵਿੱਚ ਹੇਠਾਂ ਦਿੱਤੇ ਕਦਮ 3-5 ਅਪਣਾਓ।

ਆਪਣੇ ਖਾਤੇ ਵਿੱਚ ਉਪਲਬਧ Codespaces ਦੀ ਹੱਦ ਜਾਂਚੋ ਅਤੇ ਕੰਮ ਮੁਕਣ ਉੱਤੇ Codespace ਬੰਦ ਕਰੋ। ਬ੍ਰਾਊਜ਼ਰ-ਆਧਾਰਿਤ ਵਿਕਾਸ ਸੁਵਿਧਾਜਨਕ ਹੈ, ਪਰ ਤੁਹਾਡੀ ਨਿਰਧਾਰਤ ਹੱਦ ਤੋਂ ਵੱਧ ਕੰਪਿਊਟ ਵਰਤੋਂ ਲਈ ਖਰਚਾ ਲੱਗ ਸਕਦਾ ਹੈ।

### ਵਿਕਲਪ 2: ਸਥਾਨਕ ਵਿਕਾਸ

ਆਪਣੇ ਕੰਪਿਊਟਰ ਉੱਤੇ ਕੰਮ ਕਰਨ ਲਈ, ਹੇਠਾਂ ਦਿੱਤੀਆਂ ਵਿਸਤ੍ਰਿਤ ਹਦਾਇਤਾਂ ਅਪਣਾਓ।

## ਸਥਾਨਕ ਇੰਸਟਾਲੇਸ਼ਨ

### ਕਦਮ 1: Git ਇੰਸਟਾਲ ਕਰੋ

ਰਿਪੋਜ਼ਟਰੀ ਕਲੋਨ ਕਰਨ ਅਤੇ ਆਪਣੀਆਂ ਤਬਦੀਲੀਆਂ ਦਾ ਰਿਕਾਰਡ ਰੱਖਣ ਲਈ Git ਲੋੜੀਂਦਾ ਹੈ।

**Windows:**

- ਇੱਥੋਂ ਡਾਊਨਲੋਡ ਕਰੋ [git-scm.com](https://git-scm.com/download/win)
- ਡਿਫ਼ਾਲਟ ਸੈਟਿੰਗਾਂ ਨਾਲ ਇੰਸਟਾਲਰ ਚਲਾਓ

**macOS:**

- Homebrew ਰਾਹੀਂ ਇੰਸਟਾਲ ਕਰੋ: `brew install git`
- ਜਾਂ ਇੱਥੋਂ ਡਾਊਨਲੋਡ ਕਰੋ [git-scm.com](https://git-scm.com/download/mac)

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

### ਕਦਮ 2: ਰਿਪੋਜ਼ਟਰੀ ਕਲੋਨ ਕਰੋ

```bash
# Clone the repository
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# Navigate to the directory
cd Data-Science-For-Beginners
```

### ਕਦਮ 3: Python ਅਤੇ Jupyter ਇੰਸਟਾਲ ਕਰੋ

ਦੁਹਰਾਈ ਜਾ ਸਕਣ ਵਾਲਾ ਸਿਖਲਾਈ ਆਧਾਰ ਹੈ **CPython 3.13.5**. ਕੋਰਸ ਦੀ ਨਿਰਭਰਤਾ
ਪ੍ਰੋਫ਼ਾਈਲ Python 3.12 ਅਤੇ Python 3.13 ਦੇ ਮੌਜੂਦਾ ਰੱਖ-ਰਖਾਅ ਰੀਲੀਜ਼ਾਂ ਨੂੰ ਵੀ ਸਮਰਥਨ ਦਿੰਦੀ ਹੈ;
CI Linux ਅਤੇ Windows ਉੱਤੇ ਇਨ੍ਹਾਂ ਦੀ ਜਾਂਚ ਸਟੀਕ ਆਧਾਰ ਰੀਲੀਜ਼ ਦੇ ਨਾਲ ਕਰਦਾ ਹੈ।

**ਸੁਰੱਖਿਆ ਨੋਟ:** 3.13.5 ਇੱਕ ਪੁਰਾਣਾ ਪੈਚ ਰੀਲੀਜ਼ ਹੈ, ਨਵੀਨਤਮ ਸੁਰੱਖਿਆ
ਰੀਲੀਜ਼ ਨਹੀਂ। ਸਿਰਫ਼ ਪਾਠਾਂ ਦੀ ਪਾਲਣਾ ਕਰਨ ਲਈ ਮੌਜੂਦਾ ਰੱਖ-ਰਖਾਅ ਵਾਲੇ ਵਾਤਾਵਰਣ ਨੂੰ ਪੁਰਾਣੇ ਸੰਸਕਰਣ ਉੱਤੇ ਨਾ ਲਿਆਓ।
ਨਵੇਂ ਰੋਜ਼ਾਨਾ ਕੰਮ ਲਈ ਮੌਜੂਦਾ ਸਮਰਥਿਤ 3.13 ਪੈਚ ਨੂੰ ਤਰਜੀਹ ਦਿਓ;
ਇਸੇ ਸਿਖਲਾਈ ਆਧਾਰ ਨੂੰ ਬਿਲਕੁਲ ਮੁੜ ਬਣਾਉਣ ਲਈ ਅਲੱਗ 3.13.5 ਵਾਤਾਵਰਣ ਵਰਤੋ।
ਇਹ [3.13.5 ਰੀਲੀਜ਼ ਪੰਨਾ](https://www.python.org/downloads/release/python-3135/)
ਇਸਦੇ ਅਧਿਕਾਰਤ ਇੰਸਟਾਲਰ ਦਿੰਦਾ ਹੈ।

ਕੋਰਸ ਦੀਆਂ ਨਿਰਭਰਤਾਵਾਂ ਨੂੰ ਪੁਰਾਣੇ ਗਲੋਬਲ Python ਵਾਤਾਵਰਣ ਨਾਲ ਨਾ ਮਿਲਾਓ।
Azure Machine Learning ਪਾਠਾਂ ਲਈ ਵੱਖਰਾ ਵਾਤਾਵਰਣ ਅਤੇ ਅਨੁਮਤੀ
ਜਾਂਚ-ਸੂਚੀ [ਪਾਠ 19](5-Data-Science-In-Cloud/19-Azure/README.md).

**Windows:**

1. ਇੱਕ ਸਮਰਥਿਤ Python 3.13 ਇੰਸਟਾਲਰ ਇੱਥੋਂ ਡਾਊਨਲੋਡ ਕਰੋ [python.org](https://www.python.org/downloads/), ਜਾਂ ਉੱਪਰ ਲਿੰਕ ਕੀਤੀ ਸਟੀਕ ਆਧਾਰ ਰੀਲੀਜ਼ ਵਰਤੋ।
2. ਇੰਸਟਾਲੇਸ਼ਨ ਦੌਰਾਨ, "Add Python to PATH" ਚੁਣੋ
3. ਇੰਸਟਾਲੇਸ਼ਨ ਦੀ ਜਾਂਚ ਕਰੋ:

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

ਜੇ ਇਹ ਸਮਰਥਿਤ 3.12/3.13 ਰੇਂਜ ਤੋਂ ਬਾਹਰ ਹੈ, ਤਾਂ ਸਮਰਥਿਤ ਇੰਟਰਪ੍ਰੀਟਰ ਇੰਸਟਾਲ ਕਰੋ
ਆਪਣੇ ਡਿਸਟ੍ਰੀਬਿਊਸ਼ਨ ਦੀਆਂ ਹਦਾਇਤਾਂ ਜਾਂ ਮਨਜ਼ੂਰਸ਼ੁਦਾ ਵਰਜ਼ਨ ਮੈਨੇਜਰ ਰਾਹੀਂ।
ਓਪਰੇਟਿੰਗ ਸਿਸਟਮ ਦਾ ਆਪਣਾ Python ਨਾ ਬਦਲੋ। macOS/Linux ਉੱਤੇ, ਹੇਠਾਂ ਦਿੱਤਾ ਵਰਚੁਅਲ ਵਾਤਾਵਰਣ ਬਣਾਉਣ ਲਈ
ਪ੍ਰਮਾਣਿਤ ਇੰਟਰਪ੍ਰੀਟਰ ਦੀ ਕਮਾਂਡ (ਉਦਾਹਰਨ ਲਈ `python3.13`) ਦੀ ਥਾਂ `python`
ਵਰਤੋ।

### ਕਦਮ 4: Python ਵਾਤਾਵਰਣ ਸੈੱਟ ਅੱਪ ਕਰੋ

ਨਿਰਭਰਤਾਵਾਂ ਨੂੰ ਅਲੱਗ ਰੱਖਣ ਲਈ ਵਰਚੁਅਲ ਵਾਤਾਵਰਣ ਵਰਤਣ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ।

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

ਜੇ ਤੁਹਾਡੀ ਸੰਸਥਾ PowerShell ਐਕਟੀਵੇਸ਼ਨ ਉੱਤੇ ਪਾਬੰਦੀ ਲਗਾਉਂਦੀ ਹੈ, ਤਾਂ ਇਸਦੀ ਨੀਤੀ ਨਾ ਬਦਲੋ: ਅਗਲੀਆਂ ਕਮਾਂਡਾਂ ਵਿੱਚ `.\venv\Scripts\python.exe` ਦੀ ਥਾਂ `python` ਵਰਤੋ।

### ਕਦਮ 5: Python ਪੈਕੇਜ ਇੰਸਟਾਲ ਕਰੋ

ਜਾਂਚੀ ਹੋਈ ਨਿਰਭਰਤਾ ਪ੍ਰੋਫ਼ਾਈਲ ਨੂੰ ਆਪਣੇ ਵਰਚੁਅਲ ਵਾਤਾਵਰਣ ਵਿੱਚ ਇੰਸਟਾਲ ਕਰੋ:

```bash
python -m pip install -r requirements.txt
python -m pip check
```

`requirements.in` ਸਿੱਧੀਆਂ ਨਿਰਭਰਤਾਵਾਂ ਦੀ ਸੂਚੀ ਦਿੰਦਾ ਹੈ; `requirements.txt` ਹੱਲ ਕੀਤੇ ਸੰਸਕਰਣ ਦਰਜ ਕਰਦਾ ਹੈ। ਆਪਣੀ ਸੰਸਥਾ ਦੀ ਪੈਕੇਜ ਸੰਰਚਨਾ ਇਸ ਰਿਪੋਜ਼ਟਰੀ ਤੋਂ ਬਾਹਰ ਰੱਖੋ। ਟੋਕਨ ਜਾਂ ਨਿੱਜੀ ਰਜਿਸਟਰੀ ਪਤੇ ਪ੍ਰੋਜੈਕਟ ਫ਼ਾਈਲਾਂ ਵਿੱਚ ਨਾ ਕਾਪੀ ਕਰੋ। R ਪਾਠਾਂ ਲਈ ਵੱਖਰੀ R ਇੰਸਟਾਲੇਸ਼ਨ ਅਤੇ ਉਨ੍ਹਾਂ ਵਿੱਚ ਸੂਚੀਬੱਧ ਪੈਕੇਜਾਂ ਦੀ ਲੋੜ ਹੁੰਦੀ ਹੈ [ਸੈੱਟਅੱਪ ਗਾਈਡ](3-Data-Visualization/R/README.md); Python ਪੈਕੇਜ ਇੰਸਟਾਲ ਕਰਨ ਨਾਲ R ਇੰਸਟਾਲ ਨਹੀਂ ਹੁੰਦਾ।

### ਕਦਮ 6: Node.js ਅਤੇ npm ਇੰਸਟਾਲ ਕਰੋ (Quiz App ਲਈ)

ਇਸਦੀ ਵਰਤੋਂ ਕਰੋ **Node.js 22.24 ਜਾਂ ਇਸ ਤੋਂ ਨਵਾਂ ਸਮਰਥਿਤ LTS, ਜੋ ਹਰ ਐਪ ਦੀ `engines` ਲੋੜ**, ਪੂਰੀ ਕਰਦਾ ਹੋਵੇ, npm ਦੇ ਨਾਲ। Node ਦੀ ਲੋੜ ਕੁਇਜ਼, ਵਿਜ਼ੂਅਲਾਈਜ਼ੇਸ਼ਨ ਵੈੱਬ ਪ੍ਰੋਜੈਕਟ ਅਤੇ PDF ਨਿਰਯਾਤ ਲਈ ਹੈ, ਸ਼ੁਰੂਆਤੀ Python ਸਕ੍ਰਿਪਟਾਂ ਲਈ ਨਹੀਂ।

**Windows/macOS:**

- ਇੱਥੋਂ ਡਾਊਨਲੋਡ ਕਰੋ [nodejs.org](https://nodejs.org/) (LTS ਸੰਸਕਰਣ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ)
- ਇੰਸਟਾਲਰ ਚਲਾਓ

**Linux:**
ਇਨ੍ਹਾਂ ਦੀ ਪਾਲਣਾ ਕਰੋ [ਅਧਿਕਾਰਤ Node.js ਇੰਸਟਾਲੇਸ਼ਨ ਹਦਾਇਤਾਂ](https://nodejs.org/en/download)
ਆਪਣੇ ਡਿਸਟ੍ਰੀਬਿਊਸ਼ਨ ਜਾਂ ਮਨਜ਼ੂਰਸ਼ੁਦਾ ਵਰਜ਼ਨ ਮੈਨੇਜਰ ਲਈ। ਜਾਂਚੋ ਕਿ ਚੁਣਿਆ ਹੋਇਆ
ਸੰਸਕਰਣ ਪ੍ਰੋਜੈਕਟ ਦੀ `engines` ਲੋੜ ਪੂਰੀ ਕਰਦਾ ਹੈ; ਡਿਸਟ੍ਰੀਬਿਊਸ਼ਨ ਦਾ ਡਿਫ਼ਾਲਟ
ਪੈਕੇਜ ਪੁਰਾਣਾ ਹੋ ਸਕਦਾ ਹੈ। ਬਿਨਾਂ ਜਾਂਚੇ ਡਾਊਨਲੋਡ ਨੂੰ ਵਿਸ਼ੇਸ਼ ਅਧਿਕਾਰਾਂ ਵਾਲੇ ਸ਼ੈੱਲ ਵਿੱਚ ਪਾਈਪ ਨਾ ਕਰੋ।

```bash
# Verify installation
node --version
npm --version
```

### ਕਦਮ 7: Quiz App ਦੀਆਂ ਨਿਰਭਰਤਾਵਾਂ ਇੰਸਟਾਲ ਕਰੋ

```bash
# Navigate to quiz app directory
cd quiz-app

# Install the exact locked dependencies
npm ci

# Return to root directory
cd ..
```

### ਕਦਮ 8: Docsify ਇੰਸਟਾਲ ਕਰੋ (ਵਿਕਲਪਿਕ)

ਦਸਤਾਵੇਜ਼ਾਂ ਨੂੰ ਸਥਾਨਕ ਤੌਰ ਉੱਤੇ ਸਰਵ ਕਰਨ ਲਈ:

```bash
npm install -g docsify-cli
```

ਸਥਾਨਕ ਹੋਸਟਿੰਗ ਦਾ ਮਤਲਬ ਆਫ਼ਲਾਈਨ ਵਰਤੋਂ ਨਹੀਂ ਹੈ: Docsify ਦੀਆਂ CDN ਸੰਪਤੀਆਂ, ਵੀਡੀਓ, ਬਾਹਰੀ ਲਿੰਕ ਅਤੇ ਕਲਾਉਡ ਸੇਵਾਵਾਂ ਲਈ ਹਾਲੇ ਵੀ ਨੈੱਟਵਰਕ ਪਹੁੰਚ ਦੀ ਲੋੜ ਹੈ।

## ਆਪਣੀ ਇੰਸਟਾਲੇਸ਼ਨ ਦੀ ਜਾਂਚ ਕਰੋ

### Python ਅਤੇ Jupyter ਦੀ ਜਾਂਚ ਕਰੋ

```bash
# Activate your virtual environment if not already activated
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Start JupyterLab
jupyter lab
```

ਤੁਹਾਡੇ ਬ੍ਰਾਊਜ਼ਰ ਵਿੱਚ Jupyter ਇੰਟਰਫੇਸ ਖੁੱਲ੍ਹਣਾ ਚਾਹੀਦਾ ਹੈ। ਕਿਸੇ ਪਾਠ ਦੀ `.ipynb` ਫ਼ਾਈਲ ਖੋਲ੍ਹੋ ਅਤੇ ਵਰਚੁਅਲ ਵਾਤਾਵਰਣ ਦਾ Python ਕਰਨਲ ਚੁਣੋ। ਇਸ ਤੋਂ ਪਹਿਲਾਂ ਕਿ ਤੁਸੀਂ **ਸਭ ਚਲਾਓ**. ਪਾਠ ਦੀਆਂ ਕਾਰਜਕਾਰੀ ਡਾਇਰੈਕਟਰੀ ਸੰਬੰਧੀ ਹਦਾਇਤਾਂ ਦੀ ਪਾਲਣਾ ਕਰੋ: ਕਈ ਨੋਟਬੁੱਕਾਂ ਆਪਣੇ ਡਾਇਰੈਕਟਰੀ ਦੇ ਮੁਤਾਬਕ ਡਾਟਾ ਲੋਡ ਕਰਦੀਆਂ ਹਨ।

ਰਿਪੋਜ਼ਟਰੀ ਦੇ ਮੁੱਖ ਫੋਲਡਰ ਤੋਂ ਸ਼ੁਰੂਆਤੀ ਉਦਾਹਰਨਾਂ ਦੀ ਜਾਂਚ ਕਰੋ:

```bash
python examples/01_hello_world_data_science.py
python examples/02_loading_data.py
python -m unittest discover -s scripts -p "test_*.py"
```

ਵੇਖੋ [VALIDATION.md](VALIDATION.md) ਅੰਗਰੇਜ਼ੀ ਨੋਟਬੁੱਕ, R, ਵੈੱਬ ਅਤੇ ਕਲਾਉਡ ਜਾਂਚ ਦੀਆਂ ਹੱਦਾਂ ਲਈ। ਸਥਾਨਕ ਜਾਂਚ ਸਫ਼ਲ ਹੋਣ ਨਾਲ ਭੁਗਤਾਨਯੋਗ Azure ਕਾਰਵਾਈਆਂ ਦੀ ਪੁਸ਼ਟੀ ਨਹੀਂ ਹੁੰਦੀ।

### Quiz ਐਪਲੀਕੇਸ਼ਨ ਦੀ ਜਾਂਚ ਕਰੋ

```bash
# Navigate to quiz app
cd quiz-app

# Start development server
npm run serve
```

Vite ਵੱਲੋਂ ਦਿਖਾਇਆ ਪਤਾ ਖੋਲ੍ਹੋ, ਜੋ ਆਮ ਤੌਰ ਉੱਤੇ `http://localhost:5173`ਹੁੰਦਾ ਹੈ। ਜੇ ਉਹ ਪੋਰਟ ਵਿਅਸਤ ਹੈ, ਤਾਂ Vite ਕੋਈ ਹੋਰ ਪੋਰਟ ਚੁਣ ਸਕਦਾ ਹੈ।

### ਦਸਤਾਵੇਜ਼ ਸਰਵਰ ਦੀ ਜਾਂਚ ਕਰੋ

```bash
# From the root directory of the repository
docsify serve
```

ਦਸਤਾਵੇਜ਼ ਇੱਥੇ ਉਪਲਬਧ ਹੋਣੇ ਚਾਹੀਦੇ ਹਨ `http://localhost:3000`.

## VS Code ਦੀ ਵਰਤੋਂ

VS Code ਦੀਆਂ Python ਅਤੇ Jupyter ਐਕਸਟੈਂਸ਼ਨਾਂ ਇੰਸਟਾਲ ਕਰੋ, ਰਿਪੋਜ਼ਟਰੀ ਖੋਲ੍ਹੋ ਅਤੇ ਇਸਦੇ ਅੰਦਰਲਾ ਇੰਟਰਪ੍ਰੀਟਰ ਚੁਣੋ `venv`. ਤੁਸੀਂ ਉੱਪਰ ਦਿੱਤੀਆਂ ਸਥਾਨਕ ਇੰਸਟਾਲੇਸ਼ਨ ਵਾਲੀਆਂ ਕਮਾਂਡਾਂ ਹੀ ਵਰਤ ਸਕਦੇ ਹੋ।

ਕੋਈ ਪਹਿਲਾਂ ਤੋਂ ਸ਼ਾਮਲ ਕੀਤੀ `.devcontainer` ਸੰਰਚਨਾ ਨਹੀਂ ਹੈ। ਜੇ ਤੁਸੀਂ ਇੱਕ ਬਣਾਉਣ ਦੀ ਚੋਣ ਕਰਦੇ ਹੋ, ਤਾਂ ਉਹੀ ਨਿਰਭਰਤਾ ਪ੍ਰੋਫ਼ਾਈਲ ਇੰਸਟਾਲ ਕਰੋ ਅਤੇ ਕਲਾਸ ਨਾਲ ਸਾਂਝੀ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ ਇਸਦੀ ਜਾਂਚ ਕਰੋ; ਸਿਰਫ਼ “Reopen in Container” ਕਰਨਾ ਕੋਰਸ ਦਾ ਪੂਰਾ ਸੈੱਟਅੱਪ ਨਹੀਂ ਹੈ।

## ਅਗਲੇ ਕਦਮ

- ਵੇਖੋ [README.md](README.md) ਪਾਠਕ੍ਰਮ ਦੀ ਜਾਣ-ਪਛਾਣ ਲਈ
- ਪੜ੍ਹੋ [USAGE.md](USAGE.md) ਆਮ ਕਾਰਜ-ਵਿਧੀਆਂ ਅਤੇ ਉਦਾਹਰਨਾਂ ਲਈ
- ਵੇਖੋ [TROUBLESHOOTING.md](TROUBLESHOOTING.md) ਜੇ ਤੁਹਾਨੂੰ ਸਮੱਸਿਆਵਾਂ ਆਉਣ
- ਵੇਖੋ [CONTRIBUTING.md](CONTRIBUTING.md) ਜੇ ਤੁਸੀਂ ਯੋਗਦਾਨ ਦੇਣਾ ਚਾਹੁੰਦੇ ਹੋ

## ਮਦਦ ਪ੍ਰਾਪਤ ਕਰੋ

ਜੇ ਤੁਹਾਨੂੰ ਸਮੱਸਿਆਵਾਂ ਆਉਣ:

1. ਵੇਖੋ [TROUBLESHOOTING.md](TROUBLESHOOTING.md) ਗਾਈਡ
2. ਖੋਜੋ [GitHub Issues](https://github.com/microsoft/Data-Science-For-Beginners/issues)
3. ਸ਼ਾਮਲ ਹੋਵੋ [ਸਾਡੀ Discord ਕਮਿਊਨਿਟੀ](https://aka.ms/ds4beginners/discord)
4. ਆਪਣੀ ਸਮੱਸਿਆ ਬਾਰੇ ਵਿਸਤ੍ਰਿਤ ਜਾਣਕਾਰੀ ਦੇ ਕੇ ਨਵਾਂ ਇਸ਼ੂ ਬਣਾਓ

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->