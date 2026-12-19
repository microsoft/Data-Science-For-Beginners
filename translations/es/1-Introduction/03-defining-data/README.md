# Definiendo Datos

|![ Sketchnote por [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/es/03-DefiningData.f800817186949e07.webp)|
|:---:|
|Definiendo Datos - _Sketchnote por [@nitya](https://twitter.com/nitya)_ |

Los datos consisten en hechos, observaciones y mediciones que se utilizan para explorar preguntas y respaldar decisiones fundamentadas. Un **punto de datos** es una sola observación o valor dentro de un **conjunto de datos**, una colección de datos relacionados. Los conjuntos de datos tienen distintos formatos y estructuras según su origen y propósito. Por ejemplo, los ingresos mensuales podrían estar en una hoja de cálculo, mientras que un reloj inteligente podría registrar mediciones de frecuencia cardíaca en JavaScript Object Notation (**JSON**), un formato de texto para valores con nombre y objetos anidados. Un conjunto de datos puede contener varios tipos de datos.

Esta lección se enfoca en identificar y clasificar datos por sus características y sus fuentes.

## Objetivos de aprendizaje y requisitos previos

Después de las lecciones introductorias, clasificarás representaciones, distinguirás las cantidades de los códigos de categoría y explicarás los datos primarios frente a los secundarios desde la perspectiva de un investigador. No se requiere programación. Practica cómo justificar una clasificación en lugar de memorizar extensiones.

## [Cuestionario Pre-Clase](https://ff-quizzes.netlify.app/en/ds/quiz/4)
## Cómo se Describe un Dato

### Datos Crudos
Los datos sin procesar son datos conservados en la forma en que se recopilaron, antes de las transformaciones utilizadas para un análisis. Ya pueden tener una estructura: la exportación CSV original de un sensor sigue siendo datos sin procesar. Inspecciona el formato de origen, las unidades y los valores faltantes antes de modificar los datos, y conserva una copia original. Estructurado, semiestructurado y no estructurado describen la organización, no si los datos se han analizado.

### Datos Cuantitativos
Los datos cuantitativos son observaciones numéricas dentro de un conjunto de datos y típicamente pueden ser analizados, medidos y usados matemáticamente. Algunos ejemplos de datos cuantitativos son: la población de un país, la altura de una persona o las ganancias trimestrales de una empresa. Con un análisis adicional, los datos cuantitativos podrían usarse para descubrir tendencias estacionales del Índice de Calidad del Aire (AQI) o estimar la probabilidad del tráfico en hora pico en un día típico laboral.

### Datos Cualitativos
Los datos cualitativos describen categorías o cualidades, en lugar de cantidades. Las categorías pueden registrarse objetivamente (el modelo de un automóvil) o subjetivamente (la opinión de una persona). Un número de teléfono es un identificador, no una cantidad: promediar números de teléfono no tiene ningún significado útil. Almacena los identificadores como cadenas para conservar los ceros iniciales y los prefijos internacionales. Las marcas de tiempo son datos temporales: las diferencias entre marcas de tiempo pueden medir duraciones. Los comentarios de texto libre son contenido cualitativo, pero no necesariamente un conjunto fijo de categorías.

### Datos Estructurados
Los datos estructurados siguen un esquema definido, normalmente organizado en filas y columnas. Cada columna tiene un significado asignado y un tipo esperado. Las reglas de validación ayudan a garantizar que los valores sean útiles: un campo de número de teléfono podría exigir un prefijo internacional y una cantidad adecuada de dígitos, mientras que se almacena el valor como texto para conservar `+` y los ceros iniciales. Una regla debe adaptarse al propósito y a las personas representadas, en lugar de asumir que el formato es el mismo en todos los países.

Un beneficio de los datos estructurados es que pueden organizarse de tal manera que puedan relacionarse con otros datos estructurados. Sin embargo, debido a que los datos están diseñados para organizarse de una manera específica, hacer cambios en su estructura general puede requerir mucho esfuerzo. Por ejemplo, agregar una columna de correo electrónico a la hoja de clientes que no puede estar vacía significa que deberás descubrir cómo añadir esos valores a las filas existentes de clientes en el conjunto de datos.

Ejemplos de datos estructurados: una hoja de cálculo organizada de forma consistente en tablas, una tabla relacional o transacciones bancarias exportadas con un esquema fijo. Un número de teléfono es un valor de campo, no una estructura de conjunto de datos; un extracto bancario escaneado es una imagen, no una tabla, hasta que se extrae su contenido.

### Datos No Estructurados
El contenido no estructurado no encaja directamente en una tabla fija de campos. Algunos ejemplos son el texto de un comentario de un cliente, una grabación de audio o una fotografía. Estos archivos siguen teniendo formatos técnicos y reglas de codificación; «no estructurado» no significa «sin estructura alguna».

Para analizar este contenido como una tabla, primero puedes extraer características como el recuento de palabras o las dimensiones de las imágenes. Conserva el contenido original y documenta cómo se obtuvieron esas características. Un registro de sensor con campos de temperatura y presión con nombre suele ser estructurado o semiestructurado, aunque algunos valores falten o no sean válidos.

Ejemplos de datos no estructurados: archivos de texto, mensajes de texto, archivos de video

### Semi-estructurado
Los datos semi-estructurados tienen características que los hacen una combinación de datos estructurados y no estructurados. Típicamente no se conforman a un formato de filas y columnas, pero están organizados de una manera que se considera estructurada y pueden seguir un formato fijo o conjunto de reglas. La estructura varía entre fuentes, desde una jerarquía bien definida a algo más flexible que permite una fácil integración de nueva información. Los metadatos son indicadores que ayudan a decidir cómo se organizan y almacenan los datos y tendrán varios nombres, basados en el tipo de dato. Algunos nombres comunes para los metadatos son etiquetas, elementos, entidades y atributos. Por ejemplo, un mensaje de correo electrónico típico tendrá un asunto, cuerpo y un conjunto de destinatarios, y puede organizarse por quién o cuándo fue enviado.

Ejemplos de datos semiestructurados: HTML y JavaScript Object Notation anidado (JSON). Un CSV con columnas coherentes suele ser un conjunto de datos tabular estructurado; un documento JSON también puede ajustarse a un esquema estricto. Clasifica la representación y los campos reales, no solo la extensión del nombre de archivo. Un conjunto de datos puede contener conjuntamente cantidades cuantitativas, identificadores categóricos y comentarios no estructurados.

## Fuentes de Datos

Una fuente de datos es el lugar donde se generaron u obtuvieron los datos. **Datos primarios** se recopilan directamente para el estudio actual del investigador; **datos secundarios** se recopilaron anteriormente o por otra persona y se reutilizan. La distinción depende de quién plantea la pregunta y de por qué se recopilaron los datos, no de si se recibieron mediante una API o un archivo. Las observaciones de la selva tropical pueden ser datos primarios para el equipo de investigación de campo y datos secundarios para otro equipo que las reutilice.

Las bases de datos son una fuente común y dependen de un sistema de gestión de base de datos para alojar y mantener los datos donde los usuarios usan comandos llamados consultas para explorar los datos. Los archivos como fuentes de datos pueden ser archivos de audio, imagen y video, así como hojas de cálculo como Excel. Las fuentes de internet son una ubicación común para alojar datos, donde se pueden encontrar bases de datos así como archivos. Las interfaces de programación de aplicaciones, también conocidas como APIs, permiten a los programadores crear formas de compartir datos con usuarios externos a través de internet, mientras que el proceso de web scraping extrae datos de una página web. Las [lecciones en Trabajando con Datos](../../../../../../../../../2-Working-With-Data) se enfocan en cómo usar varias fuentes de datos.

## Conclusión

En esta lección hemos aprendido:

- Qué son los datos
- Cómo se describen los datos
- Cómo se clasifican y categorizan los datos
- Dónde se pueden encontrar los datos

## 🚀 Desafío

Usa la herramienta de [búsqueda de conjuntos de datos](https://www.kaggle.com/datasets) de Kaggle para encontrar entre 3 y 5 conjuntos de datos. Comprueba la licencia y los requisitos de acceso de cada conjunto de datos y, después, clasifica su contenido real:

- ¿Qué campos son cuantitativos, cualitativos o temporales? Un conjunto de datos puede incluir los tres tipos.
- ¿Los datos están estructurados, no estructurados o semiestructurados?

## [Cuestionario Post-clase](https://ff-quizzes.netlify.app/en/ds/quiz/5)



## Repaso y Autoestudio

- Esta unidad de Microsoft Learn, titulada [Identificar formatos de datos](https://learn.microsoft.com/en-us/training/modules/explore-core-data-concepts/2-data-formats?pivots=text) tiene un desglose detallado de datos estructurados, semi-estructurados y no estructurados.

## Tarea

[Clasificando Conjuntos de Datos](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->