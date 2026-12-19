# Trabajo con datos: preparación de datosion

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/es/08-DataPreparation.e3b185c37958e964.webp)|
|:---:|
|Preparación de datos - _Apunte visual de [@nitya](https://twitter.com/nitya)_ |

## [Cuestionario previo a la lección](https://ff-quizzes.netlify.app/en/ds/quiz/14)



Según su origen, los datos sin procesar pueden contener algunas inconsistencias que causarán dificultades en el análisis y el modelado. En otras palabras, estos datos pueden clasificarse como «sucios» y será necesario limpiarlos. Esta lección se centra en técnicas para limpiar y transformar los datos a fin de abordar problemas de datos ausentes, inexactos o incompletos. Los temas de esta lección utilizarán Python y la biblioteca Pandas y se [demostrarán en el cuaderno](notebook.ipynb) de este directorio.

Usa los requisitos de Python de la raíz y ejecuta desde el directorio de esta lección. El cuaderno genera intencionalmente un `TypeError` al sumar una matriz que contiene `None`; lee la explicación y luego continúa con la siguiente celda. Esta única celda está etiquetada `raises-exception` para una validación acotada. Las celdas de práctica que solo contienen comentarios y el TODO final quedan a cargo del estudiante; no son soluciones completas.

Asigna explícitamente las columnas rellenadas, por ejemplo `df['age'] = df['age'].fillna(df['age'].median())`. No uses `df['age'].fillna(..., inplace=True)`: modificar una Serie seleccionada no actualiza de forma fiable su elemento principal, en particular con Copy-on-Write de pandas. El relleno hacia delante y/hacia atrás usa `.ffill()` y `.bfill()`; utilízalos únicamente cuando el orden de las filas tenga una relación significativa.

Para los casi duplicados, `.str.strip()` solo recorta los extremos; `.str.replace(r'\s+', ' ', regex=True).str.strip()` también elimina los espacios en blanco internos repetidos. Los nombres coincidentes son candidatos para revisión, **no identificadores únicos de personas**. El cuaderno señala los candidatos y conserva los ID distintos y los registros de compra, en lugar de eliminar personas silenciosamente.

## Objetivos de aprendizaje y requisitos previos

Después de la lección 07, inspeccionarás los valores ausentes, elegirás y justificarás una estrategia de limpieza, y distinguirás un registro duplicado de un posible nombre compartido. El entorno de Python de la raíz proporciona las bibliotecas; no se necesita una cuenta de servicio. Conserva los valores originales y explica cada transformación para que otra persona pueda revisar tus decisiones.

## La importancia de limpiar los datos

- **Facilidad de uso y reutilización**: Cuando los datos están organizados y normalizados correctamente, resulta más fácil buscarlos, utilizarlos y compartirlos con otras personas.

- **Coherencia**: La ciencia de datos suele requerir trabajar con más de un conjunto de datos, que deben combinarse aunque provengan de distintas fuentes. Asegurarse de que cada conjunto de datos tenga una estandarización común garantizará que los datos sigan siendo útiles cuando se fusionen en un único conjunto.

- **Calidad del modelo**: Una limpieza adecuada puede mejorar la calidad del modelo; una imputación o eliminación injustificada también puede introducir sesgos. Ajusta el preprocesamiento aprendido solo con los datos de entrenamiento y evalúa su efecto, en lugar de suponer que cada paso de limpieza es beneficioso.

## Objetivos y estrategias habituales de limpieza

- **Explorar un conjunto de datos**: La exploración de datos, que se aborda en una [lección posterior](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/4-Data-Science-Lifecycle/15-analyzing) puede ayudarte a descubrir datos que necesitan limpiarse. Observar visualmente los valores de un conjunto de datos permite hacerse una idea de cómo serán los demás o detectar problemas que se pueden resolver. La exploración puede incluir consultas básicas, visualizaciones y muestreos.

-  **Formato**: Según el origen, los datos pueden presentar inconsistencias en su formato. Esto puede causar problemas al buscar y representar valores: pueden estar presentes en el conjunto de datos, pero no representarse correctamente en las visualizaciones ni en los resultados de las consultas. Los problemas de formato más comunes incluyen los espacios en blanco, las fechas y los tipos de datos. La resolución de los problemas de formato suele corresponder a quienes utilizan los datos. Por ejemplo, los estándares para presentar fechas y números pueden variar según el país. 

- **Duplicados**: Las filas repetidas pueden deberse a una importación duplicada accidental, a un evento repetido legítimo o a una combinación de uno a varios. Define qué representa un registro antes de eliminar nada. Comprueba los identificadores y los totales para distinguir los registros duplicados de los valores repetidos.

- **Datos ausentes**: Los datos ausentes pueden causar imprecisiones y también resultados débiles o sesgados. A veces se pueden resolver «recargando» los datos, rellenando los valores ausentes mediante cálculos y código, como Python, o simplemente eliminando el valor y los datos correspondientes. Hay muchos motivos por los que pueden faltar datos, y las medidas que se tomen para resolverlo pueden depender de cómo y por qué faltaron inicialmente. 

## Explorar la información de un DataFrame
>
> **Objetivo de aprendizaje:** Al final de esta subsección, deberías sentirte cómodo encontrando información general sobre los datos almacenados en los DataFrames de pandas.

Una vez que hayas cargado tus datos en pandas, lo más probable es que estén en un DataFrame(consulta la [lección](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/2-Working-With-Data/07-python#dataframe) anterior para obtener una descripción detallada). Sin embargo, si el conjunto de datos de tu DataFrame tiene 60 000 filas y 400 columnas, ¿por dónde empiezas para hacerte una idea de lo que tienes entre manos? Por suerte, [pandas](https://pandas.pydata.org/) proporciona herramientas prácticas para consultar rápidamente la información general de un DataFrame, además de sus primeras y últimas filas.

Para explorar esta funcionalidad, importaremos la biblioteca scikit-learn de Python y usaremos un conjunto de datos emblemático: el **conjunto de datos Iris**.

```python
import pandas as pd
from sklearn.datasets import load_iris

iris = load_iris()
iris_df = pd.DataFrame(data=iris['data'], columns=iris['feature_names'])
```

|                                        |longitud del sépalo (cm)|anchura del sépalo (cm)|longitud del pétalo (cm)|anchura del pétalo (cm)|
|----------------------------------------|-----------------|----------------|-----------------|----------------|
|0                                       |5.1              |3.5             |1.4              |0.2             |
|1                                       |4.9              |3.0             |1.4              |0.2             |
|2                                       |4.7              |3.2             |1.3              |0.2             |
|3                                       |4.6              |3.1             |1.5              |0.2             |
|4                                       |5.0              |3.6             |1.4              |0.2             |

- **DataFrame.info**: Para empezar, se usa el `info()` método para imprimir un resumen del contenido de un `DataFrame`. Veamos este conjunto de datos para comprobar qué contiene:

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

A partir de esto, sabemos que el conjunto de datos *Iris* tiene 150 entradas en cuatro columnas y ninguna entrada nula. Todos los datos se almacenan como números de punto flotante de 64 bits.

- **DataFrame.head()**: A continuación, para comprobar el contenido real del `DataFrame`, usamos el `head()` método. Veamos cómo son las primeras filas de nuestro `iris_df` :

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

- **DataFrame.tail()**: Por el contrario, para comprobar las últimas filas del `DataFrame`, usamos el `tail()` método:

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

> **Conclusión:** Con solo observar los metadatos de la información de un DataFrame, o sus primeras y últimas filas, puedes hacerte una idea inmediata del tamaño, la forma y el contenido de los datos con los que trabajas.

## Cómo manejar los datos ausentes
>
> **Objetivo de aprendizaje:** Al final de esta subsección, deberías saber cómo reemplazar o eliminar valores nulos de los DataFrames.

Muchos conjuntos de datos contienen valores ausentes. La manera de tratarlos puede afectar tanto al análisis como a las decisiones basadas en él.

Un marcador que ya has visto es `NaN`, o Not a Number (no es un número). Es un valor especial de punto flotante que pandas suele utilizar para representar una observación numérica ausente.

El marcador de valores ausentes depende del dtype: las columnas de punto flotante suelen usar `NaN`, las columnas de fecha y hora usan `NaT`, y los tipos de pandas que admiten valores nulos pueden usar `pd.NA`. Python `None` también puede aparecer en columnas de tipo object o convertirse en el marcador de valor ausente de la columna. Usa `isna()`/`notna()` en lugar de comparar directamente los valores con estos marcadores, e inspecciona el dtype antes de elegir una operación.

Explora `NaN` y `None` en el [cuaderno](notebook.ipynb)de esta lección. El ejemplo deliberado `TypeError` muestra una matriz de objetos de NumPy, no el comportamiento de todas las reducciones de pandas.

- **Detectar valores nulos**: En `pandas`, los métodos `isnull()` y `notnull()` son los métodos principales para detectar datos nulos. Ambos devuelven máscaras booleanas para los datos. Usaremos `numpy` para los valores `NaN` :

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

Observa detenidamente el resultado. Cero es un número válido, no un valor ausente. Aquí, la cadena vacía `''` también se considera un valor presente. Si la fuente usa una cadena vacía para indicar «desconocido», documenta esa convención y conviértela explícitamente en un marcador de valor ausente antes del análisis.

Ahora, hagamos lo contrario y usemos estos métodos de una manera más parecida a la que emplearás en la práctica. Puedes usar máscaras booleanas directamente como ``Series`` o como ``DataFrame`` índice, lo cual puede ser útil al trabajar con valores ausentes (o presentes) .

> **Conclusión**: Tanto los métodos `isnull()` como `notnull()` producen resultados similares cuando los usas en `DataFrame`: muestran los resultados y el índice de esos resultados, lo que te ayudará enormemente a analizar tus datos.

- **Eliminar valores nulos**: pandas puede eliminar entradas ausentes de una `Series` o filas y columnas de una `DataFrame`. El tamaño del conjunto de datos por sí solo no justifica eliminar datos: primero considera por qué faltan los valores y si eliminarlos sesgaría los resultados. Para ver la operación, vuelve a `example1`:

```python
example1 = example1.dropna()
example1
```

```text
0    0
2     
dtype: object
```

Antes de volver a asignar el resultado, `example1.dropna()` selecciona los mismos valores que `example1[example1.notnull()]`. Asignar el resultado reemplaza nuestra variable por la Serie filtrada; las etiquetas de índice restantes siguen siendo 0 y 2.

Como los `DataFrame`tienen dos dimensiones, ofrecen más opciones para eliminar datos.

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

(¿Te fijaste en que pandas convirtió dos de las columnas a números de punto flotante para admitir los valores `NaN`?)

No puedes eliminar un único valor de un `DataFrame`, así que tienes que eliminar filas o columnas enteras. Según lo que estés haciendo, quizá quieras eliminar unas u otras, y por eso pandas ofrece opciones para ambas. Dado que en la ciencia de datos las columnas suelen representar variables y las filas, observaciones, es más probable que elimines filas; la configuración predeterminada de `dropna()` elimina todas las filas que contienen valores nulos:

```python
example2.dropna()
```

```text
	0	1	2
1	2.0	5.0	8
```

Si es necesario, puedes eliminar los valores NA de las columnas. Usa `axis=1` para hacerlo:

```python
example2.dropna(axis='columns')
```

```text
	2
0	7
1	8
2	9
```

Ten en cuenta que esto puede eliminar muchos datos que quizá quieras conservar, sobre todo en conjuntos de datos pequeños. ¿Y si solo quieres eliminar las filas o columnas que contienen varios valores nulos, o incluso únicamente aquellas que los contienen todos? Especifica esa configuración en `dropna` con los parámetros `how` y `thresh` .

De forma predeterminada, `how='any'`. Usa `help(example2.dropna)` para inspeccionar las opciones disponibles. Configurar `how='all'` elimina únicamente las filas o columnas cuyos valores son todos ausentes. Añadamos a nuestro ejemplo una columna completamente ausente:

```python
example2[3] = np.nan
example2
```

|      |0  |1  |2  |3  |
|------|---|---|---|---|
|0     |1.0|NaN|7  |NaN|
|1     |2.0|5.0|8  |NaN|
|2     |NaN|6.0|9  |NaN|

El parámetro `thresh` permite un control más preciso: estableces la cantidad de valores *no nulos* que debe tener una fila o columna para conservarse:

```python
example2.dropna(axis='rows', thresh=3)
```

```text
	0	1	2	3
1	2.0	5.0	8	NaN
```

Aquí, se han eliminado la primera y la última fila porque contienen solo dos valores no nulos.

- **Rellenar los valores nulos**: Según tu conjunto de datos, a veces puede tener más sentido rellenar los valores nulos con valores válidos que eliminarlos. Podrías usar `isnull` para hacerlo en el mismo lugar, pero puede ser laborioso, sobre todo si tienes muchos valores que rellenar. Como esta es una tarea muy habitual en la ciencia de datos, pandas proporciona `fillna`, que devuelve una copia del `Series` o `DataFrame` con los valores que faltan reemplazados por uno de tu elección. Creemos otro ejemplo `Series` para ver cómo funciona en la práctica.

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

Puedes rellenar todas las entradas nulas con un único valor, como `0`:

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

Puedes **rellenar hacia delante** los valores nulos; es decir, usar el último valor válido para rellenar un valor nulo:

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

También puedes **rellenar hacia atrás** para propagar hacia atrás el siguiente valor válido y rellenar un valor nulo:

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

Para un `DataFrame`, puedes especificar un `axis` a lo largo del cual rellenar los valores que faltan. Usando `example2` de nuevo:

```python
example2.ffill(axis=1)
```

```text
	0	1	2	3
0	1.0	1.0	7.0	7.0
1	2.0	5.0	8.0	8.0
2	NaN	6.0	9.0	9.0
```

Observa que, cuando no hay un valor anterior disponible para rellenar hacia delante, el valor nulo permanece.

Esto es una demostración mecánica, no una recomendación de copiar valores entre columnas no relacionadas. Rellenar una temperatura que falta con un valor de la columna de población cercana no tendría sentido. Rellena hacia delante solo cuando el orden y el significado de las observaciones lo justifiquen.

> **Conclusión:** Hay varias formas de tratar los valores que faltan en tus conjuntos de datos. La estrategia específica que uses (eliminarlos, reemplazarlos o incluso cómo los reemplazas) debe estar determinada por las características de esos datos. Cuanto más trabajes con conjuntos de datos e interactúes con ellos, mejor sabrás cómo tratar los valores que faltan.

## Eliminar datos duplicados

> **Objetivo de aprendizaje:** Al final de esta subsección, deberías saber identificar y eliminar valores duplicados de los DataFrames.

Además de los datos que faltan, a menudo encontrarás datos duplicados en conjuntos de datos del mundo real. Por suerte, `pandas` ofrece una forma sencilla de detectar y eliminar entradas duplicadas.

- **Identificar duplicados: `duplicated`**: Puedes detectar fácilmente los valores duplicados usando el método `duplicated` de pandas, que devuelve una máscara booleana que indica si una entrada de un `DataFrame` es un duplicado de una entrada anterior. Creemos otro ejemplo `DataFrame` para verlo en acción.

```python
example4 = pd.DataFrame({'letters': ['A','B'] * 2 + ['B'],
                         'numbers': [1, 2, 1, 3, 3]})
example4
```

|      |letras|números|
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

- **Eliminar duplicados: `drop_duplicates`:** simplemente devuelve una copia de los datos en la que todos los valores `duplicated` duplicados se `False`:

```python
example4.drop_duplicates()
```

```text
	letters	numbers
0	A	1
1	B	2
3	B	3
```

Tanto `duplicated` como `drop_duplicates` consideran por defecto todas las columnas, pero puedes especificar que examinen solo un subconjunto de columnas en tu `DataFrame`:

```python
example4.drop_duplicates(['letters'])
```

```text
letters	numbers
0	A	1
1	B	2
```

> **Conclusión:** Investiga los registros duplicados antes de eliminarlos. Las transacciones repetidas, las mediciones o los nombres compartidos pueden ser legítimos. Define la clave del registro y comprueba el efecto en los totales; documenta las filas que elimines.


## 🚀 Desafío

Todo el material tratado está disponible como un [Jupyter Notebook](https://github.com/microsoft/Data-Science-For-Beginners/blob/main/2-Working-With-Data/08-data-preparation/notebook.ipynb). Además, hay ejercicios después de cada sección; ¡pruébalos!!

## [Cuestionario posterior a la lección](https://ff-quizzes.netlify.app/en/ds/quiz/15)



## Repaso y estudio autónomo

Hay muchas maneras de explorar y abordar la preparación de los datos para el análisis y el modelado, y limpiar los datos es un paso importante que requiere experiencia práctica. Prueba estos desafíos de Kaggle para explorar técnicas que no se trataron en esta lección.

- [Desafío de limpieza de datos: análisis de fechas](https://www.kaggle.com/rtatman/data-cleaning-challenge-parsing-dates/)

- [Desafío de limpieza de datos: escalado y normalización de datos](https://www.kaggle.com/rtatman/data-cleaning-challenge-scale-and-normalize-data)


## Tarea

[Evaluación de datos de un formulario](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->