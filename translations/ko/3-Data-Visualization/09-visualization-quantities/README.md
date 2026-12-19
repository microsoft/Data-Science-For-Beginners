# 수량 시각화하기

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/ko/09-Visualizing-Quantities.5c846edd805a5238.webp)|
|:---:|
| 수량 시각화하기 - _스케치노트: [@nitya](https://twitter.com/nitya)_ |

이 단원에서는 Python을 사용해 측정값을 비교하고 미네소타 조류 종 데이터셋의 범주별 개수를 세어 봅니다. 443개 행은 각각 개별 새나 개체군 조사 결과가 아니라 하나의 종을 나타냅니다. 또한 준비된 데이터셋에 오류가 없다고 가정하지 말고, 의심스러운 측정값도 살펴봅니다.

## [강의 전 퀴즈](https://ff-quizzes.netlify.app/en/ds/quiz/16)

## Matplotlib으로 날개폭 살펴보기

다양한 종류의 단순한 그래프와 정교한 그래프를 만들 수 있는 훌륭한 라이브러리로는 [Matplotlib](https://matplotlib.org/stable/index.html)이 있습니다. 일반적으로 이 라이브러리로 데이터를 그래프로 나타내려면 대상 데이터프레임의 부분을 지정하고, 필요한 데이터 변환을 수행한 다음, x축과 y축 값을 지정하고, 표시할 그래프 종류를 정한 뒤 그래프를 표시합니다. Matplotlib은 다양한 시각화 방법을 제공하지만, 이 단원에서는 수량을 시각화하는 데 가장 적합한 선 그래프, 산점도, 막대 그래프에 중점을 두겠습니다.

> ✅ 데이터의 구조와 전달하려는 이야기에 가장 적합한 차트를 사용하세요. 
>
> - 시간에 따른 추세 분석: 선 그래프
> - 범주별 값 비교: 막대 그래프 또는 세로 막대 그래프
> - 부분과 전체의 관계 표시: 원 그래프
> - 수치 분포 표시: 히스토그램 또는 상자 그림
> - 두 측정값 간의 관계 표시: 산점도

데이터셋에서 특정 항목이 얼마나 포함되어 있는지 알아내야 한다면, 우선 해당 항목의 값을 살펴보는 것이 중요합니다. 

✅ Matplotlib에 관한 아주 유용한 '치트 시트'를 [여기](https://matplotlib.org/cheatsheets/cheatsheets.pdf).

## 새의 날개폭 값에 대한 선 그래프 만들기

이 단원 폴더의 루트에 있는 `notebook.ipynb` 파일을 열고 셀을 추가하세요.

> 참고: 데이터는 저장소 루트의 `/data` 폴더에 있습니다.

```python
import pandas as pd
import matplotlib.pyplot as plt
birds = pd.read_csv('../../data/birds.csv')
birds.head()
```

이 데이터에는 텍스트와 숫자가 함께 들어 있습니다:


|      | 이름                         | 학명         | 범주              | 목        | 과   | 속       | 보전 상태 | 최소 길이 | 최대 길이 | 최소 체중 | 최대 체중 | 최소 날개폭 | 최대 날개폭 |
| ---: | :--------------------------- | :--------------------- | :-------------------- | :----------- | :------- | :---------- | :----------------- | --------: | --------: | ----------: | ----------: | ----------: | ----------: |
|    0 | 검은배휘파람오리 | Dendrocygna autumnalis | 오리/기러기/물새 | 기러기목 | 오리과 | Dendrocygna | LC                 |        47 |        56 |         652 |        1020 |          76 |          94 |
|    1 | 황갈색휘파람오리       | Dendrocygna bicolor    | 오리/기러기/물새 | 기러기목 | 오리과 | Dendrocygna | LC                 |        45 |        53 |         712 |        1050 |          85 |          93 |
|    2 | 흰기러기                   | Anser caerulescens     | 오리/기러기/물새 | 기러기목 | 오리과 | Anser       | LC                 |        64 |        79 |        2050 |        4050 |         135 |         165 |
|    3 | 로스기러기                 | Anser rossii           | 오리/기러기/물새 | 기러기목 | 오리과 | Anser       | LC                 |      57.3 |        64 |        1066 |        1567 |         113 |         116 |
|    4 | 큰흰이마기러기  | Anser albifrons        | 오리/기러기/물새 | 기러기목 | 오리과 | Anser       | LC                 |        64 |        81 |        1930 |        3310 |         130 |         165 |

최대 날개폭 값을 그래프로 나타내 봅시다. 첫 번째 선은 시간순이 아니라 데이터셋의 행 순서대로 점들을 연결합니다. 따라서 연결된 선분은 그래프 작성 방법을 보여 주기 위한 것이며 추세의 증거가 아닙니다. 길이와 날개폭의 단위는 센티미터 (cm)로, 체중의 단위는 그램 (g)으로 간주하며, 아래에서 의심스러운 값을 조사합니다.

```python
wingspan = birds['MaxWingspan'] 
wingspan.plot()
```

![최대 날개폭](../../../../translated_images/ko/max-wingspan-02.e79fd847b2640b89.webp)

무엇이 가장 먼저 눈에 띄나요? 이상치가 하나 이상 있는 것 같습니다. 날개폭이 상당히 크네요! 날개폭 2300센티미터는 23미터입니다. 미네소타에 익룡이 돌아다니고 있는 걸까요? 조사해 봅시다.

Excel에서 측정값을 정렬해 이런 특이한 값을 찾을 수도 있습니다. 여기서는 그래프에서 직접 계속 조사하되, 출처와 단위를 확인하지 않고 값을 수정하지 마세요.

어떤 새인지 알 수 있도록 x축에 레이블을 추가하세요:

```python
plt.title('Max Wingspan in Centimeters')
plt.ylabel('Wingspan (CM)')
plt.xlabel('Birds')
plt.xticks(rotation=45)
x = birds['Name'] 
y = birds['MaxWingspan']

plt.plot(x, y)

plt.show()
```

![레이블이 있는 날개폭](../../../../translated_images/ko/max-wingspan-labels-02.aa90e826ca49a9d1.webp)

레이블을 45도 회전해도 읽기에는 너무 많습니다. 다른 방법을 시도해 봅시다. 이상치에만 레이블을 붙이고 차트 안에 표시하세요. 산점도를 사용하면 레이블을 표시할 공간을 더 확보할 수 있습니다:

```python
plt.title('Max Wingspan in Centimeters')
plt.ylabel('Wingspan (CM)')
plt.tick_params(axis='both',which='both',labelbottom=False,bottom=False)

for i in range(len(birds)):
    x = birds['Name'][i]
    y = birds['MaxWingspan'][i]
    plt.plot(x, y, 'bo')
    if birds['MaxWingspan'][i] > 500:
        plt.text(x, y * (1 - 0.05), birds['Name'][i], fontsize=12)
    
plt.show()
```

여기서는 무슨 일이 일어나고 있을까요? `tick_params` 를 사용해 아래쪽 레이블을 숨긴 다음 조류 데이터셋을 반복 처리했습니다. 작은 파란색 원형 점으로 차트를 그릴 때 `bo`를 사용하고, 최대 날개폭이 500을 넘는 새가 있는지 확인했습니다. 그런 새가 있으면 점 옆에 레이블을 표시하고 y축 방향으로 레이블을 약간 이동했습니다. (`y * (1 - 0.05)`) 그리고 새 이름을 레이블로 사용했습니다.

무엇을 알아냈나요?

![이상치](../../../../translated_images/ko/labeled-wingspan-02.6110e2d2401cd523.webp)

## 데이터 필터링하기

흰머리수리와 대초원매의 기록된 날개폭이 비정상적으로 큽니다. <strong>이상치</strong> 란 대부분의 다른 값과 크게 동떨어진 값입니다. 단위 불일치, 기록 오류 또는 실제 관측을 반영할 수 있습니다. 차트만으로는 어느 경우인지 알 수 없습니다. 비교를 위해 이 두 종을 일시적으로 제외한 그래프를 그려 보세요:

```python
plt.title('Max Wingspan in Centimeters')
plt.ylabel('Wingspan (CM)')
plt.xlabel('Birds')
plt.tick_params(axis='both',which='both',labelbottom=False,bottom=False)
for i in range(len(birds)):
    x = birds['Name'][i]
    y = birds['MaxWingspan'][i]
    if birds['Name'][i] not in ['Bald eagle', 'Prairie falcon']:
        plt.plot(x, y, 'bo')
plt.show()
```

이 그래프에서는 의심스러운 날개폭 두 개를 일시적으로 제외했지만, `birds`은 변경하지 않았습니다. 측정값을 수정하기 전에 출처를 확인해 단위를 검증하세요. 이 날개폭에 의존하지 않는 개체 수와 길이를 계산할 때는 모든 새를 포함하세요.

![날개폭 산점도](../../../../translated_images/ko/scatterplot-wingspan-02.1c33790094ce36a7.webp)

나머지 날개폭을 더 쉽게 비교할 수 있게 되었으니, 다른 질문을 살펴볼 때는 전체 데이터셋으로 돌아가세요.

선 그래프와 산점도로 데이터 값과 분포를 표시할 수 있지만, 이 데이터셋에 내재된 값을 살펴보려 합니다. 다음과 같은 수량 관련 질문에 답하기 위한 시각화를 만들 수 있습니다:

> - 각 조류 범주에 속하는 등록 종은 몇 종인가요?
> - 기록된 보전 상태별로 등록 종은 몇 종인가요?
> - 각 속 또는 목에 속하는 등록 종은 몇 종인가요 (생물 분류 그룹)?

## 막대 그래프 살펴보기

막대 그래프는 데이터 그룹을 보여줄 때 유용합니다. 이 데이터셋에 있는 조류 범주를 살펴보고 종 수 기준으로 어느 범주가 가장 흔한지 알아봅시다.

노트북 파일에서 기본 막대 그래프를 만드세요.

✅ 범주별 개수를 셀 때는 443개 종 기록을 모두 사용하세요. 날개폭이 의심스럽다고 해서 해당 종의 범주까지 무효가 되는 것은 아닙니다.

단위가 하나로 명확한 수량을 선택하세요. 의미 있게 더할 수 없는 길이와 체중을 쌓아 올리는 대신 범주별 종 수를 세세요:

```python
category_count = birds['Category'].value_counts()
category_count.plot.bar(title='Birds of Minnesota', ylabel='Number of species')

```

범주 이름이 많아 가로축이 복잡합니다. 개수를 바꾸지 않고 레이블을 더 쉽게 읽을 수 있도록 막대를 가로로 배치하세요.

✅ Pandas로 데이터를 관리한 다음 Matplotlib으로 차트를 만든다는 점에 주목하세요.

범주가 많으므로 레이블을 세로축에 배치하고 가로 막대를 사용하세요:

```python
category_count = birds['Category'].value_counts()
plt.rcParams['figure.figsize'] = [6, 12]
category_count.plot.barh(xlabel='Number of species', ylabel='Category')
```

![범주 및 길이](../../../../translated_images/ko/category-counts-02.0b9a0a4de42275ae.webp)

오리/기러기/물새 범주에는 등록된 종이 45종으로 가장 많습니다. 그렇다고 미네소타에 사는 개별 새의 수가 가장 많다는 뜻은 아닙니다. 이 데이터셋은 개체 수를 측정하지 않습니다. 독자가 이미지에만 의존하지 않고 정확한 값을 확인할 수 있도록 범주별 개수를 차트와 함께 표로 제시하세요.

✅ 이 데이터셋에서 다른 항목도 세어 보세요. 놀라운 점이 있나요?

## 데이터 비교하기

새 축을 만들어 그룹화된 데이터를 다양하게 비교해 볼 수 있습니다. 범주별로 새의 MaxLength를 비교해 보세요:

```python
lengths = birds.groupby('Category').agg(MinLength=('MinLength', 'min'),
                                       MaxLength=('MaxLength', 'max'))
plt.barh(y=lengths.index, width=lengths['MaxLength'])
plt.xlabel('Maximum length (cm)')
plt.rcParams['figure.figsize'] = [6, 12]
plt.show()
```

![데이터 비교](../../../../translated_images/ko/category-length-02.7304bf519375c980.webp)

예상과 비교해 보되, 결과를 받아들이기 전에 표를 확인하세요. 그럴듯해 보이는 차트가 기초 측정값의 정확성을 증명하는 것은 아닙니다.

데이터를 겹쳐 표시하면 막대 그래프를 더 흥미롭게 시각화할 수 있습니다. 특정 조류 범주에서 최소 길이와 최대 길이를 겹쳐 표시해 봅시다:

```python
minLength = lengths['MinLength']
maxLength = lengths['MaxLength']
category = lengths.index

plt.barh(category, maxLength, label='Longest maximum')
plt.barh(category, minLength, label='Shortest minimum')
plt.xlabel('Length (cm)')
plt.legend()

plt.show()
```

각 범주에는 최댓값 기준으로 가장 긴 길이를 나타내는 막대 하나와 최솟값 기준으로 가장 짧은 길이를 나타내는 막대 하나가 있습니다. 이 최댓값과 최솟값은 서로 다른 종에서 나온 값일 수 있으므로, 그 차이는 개별 새의 성장 범위가 아닙니다. 이전 버전은 과거 이미지를 참조하고, 현재 코드에서는 명시적인 집계 방식과 범례를 사용하세요.

![겹쳐 표시한 값](../../../../translated_images/ko/superimposed-02.f03058536baeb2ed.webp)

## 🚀 도전 과제

이 조류 데이터셋에는 특정 생태계의 여러 조류 유형에 관한 풍부한 정보가 담겨 있습니다. 인터넷에서 다른 조류 관련 데이터셋을 찾아보세요. 이 새들의 차트와 그래프를 만들어, 미처 몰랐던 사실을 발견해 보세요.

## [강의 후 퀴즈](https://ff-quizzes.netlify.app/en/ds/quiz/17)

## 복습 및 자기 학습

첫 번째 단원에서는 Matplotlib으로 수량을 시각화하는 방법을 소개했습니다. 시각화를 위해 데이터셋을 다루는 다른 방법도 조사해 보세요. [Plotly](https://github.com/plotly/plotly.py) 는 이 단원에서 다루지 않으므로 어떤 기능을 제공하는지 살펴보세요.

## 과제

[선 그래프, 산점도, 막대 그래프](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->