# 문제 해결 가이드

이 가이드는 초보자를 위한 데이터 과학 교육과정을 진행하면서 겪을 수 있는 일반적인 문제의 해결 방법을 제공합니다.

## 목차

- [Python 및 Jupyter 문제](#python-and-jupyter-issues)
- [패키지 및 종속성 문제](#package-and-dependency-issues)
- [Jupyter Notebook 문제](#jupyter-notebook-issues)
- [퀴즈 애플리케이션 문제](#quiz-application-issues)
- [Git 및 GitHub 문제](#git-and-github-issues)
- [Docsify 문서 문제](#docsify-documentation-issues)
- [데이터 및 파일 문제](#data-and-file-issues)
- [성능 문제](#performance-issues)
- [추가 도움 받기](#getting-additional-help)

## Python 및 Jupyter 문제

### Python을 찾을 수 없거나 버전이 잘못됨

**문제:** `python: command not found` 또는 잘못된 Python 버전

**해결 방법:**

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

**Windows 해결 방법:**

1. 다음에서 Python을 다시 설치합니다 [python.org](https://www.python.org/)
2. 설치하는 동안 "Add Python to PATH"를 선택합니다
3. 터미널을 다시 시작합니다/명령 프롬프트

### 가상 환경 활성화 문제

**문제:** 가상 환경이 활성화되지 않음

**해결 방법:**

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

**활성화 확인:**

```bash
# Your prompt should show (venv)
# Check Python location
python -c "import sys; print(sys.executable)"  # Should point to venv
```

### Jupyter 커널 문제

**문제:** "커널을 찾을 수 없음" 또는 "커널이 계속 종료됨"

**해결 방법:**

```bash
# Reinstall kernel
python -m ipykernel install --user --name=datascience --display-name="Python (Data Science)"

# Or use the default kernel
python -m ipykernel install --user

# Restart Jupyter
jupyter lab
```

**문제:** Jupyter에서 Python 버전이 잘못됨

**해결 방법:**

```bash
# Install Jupyter in your virtual environment
source venv/bin/activate  # Activate first
python -m pip install -r requirements.txt

# Register the kernel
python -m ipykernel install --user --name=venv --display-name="Python (venv)"

# In Jupyter, select Kernel -> Change kernel -> Python (venv)
```

## 패키지 및 종속성 문제

### 가져오기 오류

**문제:** `ModuleNotFoundError: No module named 'pandas'` (또는 기타 패키지)

**해결 방법:**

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

### Pip 설치 실패

**문제:** `pip install` 권한 오류와 함께 실패함

**해결 방법:**

```bash
# Use --user flag
pip install --user package-name

# Or use virtual environment (recommended)
python -m venv venv
source venv/bin/activate
pip install package-name
```

**문제:** `pip install` SSL 인증서 오류와 함께 실패함

**해결 방법:**

시스템 시계, 프록시 설정 및 인증서 체인을 확인합니다. 관리되는 네트워크를 사용하는 경우 관리자에게 승인된 패키지 설정과 CA 인증서를 문의합니다. 인증서 확인을 활성화된 상태로 유지하고, 신뢰 확인 실패를 우회하기 위해 `--trusted-host` 를 사용하지 마세요. 비공개 피드 주소나 자격 증명을 교육과정 파일에 복사하지 마세요.

### 패키지 버전 충돌

**문제:** 호환되지 않는 패키지 버전

**해결 방법:**

```bash
# Create fresh virtual environment
python -m venv venv-new
source venv-new/bin/activate  # or venv-new\Scripts\activate on Windows

# Install the course's resolved profile from the repository root
python -m pip install -r requirements.txt
python -m pip check
```

## Jupyter Notebook 문제

### Jupyter가 시작되지 않음

**문제:** `jupyter lab` 명령을 찾을 수 없음

**해결 방법:**

```bash
# Install the course environment
python -m pip install -r requirements.txt

# Or use python -m
python -m jupyter lab
```

### 노트북이 로드되거나 저장되지 않음

**문제:** "노트북을 로드하지 못했습니다" 또는 저장 오류

**해결 방법:**

1. 파일 권한을 확인합니다

```bash
# Make sure you have write permissions
ls -l notebook.ipynb
chmod 644 notebook.ipynb  # If needed
```

2. 파일 손상 여부를 확인합니다

```bash
# Try opening in text editor to check JSON structure
# Copy content to new notebook if corrupted
```

3. 작업 사본을 저장한 후 JupyterLab을 닫았다가 다시 엽니다. 파일 자체가 잘못된 JSON이라면 브라우저 캐시를 지워도 복구되지 않습니다. 저장하지 않은 작업을 덮어쓰지 않도록 주의하면서 원본 저장소 버전과 비교합니다.

### 셀을 실행할 수 없음

**문제:** 셀이 "In [*]" 상태에서 멈췄거나 실행에 너무 오래 걸림

**해결 방법:**

1. **커널 중단**: "Interrupt" 버튼을 클릭하거나 다음을 누릅니다 `I, I`
2. **커널 다시 시작**: 커널 메뉴 → 다시 시작
3. **무한 루프 확인** 코드에서
4. **출력 지우기**: 셀 → 모든 출력 → 지우기

### 그래프가 표시되지 않음

**문제:** `matplotlib` 노트북에 그래프가 표시되지 않음

**해결 방법:**

```python
# Add magic command at the top of notebook
%matplotlib inline

import matplotlib.pyplot as plt

# Create plot
plt.plot([1, 2, 3, 4])
plt.show()  # Make sure to call show()
```

**선택적 대화형 그래프:** 호환되는 것을 설치합니다 `ipympl` 다음 노트북 전용 매직 명령을 사용하기 전에 환경에 백엔드를 설치합니다. 표준 교육과정 검사에는 정적 그래프를 사용하므로 대화형 백엔드가 필요하지 않습니다.

```python
%matplotlib widget
```

## 퀴즈 애플리케이션 문제

### npm ci 실패

**문제:** 실행 중 오류 `npm ci`

**해결 방법:**

```bash
# Check the supported Node/npm versions first
node --version
npm --version
cd quiz-app
npm ci
```

저장소에 포함된 잠금 파일을 그대로 유지합니다. 종속성 충돌을 숨기려고 삭제하거나 `--legacy-peer-deps` 를 사용하지 마세요. 오류가 인증 또는 네트워크와 관련된 경우 조직에서 승인한 패키지 설정을 사용합니다. 지원 요청에는 정확한 오류와 런타임 버전을 포함하되, 토큰과 비공개 호스트 세부 정보는 제거합니다.

### 퀴즈 앱이 시작되지 않음

**문제:** `npm run serve` 실패함

**해결 방법:**

```bash
# Check Node.js version
node --version  # Check quiz-app/package.json engines; Node 22.24 is a course baseline

# Reinstall dependencies
cd quiz-app
npm ci

# Try different port
npm run serve -- --port 5174
```

### 포트가 이미 사용 중임

**문제:** 퀴즈 앱의 기본 포트인 5173이 이미 사용 중입니다.

**해결 방법:** Vite에서 출력한 주소를 사용합니다. Vite가 다른 포트를 선택할 수도 있습니다. 또는 사용하지 않는 포트를 명시적으로 선택합니다. 포트를 비우려고 관련 없는 애플리케이션을 종료하지 마세요.

```bash
# From quiz-app
npm run serve -- --port 5174
```

### 퀴즈가 로드되지 않거나 빈 페이지가 표시됨

**문제:** 퀴즈 앱이 로드되지만 빈 페이지가 표시됨

**해결 방법:**

1. 브라우저 콘솔에서 오류를 확인합니다 (F12)
2. 브라우저 캐시와 쿠키를 지웁니다
3. 다른 브라우저를 사용해 봅니다
4. JavaScript가 활성화되어 있는지 확인합니다
5. 광고 차단기가 방해하는지 확인합니다

```bash
# Rebuild the app
npm run build
npm run serve
```

## Git 및 GitHub 문제

### Git을 인식하지 못함

**문제:** `git: command not found`

**해결 방법:**

**Windows:**

- 다음에서 Git을 설치합니다 [git-scm.com](https://git-scm.com/)
- 설치한 후 터미널을 다시 시작합니다

**macOS:**

> **참고:** Homebrew가 설치되어 있지 않다면 다음 지침을 따라 [https://brew.sh/](https://brew.sh/) 먼저 설치하세요.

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

### 복제 실패

**문제:** `git clone` 인증 오류와 함께 실패함

**해결 방법:**

```bash
# Use HTTPS URL
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# If you have 2FA enabled on GitHub, use Personal Access Token
# Create token at: https://github.com/settings/tokens
# Use token as password when prompted
```

### 권한 거부됨 (publickey)

**문제:** SSH 키 인증 실패

**해결 방법:**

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

## Docsify 문서 문제

### Docsify 명령을 찾을 수 없음

**문제:** `docsify: command not found`

**해결 방법:**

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

### 문서가 로드되지 않음

**문제:** Docsify는 실행되지만 콘텐츠가 로드되지 않음

**해결 방법:**

```bash
# Ensure you're in the repository root
cd Data-Science-For-Beginners

# Check for index.html
ls index.html

# Serve with specific port
docsify serve --port 3000

# Check browser console for errors (F12)
```

### 이미지가 표시되지 않음

**문제:** 이미지에 깨진 링크 아이콘이 표시됨

**해결 방법:**

1. 이미지 경로가 상대 경로인지 확인합니다
2. 저장소에 이미지 파일이 있는지 확인합니다
3. 브라우저 캐시를 지웁니다
4. 파일 확장자가 일치하는지 확인합니다 (일부 시스템에서는 대소문자를 구분합니다)

## 데이터 및 파일 문제

### 파일을 찾을 수 없음 오류

**문제:** `FileNotFoundError` 데이터를 로드할 때

**해결 방법:**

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

### CSV 읽기 오류

**문제:** CSV 파일을 읽을 때 오류 발생

**해결 방법:**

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

### 대규모 데이터 세트에서 메모리 오류 발생

**문제:** `MemoryError` 대용량 파일을 로드할 때

**해결 방법:**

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

## 성능 문제

### 노트북 성능 저하

**문제:** 노트북 실행 속도가 매우 느림

**해결 방법:**

1. **커널을 다시 시작하고 출력을 지웁니다**
   - 커널 → 다시 시작 및 출력 지우기

2. **사용하지 않는 노트북을 닫습니다**

3. **코드를 최적화합니다:**

```python
# Use vectorized operations instead of loops
# Bad:
result = []
for x in data:
    result.append(x * 2)

# Good:
result = data * 2  # NumPy/Pandas vectorization
```

4. **대규모 데이터 세트를 샘플링합니다:**

```python
# Work with sample during development
df_sample = df.sample(n=min(1000, len(df)), random_state=42)
```

### 브라우저 충돌

**문제:** 브라우저가 충돌하거나 응답하지 않음

**해결 방법:**

1. 사용하지 않는 탭을 닫습니다
2. 브라우저 캐시를 지웁니다
3. 브라우저 메모리를 늘립니다 (Chrome: `chrome://settings/system`)
4. 대신 JupyterLab을 사용합니다:

```bash
pip install jupyterlab
jupyter lab
```

## 추가 도움 받기

### 도움을 요청하기 전에

1. 이 문제 해결 가이드를 확인합니다
2. 다음에서 검색합니다 [GitHub Issues](https://github.com/microsoft/Data-Science-For-Beginners/issues)
3. 다음 문서를 검토합니다 [INSTALLATION.md](INSTALLATION.md) 및 [USAGE.md](USAGE.md)
4. 오류 메시지를 온라인에서 검색해 봅니다

### 도움 요청 방법

이슈를 작성하거나 도움을 요청할 때 다음 정보를 포함하세요:

1. **운영 체제**: Windows, macOS 또는 Linux (사용 중인 배포판)
2. **Python 버전**: 실행 명령 `python --version`
3. **오류 메시지**: 전체 오류 메시지를 복사합니다
4. **재현 단계**: 오류가 발생하기 전에 수행한 작업
5. **시도한 방법**: 이미 시도한 해결 방법

**예시:**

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

### 커뮤니티 리소스

- **GitHub Issues**: [재현 가능한 강의 또는 샘플 버그를 보고합니다](https://github.com/microsoft/Data-Science-For-Beginners/issues/new)
- **Discord**: [전용 채널에서 교육과정이나 설정 관련 질문을 합니다](https://aka.ms/foundry/discord)
- **Microsoft Learn**: [Q&A 포럼](https://docs.microsoft.com/answers/)

### 관련 문서

- [INSTALLATION.md](INSTALLATION.md) - 설정 지침
- [USAGE.md](USAGE.md) - 교육과정 사용 방법
- [CONTRIBUTING.md](CONTRIBUTING.md) - 기여 방법
- [README.md](README.md) - 프로젝트 개요

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->