# 데이터 준비ion

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/ko/08-DataPreparation.e3b185c37958e964.webp)|
|:---:|
|데이터 준비 - _스케치노트: [@nitya](https://twitter.com/nitya)_ |

## [강의 전 퀴즈](https://ff-quizzes.netlify.app/en/ds/quiz/14)



원시 데이터는 출처에 따라 분석과 모델링을 어렵게 만드는 불일치가 포함되어 있을 수 있습니다. 다시 말해, 이러한 데이터는 '더러운' 데이터로 분류될 수 있으며 정리가 필요합니다. 이 강의에서는 누락되거나 부정확하거나 불완전한 데이터로 인한 문제를 처리하기 위해 데이터를 정리하고 변환하는 기법을 다룹니다. 이 강의에서 다루는 주제에는 Python과 Pandas 라이브러리를 사용하며, [노트북에서 시연합니다](notebook.ipynb) 이 디렉터리 내에서.

루트 Python 요구 사항을 사용하고 이 강의 디렉터리에서 실행하세요. 이 노트북에서는 배열에 `TypeError` 가 포함된 상태로 합계를 계산할 때 의도적으로 `None`오류가 발생합니다. 설명을 읽은 다음 다음 셀로 진행하세요. 이 셀 하나에만 `raises-exception` 제한적 검증 태그가 지정되어 있습니다. 주석만 있는 연습 셀과 마지막 TODO는 학생이 직접 수행해야 하며, 완성된 답안이 아닙니다.

예를 들어 채워진 열을 명시적으로 할당하세요 `df['age'] = df['age'].fillna(df['age'].median())`. 다음은 사용하지 마세요 `df['age'].fillna(..., inplace=True)`: 선택한 Series를 변경해도 상위 객체에 안정적으로 반영되지 않으며, 특히 pandas Copy-on-Write에서는 그렇습니다. 정방향/및 역방향 채우기에는 `.ffill()` 와 `.bfill()`를 사용합니다. 행 순서가 의미 있는 관계를 나타낼 때만 사용하세요.

유사 중복의 경우 `.str.strip()` 양 끝의 공백만 제거하지만, `.str.replace(r'\s+', ' ', regex=True).str.strip()` 내부 공백도 하나로 줄입니다. 이름이 일치하는 항목은 검토할 후보일 뿐이며, **고유한 개인 ID가 아닙니다**. 노트북은 후보를 표시하고, 사람을 임의로 삭제하는 대신 서로 다른 ID와 구매 기록을 보존합니다.

## 학습 목표 및 선수 지식

7과를 마치면 결측값을 살펴보고, 정리 전략을 선택하고 그 이유를 설명하며, 중복 레코드와 이름이 우연히 같을 가능성을 구분할 수 있습니다. 루트 Python 환경에 필요한 라이브러리가 포함되어 있으므로 서비스 계정은 필요하지 않습니다. 원래 값을 보존하고 각 변환의 이유를 설명하여 다른 사람이 결정을 검토할 수 있도록 하세요.

## 데이터 정리의 중요성

- **사용 및 재사용의 용이성**: 데이터를 적절히 구성하고 정규화하면 검색하고 사용하며 다른 사람과 공유하기가 더 쉽습니다.

- <strong>일관성</strong>: 데이터 과학에서는 둘 이상의 데이터 세트를 함께 다루는 경우가 많으며, 출처가 다른 데이터 세트를 결합해야 할 수도 있습니다. 각 데이터 세트가 공통된 표준화를 따르도록 하면 하나의 데이터 세트로 병합한 뒤에도 데이터를 유용하게 사용할 수 있습니다.

- **모델 품질**: 적절한 정리는 모델 품질을 높일 수 있지만, 정당한 근거 없이 대치하거나 삭제하면 편향이 생길 수도 있습니다. 학습된 전처리는 학습 데이터에만 적합시키고, 모든 정리 단계가 도움이 된다고 가정하지 말고 그 효과를 평가하세요.

## 일반적인 정리 목표와 전략

- **데이터 세트 탐색**: 이후 강의에서 다루는 데이터 탐색은 [이후 강의](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/4-Data-Science-Lifecycle/15-analyzing) 정리가 필요한 데이터를 찾는 데 도움이 됩니다. 데이터 세트의 값을 눈으로 살펴보면 나머지 데이터가 어떤 모습일지 예상하거나 해결할 수 있는 문제를 파악할 수 있습니다. 탐색에는 기본적인 쿼리, 시각화, 샘플링이 포함될 수 있습니다.

-  **서식 지정**: 출처에 따라 데이터가 표현되는 방식에 불일치가 있을 수 있습니다. 이로 인해 값을 검색하고 표현하는 데 문제가 생길 수 있습니다. 데이터 세트에서 값이 보이더라도 시각화나 쿼리 결과에는 제대로 나타나지 않을 수 있습니다. 흔한 서식 문제에는 공백, 날짜, 데이터 유형을 바로잡는 일이 포함됩니다. 서식 문제를 해결하는 것은 일반적으로 데이터를 사용하는 사람의 몫입니다. 예를 들어 날짜와 숫자 표기 방식의 표준은 국가마다 다를 수 있습니다. 

- <strong>중복</strong>: 반복된 행은 실수로 데이터를 다시 가져왔거나, 실제로 같은 일이 반복되었거나, 일대다 조인이 발생한 결과일 수 있습니다. 무엇을 하나의 레코드로 볼지 먼저 정의한 다음 삭제 여부를 결정하세요. 식별자와 합계를 확인해 중복 레코드와 반복 값을 구분하세요.

- **결측 데이터**: 결측 데이터는 부정확한 결과뿐 아니라 신뢰도가 낮거나 편향된 결과를 초래할 수 있습니다. 때로는 데이터를 다시 불러오거나, Python과 같은 도구로 계산해 결측값을 채우거나, 해당 값과 관련 데이터를 제거하여 문제를 해결할 수 있습니다. 데이터가 누락되는 이유는 다양하며, 결측값을 처리하는 방법은 처음에 값이 누락된 이유와 방식에 따라 달라질 수 있습니다. 

## DataFrame 정보 살펴보기
>
> **학습 목표:** 이 하위 섹션을 마치면 pandas DataFrame에 저장된 데이터의 일반 정보를 편하게 찾을 수 있어야 합니다.

pandas에 데이터를 불러오면 대부분 DataFrame 형식으로 저장됩니다(이전 [강의](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/2-Working-With-Data/07-python#dataframe) 에서 자세히 살펴보세요). 하지만 DataFrame의 데이터 세트가 60,000개 행과 400개 열로 이루어져 있다면, 대체 어디서부터 어떤 데이터를 다루는지 파악해야 할까요? 다행히 [pandas](https://pandas.pydata.org/) 는 DataFrame의 처음 몇 행과 마지막 몇 행뿐 아니라 전반적인 정보를 빠르게 살펴볼 수 있는 편리한 도구를 제공합니다.

이 기능을 살펴보기 위해 Python scikit-learn 라이브러리를 가져오고 널리 알려진 데이터 세트인 **Iris 데이터 세트**.

```python
import pandas as pd
from sklearn.datasets import load_iris

iris = load_iris()
iris_df = pd.DataFrame(data=iris['data'], columns=iris['feature_names'])
```

|                                        |꽃받침 길이 (cm)|꽃받침 너비 (cm)|꽃잎 길이 (cm)|꽃잎 너비 (cm)|
|----------------------------------------|-----------------|----------------|-----------------|----------------|
|0                                       |5.1              |3.5             |1.4              |0.2             |
|1                                       |4.9              |3.0             |1.4              |0.2             |
|2                                       |4.7              |3.2             |1.3              |0.2             |
|3                                       |4.6              |3.1             |1.5              |0.2             |
|4                                       |5.0              |3.6             |1.4              |0.2             |

- **DataFrame.info**: 먼저 `info()` 메서드를 사용하여 `DataFrame`에 포함된 내용의 요약을 출력합니다. 이 데이터 세트를 살펴보고 어떤 데이터가 있는지 확인해 보겠습니다.

```python
iris_df.info()
```

```text
RangeIndex: 150 entries, 0 to 149
Data columns (total 4 columns):
 #   Column             Non-Null Count  Dtype  
---  ------             --------------  -----  
 0   sepal length (cm)  150 non-null    float64
 1   sepal width (cm)   150 non-null    float64
 2   petal length (cm)  150 non-null    float64
 3   petal width (cm)   150 non-null    float64
dtypes: float64(4)
memory usage: 4.8 KB
```

이를 통해 *Iris* 데이터 세트에는 4개 열에 150개 항목이 있고 null 항목은 없다는 것을 알 수 있습니다. 모든 데이터는 64비트 부동 소수점 숫자로 저장되어 있습니다.

- **DataFrame.head()**: 다음으로 실제 `DataFrame`의 내용을 확인하려면 `head()` 메서드를 사용합니다. 다음은 `iris_df` 의 처음 몇 행입니다.

```python
iris_df.head()
```

```text
   sepal length (cm)  sepal width (cm)  petal length (cm)  petal width (cm)
0                5.1               3.5                1.4               0.2
1                4.9               3.0                1.4               0.2
2                4.7               3.2                1.3               0.2
3                4.6               3.1                1.5               0.2
4                5.0               3.6                1.4               0.2
```

- **DataFrame.tail()**: 반대로 `DataFrame`의 마지막 몇 행을 확인하려면 `tail()` 메서드를 사용합니다.

```python
iris_df.tail()
```

```text
     sepal length (cm)  sepal width (cm)  petal length (cm)  petal width (cm)
145                6.7               3.0                5.2               2.3
146                6.3               2.5                5.0               1.9
147                6.5               3.0                5.2               2.0
148                6.2               3.4                5.4               2.3
149                5.9               3.0                5.1               1.8
```

> **요점:** DataFrame의 메타데이터나 처음 몇 개와 마지막 몇 개의 값을 살펴보는 것만으로도 다루는 데이터의 크기, 형태, 내용을 바로 파악할 수 있습니다.

## 결측 데이터 다루기
>
> **학습 목표:** 이 하위 섹션을 마치면 DataFrame에서 null 값을 대체하거나 제거하는 방법을 알게 됩니다.

많은 데이터 세트에는 결측값이 있습니다. 이를 어떻게 처리하느냐에 따라 분석과 분석에 기반한 의사 결정이 모두 달라질 수 있습니다.

이미 살펴본 결측값 표시 방법 중 하나는 `NaN`이며, 이는 Not a Number를 뜻합니다. pandas에서는 결측 숫자 관측값을 나타내는 데 흔히 사용하는 특수한 부동 소수점 값입니다.

결측값 표시는 dtype에 따라 다릅니다. 부동 소수점 열에서는 일반적으로 `NaN`를 사용하고, 날짜/시간 열에서는 `NaT`를 사용하며, nullable pandas 유형에서는 `pd.NA`를 사용합니다. Python의 `None` 도 object 열에 나타날 수 있으며 열의 결측값 표시로 변환될 수 있습니다. 이 표시값과 직접 비교하는 대신 `isna()`/`notna()` 를 사용하고, 연산을 선택하기 전에 dtype을 확인하세요.

이 강의의 노트북에서 `NaN` 와 `None` 를 살펴보세요. [노트북](notebook.ipynb)의 의도적인 `TypeError` 예제는 NumPy object 배열을 보여주는 것이며, 모든 pandas 집계 연산의 동작을 나타내지는 않습니다.

- **null 값 감지**: 에서 `pandas`와 `isnull()` 메서드는 null 데이터를 감지하는 주요 방법입니다. 두 메서드 모두 데이터에 대한 불리언 마스크를 반환합니다. 여기서는 `notnull()` 를 사용해 `numpy` 값을 확인합니다. `NaN` 다음과 같습니다.

```python
import numpy as np

example1 = pd.Series([0, np.nan, '', None])
example1.isnull()
```

```text
0    False
1     True
2    False
3     True
dtype: bool
```

출력을 자세히 살펴보세요. 0은 유효한 숫자이지 결측값이 아닙니다. 여기서는 빈 문자열 `''` 도 값이 있는 것으로 처리됩니다. 원본 데이터에서 빈 문자열이 '알 수 없음'을 뜻한다면, 그 규칙을 기록하고 분석 전에 명시적으로 결측값 표시로 변환하세요.

이제 반대로 생각해 보고, 실제 작업에서 사용할 법한 방식으로 이 메서드들을 사용해 보겠습니다. 불리언 마스크를 ``Series`` 또는 ``DataFrame`` 인덱스로 직접 사용할 수 있으며, 결측 (또는 값이 있는) 항목만 따로 다룰 때 유용합니다.

> <strong>요점</strong>: 와 `isnull()` 메서드는 `notnull()` 에서 사용하면 비슷한 결과를 보여줍니다 `DataFrame`. 즉 결과와 해당 결과의 인덱스를 표시하므로 데이터를 다룰 때 큰 도움이 됩니다.

- **null 값 삭제**: pandas에서는 `Series` 에서 결측 항목을, 또는 `DataFrame`에서 행과 열을 제거할 수 있습니다. 데이터 세트가 크다는 이유만으로 삭제해도 되는 것은 아닙니다. 먼저 값이 누락된 이유와 삭제가 결과에 편향을 일으킬지 고려하세요. 이 연산을 확인하려면 다시 `example1`:

```python
example1 = example1.dropna()
example1
```

```text
0    0
2     
dtype: object
```

로 돌아가기 전에 결과를 다시 할당하면, `example1.dropna()` 는 `example1[example1.notnull()]`와 동일한 값을 선택합니다. 결과를 할당하면 변수가 필터링된 Series로 바뀌며, 남은 인덱스 레이블은 여전히 0과 2입니다.

는 `DataFrame`가 2차원이므로 데이터를 삭제하는 방법도 더 다양합니다.

```python
example2 = pd.DataFrame([[1,      np.nan, 7], 
                         [2,      5,      8], 
                         [np.nan, 6,      9]])
example2
```

|      | 0 | 1 | 2 |
|------|---|---|---|
|0     |1.0|NaN|7  |
|1     |2.0|5.0|8  |
|2     |NaN|6.0|9  |

(pandas가 두 열의 자료형을 float로 승격해 `NaN`도 수용한 것을 알아차리셨나요?)

에서는 단일 값을 삭제할 수 없으므로 `DataFrame`행 전체 또는 열 전체를 삭제해야 합니다. 작업에 따라 둘 중 하나를 선택할 수 있으며, pandas는 두 가지 방법을 모두 제공합니다. 데이터 과학에서는 일반적으로 열이 변수를 나타내고 행이 관측값을 나타내므로, 데이터 행을 삭제할 가능성이 더 높습니다. 기본적으로 `dropna()` 는 null 값이 하나라도 포함된 모든 행을 삭제합니다.

```python
example2.dropna()
```

```text
	0	1	2
1	2.0	5.0	8
```

필요하다면 열에서 NA 값을 삭제할 수 있습니다. 이렇게 하려면 `axis=1` 를 사용하세요.

```python
example2.dropna(axis='columns')
```

```text
	2
0	7
1	8
2	9
```

이 방법을 사용하면 보존하고 싶은 데이터도 많이 삭제될 수 있으며, 특히 작은 데이터 세트에서는 더욱 그렇습니다. null 값이 여러 개이거나 모든 값이 null인 행이나 열만 삭제하려면 어떻게 해야 할까요? 이 설정은 `dropna` 에서 `how` 및 `thresh` 매개변수로 지정합니다.

기본적으로 `how='any'`입니다. 사용 가능한 옵션을 확인하려면 `help(example2.dropna)` 를 사용하세요. 를 설정하면 값이 모두 결측인 행이나 열만 삭제합니다. 예제에 값이 전부 결측인 열을 추가해 보겠습니다. `how='all'` 를 설정하면 값이 모두 결측인 행이나 열만 삭제합니다. 예제에 값이 전부 결측인 열을 추가해 보겠습니다.

```python
example2[3] = np.nan
example2
```

|      |0  |1  |2  |3  |
|------|---|---|---|---|
|0     |1.0|NaN|7  |NaN|
|1     |2.0|5.0|8  |NaN|
|2     |NaN|6.0|9  |NaN|

매개변수를 사용하면 더 세밀하게 제어할 수 있습니다. 유지할 행이나 열에 필요한 `thresh` 개의 <em>비결측</em> 값의 수를 설정합니다.

```python
example2.dropna(axis='rows', thresh=3)
```

```text
	0	1	2	3
1	2.0	5.0	8	NaN
```

여기서는 첫 번째 행과 마지막 행에 비결측값이 두 개만 있으므로 삭제되었습니다.

- **결측값 채우기**: 데이터셋에 따라 결측값을 삭제하는 대신 유효한 값으로 채우는 편이 더 적절할 때도 있습니다. 이를 위해 `isnull` 제자리에서 수행할 수 있지만, 채워야 할 값이 많으면 특히 번거로울 수 있습니다. 데이터 과학에서 매우 흔한 작업이므로 pandas는 `fillna`를 제공합니다. 이 함수는 `Series` 또는 `DataFrame` 의 복사본을 반환하며, 여기서 결측값은 원하는 값으로 대체됩니다. 실제로 어떻게 작동하는지 살펴보기 위해 또 다른 예시를 만들어 보겠습니다 `Series` .

```python
example3 = pd.Series([1, np.nan, 2, None, 3], index=list('abcde'))
example3
```

```text
a    1.0
b    NaN
c    2.0
d    NaN
e    3.0
dtype: float64
```

모든 결측 항목을 다음과 같은 하나의 값으로 채울 수 있습니다: `0`:

```python
example3.fillna(0)
```

```text
a    1.0
b    0.0
c    2.0
d    0.0
e    3.0
dtype: float64
```

다음과 같이 결측값을 **앞으로 채우기** 할 수도 있습니다. 즉, 마지막으로 유효한 값을 사용해 결측값을 채웁니다:

```python
example3.ffill()
```

```text
a    1.0
b    1.0
c    2.0
d    2.0
e    3.0
dtype: float64
```

또한 결측값을 채울 **뒤로 채우기** 를 사용해 다음 유효한 값을 뒤에서 앞으로 전파할 수도 있습니다:

```python
example3.bfill()
```

```text
a    1.0
b    2.0
c    2.0
d    3.0
e    3.0
dtype: float64
```

의 경우, `DataFrame`결측값을 채울 축을 지정할 수 있습니다. 다시 `axis` 를 사용하면 `example2` :

```python
example2.ffill(axis=1)
```

```text
	0	1	2	3
0	1.0	1.0	7.0	7.0
1	2.0	5.0	8.0	8.0
2	NaN	6.0	9.0	9.0
```

앞으로 채우기에 사용할 이전 값이 없으면 결측값은 그대로 남는다는 점에 유의하세요.

이는 기계적인 작동 방식의 예시일 뿐, 서로 관련 없는 열의 값을 복사하라는 권고가 아닙니다. 인접한 인구 열의 값으로 누락된 온도를 채우는 것은 의미가 없습니다. 관측값의 순서와 의미가 타당한 경우에만 앞으로 채우기를 사용하세요.

> **핵심 요점:** 데이터셋의 결측값을 처리하는 방법은 여러 가지입니다. 어떤 전략을 사용할지는 (결측값을 삭제할지, 대체할지, 또는 어떤 방식으로 대체할지) 데이터의 구체적인 특성에 따라 결정해야 합니다. 데이터셋을 더 많이 다루고 살펴볼수록 결측값을 처리하는 방법에 대한 감각이 향상될 것입니다.

## 중복 데이터 제거

> **학습 목표:** 이 하위 절을 마치면 DataFrame에서 중복값을 식별하고 제거하는 데 익숙해질 것입니다.

결측 데이터 외에도 실제 데이터셋에서는 중복 데이터가 자주 나타납니다. 다행히 `pandas` 중복 항목을 쉽게 찾아 제거할 수 있는 방법을 제공합니다.

- **중복 항목 식별: `duplicated`**: pandas의 `duplicated` 메서드를 사용하면 중복값을 쉽게 찾을 수 있습니다. 이 메서드는 항목이 `DataFrame` 에서 이전 항목의 중복인지 나타내는 불리언 마스크를 반환합니다. 실제로 살펴보기 위해 또 다른 예시를 만들어 보겠습니다 `DataFrame` .

```python
example4 = pd.DataFrame({'letters': ['A','B'] * 2 + ['B'],
                         'numbers': [1, 2, 1, 3, 3]})
example4
```

|      |문자|숫자|
|------|-------|-------|
|0     |A      |1      |
|1     |B      |2      |
|2     |A      |1      |
|3     |B      |3      |
|4     |B      |3      |

```python
example4.duplicated()
```

```text
0    False
1    False
2     True
3    False
4     True
dtype: bool
```

- **중복 항목 제거: `drop_duplicates`:** 는 모든 `duplicated` 값이 중복이 아닌 데이터의 복사본을 반환합니다. `False`:

```python
example4.drop_duplicates()
```

```text
	letters	numbers
0	A	1
1	B	2
3	B	3
```

모두 `duplicated` 와 `drop_duplicates` 는 기본적으로 모든 열을 대상으로 하지만, `DataFrame`:

```python
example4.drop_duplicates(['letters'])
```

```text
letters	numbers
0	A	1
1	B	2
```

> **핵심 요점:** 중복 레코드를 제거하기 전에 조사하세요. 반복된 거래나 측정값, 동일한 이름은 정당한 데이터일 수 있습니다. 레코드의 키를 정의하고 합계에 미치는 영향을 확인한 뒤, 삭제한 행을 문서화하세요.


## 🚀 도전 과제

논의한 모든 자료는 다음과 같은 형태로 제공됩니다: [Jupyter Notebook](https://github.com/microsoft/Data-Science-For-Beginners/blob/main/2-Working-With-Data/08-data-preparation/notebook.ipynb). 또한 각 섹션 뒤에 연습 문제가 있으니 도전해 보세요!

## [강의 후 퀴즈](https://ff-quizzes.netlify.app/en/ds/quiz/15)



## 복습 및 자기 학습

분석과 모델링을 위해 데이터를 파악하고 준비하는 방법은 다양하며, 데이터 정제는 직접 해보는 경험이 중요한 단계입니다. 이번 강의에서 다루지 않은 기법을 살펴볼 수 있도록 Kaggle의 다음 도전 과제를 시도해 보세요.

- [데이터 정제 도전 과제: 날짜 파싱](https://www.kaggle.com/rtatman/data-cleaning-challenge-parsing-dates/)

- [데이터 정제 도전 과제: 데이터 크기 조정 및 정규화](https://www.kaggle.com/rtatman/data-cleaning-challenge-scale-and-normalize-data)


## 과제

[양식 데이터 평가](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->