# 데이터 다루기: 비관계형l Data

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/ko/06-NoSQL.42a91ea0cd5769fe.webp)|
|:---:|
|NoSQL 데이터 다루기 - _스케치 노트: [@nitya](https://twitter.com/nitya)_ |

## [강의 전 퀴즈](https://ff-quizzes.netlify.app/en/ds/quiz/10)

데이터는 관계형 데이터베이스에만 저장되는 것이 아닙니다. 이 단원에서는 비관계형 데이터를 중점적으로 다루며 스프레드시트와 NoSQL의 기본 사항을 살펴봅니다.

## 학습 목표 및 사전 요구 사항

5단원에서 배운 내용을 바탕으로 표 형식의 통합 문서와 JSON 문서를 비교하고, 셀 참조를 사용해 수익을 계산하며, 문서 필드를 필터링합니다. 스프레드시트 실습에는 Excel 또는 LibreOffice Calc가 필요합니다. 선택 사항인 로컬 Cosmos DB 실습의 플랫폼별 요구 사항은 아래에 설명되어 있으며 Azure 구독은 필요하지 않습니다.

## 스프레드시트

스프레드시트는 데이터베이스를 먼저 설정하지 않고도 데이터를 저장하고 살펴볼 수 있는 친숙한 방법입니다. 이 단원에서는 스프레드시트의 기본 구성 요소와 수식, 함수를 알아봅니다. 예제에서는 Microsoft Excel을 사용하지만, 다른 스프레드시트 애플리케이션에서도 이름은 다를 수 있어도 비슷한 기능을 제공하는 경우가 많습니다.

![워크시트 두 개가 있는 빈 Microsoft Excel 통합 문서](../../../../translated_images/ko/parts-of-spreadsheet.120711c82aa18a45.webp)

스프레드시트는 파일이므로 컴퓨터나 기기의 파일 시스템 또는 클라우드 기반 파일 시스템에서 사용할 수 있습니다. 소프트웨어는 브라우저에서 실행될 수도 있고, 컴퓨터에 설치하거나 앱으로 다운로드해야 하는 애플리케이션일 수도 있습니다. Excel에서는 이러한 파일을 **통합 문서** 라고도 하며, 이 단원의 나머지 부분에서는 이 용어를 사용합니다.

통합 문서에는 하나 이상의 <strong>워크시트</strong>, 가 들어 있으며, 각 워크시트는 탭으로 구분됩니다. 워크시트는 <strong>셀</strong>, 로 구성되며, 셀에는 값이나 수식이 들어갑니다. 셀은 행과 열이 교차하는 곳입니다. 열에는 문자 레이블이, 행에는 숫자 레이블이 붙습니다. 예를 들어, `B3` 는 B열 3행의 셀입니다. 머리글 셀은 행이나 열에 있는 값이 무엇을 의미하는지 설명합니다.

이러한 개념을 연습하기 위해 Microsoft Templates에서 처음 배포한 인벤토리 예제를 사용합니다. [Microsoft Templates](https://templates.office.com/).

### 인벤토리 관리 

"InventoryExample"이라는 스프레드시트 파일은 인벤토리 항목을 정리한 형식이 지정된 스프레드시트이며, "Inventory List", "Inventory Pick List", "Bin Lookup"이라는 탭이 있는 세 개의 워크시트로 구성되어 있습니다. Inventory List 워크시트의 4행은 머리글이며, 각 머리글 열의 셀에 어떤 값이 들어가는지 설명합니다.

사본을 열고 `InventoryExample.xltm` Excel에서 **매크로를 사용하지 않도록 설정합니다**. 수식 확인 실습에는 VBA가 필요하지 않습니다. LibreOffice Calc에서는 수식을 확인하되 서식이 일부 다를 수 있습니다. 파일을 불러오거나 캐시된 값을 보는 것만으로는 재계산이 검증되지 않습니다.

![Microsoft Excel의 인벤토리 목록 예제에서 강조 표시된 수식](../../../../translated_images/ko/formula-excel.ad1068c220892f5e.webp)

셀 값이 다른 셀의 값에 따라 결정되는 경우가 있습니다. Inventory List 스프레드시트는 인벤토리의 각 항목 비용을 추적합니다. 그렇다면 인벤토리 전체의 가치를 알고 싶다면 어떻게 해야 할까요? [<strong>수식</strong>](https://support.microsoft.com/en-us/office/overview-of-formulas-34519a4e-1e8d-4f4b-84d4-d642c4f63263) 은 셀 데이터에 대해 작업을 수행하며, 이 예제에서는 인벤토리 비용을 계산하는 데 사용됩니다. 이 스프레드시트는 Inventory Value 열에서 QTY 머리글 아래의 수량과 COST 머리글 아래의 비용을 곱해 각 항목의 가치를 계산하는 수식을 사용합니다. 셀을 두 번 클릭하거나 강조 표시하면 수식을 확인할 수 있습니다. 수식은 등호로 시작하고 그 뒤에 계산이나 연산이 오는 것을 알 수 있습니다. 

![Microsoft Excel의 인벤토리 목록 예제에서 강조 표시된 함수](../../../../translated_images/ko/function-excel.be2ae4feddc10ca0.webp)

Inventory Value 열의 합계를 계산하려면 Excel의 [**SUM 함수**](https://support.microsoft.com/en-us/office/sum-function-043e1c7d-7726-4e80-8f32-07b23e057f89)를 사용합니다. 함수는 이름이 지정된 계산이며, 함수의 <strong>인수</strong> 는 함수가 사용하는 값이나 셀 범위입니다. 예를 들어, `=SUM(D5:D10)` 는 D5부터 D10까지 셀의 값을 더합니다. 인벤토리 예제에서 `B3` 의 수식을 확인해 어떤 인벤토리 가치 셀들이 합계에 포함되는지 살펴보세요.

## NoSQL

NoSQL은 비관계형 데이터를 저장하는 다양한 방식을 통칭하는 용어로, "non-SQL", "non-relational" 또는 "not only SQL"로 해석할 수 있습니다. 이러한 데이터베이스 시스템은 네 가지 유형으로 분류할 수 있습니다.

![서로 다른 숫자 키 네 개가 각각 여러 값과 연결된 키-값 데이터 저장소의 그래픽 표현](../../../../translated_images/ko/kv-db.e8f2b75686bbdfcb.webp)
> 출처: [Michał Białecki 블로그](https://www.michalbialecki.com/2018/03/18/azure-cosmos-db-key-value-database-cloud/)

[키-값](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data#keyvalue-data-stores) 데이터베이스는 값과 연결된 고유 식별자인 고유 키를 짝지어 저장합니다. 이러한 쌍은 적절한 해시 함수를 사용하는 [해시 테이블](https://www.hackerearth.com/practice/data-structures/hash-tables/basics-of-hash-tables/tutorial/) 에 저장됩니다.


![사람, 관심사, 위치 간의 관계를 보여 주는 그래프 데이터 저장소의 그래픽 표현](../../../../translated_images/ko/graph-db.d13629152f79a9da.webp)
> 출처: [Microsoft](https://docs.microsoft.com/en-us/azure/cosmos-db/graph/graph-introduction#graph-database-by-example)

[그래프](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data#graph-data-stores) 데이터베이스는 데이터 간 관계를 설명하며 노드와 간선의 모음으로 표현됩니다. 노드는 학생이나 은행 거래 내역처럼 현실 세계에 존재하는 개체를 나타냅니다. 간선은 두 개체 간의 관계를 나타냅니다. 각 노드와 간선에는 해당 노드와 간선에 대한 추가 정보를 제공하는 속성이 있습니다.

![Identity와 Contact Info라는 두 개의 열 패밀리가 있는 고객 데이터베이스를 보여 주는 컬럼형 데이터 저장소의 그래픽 표현](../../../../translated_images/ko/columnar-db.ffcfe73c3e9063a8.webp)

[컬럼형](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data#columnar-data-stores) 데이터 저장소는 관계형 데이터 구조처럼 데이터를 열과 행으로 구성하지만, 각 열은 열 패밀리라는 그룹으로 나뉩니다. 한 열 패밀리 내의 모든 데이터는 서로 관련되어 있으며 하나의 단위로 검색하고 변경할 수 있습니다. 


### Azure Cosmos DB를 사용한 문서 데이터 저장소 

[문서](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data#document-data-stores) 데이터 저장소는 키-값 데이터 저장소의 개념을 확장한 것으로, 일련의 필드와 객체로 구성됩니다. 이 섹션에서는 Cosmos DB 에뮬레이터를 사용해 문서 데이터베이스를 살펴봅니다. 

Azure Cosmos DB for NoSQL은 JSON 문서를 저장하며 SQL과 유사한 쿼리 언어를 지원합니다. `SELECT` 와 `WHERE` 는 [이전 단원](../05-relational-databases/README.md)에서 본 것과 비슷해 보이지만, 동일한 SQL 방언이나 관계형 모델은 아닙니다. 예를 들어 Cosmos DB의 조인은 관계형 조인이 테이블 간에 수행되는 것과 달리 항목 내에서 수행됩니다. 로컬 Cosmos DB Emulator를 사용해 문서 가져오기와 쿼리를 연습합니다.

문서는 필드와 객체 값의 모음이며, 필드는 객체 값이 무엇을 나타내는지 설명합니다. 아래는 문서의 예입니다.

```json
{
    "firstname": "Eva",
    "age": 44,
    "id": "8c74a315-aebf-4a16-bb38-2430a9896ce5",
    "_rid": "bHwDAPQz8s0BAAAAAAAAAA==",
    "_self": "dbs/bHwDAA==/colls/bHwDAPQz8s0=/docs/bHwDAPQz8s0BAAAAAAAAAA==/",
    "_etag": "\"00000000-0000-0000-9f95-010a691e01d7\"",
    "_attachments": "attachments/",
    "_ts": 1630544034
}
```

이 문서에서 주목할 필드는 다음과 같습니다: `firstname`, `id`, 그리고 `age`입니다. 밑줄이 포함된 나머지 필드는 Cosmos DB에서 생성한 것입니다.

#### Cosmos DB Emulator로 데이터 탐색하기

로컬에서 **Azure Cosmos DB for NoSQL** 에뮬레이터를 사용하세요. 유료 Azure 계정은 필요하지 않습니다. 다음 [공식 설치 가이드](https://learn.microsoft.com/en-us/azure/cosmos-db/how-to-develop-emulator) 에는 Windows 설치 프로그램이 제공되어 있습니다 (64비트 Windows 10/11 또는 Windows Server 2019, 관리자 권한 설치, RAM 최소 2GB, 디스크 공간 10GB). 가이드에 따라 에뮬레이터를 시작하고 로컬 Data Explorer를 여세요. 인증서와 방화벽 규칙을 변경할 권한이 있는 컴퓨터에만 설치하세요.

Linux/macOS 사용자는 [에뮬레이터 변형 및 제한 사항](https://learn.microsoft.com/en-us/azure/cosmos-db/emulator) 과 [Linux 에뮬레이터 문서](https://learn.microsoft.com/en-us/azure/cosmos-db/emulator-linux)를 확인하세요. Windows 단계를 수정 없이 그대로 사용할 수 있다고 가정하지 마세요. 변형별로 플랫폼과 기능 지원이 다릅니다. 인증서 가져오기 안내를 따르고 TLS 유효성 검사를 비활성화하지 마세요. 이 출처의 지침은 2026년 12월에 검토했으며, 이번 업데이트 중에는 에뮬레이터 UI를 직접 실행해 보지 않았습니다.

에뮬레이터가 브라우저 창을 열면 Explorer 보기에서 문서를 살펴볼 수 있습니다.

![Cosmos DB Emulator의 Explorer 보기](../../../../translated_images/ko/cosmosdb-emulator-explorer.a1c80b1347206fe2.webp)

라는 로컬 데이터베이스를 만들고 `SampleDB` 라는 컨테이너를 만든 다음 파티션 키를 `Persons` 로 설정합니다 `/id`. 컨테이너에는 문서가 저장됩니다. 결과를 재현할 수 있도록 `PersonsData.json`, **이 아닌** 버전에 따라 달라지는 “Start with Sample” 데이터 세트를 사용하세요. 다음 **New Item**, 을 선택해 객체를 한 번에 하나씩 붙여넣고 고유한 문자열 `id` (`"person-1"` 부터 `"person-6"`)까지를 추가한 다음 저장합니다. 바깥쪽 JSON 배열 전체를 하나의 항목에 복사하지 마세요. 대량 업로드 UI를 사용하는 경우, 별도의 문서 여섯 개를 가져오고 고유 문자열 ID를 생성하거나 유지하는지 확인하세요.

![Cosmos DB Emulator에서 샘플 데이터 탐색하기](../../../../translated_images/ko/cosmosdb-emulator-persons.bf640586a7077c89.webp)

#### Cosmos DB Emulator로 문서 데이터 쿼리하기

새 SQL Query 버튼을 클릭해 샘플 데이터를 쿼리할 수도 있습니다 (왼쪽에서 두 번째 버튼).

`SELECT * FROM c` 을 누르면 컨테이너의 모든 문서가 반환됩니다. where 절을 추가해 40세 미만인 사람을 찾아보겠습니다.

`SELECT * FROM c where c.age < 40`

 ![Cosmos DB Emulator에서 샘플 데이터에 SELECT 쿼리를 실행하여 age 필드 값이 40 미만인 문서 찾기](../../../../translated_images/ko/cosmosdb-emulator-persons-query.6905ebb497e3cd04.webp)

제공된 사람 데이터 여섯 건을 사용하면 쿼리 결과로 **네 개의** 문서, 즉 Christophe, Prema, Arthur, Zoe가 반환됩니다. 이전 스크린샷에는 다른 샘플 데이터가 표시되어 있습니다. 결과는 제공된 레코드를 기준으로 해야 합니다.

#### JSON 및 문서

JSON은 객체, 배열, 원시 값을 표현합니다. 위에서 사용한 객체 여섯 개는 `PersonsData.json` 파일에 들어 있습니다. 가져오기 전에 고유 문자열 ID와 파티션 키를 확인하세요. JSON 응답이 자동으로 유효한 데이터베이스 항목이 되는 것은 아닙니다.

API의 JSON 응답을 데이터베이스 항목으로 사용하려면 먼저 준비해야 할 수 있습니다. 구조, 식별자, 파티션 키, 예약 필드를 확인하세요. 아래의 이전 예제는 Microsoft Twitter 계정에서 가져온 트윗 하나를 문서로 저장한 것입니다.

```json
{
    "created_at": "2021-08-31T19:03:01.000Z",
    "id": "1432780985872142341",
    "text": "Blank slate. Like this tweet if you’ve ever painted in Microsoft Paint before. https://t.co/cFeEs8eOPK",
    "_rid": "dhAmAIUsA4oHAAAAAAAAAA==",
    "_self": "dbs/dhAmAA==/colls/dhAmAIUsA4o=/docs/dhAmAIUsA4oHAAAAAAAAAA==/",
    "_etag": "\"00000000-0000-0000-9f84-a0958ad901d7\"",
    "_attachments": "attachments/",
    "_ts": 1630537000
}
```

이 문서에서 주목할 필드는 다음과 같습니다: `created_at`, `id`, 그리고 `text`.

이것은 **2021년의 과거 Twitter 스냅샷**, 이며 현재 X/Twitter API를 호출하라는 지침이 아닙니다. API 계정은 필요하지 않습니다. 제공된 트윗 객체를 가져올 때는 문자열 `id`, `text` 과 `created_at`을 유지하고 Cosmos에서 생성한 `_rid`, `_self`, `_etag`, `_attachments` 과 `_ts` 필드는 제외하세요. 에뮬레이터가 자체 메타데이터를 생성합니다.

## 🚀 도전 과제


별도의 컨테이너에 `TwitterData.json` 있는 과거 레코드 열 개를 사용하세요:

1. JSON 파일의 작업용 사본을 별도로 만듭니다. 각 객체에서 `id`, `text` 과 `created_at`를 유지하고, 위에 나열된 Cosmos 생성 필드를 제거합니다.
1. 를 선택하고 **New Container**, 를 선택한 다음 기존 `SampleDB` 데이터베이스를 고르고 컨테이너 이름을 지정합니다 `Tweets`.
1. 파티션 키를 `/id`로 설정합니다. 사용 중인 것이 **로컬 에뮬레이터**, 이며 요금이 부과되는 Azure 계정이 아닌지 확인합니다.
1. 를 열고 `Tweets` 를 선택한 다음 **Upload Item** 을 사용해 정리한 사본을 가져옵니다. 에뮬레이터 변형에 대량 업로드 기능이 없다면 각 객체마다 **New Item** 을 사용하세요.
1. 를 실행하고 `SELECT * FROM c` 다음을 확인합니다: **별도의 항목 열 개**, 각 항목은 원래의 고유 문자열을 유지해야 합니다 `id`. 바깥쪽 배열을 하나의 항목으로 저장하지 마세요.

텍스트 필드에 Microsoft가 포함된 문서를 찾는 SELECT 쿼리를 몇 개 실행해 보세요. 힌트: 다음 키워드를 사용해 보세요 [LIKE](https://docs.microsoft.com/en-us/azure/cosmos-db/sql/sql-query-keywords#using-like-with-the--wildcard-character)

참고 쿼리: `SELECT c.id, c.text FROM c WHERE c.text LIKE '%Microsoft%'`입니다. 여기에 표시된 대소문자를 그대로 사용하세요. 제공된 트윗 객체 열 개 중 여섯 개에 `Microsoft`가 포함되어 있습니다. 에뮬레이터를 사용할 수 없더라도 JSON을 살펴보고 동등한 Python 필터를 적용해 데이터를 이해할 수 있습니다 (`'Microsoft' in item['text']`) . 다만 이는 **검증하지는 않습니다** Cosmos 쿼리 실행을.

### 선택적 런타임 검증

관리자 도우미 [`validate_cosmos.py`](../../../../2-Working-With-Data/tests/validate_cosmos.py) 는 이미 실행 중인 **NoSQL** 엔드포인트에서 가져오기와 쿼리를 수행합니다. 에뮬레이터 모드에서는 고유한 이름의 검증 데이터베이스를 만들고 파티션 키와 문서 왕복 처리를 확인한 다음 해당 데이터베이스만 삭제합니다. 또한 중복 항목이 HTTP 409로 거부되고 잘못된 쿼리가 HTTP 400으로 거부되는지도 확인합니다. 에뮬레이터를 설치하거나 Azure 계정을 프로비저닝하거나 Data Explorer UI를 검증하지는 않습니다. `/id` 저장소 루트에서 선택적 종속성을 격리된 환경에 설치합니다:

실행하기 전에

```shell
python -m pip install -r 2-Working-With-Data/tests/requirements-cosmos.txt
python 2-Working-With-Data/tests/validate_cosmos.py --run
```

를 비공개로 환경에 전달하고 `COSMOS_KEY` 를 에뮬레이터의 HTTPS 엔드포인트로 설정합니다 `COSMOS_ENDPOINT` 기본값은 (입니다 `https://localhost:8081/`). 공식 인증서 가져오기 지침을 따르세요. `COSMOS_CA_BUNDLE` 는 신뢰할 수 있는 PEM 인증서 번들을 가리킬 수 있습니다. TLS 검증을 절대 비활성화하거나 키를 커밋하지 마세요. 예상 개수는 **사람 6명, 40세 미만 4명, 트윗 10개, 대소문자를 구분해 Microsoft가 일치하는 항목 6개**. 종속성이나 설정이 누락되면 검사가 통과한 것이 아니라 차단된 것으로 보고됩니다.

클라우드 테스트는 별도의 명시적 승인을 받은 유지관리자 경로이며 **키가 필요 없는 Microsoft Entra 인증**, 이 아니라 `COSMOS_KEY`를 사용합니다 `dsbeg-validate-*` NoSQL 계정 `dsbeg-validation-*` 데이터베이스와 비어 있는 `Persons`/`Tweets` 파티션 키가 있는 컨테이너 `/id` 를 Azure 관리 API를 통해 만듭니다. Entra 데이터 평면 권한은 데이터베이스와 컨테이너를 만드는 데 필요한 관리 권한을 대체하지 않습니다. 다음을 사용하세요: [Cosmos DB 데이터 평면 기본 역할 안내](https://learn.microsoft.com/en-us/azure/cosmos-db/how-to-connect-role-based-access-control)기본 제공되는 Data Contributor 역할을 해당 전용 데이터베이스로 제한하세요.

로그인한 CLI ID와 구독을 확인한 후 엔드포인트를 비공개로 제공하고 다음을 실행합니다:

```shell
python 2-Working-With-Data/tests/validate_cosmos.py --run --allow-cloud --entra --subscription "<verified-subscription>" --database "<dedicated-database>" --report "<report-path>"
```

이 모드에서 도우미는 데이터만 가져오고 쿼리하며, 준비된 데이터베이스를 만들거나 삭제하지 않습니다. 리소스 소유자는 전용 계정을 삭제해야 합니다/리소스 그룹을 다음 `finally` 정리 절차에서 삭제하고, 검증이 실패한 경우에도 리소스가 없는지 별도로 확인해야 합니다. API에서 성공을 보고했다고 해서 정리가 완료된 것은 아닙니다. 이 확인을 위해 구독 전체 권한을 부여하지 마세요.

클라우드 테스트에는 요금이 발생할 수 있으며, 테스트 결과가 로컬 에뮬레이터나 해당 UI의 작동을 입증하지는 않습니다. 일반 풀 리퀘스트에서는 클라우드 리소스를 프로비저닝하거나 Azure 자격 증명을 제공해서는 안 됩니다. 표준 라이브러리 픽스처 및 격리 테스트는 다음을 사용해 실행할 수 있습니다 `python -m unittest discover -s 2-Working-With-Data/tests -p test_cosmos.py -v`.

## [강의 후 퀴즈](https://ff-quizzes.netlify.app/en/ds/quiz/11)



## 복습 및 자기 학습

- 이 스프레드시트에는 이 강의에서 다루지 않는 추가 서식 및 기능이 포함되어 있습니다. Microsoft는 다음과 같은 [방대한 문서 및 동영상 라이브러리](https://support.microsoft.com/excel) 를 제공하므로, 더 알아보고 싶다면 Excel 관련 자료를 확인해 보세요.

- 이 아키텍처 문서에서는 다양한 유형의 비관계형 데이터의 특성을 자세히 설명합니다: [비관계형 데이터 및 NoSQL](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data)

- Cosmos DB는 클라우드 기반 비관계형 데이터베이스로, 이 강의에서 언급한 여러 NoSQL 유형도 저장할 수 있습니다. 이러한 유형에 대해 자세히 알아보려면 다음 자료를 확인하세요: [Cosmos DB Microsoft Learn 모듈](https://docs.microsoft.com/en-us/learn/paths/work-with-nosql-data-in-azure-cosmos-db/)

## 과제

[Soda Profits](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->