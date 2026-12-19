# 초보자를 위한 데이터 과학에 기여하기

초보자를 위한 데이터 과학 교육과정에 관심을 가져 주셔서 감사합니다! 커뮤니티의 기여를 환영합니다.

## 목차

- [행동 강령](#code-of-conduct)
- [어떻게 기여할 수 있나요?](#how-can-i-contribute)
- [시작하기](#getting-started)
- [기여 지침](#contribution-guidelines)
- [풀 리퀘스트 절차](#pull-request-process)
- [스타일 지침](#style-guidelines)
- [기여자 라이선스 계약](#contributor-license-agreement)

## 행동 강령

이 프로젝트는 다음을 채택했습니다: [Microsoft 오픈 소스 행동 강령](https://opensource.microsoft.com/codeofconduct/).
자세한 내용은 다음을 참조하세요. [행동 강령 FAQ](https://opensource.microsoft.com/codeofconduct/faq/)
또는 다음 주소로 문의하세요: [opencode@microsoft.com](mailto:opencode@microsoft.com) 추가 질문이나 의견이 있으면 연락해 주세요.

## 어떻게 기여할 수 있나요?

### 버그 보고

강의 또는 설정에 관한 질문은 다음에서 문의하세요:
[전용 Discord 채널](https://aka.ms/foundry/discord).
재현 가능한 강의 또는 샘플의 버그라면 기존
[이슈](https://github.com/microsoft/Data-Science-For-Beginners/issues) 를 확인해 중복을 방지하세요.
문제가 버그인지 확실하지 않다면 Discord에서 질문하고 시도한 내용을 공유하세요.
버그 보고서를 작성할 때는 가능한 한 많은 세부 정보를 포함하세요:

- **명확하고 구체적인 제목 사용**
- **문제를 재현하는 정확한 단계 설명**
- **구체적인 예시 제공** (코드 조각, 스크린샷)
- **관찰한 동작과 예상한 동작 설명**
- **환경 세부 정보 포함** (운영 체제, Python 버전, 브라우저)

보고서나 스크린샷에 자격 증명 또는 비공개 데이터를 포함하지 마세요. 의심되는
보안 취약점은 다음에 설명된 대로 비공개로 [SECURITY.md](SECURITY.md).

### 개선 사항 제안

개선 사항에 대한 제안을 환영합니다! 개선 사항을 제안할 때는 다음을 따르세요:

- **명확하고 구체적인 제목 사용**
- **제안하는 개선 사항을 자세히 설명**
- **이 개선 사항이 유용한 이유 설명**
- **해당되는 경우 다른 프로젝트의 유사한 기능 나열**

### 문서에 기여하기

문서 개선은 언제나 환영합니다:

- **오타와 문법 오류 수정**
- **설명 명료성 개선**
- **누락된 문서 추가**
- **오래된 정보 업데이트**
- **예시 또는 사용 사례 추가**

### 코드 기여

다음과 같은 코드 기여를 환영합니다:

- **새로운 강의 또는 연습 문제**
- **버그 수정**
- **기존 노트북 개선**
- **새 데이터 세트 또는 예시**
- **퀴즈 애플리케이션 개선**

## 시작하기

### 필수 조건

기여하기 전에 다음 항목을 준비하세요:

1. GitHub 계정
2. 시스템에 설치된 Git
3. Python 3.12 또는 3.13 및 루트 `requirements.txt` 로컬 Python 강의용 환경
4. Node.js 및 npm (퀴즈 앱 기여에 필요)
5. 교육과정 구조에 대한 이해

참조: [INSTALLATION.md](INSTALLATION.md) 자세한 설정 안내

### 포크 및 클론

1. **저장소 포크** GitHub에서
2. **포크한 저장소 클론** 로컬로:
   ```bash
   git clone https://github.com/YOUR-USERNAME/Data-Science-For-Beginners.git
   cd Data-Science-For-Beginners
   ```
3. **업스트림 원격 저장소 추가**:
   ```bash
   git remote add upstream https://github.com/microsoft/Data-Science-For-Beginners.git
   ```

### 브랜치 만들기

작업을 위한 새 브랜치를 만드세요:

```bash
git checkout -b feature/your-feature-name
# or
git checkout -b fix/your-bug-fix
```

브랜치 이름 지정 규칙:

- `feature/` - 새로운 기능 또는 강의
- `fix/` - 버그 수정
- `docs/` - 문서 변경
- `refactor/` - 코드 리팩터링

## 기여 지침

### 강의 콘텐츠

강의를 기여하거나 기존 강의를 수정할 때는 다음을 따르세요:

1. **기존 구조 준수**:
   - 강의 콘텐츠가 포함된 README.md
   - 연습 문제가 포함된 Jupyter 노트북
   - 과제 (해당되는 경우)
   - 사전 및 사후 퀴즈 링크

2. **다음 요소 포함**:
   - 명확한 학습 목표
   - 단계별 설명
   - 주석이 포함된 코드 예시
   - 실습을 위한 연습 문제
   - 추가 자료 링크

3. **접근성 보장**:
   - 명확하고 쉬운 표현 사용
   - 이미지에 대체 텍스트 제공
   - 코드 주석 포함
   - 다양한 학습 방식 고려

### Jupyter 노트북

1. **모든 출력 지우기** 커밋하기 전에:
   ```bash
   jupyter nbconvert --clear-output --inplace notebook.ipynb
   ```

2. **마크다운 셀 포함** 설명과 함께

3. **일관된 형식 사용**:
   ```python
   # Import libraries at the top
   import pandas as pd
   import numpy as np
   import matplotlib.pyplot as plt
   
   # Use meaningful variable names
   # Add comments for complex operations
   # Follow PEP 8 style guidelines
   ```

4. **노트북 테스트** 제출하기 전에 완전히

### Python 코드

다음 준수: [PEP 8](https://www.python.org/dev/peps/pep-0008/) 스타일 지침:

```python
# Good practices
import pandas as pd

def calculate_mean(data):
    """Calculate the mean of a dataset.
    
    Args:
        data (list): List of numerical values
        
    Returns:
        float: Mean of the dataset
    """
    return sum(data) / len(data)
```

### 퀴즈 앱 기여

퀴즈 애플리케이션을 수정할 때는 다음을 따르세요:

1. **로컬에서 테스트**:
   ```bash
   cd quiz-app
   npm ci
   npm run serve
   ```

2. **린터 실행**:
   ```bash
   npm run lint
   ```

3. **성공적으로 빌드**:
   ```bash
   npm run build
   ```

4. **Vue.js 스타일 가이드 준수** 및 기존 패턴

### 번역

번역을 추가하거나 업데이트할 때는 다음을 따르세요:

1. 다음 폴더의 구조 준수: `translations/` 폴더
2. 언어 코드를 폴더 이름으로 사용 (예: `fr` 프랑스어의 경우)
3. 영어 버전과 동일한 파일 구조 유지
4. 언어 매개변수를 포함하도록 퀴즈 링크 업데이트: `?loc=fr`
5. 모든 링크와 서식 테스트

## 풀 리퀘스트 절차

### 제출 전

1. **브랜치 업데이트** 최신 변경 사항 반영:
   ```bash
   git fetch upstream
   git rebase upstream/main
   ```

2. **변경 사항 테스트**:
   - 수정한 모든 노트북 실행
   - 수정한 경우 퀴즈 앱 테스트
   - 모든 링크가 작동하는지 확인
   - 맞춤법 및 문법 오류 확인

3. **변경 사항 커밋**:
   ```bash
   git add .
   git commit -m "Brief description of changes"
   ```
   
   명확한 커밋 메시지 작성:
   - 현재 시제 사용 (“Add feature”(기능 추가), “Added feature”(기능을 추가했음)가 아님)
   - 명령형 사용 (“Move cursor to...”(커서를 ...로 이동), “Moves cursor to...”(커서를 ...로 이동함)가 아님)
   - 첫 줄을 72자 이내로 제한
   - 관련이 있으면 이슈와 풀 리퀘스트 참조

4. **포크에 푸시**:
   ```bash
   git push origin feature/your-feature-name
   ```

### 풀 리퀘스트 만들기

1. 다음으로 이동: [저장소](https://github.com/microsoft/Data-Science-For-Beginners)
2. “Pull requests” → “New pull request” 클릭
3. “compare across forks” 클릭
4. 포크와 브랜치 선택
5. “Create pull request” 클릭

### PR 제목 형식

다음 형식에 따라 명확하고 구체적인 제목 작성:

```text
[Component] Brief description
```

예시:

- `[Lesson 7] Fix Python notebook import error`
- `[Quiz App] Add German translation`
- `[Docs] Update README with new prerequisites`
- `[Fix] Correct data path in visualization lesson`

### PR 설명

PR 설명에 다음을 포함하세요:

- <strong>내용</strong>: 무엇을 변경했나요?
- <strong>이유</strong>: 왜 이러한 변경이 필요한가요?
- <strong>방법</strong>: 변경 사항을 어떻게 구현했나요?
- <strong>테스트</strong>: 변경 사항을 어떻게 테스트했나요?
- <strong>스크린샷</strong>: 시각적인 변경 사항이 있으면 스크린샷 포함
- **관련 이슈**: 관련 이슈 링크 (예: “Fixes #123")

### 검토 절차

1. **자동화된 검사** 가 PR에서 실행됩니다
2. **유지 관리자가 검토합니다** 기여 내용을
3. **의견을 반영합니다** 추가 커밋을 작성하여
4. 승인되면 **유지 관리자가 병합합니다** PR을

### PR 병합 후

1. 브랜치 삭제:
   ```bash
   git branch -d feature/your-feature-name
   git push origin --delete feature/your-feature-name
   ```

2. 포크 업데이트:
   ```bash
   git checkout main
   git pull upstream main
   git push origin main
   ```

## 스타일 지침

### Markdown

- 일관된 제목 수준 사용
- 섹션 사이에 빈 줄 포함
- 언어 지정자가 있는 코드 블록 사용:
  ````markdown
  ```python
  import pandas as pd
  ```
  ````
- 이미지에 대체 텍스트 추가: `![Alt text](image.png)`
- 줄 길이를 적절하게 유지 (약 80~100자)

### Python

- PEP 8 스타일 가이드 준수
- 의미 있는 변수 이름 사용
- 함수에 독스트링 추가
- 적절한 경우 타입 힌트 포함:
  ```python
  def process_data(df: pd.DataFrame) -> pd.DataFrame:
      """Process the input dataframe."""
      return df
  ```

### JavaScript/Vue.js

- 기존 Vue.js 3 컴포넌트 패턴 준수
- 제공된 ESLint 설정 사용
- 모듈식 재사용 가능 컴포넌트 작성
- 복잡한 로직에 주석 추가

### 파일 구성

- 관련 파일을 함께 배치
- 설명적인 파일 이름 사용
- 기존 디렉터리 구조 준수
- 불필요한 파일은 커밋하지 않기 (.DS_Store, .pyc, node_modules, 등)

## 기여자 라이선스 계약

이 프로젝트는 기여와 제안을 환영합니다. 대부분의 기여를 위해서는 다음 사항에
기여자 라이선스 계약에 동의해야 합니다 (CLA) 기여물을 제공할 권리가 있음을 선언하고,
실제로 당사에 기여물을 사용할 권리를 부여해야 합니다. 자세한 내용은 다음을 방문하세요:
https://cla.microsoft.com.

풀 리퀘스트를 제출하면 CLA 봇이 자동으로 다음 사항을 확인합니다. CLA를 제출해야 하는지
확인한 뒤 PR에 적절한 표시를 추가합니다 (예: 레이블, 댓글). 봇이 제공하는
안내를 따르기만 하면 됩니다. 당사의 CLA를 사용하는 모든 저장소에서 이 절차는 한 번만 진행하면 됩니다.

## 질문이 있으신가요?

강의 또는 설정 관련 도움은 다음에서 문의하세요:
[전용 Discord 채널](https://aka.ms/foundry/discord).
참조: [SUPPORT.md](SUPPORT.md) 설정 안내 및
재현 가능한 버그를 보고하거나 기능을 요청하는 방법

## 감사합니다!

여러분의 기여가 이 교육과정을 모두에게 더 나은 것으로 만듭니다. 시간을 내어 기여해 주셔서 감사합니다!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->