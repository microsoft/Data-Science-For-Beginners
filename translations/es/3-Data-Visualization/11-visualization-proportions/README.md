# Visualización de proporciones

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/es/11-Visualizing-Proportions.3e82f24af94d206e.webp)|
|:---:|
|Visualización de proporciones - _Apunte visual de [@nitya](https://twitter.com/nitya)_ |

En esta lección, visualizarás **proporciones**: recuentos de categorías divididos por el número total de observaciones. El conjunto de datos de hongos Agaricus/Lepiota contiene 8.124 muestras hipotéticas con 23 columnas. El número de filas no es un recuento de especies distintas ni una estimación de su abundancia en la naturaleza.

Estas muestras son para aprender análisis de datos, no para decidir si un hongo real es seguro para comer. Compararás tres formas de mostrar partes de un todo:

- Gráficos circulares 🥧
- Gráficos de anillo 🍩
- Gráficos de waffle 🧇

> 💡 Usa los ejemplos de Matplotlib y PyWaffle de esta lección para explorar el conjunto de datos de hongos. El repositorio de [Charticulator](https://github.com/microsoft/charticulator) de Microsoft está archivado; sus tutoriales históricos no son una ruta de aprendizaje obligatoria ni mantenida.

## [Cuestionario previo a la lección](https://ff-quizzes.netlify.app/en/ds/quiz/20)

## Conoce tus hongos 🍄

Los hongos son muy interesantes. Importemos un conjunto de datos para estudiarlos:

```python
import pandas as pd
import matplotlib.pyplot as plt
mushrooms = pd.read_csv('../../data/mushrooms.csv')
mushrooms.head()
```

Se imprime una tabla con datos muy útiles para el análisis:


| class     | cap-shape | cap-surface | cap-color | bruises | odor    | gill-attachment | gill-spacing | gill-size | gill-color | stalk-shape | stalk-root | stalk-surface-above-ring | stalk-surface-below-ring | stalk-color-above-ring | stalk-color-below-ring | veil-type | veil-color | ring-number | ring-type | spore-print-color | population | habitat |
| --------- | --------- | ----------- | --------- | ------- | ------- | --------------- | ------------ | --------- | ---------- | ----------- | ---------- | ------------------------ | ------------------------ | ---------------------- | ---------------------- | --------- | ---------- | ----------- | --------- | ----------------- | ---------- | ------- |
| Poisonous | Convex    | Smooth      | Brown     | Bruises | Pungent | Free            | Close        | Narrow    | Black      | Enlarging   | Equal      | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Black             | Scattered  | Urban   |
| Edible    | Convex    | Smooth      | Yellow    | Bruises | Almond  | Free            | Close        | Broad     | Black      | Enlarging   | Club       | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Brown             | Numerous   | Grasses |
| Edible    | Bell      | Smooth      | White     | Bruises | Anise   | Free            | Close        | Broad     | Brown      | Enlarging   | Club       | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Brown             | Numerous   | Meadows |
| Poisonous | Convex    | Scaly       | White     | Bruises | Pungent | Free            | Close        | Narrow    | Brown      | Enlarging   | Equal      | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Black             | Scattered  | Urban   |

Las columnas describen categorías mediante texto. Para representar proporciones, cuenta las filas de cada categoría; no hace falta asignar números arbitrarios a los nombres de las categorías. En el perfil didáctico del curso con pandas 2.3, estas columnas de texto usan el `object` dtype (tipo de dato):

```python
print(mushrooms.select_dtypes(["object"]).columns)
```

El resultado es:

```output
Index(['class', 'cap-shape', 'cap-surface', 'cap-color', 'bruises', 'odor',
       'gill-attachment', 'gill-spacing', 'gill-size', 'gill-color',
       'stalk-shape', 'stalk-root', 'stalk-surface-above-ring',
       'stalk-surface-below-ring', 'stalk-color-above-ring',
       'stalk-color-below-ring', 'veil-type', 'veil-color', 'ring-number',
       'ring-type', 'spore-print-color', 'population', 'habitat'],
      dtype='object')
```

Las versiones más recientes de pandas pueden inferir un tipo string específico, por lo que la lista anterior puede variar. La siguiente conversión opcional cambia las columnas de texto detectadas al `category` dtype de pandas; los pasos de recuento funcionan tanto con columnas de texto como categóricas.

```python
cols = mushrooms.select_dtypes(["object"]).columns
mushrooms[cols] = mushrooms[cols].astype('category')
```

```python
edibleclass=mushrooms.groupby('class', observed=True).count()
edibleclass
```

`edibleclass` es un nuevo resumen agrupado por la clase comestible y/la clase venenosa; las filas originales de `mushrooms` siguen disponibles. `count()` cuenta las entradas no faltantes de cada columna. En este caso, esos recuentos coinciden porque las columnas usadas para estos gráficos no tienen valores faltantes.


| Clase | Recuento de muestras | Proporción de 8.124 muestras |
| --- | ---: | ---: |
| Comestibles | 4,208 | 51.8% |
| Venenosos | 3,916 | 48.2% |

Esta tabla compacta resume los recuentos que se usan a continuación. La columna de origen `population` contiene etiquetas de categoría como «Scattered»; `edibleclass['population']` contiene el **recuento de entradas no faltantes**, no una población de hongos medida.

Si sigues el orden presentado en esta tabla para crear las etiquetas de categoría de clase, puedes hacer un gráfico circular:

## Gráficos circulares!

Un **gráfico circular** divide un círculo en sectores proporcionales a los recuentos. Usa categorías que sean mutuamente excluyentes y que, en conjunto, constituyan el todo indicado. Mantén una tabla de recuentos junto al gráfico para que los lectores no tengan que estimar los valores según el ángulo de los sectores.

```python
labels=edibleclass.index
plt.pie(edibleclass['population'],labels=labels,autopct='%.1f %%')
plt.title('Edible?')
plt.show()
```

¡Voilà! Un gráfico circular que muestra las proporciones de estos datos según estas dos clases de hongos. Es muy importante que el orden de las etiquetas sea correcto, sobre todo en este caso, así que asegúrate de verificar el orden con el que se construye la matriz de etiquetas!

![gráfico circular](../../../../translated_images/es/pie1-wb.e201f2fcc3354131.webp)

## Gráficos de anillo!

Una variante algo más interesante visualmente del gráfico circular es el gráfico de anillo, que es un gráfico circular con un agujero en el centro. Veamos nuestros datos con este método.

Observa los distintos hábitats donde crecen los hongos:

```python
habitat=mushrooms.groupby('habitat', observed=True).count()
habitat
```

Aquí, agrupas los datos por hábitat. Hay 7 enumerados, así que úsalos como etiquetas para el gráfico de anillo:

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

![gráfico de anillo](../../../../translated_images/es/donut-wb.be3c12a22712302b.webp)

Este código añade un círculo blanco sobre el centro del gráfico circular. Cambia `0.40` para ajustar el radio del agujero, no las proporciones subyacentes. Para siete categorías, un gráfico de barras horizontal con etiquetas suele facilitar más la comparación que los sectores.

Los gráficos de anillo se pueden modificar de varias maneras para cambiar las etiquetas. En particular, se pueden resaltar para mejorar la legibilidad. Obtén más información en la [documentación](https://matplotlib.org/stable/gallery/pie_and_polar_charts/pie_and_donut_labels.html?highlight=donut).

Ahora que sabes cómo agrupar los datos y mostrarlos en un gráfico circular o de anillo, puedes explorar otros tipos de gráficos. Prueba un gráfico de waffle, que es simplemente otra forma de explorar cantidades.

## Gráficos de waffle!

Un gráfico de «waffle» muestra proporciones como una cuadrícula de cuadrados. Usa [PyWaffle](https://pywaffle.readthedocs.io/) del [entorno compartido del curso](../../INSTALLATION.md); prepáralo antes de abrir el cuaderno en lugar de instalar paquetes dentro de las celdas de análisis.

Selecciona un segmento de tus datos para agruparlo:

```python
capcolor=mushrooms.groupby('cap-color', observed=True).count()
capcolor
```

Crea un gráfico de waffle generando etiquetas y agrupando luego tus datos:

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

Cada una de las 1.000 casillas representa aproximadamente el 0,1 % de las observaciones. Redondear hacia abajo las cuotas exactas y asignar las casillas restantes a los mayores residuos fraccionarios mantiene el total exactamente en 1.000; cada categoría difiere de su proporción exacta en menos de una casilla. Las etiquetas y los colores siguen el mismo índice de categoría, por lo que no pueden desincronizarse inadvertidamente. Estas muestras hipotéticas son para el análisis, nunca para orientar sobre la comestibilidad de los hongos.

![gráfico de waffle](../../../../translated_images/es/waffle.5455dbae4ccf17d5.webp)

✅ PyWaffle también admite iconos de los recursos Font Awesome incluidos; los iconos disponibles dependen de la versión instalada. Si pruebas los iconos, mantén su tamaño uniforme y muestra los recuentos o porcentajes en texto, en lugar de depender únicamente del color.

Has practicado tres formas de mostrar partes de un todo. Antes de elegir una, comprueba que las categorías no se superpongan y que sus recuentos sumen el total indicado. Mantén disponibles los recuentos exactos y usa un gráfico de barras cuando las comparaciones precisas sean más importantes que mostrar las partes de un todo.

## 🚀 Reto

Usa Matplotlib para comparar los mismos recuentos de categorías en un gráfico circular y uno de barras. Mantén uniformes las etiquetas y los colores de las categorías, y explica cuál de los gráficos permite comparar más fácilmente las diferencias pequeñas.

## [Cuestionario posterior a la lección](https://ff-quizzes.netlify.app/en/ds/quiz/21)

## Repaso y estudio autónomo

A veces no es evidente cuándo conviene usar un gráfico circular, de anillo o de waffle. Aquí tienes algunos artículos sobre el tema:

https://www.beautiful.ai/blog/battle-of-the-charts-pie-chart-vs-donut-chart

https://medium.com/@hypsypops/pie-chart-vs-donut-chart-showdown-in-the-ring-5d24fd86a9ce

https://www.mit.edu/~mbarker/formula1/f1help/11-ch-c6.htm

https://medium.datadriveninvestor.com/data-visualization-done-the-right-way-with-tableau-waffle-chart-fdf2a19be402

Investiga un poco para encontrar más información sobre esta decisión difícil.

## Tarea

[Pruébalo en Excel](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->