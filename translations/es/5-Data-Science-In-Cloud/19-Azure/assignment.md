# Un experimento reproducible con Azure ML SDK v2

## Instrucciones

Usa los datos sobre insuficiencia cardíaca de la lección o propone otro conjunto de datos tabulares con licencia explícita para
clasificación, con un objetivo y un momento de predicción definidos. No uses
registros privados de pacientes. Prepara un diccionario de datos, la fuente, la/licencia/y la suma de comprobación;
la partición de/entrenamiento y prueba, y una justificación para excluir la filtración de datos.

Ejecuta las pruebas locales del/esquema y la carga útil, y construye un trabajo de AutoML con SDK v2 con
versiones de datos, métrica de validación y límites de/tiempo de cómputo explícitos.
Explica cómo lo compararías con una línea base sencilla. Mantén el conjunto de prueba final
fuera de la selección del modelo.

Solo con un espacio de trabajo, permisos, cuota y presupuesto aprobados, ejecuta el entrenamiento y
registra el modelo seleccionado. Registra los hashes de origen y de la partición, la versión de datos, el/ID del trabajo principal
y los ID de los trabajos secundarios, la versión del entorno resuelta, la métrica y la versión del modelo.
La implementación HTTPS administrada opcional requiere aprobación presupuestaria por separado, comprobaciones válidas de
solicitud/y respuesta, y pruebas de limpieza con alcance limitado. Explica las limitaciones del modelo;
no afirmes que se trata de un sistema de predicción clínica ni que las etiquetas estén garantizadas.

Si no tienes acceso, entrega las pruebas locales e indica cada paso activo como **bloqueado**.
Una entrega honesta sin conexión puede cumplir la rúbrica de aprendizaje; no constituye una
aceptación en la nube. Compara tu trabajo con [la referencia](solution/notebook.ipynb).

## Rúbrica

| Criterio | Sobresaliente | Adecuado | Necesita mejorar |
| --- | --- | --- | --- |
| Diseño de/datos y evaluación | Cita la licencia y la suma de comprobación; justifica las características, el momento de predicción, la partición, la métrica y la línea base. | Define el objetivo y la partición, con algunas limitaciones. | Filtra el objetivo,/información futura o carece de procedencia. |
| Reproducibilidad del/SDK | Usa SDK v2, versiones explícitas y supera las comprobaciones locales de/esquema y API; registra el linaje activo o indica claramente los pasos bloqueados. | Construye un trabajo válido y registra la mayoría de las entradas. | Usa API obsoletas o afirma que se superaron pasos que no se ejecutaron. |
| Interpretación | Explica la incertidumbre, el desequilibrio de clases y el uso del conjunto de prueba reservado, sin garantizar resultados. | Presenta resultados con una limitación. | Trata las métricas de clasificación como validez clínica o causalidad. |
| Operaciones de/costos | Usa entrenamiento de costo cero, búsqueda acotada, servicio opcional y un comprobante de limpieza con alcance limitado, (o un plan explícito de limpieza no ejecutado). | Describe el cómputo y la limpieza, pero no contempla los costos residuales. | Deja sin contabilizar recursos de pago o propone una eliminación amplia. |

## Aprendizaje adicional opcional

El curso de Microsoft [IA generativa para principiantes](https://github.com/microsoft/generative-ai-for-beginners)
ofrece una vía distinta para crear aplicaciones. Como ejercicio de lectura sin calificación,
compara sus preguntas de evaluación con las métricas de esta tarea de clasificación y su
conjunto de prueba reservado. No sustituyas el flujo de trabajo de Azure ML SDK v2 ni implementes
recursos adicionales para esta comparación.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->