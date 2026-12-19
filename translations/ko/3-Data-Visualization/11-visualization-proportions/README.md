# 비율 시각화

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/ko/11-Visualizing-Proportions.3e82f24af94d206e.webp)|
|:---:|
|비율 시각화 - _스케치 노트 작성: [@nitya](https://twitter.com/nitya)_ |

이 단원에서는 다음을 시각화합니다: <strong>비율</strong>: 범주별 개수를 전체 관측값 수로 나눈 값입니다. Agaricus/Lepiota 버섯 데이터 세트에는 23개 열과 8,124개의 가상 표본이 있습니다. 행의 수는 서로 다른 종의 개수도, 자연에서 버섯이 얼마나 풍부한지에 대한 추정치도 아닙니다.

이 표본은 데이터 분석을 배우기 위한 것이며, 실제 버섯을 먹어도 안전한지 판단하기 위한 것이 아닙니다. 전체 중 각 부분을 나타내는 세 가지 방법을 비교해 보겠습니다:

- 파이 차트 🥧
- 도넛 차트 🍩
- 와플 차트 🧇

> 💡 이 단원의 Matplotlib 및 PyWaffle 예제를 사용해 버섯 데이터 세트를 살펴보세요. Microsoft의 [Charticulator 저장소](https://github.com/microsoft/charticulator) 는 보관 처리되었으며, 기존 튜토리얼은 필수 학습 경로도 아니고 유지 관리되는 학습 경로도 아닙니다.

## [강의 전 퀴즈](https://ff-quizzes.netlify.app/en/ds/quiz/20)

## 버섯 알아보기 🍄

버섯은 정말 흥미롭습니다. 버섯을 살펴볼 데이터 세트를 가져와 보겠습니다:

```python
import pandas as pd
import matplotlib.pyplot as plt
mushrooms = pd.read_csv('../../data/mushrooms.csv')
mushrooms.head()
```

분석하기에 유용한 데이터가 담긴 표가 출력됩니다:


| class     | cap-shape | cap-surface | cap-color | bruises | odor    | gill-attachment | gill-spacing | gill-size | gill-color | stalk-shape | stalk-root | stalk-surface-above-ring | stalk-surface-below-ring | stalk-color-above-ring | stalk-color-below-ring | veil-type | veil-color | ring-number | ring-type | spore-print-color | population | habitat |
| --------- | --------- | ----------- | --------- | ------- | ------- | --------------- | ------------ | --------- | ---------- | ----------- | ---------- | ------------------------ | ------------------------ | ---------------------- | ---------------------- | --------- | ---------- | ----------- | --------- | ----------------- | ---------- | ------- |
| Poisonous | Convex    | Smooth      | Brown     | Bruises | Pungent | Free            | Close        | Narrow    | Black      | Enlarging   | Equal      | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Black             | Scattered  | Urban   |
| Edible    | Convex    | Smooth      | Yellow    | Bruises | Almond  | Free            | Close        | Broad     | Black      | Enlarging   | Club       | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Brown             | Numerous   | Grasses |
| Edible    | Bell      | Smooth      | White     | Bruises | Anise   | Free            | Close        | Broad     | Brown      | Enlarging   | Club       | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Brown             | Numerous   | Meadows |
| Poisonous | Convex    | Scaly       | White     | Bruises | Pungent | Free            | Close        | Narrow    | Brown      | Enlarging   | Equal      | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Black             | Scattered  | Urban   |

열에는 텍스트로 표현된 범주가 들어 있습니다. 비율을 그리려면 각 범주에 속하는 행의 수를 세면 됩니다. 범주 이름에 임의의 숫자를 할당할 필요는 없습니다. 이 과정의 pandas 2.3 교육 환경에서는 이러한 텍스트 열에 `object` dtype (데이터 형식을 사용합니다.):

```python
print(mushrooms.select_dtypes(["object"]).columns)
```

출력은 다음과 같습니다:

```output
Index(['class', 'cap-shape', 'cap-surface', 'cap-color', 'bruises', 'odor',
       'gill-attachment', 'gill-spacing', 'gill-size', 'gill-color',
       'stalk-shape', 'stalk-root', 'stalk-surface-above-ring',
       'stalk-surface-below-ring', 'stalk-color-above-ring',
       'stalk-color-below-ring', 'veil-type', 'veil-color', 'ring-number',
       'ring-type', 'spore-print-color', 'population', 'habitat'],
      dtype='object')
```

최신 pandas 버전에서는 전용 string dtype으로 추론할 수도 있으므로 위 목록과 다를 수 있습니다. 다음 선택적 변환은 감지된 텍스트 열을 pandas의 `category` dtype으로 변환합니다. 개수 계산 단계는 텍스트 열과 범주형 열 모두에서 작동합니다.

```python
cols = mushrooms.select_dtypes(["object"]).columns
mushrooms[cols] = mushrooms[cols].astype('category')
```

```python
edibleclass=mushrooms.groupby('class', observed=True).count()
edibleclass
```

`edibleclass` 는 식용 여부별로 그룹화한 새 요약이며,/식용 불가 범주입니다. 원래 행은 `mushrooms` 그대로 사용할 수 있습니다. `count()` 각 열에서 결측값이 아닌 항목의 개수를 셉니다. 여기서는 이 차트에 사용된 열에 결측값이 없으므로 모든 열의 개수가 같습니다.


| 분류 | 표본 수 | 전체 8,124개 표본 중 비율 |
| --- | ---: | ---: |
| 식용 | 4,208 | 51.8% |
| 식용 불가 | 3,916 | 48.2% |

이 간단한 표는 아래에서 사용할 개수를 요약합니다. 원본의 `population` 열에는 “Scattered”와 같은 범주 레이블이 들어 있습니다. `edibleclass['population']` 에는 **결측값이 아닌 항목의 개수**, 가 들어 있으며, 실제 버섯 개체군을 측정한 값은 아닙니다.

이 표에 제시된 순서대로 분류 레이블을 만들면 파이 차트를 그릴 수 있습니다:

## 파이 차트!

하나의 **파이 차트** 는 개수에 비례하는 조각으로 원을 나눕니다. 서로 겹치지 않으면서 함께 명시된 전체를 이루는 범주를 사용하세요. 독자가 조각의 각도를 보고 값을 추정하지 않아도 되도록 차트 옆에 개수 표를 두세요.

```python
labels=edibleclass.index
plt.pie(edibleclass['population'],labels=labels,autopct='%.1f %%')
plt.title('Edible?')
plt.show()
```

자, 두 버섯 분류에 따른 데이터 비율을 보여 주는 파이 차트입니다. 특히 여기서는 레이블의 순서를 올바르게 맞추는 것이 매우 중요합니다. 레이블 배열이 만들어지는 순서를 꼭 확인하세요!

![파이 차트](../../../../translated_images/ko/pie1-wb.e201f2fcc3354131.webp)

## 도넛 차트!

조금 더 보기 좋은 파이 차트로는 가운데에 구멍이 있는 파이 차트인 도넛 차트가 있습니다. 이 방법으로 데이터를 살펴보겠습니다.

버섯이 자라는 여러 서식지를 살펴보세요:

```python
habitat=mushrooms.groupby('habitat', observed=True).count()
habitat
```

여기서는 서식지별로 데이터를 그룹화합니다. 서식지는 7개이므로 이를 도넛 차트의 레이블로 사용하세요:

```python
labels=habitat.index

plt.pie(habitat['class'], labels=labels,
        autopct='%1.1f%%', pctdistance=0.85)
  
center_circle = plt.Circle((0, 0), 0.40, fc='white')
fig = plt.gcf()

fig.gca().add_artist(center_circle)
  
plt.title('Mushroom Habitats')
  
plt.show()
```

![도넛 차트](../../../../translated_images/ko/donut-wb.be3c12a22712302b.webp)

이 코드는 파이 차트 중앙에 흰색 원을 덧그립니다. 다음 값을 변경하면 `0.40` 기초가 되는 비율이 아니라 구멍의 반지름을 조정할 수 있습니다. 범주가 7개라면 레이블이 있는 가로 막대 차트가 조각보다 비교하기 쉬운 경우가 많습니다.

도넛 차트의 레이블은 여러 방법으로 조정할 수 있습니다. 특히 레이블을 강조하면 가독성이 높아집니다. 자세한 내용은 [문서](https://matplotlib.org/stable/gallery/pie_and_polar_charts/pie_and_donut_labels.html?highlight=donut).

데이터를 그룹화한 다음 파이 차트나 도넛 차트로 표시하는 방법을 알아보았으니, 이제 다른 종류의 차트도 살펴볼 수 있습니다. 수량을 다른 방식으로 표현하는 와플 차트를 사용해 보세요.

## 와플 차트!

‘와플’ 차트는 정사각형 격자로 비율을 나타냅니다. 다음을 사용하세요: [PyWaffle](https://pywaffle.readthedocs.io/) 다음에서 제공되는 [공유 강의 환경](../../INSTALLATION.md)을 사용하고, 분석 셀 안에서 패키지를 설치하는 대신 노트북을 열기 전에 준비하세요.

그룹화할 데이터의 일부를 선택하세요:

```python
capcolor=mushrooms.groupby('cap-color', observed=True).count()
capcolor
```

레이블을 만든 다음 데이터를 그룹화하여 와플 차트를 만드세요:

```python
import numpy as np
from pywaffle import Waffle

quotas = capcolor['class'] / capcolor['class'].sum() * 1000
waffle_counts = np.floor(quotas).astype(int)
remainder = 1000 - waffle_counts.sum()
largest = (quotas - waffle_counts).sort_values(ascending=False, kind='stable').index[:remainder]
waffle_counts.loc[largest] += 1
palette = {'Brown': 'brown', 'Buff': 'tan', 'Cinnamon': 'maroon', 'Green': 'green',
           'Pink': 'pink', 'Purple': 'purple', 'Red': 'red', 'White': 'whitesmoke', 'Yellow': 'yellow'}
fig = plt.figure(
    FigureClass=Waffle, rows=20, columns=50,
    values=waffle_counts.to_dict(), labels=list(waffle_counts.index),
    figsize=(12, 6), colors=[palette[name] for name in waffle_counts.index],
    legend={'loc': 'upper left', 'bbox_to_anchor': (1.02, 1)},
    title={'label': 'Mushroom cap colors — each tile ≈ 0.1%'},
)
```

타일 1,000개는 각각 관측값의 약 0.1%를 나타냅니다. 정확한 할당량의 소수 부분을 버리고 남은 타일을 소수 부분이 가장 큰 범주에 배정하면 총 타일 수를 정확히 1,000개로 유지할 수 있습니다. 각 범주의 값은 정확한 비율과 타일 하나 미만의 차이가 납니다. 레이블과 색상은 동일한 범주 인덱스를 따르므로 서로 어긋나는 일이 없습니다. 이 가상 표본은 분석을 위한 것이며, 버섯을 먹어도 되는지 판단하는 지침이 아닙니다.

![와플 차트](../../../../translated_images/ko/waffle.5455dbae4ccf17d5.webp)

✅ PyWaffle은 함께 제공되는 Font Awesome 리소스의 아이콘도 지원합니다. 사용할 수 있는 아이콘은 설치된 버전에 따라 다릅니다. 아이콘을 사용한다면 크기를 일정하게 유지하고, 색상만으로 정보를 전달하지 말고 텍스트로 개수나 비율도 표시하세요.

전체 중 일부를 표시하는 세 가지 방법을 연습했습니다. 차트를 선택하기 전에 범주가 서로 겹치지 않고 개수의 합이 명시된 전체와 일치하는지 확인하세요. 정확한 개수를 함께 제공하고, 전체 중 부분을 보여 주는 것보다 정밀한 비교가 중요하다면 막대 차트를 사용하세요.

## 🚀 도전 과제

Matplotlib을 사용해 같은 범주별 개수를 파이 차트와 막대 차트로 비교하세요. 범주 레이블과 색상을 일관되게 유지하고, 어느 차트가 작은 차이를 더 쉽게 비교할 수 있는지 설명하세요.

## [강의 후 퀴즈](https://ff-quizzes.netlify.app/en/ds/quiz/21)

## 복습 및 자기 학습

파이 차트, 도넛 차트, 와플 차트 중 언제 무엇을 사용해야 하는지 명확하지 않을 때가 있습니다. 이 주제에 관한 다음 글을 읽어 보세요:

https://www.beautiful.ai/blog/battle-of-the-charts-pie-chart-vs-donut-chart

https://medium.com/@hypsypops/pie-chart-vs-donut-chart-showdown-in-the-ring-5d24fd86a9ce

https://www.mit.edu/~mbarker/formula1/f1help/11-ch-c6.htm

https://medium.datadriveninvestor.com/data-visualization-done-the-right-way-with-tableau-waffle-chart-fdf2a19be402

이 어려운 선택에 관한 정보를 더 찾아보세요.

## 과제

[Excel에서 직접 해 보세요](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->