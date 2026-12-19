# Tarea de procesamiento de datos en Python

En esta tarea, te pediremos que amplíes el código que empezamos a desarrollar en nuestros desafíos. La tarea consta de dos partes:

## Modelado de la propagación de la COVID-19

 - [ ] Representa la razón de crecimiento de casos notificados en cuatro días del cuaderno para entre 5 y 6 países, en fechas coincidentes; indícala como un indicador indirecto, no como una estimación validada de Rₜ
 - [ ] Observa cómo se correlacionan el número de muertes y recuperaciones con el número de casos de infección.
 - [ ] Compara las curvas de casos/y muertes desplazadas, y analiza los retrasos en la notificación y las anomalías. Explica por qué las curvas agregadas no permiten determinar la duración de la enfermedad de una persona.
 - [ ] Calcula una razón descriptiva de muertes notificadas/y casos notificados, con un tratamiento explícito de ceros y/valores ausentes. Explica por qué no es una tasa de letalidad por infección y cómo afectan a esta la detección incompleta de casos y el seguimiento.

## Análisis de artículos sobre la COVID-19

- [ ] Crea una matriz de coocurrencia de distintos medicamentos y observa cuáles aparecen juntos con frecuencia (es decir, se mencionan en un mismo resumen). Puedes modificar el código para crear matrices de coocurrencia de medicamentos y diagnósticos.
- [ ] Visualiza esta matriz con un mapa de calor.
- [ ] Como objetivo adicional, visualiza la coocurrencia de medicamentos mediante un [diagrama de cuerdas](https://en.wikipedia.org/wiki/Chord_diagram). [Esta biblioteca](https://pypi.org/project/chord/) puede ayudarte a dibujar un diagrama de cuerdas.
- [ ] Como otro objetivo adicional, extrae las dosis de distintos medicamentos (como **400 mg** en *toma 400 mg de cloroquina a diario*) mediante expresiones regulares y crea un dataframe que muestre las distintas dosis de cada medicamento. **Nota:**: ten en cuenta los valores numéricos que aparecen muy cerca del nombre del medicamento en el texto.

## Criterios de evaluación

Excelente | Adecuado | Necesita mejorar
--- | --- | -- |
Completa las cuatro tareas de series temporales y el mapa de calor de coocurrencia de medicamentos/; informa sobre la procedencia y las limitaciones de los datos de entrada, y comprueba invariantes significativos | Completa al menos cuatro tareas principales con gráficos legibles y algunas limitaciones | Menos de cuatro tareas principales o conclusiones médicas/causales que no están respaldadas por estos datos |

Los objetivos adicionales son opcionales y no son necesarios para obtener la nota máxima. Trabaja con los resúmenes sintéticos predeterminados o con una versión real de CORD-19 claramente identificada; nunca presentes resultados sintéticos como hallazgos biomédicos.

## Comprobaciones de referencia

Para la coocurrencia de medicamentos,/forma una matriz binaria de presencia `present = df[medications].gt(0).to_numpy(dtype=int)` y calcula `present.T @ present`. El resultado es de 11 × 11, simétrico y no negativo, y su diagonal es igual al número de resúmenes que mencionan cada medicamento. Las menciones repetidas en un mismo resumen se cuentan una sola vez.

Para la COVID-19, cada agregado por país/y fecha debe ser igual a la suma de sus filas por provincia. Mantén como ausentes las ventanas de la razón de crecimiento cuando los denominadores sean cero o las correcciones de las notificaciones sean negativas. Indica las fechas reales de las instantáneas y distingue los recuentos históricos notificados de las condiciones actuales. Una buena explicación de la incertidumbre es más importante que una curva visualmente uniforme.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->