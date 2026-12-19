# Visualización de distribuciones

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/es/10-Visualizing-Distributions.8097fd8abd7221a1.webp)|
|:---:|
| Visualización de distribuciones - _Apunte visual de [@nitya](https://twitter.com/nitya)_ |

En la lección anterior, investigaste valores sospechosos de envergadura y comparaste las categorías de aves por longitud. Aquí explorarás cómo se distribuyen las mediciones entre las especies enumeradas. Un valor sospechoso merece investigarse; un valor atípico no es automáticamente un error.

## [Cuestionario previo a la lección](https://ff-quizzes.netlify.app/en/ds/quiz/18)

## Explora el conjunto de datos de aves

Otra forma de profundizar en los datos es observar su distribución, es decir, cómo se organizan a lo largo de un eje. Por ejemplo, quizá quieras conocer la distribución general, en este conjunto de datos, de la envergadura máxima o la masa corporal máxima de las aves de Minnesota. 

Descubramos algunos datos sobre las distribuciones de este conjunto de datos. En el archivo _notebook.ipynb_ en la raíz de la carpeta de esta lección, importa Pandas, Matplotlib y tus datos:

```python
import pandas as pd
import matplotlib.pyplot as plt
birds = pd.read_csv('../../data/birds.csv')
birds.head()
```

|      | Nombre                         | Nombre científico         | Categoría              | Orden        | Familia   | Género       | Estado de conservación | Longitud mínima | Longitud máxima | Masa corporal mínima | Masa corporal máxima | Envergadura mínima | Envergadura máxima |
| ---: | :--------------------------- | :--------------------- | :-------------------- | :----------- | :------- | :---------- | :----------------- | --------: | --------: | ----------: | ----------: | ----------: | ----------: |
|    0 | Pato silbón de vientre negro | Dendrocygna autumnalis | Patos/Gansos/Aves acuáticas | Anseriformes | Anatidae | Dendrocygna | LC                 |        47 |        56 |         652 |        1020 |          76 |          94 |
|    1 | Pato silbón canelo       | Dendrocygna bicolor    | Patos/Gansos/Aves acuáticas | Anseriformes | Anatidae | Dendrocygna | LC                 |        45 |        53 |         712 |        1050 |          85 |          93 |
|    2 | Ánsar nival                   | Anser caerulescens     | Patos/Gansos/Aves acuáticas | Anseriformes | Anatidae | Anser       | LC                 |        64 |        79 |        2050 |        4050 |         135 |         165 |
|    3 | Ánsar de Ross                 | Anser rossii           | Patos/Gansos/Aves acuáticas | Anseriformes | Anatidae | Anser       | LC                 |      57.3 |        64 |        1066 |        1567 |         113 |         116 |
|    4 | Ánsar careto grande  | Anser albifrons        | Patos/Gansos/Aves acuáticas | Anseriformes | Anatidae | Anser       | LC                 |        64 |        81 |        1930 |        3310 |         130 |         165 |


En general, puedes observar rápidamente cómo se distribuyen los datos mediante un gráfico de dispersión, como hicimos en la lección anterior:

```python
birds.plot(kind='scatter',x='MaxLength',y='Order',figsize=(12,8))

plt.title('Max Length per Order')
plt.ylabel('Order')
plt.xlabel('Max Length')

plt.show()
```

![longitud máxima por orden](../../../../translated_images/es/scatter-wb.9d98b0ed7f0388af.webp)

Cada punto representa la longitud máxima, en centímetros, de una especie, agrupada por orden biológico. Para ver cuántas especies hay en cada intervalo de una medición, usa un histograma.

## Trabajar con histogramas

Un **histograma** divide los valores numéricos en intervalos llamados **clases**, y luego cuenta las observaciones de cada intervalo. A diferencia de un gráfico de barras de categorías con nombre, su eje horizontal sigue una escala numérica. Aquí, `kind='hist'` dibuja un histograma de la masa corporal máxima; cada fila cuenta una especie, no un ave individual.

```python
birds['MaxBodyMass'].plot(kind='hist', bins=10, figsize=(12,12),
                          xlabel='Maximum body mass (g)', ylabel='Number of species')
plt.show()
```

![distribución de todo el conjunto de datos](../../../../translated_images/es/dist1-wb.0d0cac82e2974fbb.webp)

La mayoría de las especies enumeradas tienen una masa corporal máxima inferior a 2.000 g. Prueba con 30 clases en lugar de 10 para ver más detalles. La elección de las clases cambia la visualización, no las observaciones subyacentes:

```python
birds['MaxBodyMass'].plot(kind='hist', bins=30, figsize=(12,12),
                          xlabel='Maximum body mass (g)', ylabel='Number of species')
plt.show()
```

![distribución de todo el conjunto de datos con un parámetro de clases más grande](../../../../translated_images/es/dist2-wb.2c0a7a3499b2fbf5.webp)

La distribución completa está **sesgada a la derecha**: la mayoría de las observaciones se encuentran en el extremo inferior, con una larga cola hacia masas mayores. Para estudiar las especies más pequeñas, selecciona un subconjunto, pero describe claramente el filtro, porque el nuevo gráfico ya no representa a todas las especies.

Selecciona las especies cuya masa corporal máxima sea superior a 1 g e inferior a 60 g y usa 40 clases:

```python
filteredBirds = birds[(birds['MaxBodyMass'] > 1) & (birds['MaxBodyMass'] < 60)]      
filteredBirds['MaxBodyMass'].plot(kind='hist', bins=40, figsize=(12,12),
                                  xlabel='Maximum body mass (g)', ylabel='Number of species')
plt.show()     
```

![histograma filtrado](../../../../translated_images/es/dist3-wb.64b88db7f9780200.webp)

✅ Para volver a la distribución completa, representa `birds['MaxBodyMass']` en lugar de `filteredBirds['MaxBodyMass']`. Seleccionar una columna y filtrar filas son operaciones distintas.

El histograma también ofrece algunas mejoras de color y etiquetado que puedes probar:

Un **histograma 2D** divide dos ejes numéricos en clases rectangulares. El color de cada rectángulo muestra cuántas observaciones corresponden a ese par de intervalos. Compara la masa corporal máxima en gramos con la longitud máxima en centímetros:

```python
x = filteredBirds['MaxBodyMass']
y = filteredBirds['MaxLength']

fig, ax = plt.subplots(tight_layout=True)
hist = ax.hist2d(x, y)
ax.set(xlabel='Maximum body mass (g)', ylabel='Maximum length (cm)')
fig.colorbar(hist[3], ax=ax, label='Number of species')
```

La barra de colores indica el número de especies, no la intensidad de una correlación. Observa dónde se agrupan las observaciones y luego comprueba si la relación aparente se mantiene con distintas elecciones de clases.

![gráfico 2D](../../../../translated_images/es/2D-wb.ae22fdd33936507a.webp)

Los histogramas funcionan bien de forma predeterminada con datos numéricos. ¿Qué pasa si necesitas ver distribuciones según datos de texto? 

## Explora las distribuciones del conjunto de datos usando datos de texto 

Este conjunto de datos también incluye información útil sobre la categoría y el género, la especie y la familia de cada ave, así como su estado de conservación. Profundicemos en esta información sobre conservación. ¿Cómo se distribuyen las aves según su estado de conservación?

> ✅ En el conjunto de datos se utilizan varias siglas para describir el estado de conservación. Estas siglas provienen de la [Lista Roja de Categorías de la UICN](https://www.iucnredlist.org/), una organización que cataloga el estado de las especies.
> 
> - CR: En peligro crítico
> - EN: En peligro
> - EX: Extinta
> - LC: Preocupación menor
> - NT: Casi amenazada
> - VU: Vulnerable

Agrupa las envergaduras mínimas numéricas por estado de conservación. Usa los mismos límites de clase para cada grupo, de modo que las cantidades sean comparables. Aquí **apilamos** las cantidades: la altura total cuenta todas las especies de esa clase. En cambio, una **superposición**, dibuja barras transparentes unas sobre otras sin sumar sus alturas. El eje y muestra un recuento, no una envergadura ni una masa.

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

![envergadura y agrupación por estado de conservación](../../../../translated_images/es/histogram-conservation-wb.3c40450eb072c14d.webp)

La muestra filtrada contiene 179 especies LC, 10 NT, 3 VU y 1 EN; EX y CR no tienen observaciones. Por tanto, los recuentos brutos reflejan principalmente el grupo LC, y no constituyen evidencia de que la envergadura prediga el estado de conservación. Compara proporciones o aplica otros filtros antes de sacar conclusiones. La ilustración histórica anterior es anterior a la versión apilada con clases compartidas; el gráfico actual debe tener las etiquetas y los recuentos especificados en el código.

## Gráficos de densidad

Una **estimación de densidad kernel (KDE)** representa una estimación suavizada de una distribución numérica. Su eje vertical es la densidad de probabilidad, no un recuento: el área bajo una curva normalizada es 1. Esto no está relacionado con la densidad poblacional de aves, que requeriría recuentos de aves individuales por unidad de área.

Para trabajar con gráficos de densidad, familiarízate con una nueva biblioteca de gráficos, [Seaborn](https://seaborn.pydata.org/generated/seaborn.kdeplot.html). 

Carga Seaborn y prueba un gráfico de densidad básico:

```python
import seaborn as sns
import matplotlib.pyplot as plt
sns.kdeplot(filteredBirds['MinWingspan'])
plt.show()
```

![Gráfico de densidad](../../../../translated_images/es/density1.8801043bd4af2567.webp)

La curva resume los mismos valores de envergadura mínima que el histograma, pero su altura no se puede comparar directamente con la altura de una barra de recuento. Como explica la [documentación de Seaborn](https://seaborn.pydata.org/generated/seaborn.kdeplot.html) , el suavizado puede ocultar estructuras o extenderse más allá de los límites válidos. Las observaciones inusuales son motivo para investigar los datos, no para eliminarlas automáticamente.

Ahora estima la distribución de la masa corporal máxima. Esto estima la densidad a partir de las observaciones originales; no suaviza las alturas de un histograma existente:

```python
sns.kdeplot(filteredBirds['MaxBodyMass'])
plt.show()
```

![línea suavizada de masa corporal](../../../../translated_images/es/density2.8e7647257060ff54.webp)

El **ancho de banda** controla el suavizado. Un valor menor `bw_adjust` revela más variación local; un valor mayor suaviza más. Ninguna de las dos opciones es automáticamente más precisa:

```python
sns.kdeplot(filteredBirds['MaxBodyMass'], bw_adjust=.2)
plt.show()
```

![línea menos suavizada de masa corporal](../../../../translated_images/es/density3.84ae27da82f31e6b.webp)

✅ Lee sobre los parámetros disponibles para este tipo de gráfico y experimenta!

Compara las distribuciones de masa corporal por orden biológico. Con `common_norm=False`, la curva de cada grupo tiene un área de 1, por lo que comparas las formas y no el tamaño de los grupos. Incluye junto al gráfico una tabla de recuentos para mostrar cuántos datos respaldan cada curva:

```python
sns.kdeplot(
   data=filteredBirds.groupby('Order').filter(
       lambda group: len(group) >= 5 and group.MaxBodyMass.nunique() > 1),
   x="MaxBodyMass", hue="Order",
   fill=True, common_norm=False, palette="crest",
   alpha=.5, linewidth=0,
)
```

![masa corporal por orden](../../../../translated_images/es/density4.e9d6c033f15c500f.webp)

También puedes comparar dos variables. Una estimación de densidad kernel (KDE) requiere suficientes observaciones variables. Mantén todas las especies como puntos, pero estima la densidad solo para los grupos con al menos cinco observaciones y una covarianza no singular (variación en ambas direcciones). Esta salvaguarda didáctica no garantiza la fiabilidad estadística.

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

![varias densidades superpuestas](../../../../translated_images/es/multi.56548caa9eae8d0f.webp)

Las tres observaciones de especies vulnerables y la única observación de una especie en peligro siguen siendo visibles como puntos, no como contornos de densidad poco fiables. Investiga si una muestra mayor respaldaría la agrupación aparente antes de interpretarla.

## 🚀 Desafío

Busca ejemplos de histogramas utilizados en otro campo. ¿Qué medición se representa, qué cuenta cada clase y cómo afecta el ancho de clase a la interpretación? Un gráfico más complejo no es automáticamente más útil.

## [Cuestionario posterior a la lección](https://ff-quizzes.netlify.app/en/ds/quiz/19)

## Repaso y autoestudio

En esta lección, usaste Matplotlib y empezaste a trabajar con Seaborn para crear gráficos más sofisticados. Investiga `kdeplot` en Seaborn, una «curva continua de densidad de probabilidad en una o más dimensiones». Lee [la documentación](https://seaborn.pydata.org/generated/seaborn.kdeplot.html) para entender cómo funciona.

## Tarea

[Aplica tus habilidades](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->