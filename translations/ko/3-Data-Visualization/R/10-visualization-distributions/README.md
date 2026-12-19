# 분포 시각화

|![분포와 히스토그램을 요약한 스케치노트](../../../../../translated_images/ko/10-Visualizing-Distributions.8097fd8abd7221a1.webp)|
|:---:|
| 분포 시각화 - _스케치노트 작성: [@nitya](https://twitter.com/nitya)_ |

이전 단원에서는 날개 길이의 의심스러운 값을 살펴보고 새의 범주별 길이를 비교했습니다. 여기서는 목록에 있는 종 전체에서 측정값이 어떻게 분포하는지 알아봅니다. 의심스러운 값은 조사해 볼 가치가 있지만, 이상치라고 해서 반드시 오류인 것은 아닙니다.

## [강의 전 퀴즈](https://ff-quizzes.netlify.app/en/ds/quiz/18)

## 새 데이터셋 살펴보기

데이터를 자세히 알아보는 또 다른 방법은 데이터의 분포, 즉 축을 따라 데이터가 어떻게 배열되는지 살펴보는 것입니다. 예를 들어 이 데이터셋에서 미네소타에 서식하는 새들의 최대 날개 길이나 최대 체중이 전반적으로 어떻게 분포하는지 알아보고 싶을 수 있습니다. 

이 단원 디렉터리에서 다음을 사용해 R을 시작하세요 `ggplot2` 이 이미 설치되어 있는 상태로 (다음을 참조하세요 [R 설치 및 검증 가이드](../README.md)). 체중 히스토그램에는 모든 새를 포함하세요. 09단원의 날개 길이 전용 필터는 체중에는 적용되지 않습니다.

```r
library(ggplot2)

birds <- read.csv("../../../data/birds.csv",fileEncoding="UTF-8-BOM")

birds_filtered <- birds
head(birds_filtered)
```

|      | 이름                         | ScientificName         | Category              | Order        | Family   | Genus       | ConservationStatus | MinLength | MaxLength | MinBodyMass | MaxBodyMass | MinWingspan | MaxWingspan |
| ---: | :--------------------------- | :--------------------- | :-------------------- | :----------- | :------- | :---------- | :----------------- | --------: | --------: | ----------: | ----------: | ----------: | ----------: |
|    0 | 검은배휘파람오리 | Dendrocygna autumnalis | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        47 |        56 |         652 |        1020 |          76 |          94 |
|    1 | 황갈색휘파람오리       | Dendrocygna bicolor    | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        45 |        53 |         712 |        1050 |          85 |          93 |
|    2 | 흰기러기                   | Anser caerulescens     | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        79 |        2050 |        4050 |         135 |         165 |
|    3 | 로스기러기                 | Anser rossii           | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |      57.3 |        64 |        1066 |        1567 |         113 |         116 |
|    4 | 큰흰이마기러기  | Anser albifrons        | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        81 |        1930 |        3310 |         130 |         165 |

이전 단원에서 했던 것처럼 산점도를 사용하면 데이터가 어떻게 분포하는지 빠르게 살펴볼 수 있습니다.

```r
ggplot(data=birds_filtered, aes(x=Order, y=MaxLength,group=1)) +
  geom_point() +
  ggtitle("Max Length per order") + coord_flip()
```

![목별 최대 길이](../../../../../translated_images/ko/max-length-per-order.e5b283d952c78c12.webp)

각 점은 생물학적 목별로 묶은 한 종의 최대 길이(센티미터)를 나타냅니다. 측정값의 각 구간에 몇 종이 속하는지 보려면 히스토그램을 사용하세요.

## 히스토그램 다루기

히스토그램은 <strong>히스토그램</strong> 수치 값을 구간으로 나누는데, 이 구간을 <strong>빈</strong>, 이라고 하며 각 구간의 관측값 수를 셉니다. 이름이 붙은 범주를 나타내는 막대 차트와 달리, 히스토그램의 가로축은 수치 척도를 따릅니다. ggplot2에서는 `geom_histogram()` 이 막대를 그립니다. 여기서 각 행은 새 한 마리가 아니라 한 종을 셉니다.

```r
ggplot(data = birds_filtered, aes(x = MaxBodyMass)) + 
  geom_histogram(bins=10)+labs(x="Maximum body mass (g)", y="Number of species")
```

![전체 데이터셋의 분포](../../../../../translated_images/ko/distribution-over-the-entire-dataset.d22afd3fa96be854.webp)

목록에 있는 대부분의 종은 최대 체중이 2,000g 미만입니다. 더 세밀하게 보려면 빈을 10개 대신 30개로 설정해 보세요. 빈 설정을 바꾸면 시각화는 달라지지만, 바탕이 되는 관측값은 바뀌지 않습니다.

```r
ggplot(data = birds_filtered, aes(x = MaxBodyMass)) +
  geom_histogram(bins=30)+labs(x="Maximum body mass (g)", y="Number of species")
```

![30개 빈을 사용한 분포](../../../../../translated_images/ko/distribution-30bins.6a3921ea7a421bf7.webp)

전체 분포는 **오른쪽으로 치우쳐 있으며**: 대부분의 관측값이 낮은 쪽에 있고 큰 체중 쪽으로 긴 꼬리가 이어집니다. 작은 종을 살펴보려면 하위 집합을 선택하되, 필터를 명확하게 설명하세요. 새 차트는 더 이상 모든 종을 나타내지 않습니다.

최대 체중이 1그램보다 크고 60그램보다 작은 새만 남도록 데이터를 필터링한 다음, 40개의 `bins`:

```r
birds_filtered_1 <- subset(birds_filtered, MaxBodyMass > 1 & MaxBodyMass < 60)
ggplot(data = birds_filtered_1, aes(x = MaxBodyMass)) + 
  geom_histogram(bins=40)+labs(x="Maximum body mass (g)", y="Number of species")
```

![필터링된 히스토그램](../../../../../translated_images/ko/filtered-histogram.6bf5d2bfd8253322.webp)

✅ 443종 전체로 되돌아가려면 `data=birds` 대신 `data=birds_filtered_1`을 사용하세요. 동일한 측정값을 선택하려면 `aes(x=MaxBodyMass)` 을 유지하세요.

히스토그램에 색상과 레이블을 멋지게 추가하는 방법도 살펴보세요.

2차원 <strong>히스토그램은</strong> 두 수치 축을 직사각형 빈으로 나눕니다. 각 직사각형의 색은 해당 두 구간에 속하는 관측값 수를 나타냅니다. 최대 체중(그램)과 최대 길이(센티미터)를 비교해 보세요.

```r
ggplot(data=birds_filtered_1, aes(x=MaxBodyMass, y=MaxLength) ) +
  geom_bin2d() +scale_fill_continuous(type = "viridis")
```

색상 척도는 상관관계의 강도가 아니라 종의 수를 나타냅니다. 관측값이 어디에 모이는지 살펴본 다음, 빈 설정을 달리해도 겉으로 보이는 관계가 유지되는지 확인하세요.

![2차원 그래프](../../../../../translated_images/ko/2d-plot.c504786f439bd7eb.webp)

히스토그램은 수치 데이터에 기본적으로 잘 맞습니다. 텍스트 데이터에 따른 분포를 확인해야 한다면 어떻게 해야 할까요? 

## 텍스트 데이터를 사용해 데이터셋의 분포 살펴보기 

이 데이터셋에는 새의 범주와 속, 종, 과, 그리고 보전 상태에 관한 유용한 정보도 들어 있습니다. 보전 정보를 자세히 살펴보겠습니다. 보전 상태에 따라 새들이 어떻게 분포하는지 알아볼까요?

> ✅ 데이터셋에서는 보전 상태를 설명할 때 여러 약어를 사용합니다. 이 약어는 종의 상태를 기록하는 단체인 [IUCN 적색목록 범주](https://www.iucnredlist.org/)에서 가져온 것입니다.
> 
> - CR: 위급
> - EN: 위기
> - EX: 절멸
> - LC: 관심대상 최소
> - NT: 준위협
> - VU: 취약

공통 빈 경계를 사용해 보전 상태별 최소 날개 길이를 묶으세요. 누적 히스토그램은 개수를 세로로 더하고, 겹쳐 그리는 방식은 투명한 막대를 높이를 더하지 않은 채 서로 겹쳐 표시합니다. 원래 상태 코드는 그대로 유지하고, 부수적인 순서가 아니라 이름으로 레이블을 지정하세요.

```r
status_labels <- c(EX="Extinct", CR="Critically Endangered", EN="Endangered",
                   NT="Near Threatened", VU="Vulnerable", LC="Least Concern")
status_colors <- c(EX="red", CR="orange", EN="gold", NT="green", VU="blue", LC="grey")
bin_edges <- seq(min(birds_filtered_1$MinWingspan), max(birds_filtered_1$MinWingspan), length.out=21)
ggplot(data=birds_filtered_1, aes(x = MinWingspan, fill = ConservationStatus)) +
  geom_histogram(position="stack", breaks=bin_edges) +
  scale_fill_manual(name="Conservation status", values=status_colors, labels=status_labels) +
  labs(x="Minimum wingspan (cm)", y="Number of species")
```

![날개 길이와 보전 상태 병합](../../../../../translated_images/ko/wingspan-conservation-collation.4024e9aa6910866a.webp)

종 193개의 하위 집합에는 LC=179, NT=10, VU=3, EN=1이 포함됩니다. 원시 개수는 대부분 LC 그룹의 영향을 받으며, 날개 길이가 보전 상태를 예측한다는 증거는 아닙니다. 예전 이미지에는 이전 버전이 보일 수 있으므로 현재 코드의 공통 빈 레이블과 합계를 사용하세요.

## 밀도 그래프

커널 밀도 추정은 **커널 밀도 추정 (KDE)** 이라고도 하며, 수치 분포를 부드럽게 추정해 그립니다. 세로축은 개수가 아니라 확률 밀도입니다. 정규화된 곡선 아래의 면적은 1입니다. 이는 새의 개체군 밀도와는 다른 개념이며, 개체군 밀도를 구하려면 단위 면적당 개체 수가 필요합니다.

다음을 사용해 `geom_density()` 최소 날개 길이의 분포를 추정하세요.

```r
ggplot(data = birds_filtered_1, aes(x = MinWingspan)) + 
  geom_density()
```

![밀도 그래프](../../../../../translated_images/ko/density-plot.675ccf865b76c690.webp)

이 곡선은 히스토그램과 동일한 최소 날개 길이 관측값을 요약하지만, 높이를 막대의 개수와 직접 비교할 수는 없습니다. 평활화 과정에서 구조가 가려지거나 측정 가능한 범위를 벗어날 수 있습니다. 이제 관측값에서 최대 체중의 분포를 추정해 보세요.

```r
ggplot(data = birds_filtered_1, aes(x = MaxBodyMass)) + 
  geom_density()
```

![체중 밀도](../../../../../translated_images/ko/bodymass-smooth.d31ce526d82b0a1f.webp)

대역폭은 <strong>대역폭</strong> 평활화 정도를 제어합니다. 더 작은 `adjust` 값은 국소적인 변화를 더 많이 드러내고, 더 큰 값은 더 많이 평활화합니다. 어느 설정이든 자동으로 더 정확한 것은 아닙니다.

```r
ggplot(data = birds_filtered_1, aes(x = MaxBodyMass)) + 
  geom_density(adjust = 1/5)
```

![덜 평활화한 체중](../../../../../translated_images/ko/less-smooth-bodymass.10f4db8b683cc17d.webp)

✅ 이 유형의 그래프에 사용할 수 있는 매개변수를 읽고 직접 실험해 보세요!

생물학적 목별 체중 분포를 비교해 보세요. 각 그룹의 곡선 아래 면적은 1이므로 그룹 크기가 아니라 분포 모양을 비교하게 됩니다. 각 곡선을 뒷받침하는 데이터의 양을 보여 주려면 옆에 개수 표를 함께 두세요.

```r
density_groups <- split(birds_filtered_1, birds_filtered_1$Order)
density_groups <- Filter(function(group) nrow(group) >= 5 &&
                           length(unique(group$MaxBodyMass)) > 1, density_groups)
density_birds <- do.call(rbind, density_groups)
ggplot(data=density_birds,aes(x = MaxBodyMass, fill = Order)) +
  geom_density(alpha=0.5)
```

변화가 있는 관측값이 5개 이상인 그룹에만 밀도 곡선을 표시합니다. 이 학습용 방지책은 관측값 하나만으로 부드러운 곡선을 맞추지 않도록 하기 위한 것이며, 통계적 보장을 뜻하지는 않습니다. 작은 그룹은 점으로 살펴보세요.
![목별 체중](../../../../../translated_images/ko/bodymass-per-order.9d2b065dd931b928.webp)

## 🚀 도전 과제

다른 분야에서 사용되는 히스토그램의 예를 찾아보세요. 어떤 측정값을 표시하고, 각 빈은 무엇을 세며, 빈 너비는 해석에 어떤 영향을 주나요? 차트가 복잡하다고 해서 반드시 더 유용한 것은 아닙니다.

## [강의 후 퀴즈](https://ff-quizzes.netlify.app/en/ds/quiz/19)

## 복습 및 자기 학습

수치 분포를 비교하는 데 `ggplot2` 을 사용했습니다. 더 연습하려면 두 수치 변수의 추정 밀도를 등고선으로 그리는 `geom_density_2d()`을 살펴보세요. 다음을 읽고 [문서](https://ggplot2.tidyverse.org/reference/geom_density_2d.html) 산점도와 동일한 관측값의 등고선을 비교해 보세요.

## 과제

[기술을 적용해 보세요](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->