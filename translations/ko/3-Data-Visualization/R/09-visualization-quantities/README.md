# 수량 시각화하기

|![수량을 시각화하는 방법을 요약한 스케치 노트](../../../../../translated_images/ko/09-Visualizing-Quantities.5c846edd805a5238.webp)|
|:---:|
| 수량 시각화하기 - _스케치 노트 작성: [@nitya](https://twitter.com/nitya)_ |

이 수업에서는 R을 사용해 미네소타 조류 종 데이터셋의 측정값을 비교하고 범주별 개수를 셉니다. 443개 행은 각각 개별 새나 개체군 조사 결과가 아니라 하나의 종을 나타냅니다. 또한 준비된 데이터셋에 오류가 없다고 가정하지 않고 의심스러운 측정값을 살펴봅니다.

## [강의 전 퀴즈](https://ff-quizzes.netlify.app/en/ds/quiz/16)

## ggplot2로 날개폭 살펴보기

다양한 종류의 단순한 그래프와 정교한 그래프를 모두 만들 수 있는 훌륭한 라이브러리는 [ggplot2](https://cran.r-project.org/web/packages/ggplot2/index.html)입니다. 일반적으로 이 라이브러리를 사용해 데이터를 그래프로 나타내는 과정에는 데이터프레임에서 분석할 부분을 정하고, 필요한 데이터 변환을 수행하고, x축과 y축 값을 지정하고, 표시할 그래프 종류를 결정한 뒤 그래프를 표시하는 단계가 포함됩니다.

`ggplot2` 을 따릅니다 [그래픽 문법](https://en.wikipedia.org/wiki/Ggplot2): 차트를 데이터, 시각적 매핑, 레이어로 설명하는 방법입니다. **미적 매핑** 은 열을 가로 위치나 색상과 같은 시각적 속성에 연결합니다. **기하 요소** 는 점, 선, 막대처럼 그릴 표시 요소를 지정합니다.

> ✅ 그래프 = 데이터 + 미적 요소 + 기하 요소
>
> - 데이터는 데이터셋을 의미합니다
> - 미적 요소는 살펴볼 변수를 나타냅니다 (x 변수와 y 변수)
> - 기하 요소는 그래프의 종류를 의미합니다 (선 그래프, 막대 그래프 등)

가장 적절한 기하 요소 (그래프 종류) 는 데이터와 그래프로 전달하고자 하는 이야기에 따라 선택합니다. 

> - 시간에 따른 추세 분석: 선 그래프
> - 범주별 값 비교: 막대 그래프 또는 세로 막대 그래프
> - 전체에서 각 부분이 차지하는 비율 표시: 원 그래프
> - 수치 분포 표시: 히스토그램 또는 상자 그림
> - 두 측정값 사이의 관계 표시: 산점도

✅ 이 설명용 [요약표](https://nyu-cdsc.github.io/learningr/assets/data-visualization-2.1.pdf) 도 참고해 보세요.

## 조류 날개폭 값에 대한 선 그래프 만들기

이 수업 디렉터리를 작업 디렉터리로 설정한 채 R 콘솔을 열고 데이터셋을 가져옵니다. 시작하기 전에 다음을 사용해 R을 준비하세요: `ggplot2` 및 `dplyr` 소속 기관에서 승인한 패키지 소스를 사용하세요. 예제에서는 패키지를 설치하지 않습니다. 자세한 내용은 [R 검증 안내](../README.md).
> 참고: 데이터셋은 이 저장소의 루트에 있는 `/data` 폴더에 저장되어 있습니다.

데이터셋을 가져와 처음 몇 행을 살펴보겠습니다. R의 `head()` 은 기본적으로 여섯 행을 표시합니다. 아래 표는 그중 다섯 행을 발췌한 것입니다.

```r
birds <- read.csv("../../../data/birds.csv",fileEncoding="UTF-8-BOM")
head(birds)
```

데이터의 처음 부분에는 텍스트와 숫자가 섞여 있습니다:

|      | 이름                         | 학명         | 범주              | 목        | 과   | 속       | 보전 상태 | 최소 길이 | 최대 길이 | 최소 체중 | 최대 체중 | 최소 날개폭 | 최대 날개폭 |
| ---: | :--------------------------- | :--------------------- | :-------------------- | :----------- | :------- | :---------- | :----------------- | --------: | --------: | ----------: | ----------: | ----------: | ----------: |
|    0 | 검은배휘파람오리 | Dendrocygna autumnalis | 오리/거위/물새 | 기러기목 | 오리과 | 휘파람오리속 | 관심대상종                 |        47 |        56 |         652 |        1020 |          76 |          94 |
|    1 | 황갈색휘파람오리       | Dendrocygna bicolor    | 오리/거위/물새 | 기러기목 | 오리과 | 휘파람오리속 | 관심대상종                 |        45 |        53 |         712 |        1050 |          85 |          93 |
|    2 | 눈거위                   | Anser caerulescens     | 오리/거위/물새 | 기러기목 | 오리과 | 기러기속       | 관심대상종                 |        64 |        79 |        2050 |        4050 |         135 |         165 |
|    3 | 로스거위                 | Anser rossii           | 오리/거위/물새 | 기러기목 | 오리과 | 기러기속       | 관심대상종                 |      57.3 |        64 |        1066 |        1567 |         113 |         116 |
|    4 | 큰흰이마기러기  | Anser albifrons        | 오리/거위/물새 | 기러기목 | 오리과 | 기러기속       | 관심대상종                 |        64 |        81 |        1930 |        3310 |         130 |         165 |

최대 날개폭 값을 그래프로 나타내 보겠습니다. 길이와 날개폭은 센티미터로 (cm)표시하고, 체중은 그램으로 표시합니다 (g). 의심스러운 값은 아래에서 살펴봅니다.

```r
library("ggplot2")
ggplot(data=birds, aes(x=Name, y=MaxWingspan,group=1)) +
  geom_line() 
```

여기서는 이미 설치된 `ggplot2` 패키지를 불러오고 `library("ggplot2")`. `ggplot()` 데이터셋과 축 변수를 지정하며, `geom_line()` 는 선을 추가합니다. 조류 이름은 시계열 데이터가 아니므로, 이 첫 선 그래프는 값의 분포를 탐색하는 것이지 추세의 증거가 아닙니다.

![최대 날개폭 선 그래프](../../../../../translated_images/ko/MaxWingspan-lineplot.b12169f99d26fdd2.webp)

무엇이 바로 눈에 띄나요? 이상치가 적어도 하나 있는 것 같습니다. 날개폭이 꽤 크네요! 날개폭이 2,000센티미터가 넘으면 20미터보다 깁니다. 미네소타에 익룡이라도 돌아다니는 걸까요? 조사해 봅시다.

Excel에서 측정값을 정렬해 이런 특이한 값을 찾을 수도 있습니다. 여기서는 그래프에서 계속 직접 살펴보되, 출처와 단위를 확인하지 않고 값을 수정하지 마세요.

어떤 새인지 알 수 있도록 x축에 레이블을 추가합니다:

```r
ggplot(data=birds, aes(x=Name, y=MaxWingspan,group=1)) +
  geom_line() +
  theme(axis.text.x = element_text(angle = 45, hjust=1))+
  xlab("Birds") +
  ylab("Wingspan (CM)") +
  ggtitle("Max Wingspan in Centimeters")
```

각도를 `theme` 에서 지정하고 x축과 y축 레이블을 `xlab()` 및 `ylab()` 에서 각각 지정합니다. `ggtitle()` 는 그래프에 이름을 붙이고/은 그래프를 그립니다.

![개선된 최대 날개폭 선 그래프](../../../../../translated_images/ko/MaxWingspan-lineplot-improved.04b73b4d5a59552a.webp)

레이블을 45도로 회전해도 너무 많아 읽기 어렵습니다. 다른 방법을 시도해 봅시다. 이상치에만 레이블을 붙이고 그래프 안에 표시합니다. 레이블을 넣을 공간을 더 확보하려면 산점도를 사용할 수 있습니다:

```r
ggplot(data=birds, aes(x=Name, y=MaxWingspan,group=1)) +
  geom_point() +
  geom_text(aes(label=ifelse(MaxWingspan>500,as.character(Name),'')),hjust=0,vjust=0) + 
  theme(axis.title.x=element_blank(), axis.text.x=element_blank(), axis.ticks.x=element_blank()) +
  ylab("Wingspan (CM)") +
  ggtitle("Max Wingspan in Centimeters")
```

여기서는 무슨 일이 일어나고 있나요? `geom_point()` 함수를 사용해 산점도를 그렸습니다. 여기에 `MaxWingspan > 500` 이 있는 새의 레이블을 추가하고, 그래프를 덜 복잡하게 보이도록 x축 레이블도 숨겼습니다. 

무엇을 발견했나요?

![최대 날개폭 산점도](../../../../../translated_images/ko/MaxWingspan-scatterplot.60dc9e0e19d32700.webp)

## 데이터 필터링하기

흰머리수리와 프레리매의 기록된 날개폭은 유난히 큽니다. <strong>이상치</strong> 란 대부분의 값에서 멀리 떨어진 값입니다. 단위가 서로 맞지 않거나 기록 오류일 수도 있고, 실제 관측값일 수도 있습니다. 차트만으로는 어느 쪽인지 알 수 없습니다. 나머지 값을 비교할 수 있도록 날개폭이 500cm 미만인 별도의 데이터프레임을 만듭니다:

```r
birds_filtered <- subset(birds, MaxWingspan < 500)

ggplot(data=birds_filtered, aes(x=Name, y=MaxWingspan,group=1)) +
  geom_point() +
  ylab("Wingspan (CM)") +
  xlab("Birds") +
  ggtitle("Max Wingspan in Centimeters") + 
  geom_text(aes(label=ifelse(MaxWingspan>500,as.character(Name),'')),hjust=0,vjust=0) +
  theme(axis.text.x=element_blank(), axis.ticks.x=element_blank())
```

이 날개폭 예시를 위해 별도의 데이터프레임 `birds_filtered` 을 만들었습니다. 개수와 다른 측정값에는 원래 `birds` 데이터를 그대로 사용하세요. 의심스러운 날개폭이 있다고 해서 해당 새의 범주나 체중까지 무효가 되는 것은 아닙니다. 관측값을 수정하거나 제거하기 전에 출처를 확인해 단위를 조사하세요.

![개선된 최대 날개폭 산점도](../../../../../translated_images/ko/MaxWingspan-scatterplot-improved.7d0af81658c65f3e.webp)

나머지 날개폭을 더 쉽게 비교할 수 있게 되었으니, 다른 질문을 살펴볼 때는 전체 데이터셋으로 돌아갑니다.

선 그래프와 산점도는 데이터 값과 분포를 보여줄 수 있지만, 이 데이터셋에 내재한 값 자체도 살펴보려 합니다. 수량에 관한 다음 질문에 답하는 시각화를 만들어 볼 수 있습니다:

> - 각 조류 범주에 속하는 등록 종은 몇 종인가요?
> - 기록된 보전 상태별로 등록 종은 몇 종인가요?
> - 각 속이나 목에 속하는 등록 종은 몇 종인가요 (생물학적 분류군)?

## 막대 그래프 살펴보기

막대 그래프는 데이터 그룹을 보여줄 때 유용합니다. 이 데이터셋에 어떤 조류 범주가 있는지 살펴보고, 개체 수가 아니라 종 수를 기준으로 가장 흔한 범주가 무엇인지 알아봅시다.
원본 데이터셋에서 종의 수를 세어 봅시다. 길이, 체중, 날개폭을 한데 합산하지 마세요. 단위가 서로 달라 의미 있는 합계를 낼 수 없습니다.

```r
library(dplyr)
birds_count <- count(birds, Category, sort = TRUE)
ggplot(birds_count, aes(Category, n)) +
  geom_col() + labs(y = "Number of species", title = "Birds of Minnesota")
```

의 [dplyr `count()` 함수는](https://dplyr.tidyverse.org/reference/count.html) 범주마다 한 행을 반환합니다. `geom_col()` 는 이 개수를 막대 높이로 사용합니다. 합계는 전체 443종입니다.

범주 이름이 가로축에서 서로 겹칩니다. 개수는 그대로 두고 읽기 쉽게 만들 수 있습니다.

범주가 많으므로 레이블을 세로축에 놓고 가로 막대를 사용합니다:

```r
birds_count<-dplyr::count(birds, Category, sort = TRUE)
birds_count$Category <- factor(birds_count$Category, levels = birds_count$Category)
ggplot(birds_count,aes(Category,n))+geom_col()+coord_flip()+ylab("Number of species")
```

`count()` 는 범주별 행 개수를 세고, `sort = TRUE` 는 개수를 큰 순서대로 정렬합니다. 요인 수준을 설정하면 차트에서 범주 순서가 유지됩니다. `coord_flip()` 는 축을 바꿔 가로 막대를 만듭니다.

![범주별 길이](../../../../../translated_images/ko/category-length.7e34c296690e85d6.webp)

오리,/거위,/물새 범주에 등록된 종이 가장 많으며, 45종입니다. 그렇다고 미네소타에 이 범주의 개별 새가 가장 많다는 뜻은 아닙니다. 이 데이터셋은 개체 수를 측정하지 않습니다. 이미지에 의존하지 않고 독자가 정확한 값을 확인할 수 있도록 차트 옆에 표로 `birds_count` 도 함께 제시하세요.

✅ 이 데이터셋에서 다른 항목도 세어 보세요. 예상 밖의 결과가 있나요?

## 데이터 비교하기

새로운 축을 만들어 그룹화된 데이터를 다양하게 비교해 볼 수 있습니다. 범주별 조류의 최대 길이를 비교해 보세요:

```r
birds_grouped <- birds %>%
  group_by(Category) %>%
  summarise(
  MaxLength = max(MaxLength, na.rm = T),
  MinLength = min(MinLength, na.rm = TRUE),
  .groups = "drop"
           ) %>%
  arrange(Category)
  
ggplot(birds_grouped,aes(Category,MaxLength))+geom_bar(stat="identity")+coord_flip()
```

원본 `birds` 데이터를 범주별로 요약해 `Category`각 범주의 최대 길이 중 최댓값과 최소 길이 중 최솟값을 센티미터 단위로 구합니다. 이 두 극단값은 서로 다른 종에서 나온 것일 수 있으며, 한 마리 새의 길이 범위를 뜻하지 않습니다.

![데이터 비교](../../../../../translated_images/ko/comparingdata.f486a450d61c7ca5.webp)

값을 예상과 비교해 보되, 결과를 받아들이기 전에 표를 확인하세요. 그럴듯해 보이는 차트라고 해서 바탕이 되는 측정값이 올바르다는 증거는 아닙니다.

데이터를 겹쳐 표시하면 막대 그래프를 더욱 흥미롭게 만들 수 있습니다. 특정 조류 범주의 최소 길이와 최대 길이를 겹쳐 표시해 봅시다:

```r
ggplot(data=birds_grouped, aes(x=Category)) +
  geom_bar(aes(y=MaxLength), stat="identity", position ="identity",  fill='blue') +
  geom_bar(aes(y=MinLength), stat="identity", position="identity", fill='orange')+
  coord_flip()
```

![겹쳐 표시된 값](../../../../../translated_images/ko/superimposed-values.5363f0705a1da416.webp)

파란색 막대는 해당 범주에서 기록된 최대 길이 중 가장 큰 값을, 주황색 막대는 최소 길이 중 가장 작은 값을 나타냅니다. 두 값을 더한 것이 아니라 겹쳐 표시한 것입니다. 독자가 두 막대의 의미를 추측할 필요가 없도록 표에도 이 값을 제시하고 색상의 의미를 설명하세요.

## 🚀 도전 과제

이 조류 데이터셋에는 특정 생태계의 다양한 조류에 관한 정보가 풍부하게 담겨 있습니다. 인터넷에서 다른 조류 관련 데이터셋도 찾아보세요. 이 새들에 관한 차트와 그래프를 만들어 보며 미처 몰랐던 사실을 알아보세요.

## [강의 후 퀴즈](https://ff-quizzes.netlify.app/en/ds/quiz/17)

## 복습 및 자기 학습

수량을 시각화하는 데 `ggplot2` 을 사용했습니다. 선택 연습으로 [Lattice](https://stat.ethz.ch/R-manual/R-devel/library/lattice/html/Lattice.html) 또는 [Plotly](https://github.com/plotly/plotly.R#readme)와 같은 다른 시각화 라이브러리를 살펴보고, 같은 데이터를 어떻게 표현하는지 비교해 보세요.

## 과제

[선 그래프, 산점도, 막대 그래프](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->