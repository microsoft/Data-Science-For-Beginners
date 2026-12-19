# 위험한 관계 데이터 시각화 프로젝트

저장소 전체 프로필에서 지원하는 Node.js 릴리스를 확인하려면 [INSTALLATION.md](../../../INSTALLATION.md)를 참조하세요. 이 릴리스는 이 앱의 엔진 요구 사항도 충족합니다. npm은 Node.js에 포함되어 있습니다. 다음 명령을 이 `starter` 디렉터리에서 실행하세요.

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
Vue의 호환성 빌드는 레슨의 `vue-d3-network` 컴포넌트가 작동하도록 유지하면서
더 이상 사용되지 않는 Vue CLI 종속성 체인은 유지하지 않습니다.

`createLinks()` in `src/components/Nodes.vue` 은 의도적으로 미완성 상태입니다. 스타터는 이를 구현할 때까지 분리된 문자 노드 15개를 표시합니다. 다음을 따르세요 [수업의 정체성을 보존하는 알고리즘](../README.md); 참조 솔루션에는 링크가 176개 있습니다. 다음을 참조하세요 [솔루션 검증 안내](../solution/README.md#validate-the-graph) 두 앱에서 공통으로 사용하는 데이터 세트 및 브라우저 검사에 관한 안내입니다.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->