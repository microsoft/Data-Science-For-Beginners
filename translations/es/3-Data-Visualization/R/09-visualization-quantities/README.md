# Visualización de cantidades

|![Apunte visual que resume formas de visualizar cantidades](../../../../../translated_images/es/09-Visualizing-Quantities.5c846edd805a5238.webp)|
|:---:|
| Visualización de cantidades - _Apunte visual de [@nitya](https://twitter.com/nitya)_ |

En esta lección, usarás R para comparar medidas y contar categorías en un conjunto de datos de especies de aves de Minnesota. Cada una de las 443 filas describe una especie, no un ave individual ni un estudio de población. También investigarás las medidas sospechosas en lugar de asumir que un conjunto de datos preparado está libre de errores.

## [Cuestionario previo a la lección](https://ff-quizzes.netlify.app/en/ds/quiz/16)

## Observar la envergadura con ggplot2

Una excelente biblioteca para crear gráficos y diagramas sencillos y sofisticados de diversos tipos es [ggplot2](https://cran.r-project.org/web/packages/ggplot2/index.html). En términos generales, el proceso de graficar datos con estas bibliotecas incluye identificar las partes de tu dataframe que quieres analizar, realizar las transformaciones necesarias en esos datos, asignar los valores de los ejes x e y, decidir qué tipo de gráfico mostrar y, por último, mostrarlo.

`ggplot2` sigue la [Gramática de los gráficos](https://en.wikipedia.org/wiki/Ggplot2): una forma de describir un gráfico como datos, correspondencias visuales y capas. Un **mapeo estético** conecta una columna con una propiedad visual, como la posición horizontal o el color. Una **geometría** especifica las marcas que se dibujarán, como puntos, líneas o barras.

> ✅ Gráfico = Datos + Estéticas + Geometría
>
> - Los datos se refieren al conjunto de datos
> - Las estéticas indican las variables que se estudiarán (variables x e y)
> - La geometría se refiere al tipo de gráfico (gráfico de líneas, gráfico de barras, etc.)

Elige la geometría más adecuada (tipo de gráfico) según tus datos y la historia que quieras contar con el gráfico. 

> - Para analizar tendencias a lo largo del tiempo: líneas
> - Para comparar valores de categorías: barras o columnas
> - Para mostrar cómo se relacionan las partes con el todo: circular
> - Para mostrar la distribución de una variable numérica: histograma o diagrama de caja
> - Para mostrar relaciones entre dos medidas: diagrama de dispersión

✅ También puedes consultar esta [hoja de referencia](https://nyu-cdsc.github.io/learningr/assets/data-visualization-2.1.pdf) descriptiva de ggplot2.

## Crear un gráfico de líneas sobre la envergadura de las aves

Abre la consola de R con el directorio de esta lección como directorio de trabajo e importa el conjunto de datos. Antes de empezar, prepara R con `ggplot2` y `dplyr` usando una fuente de paquetes aprobada por tu institución. Ningún ejemplo instala paquetes; consulta las [instrucciones de validación de R](../README.md).
> Nota: El conjunto de datos está en la raíz de este repositorio, en la `/data` carpeta.

Importemos el conjunto de datos y examinemos sus primeras filas. La función `head()` de R muestra seis filas de forma predeterminada; la tabla siguiente es un extracto de cinco filas.

```r
birds <- read.csv("../../../data/birds.csv",fileEncoding="UTF-8-BOM")
head(birds)
```

Los primeros registros de los datos mezclan texto y números:

|      | Name                         | ScientificName         | Category              | Order        | Family   | Genus       | ConservationStatus | MinLength | MaxLength | MinBodyMass | MaxBodyMass | MinWingspan | MaxWingspan |
| ---: | :--------------------------- | :--------------------- | :-------------------- | :----------- | :------- | :---------- | :----------------- | --------: | --------: | ----------: | ----------: | ----------: | ----------: |
|    0 | Black-bellied whistling-duck | Dendrocygna autumnalis | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        47 |        56 |         652 |        1020 |          76 |          94 |
|    1 | Fulvous whistling-duck       | Dendrocygna bicolor    | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        45 |        53 |         712 |        1050 |          85 |          93 |
|    2 | Snow goose                   | Anser caerulescens     | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        79 |        2050 |        4050 |         135 |         165 |
|    3 | Ross's goose                 | Anser rossii           | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |      57.3 |        64 |        1066 |        1567 |         113 |         116 |
|    4 | Greater white-fronted goose  | Anser albifrons        | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        81 |        1930 |        3310 |         130 |         165 |

Grafiquemos los valores de envergadura máxima. Las longitudes y las envergaduras se expresan en centímetros (cm), y la masa corporal, en gramos (g). Más adelante investigaremos los valores sospechosos.

```r
library("ggplot2")
ggplot(data=birds, aes(x=Name, y=MaxWingspan,group=1)) +
  geom_line() 
```

Aquí cargas el paquete `ggplot2` ya instalado con `library("ggplot2")`. `ggplot()` especifica el conjunto de datos y las variables de los ejes; `geom_line()` añade una línea. Los nombres de las aves no constituyen una serie temporal, así que esta primera línea sirve para explorar valores, no para demostrar una tendencia.

![Gráfico de líneas de MaxWingspan](../../../../../translated_images/es/MaxWingspan-lineplot.b12169f99d26fdd2.webp)

¿Qué observas de inmediato? Parece haber al menos un valor atípico: ¡qué envergadura tan grande!! Una envergadura de más de 2000 centímetros equivale a más de 20 metros. ¿Hay pterodáctilos vagando por Minnesota? Investiguémoslo.

Podrías ordenar las medidas en Excel para localizar estos valores inusuales. Aquí, sigue investigándolos directamente en el gráfico; no los corrijas sin comprobar la fuente y las unidades.

Añade etiquetas al eje x para mostrar de qué tipo de aves se trata:

```r
ggplot(data=birds, aes(x=Name, y=MaxWingspan,group=1)) +
  geom_line() +
  theme(axis.text.x = element_text(angle = 45, hjust=1))+
  xlab("Birds") +
  ylab("Wingspan (CM)") +
  ggtitle("Max Wingspan in Centimeters")
```

Especificamos el ángulo en `theme` y las etiquetas de los ejes x e y en `xlab()` y `ylab()` , respectivamente. La función `ggtitle()` asigna un nombre al gráfico/gráfico.

![Gráfico de líneas de MaxWingspan mejorado](../../../../../translated_images/es/MaxWingspan-lineplot-improved.04b73b4d5a59552a.webp)

Incluso con las etiquetas rotadas 45 grados, hay demasiadas para poder leerlas. Probemos otra estrategia: etiquetar solo los valores atípicos y colocar las etiquetas dentro del gráfico. Puedes usar un gráfico de dispersión para disponer de más espacio para las etiquetas:

```r
ggplot(data=birds, aes(x=Name, y=MaxWingspan,group=1)) +
  geom_point() +
  geom_text(aes(label=ifelse(MaxWingspan>500,as.character(Name),'')),hjust=0,vjust=0) + 
  theme(axis.title.x=element_blank(), axis.text.x=element_blank(), axis.ticks.x=element_blank()) +
  ylab("Wingspan (CM)") +
  ggtitle("Max Wingspan in Centimeters")
```

¿Qué ocurre aquí? Usaste la función `geom_point()` para graficar puntos de dispersión. Con ella, añadiste etiquetas para las aves cuyas `MaxWingspan > 500` y también ocultaste las etiquetas del eje x para despejar el gráfico. 

¿Qué descubres?

![Gráfico de dispersión de MaxWingspan](../../../../../translated_images/es/MaxWingspan-scatterplot.60dc9e0e19d32700.webp)

## Filtra tus datos

El águila calva y el halcón de las praderas tienen envergaduras registradas inusualmente grandes. Un **valor atípico** es un valor muy alejado de la mayoría de los demás; podría deberse a una discrepancia de unidades, un error de registro o una observación auténtica. El gráfico por sí solo no permite saber cuál es el caso. Crea un dataframe separado con envergaduras inferiores a 500 cm para comparar los valores restantes:

```r
birds_filtered <- subset(birds, MaxWingspan < 500)

ggplot(data=birds_filtered, aes(x=Name, y=MaxWingspan,group=1)) +
  geom_point() +
  ylab("Wingspan (CM)") +
  xlab("Birds") +
  ggtitle("Max Wingspan in Centimeters") + 
  geom_text(aes(label=ifelse(MaxWingspan>500,as.character(Name),'')),hjust=0,vjust=0) +
  theme(axis.text.x=element_blank(), axis.ticks.x=element_blank())
```

Creamos un dataframe separado `birds_filtered` para esta ilustración de envergaduras. Conserva los datos `birds` originales para los recuentos y otras medidas: una envergadura sospechosa no invalida la categoría ni la masa de un ave. Investiga las unidades en la fuente antes de corregir o eliminar una observación.

![Gráfico de dispersión de MaxWingspan mejorado](../../../../../translated_images/es/MaxWingspan-scatterplot-improved.7d0af81658c65f3e.webp)

Ahora que es más fácil comparar las envergaduras restantes, vuelve al conjunto de datos completo para abordar otras preguntas.

Aunque los gráficos de líneas y de dispersión pueden mostrar información sobre los valores de los datos y sus distribuciones, queremos centrarnos en los valores inherentes a este conjunto de datos. Podrías crear visualizaciones para responder las siguientes preguntas sobre cantidades:

> - ¿Cuántas especies incluidas pertenecen a cada categoría de aves?
> - ¿Cuántas especies incluidas tienen cada estado de conservación registrado?
> - ¿Cuántas especies incluidas pertenecen a cada género u orden (grupos de clasificación biológica)?

## Explora los gráficos de barras

Los gráficos de barras son útiles cuando necesitas mostrar agrupaciones de datos. Exploremos las categorías de aves que hay en este conjunto de datos para ver cuál es la más común según el número de especies.
Contemos las especies del conjunto de datos original. No apiles longitudes, masas y envergaduras: sus distintas unidades no se pueden sumar de forma significativa.

```r
library(dplyr)
birds_count <- count(birds, Category, sort = TRUE)
ggplot(birds_count, aes(Category, n)) +
  geom_col() + labs(y = "Number of species", title = "Birds of Minnesota")
```

La función [dplyr `count()` devuelve una fila por categoría.](https://dplyr.tidyverse.org/reference/count.html) usa estos recuentos como alturas de las barras. En total, suman las 443 especies. `geom_col()` Los nombres de las categorías se amontonan en el eje horizontal. Podemos hacer que sean más fáciles de leer sin cambiar los recuentos.

Como hay muchas categorías, coloca sus etiquetas en el eje vertical y usa barras horizontales:

cuenta las filas de cada categoría y

```r
birds_count<-dplyr::count(birds, Category, sort = TRUE)
birds_count$Category <- factor(birds_count$Category, levels = birds_count$Category)
ggplot(birds_count,aes(Category,n))+geom_col()+coord_flip()+ylab("Number of species")
```

`count()` ordena los recuentos de mayor a menor. Establecer los niveles del factor mantiene el orden de las categorías en el gráfico. `sort = TRUE` intercambia los ejes para producir barras horizontales. `coord_flip()` longitud por categoría

![La categoría Ducks](../../../../../translated_images/es/category-length.7e34c296690e85d6.webp)

Geese/Waterfowl tiene la mayor cantidad de especies incluidas: 45. Esto no significa que contenga la mayor cantidad de aves individuales de Minnesota; el conjunto de datos no mide la abundancia. Incluye/junto al gráfico en forma de tabla para que los lectores puedan consultar los valores exactos sin depender de la imagen. `birds_count` ✅ Prueba otros recuentos con este conjunto de datos. ¿Hay algo que te sorprenda?

Comparación de datos

## Puedes probar distintas comparaciones de datos agrupados creando nuevos ejes. Prueba a comparar MaxLength de las aves según su categoría:

Resumimos los datos

```r
birds_grouped <- birds %>%
  group_by(Category) %>%
  summarise(
  MaxLength = max(MaxLength, na.rm = T),
  MinLength = min(MinLength, na.rm = TRUE),
  .groups = "drop"
           ) %>%
  arrange(Category)
  
ggplot(birds_grouped,aes(Category,MaxLength))+geom_bar(stat="identity")+coord_flip()
```

originales por `birds` : la longitud máxima más larga y la longitud mínima más corta de cada categoría, en centímetros. Estos dos extremos pueden corresponder a especies distintas; no representan el rango de una sola ave. `Category`comparación de datos

![Compara los valores con lo que esperas de estas aves, pero comprueba la tabla antes de aceptar el resultado. Que un gráfico parezca plausible no demuestra que las medidas subyacentes sean correctas.](../../../../../translated_images/es/comparingdata.f486a450d61c7ca5.webp)

Puedes crear visualizaciones de barras más interesantes superponiendo datos. Superpongamos la longitud mínima y la máxima de una categoría de aves:

valores superpuestos

```r
ggplot(data=birds_grouped, aes(x=Category)) +
  geom_bar(aes(y=MaxLength), stat="identity", position ="identity",  fill='blue') +
  geom_bar(aes(y=MinLength), stat="identity", position="identity", fill='orange')+
  coord_flip()
```

![La barra azul muestra la longitud máxima registrada más larga de la categoría; la naranja, la longitud mínima registrada más corta. Están superpuestas, no sumadas. Presenta estos valores en una tabla y explica los colores para que los lectores no tengan que deducir qué significan las dos barras.](../../../../../translated_images/es/superimposed-values.5363f0705a1da416.webp)

🚀 Desafío

## Este conjunto de datos de aves ofrece abundante información sobre distintos tipos de aves de un ecosistema concreto. Busca en internet otros conjuntos de datos sobre aves. Practica la creación de gráficos y diagramas con esos datos para descubrir hechos que no conocías.

Cuestionario posterior a la lección

## [Repaso y estudio autónomo](https://ff-quizzes.netlify.app/en/ds/quiz/17)

## Has usado

para visualizar cantidades. Como práctica opcional, explora otra biblioteca de visualización, como `ggplot2` Lattice [o](https://stat.ethz.ch/R-manual/R-devel/library/lattice/html/Lattice.html) Plotly [, y compara cómo presenta los mismos datos.](https://github.com/plotly/plotly.R#readme)Tarea

## Líneas, diagramas de dispersión y barras

[Lines, Scatters, and Bars](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->