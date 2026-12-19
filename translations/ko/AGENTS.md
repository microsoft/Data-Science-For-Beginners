# AGENTS.md

## 프로젝트 개요

Data Science for Beginners는 Microsoft Azure Cloud Advocates가 만든 포괄적인 10주, 20개 강의 과정입니다. 이 저장소는 Jupyter 노트북, 대화형 퀴즈, 실습 과제를 포함한 프로젝트 기반 수업을 통해 데이터 과학의 기초 개념을 가르치는 학습 자료입니다.

학습자 여정은 [study_guide.md](study_guide.md) 에서 확인하고,
[INSTALLATION.md](INSTALLATION.md) 지원 환경은
[VALIDATION.md](VALIDATION.md) 승인 검사는
[CHANGELOG.md](CHANGELOG.md) 영문 개정 기록은 여기서 확인하세요.

**주요 기술:**

- **Jupyter 노트북**: Python 3을 사용하는 주요 학습 매체
- **Python 라이브러리**: 데이터 분석 및 시각화를 위한 pandas, numpy, matplotlib
- **Vue.js 3 및 Vite**: 퀴즈 애플리케이션 (quiz-app 폴더)
- **Docsify**: 로컬 문서 호스팅. CDN 에셋에는 여전히 네트워크 액세스가 필요합니다
- **Node.js/npm**: JavaScript 구성 요소의 패키지 관리
- **Markdown**: 모든 강의 콘텐츠와 문서
- **R 및 SQL**: 별도의 R 예제와 로컬 관계형 데이터 연습
- **Azure Machine Learning SDK v2**: 일반 표 형식 데이터의 머신 러닝. 별도의 Python 환경과 실시간 서비스 검증이 필요합니다

**아키텍처:**

- 다양한 언어로 번역된 교육용 저장소
- 강의 모듈로 구성 (1-Introduction부터 6-Data-Science-In-Wild까지)
- 각 강의에는 README, 노트북, 과제 및 퀴즈가 포함됩니다
- 강의 전 평가용 독립형 Vue.js 퀴즈 애플리케이션/강의 후 평가
- 문서에 설명된 설정을 마친 뒤 GitHub Codespaces를 사용할 수 있습니다. 저장소에는 Dev Container 구성이 포함되어 있지 않습니다

## 범위 및 안전

영문 교육 과정 작업에서는 생성된 번역이 아니라 작성 원본을 변경하세요
번역. `scripts/english-manifest.json` 원본 목록을 정의합니다.
여기에는 `quiz-app/src/assets/translations/en` 에 대한 명시적 예외로
가 포함됩니다.

- 다른 모든 번역 트리, 현지화된 노트북 및 생성된
  루트 문서의 CO-OP TRANSLATOR 블록은 그대로 유지하세요.
- 20개 강의의 순서, 퀴즈 식별자 및 의도적인 학습자 TODO를 유지하세요.
  테스트를 통과시키기 위해 연습 문제를 완성된 해답으로 바꾸지 마세요.
- 18~19강에서는 기존 Azure Machine Learning을 유지하세요. 관련 Foundry 또는
  생성형 AI 교육 과정은 선택적 확장 기능이지 대체 플랫폼이 아닙니다.
- 자격 증명, 계정별 설정, 테스트에서 생성된 데이터 세트,
  모델 다운로드 및 실행된 노트북 출력을 커밋에 포함하지 마세요.
- 명시적으로 승인된 Azure 리소스만 사용하세요. 실시간 테스트 전에 계정,
  구독, 지역 및 리소스 소유권을 정하세요. 테스트 통과를 위해
  인증, 정책 또는 공유 리소스 설정을 약화하지 마세요.

## 설정 명령

### 저장소 설정

```bash
# Clone the repository (if not already cloned)
git clone https://github.com/microsoft/Data-Science-For-Beginners.git
cd Data-Science-For-Beginners
```

### Python 환경 설정

로컬 교육 프로필은 Python 3.12 및 3.13을 지원합니다. CI에서는
정확히 CPython 3.13.5 기준도 검사합니다. 이는 보안 패치가 더 늦게 나온 버전을 피하라는 권고가 아니라
재현성을 위한 이전 기준입니다. 로컬 및 Azure
ML 종속성 프로필을 혼합하지 마세요.

PowerShell에서는 활성화 정책을 변경하지 않고도 환경을 사용할 수 있습니다:

```powershell
python -m venv venv
.\venv\Scripts\python.exe -m pip install -r requirements.txt
.\venv\Scripts\python.exe -m pip check
```

다른 셸의 경우 활성화 안내를 따르세요 `INSTALLATION.md`.
아래 명령은 사용할 환경이 활성화되어 있다고 가정합니다. 그렇지 않으면 해당 환경의
전체 인터프리터 경로를 사용하세요. 다음을 직접 종속성 `requirements.in` 명세로,
다음을 해결된 프로필로 간주하세요. 종속성 `requirements.txt` 변경 사항은 테스트하고, 고정된 버전을 제한 없는
설치로 대체하지 마세요 `latest` .

### 퀴즈 애플리케이션 설정

```bash
# Navigate to quiz app
cd quiz-app

# Restore the checked-in dependency versions
npm ci

# Start development server
npm run serve

# Build for production
npm run build

# Run automated quiz checks
npm test

# Run lint checks
npm run lint
```

프로젝트의 `engines` 필드를 충족하는 Node.js 릴리스를 사용하세요. Vite
개발 URL은 일반적으로 `http://localhost:5173`입니다. 포트가 사용 중이면 서버가 표시한 주소를
사용하세요.

### Docsify 문서 서버

```bash
# Install Docsify globally
npm install -g docsify-cli

# Serve documentation locally
docsify serve

# Documentation will be available at localhost:3000
```

### 시각화 프로젝트 설정

meaningful-visualizations와 같은 시각화 프로젝트의 경우 (13강):

```powershell
# Navigate to starter or solution folder
cd 3-Data-Visualization\13-meaningful-visualizations\starter

# Restore dependencies
npm ci

# Start development server
npm run serve

# Build for production
npm run build

# Lint files
npm run lint
```

13강에서는 기존 그래프 구성 요소를 위해 Vue의 호환성 빌드를 의도적으로 사용합니다.
와 `vue` 의 `@vue/compat` 버전을 일치시키고 종속성 또는 구성 요소를 변경한 뒤 그래프 동작
테스트를 실행하세요.

## 개발 워크플로

### Jupyter 노트북 사용

1. 저장소 루트에서 Jupyter를 시작하세요: `jupyter notebook`
2. 원하는 강의 폴더로 이동합니다
3. 연습 문제를 수행하려면 `.ipynb` 파일을 여세요
4. 노트북에 선언된 작업 디렉터리와 지원 데이터 경로를 따르세요
5. 대부분의 노트북은 pandas, numpy 및 matplotlib를 사용합니다. 설치되어 있는지 확인하세요

### 강의 구조

각 강의에는 일반적으로 다음이 포함됩니다:

- `README.md` - 이론과 예제가 포함된 주요 강의 콘텐츠
- `notebook.ipynb` - 실습용 Jupyter 노트북 연습
- `assignment.ipynb` 또는 `assignment.md` - 연습 과제
- `solution/` 폴더 - 해답 노트북과 코드
- `images/` 폴더 - 지원 시각 자료

### 퀴즈 애플리케이션 개발

- 개발 중 핫 리로드를 지원하는 Vue.js 3 애플리케이션과 Vite
- 퀴즈는 다음 위치에 저장됩니다 `quiz-app/src/assets/translations/`
- 각 언어에는 자체 번역 폴더가 있습니다 (en, fr, es 등)
- 퀴즈 번호는 0부터 시작해 39까지 올라갑니다 (총 40개 퀴즈)

### 번역 추가

- 번역은 저장소 루트의 `translations/` 폴더에 배치합니다
- 각 언어에는 영어와 동일한 전체 강의 구조가 있습니다
- 저장소에 체크인된 Co-op Translator 구성은 다음 위치에 있으며
  `.github/PULL_REQUEST_TEMPLATE/co-op-translator.yml`활성 워크플로가 아닙니다.
  콘텐츠를 다시 생성하기 전에 유지 관리자의 번역 프로세스를 확인하세요.
- 번역 변경은 별도 작업입니다. 해당 언어의 `AGENTS.md`
  를 읽고 생성된 구조를 유지하세요. 영문 전용
  개정에는 포함하지 마세요.

## 테스트 안내

### 퀴즈 애플리케이션 테스트

```bash
cd quiz-app

# Run lint checks
npm run lint

# Check quiz catalog, scoring and routing behavior
npm test

# Test build process
npm run build

# Manual testing: Start dev server and verify quiz functionality
npm run serve
```

### 노트북 테스트

- 실행 `python scripts\validate_notebooks.py --execute --output-dir <absolute-artifact-directory>` 저장소 루트에서. 출력 디렉터리는 체크아웃 외부에 있어야 합니다
- 영문 에셋 목록을 `scripts/python-assets.json` 현재 상태로 유지하세요
- 의도적인 학습자 TODO와 범위가 좁게 명시된 교육 예외를 유지하세요
- 데이터 파일에 액세스할 수 있고 출력이 올바르게 생성되는지 확인하세요
- 시각화가 올바르게 렌더링되는지 확인하세요
- 실행 `python -m unittest discover -s scripts -p "test_*.py"` 입문 예제 및 실행기 안전장치의 경우
- R, 스프레드시트, 브라우저 및 실시간 Azure 경로는 별도로 검증하세요. 자세한 내용은 다음을 참조하세요 `VALIDATION.md`
- 로컬 노트북 실행기는 별도 프로필의 에셋을 유료 서비스를 실행하는 대신 차단된 것으로 보고합니다.
  일반적인 로컬 범위에서 성공해도 전체 강의를 통과한 것은 아닙니다. 다음은
  필요한 모든 프로필을 사용할 수 있을 때만 `--require-all` 사용하세요.
  스프레드시트 및 데이터베이스 테스트

### 저장소 루트에서 로컬 데이터베이스 및 스프레드시트 도우미 회귀 테스트를 실행하세요:

저장소 루트에서 로컬 데이터베이스 및 스프레드시트 도우미 회귀 테스트를 실행하세요:
두 번째 명령에는 LibreOffice Calc와 Poppler가 필요합니다. 이 명령은

```console
python -m unittest discover -s 2-Working-With-Data/tests -v
python 2-Working-With-Data/tests/validate_spreadsheets.py
```

임시 통합 문서 사본을 다시 계산하고 차트를 렌더링합니다. 엔진이 없으면 통과가 아니라
차단된 것으로 처리합니다. 영문 워크플로는 이 검사를 하나의 Linux 프로필에서
실행하고 증거를 보존합니다. Excel UI 점검은 별도 검사입니다.
Cosmos 검증은 선택 사항이며 로컬 Python 프로필과 분리되어 있습니다. 해당

도우미는 Azure 계정을 프로비저닝하지 않습니다. 먼저 선택한 ID와
전용 테스트 대상을 확인하고, 범위가 최소한인 액세스를 사용하며 명시적인
정리 책임자를 지정하세요. 일반적인 풀 리퀘스트 작업에서 유료 클라우드 테스트나
포털 로그인 흐름을 실행하지 마세요.
오프라인 SDK 작업은 ML 및 Cosmos 프로필을 모두 설치하고 검사한 다음

인증 없이 계약 및 격리 테스트를 실행합니다. 실시간 ML 서비스 제공은
검토를 거쳐 버전이 지정된 원격 환경에서 강의의 점수 계산 어댑터를 사용합니다.
로컬 SDK 프로필은 해당 서비스 제공 런타임이 아닙니다. 정리 전에 클라이언트 측 예외뿐 아니라
실제로 유효하거나 잘못된 HTTP 응답도 기록하세요.
문서 테스트

### 저장소 루트에서:

이 검사는 영문 목록을 사용하고 생성된 번역 블록을 보존하며

```console
npm ci
npm run test:english
npm run validate:english
npm run test:markdown
npm run validate:markdown
npm run test:pdf
```

로컬 대상 및 앵커를 검사합니다. Markdown 검사에는 루트
도 포함됩니다. 모든 외부 URL이나 호스팅 서비스를 사용할 수 있는지
`AGENTS.md`보장하지는 않습니다. 레이아웃이나 콘텐츠를 크게 변경한 뒤에는 학습자에게 표시되는 문서를
렌더링하여 살펴보세요.
실제 웹사이트의

에는 `npm run test:browser` 를 사용하세요/빈
브라우저 페이지만 확인하지 말고 퀴즈 흐름을 확인하세요. 13강에는 별도의 그래프 브라우저 테스트가 있습니다. 적절한 경우
또는 `PUPPETEER_EXECUTABLE_PATH` 를 사용해 설치되어 있고 지원되는 브라우저를 선택하세요.
`PLAYWRIGHT_CHROMIUM_EXECUTABLE_PATH` 샌드박스를 활성화된 상태로 유지하고 테스트가 만든 프로세스만 중지하세요.
풀 리퀘스트 자동화

### 가 기본

`.github/workflows/english-curriculum-validation.yml` 교차 런타임 승인 워크플로입니다.
및 `.github/workflows/curriculum-build-validation.yml`
는 상호 보완적인 빌드 `.github/workflows/codeql.yml` 및/보안 검사입니다.
비용이 많이 드는 검사를 중복하기보다는 가능한 한 기존 작업을 확장하세요.

- 일반적인 풀 리퀘스트 검사는 재현 가능하고 권한이 없어야 하며
  Azure 자격 증명이나 유료 프로비저닝을 사용하지 않아야 합니다.
- 저장소의 기존 관행에 따라 타사 작업의 버전을 고정하세요.
  권한이 높은 `pull_request_target`
  토큰으로 풀 리퀘스트 코드를 실행하지 마세요.
- 자격 증명이나 비공개 설정 세부 정보를 포함하지 않고 유용한 실패 진단 정보를 업로드하세요. 건너뛰었거나 차단된 런타임은 통과한 런타임이 아닙니다.
  동작을 수정할 때는 직접 관련된 회귀 테스트를 추가하세요. 실제로 테스트한
- 리비전, 환경 및 명령 결과를 보고하세요.
  코드 품질 검사

### 코드 스타일 지침

```bash
# Vue.js projects (quiz-app and visualization projects)
cd quiz-app  # or visualization project folder
npm run lint

# Python notebooks use the fresh-kernel runner and targeted assertions above.
# Imports or syntax checks alone are not execution evidence.
```

## Python

### Jupyter 노트북 (Python 코드에는 PEP 8 스타일 지침을 따르세요)

- 분석 중인 데이터를 설명하는 명확한 변수 이름을 사용하세요
- 코드 셀 앞에 설명이 포함된 Markdown 셀을 넣으세요
- 각 코드 셀은 하나의 개념이나 작업에 집중하도록 하세요
- 데이터 조작에는 pandas를, 시각화에는 matplotlib를 사용하세요
- 일반적인 가져오기 패턴:
- JavaScript
  ```python
  import pandas as pd
  import numpy as np
  import matplotlib.pyplot as plt
  ```

### Vue.js/기존 Vue.js 3 구성 요소 패턴과 모범 사례를 따르세요

- ESLint 구성은 다음 위치에 있습니다
- Vue 단일 파일 구성 요소를 사용하세요 `quiz-app/eslint.config.js`
- .vue 파일 (구성 요소 기반 아키텍처를 유지하세요)
- 실행
- 변경 사항을 커밋하기 전에 `npm run lint` 하세요

### Markdown 문서

- 명확한 제목 계층을 사용하세요 (# ## ### 등.)
- 언어 지정자가 포함된 코드 블록을 넣으세요
- 이미지에 대체 텍스트를 추가하세요
- 관련 강의 및 자료에 링크하세요
- 읽기 쉽도록 줄 길이를 적절히 유지하세요
- 새로운 기술 용어를 정의하고, 예제가 중요한 이유를 설명하며
  앞선 개념과 연결하세요. 정확성이나 결과를 보장한다고 약속하기보다 명확하고
  격려하는 표현을 사용하세요.
- 새 학습 가이드에서는 목록이나 코드보다 먼저 섹션을 소개하세요. 코드
  예제는 작은 기반에서 출발해 아이디어를 하나씩 추가하고 재사용 가능한
  작업으로 발전시키세요. 출력과 흔히 발생하는 실수도 설명하세요.
- 유용한 제목 앵커를 유지하세요. 의사 코드와 역사적 자료는
  명확하게 표시하고, 표의 각 행은 열 정의와 일치하도록 하세요.
- 다음 파일을 업데이트하세요 `study_guide.md` 및 `CHANGELOG.md` 변경 사항이 학습자
  경로나 지원되는 학습 경험에 영향을 주는 경우

### 파일 구성

- 번호가 매겨진 폴더의 강의 콘텐츠 (01-defining-data-science 등)
- 해답은 전용 `solution/` 하위 폴더에 저장
- 번역은 영어 구조를 `translations/` 폴더에 그대로 반영합니다
- 데이터 파일은 `data/` 또는 강의별 폴더에 보관하세요

## 빌드 및 배포

### 퀴즈 애플리케이션 배포

```bash
cd quiz-app

# Build production version
npm run build

# Output is in dist/ folder
# Deploy dist/ folder to static hosting (Azure Static Web Apps, Netlify, etc.)
```

### Azure Static Web Apps 배포

quiz-app은 Azure Static Web Apps에 배포할 수 있습니다:

1. Azure Static Web App 리소스를 만듭니다
2. GitHub 저장소를 연결합니다
3. 빌드 설정을 구성합니다:
   - 앱 위치: `quiz-app`
   - 출력 위치: `dist`
4. 호스팅 워크플로를 별도로 구성하고 배포된 심층 링크를 확인하세요

검증 워크플로는 프로덕션 호스팅을 직접 구성하지 않습니다.
다음을 사용하세요 `public/staticwebapp.config.json`; 사용 중단된 `routes.json` 는 지원되는
구성이 아닙니다. 기존에 추적 중인 `quiz-app/dist` 은 의도적인
생성 출력 규칙의 예외입니다. 최종 원본 변경 사항을 기반으로 다시 빌드하고,
다른 브랜치의 해시된 번들을 복사하지 마세요.

### 문서 사이트

```bash
# Build PDF from Docsify (optional)
npm run convert

# Docsify documentation is served directly from markdown files
# No build step required for deployment
# Deploy repository to static hosting with Docsify
```

### GitHub Codespaces

- 이 저장소에는 개발 컨테이너 구성이 포함되어 있지 않습니다
- 사용 가능한 Codespaces 환경에서 `INSTALLATION.md` 을 따르세요
- GitHub UI를 통해 저장소를 Codespace로 여세요
- 고정된 Python 및 JavaScript 종속성을 명시적으로 설치하세요

## 풀 리퀘스트 지침

### 제출 전

```bash
# For Vue.js changes in quiz-app
cd quiz-app
npm run lint
npm run build

# Test changes locally
npm run serve
```

### PR 제목 형식

- 명확하고 구체적인 제목을 사용하세요
- 형식: `[Component] Brief description`
- 예:
  - `[Lesson 7] Fix Python notebook import error`
  - `[Quiz App] Add German translation`
  - `[Docs] Update README with new prerequisites`

### 필수 검사

- 모든 코드가 오류 없이 실행되는지 확인하세요
- 참조 노트북과 선언된 연습 설정 셀이 실행되는지 확인하고,
  의도적인 연습 문제와 범위가 좁게 명시된 교육 예외를 유지하세요
- Vue.js 앱이 성공적으로 빌드되는지 확인하세요
- 문서 링크가 작동하는지 확인하세요
- 수정했다면 퀴즈 애플리케이션을 테스트하세요
- 관련 없는/생성된 번역은 변경되지 않았는지 확인하세요
- 관련된 R, 데이터베이스, 스프레드시트, 브라우저 및 클라우드 검사를 각각 수행하고,
  사용할 수 없는 검사는 문서화하세요. 로컬에서 모든 검사가 통과했다고 해서
  전체 강의가 제대로 작동한다고 주장하지 마세요

### 기여 지침

- 기존 코드 스타일과 패턴을 따르세요
- 복잡한 로직에는 설명 주석을 추가하세요
- 관련 문서를 업데이트하세요
- 해당되는 경우 여러 강의 모듈에서 변경 사항을 테스트하세요
- CONTRIBUTING.md 파일을 검토하세요

## 추가 참고 사항

### 일반적으로 사용되는 라이브러리

- **pandas**: 데이터 조작 및 분석
- **numpy**: 수치 계산
- **matplotlib**: 데이터 시각화 및 플로팅
- **seaborn**: 통계 데이터 시각화 (일부 강의)
- **scikit-learn**: 머신 러닝 (고급 강의)

### 데이터 파일 작업

- 다음 위치에 있는 데이터 파일 `data/` 폴더 또는 강의별 디렉터리
- 대부분의 노트북은 상대 경로에 데이터 파일이 있다고 가정합니다
- CSV 파일이 주요 데이터 형식입니다
- 일부 강의에서는 비관계형 데이터 예제에 JSON을 사용합니다

### 다국어 지원

- 저장소에는 Co-op Translator 지침을 사용하는 40개 이상의 언어 번역이 있습니다
- Co-op Translator YAML은 템플릿/저장소 내 참조 파일
  `.github/PULL_REQUEST_TEMPLATE/`; 해당 디렉터리에서 실행되지는 않습니다
- 번역은 `translations/` 언어 코드가 포함된 폴더에 있습니다
- 퀴즈 번역은 `quiz-app/src/assets/translations/`

### 개발 환경 옵션

1. **로컬 개발**: Python, Jupyter, Node.js를 로컬에 설치
2. **GitHub Codespaces**: 명시된 강의 설정을 사용하는 브라우저 기반 개발 환경
3. **사용자 지정 컨테이너**: 기여자가 관리하는 환경입니다. 제공되는 Dev Container 구성은 없습니다
4. **기타 노트북 호스트**: 자체 종속성 및 실행 확인이 필요한 선택적 환경

### 강의 콘텐츠 지침

- 각 강의는 독립적이지만 이전 개념을 바탕으로 구성됩니다
- 강의 전 퀴즈는 사전 지식을 확인합니다
- 강의 후 퀴즈는 학습 내용을 강화합니다
- 과제는 실습 기회를 제공합니다
- 스케치 노트는 시각적 요약을 제공합니다

### 일반적인 문제 해결

**Jupyter 커널 문제:**

```bash
# Ensure correct kernel is installed
python -m ipykernel install --user --name=datascience
```

**npm 설치 실패:**

```bash
# Verify the cache and restore the checked-in dependency versions
npm cache verify
npm ci
```

**노트북의 가져오기 오류:**

- 필요한 모든 라이브러리가 설치되었는지 확인하세요
- 로컬 강의 프로필에는 Python 3.12 또는 3.13을 사용하세요. Azure ML에는 별도의 종속성 프로필이 있습니다
- 가상 환경이 활성화되어 있는지 확인하세요

**Docsify가 로드되지 않음:**

- 저장소 루트에서 제공하고 있는지 확인하세요
- 다음 항목이 `index.html` 존재하는지 확인하세요
- 네트워크에 제대로 액세스할 수 있는지 확인하세요 (포트 3000)

### 성능 고려 사항

- 노트북에서 대용량 데이터 세트를 로드하는 데 시간이 걸릴 수 있습니다
- 복잡한 플롯은 시각화 렌더링이 느릴 수 있습니다
- Vue.js 개발 서버는 빠른 반복 작업을 위해 핫 리로드를 지원합니다
- 프로덕션 빌드는 최적화 및 축소됩니다

### 보안 관련 참고 사항

- 민감한 데이터나 자격 증명을 커밋하지 마세요
- 문서화된 비밀 키 없는 Azure 인증 방식을 우선 사용하세요. 예제 등에 다음 항목을 포함하지 마세요:
  계정 ID, 자격 증명, 비공개 패키지 소스 또는 연결
  문자열을 스크린샷, 노트북 출력 또는 공개 보고서에 포함하지 마세요.
- Azure 관련 강의에는 Azure 계정 자격 증명이 필요할 수 있습니다
- 보안 패치를 위해 종속성을 최신 상태로 유지하세요

## 번역에 기여하기

- 유지 관리자의 번역 절차를 따르세요. 영어만 새로 고치는 작업의 일부로
  번역 자동화를 활성화하거나 변경하지 마세요
- 번역의 정확성을 높이기 위한 수동 수정은 환영합니다
- 기존 번역 폴더 구조를 따르세요
- 퀴즈 링크를 업데이트하여 언어 매개변수를 포함하세요: `?loc=fr`
- 번역된 강의가 제대로 렌더링되는지 테스트하세요

## 관련 리소스

- 기본 커리큘럼: https://aka.ms/datascience-beginners
- Microsoft Learn: https://learn.microsoft.com/training/
- 학생 허브: https://learn.microsoft.com/training/student-hub/
- 전용 Discord 채널: https://aka.ms/foundry/discord
- 기타 Microsoft 커리큘럼: 초보자를 위한 ML, 초보자를 위한 AI, 초보자를 위한 웹 개발

## 프로젝트 유지 관리

- 콘텐츠를 최신 상태로 유지하기 위한 정기 업데이트
- 커뮤니티 기여를 환영합니다
- GitHub에서 이슈를 추적합니다
- 커리큘럼 유지 관리자가 PR을 검토합니다
- 매월 콘텐츠 검토 및 업데이트

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->