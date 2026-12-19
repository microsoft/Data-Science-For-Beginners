# Visualización de distribuciones

|![Apunte visual que resume las distribuciones y los histogramas](../../../../../translated_images/es/10-Visualizing-Distributions.8097fd8abd7221a1.webp)|
|:---:|
| Visualización de distribuciones - _Apunte visual de [@nitya](https://twitter.com/nitya)_ |

En la lección anterior, investigaste valores sospechosos de envergadura y comparaste las categorías de aves por longitud. Aquí explorarás cómo se distribuyen las mediciones entre las especies enumeradas. Un valor sospechoso merece investigarse; un valor atípico no es automáticamente un error.

## [Cuestionario previo a la lección](https://ff-quizzes.netlify.app/en/ds/quiz/18)

## Explora el conjunto de datos de aves

Otra forma de profundizar en los datos es observar su distribución, es decir, cómo se organizan a lo largo de un eje. Por ejemplo, quizá quieras conocer la distribución general de la envergadura máxima o la masa corporal máxima de las aves de Minnesota en este conjunto de datos. 

Inicia R en el directorio de esta lección con `ggplot2` ya instalado (consulta la [guía de configuración y validación de R](../README.md)). Conserva todas las aves para los histogramas de masa corporal: el filtro que usa solo la envergadura de la lección 09 no se aplica a la masa.

```r
library(ggplot2)

birds <- read.csv("../../../data/birds.csv",fileEncoding="UTF-8-BOM")

birds_filtered <- birds
head(birds_filtered)
```

|      | Name                         | ScientificName         | Category              | Order        | Family   | Genus       | ConservationStatus | MinLength | MaxLength | MinBodyMass | MaxBodyMass | MinWingspan | MaxWingspan |
| ---: | :--------------------------- | :--------------------- | :-------------------- | :----------- | :------- | :---------- | :----------------- | --------: | --------: | ----------: | ----------: | ----------: | ----------: |
|    0 | Pato silbador de vientre negro | Dendrocygna autumnalis | Patos/Gansos/Aves acuáticas | Anseriformes | Anatidae | Dendrocygna | LC                 |        47 |        56 |         652 |        1020 |          76 |          94 |
|    1 | Pato silbador canelo       | Dendrocygna bicolor    | Patos/Gansos/Aves acuáticas | Anseriformes | Anatidae | Dendrocygna | LC                 |        45 |        53 |         712 |        1050 |          85 |          93 |
|    2 | Ánsar nival                   | Anser caerulescens     | Patos/Gansos/Aves acuáticas | Anseriformes | Anatidae | Anser       | LC                 |        64 |        79 |        2050 |        4050 |         135 |         165 |
|    3 | Ánsar de Ross                 | Anser rossii           | Patos/Gansos/Aves acuáticas | Anseriformes | Anatidae | Anser       | LC                 |      57.3 |        64 |        1066 |        1567 |         113 |         116 |
|    4 | Ánsar careto grande  | Anser albifrons        | Patos/Gansos/Aves acuáticas | Anseriformes | Anatidae | Anser       | LC                 |        64 |        81 |        1930 |        3310 |         130 |         165 |

En general, puedes observar rápidamente cómo se distribuyen los datos con un diagrama de dispersión, como hicimos en la lección anterior:

```r
ggplot(data=birds_filtered, aes(x=Order, y=MaxLength,group=1)) +
  geom_point() +
  ggtitle("Max Length per order") + coord_flip()
```

![longitud máxima por orden](../../../../../translated_images/es/max-length-per-order.e5b283d952c78c12.webp)

Cada punto representa la longitud máxima de una especie, en centímetros, agrupada por orden biológico. Para ver cuántas especies corresponden a cada intervalo de una medición, usa un histograma.

## Trabajar con histogramas

Un **histograma** divide los valores numéricos en intervalos llamados **intervalos**, y luego cuenta las observaciones de cada intervalo. A diferencia de un gráfico de barras de categorías con nombre, su eje horizontal sigue una escala numérica. En ggplot2, `geom_histogram()` dibuja estas barras. Aquí, cada fila cuenta una especie, no un ave individual.

```r
ggplot(data = birds_filtered, aes(x = MaxBodyMass)) + 
  geom_histogram(bins=10)+labs(x="Maximum body mass (g)", y="Number of species")
```

![distribución de todo el conjunto de datos](../../../../../translated_images/es/distribution-over-the-entire-dataset.d22afd3fa96be854.webp)

La mayoría de las especies enumeradas tienen una masa corporal máxima inferior a 2.000 g. Prueba con 30 intervalos en lugar de 10 para ver más detalles. La elección de los intervalos cambia la visualización, no las observaciones subyacentes:

```r
ggplot(data = birds_filtered, aes(x = MaxBodyMass)) +
  geom_histogram(bins=30)+labs(x="Maximum body mass (g)", y="Number of species")
```

![distribución con 30 intervalos](../../../../../translated_images/es/distribution-30bins.6a3921ea7a421bf7.webp)

La distribución completa está **sesgada a la derecha**: la mayoría de las observaciones se encuentran en el extremo inferior, con una cola larga hacia masas mayores. Para estudiar las especies más pequeñas, selecciona un subconjunto, pero describe claramente el filtro, porque el nuevo gráfico ya no representa a todas las especies.

Filtra los datos para incluir solo las aves cuya masa corporal máxima sea superior a 1 e inferior a 60 gramos, y muestra 40 `bins`:

```r
birds_filtered_1 <- subset(birds_filtered, MaxBodyMass > 1 & MaxBodyMass < 60)
ggplot(data = birds_filtered_1, aes(x = MaxBodyMass)) + 
  geom_histogram(bins=40)+labs(x="Maximum body mass (g)", y="Number of species")
```

![histograma filtrado](../../../../../translated_images/es/filtered-histogram.6bf5d2bfd8253322.webp)

✅ Para volver a las 443 especies, usa `data=birds` en lugar de `data=birds_filtered_1`. Mantén `aes(x=MaxBodyMass)` para seleccionar la misma medición.

El histograma también permite probar algunas mejoras atractivas de color y etiquetado:

Un **histograma 2D** divide dos ejes numéricos en intervalos rectangulares. El color de cada rectángulo muestra cuántas observaciones corresponden a ese par de intervalos. Compara la masa corporal máxima en gramos con la longitud máxima en centímetros:

```r
ggplot(data=birds_filtered_1, aes(x=MaxBodyMass, y=MaxLength) ) +
  geom_bin2d() +scale_fill_continuous(type = "viridis")
```

La escala de color muestra el número de especies, no la intensidad de una correlación. Observa dónde se agrupan las observaciones y luego comprueba si una relación aparente persiste con distintas elecciones de intervalos.

![gráfico 2D](../../../../../translated_images/es/2d-plot.c504786f439bd7eb.webp)

Los histogramas funcionan bien de forma predeterminada con datos numéricos. ¿Y si necesitas ver distribuciones según datos de texto? 

## Explora las distribuciones del conjunto de datos con datos de texto 

Este conjunto de datos también incluye información útil sobre la categoría y el género, la especie y la familia de cada ave, así como su estado de conservación. Profundicemos en esta información sobre conservación. ¿Cuál es la distribución de las aves según su estado de conservación?

> ✅ En el conjunto de datos se usan varias siglas para describir el estado de conservación. Estas siglas provienen de la [Lista Roja de la UICN](https://www.iucnredlist.org/), una organización que cataloga el estado de las especies.
> 
> - CR: En peligro crítico
> - EN: En peligro
> - EX: Extinta
> - LC: Preocupación menor
> - NT: Casi amenazada
> - VU: Vulnerable

Agrupa las envergaduras mínimas según el estado de conservación y usa límites de intervalos compartidos. Un histograma apilado suma los recuentos verticalmente; uno superpuesto dibuja barras transparentes unas sobre otras sin sumar las alturas. Conserva los códigos de estado originales y asigna las etiquetas por nombre, no según su orden circunstancial.

```r
status_labels <- c(EX="Extinct", CR="Critically Endangered", EN="Endangered",
                   NT="Near Threatened", VU="Vulnerable", LC="Least Concern")
status_colors <- c(EX="red", CR="orange", EN="gold", NT="green", VU="blue", LC="grey")
bin_edges <- seq(min(birds_filtered_1$MinWingspan), max(birds_filtered_1$MinWingspan), length.out=21)
ggplot(data=birds_filtered_1, aes(x = MinWingspan, fill = ConservationStatus)) +
  geom_histogram(position="stack", breaks=bin_edges) +
  scale_fill_manual(name="Conservation status", values=status_colors, labels=status_labels) +
  labs(x="Minimum wingspan (cm)", y="Number of species")
```

![envergadura y estado de conservación](../../../../../translated_images/es/wingspan-conservation-collation.4024e9aa6910866a.webp)

El subconjunto de 193 especies contiene LC=179, NT=10, VU=3 y EN=1. Los recuentos brutos reflejan sobre todo el grupo LC; no demuestran que la envergadura prediga el estado de conservación. Las imágenes históricas muestran versiones anteriores; usa las etiquetas de intervalos compartidos y los totales del código actual.

## Gráficos de densidad

Una **estimación de densidad kernel (KDE)** traza una estimación suavizada de una distribución numérica. Su eje vertical representa la densidad de probabilidad, no un recuento: el área bajo una curva normalizada es 1. Esto no tiene relación con la densidad de población de aves, para la que se necesitarían recuentos de aves individuales por unidad de superficie.

Usa `geom_density()` para estimar la distribución de la envergadura mínima:

```r
ggplot(data = birds_filtered_1, aes(x = MinWingspan)) + 
  geom_density()
```

![gráfico de densidad](../../../../../translated_images/es/density-plot.675ccf865b76c690.webp)

La curva resume las mismas observaciones de envergadura mínima que el histograma, pero su altura no se puede comparar directamente con la altura de una barra de recuento. El suavizado puede ocultar estructuras o extenderse más allá de los límites de medición válidos. Ahora estima la distribución de la masa corporal máxima a partir de sus observaciones:

```r
ggplot(data = birds_filtered_1, aes(x = MaxBodyMass)) + 
  geom_density()
```

![densidad de masa corporal](../../../../../translated_images/es/bodymass-smooth.d31ce526d82b0a1f.webp)

El **ancho de banda** controla el suavizado. Un valor más pequeño `adjust` revela más variación local; un valor mayor suaviza más. Ningún ajuste es automáticamente más preciso:

```r
ggplot(data = birds_filtered_1, aes(x = MaxBodyMass)) + 
  geom_density(adjust = 1/5)
```

![masa corporal menos suavizada](../../../../../translated_images/es/less-smooth-bodymass.10f4db8b683cc17d.webp)

✅ Lee sobre los parámetros disponibles para este tipo de gráfico y experimenta!

Compara las distribuciones de masa corporal por orden biológico. La curva de cada grupo tiene un área de 1, así que comparas formas y no tamaños de grupo. Mantén una tabla de recuentos junto al gráfico para mostrar cuántos datos respaldan cada curva:

```r
density_groups <- split(birds_filtered_1, birds_filtered_1$Order)
density_groups <- Filter(function(group) nrow(group) >= 5 &&
                           length(unique(group$MaxBodyMass)) > 1, density_groups)
density_birds <- do.call(rbind, density_groups)
ggplot(data=density_birds,aes(x = MaxBodyMass, fill = Order)) +
  geom_density(alpha=0.5)
```

Solo los grupos con al menos cinco observaciones variables reciben una curva de densidad. Esta precaución didáctica evita ajustar una curva suavizada a una sola observación; no es una garantía estadística. Examina los grupos pequeños con puntos en su lugar.
![masa corporal por orden](../../../../../translated_images/es/bodymass-per-order.9d2b065dd931b928.webp)

## 🚀 Desafío

Busca ejemplos de histogramas utilizados en otro campo. ¿Qué medición se representa, qué cuenta cada intervalo y cómo afecta el ancho de los intervalos a la interpretación? Un gráfico más complejo no es automáticamente más útil.

## [Cuestionario posterior a la lección](https://ff-quizzes.netlify.app/en/ds/quiz/19)

## Repaso y estudio autónomo

Usaste `ggplot2` para comparar distribuciones numéricas. Para practicar más, explora `geom_density_2d()`, que dibuja líneas de contorno de la densidad estimada para dos variables numéricas. Lee [la documentación](https://ggplot2.tidyverse.org/reference/geom_density_2d.html) y compara los contornos con un diagrama de dispersión de las mismas observaciones.

## Tarea

[Aplica tus habilidades](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->