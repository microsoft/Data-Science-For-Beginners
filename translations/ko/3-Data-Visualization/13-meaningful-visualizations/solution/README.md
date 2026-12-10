# 위험한 관계 데이터 시각화 프로젝트

시작하려면 npm과 Node.js <strong>20.19+ 또는 22.12+</strong>를 설치하세요. 종속 항목(`npm ci`)을 설치한 다음 프로젝트를 로컬에서 실행하세요(`npm run serve`).

## 프로젝트 설정
```
npm ci
```

### 개발용 컴파일 및 핫 리로드
```
npm run serve
```

### 프로덕션용 컴파일 및 최소화
```
npm run build
```

### ESLint로 코드 검사
```
npm run lint
```

### 구성 사용자 지정
[Vite 구성 참조](https://vite.dev/config/)를 확인하세요.
개발 서버는 localhost에서만 수신 대기합니다. 프로덕션 파일은 `dist`에 기록됩니다.
Vue의 호환성 빌드는 레슨의 `vue-d3-network` 컴포넌트를 계속 작동하게 합니다.
더 이상 사용되지 않는 Vue CLI 종속 항목 체인을 유지하지 않습니다.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->