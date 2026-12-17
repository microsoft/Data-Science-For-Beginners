# 관계 시각화: 모든 About Honey 🍯

|![ Sketchn그림 노트 작성 [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/ko/12-Visualizing-Relationships.4466f9bd260f03dd.webp)|
|:---:|
|관계 시각화 - _스케치 노트: [@nitya](https://twitter.com/nitya)_ |

자연을 주제로 한 예제를 이어서, [미국 농무부](https://www.nass.usda.gov/About_NASS/index.php)에서 가져온 데이터 세트를 사용해 꿀 생산량, 벌통 수, 벌통당 생산량, 가격 간의 관계를 살펴보세요. 행은 꿀 품종이 아니라 주와 연도를 나타냅니다.

이 과거 데이터 세트에는 1998~2012년 미국 44개 주에서 수집한 관측값 626개가 있으며, 각 행은 보고 주의 특정 연도를 나타냅니다/연도별 데이터 범위는 다릅니다. 가격은 파운드당 명목 USD 기준입니다 (인플레이션을 반영하지 않음); 생산량은 파운드, 수확량은 벌통당 파운드로 측정됩니다. 이 관측값으로 연관성을 파악할 수는 있지만, 꿀벌 건강 변화의 원인을 밝히거나 오늘날의 상황을 설명할 수는 없습니다.

주별 생산량과 가격의 변화 양상을 살펴보거나, 주 간 벌통당 수확량을 비교할 수 있습니다. 이 기간은 다음에 대한 보고가 있었던 시기와 겹칩니다 [군집 붕괴 장애](https://npic.orst.edu/envir/ccd.html)하지만 이 데이터 세트에는 해당 장애, 질병 또는 개별 꿀벌의 건강 상태를 직접 측정한 값이 없습니다.

## [강의 전 퀴즈](https://ff-quizzes.netlify.app/en/ds/quiz/22)

이번 강의에서는 이전에 사용해 본 Seaborn을 사용해 변수 간 관계를 시각화할 수 있습니다. 특히 Seaborn의 `relplot` 산점도와 선 그래프를 사용해 빠르게 시각화하는 함수인 '[통계적 관계](https://seaborn.pydata.org/tutorial/relational.html?highlight=relationships)'를 활용하면 데이터 과학자가 변수 간 관계를 더 잘 이해할 수 있습니다.

## 산점도

산점도를 사용해 주별 꿀 가격이 해마다 어떻게 변했는지 나타내 보세요. Seaborn은 `relplot`을 사용하면 주별 데이터를 편리하게 그룹화하고 범주형 데이터와 수치형 데이터 모두의 데이터 포인트를 표시합니다. 

먼저 데이터와 Seaborn을 가져오겠습니다.

```python
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
honey = pd.read_csv('../../data/honey.csv')
honey.head()
```

꿀 데이터에는 연도와 파운드당 가격 등 흥미로운 열이 여러 개 있습니다. 미국 주별로 그룹화해 데이터를 살펴보겠습니다.

| state | numcol | yieldpercol | totalprod | stocks   | priceperlb | prodvalue | year |
| ----- | ------ | ----------- | --------- | -------- | ---------- | --------- | ---- |
| AL    | 16000  | 71          | 1136000   | 159000   | 0.72       | 818000    | 1998 |
| AZ    | 55000  | 60          | 3300000   | 1485000  | 0.64       | 2112000   | 1998 |
| AR    | 53000  | 65          | 3445000   | 1688000  | 0.59       | 2033000   | 1998 |
| CA    | 450000 | 83          | 37350000  | 12326000 | 0.62       | 23157000  | 1998 |
| CO    | 27000  | 72          | 1944000   | 1594000  | 0.7        | 1361000   | 1998 |


기본 산점도를 만들어 꿀의 파운드당 가격과 원산지인 미국 주 간의 관계를 나타내 보세요. 모든 주가 표시되도록 `y` 축의 높이를 충분히 설정하세요.

```python
sns.relplot(x="priceperlb", y="state", data=honey, height=15, aspect=.5);
```

![산점도 1](../../../../translated_images/ko/scatter1.5e1aa5fd6706c5d1.webp)

이제 꿀 색상 팔레트를 사용해 같은 데이터를 표시하여 가격이 해마다 어떻게 변하는지 살펴보세요. 'hue' 매개변수를 추가하면 연도별 변화를 나타낼 수 있습니다.

> ✅ 연도처럼 순서가 있는 값에는 밝은색에서 어두운색으로 명확하게 이어지는 순차 팔레트를 선택하세요. 다음을 참고하세요. [Seaborn의 색상 팔레트 가이드](https://seaborn.pydata.org/tutorial/color_palettes.html). 범례와 표 형식의 대안도 제공하세요. 색상만으로는 모든 독자가 정보를 파악할 수 없습니다.

```python
sns.relplot(x="priceperlb", y="state", hue="year", palette="YlOrBr", data=honey, height=15, aspect=.5);
```

![산점도 2](../../../../translated_images/ko/scatter2.c0041a58621ca702.webp)

색상만 믿지 말고 실제 주별 값도 확인하세요. 애리조나의 명목 가격은 기간 말에 초반보다 높지만, 매년 오른 것은 아닙니다.

| state | numcol | yieldpercol | totalprod | stocks  | priceperlb | prodvalue | year |
| ----- | ------ | ----------- | --------- | ------- | ---------- | --------- | ---- |
| AZ    | 55000  | 60          | 3300000   | 1485000 | 0.64       | 2112000   | 1998 |
| AZ    | 52000  | 62          | 3224000   | 1548000 | 0.62       | 1999000   | 1999 |
| AZ    | 40000  | 59          | 2360000   | 1322000 | 0.73       | 1723000   | 2000 |
| AZ    | 43000  | 59          | 2537000   | 1142000 | 0.72       | 1827000   | 2001 |
| AZ    | 38000  | 63          | 2394000   | 1197000 | 1.08       | 2586000   | 2002 |
| AZ    | 35000  | 72          | 2520000   | 983000  | 1.34       | 3377000   | 2003 |
| AZ    | 32000  | 55          | 1760000   | 774000  | 1.11       | 1954000   | 2004 |
| AZ    | 36000  | 50          | 1800000   | 720000  | 1.04       | 1872000   | 2005 |
| AZ    | 30000  | 65          | 1950000   | 839000  | 0.91       | 1775000   | 2006 |
| AZ    | 30000  | 64          | 1920000   | 902000  | 1.26       | 2419000   | 2007 |
| AZ    | 25000  | 64          | 1600000   | 336000  | 1.26       | 2016000   | 2008 |
| AZ    | 20000  | 52          | 1040000   | 562000  | 1.45       | 1508000   | 2009 |
| AZ    | 24000  | 77          | 1848000   | 665000  | 1.52       | 2809000   | 2010 |
| AZ    | 23000  | 53          | 1219000   | 427000  | 1.55       | 1889000   | 2011 |
| AZ    | 22000  | 46          | 1012000   | 253000  | 1.79       | 1811000   | 2012 |


연도를 색상 대신 점의 크기로 인코딩할 수도 있습니다. 점이 클수록 연도가 늦은 것이지 가격이 높은 것은 아닙니다. 가로 위치는 여전히 가격을 나타냅니다. 크기 범례를 추가하면 독자가 두 인코딩을 구별하는 데 도움이 됩니다.

```python
sns.relplot(x="priceperlb", y="state", size="year", data=honey, height=15, aspect=.5);
```

점의 크기가 점차 커지는 것을 볼 수 있습니다.

![산점도 3](../../../../translated_images/ko/scatter3.3c160a3d1dcb36b3.webp)

생산량 변화가 가격 패턴을 설명하는 데 도움이 될까요? 이는 조사할 질문이지 결론이 아닙니다. 이 기록만으로는 공급, 수요, 인플레이션, 보고 방식의 변화 또는 환경적 영향을 구분할 수 없습니다. 연도별 요약을 비교하는 것부터 시작해 보세요.

## 선 그래프

질문: 꿀의 파운드당 가격이 해마다 꾸준히 오르는 것이 분명하게 보이나요? 단일 선 그래프를 만들면 가장 쉽게 확인할 수 있습니다.

```python
annual = honey.groupby('year', as_index=False).agg(
    mean_price=('priceperlb', 'mean'), totalprod=('totalprod', 'sum'),
    numcol=('numcol', 'sum'), states=('state', 'nunique'))
annual['yieldpercol'] = annual['totalprod'] / annual['numcol']
sns.relplot(x='year', y='mean_price', kind='line', data=annual,
            estimator=None, errorbar=None).set_axis_labels('Year', 'Mean state price (USD/lb)')
```

주별 평균 가격은 전체 기간에 걸쳐 대체로 상승하지만 매년 오른 것은 아닙니다. 예를 들어, 2002년에는 약 $1.37/파운드당에서 2003년에는 $1.49/파운드당으로 오른 뒤 2004년에는 $1.28/파운드당으로 떨어집니다. 보고한 주의 수도 2004년에 44개에서 41개로 바뀝니다.

![선 그래프 1](../../../../translated_images/ko/line1.f36eb465229a3b1f.webp)

✅ 그래프를 그리기 전에 명시적으로 집계합니다. `mean_price` 은 생산량으로 가중치를 적용한 전국 가격이 아니라, 보고 주 가격의 비가중 평균입니다. `totalprod` 및 `numcol` 은 보고 주 전체의 합계입니다. `yieldpercol` 은 총 생산량을 총 벌통 수로 나눈 값으로, (벌통 수를 기준으로 가중한 수확량입니다). `estimator=None, errorbar=None` 은 두 번째 집계 또는 부트스트랩 신뢰 구간을 방지합니다. 주 평균 주변의 구간은 전국 합계의 불확실성을 나타내지 않습니다. 다음을 참고하세요. [Seaborn의 관계형 데이터 튜토리얼](https://seaborn.pydata.org/tutorial/relational.html).

보고 주의 꿀 생산량은 2002년에서 2003년 사이에 증가했나요, 감소했나요? 연도별 합계를 비교해 보세요.

```python
sns.relplot(x='year', y='totalprod', kind='line', data=annual,
            estimator=None, errorbar=None).set_axis_labels('Year', 'Reporting-state production (lb)')
```

![선 그래프 2](../../../../translated_images/ko/line2.a5b3493dc01058af.webp)

생산량은 2002년 171,265,000파운드에서 2003년 181,372,000파운드로 증가했으며, 두 해 모두 보고 주는 44개였습니다. 이 기간에는 생산량과 주별 평균 가격이 모두 상승했습니다. 따라서 단순히 “생산량이 줄면 가격이 오른다”는 설명으로는 이 비교를 설명할 수 없습니다.

이 비교만으로는 가격 변화의 원인을 알 수 없습니다. 다음으로 주별 관측값을 살펴보고 연도별 합계에 가려진 패턴이 있는지 확인해 보세요.

## 패싯 그리드

패싯 <strong>그리드</strong> 는 관측값 그룹별로 별도의 패널에 같은 차트를 반복해서 표시합니다. 여기서는 각 패널이 동일한 축 변수와 척도를 사용해 한 해를 보여주므로 비교가 쉬워집니다. 연도별 패널 15개만 해도 이미 많습니다. 독자가 결과를 계속 이해할 수 있는 경우가 아니라면 주와 연도를 모두 나누지 마세요.

다음을 계속 사용해 패싯 그리드를 만드세요. `relplot` 에서 권장하듯이 [Seaborn 문서](https://seaborn.pydata.org/generated/seaborn.FacetGrid.html?highlight=facetgrid#seaborn.FacetGrid). 

```python
sns.relplot(
    data=honey, 
    x="yieldpercol", y="numcol",
    col="year", 
    col_wrap=3,
    kind="scatter"
    ).set_axis_labels('Yield per colony (lb)', 'Number of colonies')
```

각 점은 주별/연도 관측값을 나타냅니다. 축을 따라 주마다 자연스러운 순서가 없으므로 서로 다른 주를 선으로 연결하지 마세요. 행마다 패싯을 세 개씩 배치해 해마다 수확량과 벌통 수를 비교하세요.

![패싯 그리드](../../../../translated_images/ko/facet.6a34851dcd540050.webp)

벌통 수나 수확량이 유난히 높은 주를 찾아보고, 관심 있는 데이터 포인트는 표와 대조해 확인하세요. 패널이 비슷해 보여도 상황이 변하지 않았다는 증거는 아닙니다.

## 이중 선 그래프

이중 **축 선 그래프** 는 하나의 가로축을 공유하지만 각 계열에 별도의 세로축 척도를 사용합니다. Matplotlib의 [`ax.twinx()`](https://matplotlib.org/stable/api/_as_gen/matplotlib.axes.Axes.twinx.html) 를 사용하면 단위가 서로 다른 벌통 수 합계와 벌통당 수확량을 비교할 수 있습니다. 각 선을 해당하는 축의 눈금과 함께 읽으세요.

```python
fig, ax = plt.subplots(figsize=(12,6))
sns.lineplot(data=annual, x='year', y='numcol', ax=ax, estimator=None, errorbar=None,
             label='Reporting-state colonies', legend=False)
ax.set(xlabel='Year', ylabel='Total colonies', title='Honey production, 1998–2012')

ax2 = ax.twinx()
sns.lineplot(data=annual, x='year', y='yieldpercol', ax=ax2, color='r',
             estimator=None, errorbar=None, label='Colony-weighted yield', legend=False)
ax2.set_ylabel('Yield per colony (lb)')
ax.figure.legend();
```

![겹쳐 그린 그래프](../../../../translated_images/ko/dual-line.a4c28ce659603fab.webp)

이중 축은 서로 독립적으로 척도를 정하므로, 선이 교차한다고 해서 값이 같거나 인과관계가 있다는 뜻은 아닙니다. 모호함이 덜한 대안으로 세로로 정렬된 별도의 차트를 사용해 보세요. 위의 과거 이미지는 이전 버전을 보여줍니다. 현재 실행 가능한 예제에서는 보고 주별 합계, 가중 수확량, 산점도 패싯을 명시적으로 표시합니다. 1998~2012년 기간에 한해서 해석하고 다음을 확인하세요. `annual['states']` 데이터 포괄 범위의 변화 여부.

가자, 꿀벌아, 가자!!

🐝❤️

## 🚀 도전 과제

이번 강의에서는 산점도와 선 그래프 격자, 패싯 그리드를 비롯한 다른 활용법을 조금 더 배웠습니다. 다른 데이터 세트를 사용해 패싯 그리드를 만들어 보세요. 이번 강의에 앞서 사용한 데이터 세트도 괜찮습니다. 만드는 데 얼마나 걸리는지 기록하고, 이 기법을 사용할 때 그려야 할 격자의 수에 주의하세요.

## [강의 후 퀴즈](https://ff-quizzes.netlify.app/en/ds/quiz/23)

## 복습 및 자기 학습

선 그래프는 단순할 수도 있고 꽤 복잡할 수도 있습니다. 다음 문서를 읽어 보세요. [Seaborn 문서](https://seaborn.pydata.org/generated/seaborn.lineplot.html) 에서 선 그래프를 만드는 다양한 방법을 확인할 수 있습니다. 이번 강의에서 만든 선 그래프를 문서에 소개된 다른 방법으로 개선해 보세요.

## 과제

[벌집 속으로 뛰어들기](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->