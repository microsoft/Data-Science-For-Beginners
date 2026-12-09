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
Un aspecto fundamental es <b>cómo almacenar</b> los datos; es decir, cómo estructurarlos para permitir un procesamiento más rápido. Hay distintos tipos de bases de datos que almacenan datos estructurados y no estructurados, que <a href="../../2-Working-With-Data/README.md">abordaremos en este curso</a>.
</dd>
<dt>Macrodatos</dt>
<dd>
A menudo necesitamos almacenar y procesar cantidades muy grandes de datos con una estructura relativamente sencilla. Existen métodos y herramientas especiales para almacenar esos datos de forma distribuida en un clúster de computadoras y procesarlos de manera eficiente.
</dd>
<dt>Aprendizaje automático</dt>
<dd>
Una forma de comprender los datos es <b>crear un modelo</b> que pueda predecir un resultado deseado. El desarrollo de modelos a partir de datos se denomina <b>aprendizaje automático</b>. Quizás quieras consultar nuestro plan de estudios <a href="https://aka.ms/ml-beginners">Aprendizaje automático para principiantes</a> para obtener más información.
</dd>
<dt>Inteligencia artificial</dt>
<dd>
La inteligencia artificial (IA) también se basa en datos e implica la creación de modelos muy complejos que imitan los procesos del pensamiento humano. El aprendizaje automático es una rama de la IA. Los métodos de IA suelen permitirnos convertir datos no estructurados (por ejemplo, el lenguaje natural) en perspectivas estructuradas.
</dd>
<dt>Visualización</dt>
<dd>
Las enormes cantidades de datos son incomprensibles para una persona, pero cuando creamos visualizaciones útiles a partir de esos datos, podemos comprenderlos mejor y extraer conclusiones. Por eso, es importante conocer diversas formas de visualizar la información, algo que veremos en la <a href="../../3-Data-Visualization/README.md">Sección 3</a> de nuestro curso. Entre los campos relacionados también se incluyen las <b>infografías</b>y la <b>interacción persona-computadora</b> en general. 
</dd>
</dl>

## Tipos de datos

Como ya hemos mencionado, los datos están en todas partes. Solo tenemos que capturarlos de la manera adecuada!  Es útil distinguir entre datos **estructurados** y **no estructurados** . Los primeros suelen representarse de forma bien organizada, a menudo en una tabla o en varias tablas, mientras que los segundos son simplemente un conjunto de archivos. A veces también hablamos de datos **semiestructurados** , que tienen algún tipo de estructura, aunque esta puede variar mucho.

| Estructurados                                                                   | Semiestructurados                                                                                | No estructurados                            |
| ---------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------- | --------------------------------------- |
| Lista de personas con sus números de teléfono                                      | Páginas de Wikipedia con enlaces                                                                     | Texto de la Encyclopædia Britannica        |
| Temperatura de todas las habitaciones de un edificio, registrada cada minuto durante los últimos 20 años | Colección de artículos científicos en formato JSON con autores, fecha de publicación y resumen | Carpeta compartida con documentos de la empresa     |
| Datos sobre la edad y el género de todas las personas que entran en el edificio                  | Páginas de Internet                                                                                 | Transmisión de video sin procesar de una cámara de vigilancia |

## Dónde obtener datos

Existen muchas fuentes de datos posibles, y sería imposible enumerarlas todas! Sin embargo, mencionemos algunos lugares habituales de los que puedes obtener datos:

* **Estructurados**
  - **Internet de las cosas** (IdC), incluidos los datos de distintos sensores, como los de temperatura o presión, proporciona una gran cantidad de datos útiles. Por ejemplo, si un edificio de oficinas está equipado con sensores de IdC, podemos controlar automáticamente la calefacción y la iluminación para minimizar los costos. 
  - **Encuestas** que pedimos a los usuarios que completen después de una compra o de visitar un sitio web.
  - **El análisis del comportamiento** puede ayudarnos, por ejemplo, a comprender cuánto explora un usuario un sitio y cuál es el motivo habitual por el que lo abandona.
* **No estructurados**
  - **Los textos** pueden ser una valiosa fuente de conocimientos, como una puntuación general de **sentimiento**, o la extracción de palabras clave y significado semántico.
  - **Las imágenes** o los **videos**. Un video de una cámara de vigilancia puede servir para estimar el tráfico en la carretera e informar a las personas sobre posibles atascos.
  - Los registros **del servidor web** pueden servir para saber qué páginas de nuestro sitio se visitan con más frecuencia y durante cuánto tiempo.
* Semiestructurados
  - **Las redes sociales** pueden ser una excelente fuente de datos sobre la personalidad de los usuarios y la posible eficacia con la que difunden información.
  - Cuando tenemos un montón de fotografías de una fiesta, podemos intentar extraer datos sobre la **dinámica de grupo** creando un grafo de las personas que se fotografían entre sí.

Al conocer distintas fuentes posibles de datos, puedes pensar en diferentes situaciones en las que se puedan aplicar técnicas de ciencia de datos para comprender mejor lo que ocurre y mejorar los procesos empresariales. 

## Qué se puede hacer con los datos

En la ciencia de datos, nos centramos en los siguientes pasos del recorrido de los datos:

<dl>
<dt>1) Adquisición de datos</dt>
<dd>
El primer paso es recopilar los datos. En muchos casos, puede ser un proceso sencillo, como cuando los datos llegan a una base de datos desde una aplicación web. A veces, sin embargo, debemos utilizar técnicas especiales. Por ejemplo, la cantidad de datos de los sensores de IdC puede ser abrumadora, por lo que es recomendable usar puntos de conexión intermedios, como IoT Hub, para recopilar todos los datos antes de procesarlos.
</dd>
<dt>2) Almacenamiento de datos</dt>
<dd>
Almacenar datos puede ser difícil, sobre todo si hablamos de macrodatos. Al decidir cómo almacenarlos, conviene anticipar cómo nos gustaría consultarlos en el futuro. Hay varias formas de almacenar datos:
<ul>
<li>Una base de datos relacional almacena un conjunto de tablas y utiliza un lenguaje especial llamado SQL para consultarlas. Por lo general, las tablas se organizan en distintos grupos llamados esquemas. En muchos casos, hay que convertir los datos de su formato original para adaptarlos al esquema.</li>
<li><a href="https://en.wikipedia.org/wiki/NoSQL">Una base de datos NoSQL</a> como <a href="https://azure.microsoft.com/services/cosmos-db/?WT.mc_id=academic-77958-bethanycheum">CosmosDB</a>, no impone esquemas a los datos y permite almacenar datos más complejos, como documentos JSON jerárquicos o grafos. Sin embargo, las bases de datos NoSQL no ofrecen las amplias capacidades de consulta de SQL ni pueden garantizar la integridad referencial; es decir, las reglas que definen cómo se estructuran los datos en las tablas y cómo se relacionan entre sí.</li>
<li><a href="https://en.wikipedia.org/wiki/Data_lake">El almacenamiento en un lago de datos</a> se utiliza para grandes colecciones de datos en formato sin procesar y no estructurado. Los lagos de datos suelen usarse con macrodatos, cuando no todos los datos caben en una sola máquina y es necesario almacenarlos y procesarlos en un clúster de servidores. <a href="https://en.wikipedia.org/wiki/Apache_Parquet">Parquet</a> es un formato de datos que suele utilizarse junto con los macrodatos.</li> 
</ul>
</dd>
<dt>3) Procesamiento de datos</dt>
<dd>
Esta es la parte más emocionante del recorrido de los datos: consiste en convertirlos de su formato original a uno que pueda utilizarse para visualizarlos/o entrenar modelos. Al trabajar con datos no estructurados, como texto o imágenes, quizá necesitemos usar técnicas de IA para extraer <b>características</b> de los datos y convertirlos así a un formato estructurado.
</dd>
<dt>4) Visualización / Conocimientos humanos</dt>
<dd>
A menudo, para comprender los datos, necesitamos visualizarlos. Si contamos con distintas técnicas de visualización, podemos encontrar la representación adecuada para obtener información. Con frecuencia, un científico de datos necesita «jugar con los datos», visualizándolos varias veces y buscando relaciones. También podemos utilizar técnicas estadísticas para comprobar una hipótesis o demostrar una correlación entre distintos datos.   
</dd>
<dt>5) Entrenamiento de un modelo predictivo</dt>
<dd>
Como el objetivo final de la ciencia de datos es poder tomar decisiones basadas en datos, quizá queramos utilizar las técnicas de <a href="http://github.com/microsoft/ml-for-beginners">aprendizaje automático</a> para crear un modelo predictivo. Después podemos usarlo para hacer predicciones con nuevos conjuntos de datos de estructuras similares.
</dd>
</dl>

Por supuesto, dependiendo de los datos concretos, puede que falten algunos pasos (por ejemplo, cuando ya tenemos los datos en la base de datos o cuando no necesitamos entrenar un modelo); también puede que algunos pasos se repitan varias veces (como el procesamiento de datos).

## Digitalización y transformación digital

En la última década, muchas empresas empezaron a comprender la importancia de los datos para tomar decisiones empresariales. Para aplicar los principios de la ciencia de datos a la gestión de una empresa, primero hay que recopilar datos; es decir, traducir los procesos empresariales a un formato digital. A esto se le conoce como **digitalización**.  La aplicación de técnicas de ciencia de datos a esos datos para orientar las decisiones puede generar aumentos significativos de la productividad (o incluso un cambio de rumbo empresarial), lo que se denomina **transformación digital**.

Veamos un ejemplo. Supongamos que tenemos un curso de ciencia de datos (como este) que impartimos en línea a estudiantes y queremos mejorarlo usando la ciencia de datos. ¿Cómo podemos hacerlo?

Podemos empezar preguntando: «¿Qué se puede digitalizar?». La forma más sencilla sería medir cuánto tarda cada estudiante en completar cada módulo y evaluar los conocimientos adquiridos mediante un examen de opción múltiple al final de cada módulo. Al calcular el tiempo promedio que tardan todos los estudiantes, podemos averiguar qué módulos les resultan más difíciles y trabajar para simplificarlos.

> Podrías argumentar que este método no es ideal porque los módulos pueden tener distintas duraciones. Probablemente sería más justo dividir el tiempo por la duración del módulo (expresada en número de caracteres)y comparar esos valores.

Cuando empezamos a analizar los resultados de pruebas de opción múltiple, podemos intentar determinar qué conceptos les cuesta comprender a los estudiantes y usar esa información para mejorar el contenido. Para ello, debemos diseñar las pruebas de modo que cada pregunta corresponda a un concepto o a un conjunto de conocimientos.

Si queremos complicarlo aún más, podemos graficar el tiempo que se tarda en completar cada módulo en función de la categoría de edad de los estudiantes. Podríamos descubrir que, para algunas categorías de edad, se tarda un tiempo excesivamente largo en completar el módulo, o que los estudiantes lo abandonan antes de terminarlo. Esto puede ayudarnos a recomendar edades para el módulo y a reducir la insatisfacción de las personas causada por expectativas equivocadas.

## 🚀 Desafío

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