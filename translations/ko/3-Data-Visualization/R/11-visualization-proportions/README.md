# 비율 시각화

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../../translated_images/ko/11-Visualizing-Proportions.3e82f24af94d206e.webp)|
|:---:|
|비율 시각화 - _스케치노트: [@nitya](https://twitter.com/nitya)_ |

이 강의에서는 <strong>비율</strong>: 전체 관측값 수로 나눈 범주별 개수를 시각화합니다. Agaricus/Lepiota 버섯 데이터 세트에는 23개 열과 8,124개의 가상 표본이 있습니다. 행의 수는 서로 다른 종의 수나 자연에서의 개체 수 추정치가 아닙니다.

이 표본은 데이터 분석을 학습하기 위한 것이며, 실제 버섯을 먹어도 안전한지 판단하기 위한 것이 아닙니다. 전체 중 각 부분을 표시하는 세 가지 방법을 비교해 봅니다.

- 파이 차트 🥧
- 도넛 차트 🍩
- 와플 차트 🧇

> 💡 이 강의의 ggplot2 예제를 사용해 버섯 데이터 세트를 살펴보세요. Microsoft의 [Charticulator 저장소](https://github.com/microsoft/charticulator) 는 보관 처리되었습니다. 관련 과거 튜토리얼은 필수 학습 경로가 아니며 유지 관리되지 않습니다.

## [강의 전 퀴즈](https://ff-quizzes.netlify.app/en/ds/quiz/20)

## 버섯 알아보기 🍄

이 강의 디렉터리에서 R을 시작하고 `ggplot2` 및 `dplyr` 를 이미 설치하세요. 자세한 내용은 [R 설치 및 검증 가이드](../README.md)를 참조하세요. 이 가상의 버섯 표본은 분석을 배우기 위한 것으로, 안전한 식별이나 식용 여부를 판단하기 위한 것이 아닙니다. 데이터를 가져와 봅시다:

```r
mushrooms = read.csv('../../../data/mushrooms.csv')
head(mushrooms)
```

분석에 활용하기 좋은 데이터가 표로 출력됩니다:


| class     | cap-shape | cap-surface | cap-color | bruises | odor    | gill-attachment | gill-spacing | gill-size | gill-color | stalk-shape | stalk-root | stalk-surface-above-ring | stalk-surface-below-ring | stalk-color-above-ring | stalk-color-below-ring | veil-type | veil-color | ring-number | ring-type | spore-print-color | population | habitat |
| --------- | --------- | ----------- | --------- | ------- | ------- | --------------- | ------------ | --------- | ---------- | ----------- | ---------- | ------------------------ | ------------------------ | ---------------------- | ---------------------- | --------- | ---------- | ----------- | --------- | ----------------- | ---------- | ------- |
| 독버섯 | 볼록형    | 매끄러운      | 갈색     | 상처가 나면 변색 | 자극적인 냄새 | 떨어진 주름살            | 촘촘한        | 좁은    | 검은색      | 넓어지는   | 같음      | 매끄러운                   | 매끄러운                   | 흰색                  | 흰색                  | 부분형   | 흰색      | 하나         | 매달린형   | 검은색             | 흩어진  | 도시   |
| 식용 버섯    | 볼록형    | 매끄러운      | 노란색    | 상처가 나면 변색 | 아몬드 향  | 떨어진 주름살            | 촘촘한        | 넓은     | 검은색      | 넓어지는   | 곤봉형       | 매끄러운                   | 매끄러운                   | 흰색                  | 흰색                  | 부분형   | 흰색      | 하나         | 매달린형   | 갈색             | 많음   | 풀밭 |
| 식용 버섯    | 종 모양      | 매끄러운      | 흰색     | 상처가 나면 변색 | 아니스 향   | 떨어진 주름살            | 촘촘한        | 넓은     | 갈색      | 넓어지는   | 곤봉형       | 매끄러운                   | 매끄러운                   | 흰색                  | 흰색                  | 부분형   | 흰색      | 하나         | 매달린형   | 갈색             | 많음   | 초원 |
| 독버섯 | 볼록형 | 비늘 모양 | 흰색 | 상처가 나면 변색 | 자극적인 냄새 | 떨어진 주름살 | 촘촘한 | 좁은 | 갈색 | 넓어지는 | 같음 | 매끄러운 | 매끄러운 | 흰색 | 흰색 | 부분형 | 흰색 | 하나 | 매달린형 | 검은색 | 흩어진 | 도시 |
| 식용 버섯 | 볼록형 | 매끄러운 | 녹색 | 상처가 나도 변색되지 않음 | 없음 | 떨어진 주름살 | 빽빽한 | 넓은 | 검은색 | 가늘어지는 | 같음 | 매끄러운 | 매끄러운 | 흰색 | 흰색 | 부분형 | 흰색 | 하나 | 쉽게 사라지는 | 갈색 | 풍부함 | 풀밭 |
| 식용 버섯 | 볼록형 | 비늘 모양 | 노란색 | 상처가 나면 변색 | 아몬드 향 | 떨어진 주름살 | 촘촘한 | 넓은 | 갈색 | 넓어지는 | 곤봉형 | 매끄러운 | 매끄러운 | 흰색 | 흰색 | 부분형 | 흰색 | 하나 | 매달린형 | 검은색 | 많음 | 풀밭 |
      
열은 텍스트를 사용해 범주를 설명합니다. 비율을 그리려면 각 범주의 행 수를 세면 됩니다. 범주 이름에 임의의 숫자를 지정할 필요는 없습니다. `names()` 은 데이터 형식이 아니라 열 이름을 나열합니다. 기본적으로 `read.csv()` 는 열 이름의 하이픈을 마침표로 바꾸므로, 코드에서 `cap.color` 대신 이것을 사용합니다. `cap-color`:

```r
names(mushrooms)
```

출력은 다음과 같습니다:

```output
[1] "class"                    "cap.shape"               
 [3] "cap.surface"              "cap.color"               
 [5] "bruises"                  "odor"                    
 [7] "gill.attachment"          "gill.spacing"            
 [9] "gill.size"                "gill.color"              
[11] "stalk.shape"              "stalk.root"              
[13] "stalk.surface.above.ring" "stalk.surface.below.ring"
[15] "stalk.color.above.ring"   "stalk.color.below.ring"  
[17] "veil.type"                "veil.color"              
[19] "ring.number"              "ring.type"               
[21] "spore.print.color"        "population"              
[23] "habitat"            
```

열을 기준으로 행을 그룹화한 다음 `class` 를 사용해 각 그룹의 표본 수를 셉니다: `n()` 를 사용합니다:

```r
library(dplyr)
grouped=mushrooms %>%
  group_by(class) %>%
  summarise(count=n())
```


새 요약 결과를 출력합니다 `grouped`; 원래 행은 `mushrooms` 에 그대로 남아 있습니다:

```r
print(grouped)
```


| class | 개수 |
| --------- | --------- |
| 식용 버섯 | 4208 |
| 독버섯| 3916 |



이 표에 제시된 순서대로 클래스 범주 레이블을 만들면 파이 차트를 그릴 수 있습니다. 

## 파이 차트!

하나의 **파이 차트** 는 개수에 비례하는 조각으로 원을 나눕니다. 두 클래스는 총 8,124개 표본의 전체를 구성합니다. 식용은 51.8%, 독버섯은 48.2%입니다. 독자가 조각의 각도로 값을 추정하지 않아도 되도록 차트 옆에 표를 함께 두세요.

```r
pie(grouped$count,grouped$class, main="Edible?")
```

짜잔, 두 버섯 클래스에 따른 데이터 비율을 보여 주는 파이 차트입니다. 레이블의 순서를 정확하게 설정하는 것이 특히 중요하므로, 레이블 배열을 만든 순서가 맞는지 반드시 확인하세요.!

![파이 차트](../../../../../translated_images/ko/pie1-wb.685df063673751f4.webp)

## 도넛 차트!

시각적으로 조금 더 흥미로운 파이 차트는 가운데에 구멍이 있는 도넛 차트입니다. 이 방법으로 데이터를 살펴보겠습니다.

버섯이 자라는 여러 서식지를 살펴보세요:

```r
library(dplyr)
habitat=mushrooms %>%
  group_by(habitat) %>%
  summarise(count=n())
print(habitat)
```

출력은 다음과 같습니다:

| 서식지| 개수 |
| --------- | --------- |
| 풀밭    | 2148 |
| 낙엽| 832 |
| 초원    | 292 |
| 길가| 1144 |
| 도시    | 368 |
| 폐기물| 192 |
| 숲| 3148 |


여기서는 서식지를 기준으로 데이터를 그룹화합니다. 서식지가 7개이므로 이를 도넛 차트의 레이블로 사용하세요:

```r
library(ggplot2)
ggplot(habitat, aes(x=2, y=count, fill=habitat)) +
  geom_col(width=1, color="white") +
  coord_polar(theta="y") + xlim(0.5, 2.5) +
  theme_void() + labs(title="Mushroom habitats", fill="Habitat")
```

![도넛 차트](../../../../../translated_images/ko/donut-wb.34e6fb275da9d834.webp)

이 코드는 ggplot2만 사용합니다. 누적 세로 막대가 극좌표에서 고리 모양으로 바뀝니다. 레이블은 개수와 같은 서식지 열에서 가져옵니다.

범주가 7개라면 레이블이 있는 가로 막대 차트가 조각보다 비교하기 쉬운 경우가 많습니다. 색상에 의존하지 않고 값도 확인할 수 있도록 두 차트 중 어느 것을 사용하든 서식지별 개수 표를 함께 두세요.

데이터를 그룹화한 다음 파이 또는 도넛 차트로 표시하는 방법을 배웠으니, 이제 다른 차트 유형도 살펴볼 수 있습니다. 수량을 다른 방식으로 탐색하는 와플 차트를 시도해 보세요.

## 와플 차트!

와플 차트는 정사각형 격자로 비율을 보여 줍니다. 분석 도중 다른 패키지를 설치하지 않고, 이미 불러온 ggplot2로 만들 수 있습니다.

데이터에서 그룹화할 부분을 선택하세요:

```r
library(dplyr)
cap_color=mushrooms %>%
  group_by(cap.color) %>%
  summarise(count=n())
print(cap_color)
```

레이블을 만든 다음 데이터를 그룹화하여 와플 차트를 만드세요:

```r
quotas <- cap_color$count / sum(cap_color$count) * 1000
tile_counts <- floor(quotas)
remaining <- 1000 - sum(tile_counts)
if (remaining > 0) {
  largest <- order(quotas - tile_counts, decreasing=TRUE)[seq_len(remaining)]
  tile_counts[largest] <- tile_counts[largest] + 1
}
tiles <- data.frame(
  x=rep(seq_len(50), 20), y=rep(seq_len(20), each=50),
  color=rep(cap_color$cap.color, tile_counts))
palette <- c(Brown="brown", Buff="tan", Cinnamon="maroon", Green="green",
             Pink="pink", Purple="purple", Red="red", White="whitesmoke", Yellow="yellow")
ggplot(tiles, aes(x, y, fill=color)) +
  geom_tile(color="white") + coord_equal() + theme_void() +
  scale_fill_manual(values=palette) +
  labs(title="Mushroom cap colors — each tile is approximately 0.1%", fill="Cap color")
```

최대 나머지 방식은 정수 개수의 타일로 시작한 다음, 남은 타일을 소수 부분이 큰 범주에 배정합니다. 타일 1,000개의 합은 100%이며, 각 범주와 정확한 비율의 차이는 타일 하나 미만입니다. 색상 이름은 가정된 정렬 순서가 아니라 범주에 대응합니다.

![와플 차트](../../../../../translated_images/ko/waffle.aaa75c5337735a6e.webp)

전체 중 각 부분을 표시하는 세 가지 방법을 연습했습니다. 하나를 선택하기 전에 범주가 서로 겹치지 않고 개수의 합이 표시된 총계와 일치하는지 확인하세요. 정확한 개수를 확인할 수 있도록 유지하고, 전체 중 각 부분을 보여 주는 것보다 정밀한 비교가 중요하다면 막대 차트를 사용하세요.

## 🚀 도전 과제

ggplot2를 사용해 동일한 범주별 개수를 파이 차트와 막대 차트로 비교하세요. 범주 레이블과 색상을 일관되게 유지하고, 어느 차트가 작은 차이를 비교하기 쉬운지 설명하세요.

## [강의 후 퀴즈](https://ff-quizzes.netlify.app/en/ds/quiz/21)

## 복습 및 자기 학습

파이, 도넛, 와플 차트 중 무엇을 사용해야 할지 항상 분명한 것은 아닙니다. 이 주제에 관한 다음 글을 읽어 보세요:

https://www.beautiful.ai/blog/battle-of-the-charts-pie-chart-vs-donut-chart

https://medium.com/@hypsypops/pie-chart-vs-donut-chart-showdown-in-the-ring-5d24fd86a9ce

https://www.mit.edu/~mbarker/formula1/f1help/11-ch-c6.htm

https://medium.datadriveninvestor.com/data-visualization-done-the-right-way-with-tableau-waffle-chart-fdf2a19be402

이처럼 결정하기 어려운 문제에 대한 추가 정보를 조사해 보세요.

## 과제

[Excel에서 직접 해 보세요](../../11-visualization-proportions/assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->