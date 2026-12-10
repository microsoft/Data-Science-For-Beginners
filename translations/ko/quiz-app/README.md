# 퀴즈

이 퀴즈는 데이터 과학 커리큘럼의 강의 전후 퀴즈입니다. 위치: https://aka.ms/datascience-beginners
## 번역된 퀴즈 세트 추가

퀴즈를 번역하려면 다음 위치에 기존 퀴즈와 구조가 일치하는 퀴즈 구조를 만드세요: `assets/translations` 폴더. 기준 퀴즈는 다음 위치에 있습니다: `assets/translations/en`. 퀴즈는 여러 그룹으로 나뉩니다. 번호가 올바른 퀴즈 섹션과 일치하도록 하세요. 이 커리큘럼에는 총 40개의 퀴즈가 있으며, 번호는 0부터 시작합니다.

번역을 수정한 다음, 번역 폴더의 index.js 파일을 수정해 다음 규칙에 따라 모든 파일을 가져오세요: `en`.

다음 파일을 수정하세요: `index.js` 다음 위치의 `assets/translations` 새 번역 파일을 가져오도록 수정하세요.

그런 다음 다음 위치의 드롭다운을 수정하세요: `App.vue` 이 앱에서 언어를 추가하세요. 현지화된 약어를 해당 언어의 폴더 이름과 일치시키세요.

마지막으로, 번역된 강의에 퀴즈 링크가 있다면 모두 수정해 다음 현지화를 쿼리 매개변수로 포함하세요: `?loc=fr` 예를 들면 다음과 같습니다.



## 프로젝트 설정

Node.js 22.13.0 이상을 사용하세요 (22.x), 24+ (24.x), 또는 26 이상과 npm을 사용하세요.
다음 명령을 실행하세요: `quiz-app`:

```sh
npm ci
```

### 개발용 컴파일 및 핫 리로드

```
npm run serve
```

### 프로덕션용 컴파일 및 압축

```
npm run build
```

### 파일 린트

```sh
npm run lint
```

자동 수정하려면 다음을 실행하세요: `npm run lint -- --fix`.

### 회귀 테스트 실행

```sh
npm test
npm audit
```

테스트는 퀴즈 라우팅, 로캘 선택, 답변 피드백 및 완료 여부를 검증합니다.

### 구성 사용자 지정

이 앱은 Vue 3, Vue Router 4, vue-i18n 11 및 Vite를 사용합니다. 다음을 참조하세요:
[Vite 구성 참고 자료](https://vite.dev/config/). Vue CLI와 Babel은
더 이상 필요하지 않습니다. 퀴즈 데이터는 여전히 `src/assets/translations`에 있으며,
일반 텍스트로 렌더링되고 vue-i18n 메시지 템플릿으로 컴파일되지 않습니다.

기본 공개 경로는 `/`입니다. 하위 경로에 배포하려면 다음을 실행하세요:
`npm run build -- --base=/quizzes/` (또는 `npm run serve -- --base=/quizzes/`
로컬 개발의 경우)입니다. 라우터 기록 및 에셋 URL에도 동일한 기본 경로가 사용됩니다.
호스트에서 다음을 제공하도록 구성하세요: `index.html` 예를 들어 다음과 같은 기록 경로의 경우 `/quiz/0`;
하위 경로에 배포할 때는 이 대체 동작의 범위도 해당 하위 경로로 제한하세요.
기존 `public/routes.json` 와 파비콘은 다음 위치에 복사되며 `dist` 변경되지 않습니다.
배포할 대상은 `dist`이며 소스 폴더가 아닙니다. 추적되는 `dist` 파일은 다음을 사용해 다시 생성됩니다:
다음 명령으로 `npm run build`; 종속성이나 소스가 변경되면 다시 빌드하세요.

`?loc=en`, `?loc=es`, 기존의 부분 `?loc=fr` 번역도 계속
지원됩니다. 알 수 없는 로캘 매개변수나 중복된 로캘 매개변수는 영어로 대체됩니다.
홈 링크와 퀴즈 링크는 선택한 로캘을 유지합니다.

크레딧: 이 퀴즈 앱의 원본 버전을 만들어 주신 분께 감사드립니다: https://github.com/arpan45/simple-quiz-vue

## Azure에 배포

시작하는 데 도움이 되는 단계별 안내입니다:

1. GitHub 저장소를 포크합니다
정적 웹 앱 코드가 GitHub 저장소에 있는지 확인하세요. 이 저장소를 포크하세요.

2. Azure Static Web App 만들기
- 다음을 만들고 [Azure 계정](http://azure.microsoft.com)
- 다음으로 이동하세요: [Azure 포털](https://portal.azure.com) 
- “리소스 만들기”를 클릭하고 “Static Web App”을 검색하세요.
- “만들기”를 클릭하세요.

3. Static Web App 구성
- 기본 사항: 구독: Azure 구독을 선택하세요.
- 리소스 그룹: 새 리소스 그룹을 만들거나 기존 그룹을 사용하세요.
- 이름: 정적 웹 앱의 이름을 입력하세요.
- 지역: 사용자와 가장 가까운 지역을 선택하세요.

- #### 배포 세부 정보:
- 원본: “GitHub”를 선택하세요.
- GitHub 계정: Azure가 GitHub 계정에 액세스하도록 승인하세요.
- 조직: GitHub 조직을 선택하세요.
- 저장소: 정적 웹 앱이 포함된 저장소를 선택하세요.
- 분기: 배포할 분기를 선택하세요.

- #### 빌드 세부 정보:
- 빌드 사전 설정: 앱을 빌드하는 데 사용된 프레임워크를 선택하세요 (예: React, Angular, Vue 등.).
- 앱 위치: 앱 코드가 들어 있는 폴더를 지정하세요 (예: / 루트에 있는 경우).
- API 위치: API가 있다면 해당 위치를 지정하세요 (선택 사항).
- 출력 위치: 빌드 결과물이 생성되는 폴더를 지정하세요 (예: build 또는 dist).

4. 검토 및 만들기
설정을 검토하고 “만들기”를 클릭하세요. Azure가 필요한 리소스를 설정하고 저장소에 GitHub Actions 워크플로를 생성합니다.

5. GitHub Actions 워크플로
Azure가 저장소에 GitHub Actions 워크플로 파일을 자동으로 생성합니다 (.github/workflows/azure-static-web-apps-<name>.yml). 이 워크플로가 빌드 및 배포 과정을 처리합니다.

6. 배포 모니터링
GitHub 저장소의 “Actions” 탭으로 이동하세요.
실행 중인 워크플로가 표시됩니다. 이 워크플로는 정적 웹 앱을 빌드하여 Azure에 배포합니다.
워크플로가 완료되면 제공된 Azure URL에서 앱을 사용할 수 있습니다.

### 워크플로 파일 예시

다음은 GitHub Actions 워크플로 파일의 예시입니다:
name: Azure Static Web Apps CI/CD
```
on:
  push:
    branches:
      - main
  pull_request:
    types: [opened, synchronize, reopened, closed]
    branches:
      - main

jobs:
  build_and_deploy_job:
    runs-on: ubuntu-latest
    name: Build and Deploy Job
    steps:
      - uses: actions/checkout@v2
      - name: Build And Deploy
        id: builddeploy
        uses: Azure/static-web-apps-deploy@v1
        with:
          azure_static_web_apps_api_token: ${{ secrets.AZURE_STATIC_WEB_APPS_API_TOKEN }}
          repo_token: ${{ secrets.GITHUB_TOKEN }}
          action: "upload"
          app_location: "quiz-app" # App source code path
          api_location: ""API source code path optional
          output_location: "dist" #Built app content directory - optional
```

### 추가 리소스
- [Azure Static Web Apps 문서](https://learn.microsoft.com/azure/static-web-apps/getting-started)
- [GitHub Actions 문서](https://docs.github.com/actions/use-cases-and-examples/deploying/deploying-to-azure-static-web-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->