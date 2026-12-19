# Visualización de proporciones

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../../translated_images/es/11-Visualizing-Proportions.3e82f24af94d206e.webp)|
|:---:|
|Visualización de proporciones - _Apunte visual de [@nitya](https://twitter.com/nitya)_ |

En esta lección, visualizarás **proporciones**: recuentos de categorías divididos entre el número total de observaciones. El conjunto de datos de hongos Agaricus/Lepiota contiene 8.124 muestras hipotéticas con 23 columnas. El número de filas no representa un recuento de especies distintas ni una estimación de su abundancia en la naturaleza.

Estas muestras sirven para aprender análisis de datos, no para decidir si un hongo real es seguro para comer. Compararás tres formas de mostrar partes de un todo:

- Gráficos circulares 🥧
- Gráficos de anillo 🍩
- Gráficos de waffle 🧇

> 💡 Usa los ejemplos de ggplot2 de esta lección para explorar el conjunto de datos de hongos. El repositorio de [Charticulator](https://github.com/microsoft/charticulator) de Microsoft está archivado; sus tutoriales históricos no son una ruta de aprendizaje obligatoria ni mantenida.

## [Cuestionario previo a la lección](https://ff-quizzes.netlify.app/en/ds/quiz/20)

## Conoce tus hongos 🍄

Inicia R en el directorio de esta lección con `ggplot2` y `dplyr` ya instalados; consulta la [guía de configuración y validación de R](../README.md). Estas muestras hipotéticas de hongos sirven para aprender análisis, no para identificar hongos seguros o comestibles. Vamos a importarlas:

```r
mushrooms = read.csv('../../../data/mushrooms.csv')
head(mushrooms)
```

Se imprime una tabla con datos muy útiles para el análisis:


| class     | cap-shape | cap-surface | cap-color | bruises | odor    | gill-attachment | gill-spacing | gill-size | gill-color | stalk-shape | stalk-root | stalk-surface-above-ring | stalk-surface-below-ring | stalk-color-above-ring | stalk-color-below-ring | veil-type | veil-color | ring-number | ring-type | spore-print-color | population | habitat |
| --------- | --------- | ----------- | --------- | ------- | ------- | --------------- | ------------ | --------- | ---------- | ----------- | ---------- | ------------------------ | ------------------------ | ---------------------- | ---------------------- | --------- | ---------- | ----------- | --------- | ----------------- | ---------- | ------- |
| Venenoso | Convexo    | Liso      | Marrón     | Con magulladuras | Picante | Libre            | Cercano        | Estrecho    | Negro      | En expansión   | Igual      | Liso                   | Liso                   | Blanco                  | Blanco                  | Parcial   | Blanco      | Uno         | Colgante   | Negro             | Disperso  | Urbano   |
| Comestible    | Convexo    | Liso      | Amarillo    | Con magulladuras | Almendra  | Libre            | Cercano        | Ancho     | Negro      | En expansión   | Maza       | Liso                   | Liso                   | Blanco                  | Blanco                  | Parcial   | Blanco      | Uno         | Colgante   | Marrón             | Numeroso   | Hierbas |
| Comestible    | Campana      | Liso      | Blanco     | Con magulladuras | Anís   | Libre            | Cercano        | Ancho     | Marrón      | En expansión   | Maza       | Liso                   | Liso                   | Blanco                  | Blanco                  | Parcial   | Blanco      | Uno         | Colgante   | Marrón             | Numeroso   | Praderas |
| Venenoso | Convexo | Escamoso | Blanco | Con magulladuras | Picante | Libre | Cercano | Estrecho | Marrón | En expansión | Igual | Liso | Liso | Blanco | Blanco | Parcial | Blanco | Uno | Colgante | Negro | Disperso | Urbano |
| Comestible | Convexo | Liso | Verde | Sin magulladuras | Ninguno | Libre | Apiñado | Ancho | Negro | Ahusado | Igual | Liso | Liso | Blanco | Blanco | Parcial | Blanco | Uno | Efímero | Marrón | Abundante | Hierbas |
| Comestible | Convexo | Escamoso | Amarillo | Con magulladuras | Almendra | Libre | Cercano | Ancho | Marrón | En expansión | Maza | Liso | Liso | Blanco | Blanco | Parcial | Blanco | Uno | Colgante | Negro | Numeroso | Hierbas |
      
Las columnas describen categorías mediante texto. Para representar proporciones, cuenta las filas de cada categoría; no necesitas asignar números arbitrarios a los nombres de las categorías. `names()` enumera los nombres de las columnas, no sus tipos de datos. De forma predeterminada, `read.csv()` cambia los guiones de los nombres de las columnas por puntos, por eso el código usa `cap.color` en lugar de `cap-color`:

```r
names(mushrooms)
```

El resultado es:

```output
[1] "class"                    "cap.shape"               
 [3] "cap.surface"              "cap.color"               
 [5] "bruises"                  "odor"                    
 [7] "gill.attachment"          "gill.spacing"            
 [9] "gill.size"                "gill.color"              
[11] "stalk.shape"              "stalk.root"              
[13] "stalk.surface.above.ring" "stalk.surface.below.ring"
[15] "stalk.color.above.ring"   "stalk.color.below.ring"  
[17] "veil.type"                "veil.color"              
[19] "ring.number"              "ring.type"               
[21] "spore.print.color"        "population"              
[23] "habitat"            
```

Agrupa las filas por la columna `class` y luego usa `n()` para contar las muestras de cada grupo:

```r
library(dplyr)
grouped=mushrooms %>%
  group_by(class) %>%
  summarise(count=n())
```


Imprime el nuevo resumen `grouped`; las filas originales de `mushrooms` siguen disponibles:

```r
print(grouped)
```


| clase | recuento |
| --------- | --------- |
| Comestible | 4208 |
| Venenoso| 3916 |



Si sigues el orden que se muestra en esta tabla para crear las etiquetas de categoría de clase, puedes crear un gráfico circular. 

## Gráficos circulares!

Un **gráfico circular** divide un círculo en sectores proporcionales a los recuentos. Las dos clases forman un total de 8.124 muestras: un 51,8 % comestibles y un 48,2 % venenosos. Deja la tabla junto al gráfico para que los lectores no tengan que estimar los valores a partir de los ángulos de los sectores.

```r
pie(grouped$count,grouped$class, main="Edible?")
```

¡Voilà! Un gráfico circular que muestra las proporciones de estos datos según estas dos clases de hongos. Es muy importante que el orden de las etiquetas sea correcto, sobre todo en este caso, así que asegúrate de verificar el orden en que se construye la matriz de etiquetas.!

![gráfico circular](../../../../../translated_images/es/pie1-wb.685df063673751f4.webp)

## Gráficos de anillo!

Un gráfico de anillo es un gráfico circular algo más interesante visualmente, con un agujero en el centro. Veamos nuestros datos con este método.

Observa los distintos hábitats donde crecen los hongos:

```r
library(dplyr)
habitat=mushrooms %>%
  group_by(habitat) %>%
  summarise(count=n())
print(habitat)
```

El resultado es:

| hábitat| recuento |
| --------- | --------- |
| Hierbas    | 2148 |
| Hojas| 832 |
| Praderas    | 292 |
| Caminos| 1144 |
| Urbano    | 368 |
| Desechos| 192 |
| Madera| 3148 |


En este caso, agrupas los datos por hábitat. Hay 7 hábitats, así que úsalos como etiquetas para el gráfico de anillo:

```r
library(ggplot2)
ggplot(habitat, aes(x=2, y=count, fill=habitat)) +
  geom_col(width=1, color="white") +
  coord_polar(theta="y") + xlim(0.5, 2.5) +
  theme_void() + labs(title="Mushroom habitats", fill="Habitat")
```

![gráfico de anillo](../../../../../translated_images/es/donut-wb.34e6fb275da9d834.webp)

Este código solo usa ggplot2: una columna apilada se convierte en un anillo mediante coordenadas polares. Las etiquetas y los recuentos provienen de la misma columna de hábitat.

Para siete categorías, suele ser más fácil comparar un gráfico de barras horizontal con etiquetas que comparar sectores. Mantén la tabla de recuentos de hábitats junto a cualquiera de los gráficos para que los valores estén disponibles sin depender del color.

Ahora que sabes agrupar los datos y mostrarlos como un gráfico circular o de anillo, puedes explorar otros tipos de gráficos. Prueba un gráfico de waffle, que es simplemente otra forma de explorar cantidades.

## Gráficos de waffle!

Un gráfico de waffle muestra proporciones como una cuadrícula de cuadrados. Podemos crearlo con ggplot2, que ya está cargado, sin instalar otro paquete durante el análisis.

Selecciona un segmento de los datos para agruparlo:

```r
library(dplyr)
cap_color=mushrooms %>%
  group_by(cap.color) %>%
  summarise(count=n())
print(cap_color)
```

Crea un gráfico de waffle generando etiquetas y agrupando después los datos:

```r
quotas <- cap_color$count / sum(cap_color$count) * 1000
tile_counts <- floor(quotas)
remaining <- 1000 - sum(tile_counts)
if (remaining > 0) {
  largest <- order(quotas - tile_counts, decreasing=TRUE)[seq_len(remaining)]
  tile_counts[largest] <- tile_counts[largest] + 1
}
tiles <- data.frame(
  x=rep(seq_len(50), 20), y=rep(seq_len(20), each=50),
  color=rep(cap_color$cap.color, tile_counts))
palette <- c(Brown="brown", Buff="tan", Cinnamon="maroon", Green="green",
             Pink="pink", Purple="purple", Red="red", White="whitesmoke", Yellow="yellow")
ggplot(tiles, aes(x, y, fill=color)) +
  geom_tile(color="white") + coord_equal() + theme_void() +
  scale_fill_manual(values=palette) +
  labs(title="Mushroom cap colors — each tile is approximately 0.1%", fill="Cap color")
```

El método de restos mayores empieza con mosaicos enteros y luego asigna los mosaicos restantes a las fracciones más grandes. Los 1.000 mosaicos suman el 100 %; la diferencia entre cada categoría y su proporción exacta es inferior a un mosaico. Los nombres de los colores corresponden a las categorías, no a un orden supuesto.

![gráfico de waffle](../../../../../translated_images/es/waffle.aaa75c5337735a6e.webp)

Has practicado tres formas de mostrar partes de un todo. Antes de elegir una, comprueba que las categorías no se solapen y que sus recuentos sumen el total indicado. Mantén disponibles los recuentos exactos y usa un gráfico de barras cuando las comparaciones precisas sean más importantes que mostrar la relación entre las partes y el todo.

## 🚀 Desafío

Usa ggplot2 para comparar los recuentos de las mismas categorías en un gráfico circular y uno de barras. Mantén coherentes las etiquetas y los colores de las categorías, y explica cuál de los gráficos facilita más la comparación de diferencias pequeñas.

## [Cuestionario posterior a la lección](https://ff-quizzes.netlify.app/en/ds/quiz/21)

## Repaso y estudio autónomo

A veces no queda claro cuándo usar un gráfico circular, de anillo o de waffle. Aquí tienes algunos artículos sobre el tema:

https://www.beautiful.ai/blog/battle-of-the-charts-pie-chart-vs-donut-chart

https://medium.com/@hypsypops/pie-chart-vs-donut-chart-showdown-in-the-ring-5d24fd86a9ce

https://www.mit.edu/~mbarker/formula1/f1help/11-ch-c6.htm

https://medium.datadriveninvestor.com/data-visualization-done-the-right-way-with-tableau-waffle-chart-fdf2a19be402

Investiga para encontrar más información sobre esta difícil decisión.

## Tarea

[Pruébalo en Excel](../../11-visualization-proportions/assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->