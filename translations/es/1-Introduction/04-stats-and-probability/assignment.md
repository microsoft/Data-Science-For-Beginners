# Pequeño estudio sobre diabetes

En esta tarea, trabajaremos con un pequeño conjunto de datos de pacientes con diabetes tomado de [aquí](https://www4.stat.ncsu.edu/~boos/var.select/diabetes.html).

|   | EDAD | SEXO | BMI | BP | S1 | S2 | S3 | S4 | S5 | S6 | Y  |
|---|-----|-----|-----|----|----|----|----|----|----|----|----|
| 0 | 59 | 2 | 32.1 | 101. | 157 | 93.2 | 38.0 | 4. | 4.8598 | 87 | 151 |
| 1 | 48 | 1 | 21.6 | 87.0 | 183 | 103.2 | 70. | 3. | 3.8918 | 69 | 75 |
| 2 | 72 | 2 | 30.5 | 93.0 | 156 | 93.6 | 41.0 | 4.0 | 4. | 85 | 141 |
| ... | ... | ... | ... | ...| ...| ...| ...| ...| ...| ...| ... |

## Instrucciones

* Abre el [cuaderno de la tarea](assignment.ipynb) en un entorno de Jupyter Notebook
* Completa todas las tareas indicadas en el cuaderno, a saber:
   * [ ] Calcula la media y la varianza de todos los valores
   * [ ] Representa diagramas de caja para BMI, BP e Y según la categoría SEX registrada; no infieras la identidad de género a partir de este código
   * [ ] ¿Cuál es la distribución de las variables Age, Sex, BMI e Y?
   * [ ] Prueba la correlación entre las distintas variables y la progresión de la enfermedad (Y)
   * [ ] Usa una prueba de Welch bilateral para comparar la media de Y entre las dos categorías SEX registradas; informa el estadístico, el valor p y las limitaciones

Ejecuta desde el directorio de esta lección usando el entorno Python raíz. El conjunto de datos incluido tiene **442 filas y 11 columnas**. Y es una medida cuantitativa de la progresión de la enfermedad después de un año. SEX es categórica pese a su codificación numérica, por lo que su media aritmética no representa una cantidad física significativa. S5 es el logaritmo de los triglicéridos séricos y S6 es el azúcar en sangre.

## Resultado de referencia

El [cuaderno de soluciones](solution/assignment.ipynb) se ejecuta desde su `solution` directorio. BMI y S5 tienen las correlaciones positivas más altas con Y entre las características. La prueba de Welch da un valor aproximado de `p = 0.3674`: con un umbral preseleccionado de 0,05, esto no constituye evidencia suficiente de que las medias de Y sean diferentes, pero tampoco demuestra que sean iguales ni aporta evidencia sobre la causalidad. Los histogramas por sí solos no prueban que los datos pertenezcan a una familia de distribuciones. Este ejercicio observacional histórico no constituye asesoramiento clínico.
   
## Rúbrica

Excelente | Adecuado | Necesita mejorar
--- | --- | -- |
Todas las tareas requeridas están completas, ilustradas gráficamente y explicadas | La mayoría de las tareas están completas; faltan explicaciones o conclusiones de los gráficos y/o de los valores obtenidos | Solo están completas tareas básicas, como calcular la media,/la varianza y elaborar gráficos básicos; no se extraen conclusiones de los datos

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->