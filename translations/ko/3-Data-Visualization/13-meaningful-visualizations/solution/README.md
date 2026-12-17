# 위험한 관계 데이터 시각화 프로젝트

저장소 전체 프로필에 명시된 지원 Node.js 릴리스를 [INSTALLATION.md](../../../INSTALLATION.md)에서 사용하세요. 이 릴리스는 이 앱의 엔진 요구 사항도 충족합니다. npm은 Node.js에 포함되어 있습니다. 다음 명령을 이 `solution` 디렉터리에서 실행하세요.

## 프로젝트 설정

```shell
npm ci
```

### 개발용 컴파일 및 핫 리로드

```shell
npm run serve
```

### 프로덕션용 컴파일 및 최소화

```shell
npm run build
```

### ESLint로 코드 검사

```shell
npm run lint
```

### 구성 사용자 지정

[Vite 구성 참조](https://vite.dev/config/)를 확인하세요.
개발 서버는 localhost에서만 수신 대기합니다. 프로덕션 파일은 `dist`에 기록됩니다.
Vue의 호환성 빌드는 레슨의 `vue-d3-network` 컴포넌트를 계속 작동하게 합니다.
더 이상 사용되지 않는 Vue CLI 종속 항목 체인을 유지하지 않습니다.

### 그래프 검증

실행 `npm test` 여기서 두 데이터 세트 모두의 식별을 확인하기 위해 (176개의 문자와 15개의 문자(문자 1 포함)) 그리고 알 수 없는 이름을 거부하기 위해. 스타터의 `createLinks()` 는 연습 과제로 남아 있습니다. D3 어댑터는 노드와 링크를 비반응형 시뮬레이션 상태로 복사하므로 D3의 좌표 업데이트가 Vue의 입력 감시자를 반복해서 트리거하지 않습니다. 틱 콜백은 렌더링된 그래프를 새로 고치고, 마운트 해제 시 시뮬레이션을 중지합니다.

브라우저 검사를 위해 승인된 브라우저 설치 절차를 사용하여 Playwright Chromium을 준비하세요. 가리킬 수 있습니다 `PLAYWRIGHT_CHROMIUM_EXECUTABLE_PATH` 기존 Chromium 실행 파일을 다운로드하는 대신 사용할 수 있습니다. 저장소 루트에서 두 앱을 소스 출력 디렉터리 외부에 빌드한 다음 실행하세요:

```shell
npm --prefix 3-Data-Visualization/13-meaningful-visualizations/starter run build -- --outDir ../../artifacts/starter-dist
npm --prefix 3-Data-Visualization/13-meaningful-visualizations/solution run build -- --outDir ../../artifacts/solution-dist
npm --prefix 3-Data-Visualization/13-meaningful-visualizations/solution run test:browser
```

테스트는 루프백 전용 서버를 시작하고, 외부 브라우저 요청을 차단하며, 노드를 확인합니다/링크, 애니메이션, 크기 조정 및 정리 과정을 확인하고, 스크린샷을 아래에 저장한 다음 `3-Data-Visualization/artifacts`, 브라우저와 서버를 종료합니다. 빌드하기 전에 두 앱 디렉터리 모두에 종속성을 설치하세요. Playwright는 솔루션에만 개발 종속성으로 포함됩니다.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->