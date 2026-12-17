# 분포 시각화

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/ko/10-Visualizing-Distributions.8097fd8abd7221a1.webp)|
|:---:|
| 분포 시각화 - _스케치노트: [@nitya](https://twitter.com/nitya)_ |

이전 강의에서는 의심스러운 날개폭 값을 조사하고 새의 범주를 길이별로 비교했습니다. 이번에는 나열된 종들의 측정값이 어떻게 분포하는지 살펴보겠습니다. 의심스러운 값은 조사해 볼 만하지만, 이상치가 반드시 오류인 것은 아닙니다.

## [강의 전 퀴즈](https://ff-quizzes.netlify.app/en/ds/quiz/18)

## 새 데이터셋 살펴보기

데이터를 자세히 살펴보는 또 다른 방법은 분포, 즉 데이터가 축을 따라 어떻게 배열되어 있는지 살펴보는 것입니다. 예를 들어 이 데이터셋에서 미네소타 새들의 최대 날개폭이나 최대 체중이 전반적으로 어떻게 분포하는지 알고 싶을 수 있습니다. 

이 데이터셋의 데이터 분포에서 몇 가지 사실을 알아봅시다. 이 강의 폴더의 루트에 있는 _notebook.ipynb_ 파일에서 Pandas, Matplotlib, 데이터가져오기를 불러옵니다:

```python
import pandas as pd
import matplotlib.pyplot as plt
birds = pd.read_csv('../../data/birds.csv')
birds.head()
```

|      | 이름                         | 학명         | 범주              | 목        | 과   | 속       | 보전 상태 | 최소 길이 | 최대 길이 | 최소 체중 | 최대 체중 | 최소 날개폭 | 최대 날개폭 |
| ---: | :--------------------------- | :--------------------- | :-------------------- | :----------- | :------- | :---------- | :----------------- | --------: | --------: | ----------: | ----------: | ----------: | ----------: |
|    0 | 검은배흰뺨오리 | Dendrocygna autumnalis | 오리/거위/물새 | Anseriformes | Anatidae | Dendrocygna | 관심대상종                 |        47 |        56 |         652 |        1020 |          76 |          94 |
|    1 | 황갈색흰뺨오리       | Dendrocygna bicolor    | 오리/거위/물새 | Anseriformes | Anatidae | Dendrocygna | 관심대상종                 |        45 |        53 |         712 |        1050 |          85 |          93 |
|    2 | 흰기러기                   | Anser caerulescens     | 오리/거위/물새 | Anseriformes | Anatidae | Anser       | 관심대상종                 |        64 |        79 |        2050 |        4050 |         135 |         165 |
|    3 | 로스기러기                 | Anser rossii           | 오리/거위/물새 | Anseriformes | Anatidae | Anser       | 관심대상종                 |      57.3 |        64 |        1066 |        1567 |         113 |         116 |
|    4 | 큰흰이마기러기  | Anser albifrons        | 오리/거위/물새 | Anseriformes | Anatidae | Anser       | 관심대상종                 |        64 |        81 |        1930 |        3310 |         130 |         165 |


일반적으로 이전 강의에서 했던 것처럼 산점도를 사용하면 데이터 분포를 빠르게 살펴볼 수 있습니다:

```python
birds.plot(kind='scatter',x='MaxLength',y='Order',figsize=(12,8))

plt.title('Max Length per Order')
plt.ylabel('Order')
plt.xlabel('Max Length')

plt.show()
```

![목별 최대 길이](../../../../translated_images/ko/scatter-wb.9d98b0ed7f0388af.webp)

각 점은 생물학적 목별로 분류한 한 종의 최대 길이(센티미터)를 나타냅니다. 측정값의 각 범위에 몇 종이 속하는지 확인하려면 히스토그램을 사용하세요.

## 히스토그램 사용하기

히스토그램은 <strong>히스토그램</strong> 숫자 값을 <strong>구간</strong>, 이라는 간격으로 나눈 다음 `kind='hist'` 각 구간에 포함되는 관측값의 개수를 셉니다. 범주 이름을 사용하는 막대 차트와 달리, 가로축은 숫자 척도를 따릅니다. 여기서는 최대 체중의 히스토그램을 그립니다. 각 행은 새 개체가 아니라 한 종을 셉니다.

```python
birds['MaxBodyMass'].plot(kind='hist', bins=10, figsize=(12,12),
                          xlabel='Maximum body mass (g)', ylabel='Number of species')
plt.show()
```

![전체 데이터셋의 분포](../../../../translated_images/ko/dist1-wb.0d0cac82e2974fbb.webp)

나열된 종 대부분의 최대 체중은 2,000g 미만입니다. 더 세밀하게 보려면 구간을 10개 대신 30개로 설정해 보세요. 구간 설정은 시각화를 바꾸지만, 바탕이 되는 관측값은 바꾸지 않습니다:

```python
birds['MaxBodyMass'].plot(kind='hist', bins=30, figsize=(12,12),
                          xlabel='Maximum body mass (g)', ylabel='Number of species')
plt.show()
```

![더 큰 구간 매개변수를 사용한 전체 데이터셋의 분포](../../../../translated_images/ko/dist2-wb.2c0a7a3499b2fbf5.webp)

전체 분포는 **오른쪽으로 치우쳐 있습니다**: 대부분의 관측값이 낮은 쪽에 몰려 있고, 더 높은 체중 쪽으로 긴 꼬리가 이어집니다. 작은 종을 살펴보려면 일부 데이터를 선택할 수 있습니다. 단, 필터를 명확히 설명하세요. 새 차트는 더 이상 모든 종을 나타내지 않기 때문입니다.

최대 체중이 1g보다 크고 60g보다 작은 종을 선택하고 구간을 40개로 설정하세요:

```python
filteredBirds = birds[(birds['MaxBodyMass'] > 1) & (birds['MaxBodyMass'] < 60)]      
filteredBirds['MaxBodyMass'].plot(kind='hist', bins=40, figsize=(12,12),
                                  xlabel='Maximum body mass (g)', ylabel='Number of species')
plt.show()     
```

![필터링된 히스토그램](../../../../translated_images/ko/dist3-wb.64b88db7f9780200.webp)

✅ 전체 분포로 돌아가려면 `birds['MaxBodyMass']` 대신 `filteredBirds['MaxBodyMass']`을 그리세요. 열을 선택하는 것과 행을 필터링하는 것은 서로 다른 작업입니다.

히스토그램에 멋진 색상과 레이블을 추가해 볼 수도 있습니다:

2D <strong>히스토그램은</strong> 두 숫자 축을 직사각형 구간으로 나눕니다. 각 직사각형의 색은 해당 범위 조합에 속하는 관측값의 개수를 나타냅니다. 최대 체중(그램)과 최대 길이(센티미터)를 비교해 보세요:

```python
x = filteredBirds['MaxBodyMass']
y = filteredBirds['MaxLength']

fig, ax = plt.subplots(tight_layout=True)
hist = ax.hist2d(x, y)
ax.set(xlabel='Maximum body mass (g)', ylabel='Maximum length (cm)')
fig.colorbar(hist[3], ax=ax, label='Number of species')
```

색상 막대는 상관관계의 강도가 아니라 종의 개수를 나타냅니다. 관측값이 어디에 모이는지 살펴본 다음, 구간 설정을 바꿔도 겉으로 보이는 관계가 유지되는지 확인하세요.

![2D 차트](../../../../translated_images/ko/2D-wb.ae22fdd33936507a.webp)

히스토그램은 숫자형 데이터에 기본적으로 잘 맞습니다. 텍스트 데이터에 따른 분포를 확인해야 한다면 어떻게 할까요? 

## 텍스트 데이터를 사용해 데이터셋의 분포 살펴보기 

이 데이터셋에는 새의 범주와 속, 종, 과는 물론 보전 상태에 관한 유용한 정보도 들어 있습니다. 이 보전 정보를 자세히 살펴봅시다. 보전 상태에 따라 새들이 어떻게 분포하는지 알아볼까요?

> ✅ 데이터셋에서는 보전 상태를 설명할 때 여러 약어를 사용합니다. 이 약어는 종의 상태를 기록하는 기관인 [IUCN 적색 목록 범주](https://www.iucnredlist.org/)에서 가져왔습니다.
> 
> - CR: 위급
> - EN: 위기
> - EX: 절멸
> - LC: 관심대상종
> - NT: 준위협
> - VU: 취약

보전 상태별로 최소 날개폭의 숫자 값을 그룹화하세요. 개수를 비교할 수 있도록 모든 그룹에 동일한 구간 경계를 사용합니다. 여기서는 개수를 <strong>누적해</strong> 표시합니다. 따라서 전체 높이는 해당 구간에 속하는 모든 종의 개수입니다. 반면 **겹쳐 그리기는**, 투명한 막대를 서로 겹쳐 그리되 높이를 합산하지 않습니다. y축은 개수이며 날개폭이나 체중이 아닙니다.

```python
import numpy as np
statuses = {'EX': 'Extinct', 'CR': 'Critically Endangered', 'EN': 'Endangered',
            'NT': 'Near Threatened', 'VU': 'Vulnerable', 'LC': 'Least Concern'}
wingspans = [filteredBirds.loc[filteredBirds.ConservationStatus == code, 'MinWingspan'].dropna()
             for code in statuses]
bins = np.linspace(filteredBirds.MinWingspan.min(), filteredBirds.MinWingspan.max(), 21)
fig, ax = plt.subplots()
counts, edges, patches = ax.hist(wingspans, bins=bins, stacked=True, label=list(statuses.values()))
ax.set(title='Conservation status', xlabel='Minimum wingspan (cm)', ylabel='Number of species')
ax.legend()
plt.show()
```

![날개폭과 보전 상태를 함께 나타낸 차트](../../../../translated_images/ko/histogram-conservation-wb.3c40450eb072c14d.webp)

필터링된 표본에는 LC 종 179종, NT 종 10종, VU 종 3종, EN 종 1종이 있으며, EX와 CR 관측값은 없습니다. 따라서 원시 개수는 대부분 LC 그룹을 반영할 뿐, 날개폭이 보전 상태를 예측한다는 증거가 아닙니다. 결론을 내리기 전에 비율이나 다른 필터를 비교해 보세요. 위의 과거 삽화는 모든 그룹에 동일한 구간을 사용하고 누적한 버전이 나오기 전에 제작되었습니다. 현재 차트에는 코드에 지정된 레이블과 개수가 표시되어야 합니다.

## 밀도 도표

커널 **밀도 추정값은 (KDE)** 숫자형 분포를 부드럽게 추정해 나타냅니다. 세로축은 개수가 아니라 확률 밀도입니다. 정규화된 곡선 아래의 면적은 1입니다. 이는 새의 개체군 밀도와는 관련이 없습니다. 개체군 밀도를 구하려면 단위 면적당 새 개체 수가 필요합니다.

밀도 도표를 사용하려면 새로운 시각화 라이브러리인 [Seaborn](https://seaborn.pydata.org/generated/seaborn.kdeplot.html). 

을 익혀 보세요. Seaborn을 불러온 다음 기본 밀도 도표를 그려 봅니다:

```python
import seaborn as sns
import matplotlib.pyplot as plt
sns.kdeplot(filteredBirds['MinWingspan'])
plt.show()
```

![밀도 도표](../../../../translated_images/ko/density1.8801043bd4af2567.webp)

이 곡선은 히스토그램과 동일한 최소 날개폭 값을 요약하지만, 곡선의 높이는 막대의 개수와 직접 비교할 수 없습니다. [Seaborn 문서](https://seaborn.pydata.org/generated/seaborn.kdeplot.html) 에 설명된 것처럼 평활화는 구조를 가리거나 유효한 범위를 넘어설 수 있습니다. 특이한 관측값은 데이터를 조사할 이유이지, 자동으로 제거해야 한다는 뜻은 아닙니다.

이제 최대 체중의 분포를 추정해 봅시다. 기존 히스토그램의 높이를 평활화하는 것이 아니라 원래 관측값에서 밀도를 추정합니다:

```python
sns.kdeplot(filteredBirds['MaxBodyMass'])
plt.show()
```

![평활화된 체중 곡선](../../../../translated_images/ko/density2.8e7647257060ff54.webp)

대역폭 **은 평활화 정도를 조절합니다. 더 작은** 값은 국소적인 변동을 더 많이 드러내고, 더 큰 값은 더 많이 평활화합니다. 어느 설정도 자동으로 더 정확한 것은 아닙니다: `bw_adjust` 체중 곡선의 평활화 정도가 더 낮은 차트

```python
sns.kdeplot(filteredBirds['MaxBodyMass'], bw_adjust=.2)
plt.show()
```

![✅ 이 유형의 차트에서 사용할 수 있는 매개변수에 관해 읽고 실험해 보세요](../../../../translated_images/ko/density3.84ae27da82f31e6b.webp)

생물학적 목별로 체중 분포를 비교합니다.!

를 사용하면 각 그룹의 곡선 아래 면적이 1이 되므로 그룹 크기가 아니라 분포의 형태를 비교하게 됩니다. 각 곡선을 뒷받침하는 데이터의 양을 보여 주려면 차트 옆에 개수 표를 두세요: `common_norm=False`목별 체중

```python
sns.kdeplot(
   data=filteredBirds.groupby('Order').filter(
       lambda group: len(group) >= 5 and group.MaxBodyMass.nunique() > 1),
   x="MaxBodyMass", hue="Order",
   fill=True, common_norm=False, palette="crest",
   alpha=.5, linewidth=0,
)
```

![두 변수도 비교할 수 있습니다. 커널 밀도 추정](../../../../translated_images/ko/density4.e9d6c033f15c500f.webp)

KDE (에는 변동이 있는 관측값이 충분히 필요합니다. 모든 종은 점으로 표시하되, 관측값이 5개 이상이고 공분산 행렬이 특이하지 않은 그룹만 밀도를 추정합니다) 두 방향 모두에서의 변동 (을 확인하세요. 이는 학습을 위한 안전장치일 뿐, 통계적 신뢰성을 보장하지 않습니다.)여러 밀도를 겹쳐 표시

```python
pairs = filteredBirds.dropna(subset=['MinLength', 'MaxLength'])
kde_birds = pairs.groupby('ConservationStatus').filter(
    lambda group: len(group) >= 5 and
    np.linalg.matrix_rank(group[['MinLength', 'MaxLength']].cov()) == 2)
fig, ax = plt.subplots()
sns.scatterplot(data=pairs, x='MinLength', y='MaxLength', hue='ConservationStatus', ax=ax)
sns.kdeplot(data=kde_birds, x='MinLength', y='MaxLength', hue='ConservationStatus',
            common_norm=False, legend=False, ax=ax)
ax.set(xlabel='Minimum length (cm)', ylabel='Maximum length (cm)')
plt.show()
```

![취약종 3개와 위기종 1개는 신뢰할 수 없는 밀도 등고선이 아니라 점으로 계속 표시됩니다. 겉으로 보이는 그룹을 해석하기 전에 더 큰 표본으로 뒷받침할 수 있는지 조사하세요.](../../../../translated_images/ko/multi.56548caa9eae8d0f.webp)

🚀 도전 과제

## 다른 분야에서 히스토그램을 사용한 사례를 찾아보세요. 어떤 측정값을 표시하며, 각 구간은 무엇을 세고, 구간 너비는 해석에 어떤 영향을 미치나요? 더 복잡한 차트가 반드시 더 유용한 것은 아닙니다.

강의 후 퀴즈

## [복습 및 자기 학습](https://ff-quizzes.netlify.app/en/ds/quiz/19)

## 이번 강의에서는 Matplotlib을 사용하고 Seaborn으로 더 정교한 차트를 만드는 방법을 시작했습니다. Seaborn의

에 대해 조사해 보세요. 이는 “하나 이상의 차원에서 연속적인 확률 밀도 곡선”입니다. 작동 방식을 이해하려면 `kdeplot` 문서 [를 살펴보세요.](https://seaborn.pydata.org/generated/seaborn.kdeplot.html) 과제

## 실력 적용하기

[실력을 적용하세요](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->