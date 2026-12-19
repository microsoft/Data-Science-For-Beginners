# 설치 안내

이 안내서는 초보자를 위한 데이터 과학 교육과정을 진행할 수 있도록 환경을 설정하는 데 도움을 줍니다.

## 목차

- [필수 사전 요구 사항](#prerequisites)
- [빠른 시작 옵션](#quick-start-options)
- [로컬 설치](#local-installation)
- [설치 확인](#verify-your-installation)

## 필수 사전 요구 사항

시작하기 전에 다음 항목을 준비하세요.

- 명령줄 사용에 대한 기본적인 이해/터미널
- GitHub 계정 (무료)
- 초기 설정에 필요한 안정적인 인터넷 연결

## 빠른 시작 옵션

### 옵션 1: GitHub Codespaces

GitHub Codespaces는 브라우저에서 개발용 머신을 제공합니다. 이 저장소는 사용자 지정 Dev Container 구성을 제공하지 않으므로 Codespace를 열어도 **과정의 종속 항목을 설치하지** 않습니다.

1. 다음으로 이동합니다: [저장소](https://github.com/microsoft/Data-Science-For-Beginners)
2. 다음을 클릭합니다: **Code** 드롭다운 메뉴
3. 다음을 선택합니다: **Codespaces** 탭
4. 다음을 클릭합니다: **Create codespace on main**
5. 환경이 초기화될 때까지 기다린 다음, 아래 3~5단계를 Codespace의 터미널에서 진행합니다.

계정의 Codespaces 사용 가능량을 확인하고 작업이 끝나면 Codespace를 중지하세요. 브라우저 기반 개발은 편리하지만, 사용 가능량을 초과한 컴퓨팅에는 요금이 부과될 수 있습니다.

### 옵션 2: 로컬 개발

자신의 컴퓨터에서 작업하려면 아래의 자세한 안내를 따르세요.

## 로컬 설치

### 1단계: Git 설치

저장소를 복제하고 변경 사항을 추적하려면 Git이 필요합니다.

**Windows:**

- 다음에서 다운로드하세요: [git-scm.com](https://git-scm.com/download/win)
- 기본 설정으로 설치 프로그램을 실행합니다.

**macOS:**

- Homebrew를 통해 설치합니다: `brew install git`
- 또는 다음에서 다운로드하세요: [git-scm.com](https://git-scm.com/download/mac)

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

### 2단계: 저장소 복제

```bash
# Clone the repository
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# Navigate to the directory
cd Data-Science-For-Beginners
```

### 3단계: Python 및 Jupyter 설치

재현 가능한 교육 기준 환경은 **CPython 3.13.5**. 입니다. 과정의 종속 항목
프로필은 Python 3.12와 현재 Python 3.13 유지 관리 릴리스도 지원하며,
CI는 Linux와 Windows에서 이러한 버전과 정확한 기준 환경을 함께 검사합니다.

**보안 참고 사항:** 3.13.5는 최신 보안 릴리스가 아니라 오래된 패치 릴리스입니다.
수업을 따라가기 위해 기존의 유지 관리되는 환경을 이전 버전으로 낮추지 마세요.
새로운 일상 작업에는 현재 지원되는 3.13 패치를 사용하는 것이 좋습니다. 정확한 교육 기준 환경을 재현해야 할 때는
격리된 3.13.5 환경을 사용하세요.
공식 설치 프로그램은 [3.13.5 릴리스 페이지에서](https://www.python.org/downloads/release/python-3135/)
제공됩니다.

과정의 종속 항목을 오래된 전역 Python 환경에 함께 설치하지 마세요.
Azure Machine Learning 수업에는 별도의 환경 및 권한
점검 목록이 [19과에 있습니다.](5-Data-Science-In-Cloud/19-Azure/README.md).

**Windows:**

1. 지원되는 Python 3.13 설치 프로그램을 다음에서 다운로드하세요: [python.org](https://www.python.org/downloads/)또는 위에 링크된 정확한 기준 릴리스를 사용하세요.
2. 설치 중에 "Add Python to PATH"를 선택합니다.
3. 설치를 확인합니다:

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

지원되는 3.12~/3.13 범위를 벗어나는 경우,
배포판의 안내 또는 승인된 버전 관리자를 통해 지원되는 인터프리터를 설치하세요.
운영 체제 자체의 Python을 교체하지 마세요. macOS나/Linux에서는
검증된 인터프리터의 명령을 (예를 들어 `python3.13`) 대신 `python`
아래에서 가상 환경을 만들 때 사용하세요.

### 4단계: Python 환경 설정

종속 항목을 격리된 상태로 유지하려면 가상 환경을 사용하는 것이 좋습니다.

```bash
# From the repository root, create a virtual environment
python -m venv venv
```

**PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

**명령 프롬프트:**

```cmd
venv\Scripts\activate.bat
```

**macOS/Linux:**

```bash
source venv/bin/activate
```

조직에서 PowerShell 활성화를 제한하는 경우, 정책을 변경하지 말고 `.\venv\Scripts\python.exe` 대신 `python` 이후 명령에서 사용하세요.

### 5단계: Python 패키지 설치

확인된 종속 항목 프로필을 가상 환경에 설치합니다:

```bash
python -m pip install -r requirements.txt
python -m pip check
```

`requirements.in` 에는 직접 종속 항목이 나열되어 있고, `requirements.txt` 에는 해결된 버전이 기록되어 있습니다. 조직의 패키지 설정은 이 저장소 외부에 두세요. 토큰이나 비공개 레지스트리 주소를 프로젝트 파일에 복사하지 마세요. R 수업에는 별도의 R 설치와 해당 수업의 [설정 안내서](3-Data-Visualization/R/README.md)에 나열된 패키지가 필요합니다. Python 패키지를 설치해도 R은 설치되지 않습니다.

### 6단계: Node.js 및 npm 설치 (퀴즈 앱용)

다음 버전을 사용하세요: **Node.js 22.24 또는 각 앱의 `engines` 요구 사항을 충족하는 지원되는 최신 LTS 버전**, (npm 포함). Node는 퀴즈, 시각화 웹 프로젝트, PDF 내보내기에 필요하며, 입문용 Python 스크립트에는 필요하지 않습니다.

**Windows/macOS:**

- 다음에서 다운로드하세요: [nodejs.org](https://nodejs.org/) (LTS 버전을 권장합니다.)
- 설치 프로그램을 실행합니다.

**Linux:**
배포판 또는 승인된 버전 관리자를 위한 [공식 Node.js 설치 안내](https://nodejs.org/en/download)
를 따르세요. 선택한 버전이 프로젝트의
요구 사항을 `engines` 충족하는지 확인하세요. 배포판의 기본
패키지는 오래된 버전일 수 있습니다. 검토하지 않은 다운로드를 권한이 필요한 셸에 파이프로 전달하지 마세요.

```bash
# Verify installation
node --version
npm --version
```

### 7단계: 퀴즈 앱 종속 항목 설치

```bash
# Navigate to quiz app directory
cd quiz-app

# Install the exact locked dependencies
npm ci

# Return to root directory
cd ..
```

### 8단계: Docsify 설치 (선택 사항)

문서를 로컬에서 제공하려면 다음을 따르세요:

```bash
npm install -g docsify-cli
```

로컬 호스팅은 오프라인 작동과 다릅니다. Docsify의 CDN 에셋, 동영상, 외부 링크, 클라우드 서비스에는 여전히 네트워크 연결이 필요합니다.

## 설치 확인

### Python 및 Jupyter 테스트

```bash
# Activate your virtual environment if not already activated
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Start JupyterLab
jupyter lab
```

브라우저에서 Jupyter 인터페이스가 열립니다. 수업 파일을 열고 `.ipynb` 가상 환경의 Python 커널을 선택하세요. 실행 전에 커널을 다시 시작하세요. **모두 실행**. 수업의 작업 디렉터리 안내를 따르세요. 많은 노트북이 자체 디렉터리를 기준으로 데이터를 불러옵니다.

저장소 루트에서 입문 예제를 확인합니다:

```bash
python examples/01_hello_world_data_science.py
python examples/02_loading_data.py
python -m unittest discover -s scripts -p "test_*.py"
```

영어 노트북, R, 웹, 클라우드의 검증 범위는 [VALIDATION.md](VALIDATION.md) 를 참조하세요. 로컬 검사에 성공해도 유료 Azure 작업이 검증되는 것은 아닙니다.

### 퀴즈 애플리케이션 테스트

```bash
# Navigate to quiz app
cd quiz-app

# Start development server
npm run serve
```

Vite가 표시하는 주소를 엽니다. 보통 `http://localhost:5173`입니다. 해당 포트가 사용 중이면 Vite가 다른 포트를 선택할 수 있습니다.

### 문서 서버 테스트

```bash
# From the root directory of the repository
docsify serve
```

문서는 다음 주소에서 이용할 수 있어야 합니다: `http://localhost:3000`.

## VS Code 사용

VS Code의 Python 및 Jupyter 확장을 설치하고 저장소를 연 다음, `venv`내부의 인터프리터를 선택하세요. 위의 로컬 설치와 동일한 명령을 사용할 수 있습니다.

저장소에 포함된 `.devcontainer` 설정은 없습니다. 직접 설정을 만들기로 했다면 동일한 종속 항목 프로필을 설치하고, 반에 공유하기 전에 이를 검증하세요. “Reopen in Container”만으로는 과정 설정이 완성되지 않습니다.

## 다음 단계

- 교육과정 개요는 [README.md](README.md) 에서 확인하세요.
- 일반적인 워크플로와 예제는 [USAGE.md](USAGE.md) 를 읽어보세요.
- 문제가 발생하면 [TROUBLESHOOTING.md](TROUBLESHOOTING.md) 를 확인하세요.
- 기여하려면 [CONTRIBUTING.md](CONTRIBUTING.md) 를 살펴보세요.

## 도움 받기

문제가 발생하면 다음을 수행하세요:

1. 다음 안내서를 확인하세요: [TROUBLESHOOTING.md](TROUBLESHOOTING.md) 안내서
2. 기존 [GitHub Issues](https://github.com/microsoft/Data-Science-For-Beginners/issues)
3. 에서 검색하세요. [Discord 커뮤니티에](https://aka.ms/ds4beginners/discord)
4. 참여하세요. 문제에 대한 자세한 정보를 포함해 새 이슈를 작성하세요.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->