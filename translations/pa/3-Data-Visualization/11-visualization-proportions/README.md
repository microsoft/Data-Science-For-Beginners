# ਅਨੁਪਾਤਾਂ ਨੂੰ ਦ੍ਰਿਸ਼ਮਾਨ ਕਰਨਾ

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/pa/11-Visualizing-Proportions.3e82f24af94d206e.webp)|
|:---:|
|ਅਨੁਪਾਤਾਂ ਨੂੰ ਦ੍ਰਿਸ਼ਮਾਨ ਕਰਨਾ - _ਸਕੇਚਨੋਟ ਬਣਾਇਆ [@nitya](https://twitter.com/nitya)_ |

ਇਸ ਪਾਠ ਵਿੱਚ, ਤੁਸੀਂ ਦ੍ਰਿਸ਼ਮਾਨ ਕਰੋਗੇ **ਅਨੁਪਾਤਾਂ**: ਸ਼੍ਰੇਣੀ ਦੀਆਂ ਗਿਣਤੀਆਂ ਨੂੰ ਕੁੱਲ ਨਿਰੀਖਣਾਂ ਦੀ ਗਿਣਤੀ ਨਾਲ ਭਾਗ ਦੇ ਕੇ। Agaricus/Lepiota ਮਸ਼ਰੂਮ ਡੇਟਾਸੈੱਟ ਵਿੱਚ 23 ਕਾਲਮਾਂ ਵਾਲੇ 8,124 ਕਾਲਪਨਿਕ ਨਮੂਨੇ ਹਨ। ਕਤਾਰਾਂ ਦੀ ਗਿਣਤੀ ਵੱਖ-ਵੱਖ ਪ੍ਰਜਾਤੀਆਂ ਦੀ ਗਿਣਤੀ ਜਾਂ ਕੁਦਰਤ ਵਿੱਚ ਉਨ੍ਹਾਂ ਦੀ ਭਰਮਾਰ ਦਾ ਅੰਦਾਜ਼ਾ ਨਹੀਂ ਹੈ।

ਇਹ ਨਮੂਨੇ ਡੇਟਾ ਵਿਸ਼ਲੇਸ਼ਣ ਸਿੱਖਣ ਲਈ ਹਨ, ਨਾ ਕਿ ਇਹ ਫ਼ੈਸਲਾ ਕਰਨ ਲਈ ਕਿ ਅਸਲ ਮਸ਼ਰੂਮ ਖਾਣ ਲਈ ਸੁਰੱਖਿਅਤ ਹੈ ਜਾਂ ਨਹੀਂ। ਤੁਸੀਂ ਸਮੂਹ ਦੇ ਹਿੱਸਿਆਂ ਨੂੰ ਦਰਸਾਉਣ ਦੇ ਤਿੰਨ ਤਰੀਕਿਆਂ ਦੀ ਤੁਲਨਾ ਕਰੋਗੇ:

- ਪਾਈ ਚਾਰਟ 🥧
- ਡੋਨਟ ਚਾਰਟ 🍩
- ਵੈਫ਼ਲ ਚਾਰਟ 🧇

> 💡 ਮਸ਼ਰੂਮ ਡੇਟਾਸੈੱਟ ਦੀ ਪੜਚੋਲ ਕਰਨ ਲਈ ਇਸ ਪਾਠ ਵਿੱਚ Matplotlib ਅਤੇ PyWaffle ਦੀਆਂ ਉਦਾਹਰਨਾਂ ਵਰਤੋ। Microsoft ਦਾ [Charticulator ਰਿਪੋਜ਼ਟਰੀ](https://github.com/microsoft/charticulator) ਆਰਕਾਈਵ ਕੀਤਾ ਗਿਆ ਹੈ; ਇਸ ਦੇ ਪੁਰਾਣੇ ਟਿਊਟੋਰਿਅਲ ਲਾਜ਼ਮੀ ਜਾਂ ਸੰਭਾਲੇ ਜਾ ਰਹੇ ਸਿੱਖਣ-ਮਾਰਗ ਨਹੀਂ ਹਨ।

## [ਪਾਠ-ਪੂਰਵ ਕਵਿਜ਼](https://ff-quizzes.netlify.app/en/ds/quiz/20)

## ਆਪਣੇ ਮਸ਼ਰੂਮਾਂ ਨੂੰ ਜਾਣੋ 🍄

ਮਸ਼ਰੂਮ ਬਹੁਤ ਦਿਲਚਸਪ ਹੁੰਦੇ ਹਨ। ਆਓ, ਉਨ੍ਹਾਂ ਦਾ ਅਧਿਐਨ ਕਰਨ ਲਈ ਇੱਕ ਡੇਟਾਸੈੱਟ ਆਯਾਤ ਕਰੀਏ:

```python
import pandas as pd
import matplotlib.pyplot as plt
mushrooms = pd.read_csv('../../data/mushrooms.csv')
mushrooms.head()
```

ਵਿਸ਼ਲੇਸ਼ਣ ਲਈ ਕੁਝ ਵਧੀਆ ਡੇਟਾ ਵਾਲੀ ਇੱਕ ਸਾਰਣੀ ਛਾਪੀ ਜਾਂਦੀ ਹੈ:


| class     | cap-shape | cap-surface | cap-color | bruises | odor    | gill-attachment | gill-spacing | gill-size | gill-color | stalk-shape | stalk-root | stalk-surface-above-ring | stalk-surface-below-ring | stalk-color-above-ring | stalk-color-below-ring | veil-type | veil-color | ring-number | ring-type | spore-print-color | population | habitat |
| --------- | --------- | ----------- | --------- | ------- | ------- | --------------- | ------------ | --------- | ---------- | ----------- | ---------- | ------------------------ | ------------------------ | ---------------------- | ---------------------- | --------- | ---------- | ----------- | --------- | ----------------- | ---------- | ------- |
| Poisonous | Convex    | Smooth      | Brown     | Bruises | Pungent | Free            | Close        | Narrow    | Black      | Enlarging   | Equal      | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Black             | Scattered  | Urban   |
| Edible    | Convex    | Smooth      | Yellow    | Bruises | Almond  | Free            | Close        | Broad     | Black      | Enlarging   | Club       | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Brown             | Numerous   | Grasses |
| Edible    | Bell      | Smooth      | White     | Bruises | Anise   | Free            | Close        | Broad     | Brown      | Enlarging   | Club       | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Brown             | Numerous   | Meadows |
| Poisonous | Convex    | Scaly       | White     | Bruises | Pungent | Free            | Close        | Narrow    | Brown      | Enlarging   | Equal      | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Black             | Scattered  | Urban   |

ਕਾਲਮ ਸ਼੍ਰੇਣੀਆਂ ਨੂੰ ਲਿਖਤ ਰੂਪ ਵਿੱਚ ਦਰਸਾਉਂਦੇ ਹਨ। ਅਨੁਪਾਤ ਦਰਸਾਉਣ ਲਈ, ਹਰ ਸ਼੍ਰੇਣੀ ਦੀਆਂ ਕਤਾਰਾਂ ਗਿਣੋ; ਸ਼੍ਰੇਣੀ ਦੇ ਨਾਵਾਂ ਨੂੰ ਮਨਮਾਨੇ ਅੰਕ ਦੇਣ ਦੀ ਲੋੜ ਨਹੀਂ। ਕੋਰਸ ਦੇ pandas 2.3 ਸਿੱਖਿਆ ਪ੍ਰੋਫ਼ਾਈਲ ਵਿੱਚ, ਇਹ ਲਿਖਤ ਕਾਲਮ ਇਹ `object` dtype (ਡੇਟਾ ਕਿਸਮ):

```python
print(mushrooms.select_dtypes(["object"]).columns)
```

ਨਤੀਜਾ ਇਹ ਹੈ:

```output
Index(['class', 'cap-shape', 'cap-surface', 'cap-color', 'bruises', 'odor',
       'gill-attachment', 'gill-spacing', 'gill-size', 'gill-color',
       'stalk-shape', 'stalk-root', 'stalk-surface-above-ring',
       'stalk-surface-below-ring', 'stalk-color-above-ring',
       'stalk-color-below-ring', 'veil-type', 'veil-color', 'ring-number',
       'ring-type', 'spore-print-color', 'population', 'habitat'],
      dtype='object')
```

pandas ਦੇ ਨਵੇਂ ਸੰਸਕਰਣ ਇਸ ਦੀ ਥਾਂ ਇੱਕ ਸਮਰਪਿਤ string dtype ਦਾ ਅਨੁਮਾਨ ਲਗਾ ਸਕਦੇ ਹਨ, ਇਸ ਲਈ ਉੱਪਰਲੀ ਸੂਚੀ ਵੱਖਰੀ ਹੋ ਸਕਦੀ ਹੈ। ਹੇਠਾਂ ਦਿੱਤਾ ਵਿਕਲਪਿਕ ਰੂਪਾਂਤਰਨ ਪਛਾਣੇ ਗਏ ਲਿਖਤ ਕਾਲਮਾਂ ਨੂੰ pandas ਦੇ `category` dtype ਵਿੱਚ ਬਦਲਦਾ ਹੈ; ਗਿਣਤੀ ਦੇ ਕਦਮ ਲਿਖਤ ਜਾਂ ਸ਼੍ਰੇਣੀਬੱਧ ਕਾਲਮਾਂ, ਦੋਹਾਂ ਨਾਲ ਕੰਮ ਕਰਦੇ ਹਨ।

```python
cols = mushrooms.select_dtypes(["object"]).columns
mushrooms[cols] = mushrooms[cols].astype('category')
```

```python
edibleclass=mushrooms.groupby('class', observed=True).count()
edibleclass
```

`edibleclass` ਖਾਣਯੋਗ/ਜ਼ਹਿਰੀਲੀ ਸ਼੍ਰੇਣੀ ਅਨੁਸਾਰ ਸਮੂਹਬੱਧ ਇੱਕ ਨਵਾਂ ਸਾਰ ਹੈ; ਮੂਲ ਕਤਾਰਾਂ `mushrooms` ਵਿੱਚ ਉਪਲਬਧ ਰਹਿੰਦੀਆਂ ਹਨ। `count()` ਹਰ ਕਾਲਮ ਵਿੱਚ ਗੈਰ-ਗੁੰਮ ਐਂਟਰੀਆਂ ਗਿਣਦਾ ਹੈ। ਇੱਥੇ ਇਹ ਗਿਣਤੀਆਂ ਇੱਕੋ ਜਿਹੀਆਂ ਹਨ ਕਿਉਂਕਿ ਇਨ੍ਹਾਂ ਚਾਰਟਾਂ ਲਈ ਵਰਤੇ ਕਾਲਮਾਂ ਵਿੱਚ ਕੋਈ ਗੁੰਮ ਐਂਟਰੀ ਨਹੀਂ ਹੈ।


| ਸ਼੍ਰੇਣੀ | ਨਮੂਨਿਆਂ ਦੀ ਗਿਣਤੀ | 8,124 ਨਮੂਨਿਆਂ ਵਿੱਚ ਹਿੱਸਾ |
| --- | ---: | ---: |
| ਖਾਣਯੋਗ | 4,208 | 51.8% |
| ਜ਼ਹਿਰੀਲੇ | 3,916 | 48.2% |

ਇਹ ਸੰਖੇਪ ਸਾਰਣੀ ਹੇਠਾਂ ਵਰਤੀਆਂ ਗਿਣਤੀਆਂ ਦਾ ਸਾਰ ਦਿੰਦੀ ਹੈ। ਸਰੋਤ `population` ਕਾਲਮ ਵਿੱਚ “Scattered” ਵਰਗੇ ਸ਼੍ਰੇਣੀ ਲੇਬਲ ਹਨ; `edibleclass['population']` ਵਿੱਚ **ਗੈਰ-ਗੁੰਮ ਐਂਟਰੀਆਂ ਦੀ ਗਿਣਤੀ**, ਹੈ, ਮਸ਼ਰੂਮਾਂ ਦੀ ਮਾਪੀ ਹੋਈ ਆਬਾਦੀ ਨਹੀਂ।

ਜੇ ਤੁਸੀਂ ਇਸ ਸਾਰਣੀ ਵਿੱਚ ਦਿੱਤੇ ਕ੍ਰਮ ਅਨੁਸਾਰ ਆਪਣੀ ਸ਼੍ਰੇਣੀ ਦੇ ਲੇਬਲ ਬਣਾਉਂਦੇ ਹੋ, ਤਾਂ ਤੁਸੀਂ ਪਾਈ ਚਾਰਟ ਬਣਾ ਸਕਦੇ ਹੋ:

## ਪਾਈ ਚਾਰਟ!

ਇੱਕ **ਪਾਈ ਚਾਰਟ** ਗਿਣਤੀਆਂ ਦੇ ਅਨੁਪਾਤ ਵਿੱਚ ਇੱਕ ਚੱਕਰ ਨੂੰ ਟੁਕੜਿਆਂ ਵਿੱਚ ਵੰਡਦਾ ਹੈ। ਅਜਿਹੀਆਂ ਸ਼੍ਰੇਣੀਆਂ ਵਰਤੋ ਜੋ ਇੱਕ-ਦੂਜੇ ਨਾਲ ਨਾ ਓਵਰਲੈਪ ਕਰਨ ਅਤੇ ਮਿਲ ਕੇ ਦੱਸਿਆ ਗਿਆ ਪੂਰਾ ਸਮੂਹ ਬਣਾਉਣ। ਚਾਰਟ ਦੇ ਨਾਲ ਗਿਣਤੀਆਂ ਦੀ ਸਾਰਣੀ ਵੀ ਰੱਖੋ, ਤਾਂ ਜੋ ਪਾਠਕਾਂ ਨੂੰ ਟੁਕੜਿਆਂ ਦੇ ਕੋਣਾਂ ਤੋਂ ਮੁੱਲਾਂ ਦਾ ਅੰਦਾਜ਼ਾ ਨਾ ਲਗਾਉਣਾ ਪਵੇ।

```python
labels=edibleclass.index
plt.pie(edibleclass['population'],labels=labels,autopct='%.1f %%')
plt.title('Edible?')
plt.show()
```

ਲਓ ਜੀ, ਇਹ ਦੋ ਮਸ਼ਰੂਮ ਸ਼੍ਰੇਣੀਆਂ ਅਨੁਸਾਰ ਡੇਟਾ ਦੇ ਅਨੁਪਾਤ ਦਿਖਾਉਂਦਾ ਪਾਈ ਚਾਰਟ ਹੈ। ਲੇਬਲਾਂ ਦਾ ਕ੍ਰਮ ਸਹੀ ਰੱਖਣਾ ਬਹੁਤ ਮਹੱਤਵਪੂਰਨ ਹੈ, ਖ਼ਾਸ ਕਰਕੇ ਇੱਥੇ; ਇਸ ਲਈ ਲੇਬਲ ਐਰੇ ਬਣਾਉਣ ਵੇਲੇ ਉਸ ਦਾ ਕ੍ਰਮ ਜ਼ਰੂਰ ਜਾਂਚੋ!

![ਪਾਈ ਚਾਰਟ](../../../../translated_images/pa/pie1-wb.e201f2fcc3354131.webp)

## ਡੋਨਟ ਚਾਰਟ!

ਥੋੜ੍ਹਾ ਹੋਰ ਦਿਲਚਸਪ ਦਿਸਣ ਵਾਲਾ ਪਾਈ ਚਾਰਟ ਡੋਨਟ ਚਾਰਟ ਹੈ, ਜਿਸ ਦੇ ਵਿਚਕਾਰ ਇੱਕ ਛੇਕ ਹੁੰਦਾ ਹੈ। ਆਓ, ਇਸ ਤਰੀਕੇ ਨਾਲ ਆਪਣਾ ਡੇਟਾ ਵੇਖੀਏ।

ਮਸ਼ਰੂਮਾਂ ਦੇ ਵਧਣ ਵਾਲੇ ਵੱਖ-ਵੱਖ ਆਵਾਸਾਂ ਨੂੰ ਵੇਖੋ:

```python
habitat=mushrooms.groupby('habitat', observed=True).count()
habitat
```

ਇੱਥੇ, ਤੁਸੀਂ ਆਪਣੇ ਡੇਟਾ ਨੂੰ ਆਵਾਸ ਅਨੁਸਾਰ ਸਮੂਹਬੱਧ ਕਰ ਰਹੇ ਹੋ। ਸੂਚੀ ਵਿੱਚ 7 ਆਵਾਸ ਹਨ, ਇਸ ਲਈ ਆਪਣੇ ਡੋਨਟ ਚਾਰਟ ਲਈ ਉਨ੍ਹਾਂ ਨੂੰ ਲੇਬਲਾਂ ਵਜੋਂ ਵਰਤੋ:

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

![ਡੋਨਟ ਚਾਰਟ](../../../../translated_images/pa/donut-wb.be3c12a22712302b.webp)

ਇਹ ਕੋਡ ਪਾਈ ਦੇ ਕੇਂਦਰ ਉੱਤੇ ਇੱਕ ਚਿੱਟਾ ਚੱਕਰ ਜੋੜਦਾ ਹੈ। ਬਦਲੋ `0.40` ਛੇਕ ਦਾ ਘੇਰਾ ਅਨੁਕੂਲ ਕਰਨ ਲਈ, ਮੂਲ ਅਨੁਪਾਤ ਬਦਲਣ ਲਈ ਨਹੀਂ। ਸੱਤ ਸ਼੍ਰੇਣੀਆਂ ਲਈ, ਲੇਬਲਾਂ ਵਾਲਾ ਖਿਤਿਜੀ ਬਾਰ ਚਾਰਟ ਅਕਸਰ ਟੁਕੜਿਆਂ ਨਾਲੋਂ ਤੁਲਨਾ ਕਰਨਾ ਸੌਖਾ ਹੁੰਦਾ ਹੈ।

ਲੇਬਲ ਬਦਲਣ ਲਈ ਡੋਨਟ ਚਾਰਟਾਂ ਨੂੰ ਕਈ ਤਰੀਕਿਆਂ ਨਾਲ ਅਨੁਕੂਲ ਕੀਤਾ ਜਾ ਸਕਦਾ ਹੈ। ਖ਼ਾਸ ਤੌਰ 'ਤੇ, ਪੜ੍ਹਨਯੋਗਤਾ ਲਈ ਲੇਬਲਾਂ ਨੂੰ ਉਭਾਰਿਆ ਜਾ ਸਕਦਾ ਹੈ। ਹੋਰ ਜਾਣਨ ਲਈ ਵੇਖੋ [ਦਸਤਾਵੇਜ਼](https://matplotlib.org/stable/gallery/pie_and_polar_charts/pie_and_donut_labels.html?highlight=donut).

ਹੁਣ ਜਦੋਂ ਤੁਸੀਂ ਜਾਣਦੇ ਹੋ ਕਿ ਆਪਣੇ ਡੇਟਾ ਨੂੰ ਸਮੂਹਬੱਧ ਕਰਕੇ ਪਾਈ ਜਾਂ ਡੋਨਟ ਚਾਰਟ ਵਜੋਂ ਕਿਵੇਂ ਦਿਖਾਉਣਾ ਹੈ, ਤਾਂ ਤੁਸੀਂ ਹੋਰ ਕਿਸਮਾਂ ਦੇ ਚਾਰਟ ਵੀ ਅਜ਼ਮਾ ਸਕਦੇ ਹੋ। ਵੈਫ਼ਲ ਚਾਰਟ ਅਜ਼ਮਾਓ, ਜੋ ਮਾਤਰਾ ਦੀ ਪੜਚੋਲ ਕਰਨ ਦਾ ਇੱਕ ਹੋਰ ਤਰੀਕਾ ਹੈ।

## ਵੈਫ਼ਲ ਚਾਰਟ!

'ਵੈਫ਼ਲ' ਚਾਰਟ ਅਨੁਪਾਤਾਂ ਨੂੰ ਵਰਗਾਂ ਦੇ ਗਰਿੱਡ ਵਜੋਂ ਦਿਖਾਉਂਦਾ ਹੈ। ਵਰਤੋ [PyWaffle](https://pywaffle.readthedocs.io/) ਤੋਂ [ਸਾਂਝਾ ਕੋਰਸ ਵਾਤਾਵਰਣ](../../INSTALLATION.md); ਨੋਟਬੁੱਕ ਖੋਲ੍ਹਣ ਤੋਂ ਪਹਿਲਾਂ ਇਸ ਨੂੰ ਤਿਆਰ ਕਰੋ, ਵਿਸ਼ਲੇਸ਼ਣ ਵਾਲੇ ਸੈੱਲਾਂ ਵਿੱਚ ਪੈਕੇਜ ਇੰਸਟਾਲ ਕਰਨ ਦੀ ਬਜਾਏ।

ਸਮੂਹ ਬਣਾਉਣ ਲਈ ਆਪਣੇ ਡੇਟਾ ਦਾ ਇੱਕ ਹਿੱਸਾ ਚੁਣੋ:

```python
capcolor=mushrooms.groupby('cap-color', observed=True).count()
capcolor
```

ਲੇਬਲ ਬਣਾਕੇ ਅਤੇ ਫਿਰ ਆਪਣਾ ਡੇਟਾ ਸਮੂਹਬੱਧ ਕਰਕੇ ਵੈਫ਼ਲ ਚਾਰਟ ਬਣਾਓ:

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

1,000 ਟਾਇਲਾਂ ਵਿੱਚੋਂ ਹਰ ਇੱਕ ਨਿਰੀਖਣਾਂ ਦੇ ਲਗਭਗ 0.1% ਨੂੰ ਦਰਸਾਉਂਦੀ ਹੈ। ਸਹੀ ਕੋਟਿਆਂ ਨੂੰ ਹੇਠਾਂ ਵੱਲ ਪੂਰਨ ਅੰਕ ਬਣਾਉਣਾ ਅਤੇ ਬਾਕੀ ਟਾਇਲਾਂ ਸਭ ਤੋਂ ਵੱਡੇ ਦਸ਼ਮਲਵ ਬਾਕੀਆਂ ਨੂੰ ਦੇਣਾ, ਕੁੱਲ ਗਿਣਤੀ ਨੂੰ ਬਿਲਕੁਲ 1,000 ਰੱਖਦਾ ਹੈ; ਹਰ ਸ਼੍ਰੇਣੀ ਦਾ ਹਿੱਸਾ ਉਸ ਦੇ ਸਹੀ ਅਨੁਪਾਤ ਤੋਂ ਇੱਕ ਟਾਇਲ ਤੋਂ ਘੱਟ ਵੱਖਰਾ ਹੁੰਦਾ ਹੈ। ਲੇਬਲ ਅਤੇ ਰੰਗ ਇੱਕੋ ਸ਼੍ਰੇਣੀ-ਸੂਚਕ ਅਨੁਸਾਰ ਹੁੰਦੇ ਹਨ, ਇਸ ਲਈ ਉਹ ਚੁੱਪਚਾਪ ਇੱਕ-ਦੂਜੇ ਤੋਂ ਵੱਖ ਨਹੀਂ ਹੋ ਸਕਦੇ। ਇਹ ਕਾਲਪਨਿਕ ਨਮੂਨੇ ਵਿਸ਼ਲੇਸ਼ਣ ਲਈ ਹਨ, ਮਸ਼ਰੂਮ ਖਾਣਯੋਗਤਾ ਬਾਰੇ ਸਲਾਹ ਲਈ ਕਦੇ ਨਹੀਂ।

![ਵੈਫ਼ਲ ਚਾਰਟ](../../../../translated_images/pa/waffle.5455dbae4ccf17d5.webp)

✅ PyWaffle ਆਪਣੇ ਨਾਲ ਸ਼ਾਮਲ Font Awesome ਸਰੋਤਾਂ ਦੇ ਆਈਕਨ ਵੀ ਵਰਤ ਸਕਦਾ ਹੈ; ਉਪਲਬਧ ਆਈਕਨ ਇੰਸਟਾਲ ਕੀਤੇ ਸੰਸਕਰਣ 'ਤੇ ਨਿਰਭਰ ਕਰਦੇ ਹਨ। ਜੇ ਤੁਸੀਂ ਆਈਕਨ ਅਜ਼ਮਾਉਂਦੇ ਹੋ, ਤਾਂ ਉਨ੍ਹਾਂ ਦਾ ਆਕਾਰ ਇਕਸਾਰ ਰੱਖੋ ਅਤੇ ਸਿਰਫ਼ ਰੰਗ 'ਤੇ ਨਿਰਭਰ ਕਰਨ ਦੀ ਬਜਾਏ ਗਿਣਤੀਆਂ ਜਾਂ ਪ੍ਰਤੀਸ਼ਤ ਲਿਖਤ ਰੂਪ ਵਿੱਚ ਦਿਓ।

ਤੁਸੀਂ ਸਮੂਹ ਦੇ ਹਿੱਸਿਆਂ ਨੂੰ ਦਿਖਾਉਣ ਦੇ ਤਿੰਨ ਤਰੀਕਿਆਂ ਦਾ ਅਭਿਆਸ ਕੀਤਾ ਹੈ। ਕਿਸੇ ਇੱਕ ਨੂੰ ਚੁਣਨ ਤੋਂ ਪਹਿਲਾਂ, ਜਾਂਚੋ ਕਿ ਸ਼੍ਰੇਣੀਆਂ ਇੱਕ-ਦੂਜੇ ਨਾਲ ਓਵਰਲੈਪ ਨਹੀਂ ਕਰਦੀਆਂ ਅਤੇ ਉਨ੍ਹਾਂ ਦੀਆਂ ਗਿਣਤੀਆਂ ਦੱਸੀ ਕੁੱਲ ਗਿਣਤੀ ਦੇ ਬਰਾਬਰ ਹਨ। ਸਹੀ ਗਿਣਤੀਆਂ ਉਪਲਬਧ ਰੱਖੋ ਅਤੇ ਜਦੋਂ ਸਹੀ ਤੁਲਨਾ, ਪੂਰੇ ਦੇ ਹਿੱਸਿਆਂ ਵਾਲੇ ਦ੍ਰਿਸ਼ ਨਾਲੋਂ ਵਧੇਰੇ ਮਹੱਤਵਪੂਰਨ ਹੋਵੇ, ਤਾਂ ਬਾਰ ਚਾਰਟ ਵਰਤੋ।

## 🚀 ਚੁਣੌਤੀ

ਇੱਕੋ ਸ਼੍ਰੇਣੀ ਦੀਆਂ ਗਿਣਤੀਆਂ ਦੀ ਪਾਈ ਚਾਰਟ ਅਤੇ ਬਾਰ ਚਾਰਟ ਵਿੱਚ ਤੁਲਨਾ ਕਰਨ ਲਈ Matplotlib ਵਰਤੋ। ਸ਼੍ਰੇਣੀ ਲੇਬਲ ਅਤੇ ਰੰਗ ਇਕਸਾਰ ਰੱਖੋ, ਅਤੇ ਸਮਝਾਓ ਕਿ ਛੋਟੇ ਫ਼ਰਕਾਂ ਦੀ ਤੁਲਨਾ ਕਰਨਾ ਕਿਹੜੇ ਚਾਰਟ ਵਿੱਚ ਸੌਖਾ ਹੈ।

## [ਪਾਠ-ਉਪਰੰਤ ਕਵਿਜ਼](https://ff-quizzes.netlify.app/en/ds/quiz/21)

## ਦੁਹਰਾਈ ਅਤੇ ਸਵੈ-ਅਧਿਐਨ

ਕਈ ਵਾਰ ਇਹ ਸਪੱਸ਼ਟ ਨਹੀਂ ਹੁੰਦਾ ਕਿ ਪਾਈ, ਡੋਨਟ ਜਾਂ ਵੈਫ਼ਲ ਚਾਰਟ ਕਦੋਂ ਵਰਤਣਾ ਚਾਹੀਦਾ ਹੈ। ਇਸ ਵਿਸ਼ੇ ਬਾਰੇ ਪੜ੍ਹਨ ਲਈ ਇੱਥੇ ਕੁਝ ਲੇਖ ਹਨ:

https://www.beautiful.ai/blog/battle-of-the-charts-pie-chart-vs-donut-chart

https://medium.com/@hypsypops/pie-chart-vs-donut-chart-showdown-in-the-ring-5d24fd86a9ce

https://www.mit.edu/~mbarker/formula1/f1help/11-ch-c6.htm

https://medium.datadriveninvestor.com/data-visualization-done-the-right-way-with-tableau-waffle-chart-fdf2a19be402

ਇਸ ਔਖੇ ਫ਼ੈਸਲੇ ਬਾਰੇ ਹੋਰ ਜਾਣਕਾਰੀ ਲੱਭਣ ਲਈ ਖੋਜ ਕਰੋ।

## ਅਸਾਈਨਮੈਂਟ

[ਇਸਨੂੰ Excel ਵਿੱਚ ਅਜ਼ਮਾਓ](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->