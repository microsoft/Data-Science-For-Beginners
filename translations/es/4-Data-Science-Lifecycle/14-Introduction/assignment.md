# Evaluación de un conjunto de datos

Un cliente ha acudido a tu equipo para que le ayude a investigar los hábitos estacionales de gasto de los clientes de taxis en la ciudad de Nueva York.

Quieren saber: **¿Los pasajeros de taxis amarillos de la ciudad de Nueva York dan más propina a los conductores en invierno o en verano?**

Tu equipo está en la fase de [captura](README.md#capturing) del ciclo de vida de la ciencia de datos y estás a cargo de gestionar el conjunto de datos. Te han proporcionado un cuaderno y [datos](../../../../data/taxi.csv) para explorar.

En este directorio hay un [cuaderno](notebook.ipynb) que usa Python para cargar datos de viajes en taxis amarillos de la [NYC Taxi & Limousine Commission](https://learn.microsoft.com/azure/open-datasets/dataset-taxi-yellow).
También puedes abrir el archivo de datos de taxis en un editor de texto o en un programa de hojas de cálculo como Excel.

## Instrucciones

- Evalúa si los datos de este conjunto de datos pueden ayudar a responder la pregunta.
- Explora el [catálogo de datos abiertos de NYC](https://data.cityofnewyork.us/browse). Identifica otro conjunto de datos que podría ayudar a responder la pregunta del cliente.
- Escribe tres preguntas que le harías al cliente para aclarar el problema.

Consulta el [diccionario de datos](https://www.nyc.gov/assets/tlc/downloads/pdf/data_dictionary_trip_records_yellow.pdf) y la [guía del usuario](https://www.nyc.gov/assets/tlc/downloads/pdf/trip_record_user_guide.pdf) para obtener más información.

## Rúbrica

| Criterio | Sobresaliente | Adecuado | Necesita mejorar |
| --- | --- | --- | --- |
| Idoneidad de los datos | Comprueba las fechas, las unidades, los valores faltantes y la muestra de 200 filas; distingue esta muestra del conjunto de todos los viajes de NYC. Explica que las propinas registradas no incluyen las propinas en efectivo. | Comprueba las fechas y las columnas pertinentes; identifica al menos una limitación. | Supone que la muestra representa todos los viajes sin comprobarlo. |
| Evidencia adicional | Cita otro conjunto de datos y explica sus claves de unión, su cobertura y cómo ayudaría a responder la pregunta. | Identifica un conjunto de datos pertinente y su propósito. | No proporciona ninguna fuente o no la relaciona con la pregunta. |
| Preguntas para las partes interesadas | Plantea tres preguntas distintas que abordan el significado de «más» (cantidad o porcentaje), población/período de tiempo y decisión prevista. | Plantea tres preguntas pertinentes, aunque algunas se solapan. | Plantea menos de tres preguntas pertinentes. |
| Conclusión | Justifica si se necesita más evidencia sin afirmar que existe un efecto causal estacional. | Presenta una conclusión con una limitación. | Afirma sin fundamento que una estación es la ganadora. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->