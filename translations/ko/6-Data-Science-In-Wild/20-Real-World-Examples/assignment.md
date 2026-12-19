# Planetary Computer 데이터 세트 탐색

## 지침

공개 [Catalog](https://planetarycomputer.microsoft.com/catalog) 및
[Explorer](https://planetarycomputer.microsoft.com/explore) 를 사용해 작고
재현 가능한 지속가능성 사례 하나를 조사하세요. 이 핵심 활동에는 Azure 구독, 계정
신청 또는 관리형 Hub가 필요하지 않습니다.

1. 다음을 읽으세요: [Explorer 가이드](https://planetarycomputer.microsoft.com/docs/overview/explorer/)
   및 컬렉션의 설명, 라이선스, 제공자, 단위와 해상도.
2. 다음을 선택하세요: [Landsat Collection 2 Level-2](https://planetarycomputer.microsoft.com/catalog/landsat-c2-l2)
   또는 문서화된 다른 컬렉션. 범위를 제한한 예로 Seattle
   지역 (경도 -122.4~ -122.2, 위도 47.5~47.7) 과 2023년 7월을 사용하세요.
3. 쿼리를 확장하기 전에 단일 장면을 렌더링하세요. 컬렉션/항목 ID,
   경계 상자, 날짜, 선택한 밴드/색상 눈금 및 접근 날짜를 기록하세요.
   컬렉션 전체를 다운로드하지 마세요.
4. 동일하게 보이는 증거를 담은 스크린샷과 텍스트 설명을 포함하세요.
   관찰 내용과 더 많은 데이터가 필요한 가설을 구분하세요.

### 공개 메타데이터 대안

다음 Python 표준 라이브러리 예제는 항목 하나가 포함된 페이지를 최대 한 페이지만
읽습니다. 인터넷은 필요하지만 로그인이나 유료 컴퓨팅은 필요하지 않습니다.
위성 래스터를 다운로드하지 않으며 Explorer에서 이를 렌더링했다는 증거도 아닙니다.

```python
import json
from urllib.parse import urlencode
from urllib.request import urlopen

parameters = urlencode({
    "collections": "landsat-c2-l2",
    "bbox": "-122.4,47.5,-122.2,47.7",
    "datetime": "2023-07-01T00:00:00Z/2023-07-31T23:59:59Z",
    "limit": 1,
})
url = "https://planetarycomputer.microsoft.com/api/stac/v1/search?" + parameters
with urlopen(url, timeout=30) as response:
    items = json.load(response)["features"]
for item in items:
    print(item["id"], item["properties"]["datetime"], item["bbox"])
    preview = item["assets"].get("rendered_preview")
    if preview:
        print(preview["href"])
```

이 쿼리는 `LC08_L2SP_046027_20230731_02_T1` 을 반환했습니다. 이는 2026년 12월 11일
검토 당시의 결과입니다. Catalog의 순서나 내용은 바뀔 수 있으므로 해당 ID를
강제로 사용하지 말고 실제로 받은 항목을 기록하세요. 장면의 촬영 범위는
요청한 경계 상자를 벗어날 수 있습니다. 메타데이터는 관측을 설명할 뿐 환경에 관한
결론을 제시하지 않습니다.

반환된 HTTPS 미리보기 링크를 열면 전체 해상도 래스터 밴드를 다운로드하지 않고도
해당 장면 하나를 볼 수 있습니다. 예제의 1.24 MB PNG는 검토 중에 가져와
육안으로 확인했으며 물, 개발 지역, 식생,
산과 흩어져 있는 밝은 구름/눈이 보입니다. 이러한 관찰만으로는
토지 이용 변화나 기후 추세를 입증할 수 없습니다. 반환된 링크에서 선택한 빨강/초록/파랑 밴드와
색상 설정을 기록하세요. 대화형 Explorer에서의 수용 여부는
별도로 확인해야 합니다.

### 오프라인 대안

서비스, 브라우저 또는 네트워크를 사용할 수 없다면 함께 제공된 과거의
Explorer 이미지를 사용하세요. 다음과 같이 표시하세요: **과거 이미지이며 새로운 쿼리 결과가 아님**.
보이는 내용만 설명하고 알 수 없는 컬렉션/날짜/밴드 세부 정보는
알 수 없음으로 표시한 뒤 확인에 필요한 사항을 설명하세요. 동일한 다섯
질문에 답할 수 있지만 새로운 환경 측정 결과나 현재 UI
검증을 주장해서는 안 됩니다.

![오프라인 분석에 사용되는 과거 Planetary Computer Explorer 인터페이스](../../../../translated_images/ko/planetary-computer-explorer.c1e95a9b053167d6.webp)

## 과제

다섯 가지 질문에 모두 답하세요.

1. 데이터 세트의 특징, 단위, 공간적/시간적 범위는 무엇인가요?
2. 시각화가 뒷받침하는 관찰은 무엇이며, 아직 가설로 남아 있는 것은 무엇인가요?
3. 이러한 관찰이 지속가능성 관련 질문에 어떻게 도움이 될 수 있나요?
4. 해상도, 구름, 표본 추출, 날짜 범위 또는 렌더링으로 인해 어떤 한계가 생기나요?
5. 어떤 대안적인 시각화가 도움이 되며, 여기에 어떤 추가 데이터가 필요한가요?

## 선택 확장 활동

컬렉션에 문서화된 샘플 노트북을 **로컬 컴퓨터** 에서 사용해
작은 부분 집합을 탐색하고 대안적인 시각화를 만드세요. 먼저 해당 노트북의
종속성, 다운로드 크기 및 라이선스 요구사항을 읽으세요. 서명된 에셋 URL은
만료될 수 있으므로 토큰을 공개하는 대신 문서화된 Planetary Computer 서명
워크플로를 사용하세요. 클라우드 처리는 필요하지 않으며 이
과제에서 허용되지 않습니다.

## 평가 기준

| 우수 | 보통 | 개선 필요 |
| --- | --- | --- |
| 다섯 질문에 모두 답하고 재현 가능한 쿼리/렌더링 선택 사항을 기록하거나 오프라인 대안을 명확히 표시하며 라이선스/제공자를 명시하고 관찰, 불확실성, 지속가능성 가설을 구분하며 텍스트 대안을 제공합니다. | 출처와 일부 한계를 제시하며 다섯 질문에 모두 답하지만 재현성이나 해석에 더 자세한 설명이 필요합니다. | 질문에 대한 답이나 출처 표시를 빠뜨리거나, 과거 이미지를 새로운 증거로 제시하거나, 시각화가 뒷받침하지 않는 결론을 도출합니다. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->