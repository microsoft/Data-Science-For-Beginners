# El ciclo de vida de la ciencia de datos: análisisyzing

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/es/15-Analyzing.b501f3dbdc958f6f.webp)|
|:---:|
| Ciclo de vida de la ciencia de datos: análisis - _Apunte visual de [@nitya](https://twitter.com/nitya)_ |

## [Cuestionario previo a la clase](https://ff-quizzes.netlify.app/en/ds/quiz/28)

## Objetivos de aprendizaje y requisitos previos

Usa el entorno Python del curso e inicia el cuaderno de esta lección en el directorio
. Basándote en las lecciones 7 y 14, resumirás, muestrearás y
consultarás datos; identificarás incoherencias y explicarás por qué los patrones no establecen por sí
solos causalidad ni representatividad.

El análisis en el ciclo de vida de los datos investiga si los datos disponibles pueden servir para responder una pregunta. Puede revelar que se necesitan más pruebas o pruebas diferentes. Este paso también puede evaluar si un modelo aborda el problema previsto. Esta lección se centra en el análisis exploratorio de datos (AED): técnicas para descubrir características, relaciones y limitaciones antes de crear modelos.

 Usaremos un conjunto de datos de ejemplo de [Kaggle](https://www.kaggle.com/balaka18/email-spam-classification-dataset-csv/version/1) para mostrar cómo aplicarlo con Python y la biblioteca Pandas. Este conjunto de datos contiene un recuento de algunas palabras comunes encontradas en correos electrónicos; las fuentes de estos correos son anónimas. Usa el [cuaderno](notebook.ipynb) de este directorio para seguir la explicación.

## Análisis exploratorio de datos

En la fase de captura del ciclo de vida se adquieren los datos y se plantean los problemas y las preguntas, pero ¿cómo sabemos si los datos pueden ayudar a alcanzar el resultado final? 
Recuerda que un científico de datos puede plantearse las siguientes preguntas al adquirir los datos:

-   ¿Tengo datos suficientes para resolver este problema?
-   ¿La calidad de los datos es aceptable para este problema?
-   Si descubro información adicional a través de estos datos, ¿deberíamos considerar cambiar o redefinir los objetivos?
El análisis exploratorio de datos es el proceso de conocer los datos y puede usarse para responder a estas preguntas, así como para identificar los retos que plantea trabajar con el conjunto de datos. Centrémonos en algunas de las técnicas que se usan para lograrlo.

## Perfilado de datos, estadística descriptiva y Pandas

¿Cómo evaluamos si tenemos datos suficientes para resolver este problema? El perfilado de datos puede resumir y recopilar información general sobre nuestro conjunto de datos mediante técnicas de estadística descriptiva. El perfilado de datos nos ayuda a entender qué tenemos disponible, y la estadística descriptiva nos ayuda a entender cuántos elementos tenemos disponibles. 

En lecciones anteriores, usamos el método de pandas [`describe()` método](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.describe.html) para resumir columnas numéricas. Informa sobre los recuentos de valores no ausentes, los valores mínimo y máximo, las medias, las desviaciones estándar y los cuantiles. Estos resúmenes ayudan a inspeccionar la cobertura y los valores inusuales, pero por sí solos no demuestran que los datos sean suficientes o representativos.

## Muestreo y consultas

Explorar por completo un conjunto de datos grande puede llevar mucho tiempo. Una muestra es una selección más pequeña que nos ayuda a inspeccionar los datos. Una muestra más grande y bien diseñada puede reducir la incertidumbre aleatoria, pero el tamaño por sí solo no puede corregir el sesgo de selección. Para generalizar a una población, es necesario entender cómo se seleccionaron las observaciones. El cuaderno usa `random_state=42` para que la inspección de diez filas pueda repetirse; esto no hace que la fuente de los correos subyacente sea representativa.
Pandas incluye la función [`sample()` en su biblioteca](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.sample.html) a la que puedes pasar un argumento para indicar cuántas muestras aleatorias quieres obtener y usar. 

Las consultas generales de los datos pueden ayudarte a responder algunas preguntas y comprobar algunas hipótesis. A diferencia del muestreo, las consultas te permiten controlar y centrarte en partes específicas de los datos sobre las que tienes preguntas. 
El [`query()` método](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.query.html) filtra **filas** mediante una condición. En el cuaderno, `email_df.query("the < to")` selecciona los correos que contienen más apariciones de «to» que de «the». La selección de columnas es una operación aparte, como `email_df[["the", "to"]]`.

## Explorar con visualizaciones

No tienes que esperar a que los datos estén completamente limpios y analizados para empezar a crear visualizaciones. De hecho, contar con una representación visual durante la exploración puede ayudar a identificar patrones, relaciones y problemas en los datos. Además, las visualizaciones permiten comunicarse con quienes no participan en la gestión de los datos y pueden ser una oportunidad para compartir y aclarar otras preguntas que no se abordaron durante la fase de captura. Consulta la [sección sobre visualizaciones](../../3-Data-Visualization/README.md) para conocer algunas formas populares de explorar los datos visualmente.

## Explorar para identificar incoherencias

Todos los temas de esta lección pueden ayudar a identificar valores ausentes o incoherentes, pero pandas proporciona funciones para comprobar algunos de ellos. [isna() o isnull()](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.isna.html) pueden comprobar si hay valores ausentes. Una parte importante de la exploración de estos valores en tus datos consiste en investigar por qué llegaron a ser así. Esto puede ayudarte a decidir qué [medidas tomar para resolverlos](../../2-Working-With-Data/08-data-preparation/notebook.ipynb).

## [Cuestionario posterior a la clase](https://ff-quizzes.netlify.app/en/ds/quiz/29)

## Tarea

[Explorar para encontrar respuestas](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->