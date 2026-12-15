# Visualizaciones con R

Las alternativas de R en inglés abarcan las lecciones 09–12 con los mismos conjuntos de datos incluidos que la ruta de Python. La lección 13 usa el [proyecto compartido de redes JavaScript](../13-meaningful-visualizations/README.md), no una aplicación de R independiente.

Prepare una instalación de R actualmente compatible con **ggplot2 4.0 o posterior** y **dplyr 1.1 o posterior** antes de empezar. Use el proceso de paquetes del espejo CRAN aprobado por su organización/; los ejemplos de análisis nunca instalan paquetes ni descargan datos. No necesita tidyverse, lubridate, colorspace, webr ni waffle para estos ejemplos.

## Ejecutar una lección

Establezca el directorio de trabajo de R en el directorio que contiene el README de esa lección (por ejemplo `3-Data-Visualization/R/09-visualization-quantities`). Ejecute sus `r` Las rutas de datos, como `../../../data/birds.csv` son relativas a ese directorio. Las imágenes de ilustración existentes son históricas; el código define las etiquetas, la agregación y la semántica de los gráficos actuales.

Los paquetes requeridos se pueden comprobar sin instalar nada:

```r
stopifnot(requireNamespace("ggplot2", quietly=TRUE),
          requireNamespace("dplyr", quietly=TRUE))
stopifnot(packageVersion("ggplot2") >= "4.0.0",
          packageVersion("dplyr") >= "1.1.0")
sessionInfo()
```

## Validar los ejemplos en inglés

Desde la raíz del repositorio, con Python y `Rscript` en PATH:

```shell
python 3-Data-Visualization/tests/validate_r.py
```

El ejecutor extrae únicamente los bloques R de los cuatro README de lecciones en inglés, ejecuta cada secuencia en un **proceso nuevo** `Rscript --vanilla` , imprime los objetos ggplot en un PDF y comprueba los totales de los conjuntos de datos y la agregación. Nunca ejecuta bloques de instalación de shell ni contenido localizado. Los scripts, PDF y registros se escriben en ubicaciones ignoradas/; no se sobrescribe ningún cuaderno fuente ni ilustración. `3-Data-Visualization/artifacts/r`; no se sobrescribe ningún cuaderno fuente ni ilustración.

La falta de un entorno de ejecución R o de un paquete es una **condición de validación fallida**, , no un aprobado. Ejecute este comando en una máquina con R para comprobar sus cambios; las pruebas de cuadernos de Python o JavaScript no validan R. Consulte el [registro de validación](../../VALIDATION.md) del repositorio para distinguir entre la disponibilidad local del entorno de ejecución y las ejecuciones de CI de R completadas.

## Práctica y resultados esperados

- [09: Cantidades](09-visualization-quantities/README.md): 443 registros de especies de aves; los recuentos por categoría suman 443. Conserve en la fuente las observaciones sospechosas de envergadura.
- [10: Distribuciones](10-visualization-distributions/README.md): 193 registros de especies en el subconjunto de 1–60 g; intervalos compartidos y etiquetas de recuento precisas.
- [11: Proporciones](11-visualization-proportions/README.md): 8,124 observaciones de hongos; 4,208 comestibles y 3,916 venenosos. Un gráfico waffle de 1,000 mosaicos usa redondeo explícito.
- [12: Relaciones](12-visualization-relationships/README.md): 626 observaciones de miel de estado-/año; los totales y el rendimiento ponderado por colonias son distintos del precio estatal medio no ponderado.
- [13: Visualizaciones significativas](13-meaningful-vizualizations/README.md): ejercicio y tarea compartidos de grafos.

Las tareas siguen siendo trabajo del estudiante. La actividad de Excel es un ejercicio manual de revisión de gráficos; ejecutar estas comprobaciones no la completa.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->