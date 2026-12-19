# ਵੰਡਾਂ ਦੀ ਦ੍ਰਿਸ਼ਟੀਕਰਨ

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/pa/10-Visualizing-Distributions.8097fd8abd7221a1.webp)|
|:---:|
| ਵੰਡਾਂ ਦੀ ਦ੍ਰਿਸ਼ਟੀਕਰਨ - _ਸਕੇਚਨੋਟ [@nitya](https://twitter.com/nitya)_ |

ਪਿਛਲੇ ਪਾਠ ਵਿੱਚ, ਤੁਸੀਂ ਖੰਭਾਂ ਦੇ ਫੈਲਾਅ ਦੇ ਸ਼ੱਕੀ ਮੁੱਲਾਂ ਦੀ ਜਾਂਚ ਕੀਤੀ ਅਤੇ ਪੰਛੀਆਂ ਦੀਆਂ ਸ਼੍ਰੇਣੀਆਂ ਦੀ ਲੰਬਾਈ ਅਨੁਸਾਰ ਤੁਲਨਾ ਕੀਤੀ। ਇੱਥੇ ਤੁਸੀਂ ਦਰਜ ਕੀਤੀਆਂ ਪ੍ਰਜਾਤੀਆਂ ਵਿੱਚ ਮਾਪਾਂ ਦੀ ਵੰਡ ਦੀ ਪੜਚੋਲ ਕਰੋਗੇ। ਸ਼ੱਕੀ ਮੁੱਲ ਦੀ ਜਾਂਚ ਕਰਨੀ ਚਾਹੀਦੀ ਹੈ; ਪਰ ਬਾਹਰੀ ਮੁੱਲ ਲਾਜ਼ਮੀ ਤੌਰ ’ਤੇ ਗ਼ਲਤੀ ਨਹੀਂ ਹੁੰਦਾ।

## [ਪਾਠ ਤੋਂ ਪਹਿਲਾਂ ਦੀ ਕਵਿਜ਼](https://ff-quizzes.netlify.app/en/ds/quiz/18)

## ਪੰਛੀਆਂ ਦੇ ਡੇਟਾਸੈੱਟ ਦੀ ਪੜਚੋਲ ਕਰੋ

ਡੇਟਾ ਨੂੰ ਸਮਝਣ ਦਾ ਇੱਕ ਹੋਰ ਤਰੀਕਾ ਇਸ ਦੀ ਵੰਡ ਨੂੰ ਦੇਖਣਾ ਹੈ, ਯਾਨੀ ਡੇਟਾ ਕਿਸੇ ਧੁਰੇ ਉੱਤੇ ਕਿਵੇਂ ਵਿਵਸਥਿਤ ਹੈ। ਮਿਸਾਲ ਵਜੋਂ, ਸ਼ਾਇਦ ਤੁਸੀਂ ਇਸ ਡੇਟਾਸੈੱਟ ਵਿੱਚ ਮਿਨੇਸੋਟਾ ਦੇ ਪੰਛੀਆਂ ਦੇ ਵੱਧ ਤੋਂ ਵੱਧ ਖੰਭਾਂ ਦੇ ਫੈਲਾਅ ਜਾਂ ਵੱਧ ਤੋਂ ਵੱਧ ਸਰੀਰਕ ਭਾਰ ਦੀ ਆਮ ਵੰਡ ਜਾਣਨਾ ਚਾਹੋ। 

ਆਓ ਇਸ ਡੇਟਾਸੈੱਟ ਵਿੱਚ ਡੇਟਾ ਦੀਆਂ ਵੰਡਾਂ ਬਾਰੇ ਕੁਝ ਤੱਥ ਜਾਣੀਏ। _notebook.ipynb_ ਇਸ ਪਾਠ ਦੇ ਫੋਲਡਰ ਦੀ ਜੜ੍ਹ ਵਿੱਚ ਮੌਜੂਦ ਫ਼ਾਈਲ ਵਿੱਚ, Pandas, Matplotlib ਅਤੇ ਆਪਣਾ ਡੇਟਾ ਇੰਪੋਰਟ ਕਰੋ:

```python
import pandas as pd
import matplotlib.pyplot as plt
birds = pd.read_csv('../../data/birds.csv')
birds.head()
```

|      | Name                         | ScientificName         | Category              | Order        | Family   | Genus       | ConservationStatus | MinLength | MaxLength | MinBodyMass | MaxBodyMass | MinWingspan | MaxWingspan |
| ---: | :--------------------------- | :--------------------- | :-------------------- | :----------- | :------- | :---------- | :----------------- | --------: | --------: | ----------: | ----------: | ----------: | ----------: |
|    0 | ਕਾਲੇ ਪੇਟ ਵਾਲੀ ਸੀਟੀ ਮਾਰਦੀ ਬੱਤਖ | Dendrocygna autumnalis | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        47 |        56 |         652 |        1020 |          76 |          94 |
|    1 | ਭੂਰੇ ਰੰਗ ਦੀ ਸੀਟੀ ਮਾਰਦੀ ਬੱਤਖ       | Dendrocygna bicolor    | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        45 |        53 |         712 |        1050 |          85 |          93 |
|    2 | ਬਰਫ਼ੀਲੀ ਹੰਸ                   | Anser caerulescens     | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        79 |        2050 |        4050 |         135 |         165 |
|    3 | ਰੌਸ ਦੀ ਹੰਸ                 | Anser rossii           | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |      57.3 |        64 |        1066 |        1567 |         113 |         116 |
|    4 | ਵੱਡੀ ਚਿੱਟੇ-ਮੱਥੇ ਵਾਲੀ ਹੰਸ  | Anser albifrons        | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        81 |        1930 |        3310 |         130 |         165 |


ਆਮ ਤੌਰ ’ਤੇ, ਤੁਸੀਂ ਸਕੈਟਰ ਪਲਾਟ ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਜਲਦੀ ਦੇਖ ਸਕਦੇ ਹੋ ਕਿ ਡੇਟਾ ਕਿਵੇਂ ਵੰਡਿਆ ਹੋਇਆ ਹੈ, ਜਿਵੇਂ ਅਸੀਂ ਪਿਛਲੇ ਪਾਠ ਵਿੱਚ ਕੀਤਾ ਸੀ:

```python
birds.plot(kind='scatter',x='MaxLength',y='Order',figsize=(12,8))

plt.title('Max Length per Order')
plt.ylabel('Order')
plt.xlabel('Max Length')

plt.show()
```

![ਹਰ ਕ੍ਰਮ ਲਈ ਵੱਧ ਤੋਂ ਵੱਧ ਲੰਬਾਈ](../../../../translated_images/pa/scatter-wb.9d98b0ed7f0388af.webp)

ਹਰੇਕ ਬਿੰਦੂ ਇੱਕ ਪ੍ਰਜਾਤੀ ਦੀ ਸੈਂਟੀਮੀਟਰਾਂ ਵਿੱਚ ਵੱਧ ਤੋਂ ਵੱਧ ਲੰਬਾਈ ਦਰਸਾਉਂਦਾ ਹੈ, ਜਿਸ ਨੂੰ ਜੀਵ-ਵਿਗਿਆਨਕ ਕ੍ਰਮ ਅਨੁਸਾਰ ਸਮੂਹਬੱਧ ਕੀਤਾ ਗਿਆ ਹੈ। ਇਹ ਦੇਖਣ ਲਈ ਕਿ ਕਿਸੇ ਮਾਪ ਦੀ ਹਰ ਰੇਂਜ ਵਿੱਚ ਕਿੰਨੀਆਂ ਪ੍ਰਜਾਤੀਆਂ ਆਉਂਦੀਆਂ ਹਨ, ਹਿਸਟੋਗ੍ਰਾਮ ਵਰਤੋ।

## ਹਿਸਟੋਗ੍ਰਾਮਾਂ ਨਾਲ ਕੰਮ ਕਰਨਾ

ਇੱਕ **ਹਿਸਟੋਗ੍ਰਾਮ** ਅੰਕੀ ਮੁੱਲਾਂ ਨੂੰ ਅੰਤਰਾਲਾਂ ਵਿੱਚ ਵੰਡਦਾ ਹੈ, ਜਿਨ੍ਹਾਂ ਨੂੰ **ਬਿਨ**, ਕਿਹਾ ਜਾਂਦਾ ਹੈ, ਅਤੇ ਫਿਰ ਹਰ ਅੰਤਰਾਲ ਵਿੱਚ ਮੌਜੂਦ ਨਿਰੀਖਣਾਂ ਦੀ ਗਿਣਤੀ ਕਰਦਾ ਹੈ। ਨਾਮ ਵਾਲੀਆਂ ਸ਼੍ਰੇਣੀਆਂ ਦੇ ਬਾਰ ਚਾਰਟ ਤੋਂ ਉਲਟ, ਇਸ ਦਾ ਲੇਟਵਾਂ ਧੁਰਾ ਅੰਕੀ ਪੈਮਾਨੇ ’ਤੇ ਹੁੰਦਾ ਹੈ। ਇੱਥੇ, `kind='hist'` ਵੱਧ ਤੋਂ ਵੱਧ ਸਰੀਰਕ ਭਾਰ ਦਾ ਹਿਸਟੋਗ੍ਰਾਮ ਬਣਾਉਂਦਾ ਹੈ; ਹਰ ਕਤਾਰ ਇੱਕ ਪ੍ਰਜਾਤੀ ਗਿਣਦੀ ਹੈ, ਕੋਈ ਇੱਕਲਾ ਪੰਛੀ ਨਹੀਂ।

```python
birds['MaxBodyMass'].plot(kind='hist', bins=10, figsize=(12,12),
                          xlabel='Maximum body mass (g)', ylabel='Number of species')
plt.show()
```

![ਪੂਰੇ ਡੇਟਾਸੈੱਟ ਵਿੱਚ ਵੰਡ](../../../../translated_images/pa/dist1-wb.0d0cac82e2974fbb.webp)

ਦਰਜ ਕੀਤੀਆਂ ਜ਼ਿਆਦਾਤਰ ਪ੍ਰਜਾਤੀਆਂ ਦਾ ਵੱਧ ਤੋਂ ਵੱਧ ਸਰੀਰਕ ਭਾਰ 2,000 g ਤੋਂ ਘੱਟ ਹੈ। ਹੋਰ ਬਾਰੀਕੀ ਦੇਖਣ ਲਈ 10 ਦੀ ਥਾਂ 30 ਬਿਨ ਅਜ਼ਮਾਓ। ਬਿਨਾਂ ਦੀ ਚੋਣ ਦਿਖਾਵਟ ਬਦਲਦੀ ਹੈ, ਮੂਲ ਨਿਰੀਖਣ ਨਹੀਂ:

```python
birds['MaxBodyMass'].plot(kind='hist', bins=30, figsize=(12,12),
                          xlabel='Maximum body mass (g)', ylabel='Number of species')
plt.show()
```

![ਵੱਡੇ ਬਿਨ ਪੈਰਾਮੀਟਰ ਨਾਲ ਪੂਰੇ ਡੇਟਾਸੈੱਟ ਦੀ ਵੰਡ](../../../../translated_images/pa/dist2-wb.2c0a7a3499b2fbf5.webp)

ਪੂਰੀ ਵੰਡ **ਸੱਜੇ ਪਾਸੇ ਝੁਕੀ ਹੋਈ ਹੈ**: ਜ਼ਿਆਦਾਤਰ ਨਿਰੀਖਣ ਹੇਠਲੇ ਸਿਰੇ ਦੇ ਨੇੜੇ ਹਨ ਅਤੇ ਵੱਧ ਭਾਰਾਂ ਵੱਲ ਇੱਕ ਲੰਮੀ ਪੂਛ ਹੈ। ਛੋਟੀਆਂ ਪ੍ਰਜਾਤੀਆਂ ਦਾ ਅਧਿਐਨ ਕਰਨ ਲਈ ਇੱਕ ਉਪ-ਸਮੂਹ ਚੁਣੋ—ਪਰ ਫ਼ਿਲਟਰ ਨੂੰ ਸਪਸ਼ਟ ਤੌਰ ’ਤੇ ਸਮਝਾਓ, ਕਿਉਂਕਿ ਨਵਾਂ ਚਾਰਟ ਹੁਣ ਸਾਰੀਆਂ ਪ੍ਰਜਾਤੀਆਂ ਨੂੰ ਨਹੀਂ ਦਰਸਾਉਂਦਾ।

ਉਹ ਪ੍ਰਜਾਤੀਆਂ ਚੁਣੋ ਜਿਨ੍ਹਾਂ ਦਾ ਵੱਧ ਤੋਂ ਵੱਧ ਸਰੀਰਕ ਭਾਰ 1 g ਤੋਂ ਵੱਧ ਅਤੇ 60 g ਤੋਂ ਘੱਟ ਹੈ, ਅਤੇ 40 ਬਿਨ ਵਰਤੋ:

```python
filteredBirds = birds[(birds['MaxBodyMass'] > 1) & (birds['MaxBodyMass'] < 60)]      
filteredBirds['MaxBodyMass'].plot(kind='hist', bins=40, figsize=(12,12),
                                  xlabel='Maximum body mass (g)', ylabel='Number of species')
plt.show()     
```

![ਫ਼ਿਲਟਰ ਕੀਤਾ ਹਿਸਟੋਗ੍ਰਾਮ](../../../../translated_images/pa/dist3-wb.64b88db7f9780200.webp)

✅ ਪੂਰੀ ਵੰਡ ’ਤੇ ਵਾਪਸ ਜਾਣ ਲਈ, `birds['MaxBodyMass']` ਦੀ ਥਾਂ `filteredBirds['MaxBodyMass']`ਨੂੰ ਪਲਾਟ ਕਰੋ। ਕਾਲਮ ਚੁਣਨਾ ਅਤੇ ਕਤਾਰਾਂ ਨੂੰ ਫ਼ਿਲਟਰ ਕਰਨਾ ਦੋ ਵੱਖਰੀਆਂ ਕਾਰਵਾਈਆਂ ਹਨ।

ਹਿਸਟੋਗ੍ਰਾਮ ਵਿੱਚ ਰੰਗ ਅਤੇ ਲੇਬਲ ਸੁਧਾਰਨ ਲਈ ਕੁਝ ਵਧੀਆ ਵਿਕਲਪ ਵੀ ਹਨ, ਜਿਨ੍ਹਾਂ ਨੂੰ ਅਜ਼ਮਾਇਆ ਜਾ ਸਕਦਾ ਹੈ:

ਇੱਕ **2D ਹਿਸਟੋਗ੍ਰਾਮ** ਦੋ ਅੰਕੀ ਧੁਰਿਆਂ ਨੂੰ ਆਇਤਾਕਾਰ ਬਿਨਾਂ ਵਿੱਚ ਵੰਡਦਾ ਹੈ। ਹਰ ਆਇਤ ਦਾ ਰੰਗ ਦਿਖਾਉਂਦਾ ਹੈ ਕਿ ਮੁੱਲਾਂ ਦੇ ਉਸ ਜੋੜੇ ਵਾਲੀਆਂ ਰੇਂਜਾਂ ਵਿੱਚ ਕਿੰਨੇ ਨਿਰੀਖਣ ਆਉਂਦੇ ਹਨ। ਵੱਧ ਤੋਂ ਵੱਧ ਸਰੀਰਕ ਭਾਰ (ਗ੍ਰਾਮਾਂ ਵਿੱਚ) ਦੀ ਤੁਲਨਾ ਵੱਧ ਤੋਂ ਵੱਧ ਲੰਬਾਈ (ਸੈਂਟੀਮੀਟਰਾਂ ਵਿੱਚ) ਨਾਲ ਕਰੋ:

```python
x = filteredBirds['MaxBodyMass']
y = filteredBirds['MaxLength']

fig, ax = plt.subplots(tight_layout=True)
hist = ax.hist2d(x, y)
ax.set(xlabel='Maximum body mass (g)', ylabel='Maximum length (cm)')
fig.colorbar(hist[3], ax=ax, label='Number of species')
```

ਰੰਗ ਪੱਟੀ ਪ੍ਰਜਾਤੀਆਂ ਦੀ ਗਿਣਤੀ ਦਿਖਾਉਂਦੀ ਹੈ, ਸਬੰਧ ਦੀ ਤਾਕਤ ਨਹੀਂ। ਦੇਖੋ ਕਿ ਨਿਰੀਖਣ ਕਿੱਥੇ ਇਕੱਠੇ ਹੁੰਦੇ ਹਨ, ਫਿਰ ਜਾਂਚੋ ਕਿ ਵੱਖ-ਵੱਖ ਬਿਨ ਚੋਣਾਂ ਨਾਲ ਵੀ ਦਿਖਾਈ ਦੇਣ ਵਾਲਾ ਸਬੰਧ ਕਾਇਮ ਰਹਿੰਦਾ ਹੈ ਜਾਂ ਨਹੀਂ।

![2D ਪਲਾਟ](../../../../translated_images/pa/2D-wb.ae22fdd33936507a.webp)

ਹਿਸਟੋਗ੍ਰਾਮ ਆਮ ਤੌਰ ’ਤੇ ਅੰਕੀ ਡੇਟਾ ਲਈ ਚੰਗੇ ਰਹਿੰਦੇ ਹਨ। ਜੇ ਤੁਹਾਨੂੰ ਲਿਖਤੀ ਡੇਟਾ ਮੁਤਾਬਕ ਵੰਡਾਂ ਦੇਖਣੀਆਂ ਹੋਣ ਤਾਂ ਕੀ ਕਰੋਗੇ? 

## ਲਿਖਤੀ ਡੇਟਾ ਰਾਹੀਂ ਵੰਡਾਂ ਲਈ ਡੇਟਾਸੈੱਟ ਦੀ ਪੜਚੋਲ ਕਰੋ 

ਇਸ ਡੇਟਾਸੈੱਟ ਵਿੱਚ ਪੰਛੀਆਂ ਦੀ ਸ਼੍ਰੇਣੀ, ਜੀਨਸ, ਪ੍ਰਜਾਤੀ ਅਤੇ ਪਰਿਵਾਰ ਦੇ ਨਾਲ-ਨਾਲ ਉਨ੍ਹਾਂ ਦੀ ਸੰਰੱਖਣ ਸਥਿਤੀ ਬਾਰੇ ਵੀ ਚੰਗੀ ਜਾਣਕਾਰੀ ਹੈ। ਆਓ ਇਸ ਸੰਰੱਖਣ ਜਾਣਕਾਰੀ ਦੀ ਪੜਚੋਲ ਕਰੀਏ। ਸੰਰੱਖਣ ਸਥਿਤੀ ਅਨੁਸਾਰ ਪੰਛੀਆਂ ਦੀ ਵੰਡ ਕੀ ਹੈ?

> ✅ ਡੇਟਾਸੈੱਟ ਵਿੱਚ ਸੰਰੱਖਣ ਸਥਿਤੀ ਦਰਸਾਉਣ ਲਈ ਕਈ ਸੰਖੇਪ-ਅੱਖਰ ਵਰਤੇ ਗਏ ਹਨ। ਇਹ ਸੰਖੇਪ-ਅੱਖਰ ਇਸ ਸੰਸਥਾ ਤੋਂ ਆਏ ਹਨ: [IUCN ਦੀ ਖ਼ਤਰੇ ਹੇਠਲੀਆਂ ਪ੍ਰਜਾਤੀਆਂ ਦੀ ਲਾਲ ਸੂਚੀ ਦੀਆਂ ਸ਼੍ਰੇਣੀਆਂ](https://www.iucnredlist.org/), ਜੋ ਪ੍ਰਜਾਤੀਆਂ ਦੀ ਸਥਿਤੀ ਦਾ ਰਿਕਾਰਡ ਰੱਖਦੀ ਹੈ।
> 
> - CR: ਗੰਭੀਰ ਤੌਰ ’ਤੇ ਖ਼ਤਰੇ ਹੇਠ
> - EN: ਖ਼ਤਰੇ ਹੇਠ
> - EX: ਵਿਲੁਪਤ
> - LC: ਘੱਟ ਚਿੰਤਾ ਵਾਲੀ
> - NT: ਨੇੜਲੇ ਭਵਿੱਖ ਵਿੱਚ ਖ਼ਤਰੇ ਹੇਠ
> - VU: ਅਸੁਰੱਖਿਅਤ

ਸੰਰੱਖਣ ਸਥਿਤੀ ਅਨੁਸਾਰ ਘੱਟੋ-ਘੱਟ ਖੰਭ-ਫੈਲਾਅ ਦੇ ਅੰਕੀ ਮੁੱਲਾਂ ਨੂੰ ਸਮੂਹਬੱਧ ਕਰੋ। ਹਰ ਸਮੂਹ ਲਈ ਬਿਨ ਦੀਆਂ ਇੱਕੋ ਜਿਹੀਆਂ ਹੱਦਾਂ ਵਰਤੋ ਤਾਂ ਜੋ ਗਿਣਤੀਆਂ ਦੀ ਤੁਲਨਾ ਕੀਤੀ ਜਾ ਸਕੇ। ਇੱਥੇ ਅਸੀਂ **ਇੱਕ-ਦੂਜੇ ਉੱਤੇ ਜੋੜਦੇ** ਹਾਂ: ਕੁੱਲ ਉਚਾਈ ਉਸ ਬਿਨ ਵਿੱਚ ਸਾਰੀਆਂ ਪ੍ਰਜਾਤੀਆਂ ਦੀ ਗਿਣਤੀ ਦਿਖਾਉਂਦੀ ਹੈ। ਇਸ ਦੇ **ਉੱਪਰ-ਥੱਲੇ ਚੜ੍ਹਾਉਣ ਵਾਲਾ ਰੂਪ**, ਦੇ ਉਲਟ, ਪਾਰਦਰਸ਼ੀ ਬਾਰਾਂ ਨੂੰ ਇੱਕ-ਦੂਜੇ ਉੱਤੇ ਬਣਾਉਂਦਾ ਹੈ ਪਰ ਉਨ੍ਹਾਂ ਦੀਆਂ ਉਚਾਈਆਂ ਨੂੰ ਜੋੜਦਾ ਨਹੀਂ। y ਧੁਰਾ ਗਿਣਤੀ ਦਿਖਾਉਂਦਾ ਹੈ, ਖੰਭਾਂ ਦਾ ਫੈਲਾਅ ਜਾਂ ਭਾਰ ਨਹੀਂ।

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

![ਖੰਭਾਂ ਦਾ ਫੈਲਾਅ ਅਤੇ ਸੰਰੱਖਣ ਸਥਿਤੀ ਦਾ ਇਕੱਠਾ ਚਿੱਤਰ](../../../../translated_images/pa/histogram-conservation-wb.3c40450eb072c14d.webp)

ਫ਼ਿਲਟਰ ਕੀਤੇ ਨਮੂਨੇ ਵਿੱਚ 179 LC, 10 NT, 3 VU ਅਤੇ 1 EN ਪ੍ਰਜਾਤੀਆਂ ਹਨ; EX ਅਤੇ CR ਲਈ ਕੋਈ ਨਿਰੀਖਣ ਨਹੀਂ। ਇਸ ਲਈ ਕੱਚੀਆਂ ਗਿਣਤੀਆਂ ਮੁੱਖ ਤੌਰ ’ਤੇ LC ਸਮੂਹ ਨੂੰ ਦਰਸਾਉਂਦੀਆਂ ਹਨ, ਇਹ ਇਸ ਗੱਲ ਦਾ ਸਬੂਤ ਨਹੀਂ ਕਿ ਖੰਭਾਂ ਦਾ ਫੈਲਾਅ ਸੰਰੱਖਣ ਸਥਿਤੀ ਦੀ ਭਵਿੱਖਬਾਣੀ ਕਰਦਾ ਹੈ। ਕੋਈ ਦਾਅਵਾ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ ਅਨੁਪਾਤਾਂ ਜਾਂ ਹੋਰ ਫ਼ਿਲਟਰਾਂ ਦੀ ਤੁਲਨਾ ਕਰੋ। ਉੱਪਰ ਦਿੱਤਾ ਇਤਿਹਾਸਕ ਚਿੱਤਰ ਸਾਂਝੀਆਂ ਬਿਨ-ਹੱਦਾਂ ਅਤੇ ਜੋੜੇ ਹੋਏ ਰੂਪ ਤੋਂ ਪਹਿਲਾਂ ਦਾ ਹੈ; ਤੁਹਾਡੇ ਮੌਜੂਦਾ ਚਾਰਟ ਵਿੱਚ ਕੋਡ ਵਿੱਚ ਦਿੱਤੇ ਲੇਬਲ ਅਤੇ ਗਿਣਤੀਆਂ ਹੋਣੀਆਂ ਚਾਹੀਦੀਆਂ ਹਨ।

## ਘਣਤਾ ਪਲਾਟ

ਇੱਕ **ਕਰਨਲ ਘਣਤਾ ਅਨੁਮਾਨ (KDE)** ਕਿਸੇ ਅੰਕੀ ਵੰਡ ਦਾ ਮੁਲਾਇਮ ਅਨੁਮਾਨ ਬਣਾਉਂਦਾ ਹੈ। ਇਸ ਦਾ ਲੰਬਕਾਰੀ ਧੁਰਾ ਸੰਭਾਵਨਾ ਘਣਤਾ ਦਿਖਾਉਂਦਾ ਹੈ, ਗਿਣਤੀ ਨਹੀਂ: ਸਧਾਰਣ ਕੀਤੀ ਵਕਰ ਹੇਠਲਾ ਖੇਤਰਫਲ 1 ਹੁੰਦਾ ਹੈ। ਇਸ ਦਾ ਪੰਛੀਆਂ ਦੀ ਆਬਾਦੀ ਘਣਤਾ ਨਾਲ ਕੋਈ ਸਬੰਧ ਨਹੀਂ, ਜਿਸ ਲਈ ਪ੍ਰਤੀ ਇਕਾਈ ਖੇਤਰਫਲ ਵਿਅਕਤੀਗਤ ਪੰਛੀਆਂ ਦੀ ਗਿਣਤੀ ਚਾਹੀਦੀ ਹੋਵੇਗੀ।

ਘਣਤਾ ਪਲਾਟਾਂ ਨਾਲ ਕੰਮ ਕਰਨ ਲਈ, ਇੱਕ ਨਵੀਂ ਪਲਾਟਿੰਗ ਲਾਇਬ੍ਰੇਰੀ ਨਾਲ ਜਾਣ-ਪਛਾਣ ਕਰੋ, [Seaborn](https://seaborn.pydata.org/generated/seaborn.kdeplot.html). 

Seaborn ਲੋਡ ਕਰਨ ਤੋਂ ਬਾਅਦ, ਇੱਕ ਬੁਨਿਆਦੀ ਘਣਤਾ ਪਲਾਟ ਅਜ਼ਮਾਓ:

```python
import seaborn as sns
import matplotlib.pyplot as plt
sns.kdeplot(filteredBirds['MinWingspan'])
plt.show()
```

![ਘਣਤਾ ਪਲਾਟ](../../../../translated_images/pa/density1.8801043bd4af2567.webp)

ਵਕਰ ਹਿਸਟੋਗ੍ਰਾਮ ਵਾਲੇ ਉਹੀ ਘੱਟੋ-ਘੱਟ ਖੰਭ-ਫੈਲਾਅ ਦੇ ਮੁੱਲਾਂ ਦਾ ਸਾਰ ਦਿੰਦੀ ਹੈ, ਪਰ ਇਸ ਦੀ ਉਚਾਈ ਦੀ ਸਿੱਧੀ ਤੁਲਨਾ ਗਿਣਤੀ ਵਾਲੇ ਬਾਰ ਨਾਲ ਨਹੀਂ ਕੀਤੀ ਜਾ ਸਕਦੀ। ਜਿਵੇਂ [Seaborn ਦਾ ਦਸਤਾਵੇਜ਼](https://seaborn.pydata.org/generated/seaborn.kdeplot.html) ਸਮਝਾਉਂਦਾ ਹੈ, ਮੁਲਾਇਮ ਕਰਨਾ ਬਣਤਰ ਨੂੰ ਲੁਕਾ ਸਕਦਾ ਹੈ ਜਾਂ ਵੈਧ ਹੱਦਾਂ ਤੋਂ ਪਾਰ ਤੱਕ ਫੈਲ ਸਕਦਾ ਹੈ। ਅਸਧਾਰਨ ਨਿਰੀਖਣ ਡੇਟਾ ਦੀ ਜਾਂਚ ਕਰਨ ਦਾ ਕਾਰਨ ਹਨ, ਉਨ੍ਹਾਂ ਨੂੰ ਆਪਣੇ ਆਪ ਹਟਾਉਣ ਦਾ ਨਹੀਂ।

ਹੁਣ ਵੱਧ ਤੋਂ ਵੱਧ ਸਰੀਰਕ ਭਾਰ ਦੀ ਵੰਡ ਦਾ ਅਨੁਮਾਨ ਲਗਾਓ। ਇਹ ਮੂਲ ਨਿਰੀਖਣਾਂ ਤੋਂ ਘਣਤਾ ਦਾ ਅਨੁਮਾਨ ਲਗਾਉਂਦਾ ਹੈ; ਇਹ ਮੌਜੂਦਾ ਹਿਸਟੋਗ੍ਰਾਮ ਦੀਆਂ ਉਚਾਈਆਂ ਨੂੰ ਮੁਲਾਇਮ ਨਹੀਂ ਕਰਦਾ:

```python
sns.kdeplot(filteredBirds['MaxBodyMass'])
plt.show()
```

![ਸਰੀਰਕ ਭਾਰ ਦੀ ਘੱਟ ਮੁਲਾਇਮ ਰੇਖਾ](../../../../translated_images/pa/density2.8e7647257060ff54.webp)

ਇਹ **ਬੈਂਡਵਿਡਥ** ਮੁਲਾਇਮ ਕਰਨ ਦੀ ਮਾਤਰਾ ਨਿਯੰਤਰਿਤ ਕਰਦੀ ਹੈ। ਛੋਟਾ ਮੁੱਲ `bw_adjust` ਹੋਰ ਸਥਾਨਕ ਫ਼ਰਕ ਦਿਖਾਉਂਦਾ ਹੈ; ਵੱਡਾ ਮੁੱਲ ਹੋਰ ਮੁਲਾਇਮ ਕਰਦਾ ਹੈ। ਕੋਈ ਵੀ ਸੈਟਿੰਗ ਆਪਣੇ ਆਪ ਵਧੇਰੇ ਸਟੀਕ ਨਹੀਂ ਹੁੰਦੀ:

```python
sns.kdeplot(filteredBirds['MaxBodyMass'], bw_adjust=.2)
plt.show()
```

![ਸਰੀਰਕ ਭਾਰ ਦੀ ਹੋਰ ਘੱਟ ਮੁਲਾਇਮ ਰੇਖਾ](../../../../translated_images/pa/density3.84ae27da82f31e6b.webp)

✅ ਇਸ ਕਿਸਮ ਦੇ ਪਲਾਟ ਲਈ ਉਪਲਬਧ ਪੈਰਾਮੀਟਰਾਂ ਬਾਰੇ ਪੜ੍ਹੋ ਅਤੇ ਪ੍ਰਯੋਗ ਕਰੋ!

ਜੀਵ-ਵਿਗਿਆਨਕ ਕ੍ਰਮ ਅਨੁਸਾਰ ਸਰੀਰਕ ਭਾਰ ਦੀਆਂ ਵੰਡਾਂ ਦੀ ਤੁਲਨਾ ਕਰੋ। `common_norm=False`, ਨਾਲ ਹਰ ਸਮੂਹ ਦੀ ਵਕਰ ਦਾ ਖੇਤਰਫਲ 1 ਹੁੰਦਾ ਹੈ, ਇਸ ਲਈ ਤੁਸੀਂ ਸਮੂਹਾਂ ਦੇ ਆਕਾਰ ਦੀ ਥਾਂ ਉਨ੍ਹਾਂ ਦੀਆਂ ਬਣਤਰਾਂ ਦੀ ਤੁਲਨਾ ਕਰਦੇ ਹੋ। ਹਰ ਵਕਰ ਦੇ ਪਿੱਛੇ ਕਿੰਨਾ ਡੇਟਾ ਹੈ, ਇਹ ਦਿਖਾਉਣ ਲਈ ਪਲਾਟ ਦੇ ਨਾਲ ਗਿਣਤੀ ਦੀ ਸਾਰਣੀ ਰੱਖੋ:

```python
sns.kdeplot(
   data=filteredBirds.groupby('Order').filter(
       lambda group: len(group) >= 5 and group.MaxBodyMass.nunique() > 1),
   x="MaxBodyMass", hue="Order",
   fill=True, common_norm=False, palette="crest",
   alpha=.5, linewidth=0,
)
```

![ਹਰ ਕ੍ਰਮ ਲਈ ਸਰੀਰਕ ਭਾਰ](../../../../translated_images/pa/density4.e9d6c033f15c500f.webp)

ਤੁਸੀਂ ਦੋ ਵੇਰੀਏਬਲਾਂ ਦੀ ਵੀ ਤੁਲਨਾ ਕਰ ਸਕਦੇ ਹੋ। ਇੱਕ ਕਰਨਲ ਘਣਤਾ ਅਨੁਮਾਨ (KDE) ਲਈ ਕਾਫ਼ੀ ਵੱਖ-ਵੱਖ ਨਿਰੀਖਣ ਚਾਹੀਦੇ ਹਨ। ਸਾਰੀਆਂ ਪ੍ਰਜਾਤੀਆਂ ਨੂੰ ਬਿੰਦੂਆਂ ਵਜੋਂ ਰੱਖੋ, ਪਰ ਘਣਤਾ ਦਾ ਅਨੁਮਾਨ ਸਿਰਫ਼ ਉਨ੍ਹਾਂ ਸਮੂਹਾਂ ਲਈ ਲਗਾਓ ਜਿਨ੍ਹਾਂ ਵਿੱਚ ਘੱਟੋ-ਘੱਟ ਪੰਜ ਨਿਰੀਖਣ ਅਤੇ ਗੈਰ-ਸਿੰਗੁਲਰ ਕੋਵੇਰੀਅੰਸ ਹੋਵੇ (ਦੋਵੇਂ ਦਿਸ਼ਾਵਾਂ ਵਿੱਚ ਵੱਖਰਾਪਣ)। ਇਹ ਸਿੱਖਿਆ ਲਈ ਵਰਤੀ ਜਾਣ ਵਾਲੀ ਸਾਵਧਾਨੀ ਅੰਕੜਾਤਮਕ ਭਰੋਸੇਯੋਗਤਾ ਦੀ ਗਾਰੰਟੀ ਨਹੀਂ ਹੈ।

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

![ਇੱਕ-ਦੂਜੇ ਉੱਤੇ ਬਣਾਈਆਂ ਕਈ ਘਣਤਾਵਾਂ](../../../../translated_images/pa/multi.56548caa9eae8d0f.webp)

ਅਸੁਰੱਖਿਅਤ ਸ਼੍ਰੇਣੀ ਦੇ ਤਿੰਨ ਨਿਰੀਖਣ ਅਤੇ ਖ਼ਤਰੇ ਹੇਠ ਸ਼੍ਰੇਣੀ ਦਾ ਇਕੱਲਾ ਨਿਰੀਖਣ ਗੈਰ-ਭਰੋਸੇਯੋਗ ਘਣਤਾ ਰੂਪ-ਰੇਖਾਵਾਂ ਦੀ ਥਾਂ ਬਿੰਦੂਆਂ ਵਜੋਂ ਦਿਖਾਈ ਦਿੰਦੇ ਹਨ। ਇਸ ਦੀ ਵਿਆਖਿਆ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ ਜਾਂਚ ਕਰੋ ਕਿ ਕੀ ਵੱਡਾ ਨਮੂਨਾ ਇਸ ਦਿਖਾਈ ਦੇਣ ਵਾਲੇ ਸਮੂਹਬੱਧ ਰੂਪ ਦੀ ਪੁਸ਼ਟੀ ਕਰੇਗਾ।

## 🚀 ਚੁਣੌਤੀ

ਕਿਸੇ ਹੋਰ ਖੇਤਰ ਵਿੱਚ ਵਰਤੇ ਜਾਂਦੇ ਹਿਸਟੋਗ੍ਰਾਮਾਂ ਦੀਆਂ ਉਦਾਹਰਨਾਂ ਲੱਭੋ। ਕਿਹੜਾ ਮਾਪ ਪਲਾਟ ਕੀਤਾ ਗਿਆ ਹੈ, ਹਰ ਬਿਨ ਕੀ ਗਿਣਦਾ ਹੈ ਅਤੇ ਬਿਨ ਦੀ ਚੌੜਾਈ ਕਹਾਣੀ ਨੂੰ ਕਿਵੇਂ ਪ੍ਰਭਾਵਿਤ ਕਰਦੀ ਹੈ? ਹੋਰ ਗੁੰਝਲਦਾਰ ਚਾਰਟ ਆਪਣੇ ਆਪ ਵਧੇਰੇ ਲਾਭਦਾਇਕ ਨਹੀਂ ਹੁੰਦਾ।

## [ਪਾਠ ਤੋਂ ਬਾਅਦ ਦੀ ਕਵਿਜ਼](https://ff-quizzes.netlify.app/en/ds/quiz/19)

## ਦੁਹਰਾਈ ਅਤੇ ਸਵੈ-ਅਧਿਐਨ

ਇਸ ਪਾਠ ਵਿੱਚ, ਤੁਸੀਂ Matplotlib ਵਰਤਿਆ ਅਤੇ ਹੋਰ ਉੱਨਤ ਚਾਰਟ ਦਿਖਾਉਣ ਲਈ Seaborn ਨਾਲ ਕੰਮ ਕਰਨਾ ਸ਼ੁਰੂ ਕੀਤਾ। `kdeplot` Seaborn ਵਿੱਚ, "ਇੱਕ ਜਾਂ ਵੱਧ ਮਾਪਾਂ ਵਿੱਚ ਲਗਾਤਾਰ ਸੰਭਾਵਨਾ ਘਣਤਾ ਵਕਰ" ਬਾਰੇ ਖੋਜ ਕਰੋ। ਪੜ੍ਹੋ [ਦਸਤਾਵੇਜ਼](https://seaborn.pydata.org/generated/seaborn.kdeplot.html) ਇਹ ਸਮਝਣ ਲਈ ਕਿ ਇਹ ਕਿਵੇਂ ਕੰਮ ਕਰਦਾ ਹੈ।

## ਅਸਾਈਨਮੈਂਟ

[ਆਪਣੇ ਹੁਨਰ ਲਾਗੂ ਕਰੋ](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->