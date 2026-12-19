# Exploración en busca de respuestas

Esto es una continuación de la [tarea](../14-Introduction/assignment.md), en la que echamos un breve vistazo al conjunto de datos. Ahora lo analizaremos más a fondo.

De nuevo, la pregunta que el cliente quiere responder: **¿Los pasajeros de taxis amarillos en la ciudad de Nueva York dejan más propina a los conductores en invierno o en verano?**

Tu equipo está en la [fase de análisis](README.md) , del ciclo de vida de la ciencia de datos, en la que es responsable de realizar un análisis exploratorio de datos del conjunto de datos. Se te ha proporcionado un cuaderno y un conjunto de datos que contiene 200 transacciones de taxi de enero y julio de 2019.

## Instrucciones

En este directorio hay un [cuaderno](assignment.ipynb) y datos de la [Comisión de Taxis y Limusinas](https://docs.microsoft.com/en-us/azure/open-datasets/dataset-taxi-yellow?tabs=azureml-opendatasets). Consulta el [diccionario del conjunto de datos](https://www1.nyc.gov/assets/tlc/downloads/pdf/data_dictionary_trip_records_yellow.pdf) y la [guía del usuario](https://www1.nyc.gov/assets/tlc/downloads/pdf/trip_record_user_guide.pdf) para obtener más información sobre los datos.


Utiliza algunas de las técnicas de esta lección para realizar tu propio análisis exploratorio de datos en el cuaderno (añade celdas si quieres) y responde a las siguientes preguntas:

- ¿Qué otras influencias presentes en los datos podrían afectar al importe de la propina?
- ¿Qué columnas probablemente no serán necesarias para responder a las preguntas del cliente?
- Según lo proporcionado hasta ahora, ¿parecen los datos aportar alguna evidencia de un comportamiento estacional al dejar propina?


## Rúbrica

| Criterio | Excelente | Adecuado | Necesita mejorar |
| --- | --- | --- | --- |
| Exploración reproducible | El cuaderno se ejecuta desde este directorio; comprueba las 200 filas, las fechas, los valores faltantes y las unidades, y documenta cualquier filtrado. | El código se ejecuta e incluye resúmenes básicos. | Los resultados no se pueden reproducir o los filtros no se explican. |
| Comparaciones | Compara enero y julio mediante resúmenes y un gráfico con etiquetas; distingue el importe de la propina del porcentaje de propina y trata explícitamente las tarifas de cero. | Realiza una comparación etiquetada con un resumen adecuado. | Compara cantidades incompatibles o no aclara las unidades. |
| Sesgo y factores de confusión | Analiza el tipo de pago (las propinas en efectivo no se registran), las tarifas/la duración de los viajes y la pequeña muestra no representativa. | Explica al menos un factor de confusión relevante o una limitación del muestreo. | Trata la correlación como prueba de que la temporada causa que se dejen propinas. |
| Respuesta | Responde las tres preguntas con pruebas y expresa la incertidumbre; se acepta «evidencia insuficiente». | Responde las preguntas con algunas pruebas. | Obliga a concluir que fue invierno/o verano sin fundamento. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->