# Trabajar con datos: Python y ele Pandas Library

| ![ Skapunte visual de [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/es/07-WorkWithPython.8bf4a5013718bef9.webp) |
| :-------------------------------------------------------------------------------------------------------: |
|                 Trabajar con Python - _Apunte visual de [@nitya](https://twitter.com/nitya)_                 |

[![Vídeo introductorio](../../../../translated_images/es/video-ds-python.245247dc811db8e4.webp)](https://youtu.be/dZjWOGbsN4Y)

Aunque las bases de datos ofrecen formas muy eficientes de almacenar datos y consultarlos mediante lenguajes de consulta, la forma más flexible de procesar datos es escribir tu propio programa para manipularlos. En muchos casos, realizar una consulta a la base de datos sería más eficaz. Sin embargo, en algunos casos se necesita un procesamiento de datos más complejo que no se puede realizar fácilmente con SQL. 
El procesamiento de datos se puede programar en cualquier lenguaje de programación, pero hay ciertos lenguajes de nivel superior para trabajar con datos. Los científicos de datos suelen preferir uno de los siguientes lenguajes:

* **[Python](https://www.python.org/)**, es un lenguaje de programación de propósito general que suele considerarse una de las mejores opciones para principiantes por su sencillez. Python cuenta con muchas bibliotecas adicionales que pueden ayudarte a resolver numerosos problemas prácticos, como extraer datos de un archivo ZIP o convertir una imagen a escala de grises. Además de la ciencia de datos, Python también se usa a menudo para el desarrollo web. 
* **[R](https://www.r-project.org/)** es un lenguaje y entorno de programación diseñado para el cálculo estadístico y los gráficos. Su repositorio de paquetes CRAN ofrece muchas herramientas de análisis.
* **[Julia](https://julialang.org/)** es un lenguaje de propósito general diseñado para la computación numérica de alto rendimiento. El rendimiento depende de la implementación y de la carga de trabajo, no solo del lenguaje.

En esta lección, nos centraremos en usar Python para el procesamiento sencillo de datos. Supondremos que tienes conocimientos básicos del lenguaje. Si quieres profundizar en Python, puedes consultar uno de los siguientes recursos:

* [Aprende Python de forma divertida con gráficos de tortuga y fractales](https://github.com/shwars/pycourse) - Curso introductorio rápido a la programación en Python basado en GitHub
* [Da tus primeros pasos con Python](https://docs.microsoft.com/en-us/learn/paths/python-first-steps/?WT.mc_id=academic-77958-bethanycheum) Ruta de aprendizaje en [Microsoft Learn](http://learn.microsoft.com/?WT.mc_id=academic-77958-bethanycheum)

Los datos pueden presentarse de muchas formas. En esta lección, veremos tres formas de datos: **datos tabulares**, **texto** e **imágenes**.

Nos centraremos en algunos ejemplos de procesamiento de datos, en lugar de ofrecerte una descripción completa de todas las bibliotecas relacionadas. Así podrás hacerte una idea general de lo que es posible y sabrás dónde encontrar soluciones a tus problemas cuando las necesites.

> **El consejo más útil**. Cuando necesites realizar una operación con datos y no sepas cómo hacerlo, intenta buscarla en Internet. [Stackoverflow](https://stackoverflow.com/) suele contener muchos ejemplos de código útiles en Python para numerosas tareas habituales. 



## [Cuestionario previo a la lección](https://ff-quizzes.netlify.app/en/ds/quiz/12)

## Objetivos de aprendizaje y requisitos previos

Alinearás Series por índice, filtrarás y agruparás DataFrames, trabajarás con recuentos indexados por tiempo y extraerás coocurrencias sencillas de términos. Se requieren conocimientos básicos de Python y los requisitos básicos del proyecto. Ejecuta los cuadernos desde el directorio de esta lección; usa las entradas históricas locales/sintéticas antes de probar los datos externos opcionales.

## Datos tabulares y DataFrames

Ya conociste los datos tabulares cuando hablamos de bases de datos relacionales. Si tienes muchos datos distribuidos en numerosas tablas relacionadas, sin duda tiene sentido usar SQL para trabajar con ellos. Sin embargo, hay muchos casos en los que tenemos una tabla de datos y necesitamos obtener cierta **comprensión** o **información** sobre esos datos, como su distribución, la correlación entre valores, etc. En la ciencia de datos, a menudo necesitamos realizar transformaciones de los datos originales y después visualizarlos. Ambos pasos se pueden realizar fácilmente con Python.

En Python hay dos bibliotecas muy útiles que pueden ayudarte a trabajar con datos tabulares:

* **[Pandas](https://pandas.pydata.org/)** te permite manipular los llamados **DataFrames**, que son análogos a las tablas relacionales. Puedes tener columnas con nombre y realizar distintas operaciones en filas, columnas y DataFrames en general. 
* **[Numpy](https://numpy.org/)** es una biblioteca para trabajar con **tensores**, es decir, **matrices**. Una matriz contiene valores del mismo tipo subyacente y es más sencilla que un DataFrame, pero ofrece más operaciones matemáticas y genera menos sobrecarga.

También hay otras dos bibliotecas que conviene conocer:

* **[Matplotlib](https://matplotlib.org/)** es una biblioteca que se utiliza para visualizar datos y trazar gráficos
* **[SciPy](https://www.scipy.org/)** es una biblioteca con algunas funciones científicas adicionales. Ya nos encontramos con esta biblioteca al hablar de probabilidad y estadística

Este es un fragmento de código que normalmente usarías para importar esas bibliotecas al inicio de tu programa Python:

```python
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy import stats
``` 

Pandas se basa en algunos conceptos fundamentales.

### Series 

**Series** es una secuencia de valores, similar a una lista o a un array de numpy. La principal diferencia es que una serie también tiene un **índice**, y, cuando operamos con series (por ejemplo, al sumarlas), se tiene en cuenta el índice. El índice puede ser tan sencillo como el número entero de la fila (que es el índice que se usa de forma predeterminada al crear una serie a partir de una lista o un array)o tener una estructura compleja, como un intervalo de fechas.

> **Nota**: En el cuaderno adjunto encontrarás código introductorio de Pandas [`notebook.ipynb`](notebook.ipynb). Aquí solo presentamos algunos ejemplos; te invitamos a consultar el cuaderno completo.

Considera este ejemplo: queremos analizar las ventas de nuestro puesto de helados. Vamos a generar una serie con las cifras de ventas (número de artículos vendidos cada día) durante cierto periodo:

```python
start_date = "Jan 1, 2020"
end_date = "Mar 31, 2020"
idx = pd.date_range(start_date,end_date)
print(f"Length of index is {len(idx)}")
items_sold = pd.Series(np.random.randint(25,50,size=len(idx)),index=idx)
items_sold.plot()
```

![Gráfico de series temporales](../../../../translated_images/es/timeseries-1.80de678ab1cf727e.webp)

Ahora supongamos que todas las semanas organizamos una fiesta para nuestros amigos y llevamos 10 paquetes adicionales de helado para la fiesta. Para ilustrarlo, podemos crear otra serie indexada por semana:

```python
additional_items = pd.Series(10,index=pd.date_range(start_date,end_date,freq="W"))
```

Al sumar dos series, obtenemos el total:

```python
total_items = items_sold.add(additional_items,fill_value=0)
total_items.plot()
```

![Gráfico de series temporales](../../../../translated_images/es/timeseries-2.aae51d575c55181c.webp)

> **Nota** que `items_sold + additional_items` produciría `NaN` (*No es un número*) en las fechas que faltan en `additional_items`. pandas alinea las dos Series según sus etiquetas de fecha. Aquí `fill_value=0` es lo adecuado porque la ausencia de una entrada semanal significa que no se añadieron paquetes, no que se desconozca el número de ventas.

Con las series temporales, también podemos **remuestrear** la serie con distintos intervalos de tiempo. Por ejemplo, supongamos que queremos calcular el volumen medio de ventas mensual. Podemos usar el siguiente código:

```python
monthly = total_items.resample("1ME").mean()
ax = monthly.plot(kind='bar')
```

![Promedios mensuales de series temporales](../../../../translated_images/es/timeseries-3.f3147cbc8c624881.webp)

### DataFrame

Un DataFrame es, básicamente, una colección de series con el mismo índice. Podemos combinar varias series en un DataFrame:

```python
a = pd.Series(range(1,10))
b = pd.Series(["I","like","to","use","Python","and","Pandas","very","much"],index=range(0,9))
df = pd.DataFrame([a,b])
```

Esto creará una tabla horizontal como esta:

|     | 0   | 1    | 2   | 3   | 4      | 5   | 6      | 7    | 8    |
| --- | --- | ---- | --- | --- | ------ | --- | ------ | ---- | ---- |
| 0   | 1   | 2    | 3   | 4   | 5      | 6   | 7      | 8    | 9    |
| 1   | Me   | gusta | usar  | Python | y | Pandas | muchísimo | mucho | realmente |

También podemos usar Series como columnas y especificar los nombres de columna con un diccionario:

```python
df = pd.DataFrame({ 'A' : a, 'B' : b })
```

Esto nos dará una tabla como esta:

|     | A   | B      |
| --- | --- | ------ |
| 0   | 1   | Me      |
| 1   | 2   | gusta   |
| 2   | 3   | usar     |
| 3   | 4   | Python    |
| 4   | 5   | y |
| 5   | 6   | Pandas    |
| 6   | 7   | mucho |
| 7   | 8   | muchísimo   |
| 8   | 9   | realmente   |

**Nota** que también podemos obtener esta disposición de tabla transponiendo la tabla anterior, por ejemplo, escribiendo 

```python
df = pd.DataFrame([a,b]).T.rename(columns={ 0 : 'A', 1 : 'B' })
```

Aquí `.T` indica la operación de transponer el DataFrame, es decir, intercambiar filas y columnas, y `rename` permite cambiar el nombre de las columnas para que coincida con el ejemplo anterior.

Estas son algunas de las operaciones más importantes que podemos realizar en DataFrames:

**Selección de columnas**. Podemos seleccionar columnas individuales escribiendo `df['A']` : esta operación devuelve una Series. También podemos seleccionar un subconjunto de columnas en otro DataFrame escribiendo `df[['B','A']]` : esto devuelve otro DataFrame.

**Filtrado** solo de ciertas filas según criterios. Por ejemplo, para dejar únicamente las filas cuya columna `A` sea mayor que 5, podemos escribir `df[df['A']>5]`.

> **Nota**: El filtrado funciona de la siguiente manera. La expresión `df['A']<5` devuelve una serie booleana que indica si la expresión es `True` o `False` para cada elemento de la serie original `df['A']`. Cuando se usa una serie booleana como índice, devuelve un subconjunto de las filas del DataFrame. Por lo tanto, no se puede usar una expresión booleana arbitraria de Python; por ejemplo, escribir `df[df['A']>5 and df['A']<7]` sería incorrecto. En su lugar, debes usar la operación especial `&` en una serie booleana, escribiendo `df[(df['A']>5) & (df['A']<7)]` (*los paréntesis son importantes aquí*).

**Crear columnas calculables nuevas**. Podemos crear fácilmente nuevas columnas calculables en nuestro DataFrame usando una expresión intuitiva como esta:

```python
df['DivA'] = df['A']-df['A'].mean() 
``` 

Este ejemplo calcula la desviación de A respecto a su valor medio. En realidad, lo que ocurre es que calculamos una serie y luego se la asignamos al lado izquierdo, creando otra columna. Por lo tanto, no podemos usar operaciones incompatibles con las series; por ejemplo, el siguiente código es incorrecto:

```python
# Wrong code -> df['ADescr'] = "Low" if df['A'] < 5 else "Hi"
df['LenB'] = len(df['B']) # <- Wrong result
``` 

El último ejemplo, aunque es sintácticamente correcto, da un resultado incorrecto porque asigna la longitud de la serie `B` a todos los valores de la columna, en lugar de la longitud de cada elemento, como queríamos.

Si necesitamos calcular expresiones complejas como esta, podemos usar la función `apply` . El último ejemplo se puede escribir así:

```python
df['LenB'] = df['B'].apply(lambda x : len(x))
# or 
df['LenB'] = df['B'].apply(len)
```

Después de las operaciones anteriores, obtendremos el siguiente DataFrame:

|     | A   | B      | DivA | LenB |
| --- | --- | ------ | ---- | ---- |
| 0   | 1   | Me      | -4.0 | 1    |
| 1   | 2   | gusta   | -3.0 | 4    |
| 2   | 3   | usar     | -2.0 | 2    |
| 3   | 4   | Python    | -1.0 | 3    |
| 4   | 5   | y | 0.0  | 6    |
| 5   | 6   | Pandas    | 1.0  | 3    |
| 6   | 7   | mucho | 2.0  | 6    |
| 7   | 8   | muchísimo   | 3.0  | 4    |
| 8   | 9   | realmente   | 4.0  | 4    |

**Selección de filas según números** se puede hacer usando la construcción `iloc` . Por ejemplo, para seleccionar las primeras 5 filas del DataFrame:

```python
df.iloc[:5]
```

**Agrupación** se suele usar para obtener un resultado similar a las *tablas dinámicas* de Excel. Supongamos que queremos calcular el valor medio de la columna `A` para cada número dado de `LenB`. Entonces podemos agrupar nuestro DataFrame por `LenB`y llamar a `mean`:

```python
df.groupby(by='LenB')[['A','DivA']].mean()
```

Si necesitamos calcular la media y el número de elementos del grupo, podemos usar la función `aggregate` más compleja:

```python
df.groupby(by='LenB') \
 .aggregate({ 'DivA' : len, 'A' : lambda x: x.mean() }) \
 .rename(columns={ 'DivA' : 'Count', 'A' : 'Mean'})
```

Esto nos da la siguiente tabla:

| LenB | Recuento | Media     |
| ---- | ----- | -------- |
| 1    | 1     | 1.000000 |
| 2    | 1     | 3.000000 |
| 3    | 2     | 5.000000 |
| 4    | 3     | 6.333333 |
| 6    | 2     | 6.000000 |

### Obtención de datos

Hemos visto cómo construir Series y DataFrames a partir de objetos de Python. Los datos también pueden provenir de un archivo CSV. Desde el directorio de esta lección, carga el conjunto de datos de miel incluido con:

```python
df = pd.read_csv('../../data/honey.csv')
```

Veremos más ejemplos de carga de datos, incluida la obtención de datos de sitios web externos, en la sección «Desafío».


### Impresión y visualización

A menudo, un científico de datos tiene que explorar los datos, por lo que es importante poder visualizarlos. Cuando un DataFrame es grande, muchas veces solo queremos asegurarnos de que todo funciona correctamente imprimiendo las primeras filas. Esto se puede hacer llamando a `df.head()`. Si lo ejecutas desde Jupyter Notebook, el DataFrame se mostrará en un formato tabular atractivo.

También hemos visto el uso de la función `plot` para visualizar algunas columnas. Aunque `plot` es muy útil para muchas tareas y admite muchos tipos de gráficos mediante el parámetro `kind=` , siempre puedes usar la biblioteca `matplotlib` sin procesar para trazar algo más complejo. Abordaremos la visualización de datos en detalle en lecciones aparte del curso.

Esta descripción general abarca la mayoría de los conceptos importantes de Pandas; sin embargo, la biblioteca es muy completa y no hay límite para lo que puedes hacer con ella! Apliquemos ahora estos conocimientos para resolver un problema específico.

## 🚀 Desafío 1: Análisis de la propagación de la COVID-19

Primero, explora los **casos históricos notificados de COVID-19**, utilizando la instantánea incluida de Johns Hopkins CSSE, que abarca del **22 de enero al 15 de junio de 2020**. El [repositorio original](https://github.com/CSSEGISandData/COVID-19) dejó de actualizarse diariamente el 10 de marzo de 2023. Se trata de recuentos de casos notificados, no de todas las infecciones ni de la vigilancia actual. El cuaderno muestra el intervalo de fechas y lee la tabla local de población, por lo que el análisis predeterminado funciona sin conexión.

Como queremos mostrar cómo trabajar con datos, te invitamos a abrir [`notebook-covidspread.ipynb`](notebook-covidspread.ipynb) y leerlo de principio a fin. También puedes ejecutar celdas y realizar algunos de los desafíos que dejamos al final.

![Propagación de la COVID-19](../../../../translated_images/es/covidspread.f3d131c4f1d260ab.webp)

> Si no sabes cómo ejecutar código en Jupyter Notebook, consulta [este artículo](https://soshnikov.com/education/how-to-execute-notebooks-from-github/).

## Trabajo con datos no estructurados

Aunque a menudo los datos se presentan en forma tabular, en algunos casos tenemos que trabajar con datos menos estructurados, como texto o imágenes. En estos casos, para aplicar las técnicas de procesamiento de datos que vimos anteriormente, necesitamos de algún modo **extraer** datos estructurados. Estos son algunos ejemplos:

* Extraer palabras clave de un texto y comprobar con qué frecuencia aparecen
* Usar redes neuronales para extraer información sobre los objetos de una imagen
* Extraer las dimensiones de una imagen o las etiquetas de objetos, teniendo en cuenta los permisos y la incertidumbre

## 🚀 Desafío 2: Análisis de artículos sobre la COVID-19

Practica el procesamiento de texto con ocho resúmenes **inventados** incluidos en el cuaderno. Este pequeño conjunto de datos de prueba, cuya licencia permite su distribución en el repositorio, hace que el ejercicio predeterminado sea reproducible sin una descarga de gran tamaño. No es un corpus biomédico real y no permite formular recomendaciones de tratamiento.

La opción de trabajar con datos reales utiliza el conjunto de datos histórico [CORD-19](https://github.com/allenai/cord19). Su versión final se publicó el **2 de junio de 2022**, y, según sus responsables, incluye más de un millón de artículos indexados. Obtén `metadata.csv` siguiendo las instrucciones de la versión oficial o desde Kaggle (es posible que se requiera registrarse), revisa las licencias del conjunto de datos y de cada artículo y asigna `CORD19_METADATA` a una ruta local del archivo CSV. Registra la URL de origen, la fecha de publicación, el tamaño en bytes y el resumen SHA-256. El archivo completo final figura con un tamaño de **18,7 GB**; ; evita descargar los textos completos solo para obtener metadatos. No se realiza ninguna descarga externa automáticamente.

Ambas opciones requieren las columnas `abstract` y `publish_time` . Los resúmenes faltantes se convierten en texto vacío; las fechas que no se pueden analizar se notifican y se excluyen de los análisis por fecha, pero no de todos los recuentos de términos. El cuaderno cuenta las menciones de palabras completas y genera una matriz de coocurrencia no negativa de **11 × 7**. . Que dos términos se mencionen juntos no demuestra que un medicamento trate una afección; también importan las negaciones, el sesgo de publicación y los cambios en el volumen de publicaciones. Los recuentos de enero no se eliminan para suavizar los gráficos.

Abre [`notebook-papers.ipynb`](notebook-papers.ipynb) y léelo de principio a fin. También puedes ejecutar celdas y realizar algunos de los desafíos que dejamos al final.

![Tratamiento médico de la COVID-19](../../../../translated_images/es/covidtreat.b2ba59f57ca45fbc.webp)

## Procesamiento de datos de imágenes

Recientemente se han desarrollado modelos de IA muy potentes que nos permiten comprender imágenes. Hay muchas tareas que pueden resolverse con redes neuronales preentrenadas o servicios en la nube. Algunos ejemplos son:

* **Clasificación de imágenes** asigna una imagen a una categoría predefinida.
* **Detección de objetos** localiza objetos y predice sus categorías.
* **Detección de rostros** localiza rostros; no es lo mismo que identificar a una persona y no permite determinar sus emociones, identidad de género ni edad.

Estos son conceptos opcionales, no un requisito para aprovisionar un servicio en la nube. Las lecciones de [visión artificial de AI for Beginners](https://github.com/microsoft/AI-For-Beginners/tree/main/lessons/4-ComputerVision) ofrecen una vía conceptual complementaria. Este curso mantiene la ciencia de datos clásica y Azure Machine Learning para sus ejercicios posteriores en la nube.

**Nota sobre el servicio (revisada en diciembre de 2026):** La documentación de atributos de Face API [indica](https://learn.microsoft.com/en-us/azure/ai-services/face/concept-face-detection) que las funciones de emoción y género se han retirado y que las capacidades relacionadas con la edad son limitadas. No sigas talleres antiguos que prometen inferencias sin restricciones. Consulta la [descripción general actual](https://learn.microsoft.com/en-us/azure/ai-services/face/overview-identity) y la [política de acceso limitado](https://learn.microsoft.com/en-us/legal/cognitive-services/computer-vision/limited-access-identity) antes de considerar un servicio biométrico. Las funciones de reconocimiento requieren cumplir criterios de elegibilidad y obtener aprobación. Obtén el consentimiento adecuado, reduce al mínimo la retención de datos y evita inferir estados internos de las personas por su apariencia.

## Conclusión

Tanto si ya tienes datos estructurados como si son datos no estructurados, con Python puedes realizar todos los pasos relacionados con el procesamiento y la comprensión de datos. Probablemente sea la forma más flexible de procesar datos, y por eso la mayoría de los científicos de datos usa Python como herramienta principal. Si te tomas en serio tu trayectoria en ciencia de datos, probablemente sea buena idea aprender Python en profundidad!

## [Cuestionario posterior a la lección](https://ff-quizzes.netlify.app/en/ds/quiz/13)

## Repaso y estudio autónomo

**Libros**

* [Wes McKinney. Python for Data Analysis: Data Wrangling with Pandas, NumPy, and IPython](https://www.amazon.com/gp/product/1491957662)

**Recursos en línea**

* Oficial [10 minutos para aprender Pandas](https://pandas.pydata.org/pandas-docs/stable/user_guide/10min.html) tutorial
* [Documentación sobre visualización en Pandas](https://pandas.pydata.org/pandas-docs/stable/user_guide/visualization.html)
* [ML for Beginners: preparación de datos para regresión](https://github.com/microsoft/ML-For-Beginners/tree/main/2-Regression) relaciona estas tablas y gráficos con la predicción clásica; es un recurso complementario, no un sustituto de esta lección.

### Configuración y resultados de referencia

Usa la guía de [instalación](../../INSTALLATION.md) y los requisitos de instalación; luego ejecuta los cuadernos de Python desde el directorio de esta lección. Ningún cuaderno instala paquetes. El ejemplo básico de agrupación selecciona explícitamente las columnas numéricas `A` y `DivA` ; los recuentos de los grupos suman nueve. `ME` es la frecuencia de remuestreo al final del mes. Las rutas de la COVID-19 y de los artículos sintéticos no requieren conexión a la red.

El cuaderno opcional de [R](R/notebook.ipynb) usa un kernel de R y los paquetes `dplyr`, `ggplot2`, `lubridate`, `xts`, `stringr`, y `repr` . Ejecútalo desde `R`; utiliza datos generados y no se ha validado con una ejecución de Python. Instala las dependencias de R fuera del cuaderno siguiendo las instrucciones de tu entorno de R.

Con `Rscript` y esos seis paquetes ya disponibles, ejecuta desde la raíz del repositorio la comprobación de validación que no requiere instalación:

```shell
python 2-Working-With-Data/tests/validate_r.py
```

El ejecutor usa solo la biblioteca estándar de Python para extraer sin cambios todas las celdas de código de R y luego invoca `Rscript --vanilla` con el directorio de este cuaderno como directorio de trabajo. Comprueba las fechas de años bisiestos, los 52 incrementos de los domingos, el tratamiento de valores faltantes, los promedios mensuales y los promedios por grupo `R` y los recuentos/, además de cinco gráficos PDF de una página. Las expresiones ggplot visibles se imprimen explícitamente, de acuerdo con el comportamiento de visualización del cuaderno. No completa ejercicios, instala paquetes ni modifica el cuaderno.

Los artefactos se guardan en un directorio único dentro de `2-Working-With-Data/tests/artifacts`; usa `--output-dir <directory>` para elegir otra carpeta raíz para los artefactos. Si falta R o alguno de los paquetes, se informa **BLOQUEADO** con un estado distinto de cero, no como aprobado. La ejecución tiene un límite de 180 segundos. Las pruebas estructurales pueden ejecutarse sin R usando `python -m unittest discover -s 2-Working-With-Data/tests -p test_r_runner.py -v`, pero no **demuestran** que los ejemplos de R se ejecuten correctamente.

**Aprender Python**

* [Aprende Python de forma divertida con gráficos de tortuga y fractales](https://github.com/shwars/pycourse)
* [Da tus primeros pasos con Python](https://docs.microsoft.com/learn/paths/python-first-steps/?WT.mc_id=academic-77958-bethanycheum) Ruta de aprendizaje en [Microsoft Learn](http://learn.microsoft.com/?WT.mc_id=academic-77958-bethanycheum)

## Tarea

[Realiza un análisis más detallado de los datos para los desafíos anteriores](assignment.md)

## Créditos

Esta lección ha sido creada con ♥️ por [Dmitry Soshnikov](http://soshnikov.com)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->