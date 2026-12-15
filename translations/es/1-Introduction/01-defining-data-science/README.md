# Definición de la ciencia de datos

| ![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/es/01-Definitions.1b14ddc9525dc0d9.webp) |
| :----------------------------------------------------------------------------------------------------: |
|              Definición de la ciencia de datos - _Apunte visual de [@nitya](https://twitter.com/nitya)_               |

---

[![Video sobre la definición de la ciencia de datos](../../../../translated_images/es/video-def-ds.6623ee2392ef1abf.webp)](https://youtu.be/beZ7Mb_oz9I)

## [Cuestionario previo a la lección](https://ff-quizzes.netlify.app/en/ds/quiz/0)

## ¿Qué son los datos?
En nuestra vida cotidiana, estamos constantemente rodeados de datos. El texto que estás leyendo ahora es un dato. La lista de números de teléfono de tus amigos en tu teléfono inteligente es un dato, al igual que la hora actual que muestra tu reloj. Como seres humanos, trabajamos naturalmente con datos: contamos el dinero que tenemos o escribimos cartas a nuestros amigos.

Sin embargo, los datos adquirieron mucha más importancia con la creación de las computadoras. La función principal de las computadoras es realizar cálculos, pero necesitan datos con los cuales operar. Por eso, debemos entender cómo las computadoras almacenan y procesan los datos.

Con la aparición de Internet, aumentó la función de las computadoras como dispositivos para gestionar datos. Si lo piensas, ahora usamos las computadoras cada vez más para procesar datos y comunicarnos, en lugar de para realizar cálculos propiamente dichos. Cuando escribimos un correo electrónico a un amigo o buscamos información en Internet, en esencia estamos creando, almacenando, transmitiendo y manipulando datos.
> ¿Recuerdas la última vez que usaste una computadora para realizar un cálculo propiamente dicho? 

## ¿Qué es la ciencia de datos?

En [Wikipedia](https://en.wikipedia.org/wiki/Data_science), **la ciencia de datos** se define como *un campo científico que utiliza métodos científicos para extraer conocimientos y perspectivas de datos estructurados y no estructurados, y aplicar esos conocimientos y perspectivas prácticas basadas en datos a una amplia variedad de ámbitos de aplicación*. 

Esta definición destaca los siguientes aspectos importantes de la ciencia de datos:

* El objetivo principal de la ciencia de datos es **extraer conocimientos** de los datos; en otras palabras, **comprender** los datos, encontrar relaciones ocultas y crear un **modelo**.
* La ciencia de datos utiliza **métodos científicos**, como la probabilidad y la estadística. De hecho, cuando se introdujo por primera vez el término *ciencia de datos* algunas personas sostuvieron que la ciencia de datos era simplemente un nuevo nombre sofisticado para la estadística. Hoy en día, es evidente que este campo es mucho más amplio.    
* Los conocimientos obtenidos deben aplicarse para producir **perspectivas prácticas**, es decir, perspectivas prácticas que se puedan aplicar a situaciones empresariales reales.
* Debemos poder trabajar tanto con datos **estructurados** como **no estructurados** . Más adelante en el curso volveremos a hablar de los distintos tipos de datos.
* **El ámbito de aplicación** es un concepto importante, y los científicos de datos suelen necesitar al menos cierto grado de experiencia en el dominio del problema, por ejemplo, finanzas, medicina o mercadotecnia.

> Otro aspecto importante de la ciencia de datos es que estudia cómo se pueden recopilar, almacenar y procesar los datos mediante computadoras. Mientras que la estadística nos proporciona fundamentos matemáticos, la ciencia de datos aplica conceptos matemáticos para extraer conocimientos de los datos.

Una de las maneras (atribuidas a [Jim Gray](https://en.wikipedia.org/wiki/Jim_Gray_(computer_scientist))) de concebir la ciencia de datos es considerarla un paradigma científico independiente:
* **Empírico**, en el que nos basamos principalmente en observaciones y resultados de experimentos
* **Teórico**, en el que surgen conceptos nuevos a partir del conocimiento científico existente
* **Computacional**, en el que descubrimos principios nuevos mediante experimentos computacionales
* **Basado en datos**, basado en el descubrimiento de relaciones y patrones en los datos  

## Otros campos relacionados

Como los datos están en todas partes, la ciencia de datos también es un campo amplio que abarca muchas otras disciplinas.

<dl>
<dt>Bases de datos</dt>
<dd>
Una consideración fundamental es <b>cómo almacenar</b> los datos, es decir, cómo estructurarlos de manera que su procesamiento sea más rápido. Hay distintos tipos de bases de datos que almacenan datos estructurados y no estructurados, que <a href="../../2-Working-With-Data/README.md">abordaremos en nuestro curso</a>.
</dd>
<dt>Macrodatos</dt>
<dd>
A menudo necesitamos almacenar y procesar cantidades muy grandes de datos con una estructura relativamente sencilla. Existen enfoques y herramientas especiales para almacenar esos datos de forma distribuida en un clúster de computadoras y procesarlos de manera eficiente.
</dd>
<dt>Aprendizaje automático</dt>
<dd>
Una forma de comprender los datos es <b>crear un modelo</b> que pueda predecir un resultado deseado. El desarrollo de modelos a partir de datos se denomina <b>aprendizaje automático</b>. Quizás quieras echar un vistazo a nuestro <a href="https://aka.ms/ml-beginners">Plan de estudios de aprendizaje automático para principiantes</a> para obtener más información.
</dd>
<dt>Inteligencia artificial</dt>
<dd>
La inteligencia artificial (IA) desarrolla sistemas que realizan tareas como el razonamiento, la percepción y el procesamiento del lenguaje. Algunos enfoques utilizan modelos entrenados; otros, reglas explícitas. El aprendizaje automático es un área de la IA. Estos sistemas pueden ayudar a extraer información estructurada de textos o imágenes, pero sus predicciones no demuestran una comprensión similar a la humana.
</dd>
<dt>Visualización</dt>
<dd>
Las enormes cantidades de datos resultan incomprensibles para una persona, pero, cuando creamos visualizaciones útiles a partir de esos datos, podemos comprenderlos mejor y sacar algunas conclusiones. Por eso, es importante conocer muchas formas de visualizar la información; algo que abordaremos en <a href="../../3-Data-Visualization/README.md">la sección 3</a> de nuestro curso. Entre los campos relacionados también se incluyen las <b>infografías</b>, y la <b>interacción persona-computadora</b> en general. 
</dd>
</dl>

## Tipos de datos

Como ya hemos mencionado, los datos están en todas partes. Es útil distinguir entre **estructuradas** y **no estructuradas** representaciones. Los datos estructurados siguen un esquema definido, a menudo en forma de tabla o colección de tablas. El contenido no estructurado, como la prosa o una imagen, no sigue directamente un esquema tabular. **Al ser semiestructurados,** los datos utilizan características como campos con nombre o etiquetas sin necesariamente compartir un diseño de tabla fijo. Un archivo puede contener cualquiera de estas representaciones.

| Estructurados                                                                   | Semiestructurados                                                                                | No estructurados                            |
| ---------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------- | --------------------------------------- |
| Lista de personas con sus números de teléfono                                      | Páginas de Wikipedia con enlaces                                                                     | Texto de la Encyclopaedia Britannica        |
| Temperatura en todas las habitaciones de un edificio cada minuto durante los últimos 20 años | Colección de artículos científicos en formato JSON con autores, fecha de publicación y resumen | Recurso compartido de archivos con documentos corporativos     |
| Recuento de visitantes que entran a un edificio por hora                              | Páginas de Internet                                                                                 | Imágenes utilizadas con permiso             |

## Dónde obtener datos

Existen muchas fuentes de datos posibles, y sería imposible enumerarlas todas! Sin embargo, mencionemos algunos lugares habituales de los que puedes obtener datos:

* **Datos estructurados**
  - **Internet de las cosas** (IoT), incluidos datos de distintos sensores, como sensores de temperatura o presión, que proporcionan muchos datos útiles. Por ejemplo, si un edificio de oficinas está equipado con sensores IoT, podemos controlar automáticamente la calefacción y la iluminación para minimizar los costos. 
  - **Encuestas** que pedimos a los usuarios que completen después de una compra o de visitar un sitio web.
  - **Análisis del comportamiento** puede, por ejemplo, ayudarnos a entender hasta dónde navega un usuario en un sitio y cuál es el motivo habitual por el que lo abandona.
* **Datos no estructurados**
  - **Textos** pueden ser una rica fuente de información, como una puntuación general de **sentimiento**, o la extracción de palabras clave y significado semántico.
  - **Imágenes** o **vídeos**. Un vídeo de una cámara de vigilancia puede utilizarse para estimar el tráfico en la carretera e informar a las personas sobre posibles atascos.
* **Datos semiestructurados**
  - Servidor web **registros**, como los registros JSON, pueden ayudar a contar las solicitudes a distintas páginas. La marca de tiempo de una solicitud, por sí sola, no nos indica cuánto tiempo leyó alguien una página.
  - **Registros de redes sociales** pueden describir conexiones e interacciones. No permiten determinar la personalidad ni las intenciones de alguien. Recopila y analiza datos personales únicamente con un propósito y permiso adecuados.

Al conocer distintas fuentes posibles de datos, puedes pensar en diferentes situaciones en las que se puedan aplicar técnicas de ciencia de datos para comprender mejor lo que ocurre y mejorar los procesos empresariales. 

## Qué se puede hacer con los datos

En la ciencia de datos, nos centramos en los siguientes pasos del recorrido de los datos:

<dl>
<dt>1) Adquisición de datos</dt>
<dd>
El primer paso es recopilar los datos. Aunque en muchos casos puede ser un proceso sencillo, como cuando los datos llegan a una base de datos desde una aplicación web, a veces necesitamos usar técnicas especiales. Por ejemplo, los datos de los sensores de IoT pueden ser abrumadores, por lo que es una buena práctica usar puntos de conexión de almacenamiento en búfer, como IoT Hub, para recopilar todos los datos antes de procesarlos.
</dd>
<dt>2) Almacenamiento de datos</dt>
<dd>
Almacenar datos puede ser un desafío, especialmente cuando se trata de macrodatos. Al decidir cómo almacenar los datos, conviene anticipar la forma en que nos gustaría consultarlos en el futuro. Hay varias maneras de almacenar los datos:
<ul>
<li>Una base de datos relacional almacena una colección de tablas y usa un lenguaje especial llamado SQL para consultarlas. Por lo general, las tablas se organizan en distintos grupos llamados esquemas. En muchos casos, necesitamos convertir los datos de su formato original para adaptarlos al esquema.</li>
<li><a href="https://en.wikipedia.org/wiki/NoSQL">NoSQL</a> pueden almacenar documentos, pares clave-valor, grafos u otros modelos. Por ejemplo, Azure Cosmos DB for NoSQL almacena documentos JSON y admite consultas similares a SQL. La validación de esquemas, las uniones y las restricciones de relaciones varían según el producto; un esquema flexible no elimina la necesidad de validar los datos.</li>
<li>Un <a href="https://en.wikipedia.org/wiki/Data_lake">lago de datos</a> puede contener datos estructurados, semiestructurados y no estructurados en su formato original o procesado. Las colecciones grandes pueden requerir procesamiento distribuido. <a href="https://en.wikipedia.org/wiki/Apache_Parquet">Parquet</a>, por ejemplo, es un formato orientado a columnas para datos tabulares estructurados que suele almacenarse en un lago de datos.</li>
</ul>
</dd>
<dt>3) Procesamiento de datos</dt>
<dd>
Esta es la parte más emocionante del recorrido de los datos, que consiste en convertirlos de su formato original a un formato que pueda usarse para la visualización/el entrenamiento de modelos. Al trabajar con datos no estructurados, como texto o imágenes, quizá necesitemos usar algunas técnicas de IA para extraer <b>características</b> de los datos y así convertirlos a un formato estructurado.
</dd>
<dt>4) Visualización / Perspectivas humanas</dt>
<dd>
A menudo, para comprender los datos, necesitamos visualizarlos. Distintas visualizaciones pueden revelar patrones, lagunas o valores sorprendentes. Las técnicas estadísticas ayudan a evaluar hipótesis y cuantificar asociaciones, pero una correlación observada no demuestra causalidad.
</dd>
<dt>5) Entrenamiento de un modelo predictivo</dt>
<dd>
Como el objetivo último de la ciencia de datos es poder tomar decisiones basadas en datos, quizá queramos usar las técnicas de <a href="http://github.com/microsoft/ml-for-beginners">aprendizaje automático</a> para crear un modelo predictivo. Después, podemos usarlo para hacer predicciones con nuevos conjuntos de datos de estructuras similares.
</dd>
</dl>

Por supuesto, dependiendo de los datos concretos, puede que falten algunos pasos (por ejemplo, cuando ya tenemos los datos en la base de datos o cuando no necesitamos entrenar un modelo); también puede que algunos pasos se repitan varias veces (como el procesamiento de datos).

## Digitalización y transformación digital

En la última década, muchas empresas empezaron a comprender la importancia de los datos para tomar decisiones empresariales. Para aplicar los principios de la ciencia de datos a la gestión de una empresa, primero hay que recopilar datos; es decir, traducir los procesos empresariales a un formato digital. A esto se le conoce como **digitalización**.  La aplicación de técnicas de ciencia de datos a esos datos para orientar las decisiones puede generar aumentos significativos de la productividad (o incluso un cambio de rumbo empresarial), lo que se denomina **transformación digital**.

Veamos un ejemplo. Supongamos que tenemos un curso de ciencia de datos (como este) que impartimos en línea a estudiantes y queremos mejorarlo usando la ciencia de datos. ¿Cómo podemos hacerlo?

Podemos empezar preguntando: «¿Qué se puede digitalizar?». La forma más sencilla sería medir cuánto tarda cada estudiante en completar cada módulo y evaluar los conocimientos adquiridos mediante un examen de opción múltiple al final de cada módulo. Al calcular el tiempo promedio que tardan todos los estudiantes, podemos averiguar qué módulos les resultan más difíciles y trabajar para simplificarlos.

> Podrías argumentar que este método no es ideal porque los módulos pueden tener distintas duraciones. Probablemente sería más justo dividir el tiempo por la duración del módulo (expresada en número de caracteres)y comparar esos valores.

Cuando empezamos a analizar los resultados de pruebas de opción múltiple, podemos intentar determinar qué conceptos les cuesta comprender a los estudiantes y usar esa información para mejorar el contenido. Para ello, debemos diseñar las pruebas de modo que cada pregunta corresponda a un concepto o a un conjunto de conocimientos.

También podríamos comparar los patrones de finalización entre distintas condiciones de aprendizaje, como el tipo de dispositivo o el acceso a un espacio tranquilo para estudiar, cuando sea posible recopilar esa información de forma adecuada. El tiempo de finalización por sí solo no mide la capacidad: la experiencia previa, la accesibilidad, las interrupciones y la conectividad pueden influir. Combina estas mediciones con los comentarios voluntarios de los estudiantes antes de modificar el curso, en lugar de excluirlos por su edad o por otra categoría demográfica.

## Objetivos de aprendizaje y requisitos previos

Describirás el proceso de ciencia de datos, distinguirás una observación de una conclusión justificada y seguirás un ejemplo de texto desde su adquisición hasta su visualización. No se requieren conocimientos previos de estadística; tener conocimientos básicos de Python es útil para el cuaderno opcional. Consulta la principal [guía de instalación](../../INSTALLATION.md).

Antes de recopilar datos, identifica un propósito, los permisos y el período de conservación. Un análisis útil puede limitarse a una visualización clara o a una decisión; no siempre es necesario entrenar un modelo predictivo.

## 🚀 Desafío

### Configuración y resultado esperado

Sigue la [guía de instalación raíz](../../INSTALLATION.md) e instala sus requisitos antes de seleccionar el kernel de tu notebook. Ejecuta cada notebook desde su propio directorio. El acceso en vivo a Wikipedia es obligatorio de forma predeterminada; el notebook explica cómo proporcionar un artículo HTML guardado con `WIKIPEDIA_HTML` cuando no tengas conexión. Un artículo no disponible es un paso de adquisición bloqueado, no un análisis vacío que haya finalizado correctamente.

El cuaderno genera texto de artículos no vacío, puntuaciones de palabras clave, un gráfico de barras y una nube de palabras en `outputs` (o `COURSE_OUTPUT_DIR`). Nunca sobrescribe la ilustración versionada. El [cuaderno de referencia](solution/notebook.ipynb) analiza el aprendizaje automático; las clasificaciones dependen del artículo recuperado. Compara al menos tres frases y explica por qué una puntuación de palabra clave no es una conclusión científica.

En este desafío, intentaremos encontrar conceptos relacionados con el campo de la Ciencia de Datos mediante el análisis de textos. Tomaremos un artículo de Wikipedia sobre Ciencia de Datos, descargaremos y procesaremos el texto y, luego, crearemos una nube de palabras como esta:

![Nube de palabras sobre Ciencia de Datos](../../../../translated_images/es/ds_wordcloud.664a7c07dca57de0.webp)

Visita [`notebook.ipynb`](../../../../1-Introduction/01-defining-data-science/notebook.ipynb ':ignore') para leer el código. También puedes ejecutar el código y ver cómo realiza todas las transformaciones de datos en tiempo real. 

> Si no sabes cómo ejecutar código en un Jupyter Notebook, echa un vistazo a [este artículo](https://soshnikov.com/education/how-to-execute-notebooks-from-github/).



## [Cuestionario posterior a la clase](https://ff-quizzes.netlify.app/en/ds/quiz/1)

## Tareas

* **Tarea 1**: Modifica el código anterior para descubrir conceptos relacionados con los campos de **Big Data** y **Aprendizaje automático**
* **Tarea 2**: [Reflexiona sobre escenarios de Ciencia de Datos](assignment.md)

## Créditos

Esta lección ha sido creada con ♥️ por [Dmitry Soshnikov](http://soshnikov.com)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->