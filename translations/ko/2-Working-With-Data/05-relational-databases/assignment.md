# 공항 데이터 표시

다음과 같은 [데이터베이스](https://raw.githubusercontent.com/Microsoft/Data-Science-For-Beginners/main/2-Working-With-Data/05-relational-databases/airports.db) 기반으로 구축된 [SQLite](https://sqlite.org/index.html) 가 제공되었습니다. 이 데이터베이스에는 공항 정보가 들어 있습니다. 스키마는 아래와 같습니다. 여러 도시의 공항 정보를 표시하기 위해 [SQLite 확장 프로그램](https://marketplace.visualstudio.com/items?itemName=alexcvzz.vscode-sqlite&WT.mc_id=academic-77958-bethanycheum) 을 [Visual Studio Code](https://code.visualstudio.com?WT.mc_id=academic-77958-bethanycheum) 에서 사용합니다.

## 안내

과제를 시작하려면 몇 가지 단계를 거쳐야 합니다. 도구를 설치하고 샘플 데이터베이스를 다운로드해야 합니다.

### 시스템 설정

Visual Studio Code와 SQLite 확장 프로그램을 사용하여 데이터베이스와 상호작용할 수 있습니다.

1. 다음으로 이동하여 [code.visualstudio.com](https://code.visualstudio.com?WT.mc_id=academic-77958-bethanycheum) 안내에 따라 Visual Studio Code를 설치합니다
1. 다음을 설치합니다: [SQLite 확장 프로그램](https://marketplace.visualstudio.com/items?itemName=alexcvzz.vscode-sqlite&WT.mc_id=academic-77958-bethanycheum) Marketplace 페이지의 안내에 따라 확장 프로그램을 설치합니다

### 데이터베이스 다운로드 및 열기

다음으로 데이터베이스를 다운로드하고 엽니다.

1. 다음을 다운로드하여 [GitHub에서 데이터베이스 파일을](https://raw.githubusercontent.com/Microsoft/Data-Science-For-Beginners/main/2-Working-With-Data/05-relational-databases/airports.db) 디렉터리에 저장합니다
1. Visual Studio Code를 엽니다
1. SQLite 확장 프로그램에서 데이터베이스를 열려면 다음을 선택합니다: **Ctl-Shift-P** (또는 **Cmd-Shift-P** Mac에서는) 입력합니다 `SQLite: Open database`
1. 다음을 선택합니다: **파일에서 데이터베이스 선택** 를 선택하고 이전에 다운로드한 **airports.db** 파일을 엽니다
1. 데이터베이스를 연 후에도 (화면에 아무런 변화가 없을 것입니다), 다음을 선택하여 새 쿼리 창을 만듭니다: **Ctl-Shift-P** (또는 **Cmd-Shift-P** Mac에서는) 입력합니다 `SQLite: New query`

창이 열리면 새 쿼리 창에서 데이터베이스에 SQL 문을 실행할 수 있습니다. 다음 명령을 사용할 수 있습니다: **Ctl-Shift-Q** (또는 **Cmd-Shift-Q** Mac에서는) 데이터베이스에 쿼리를 실행합니다.

> [!NOTE] 
> SQLite 확장 프로그램에 대한 자세한 내용은 다음 [문서](https://marketplace.visualstudio.com/items?itemName=alexcvzz.vscode-sqlite&WT.mc_id=academic-77958-bethanycheum)

## 데이터베이스 스키마

데이터베이스의 스키마는 테이블의 설계와 구조를 의미합니다. **airports** 데이터베이스에는 두 개의 테이블이 있으며, `cities`에는 영국과 아일랜드의 도시 목록이 들어 있고 `airports`에는 모든 공항 목록이 들어 있습니다. 일부 도시에는 공항이 여러 개 있을 수 있으므로 정보를 저장하기 위해 두 개의 테이블이 만들어졌습니다. 이 연습에서는 조인을 사용하여 여러 도시의 정보를 표시합니다.

| 도시           |
| ---------------- |
| id (PK, 정수) |
| city (텍스트)      |
| country (텍스트)   |

| 공항                         |
| -------------------------------- |
| id (PK, 정수)                 |
| name (텍스트)                      |
| code (텍스트)                      |
| city_id (의 id를 참조하는 FK **Cities**) |

## 과제

다음 정보를 반환하는 쿼리를 작성하세요:

1. 의 모든 도시 이름 `Cities` 테이블
1. 의 아일랜드 내 모든 도시 `Cities` 테이블
1. 도시 및 국가와 함께 모든 공항 이름
1. 영국 런던의 모든 공항

## 평가 기준

| 우수 | 보통 | 개선 필요 |
| --------- | -------- | ----------------- |
| 실행 가능한 읽기 전용 쿼리 4개가 요청된 열과 올바른 행을 반환하며, 일치하지 않는 공항에 대해 설명합니다 | 쿼리 3개 이상이 작동하지만 조인 또는 해석에 대한 설명이 필요합니다 | 올바른 쿼리가 3개 미만이거나 일치하는 키 없이 조인했습니다 |

## 참고 쿼리 및 점검

저장소에 이미 `airports.db`가 포함되어 있으므로 복제한 후 다운로드할 필요가 없습니다. SQLite를 지원하는 편집기나 Python 표준 라이브러리의 `sqlite3` 를 사용하여 로컬에서 쿼리할 수 있습니다. 개수를 맞추기 위해 데이터베이스를 편집하지 마세요.

```sql
SELECT city FROM cities ORDER BY city;
SELECT city FROM cities WHERE country = 'Ireland' ORDER BY city;
SELECT airports.name, cities.city, cities.country
FROM airports INNER JOIN cities ON airports.city_id = cities.id
ORDER BY airports.name;
SELECT airports.name, airports.code
FROM airports INNER JOIN cities ON airports.city_id = cities.id
WHERE cities.city = 'London' AND cities.country = 'United Kingdom'
ORDER BY airports.name;
```

함께 제공된 버전에서 예상되는 값은 **170**, **16**, **180** 및 **6** 행입니다. 공항은 181개이지만 그중 하나는 일치하는 도시가 없어 내부 조인에서 제외됩니다. 해당 공항은 `LEFT JOIN` 와 `WHERE cities.id IS NULL`를 사용해 찾으세요. 키가 고유하지 않으면 조인으로 행 수가 늘어날 수도 있으므로, 테이블 크기가 같다고 가정하지 말고 항상 키를 확인하세요.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->