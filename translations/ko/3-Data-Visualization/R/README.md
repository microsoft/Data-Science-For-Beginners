# R을 활용한 시각화

영어 R 대안은 Python 트랙과 동일하게 번들 데이터 세트를 사용해 09~12과의 내용을 다룹니다. 13과에서는 [공유 JavaScript 네트워크 프로젝트](../13-meaningful-visualizations/README.md), 별도의 R 애플리케이션은 아닙니다.

현재 지원되는 R 설치 환경을 준비하고, **ggplot2 4.0 이상** 및 **dplyr 1.1 이상** 을 갖춘 다음 시작하세요. 조직에서 승인한 CRAN 미러/패키지 설치 절차를 사용하세요. 분석 예제는 패키지를 설치하거나 데이터를 다운로드하지 않습니다. 이 예제에는 tidyverse, lubridate, colorspace, webr 또는 waffle이 필요하지 않습니다.

## 레슨 실행

R 작업 디렉터리를 해당 레슨의 README가 있는 디렉터리로 설정하세요 (예를 들어 `3-Data-Visualization/R/09-visualization-quantities`)입니다. 해당 `r` 코드 블록을 새 R 세션에서 순서대로 실행하세요. 다음과 같은 데이터 경로 `../../../data/birds.csv` 는 해당 디렉터리를 기준으로 합니다. 기존 삽화 이미지는 과거 자료이며, 코드에서 현재 레이블, 집계 및 차트 의미를 정의합니다.

필수 패키지는 아무것도 설치하지 않고 확인할 수 있습니다:

```r
stopifnot(requireNamespace("ggplot2", quietly=TRUE),
          requireNamespace("dplyr", quietly=TRUE))
stopifnot(packageVersion("ggplot2") >= "4.0.0",
          packageVersion("dplyr") >= "1.1.0")
sessionInfo()
```

## 영어 예제 검증

저장소 루트에서 Python과 `Rscript` 이 PATH에 있는 상태로 실행하세요:

```shell
python 3-Data-Visualization/tests/validate_r.py
```

러너는 영어 레슨 README 4개의 R 코드 펜스만 추출하고, 각 시퀀스를 <strong>새</strong> `Rscript --vanilla` 프로세스에서 실행하며, ggplot 객체를 PDF로 출력하고 데이터 세트의 합계와 집계를 확인합니다. 셸/설치 펜스나 현지화된 콘텐츠는 실행하지 않습니다. 스크립트, PDF 및 로그는 무시 대상으로 지정된 `3-Data-Visualization/artifacts/r`아래에 기록되며, 소스 노트북이나 삽화는 덮어쓰지 않습니다.

R 런타임 또는 패키지가 없는 경우 검증은 **실패한 검증 게이트**, 이지 통과가 아닙니다. 변경 사항을 확인하려면 R이 설치된 머신에서 이 명령을 실행하세요. Python 노트북이나 JavaScript 테스트로는 R을 검증할 수 없습니다. 저장소의 [검증 기록](../../VALIDATION.md) 에서 로컬 런타임 사용 가능 여부와 완료된 R CI 실행의 차이를 확인하세요.

## 실습 및 예상 결과

- [09: 수량](09-visualization-quantities/README.md): 조류 종 기록 443개이며, 범주별 개수의 합은 443입니다. 출처에 있는 의심스러운 날개 길이 관측값을 그대로 유지하세요.
- [10: 분포](10-visualization-distributions/README.md): 1~60 g 하위 집합의 종 기록 193개이며, 구간을 통일하고 개수를 정확히 표시하세요.
- [11: 비율](11-visualization-proportions/README.md): 버섯 관측값 8,124개: 식용 4,208개, 독성 3,916개입니다. 와플 차트의 타일 1,000개에는 명시적 반올림을 적용합니다.
- [12: 관계](12-visualization-relationships/README.md): 주별 꿀 관측값/626개 연도별 관측값입니다. 총량과 군집 가중 수확량은 주별 가격의 비가중 평균과 구별됩니다.
- [13: 의미 있는 시각화](13-meaningful-vizualizations/README.md): 공통 그래프 실습 및 과제입니다.

과제는 학습자가 직접 수행해야 합니다. Excel 활동은 차트를 수동으로 검토하는 연습이며, 이 검사를 실행해도 과제가 완료되는 것은 아닙니다.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->