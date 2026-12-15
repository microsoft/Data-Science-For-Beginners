# Visualización de relaciones: todo About Honey 🍯

|![ Sketchnnota de [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/es/12-Visualizing-Relationships.4466f9bd260f03dd.webp)|
|:---:|
|Visualización de relaciones - _Apunte ilustrado por [@nitya](https://twitter.com/nitya)_ |

Siguiendo con nuestros ejemplos centrados en la naturaleza, explora las relaciones entre la producción de miel, el número de colonias, el rendimiento y el precio usando un conjunto de datos derivado del [Departamento de Agricultura de los Estados Unidos](https://www.nass.usda.gov/About_NASS/index.php). Las filas describen estados y años, no variedades de miel.

Este conjunto de datos históricos tiene 626 observaciones de 44 estados de EE. UU. entre 1998 y 2012, con una fila por estado informante/y año. La cobertura varía según el año. Los precios son valores nominales en USD por libra (sin ajustar por inflación); la producción se mide en libras y el rendimiento en libras por colonia. Estas observaciones pueden mostrar asociaciones, pero no permiten establecer qué causó los cambios en la salud de las abejas ni describir las condiciones actuales.

Puedes investigar cómo varían la producción y el precio dentro de un estado, o comparar el rendimiento por colonia entre estados. El período coincide parcialmente con los informes de [trastorno de colapso de las colonias](https://npic.orst.edu/envir/ccd.html), pero este conjunto de datos no contiene medidas directas de ese trastorno, de enfermedades ni de la salud de abejas individuales.

## [Cuestionario previo a la clase](https://ff-quizzes.netlify.app/en/ds/quiz/22)

En esta lección puedes usar Seaborn, que ya has utilizado, como una buena biblioteca para visualizar las relaciones entre variables. Es especialmente interesante el uso de la `relplot` función que permite visualizar rápidamente «[relaciones estadísticas](https://seaborn.pydata.org/tutorial/relational.html?highlight=relationships)» mediante gráficos de dispersión y de líneas, lo que ayuda a los científicos de datos a comprender mejor cómo se relacionan las variables entre sí.

## Gráficos de dispersión

Usa un gráfico de dispersión para mostrar cómo ha evolucionado el precio de la miel año tras año en cada estado. Seaborn, al usar `relplot`, agrupa cómodamente los datos por estado y muestra puntos de datos tanto para datos categóricos como numéricos. 

Empecemos por importar los datos y Seaborn:

```python
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
honey = pd.read_csv('../../data/honey.csv')
honey.head()
```

Observa que los datos sobre la miel tienen varias columnas interesantes, entre ellas el año y el precio por libra. Exploremos estos datos agrupados por estado de EE. UU.:

| estado | numcol | yieldpercol | totalprod | stocks   | priceperlb | prodvalue | año |
| ----- | ------ | ----------- | --------- | -------- | ---------- | --------- | ---- |
| AL    | 16000  | 71          | 1136000   | 159000   | 0.72       | 818000    | 1998 |
| AZ    | 55000  | 60          | 3300000   | 1485000  | 0.64       | 2112000   | 1998 |
| AR    | 53000  | 65          | 3445000   | 1688000  | 0.59       | 2033000   | 1998 |
| CA    | 450000 | 83          | 37350000  | 12326000 | 0.62       | 23157000  | 1998 |
| CO    | 27000  | 72          | 1944000   | 1594000  | 0.7        | 1361000   | 1998 |


Crea un gráfico de dispersión básico para mostrar la relación entre el precio por libra de miel y el estado de EE. UU. de origen. Haz que el `y` eje tenga altura suficiente para mostrar todos los estados:

```python
sns.relplot(x="priceperlb", y="state", data=honey, height=15, aspect=.5);
```

![gráfico de dispersión 1](../../../../translated_images/es/scatter1.5e1aa5fd6706c5d1.webp)

Ahora, muestra los mismos datos con una paleta de colores miel para ver cómo evoluciona el precio a lo largo de los años. Puedes hacerlo añadiendo un parámetro «hue» para mostrar los cambios año tras año:

> ✅ Para valores ordenados, como los años, elige una paleta secuencial con una progresión clara de tonos claros a oscuros. Consulta [la guía de paletas de colores de Seaborn](https://seaborn.pydata.org/tutorial/color_palettes.html). Incluye una leyenda y una alternativa tabular; el color por sí solo no es accesible para todas las personas.

```python
sns.relplot(x="priceperlb", y="state", hue="year", palette="YlOrBr", data=honey, height=15, aspect=.5);
```

![gráfico de dispersión 2](../../../../translated_images/es/scatter2.c0041a58621ca702.webp)

Consulta los valores reales de un estado en lugar de depender únicamente de los colores. El precio nominal de Arizona es más alto al final del período que al principio, pero no aumenta todos los años:

| estado | numcol | yieldpercol | totalprod | stocks  | priceperlb | prodvalue | año |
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


Otra forma de codificar el año es usar el tamaño de los puntos en lugar del color. Los puntos más grandes representan años posteriores, no precios más altos; la posición horizontal sigue mostrando el precio. Una leyenda de tamaños ayuda a distinguir ambas codificaciones:

```python
sns.relplot(x="priceperlb", y="state", size="year", data=honey, height=15, aspect=.5);
```

Puedes ver cómo el tamaño de los puntos va aumentando gradualmente.

![gráfico de dispersión 3](../../../../translated_images/es/scatter3.3c160a3d1dcb36b3.webp)

¿Podrían los cambios en la producción ayudar a explicar los patrones de precios? Es una pregunta que hay que investigar, no una conclusión. Estos registros por sí solos no permiten distinguir entre la oferta, la demanda, la inflación, los cambios en los informes o los efectos ambientales. Empieza comparando los resúmenes anuales.

## Gráficos de líneas

Pregunta: ¿Hay un aumento claro en el precio de la miel por libra de un año a otro? La forma más sencilla de averiguarlo es crear un único gráfico de líneas:

```python
annual = honey.groupby('year', as_index=False).agg(
    mean_price=('priceperlb', 'mean'), totalprod=('totalprod', 'sum'),
    numcol=('numcol', 'sum'), states=('state', 'nunique'))
annual['yieldpercol'] = annual['totalprod'] / annual['numcol']
sns.relplot(x='year', y='mean_price', kind='line', data=annual,
            estimator=None, errorbar=None).set_axis_labels('Year', 'Mean state price (USD/lb)')
```

El precio medio estatal suele aumentar a lo largo de todo el período, pero no todos los años. Por ejemplo, sube de aproximadamente $1.37/por libra en 2002 a $1.49/por libra en 2003, y luego baja a $1.28/por libra en 2004. Además, el número de estados informantes pasa de 44 a 41 en 2004.

![gráfico de líneas 1](../../../../translated_images/es/line1.f36eb465229a3b1f.webp)

✅ Agregamos los datos explícitamente antes de graficarlos: `mean_price` es la media no ponderada de los precios de los estados informantes, no un precio nacional ponderado por la producción. `totalprod` y `numcol` son los totales de los estados informantes. `yieldpercol` es la producción total dividida entre el total de colonias (un rendimiento ponderado por colonia). `estimator=None, errorbar=None` evita una segunda agregación o una banda de confianza bootstrap. Un intervalo alrededor de la media de los estados no expresaría la incertidumbre sobre un total nacional. Consulta [el tutorial de relaciones de Seaborn](https://seaborn.pydata.org/tutorial/relational.html).

¿Aumentó o disminuyó la producción de miel de los estados informantes entre 2002 y 2003? Compara los totales anuales:

```python
sns.relplot(x='year', y='totalprod', kind='line', data=annual,
            estimator=None, errorbar=None).set_axis_labels('Year', 'Reporting-state production (lb)')
```

![gráfico de líneas 2](../../../../translated_images/es/line2.a5b3493dc01058af.webp)

La producción aumenta de 171 265 000 lb en 2002 a 181 372 000 lb en 2003, con 44 estados informantes en ambos años. Tanto la producción como el precio medio estatal subieron durante ese intervalo; una explicación sencilla como «menos producción significa un precio más alto» no describe esta comparación.

Esta comparación no identifica la causa del cambio de precio. A continuación, inspecciona las observaciones por estado para ver qué patrones quedan ocultos en los totales anuales.

## Cuadrículas de facetas

Una **cuadrícula de facetas** repite el mismo gráfico en paneles separados para distintos grupos de observaciones. Aquí, cada panel muestra un año con las mismas variables y escalas en los ejes, lo que facilita las comparaciones. Quince paneles anuales ya son muchos: evita dividir los datos por estado y por año a la vez, a menos que el resultado siga siendo fácil de interpretar.

Crea una cuadrícula de facetas siguiendo con `relplot` como recomienda [la documentación de Seaborn](https://seaborn.pydata.org/generated/seaborn.FacetGrid.html?highlight=facetgrid#seaborn.FacetGrid). 

```python
sns.relplot(
    data=honey, 
    x="yieldpercol", y="numcol",
    col="year", 
    col_wrap=3,
    kind="scatter"
    ).set_axis_labels('Yield per colony (lb)', 'Number of colonies')
```

Cada punto es una observación de un/estado y año. No unas distintos estados con una línea: no tienen una secuencia natural en este eje. Compara el rendimiento y el número de colonias de cada año, con tres facetas por fila:

![cuadrícula de facetas](../../../../translated_images/es/facet.6a34851dcd540050.webp)

Busca estados con un número de colonias o un rendimiento inusualmente altos y verifica cualquier punto de interés en la tabla. Que los paneles parezcan similares no demuestra que las condiciones no hayan cambiado.

## Gráficos de líneas con dos ejes

Un **gráfico de líneas con dos ejes** comparte un eje horizontal, pero asigna una escala vertical distinta a cada serie. La función de Matplotlib [`ax.twinx()`](https://matplotlib.org/stable/api/_as_gen/matplotlib.axes.Axes.twinx.html) permite comparar el número total de colonias con el rendimiento por colonia, que tienen unidades distintas. Lee cada línea con respecto a su propio eje etiquetado:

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

![gráficos superpuestos](../../../../translated_images/es/dual-line.a4c28ce659603fab.webp)

Los ejes dobles tienen escalas elegidas de forma independiente: los cruces no implican igualdad de valores ni causalidad. Prueba con gráficos separados y alineados verticalmente como alternativa menos ambigua. Las imágenes históricas de arriba ilustran versiones anteriores; los ejemplos ejecutables ahora muestran explícitamente los totales de los estados informantes, el rendimiento ponderado y las facetas de dispersión. Interpreta únicamente el período de 1998 a 2012 y comprueba `annual['states']` si hay cambios en la cobertura.

¡Vamos, abejas, vamos!!

🐝❤️

## 🚀 Desafío

En esta lección aprendiste un poco más sobre otros usos de los gráficos de dispersión y las cuadrículas de líneas, incluidas las cuadrículas de facetas. Ponte a prueba creando una cuadrícula de facetas con otro conjunto de datos, quizá uno que hayas usado antes de estas lecciones. Fíjate en cuánto tardas en crearla y en la importancia de tener cuidado con cuántas cuadrículas necesitas dibujar con estas técnicas.

## [Cuestionario posterior a la clase](https://ff-quizzes.netlify.app/en/ds/quiz/23)

## Repaso y estudio autónomo

Los gráficos de líneas pueden ser sencillos o bastante complejos. Lee un poco la [documentación de Seaborn](https://seaborn.pydata.org/generated/seaborn.lineplot.html) sobre las distintas formas de crearlos. Prueba a mejorar los gráficos de líneas que hiciste en esta lección con otros métodos que se describen en la documentación.

## Tarea

[Sumérgete en la colmena](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->