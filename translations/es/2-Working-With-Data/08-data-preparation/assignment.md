# Evaluación de datos de un formulario

Un cliente ha estado probando un [formulario breve](../../../../2-Working-With-Data/08-data-preparation/index.html) para recopilar algunos datos básicos sobre su clientela. Te ha presentado sus hallazgos para que valides los datos que ha recopilado. Puedes abrir la `index.html` página en el navegador para echar un vistazo al formulario.

Se te ha proporcionado un [conjunto de datos de registros CSV](../../../../data/form.csv) que contiene entradas del formulario, además de algunas visualizaciones básicas. El cliente señaló que algunas visualizaciones parecen incorrectas, pero no sabe cómo corregirlas. Puedes explorarlo en el [cuaderno de la actividad](assignment.ipynb).

## Instrucciones

Usa las técnicas de esta lección para hacer recomendaciones sobre el formulario, de modo que recopile información precisa y coherente. 

## Rúbrica

Sobresaliente | Adecuado | Necesita mejorar
--- | --- | -- |
Identifica estados inconsistentes/meses y problemas de validación del formulario, propone soluciones accesibles, conserva los valores sin procesar y explica las/entradas ambiguas | Encuentra al menos dos problemas y sugiere soluciones plausibles, pero carece de pruebas o no aborda las ambigüedades | Trata cada grafía distinta como una categoría nueva o elimina silenciosamente/valores supuestos |

## Enfoque de referencia

El HTML es un **ejemplo deliberadamente defectuoso**, no es un formulario de producción que deba implementarse. Ejecuta el cuaderno de la actividad desde este directorio con el entorno raíz de Python; carga 10 filas y 3 columnas de `data/form.csv`.

Inspecciona los valores únicos de `state` y `birth_month` antes de limpiarlos. Asigna las abreviaturas verificadas y los nombres completos de los estados a un único valor canónico; normaliza los espacios en blanco/y las mayúsculas y minúsculas, y valida los meses con una lista conocida. Conserva las columnas sin procesar, marca los valores sin resolver y compara los recuentos antes/y después; el total de categorías más las entradas faltantes debe seguir sumando diez filas. No inventes el estado ni el mes de nacimiento de una persona.

Recomienda etiquetas de campo explícitas, formatos claros, controles de selección adecuados, acceso mediante teclado y mensajes de error útiles. La validación del navegador mejora la retroalimentación, pero en una aplicación real debe repetirse en el servidor. Recopila solo la información necesaria para un propósito declarado. Entrega tu asignación de valores, los gráficos revisados y tres recomendaciones justificadas para el formulario; no entregues datos reales de clientes.

## Referencia del desafío del cuaderno principal

Para el TODO final independiente de `notebook.ipynb`, la fila 13 debe conservar `customer_id=13` y `purchase_amount=150.00`, normalizar el nombre a `Diana Prince`, asignar `U.S.A.` a `USA`, y marcar la edad 250 como faltante hasta obtener una aclaración. Añádelo con `pd.concat` y marca para revisión ambas coincidencias de nombres normalizados; no descartes la compra nueva ni supongas que los dos registros corresponden a una misma persona. Una respuesta completa explica cada transformación y conserva los 13 ID.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->