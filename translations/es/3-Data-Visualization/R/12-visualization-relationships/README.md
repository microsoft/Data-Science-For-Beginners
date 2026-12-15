# Visualización de relaciones: todo About Honey 🍯

|![ Sketchnota de [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../../translated_images/es/12-Visualizing-Relationships.4466f9bd260f03dd.webp)|
|:---:|
|Visualización de relaciones - _Apunte visual de [@nitya](https://twitter.com/nitya)_ |

Siguiendo con nuestros ejemplos centrados en la naturaleza, explora las relaciones entre la producción de miel, el número de colonias, el rendimiento y el precio con un conjunto de datos derivado del [Departamento de Agricultura de Estados Unidos](https://www.nass.usda.gov/About_NASS/index.php). Las filas describen estados y años, no variedades de miel.

El conjunto de datos contiene 626 observaciones de estado informante/y año entre 1998 y 2012. Sus columnas registran el número de colonias, el rendimiento por colonia, la producción total, las existencias, el precio por libra y el valor de la producción. No todos los estados aparecen en todos los años.

Puedes preguntarte cómo varían la producción y el precio dentro de un estado, o comparar el rendimiento por colonia entre estados. El período coincide con informes sobre el [trastorno del colapso de las colonias](https://npic.orst.edu/envir/ccd.html), pero este conjunto de datos no contiene medidas directas de ese trastorno, de enfermedades ni de la salud de abejas individuales.

## [Cuestionario previo a la clase](https://ff-quizzes.netlify.app/en/ds/quiz/22)

Usa las funciones de `geom_point()` y `geom_line()` para explorar las [relaciones estadísticas](https://ggplot2.tidyverse.org/). Empieza con observaciones individuales y, después, resume explícitamente los valores necesarios para una línea anual.

## Diagramas de dispersión

Usa un diagrama de dispersión para mostrar cómo ha evolucionado el precio de la miel, año tras año y por estado. ggplot2, mediante `ggplot` y `geom_point`, agrupa convenientemente los datos por estado y muestra puntos de datos para variables tanto categóricas como numéricas. 

Empecemos importando los datos:

Inicia R en el directorio de esta lección con `ggplot2` ya instalado; consulta la [guía de configuración y validación de R](../README.md). Las 626 observaciones abarcan 44 estados informantes entre 1998 y 2012, con cobertura variable por año. La producción se mide en libras, el rendimiento en libras por colonia y los precios en USD nominales por libra (sin ajustar por inflación). Este conjunto de datos históricos no permite establecer las causas de los cambios en la salud de las abejas ni describir las condiciones actuales.

```r
honey=read.csv('../../../data/honey.csv')
head(honey)
```

Observa que los datos de la miel tienen varias columnas interesantes, como el año y el precio por libra. Exploremos estos datos agrupados por estado de EE. UU.:

| estado | numcol | yieldpercol | totalprod | stocks   | priceperlb | prodvalue | año |
| ----- | ------ | ----------- | --------- | -------- | ---------- | --------- | ---- |
| AL    | 16000  | 71          | 1136000   | 159000   | 0.72       | 818000    | 1998 |
| AZ    | 55000  | 60          | 3300000   | 1485000  | 0.64       | 2112000   | 1998 |
| AR    | 53000  | 65          | 3445000   | 1688000  | 0.59       | 2033000   | 1998 |
| CA    | 450000 | 83          | 37350000  | 12326000 | 0.62       | 23157000  | 1998 |
| CO    | 27000  | 72          | 1944000   | 1594000  | 0.7        | 1361000   | 1998 |
| FL    | 230000 | 98          |22540000   | 4508000  | 0.64       | 14426000  | 1998 |


Crea un diagrama de dispersión básico para mostrar la relación entre el precio por libra de la miel y el estado de origen en EE. UU. Haz que el eje `y` sea lo bastante alto para mostrar todos los estados:

```r
library(ggplot2)
ggplot(honey, aes(x = priceperlb, y = state)) +
  geom_point(colour = "blue")
```

![diagrama de dispersión 1](../../../../../translated_images/es/scatter1.86b8900674d88b26.webp)

Ahora asigna el año a una escala de color continua para mostrar cuándo se registró cada observación:

> ✅ Descubre las escalas [viridis](https://ggplot2.tidyverse.org/reference/scale_viridis.html), diseñadas para seguir siendo útiles ante formas comunes de deficiencia en la visión de los colores.

```r
ggplot(honey, aes(x = priceperlb, y = state, color=year)) +
  geom_point()+scale_color_viridis_c(name="Year")
```

![diagrama de dispersión 2](../../../../../translated_images/es/scatter2.4d1cbc693bad20e2.webp)

Consulta los valores reales de un estado en lugar de depender únicamente de los colores. El precio nominal de Arizona es más alto al final del período que al principio, pero no aumenta todos los años. Mantén la tabla junto al gráfico como forma accesible de consultar los valores exactos:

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


Otra forma de codificar el año es mediante el tamaño de los puntos. Los puntos más grandes representan años posteriores, no precios más altos; la posición horizontal sigue mostrando el precio. Conserva la leyenda de tamaño para distinguir estas codificaciones.

```r
ggplot(honey, aes(x = priceperlb, y = state)) +
  geom_point(aes(size = year),colour = "blue") +
  scale_size_continuous(range = c(0.25, 3))
```

Puedes ver cómo aumenta gradualmente el tamaño de los puntos.

![diagrama de dispersión 3](../../../../../translated_images/es/scatter3.722d21e6f20b3ea2.webp)

¿Podrían los cambios en la producción ayudar a explicar los patrones de precios? Es una pregunta que se debe investigar, no una conclusión. Estos registros por sí solos no permiten distinguir entre la oferta, la demanda, la inflación, los cambios en la recopilación de datos o los efectos ambientales. Empieza comparando los resúmenes anuales.

## Gráficos de líneas

Pregunta: ¿Hay un aumento claro del precio de la miel por libra año tras año? La forma más sencilla de averiguarlo es crear un único gráfico de líneas:

```r
annual <- aggregate(cbind(totalprod, numcol) ~ year, honey, sum)
prices <- aggregate(priceperlb ~ year, honey, mean)
annual <- merge(annual, prices, by="year")
annual$yieldpercol <- annual$totalprod / annual$numcol
ggplot(annual, aes(year, priceperlb)) +
  geom_line() + labs(x="Year", y="Mean state price (USD/lb)")
```

`priceperlb` es la media no ponderada de los precios de los estados informantes, no un precio nacional ponderado. `totalprod` y `numcol` son los totales de los estados informantes; `yieldpercol` es la producción total dividida entre el total de colonias. `geom_line()` conecta estos resúmenes anuales explícitos sin suavizado ni banda de confianza. Un intervalo alrededor de las medias estatales no mediría la incertidumbre de un total nacional.

El precio medio estatal suele aumentar a lo largo de todo el período, pero no todos los años. Por ejemplo, sube de aproximadamente $1.37/por libra en 2002 a $1.49/por libra en 2003, y luego baja a $1.28/por libra en 2004. El número de estados informantes también cambia de 44 a 41 en 2004.

![gráfico de líneas 1](../../../../../translated_images/es/line1.299b576fbb2a59e6.webp)

¿Aumentó o disminuyó la producción de miel de los estados informantes entre 2002 y 2003? Compara los totales anuales:

```r
ggplot(annual, aes(year, totalprod)) +
  geom_line() + labs(x="Year", y="Reporting-state production (lb)")
```

![gráfico de líneas 2](../../../../../translated_images/es/line2.3b18fcda7176ceba.webp)

La producción aumenta de 171 265 000 lb en 2002 a 181 372 000 lb en 2003, con 44 estados informantes en ambos años. Tanto la producción como el precio medio estatal aumentaron durante ese intervalo; una explicación simple de que «menos producción significa un precio más alto» no describe esta comparación.

Esta comparación no identifica la causa del cambio de precio. A continuación, examina las observaciones a nivel estatal para ver qué patrones quedan ocultos en los totales anuales.

## Cuadrículas de facetas

Una **cuadrícula de facetas** repite el mismo gráfico en paneles separados para grupos de observaciones (en este caso, un año por panel). Usa las mismas variables y escalas en los ejes para facilitar las comparaciones. ggplot2 representa cada observación de estado/y año como un punto; no unas estados diferentes con una línea, porque no tienen un orden natural en este eje.

Crea una cuadrícula de facetas mediante `facet_wrap` tal como recomienda [la documentación de ggplot2](https://ggplot2.tidyverse.org/reference/facet_wrap.html). 

```r
ggplot(honey, aes(x=yieldpercol, y=numcol)) +
  geom_point() + facet_wrap(vars(year), ncol=3) +
  labs(x="Yield per colony (lb)", y="Number of colonies")
```

En esta visualización, puedes comparar el rendimiento por colonia y el número de colonias año tras año, uno al lado del otro, con un ajuste de 3 para el salto de línea de las columnas:

![cuadrícula de facetas](../../../../../translated_images/es/facet.491ad90d61c2a7cc.webp)

Busca estados con un número de colonias o rendimientos inusualmente altos y verifica cualquier punto de interés con la tabla. Que los paneles parezcan similares no demuestra que las condiciones no hayan cambiado.

## Gráficos de líneas con dos ejes

Un **gráfico de líneas con dos ejes** comparte un eje horizontal, pero asigna una escala vertical distinta a cada serie. Las funciones de R `par()` y `plot()` permiten comparar el número total de colonias con el rendimiento por colonia, que tienen unidades distintas. Interpreta cada línea con respecto a su propio eje etiquetado:


```r
old_par <- par(mar=c(5, 4, 4, 4) + 0.3)
plot(annual$year, annual$numcol, col="blue", type="l",
     xlab="Year", ylab="Reporting-state colonies")
par(new=TRUE)
plot(annual$year, annual$yieldpercol, col="red", type="l",
     axes=FALSE, xlab="", ylab="")
axis(side=4, at=pretty(range(annual$yieldpercol)))
mtext("Colony-weighted yield (lb)", side=4, line=3)
legend("topright", c("Total colonies", "Weighted yield"), col=c("blue", "red"), lty=1)
par(old_par)
```

![gráficos superpuestos](../../../../../translated_images/es/dual-line.fc4665f360a54018.webp)

Los dos ejes usan escalas elegidas de forma independiente; sus cruces no implican igualdad de valores ni causalidad. Como alternativa, prueba con gráficos separados y alineados verticalmente. Las imágenes históricas de arriba son anteriores a los totales explícitos y a las facetas de dispersión: interpreta el código actual, el período 1998–2012 y la cobertura cambiante de los estados informantes, no la salud actual de las abejas.

¡Vamos, abejas, vamos!!

🐝❤️

## 🚀 Desafío

En esta lección, aprendiste un poco más sobre otros usos de los diagramas de dispersión y las cuadrículas de líneas, incluidas las cuadrículas de facetas. Ponte a prueba creando una cuadrícula de facetas con otro conjunto de datos, quizá uno que hayas usado antes de estas lecciones. Observa cuánto tardas en crearla y ten cuidado con la cantidad de cuadrículas que necesitas dibujar con estas técnicas.

## [Cuestionario posterior a la clase](https://ff-quizzes.netlify.app/en/ds/quiz/23)

## Repaso y estudio autónomo

Los gráficos de líneas pueden ser sencillos o bastante complejos. Lee un poco la [documentación de ggplot2](https://ggplot2.tidyverse.org/reference/geom_path.html#:~:text=geom_line()%20connects%20them%20in,which%20cases%20are%20connected%20together) sobre las distintas formas de crearlos. Prueba a mejorar los gráficos de líneas que creaste en esta lección con otros métodos indicados en la documentación.

## Tarea

[Sumérgete en la colmena](../../12-visualization-relationships/assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->