# Planificar y evaluar un experimento de clasificación con poco código

## Instrucciones

Usa el conjunto de datos de la lección o propone un conjunto de datos tabulares con licencia y sin información privada.
Describe el objetivo, el momento de predicción, la fuente/y la licencia, los tipos de columnas y los riesgos de fuga de información.
Prepara datos separados para entrenamiento y prueba final, y justifica una métrica de evaluación
y una línea base sencilla.

Configura (o, si no tienes acceso, documenta) un trabajo de AutoML acotado en Azure ML Studio:
datos versionados, cero nodos de entrenamiento/como mínimo, un nodo como máximo, una prueba simultánea y
límites explícitos de tiempo/y de pruebas. La ejecución en vivo requiere un área de trabajo aprobada, roles,
cuota y presupuesto. Registra los ID reales de los trabajos de datos,/modelo/entorno/y métricas solo
si lo ejecutaste; de lo contrario, marca esos pasos como **bloqueados**.

La implementación de un servicio HTTPS administrado es opcional y tiene un presupuesto aparte. Si la realizas,
comprueba la forma de la respuesta a solicitudes autenticadas/y el manejo de entradas malformadas; evalúa
el conjunto de prueba final sin volver a ajustar el modelo y verifica que la limpieza se limite al ámbito previsto. Explica por qué el
modelo no es una herramienta clínica. No afirmes que un algoritmo o una etiqueta en particular estén
garantizados.

## Rúbrica

| Criterio | Sobresaliente | Adecuado | Necesita mejorar |
| --- | --- | --- | --- |
| Contrato de datos | Cita la licencia/y la fuente, comprueba el esquema y las versiones, explica el momento de predicción y la fuga de información excluida. | Define el objetivo y comprueba la mayoría de las columnas. | Carece de procedencia o incluye fuga de información del objetivo/debida a datos futuros. |
| Experimento | Configuración reproducible y acotada, validación justificada,/conjunto de prueba y línea base; registra evidencias de ejecución en vivo o impedimentos explícitos. | Describe la configuración principal, pero omite algunos límites o evidencias. | Usa valores predeterminados sin control o inventa una ejecución exitosa. |
| Interpretación | Explica la métrica, el desequilibrio, la incertidumbre y las explicaciones no causales. | Presenta resultados con una limitación. | Trata a un ganador de la clasificación como prueba de seguridad en el mundo real. |
| Operaciones | El servicio opcional está autorizado; se registran la limpieza dentro del ámbito previsto y los costos residuales, o se planifican con honestidad, pero no se ejecutan. | Incluye la limpieza, pero pasa por alto algunos recursos. | Deja recursos en ejecución sin contabilizarlos o propone una eliminación demasiado amplia. |

## Aprendizaje adicional opcional

Lee el material de Microsoft [IA generativa para principiantes](https://github.com/microsoft/generative-ai-for-beginners)
para comparar la generación de contenido con la predicción de un objetivo de clasificación tabular.
Este tema independiente no se califica aquí y no requiere ninguna implementación adicional;
centra esta tarea en Azure ML Studio clásico.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->