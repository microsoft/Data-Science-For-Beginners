# 퀴즈

이 퀴즈는 데이터 과학 커리큘럼의 강의 전후 퀴즈입니다. 위치: https://aka.ms/datascience-beginners

## 번역된 퀴즈 세트 추가

퀴즈와 일치하는 구조를 만들어 퀴즈 번역을 추가하세요. `src/assets/translations` 폴더에 있습니다. 표준 퀴즈는 `src/assets/translations/en`에 있습니다. 퀴즈는 여러 그룹으로 나뉘어 있습니다. 번호가 올바른 퀴즈 섹션과 일치하도록 하세요. 이 교육 과정에는 총 40개의 퀴즈가 있으며, 번호는 0부터 시작합니다.

번역을 수정한 다음, 번역 폴더의 index.js 파일을 수정해 다음 규칙에 따라 모든 파일을 가져오세요: `en`.

해당 `index.js` 파일을 `src/assets/translations` 에서 편집하여 새로 번역된 파일을 가져오세요.

그런 다음 다음 위치의 드롭다운을 수정하세요: `App.vue` 이 앱에서 언어를 추가하세요. 현지화된 약어를 해당 언어의 폴더 이름과 일치시키세요.

마지막으로, 번역된 강의에 퀴즈 링크가 있다면 모두 수정해 다음 현지화를 쿼리 매개변수로 포함하세요: `?loc=fr` 예를 들면 다음과 같습니다.



## 프로젝트 설정

Node.js 22.22.2+ 사용 (22.x), 24.15.0+ (24.x), 또는 26+ 및 npm.
공유 배포 검사는 Node.js 22.24.0으로 실행했습니다.
다음 위치에서 이 명령어를 실행하세요 `quiz-app`:

```sh
npm ci
```

### 개발용 컴파일 및 핫 리로드

```sh
npm run serve
```

Vite가 출력한 주소를 여세요. 보통 `http://localhost:5173`.

### 프로덕션용 컴파일 및 압축

```sh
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

테스트는 영어 퀴즈 ID 40개와 정답 키, 모든 질문의
오답/재시도/완료 동작, 잘못된 ID 복구, 로캘 선택,
문제는 각 퀴즈의
데이터에 따라 진행되며, 하드코딩된 문항 수를 따르지 않습니다. 완료되면 답변 버튼이 숨겨집니다.

### 구성 사용자 지정

이 앱은 Vue 3, Vue Router 4, vue-i18n 11 및 Vite를 사용합니다. 다음을 참조하세요:
[Vite 구성 참고 자료](https://vite.dev/config/). Vue CLI와 Babel은
더 이상 필요하지 않습니다. 퀴즈 데이터는 여전히 `src/assets/translations`에 있으며,
일반 텍스트로 렌더링되고 vue-i18n 메시지 템플릿으로 컴파일되지 않습니다.

기본 공개 베이스는 `/`. 하위 경로에 배포하려면 다음을 실행하세요
`npm run build -- --base=/quizzes/` (또는 `npm run serve -- --base=/quizzes/`
로컬 개발의 경우). 라우터 기록과 에셋 URL에는 동일한 베이스가 사용됩니다.
호스트가 다음을 제공하도록 구성하세요 `index.html` 와 같은 기록 경로에 대해 `/quiz/0`;
하위 경로에 배포하는 경우 해당 폴백도 하위 경로로 제한하세요.
`public/staticwebapp.config.json` 루트 배포의 Azure Static
Web Apps 기록 경로 폴백을 제공합니다. 에셋은 제외되므로 누락된 파일은 404를 반환합니다.
하위 경로에 배포하는 경우 호스트의 폴백을 다음과 같이 변경하세요 `/quizzes/index.html`.
더 이상 사용되지 않는 `routes.json` 설정은 사용되지 않습니다.
배포하세요 `dist`소스 폴더가 아니라, 추적되는 `dist` 파일은 다시 생성됩니다
다음 명령을 사용해 `npm run build`; 종속성이나 소스가 변경된 후에는 다시 빌드하세요.

`?loc=en`, `?loc=es`, 그리고 기존의 일부 `?loc=fr` 번역은 계속
지원됩니다. 알 수 없거나 반복된 로케일 매개변수는 영어로 대체됩니다.
홈 및 퀴즈 링크는 선택한 로케일을 유지합니다.
유효하지 않은 퀴즈 ID에는 빈 퀴즈 카드 대신 복구 링크가 표시됩니다.

저장소 루트에서, `npm run test:browser` 는 격리된 프로덕션
복사본을 `/` 와 `/quizzes/`, Chromium에서 직접 로드 및 다시 로드를 테스트한 다음
Docsify 사이드바와 로컬 이미지를 확인합니다. 빌드 복사본을 제거하고
실패 시에도 로컬 서버를 중지하며, 추적 중인 `dist` 파일을 대체하지 않습니다.
Docsify 부분을 실행하려면 다음에 있는 고정 CDN 에셋에 접근할 수 있어야 합니다 `index.html`.

크레딧: 이 퀴즈 앱의 원본 버전을 만들어 주신 분께 감사드립니다: https://github.com/arpan45/simple-quiz-vue

## Azure에 배포

Azure 배포는 선택 사항이며, 커리큘럼과 로컬 퀴즈에는
유료 클라우드 리소스가 필요하지 않습니다. 먼저 선택한 요금제, 권한 및 비용을 검토하세요.

현재 제공되는 [Azure Static Web Apps 빠른 시작](https://learn.microsoft.com/azure/static-web-apps/getting-started)
본인이 관리하는 리포지토리를 연결하려면 이 앱에 다음 빌드 설정을 사용하세요:

| 설정 | 값 |
| --- | --- |
| 앱 위치 | `quiz-app` |
| API 위치 | 비워 두세요. 이 퀴즈 앱에는 API가 없습니다. |
| 출력 위치 | `dist` |
| 빌드 명령 | `npm run build` |

배포를 위해 생성된 워크플로를 검토하고, 오래된
워크플로 템플릿을 복사하는 대신 배포 자격 증명은 GitHub Actions 비밀에 저장하고, 절대로
소스 파일이나 노트북 출력물에 저장하지 마세요. 위에서 설명한 지원되는 Node.js 버전을 사용하고
다음 명령어를 사용해 종속성을 설치하세요: `npm ci`.

빌드에서는 `public/staticwebapp.config.json` 을 `dist`로 복사합니다. 현재
[구성 참조](https://learn.microsoft.com/azure/static-web-apps/configuration)
에서 탐색 폴백 및 하위 경로 배포를 확인하세요. 배포 후에는 열어서
다음과 같은 직접 퀴즈 URL을 다시 로드하세요: `/quiz/0?loc=en`; 누락된 에셋 URL이
HTML 진입점이 아니라 404를 반환하는지 확인하세요.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->