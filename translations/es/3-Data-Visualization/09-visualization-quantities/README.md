# Visualización de cantidades

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/es/09-Visualizing-Quantities.5c846edd805a5238.webp)|
|:---:|
| Visualización de cantidades - _Apunte visual de [@nitya](https://twitter.com/nitya)_ |

En esta lección, usarás Python para comparar medidas y contar categorías en un conjunto de datos de especies de aves de Minnesota. Cada una de las 443 filas describe una especie, no un ave individual ni un censo de población. También investigarás medidas sospechosas en lugar de dar por sentado que un conjunto de datos preparado no contiene errores.

## [Cuestionario previo a la lección](https://ff-quizzes.netlify.app/en/ds/quiz/16)

## Observar la envergadura con Matplotlib

Una excelente biblioteca para crear gráficos y diagramas de muchos tipos, tanto simples como sofisticados, es [Matplotlib](https://matplotlib.org/stable/index.html). En términos generales, el proceso de representar datos gráficamente con estas bibliotecas consiste en identificar las partes del dataframe que quieres analizar, realizar las transformaciones necesarias, asignar los valores a los ejes x e y, decidir qué tipo de gráfico mostrar y, finalmente, mostrarlo. Matplotlib ofrece una gran variedad de visualizaciones, pero en esta lección nos centraremos en las más adecuadas para visualizar cantidades: gráficos de líneas, diagramas de dispersión y gráficos de barras.

> ✅ Elige el gráfico más adecuado para la estructura de tus datos y la historia que quieres contar. 
>
> - Para analizar tendencias a lo largo del tiempo: líneas
> - Para comparar valores de categorías: barras o columnas
> - Para mostrar cómo se relacionan las partes con el todo: circular
> - Para mostrar una distribución numérica: histograma o diagrama de caja
> - Para mostrar las relaciones entre dos medidas: diagrama de dispersión

Si tienes un conjunto de datos y necesitas averiguar cuánto contiene de un elemento determinado, una de las primeras tareas será inspeccionar sus valores. 

✅ Hay muy buenas «chuletas» disponibles para Matplotlib [aquí](https://matplotlib.org/cheatsheets/cheatsheets.pdf).

## Crear un gráfico de líneas con los valores de envergadura de las aves

Abre el `notebook.ipynb` archivo en la raíz de la carpeta de esta lección y añade una celda.

> Nota: los datos están almacenados en la raíz de este repositorio, en la `/data` carpeta.

```python
import pandas as pd
import matplotlib.pyplot as plt
birds = pd.read_csv('../../data/birds.csv')
birds.head()
```

Estos datos combinan texto y números:


|      | Name                         | ScientificName         | Category              | Order        | Family   | Genus       | ConservationStatus | MinLength | MaxLength | MinBodyMass | MaxBodyMass | MinWingspan | MaxWingspan |
| ---: | :--------------------------- | :--------------------- | :-------------------- | :----------- | :------- | :---------- | :----------------- | --------: | --------: | ----------: | ----------: | ----------: | ----------: |
|    0 | Black-bellied whistling-duck | Dendrocygna autumnalis | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        47 |        56 |         652 |        1020 |          76 |          94 |
|    1 | Fulvous whistling-duck       | Dendrocygna bicolor    | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        45 |        53 |         712 |        1050 |          85 |          93 |
|    2 | Snow goose                   | Anser caerulescens     | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        79 |        2050 |        4050 |         135 |         165 |
|    3 | Ross's goose                 | Anser rossii           | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |      57.3 |        64 |        1066 |        1567 |         113 |         116 |
|    4 | Greater white-fronted goose  | Anser albifrons        | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        81 |        1930 |        3310 |         130 |         165 |

Representemos gráficamente los valores de envergadura máxima. Esta primera línea conecta las filas en el orden del conjunto de datos, no en orden temporal: los segmentos que las conectan son una demostración gráfica, no indican una tendencia. Las longitudes y las envergaduras se expresan en centímetros (cm), y la masa corporal, en gramos (g). Más adelante investigaremos los valores sospechosos.

```python
wingspan = birds['MaxWingspan'] 
wingspan.plot()
```

![Envergadura máxima](../../../../translated_images/es/max-wingspan-02.e79fd847b2640b89.webp)

¿Qué observas de inmediato? Parece haber al menos un valor atípico: ¡esa envergadura es enorme!! Una envergadura de 2300 centímetros equivale a 23 metros. ¿Hay pterodáctilos recorriendo Minnesota? Vamos a investigarlo.

Podrías ordenar las medidas en Excel para localizar estos valores inusuales. Aquí, continúa investigándolos directamente en el gráfico; no los corrijas sin comprobar la fuente y las unidades.

Añade etiquetas al eje x para mostrar de qué aves se trata:

```python
plt.title('Max Wingspan in Centimeters')
plt.ylabel('Wingspan (CM)')
plt.xlabel('Birds')
plt.xticks(rotation=45)
x = birds['Name'] 
y = birds['MaxWingspan']

plt.plot(x, y)

plt.show()
```

![envergadura con etiquetas](../../../../translated_images/es/max-wingspan-labels-02.aa90e826ca49a9d1.webp)

Incluso con las etiquetas giradas 45 grados, hay demasiadas para leerlas. Probemos otra estrategia: etiquetar solo los valores atípicos y colocar las etiquetas dentro del gráfico. Puedes usar un gráfico de dispersión para dejar más espacio a las etiquetas:

```python
plt.title('Max Wingspan in Centimeters')
plt.ylabel('Wingspan (CM)')
plt.tick_params(axis='both',which='both',labelbottom=False,bottom=False)

for i in range(len(birds)):
    x = birds['Name'][i]
    y = birds['MaxWingspan'][i]
    plt.plot(x, y, 'bo')
    if birds['MaxWingspan'][i] > 500:
        plt.text(x, y * (1 - 0.05), birds['Name'][i], fontsize=12)
    
plt.show()
```

¿Qué está pasando aquí? Usaste `tick_params` para ocultar las etiquetas inferiores y luego creaste un bucle sobre el conjunto de datos de aves. Al representar el gráfico con pequeños puntos azules redondos mediante `bo`, comprobaste si alguna ave tenía una envergadura máxima superior a 500 y, de ser así, mostraste su etiqueta junto al punto. Desplazaste un poco las etiquetas en el eje y (`y * (1 - 0.05)`) y usaste el nombre del ave como etiqueta.

¿Qué descubriste?

![valores atípicos](../../../../translated_images/es/labeled-wingspan-02.6110e2d2401cd523.webp)

## Filtra tus datos

El águila calva y el halcón mexicano tienen envergaduras registradas inusualmente grandes. Un **valor atípico** es un valor que se aleja mucho de la mayoría de los demás; podría deberse a una discrepancia en las unidades, un error de registro o una observación real. El gráfico por sí solo no permite saber cuál es el caso. Para comparar, crea un gráfico que omita temporalmente estas dos especies:

```python
plt.title('Max Wingspan in Centimeters')
plt.ylabel('Wingspan (CM)')
plt.xlabel('Birds')
plt.tick_params(axis='both',which='both',labelbottom=False,bottom=False)
for i in range(len(birds)):
    x = birds['Name'][i]
    y = birds['MaxWingspan'][i]
    if birds['Name'][i] not in ['Bald eagle', 'Prairie falcon']:
        plt.plot(x, y, 'bo')
plt.show()
```

Este gráfico excluye temporalmente dos envergaduras sospechosas; no modifica `birds`. Comprueba las unidades en la fuente antes de corregir las medidas. Conserva todas las aves para los recuentos y las longitudes, que no dependen de estas envergaduras.

![diagrama de dispersión de envergaduras](../../../../translated_images/es/scatterplot-wingspan-02.1c33790094ce36a7.webp)

Ahora que es más fácil comparar las envergaduras restantes, vuelve al conjunto de datos completo para responder otras preguntas.

Aunque los gráficos de líneas y de dispersión pueden mostrar información sobre los valores de los datos y sus distribuciones, queremos centrarnos en los valores presentes en este conjunto de datos. Podrías crear visualizaciones para responder las siguientes preguntas sobre cantidades:

> - ¿Cuántas especies registradas pertenecen a cada categoría de aves?
> - ¿Cuántas especies registradas tienen cada estado de conservación?
> - ¿Cuántas especies registradas pertenecen a cada género u orden (grupos de clasificación biológica)?

## Explorar gráficos de barras

Los gráficos de barras son prácticos cuando necesitas mostrar agrupaciones de datos. Exploremos las categorías de aves de este conjunto de datos para ver cuál es la más común según el número de especies.

Crea un gráfico de barras básico en el archivo del cuaderno.

✅ Usa los registros de las 443 especies para contar las categorías. Una envergadura sospechosa no invalida la categoría de una especie.

Elige una cantidad con una unidad clara. Cuenta las especies de cada categoría en lugar de apilar longitudes y masas, que no se pueden sumar de manera significativa:

```python
category_count = birds['Category'].value_counts()
category_count.plot.bar(title='Birds of Minnesota', ylabel='Number of species')

```

Hay demasiados nombres de categorías para el eje horizontal. Coloca las barras en horizontal para que las etiquetas sean más fáciles de leer, sin modificar los recuentos.

✅ Observa que usas Pandas para gestionar los datos y Matplotlib para crear el gráfico.

Como hay muchas categorías, coloca sus etiquetas en el eje vertical y usa barras horizontales:

```python
category_count = birds['Category'].value_counts()
plt.rcParams['figure.figsize'] = [6, 12]
category_count.plot.barh(xlabel='Number of species', ylabel='Category')
```

![categoría y longitud](../../../../translated_images/es/category-counts-02.0b9a0a4de42275ae.webp)

La categoría Ducks/Geese/Waterfowl tiene la mayor cantidad de especies registradas: 45. Esto no significa que contenga la mayor cantidad de aves individuales de Minnesota; el conjunto de datos no mide la abundancia. Incluye los recuentos por categoría en una tabla junto al gráfico para que los lectores puedan consultar los valores exactos sin depender de la imagen.

✅ Prueba otros recuentos con este conjunto de datos. ¿Hay algo que te sorprenda?

## Comparar datos

Puedes probar distintas comparaciones de datos agrupados creando nuevos ejes. Compara el valor de MaxLength de un ave según su categoría:

```python
lengths = birds.groupby('Category').agg(MinLength=('MinLength', 'min'),
                                       MaxLength=('MaxLength', 'max'))
plt.barh(y=lengths.index, width=lengths['MaxLength'])
plt.xlabel('Maximum length (cm)')
plt.rcParams['figure.figsize'] = [6, 12]
plt.show()
```

![comparación de datos](../../../../translated_images/es/category-length-02.7304bf519375c980.webp)

Compara los valores con lo que esperas de estas aves, pero consulta la tabla antes de aceptar el resultado. Que un gráfico parezca razonable no demuestra que las medidas subyacentes sean correctas.

Puedes crear visualizaciones de barras más interesantes superponiendo datos. Superpongamos la longitud mínima y máxima de una categoría de aves determinada:

```python
minLength = lengths['MinLength']
maxLength = lengths['MaxLength']
category = lengths.index

plt.barh(category, maxLength, label='Longest maximum')
plt.barh(category, minLength, label='Shortest minimum')
plt.xlabel('Length (cm)')
plt.legend()

plt.show()
```

Cada categoría tiene una barra para su longitud máxima más larga y otra para su longitud mínima más corta. Estos extremos pueden corresponder a especies distintas, así que la diferencia no representa el rango de crecimiento de un ave individual. Las imágenes históricas muestran versiones anteriores; usa la agregación explícita y la leyenda del código actual.

![valores superpuestos](../../../../translated_images/es/superimposed-02.f03058536baeb2ed.webp)

## 🚀 Reto

Este conjunto de datos sobre aves ofrece una gran cantidad de información sobre distintos tipos de aves de un ecosistema concreto. Busca otros conjuntos de datos sobre aves en internet. Practica la creación de gráficos y diagramas con estos datos para descubrir cosas que no sabías.

## [Cuestionario posterior a la lección](https://ff-quizzes.netlify.app/en/ds/quiz/17)

## Repaso y estudio autónomo

En esta primera lección has aprendido algo sobre cómo usar Matplotlib para visualizar cantidades. Investiga otras formas de trabajar con conjuntos de datos para visualizarlos. [Plotly](https://github.com/plotly/plotly.py) es una herramienta que no veremos en estas lecciones, así que echa un vistazo a lo que ofrece.

## Tarea

[Líneas, diagramas de dispersión y barras](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->