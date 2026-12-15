# Introducción a la ética de datos

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/es/02-Ethics.728d166895302ab0.webp)|
|:---:|
| Ética de la ciencia de datos - _Apunte visual de [@nitya](https://twitter.com/nitya)_ |

---

Todos somos ciudadanos de los datos que vivimos en un mundo basado en datos.

Los mercados de datos permiten a las organizaciones intercambiar conjuntos de datos. Como **desarrolladores de aplicaciones**, podemos integrar perspectivas basadas en datos y automatización mediante algoritmos en las experiencias de usuario, pero la disponibilidad no establece permiso, calidad ni idoneidad. También debemos considerar los posibles daños cuando los algoritmos se utilizan a gran escala.

Para **científicos de datos**, las grandes colecciones de datos personales y conductuales permiten crear perfiles detallados. Estos perfiles pueden influir en las decisiones sin que las personas entiendan cómo. Esto plantea preguntas sobre la privacidad, la autonomía, el consentimiento informado y si es necesario recopilar los datos. Los principios aquí expuestos no dependen de una previsión concreta del volumen mundial de datos.

La ética de datos es _un conjunto necesario de salvaguardas_ para la ciencia y la ingeniería de datos, que nos ayuda a minimizar los posibles daños y las consecuencias no deseadas. La siguiente ilustración de Gartner de 2020 es un ejemplo histórico del interés de la industria por estos temas, no una previsión actual.

![Ciclo de expectativas de Gartner para la IA - 2020](https://images-cdn.newscred.com/Zz1mOWJhNzlkNDA2ZTMxMWViYjRiOGFiM2IyMjQ1YmMwZQ==)

En esta lección, exploraremos el fascinante campo de la ética de datos, desde los conceptos fundamentales y los desafíos hasta los estudios de casos y los conceptos de IA aplicada, como la gobernanza, que ayudan a establecer una cultura ética en los equipos y las organizaciones que trabajan con datos e IA.




## Objetivos de aprendizaje y requisitos previos

A partir del proceso de ciencia de datos de la lección 01, identifica a las personas afectadas, distingue las cuestiones éticas de las conclusiones jurídicas y propón medidas de protección prácticas. No se necesita programación ni una cuenta. Los ejemplos históricos ilustran principios; no constituyen asesoramiento jurídico actual.

## [Cuestionario previo a la clase](https://ff-quizzes.netlify.app/en/ds/quiz/2) 🎯

## Definiciones básicas

Empecemos por entender la terminología básica.

La palabra «ética» proviene del [término griego «ethikos»](https://en.wikipedia.org/wiki/Ethics) (y de su raíz «ethos») que significa _carácter o naturaleza moral_. 

**La ética** trata de los valores compartidos y los principios morales que rigen nuestro comportamiento en la sociedad. La ética no se basa en las leyes, sino en
normas ampliamente aceptadas sobre lo que está «bien y mal». Sin embargo, las consideraciones éticas pueden influir en las iniciativas de gobernanza corporativa y en las regulaciones gubernamentales que generan más incentivos para el cumplimiento.

**La ética de datos** es una [nueva rama de la ética](https://royalsocietypublishing.org/doi/full/10.1098/rsta.2016.0360#sec-1) que «estudia y evalúa los problemas morales relacionados con los _datos, los algoritmos y las prácticas correspondientes_". Aquí, **"datos"** se centra en las acciones relacionadas con la generación, el registro, la selección, el procesamiento, la difusión, el intercambio y el uso; **"algoritmos"** se centra en la IA, los agentes, el aprendizaje automático y los robots; y **"prácticas"** se centra en temas como la innovación responsable, la programación, la piratería informática y los códigos de ética».

**La ética aplicada** es la [aplicación práctica de consideraciones morales](https://en.wikipedia.org/wiki/Applied_ethics). Es el proceso de investigar cuestiones éticas en _acciones, productos y procesos del mundo real_, y luego tomar medidas correctivas para mantenerlos alineados con nuestros valores éticos.

**La cultura ética** consiste en [_poner en práctica_ la ética aplicada](https://hbr.org/2019/05/how-to-design-an-ethical-organization) para garantizar que nuestros principios y prácticas éticos se adopten de manera coherente y escalable en toda la organización. Las culturas éticas exitosas definen principios éticos para toda la organización, ofrecen incentivos significativos para el cumplimiento y refuerzan las normas éticas al fomentar y promover los comportamientos deseados en todos los niveles de la organización.


## Conceptos de ética

En esta sección, hablaremos de conceptos como **los valores compartidos** (los principios) y **los desafíos éticos** (los problemas) de la ética de datos, y exploraremos **estudios de casos** que te ayudarán a comprender estos conceptos en contextos del mundo real.

### 1. Principios éticos

Toda estrategia de ética de datos comienza por definir _principios éticos_ —los «valores compartidos» que describen los comportamientos aceptables y guían las acciones conformes en nuestros proyectos de datos e IA—. Puedes definirlos a nivel individual o de equipo. Sin embargo, la mayoría de las grandes organizaciones los describen en una _declaración de misión de IA ética_ o en un marco definido a nivel corporativo y aplicado de manera coherente en todos los equipos.

**Ejemplo:** La declaración de misión de [IA responsable](https://www.microsoft.com/en-us/ai/responsible-ai) de Microsoft dice: _"Nos comprometemos a impulsar una IA basada en principios éticos que pongan a las personas en primer lugar"_ e identifica 6 principios éticos en el siguiente marco:

![IA responsable en Microsoft](https://docs.microsoft.com/en-gb/azure/cognitive-services/personalizer/media/ethics-and-responsible-use/ai-values-future-computed.png)

Exploremos brevemente estos principios. _La transparencia_ y _la rendición de cuentas_ son valores fundamentales en los que se basan los demás principios; empecemos por ellos:

* [**La rendición de cuentas**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) hace que los profesionales sean _responsables_ de sus operaciones de datos e IA, así como del cumplimiento de estos principios éticos.
* [**La transparencia**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) garantiza que las acciones relacionadas con los datos y la IA sean _comprensibles_ (interpretables) para los usuarios, y explica el qué y el porqué de las decisiones.
* [**La equidad**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1%3aprimaryr6) se centra en garantizar que la IA trate a _todas las personas_ con equidad, abordando cualquier sesgo sociotécnico sistémico o implícito presente en los datos y los sistemas.
* [**Fiabilidad y seguridad**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) garantiza que la IA se comporte de manera _coherente_ con los valores definidos, minimizando los posibles daños y las consecuencias no deseadas.
* [**Privacidad y seguridad**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) consiste en comprender el linaje de los datos y ofrecer a los usuarios _protección de la privacidad de los datos y salvaguardas relacionadas_ .
* [**Inclusividad**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) consiste en diseñar soluciones de IA con intención y adaptarlas para satisfacer _una amplia variedad de necesidades humanas_ y capacidades.

> 🚨 Piensa cuál podría ser tu declaración de misión sobre ética de datos. Explora los marcos de IA ética de otras organizaciones; aquí tienes ejemplos de [IBM](https://www.ibm.com/cloud/learn/ai-ethics), [Google](https://ai.google/principles)y [Facebook](https://ai.facebook.com/blog/facebooks-five-pillars-of-responsible-ai/). ¿Qué valores compartidos tienen en común? ¿Cómo se relacionan estos principios con el producto de IA o el sector en el que operan?

### 2. Desafíos éticos

Una vez definidos los principios éticos, el siguiente paso es evaluar nuestras acciones relacionadas con los datos y la IA para comprobar si se ajustan a esos valores compartidos. Piensa en tus acciones en dos categorías: _recopilación de datos_ y _diseño de algoritmos_. 

En la recopilación de datos, es probable que las acciones involucren **datos personales** o información de identificación personal (PII) de personas vivas identificables. Esto incluye [diversos elementos de datos no personales](https://ec.europa.eu/info/law/law-topic/data-protection/reform/what-personal-data_en) que _en conjunto_ identifican a una persona. Los desafíos éticos pueden estar relacionados con _la privacidad de los datos_, _la propiedad de los datos_, y temas relacionados, como _el consentimiento informado_ y _los derechos de propiedad intelectual_ de los usuarios.

En el diseño de algoritmos, las acciones implicarán recopilar y seleccionar **conjuntos de datos**, para luego utilizarlos para entrenar e implementar **modelos de datos** que predicen resultados o automatizan decisiones en contextos del mundo real. Los desafíos éticos pueden surgir del _sesgo de los conjuntos de datos_, _la calidad de los datos_ los problemas de _falta de equidad_ y la _tergiversación_ en los algoritmos, incluidos algunos problemas de naturaleza sistémica.

En ambos casos, los desafíos éticos señalan ámbitos en los que nuestras acciones pueden entrar en conflicto con nuestros valores compartidos. Para detectar, mitigar, minimizar o eliminar estas preocupaciones, debemos plantearnos preguntas morales de «sí o/no» sobre nuestras acciones y luego tomar las medidas correctivas necesarias. Veamos algunos desafíos éticos y las preguntas morales que plantean:


#### 2.1 Propiedad de los datos

La recopilación de datos suele involucrar datos personales que pueden identificar a los sujetos de los datos. [La propiedad de los datos](https://permission.io/blog/data-ownership) trata del _control_ y los [_derechos de los usuarios_](https://permission.io/blog/data-ownership) relacionados con la creación, el procesamiento y la difusión de los datos. 

Las preguntas morales que debemos plantearnos son: 

 * ¿Quién es el propietario de los datos? (¿el usuario o la organización?)
 * ¿Qué derechos tienen los sujetos de los datos? (Por ejemplo: acceso, supresión, portabilidad)
 * ¿Qué derechos tienen las organizaciones? (Por ejemplo: rectificar reseñas malintencionadas de usuarios)

#### 2.2 Consentimiento informado

[El consentimiento informado](https://legaldictionary.net/informed-consent/) define el acto por el cual los usuarios aceptan una acción, (como la recopilación de datos,) con una _comprensión completa_ de los hechos pertinentes, incluidos el propósito, los posibles riesgos y las alternativas. 

Estas son algunas preguntas que puedes explorar:

 * ¿El usuario (o sujeto de los datos) dio permiso para recopilar y utilizar los datos?
 * ¿Entendió el usuario el propósito para el que se recopilaron esos datos?
 * ¿Entendió el usuario los posibles riesgos de su participación?

#### 2.3 Propiedad intelectual

[La propiedad intelectual](https://en.wikipedia.org/wiki/Intellectual_property) se refiere a creaciones intangibles fruto de la iniciativa humana que pueden _tener valor económico_ para particulares o empresas. 

Estas son algunas preguntas que puedes explorar:

 * ¿Los datos recopilados tenían valor económico para un usuario o una empresa?
 * ¿Tiene el **usuario** propiedad intelectual en este caso?
 * ¿Tiene la **organización** propiedad intelectual en este caso?
 * Si existen estos derechos, ¿cómo los protegemos?

#### 2.4 Privacidad de los datos

[La privacidad de los datos](https://www.northeastern.edu/graduate/blog/what-is-data-privacy/) o privacidad de la información se refiere a preservar la privacidad de los usuarios y proteger su identidad en relación con la información de identificación personal. 

Estas son algunas preguntas que puedes explorar:

 * ¿Están protegidos los datos (personales) de los usuarios contra ataques y filtraciones?
 * ¿Solo pueden acceder a los datos de los usuarios quienes estén autorizados y en los contextos permitidos?
 * ¿Se preserva el anonimato de los usuarios cuando los datos se comparten o difunden?
 * ¿Podría alguien volver a identificar a una persona vinculando este conjunto de datos con otra información?


#### 2.5 Derecho al olvido

El [derecho al olvido](https://en.wikipedia.org/wiki/Right_to_be_forgotten) o [derecho de supresión](https://www.gdpreu.org/right-to-be-forgotten/) ofrece a los usuarios protección adicional de sus datos personales. En concreto, les da derecho a solicitar que se eliminen o retiren sus datos personales de las búsquedas en Internet y de otros lugares, _en circunstancias específicas_ lo que les permite empezar de nuevo en línea sin que sus acciones pasadas se utilicen en su contra.

Estas son algunas preguntas que puedes explorar:

 * ¿El sistema permite que los sujetos de los datos soliciten la supresión?
 * ¿La retirada del consentimiento del usuario debería activar la supresión automática?
 * ¿Se recopilaron datos sin consentimiento o por medios ilícitos?
 * ¿Cumplimos con las regulaciones gubernamentales sobre privacidad de datos?


#### 2.6 Sesgo de los conjuntos de datos

El sesgo de los conjuntos de datos o [sesgo de recopilación](http://researcharticles.com/index.php/bias-in-data-collection-in-research/) se produce al seleccionar un _subconjunto no representativo_ de datos para desarrollar algoritmos, lo que puede generar resultados injustos para distintos grupos. Entre los tipos de sesgo se incluyen el sesgo de selección o muestreo, el sesgo de voluntariado y el sesgo instrumental. 

Estas son algunas preguntas que puedes explorar:

 * ¿Reclutamos un conjunto representativo de sujetos de los datos?
 * ¿Comprobamos si el conjunto de datos recopilado o seleccionado presenta diversos sesgos?
 * ¿Podemos mitigar o eliminar los sesgos detectados?

#### 2.7 Calidad de los datos

[La calidad de los datos](https://lakefs.io/data-quality-testing/) evalúa la validez del conjunto de datos seleccionado que se utiliza para desarrollar nuestros algoritmos y comprueba si las características y los registros cumplen los requisitos de precisión y coherencia necesarios para el propósito de nuestra IA.

Estas son algunas preguntas que puedes explorar:

 * ¿Recopilamos _características_ válidas para nuestro caso de uso?
 * ¿Se recopilaron los datos de manera _coherente_ en diversas fuentes de datos?
 * ¿El conjunto de datos está _completo_ para diversas condiciones o situaciones?
 * ¿La información se recopila _con precisión_ para reflejar la realidad?

#### 2.8 Equidad algorítmica

[La equidad algorítmica](https://towardsdatascience.com/what-is-algorithm-fairness-3182e161cf9f) comprueba si el diseño del algoritmo discrimina sistemáticamente a determinados subgrupos de sujetos de los datos, lo que puede provocar [daños potenciales](https://docs.microsoft.com/en-us/azure/machine-learning/concept-fairness-ml) en la _asignación_ (cuando se niegan o retiran recursos a ese grupo,) y en la _calidad del servicio_ (cuando la IA es menos precisa para algunos subgrupos que para otros.). 

Estas son algunas preguntas que puedes explorar:

 * ¿Evaluamos la precisión del modelo para distintos subgrupos y condiciones?
 * ¿Examinamos el sistema para detectar posibles daños, (por ejemplo, estereotipos?)?
 * ¿Podemos revisar los datos o volver a entrenar los modelos para mitigar los daños identificados?

Explora recursos como las [listas de verificación de equidad en IA](https://query.prod.cms.rt.microsoft.com/cms/api/am/binary/RE4t6dA) para obtener más información.

#### 2.9 Tergiversación

[La tergiversación de los datos](https://www.sciencedirect.com/topics/computer-science/misrepresentation) consiste en preguntarnos si comunicamos de forma engañosa los hallazgos obtenidos a partir de datos comunicados con honestidad para respaldar una narrativa deseada. 

Estas son algunas preguntas que puedes explorar:

 * ¿Presentamos datos incompletos o inexactos?
 * ¿Visualizamos los datos de una manera que lleva a conclusiones engañosas?
 * ¿Utilizamos técnicas estadísticas selectivas para manipular los resultados?
 * ¿Hay explicaciones alternativas que podrían llevar a una conclusión distinta?

#### 2.10 Libre elección

La [ilusión de libre elección](https://www.datasciencecentral.com/profiles/blogs/the-illusion-of-choice) se produce cuando las «arquitecturas de elección» de los sistemas utilizan algoritmos de toma de decisiones para orientar a las personas hacia un resultado preferido, aunque parezca que les ofrecen opciones y control. Estos [patrones oscuros](https://www.darkpatterns.org/) pueden causar daños sociales y económicos a los usuarios. Como las decisiones de los usuarios repercuten en los perfiles de comportamiento, estas acciones pueden orientar decisiones futuras y amplificar o prolongar el impacto de esos daños.

Estas son algunas preguntas que puedes explorar:

 * ¿Entendió el usuario las implicaciones de tomar esa decisión?
 * ¿Conocía el usuario las (alternativas) y las ventajas y desventajas de cada una?
 * ¿Puede el usuario revertir más adelante una decisión automatizada o influenciada?

### 3. Estudios de casos

Para situar estos desafíos éticos en contextos reales, resulta útil analizar estudios de caso que destaquen los posibles daños y consecuencias para las personas y la sociedad cuando se pasan por alto estas infracciones éticas. 

Aquí tienes algunos ejemplos:

| Desafío ético | Estudio de caso  | 
|--- |--- |
| **Consentimiento informado** | 1972 - [Estudio de sífilis de Tuskegee](https://en.wikipedia.org/wiki/Tuskegee_Syphilis_Study) : a los hombres afroamericanos que participaron en el estudio se les prometió atención médica gratuita _pero fueron engañados_ por investigadores que no les informaron de su diagnóstico ni de la disponibilidad de tratamientos. Muchos participantes murieron y sus parejas o hijos se vieron afectados; el estudio duró 40 años. | 
| **Privacidad de los datos** |  2007: el [premio de datos de Netflix](https://www.wired.com/2007/12/why-anonymous-data-sometimes-isnt/) proporcionó a los investigadores _10 millones de calificaciones de películas anonimizadas de 50 000 clientes_ para ayudar a mejorar los algoritmos de recomendación. Sin embargo, los investigadores pudieron correlacionar los datos anonimizados con datos que permitían identificar a las personas en _conjuntos de datos externos_ (por ejemplo, comentarios de IMDb) y, en la práctica, «desanonimizar» a algunos suscriptores de Netflix.|
| **Sesgo en la recopilación**  | En 2013, la ciudad de Boston [desarrolló Street Bump](https://www.boston.gov/transportation/street-bump), una aplicación que permitía a los ciudadanos notificar baches, lo que proporcionaba a la ciudad mejores datos sobre las carreteras para detectar y reparar problemas. Sin embargo, [las personas de grupos de menores ingresos tenían menos acceso a automóviles y teléfonos](https://hbr.org/2013/04/the-hidden-biases-in-big-data), por lo que los problemas en sus calles no quedaban reflejados en la aplicación. Los desarrolladores colaboraron con académicos para abordar los problemas de _acceso equitativo y brechas digitales_ en aras de la equidad. |
| **Equidad algorítmica** | En 2018, el [estudio Gender Shades](http://gendershades.org/overview.html) midió las diferencias en las tasas de error entre grupos evaluados según el tono de piel y el género binario en clasificadores comerciales. Por separado, las quejas sobre la Apple Card en 2019 suscitaron inquietudes sobre la equidad; la [investigación de 2021 del regulador de Nueva York](https://www.dfs.ny.gov/reports_and_publications/press_releases/pr202103231) llegó a **no** encontrar pruebas de discriminación ilegal, pero sí detectó deficiencias en materia de transparencia y atención al cliente. Hay que distinguir entre una acusación, una disparidad medida y una conclusión jurídica. |
| **Representación engañosa de datos** | En 2020, el [Departamento de Salud Pública de Georgia publicó gráficos sobre la COVID-19](https://www.vox.com/covid-19-coronavirus-us-response-trump/2020/5/18/21262265/georgia-covid-19-cases-declining-reopening) que parecían inducir a error a la ciudadanía sobre las tendencias de casos confirmados al ordenar el eje x de forma no cronológica. Este ejemplo ilustra la representación engañosa mediante trucos de visualización. |
| **Ilusión de libre elección** | En 2020, la aplicación educativa [ABCmouse pagó $10 millones de dólares para resolver una queja de la FTC](https://www.washingtonpost.com/business/2020/09/04/abcmouse-10-million-ftc-settlement/) en la que se alegaba que los padres quedaban atrapados en suscripciones de pago que no podían cancelar. Esto ilustra los patrones oscuros en las arquitecturas de elección, que empujan a los usuarios hacia opciones potencialmente perjudiciales. |
| **Privacidad de los datos y derechos de los usuarios** | En 2021, los reportajes sobre los [datos de más de 530 millones de usuarios de Facebook expuestos](https://www.npr.org/2021/04/09/986005820/after-data-breach-exposes-530-million-facebook-says-it-will-not-notify-users) plantearon preguntas sobre las notificaciones y la transparencia. Esto no fue la causa del acuerdo independiente de la [2019 $FTC por 5 000 millones de dólares sobre privacidad](https://www.ftc.gov/news-events/news/press-releases/2019/07/ftc-imposes-5-billion-penalty-sweeping-new-privacy-restrictions-facebook). Distingue entre hechos documentados, conclusiones jurídicas y tu evaluación ética. |

¿Quieres explorar más estudios de caso? Consulta estos recursos:

* [Ethics Unwrapped](https://ethicsunwrapped.utexas.edu/case-studies) : dilemas éticos en diversos sectores. 
* [Curso de Ética de la ciencia de datos](https://www.coursera.org/learn/data-science-ethics#syllabus) : análisis de estudios de caso emblemáticos.
* [Dónde han salido mal las cosas](https://deon.drivendata.org/examples/) : lista de verificación de deon con ejemplos

> 🚨 Piensa en los estudios de caso que has visto: ¿has vivido o te has visto afectado por un desafío ético similar? ¿Se te ocurre al menos otro estudio de caso que ilustre alguno de los desafíos éticos que hemos tratado en esta sección?

## Ética aplicada

Hemos hablado de conceptos éticos, desafíos y estudios de caso en contextos reales. Pero ¿cómo empezamos a _aplicar_ principios y prácticas éticos en nuestros proyectos? ¿Y cómo podemos _poner en práctica_ estas prácticas para mejorar la gobernanza? Exploremos algunas soluciones del mundo real: 

### 1. Códigos profesionales

Los códigos profesionales ofrecen a las organizaciones una opción para «incentivar» a sus miembros a respaldar sus principios éticos y su declaración de misión. Los códigos son _directrices morales_ para la conducta profesional que ayudan a empleados o miembros a tomar decisiones acordes con los principios de su organización. Sin embargo, su eficacia depende de que los miembros los cumplan voluntariamente; aun así, muchas organizaciones ofrecen recompensas y sanciones adicionales para motivar su cumplimiento.

Algunos ejemplos son:

 * [Oxford Munich](http://www.code-of-ethics.org/code-of-conduct/) Código de Ética
 * [Asociación de Ciencia de Datos](http://datascienceassn.org/code-of-conduct.html) Código de conducta (creado en 2013)
 * [Código de Ética y Conducta Profesional de ACM](https://www.acm.org/code-of-ethics) (vigente desde 1993)

> 🚨 ¿Perteneces a una organización profesional de ingeniería o ciencia de datos? Explora su sitio web para ver si define un código de ética profesional. ¿Qué dice esto sobre sus principios éticos? ¿Cómo «incentiva» a sus miembros a seguir el código?

### 2. Listas de verificación ética

Aunque los códigos profesionales definen la _conducta ética_ que se exige a los profesionales, [tienen limitaciones conocidas](https://resources.oreilly.com/examples/0636920203964/blob/master/of_oaths_and_checklists.md) en cuanto a su aplicación, especialmente en proyectos a gran escala. Por ello, muchos expertos en ciencia de datos [recomiendan listas de verificación](https://resources.oreilly.com/examples/0636920203964/blob/master/of_oaths_and_checklists.md), que pueden **vincular los principios con las prácticas** de formas más deterministas y prácticas. 

Las listas de verificación convierten las preguntas en tareas de «sí/o no» que se pueden poner en práctica y registrar como parte de los flujos de trabajo habituales de lanzamiento de productos. 

Algunos ejemplos son:

 * [Deon](https://deon.drivendata.org/) : una lista de verificación de ética de datos de propósito general, elaborada a partir de [recomendaciones del sector](https://deon.drivendata.org/#checklist-citations) y disponible con una herramienta de línea de comandos para facilitar su integración.
 * [Lista de verificación de auditoría de privacidad](https://cyber.harvard.edu/ecommerce/privacyaudit.html) : ofrece orientación general sobre prácticas de gestión de la información desde la perspectiva de la exposición jurídica y social.
 * [Lista de verificación de equidad en IA](https://www.microsoft.com/en-us/research/project/ai-fairness-checklist/) : creada por profesionales de IA para fomentar la adopción e integración de comprobaciones de equidad en los ciclos de desarrollo de IA.
 * [22 preguntas sobre ética de datos e IA](https://medium.com/the-organization/22-questions-for-ethics-in-data-and-ai-efb68fd19429) : marco más abierto, estructurado para una exploración inicial de cuestiones éticas en el diseño, la implementación y los contextos organizativos.

### 3. Normativas éticas

La ética consiste en definir valores compartidos y hacer lo correcto _voluntariamente_. **El cumplimiento** consiste en _respetar la ley_ cuando y donde esté definida. **La gobernanza** abarca, en términos generales, todas las formas en que operan las organizaciones para hacer cumplir los principios éticos y acatar las leyes establecidas.

En la actualidad, la gobernanza adopta dos formas en las organizaciones. En primer lugar, consiste en definir los principios de **IA ética** y establecer prácticas para poner en práctica su adopción en todos los proyectos relacionados con la IA de la organización. En segundo lugar, consiste en cumplir todas las **normativas de protección de datos** impuestas por los gobiernos en las regiones donde opera.

Algunos ejemplos de normativas de protección de datos y privacidad son:

 * `1974`, [Ley de Privacidad de EE. UU.](https://www.justice.gov/opcl/privacy-act-1974) : regula la _recopilación, el uso y la divulgación por parte del gobierno federal._ de información personal.
 * `1996`, [Ley de Portabilidad y Responsabilidad de Seguros Médicos de EE. UU. (HIPAA)](https://www.cdc.gov/phlp/publications/topic/hipaa.html) : protege los datos personales de salud.
 * `1998`, [Ley de Protección de la Privacidad Infantil en Internet de EE. UU. (COPPA)](https://www.ftc.gov/enforcement/rules/rulemaking-regulatory-reform-proceedings/childrens-online-privacy-protection-rule) : protege la privacidad de los datos de menores de 13 años.
 * `2018`, [Reglamento General de Protección de Datos (GDPR)](https://gdpr-info.eu/) : establece derechos de los usuarios y protege los datos y la privacidad.
 * `2018`, [Ley de Privacidad del Consumidor de California (CCPA)](https://www.oag.ca.gov/privacy/ccpa) otorga a los consumidores más _derechos_ sobre sus (datos) personales.
 * `2021`, la [Ley de Protección de la Información Personal](https://www.reuters.com/world/china/china-passes-new-personal-data-privacy-law-take-effect-nov-1-2021-08-20/) de China se aprobó y entró en vigor el 1 de noviembre de 2021. Se trata de un hito histórico, no de un resumen de todas las obligaciones vigentes. Consulta la ley y las directrices del organismo regulador aplicables a tu jurisdicción y fecha.

> 🚨 La Unión Europea definió el GDPR (Reglamento General de Protección de Datos) que sigue siendo una de las normativas de privacidad de datos más influyentes en la actualidad. ¿Sabías que también establece [8 derechos de los usuarios](https://www.freeprivacypolicy.com/blog/8-user-rights-gdpr) para proteger la privacidad digital y los datos personales de la ciudadanía? Descubre cuáles son y por qué son importantes.


### 4. Cultura ética

Ten en cuenta que sigue existiendo una brecha intangible entre el _cumplimiento_ (—hacer lo suficiente para cumplir «la letra de la ley»—) y abordar [problemas sistémicos](https://www.coursera.org/learn/data-science-ethics/home/week/4) (como la inercia institucional, la asimetría de la información y la desigualdad distributiva) que pueden acelerar la instrumentalización de la IA. 

Esto último requiere [enfoques colaborativos para definir culturas éticas](https://towardsdatascience.com/why-ai-ethics-requires-a-culture-driven-approach-26f451afa29f) que generen conexiones emocionales y valores compartidos coherentes _en las organizaciones_ del sector. Esto exige más [culturas formales de ética de datos](https://www.codeforamerica.org/news/formalizing-an-ethical-data-culture/) en las organizaciones, que permitan que _cualquier persona_ pueda [tirar del cordón Andon](https://en.wikipedia.org/wiki/Andon_(manufacturing)) (para plantear inquietudes éticas desde las primeras etapas del proceso) y que conviertan las _evaluaciones éticas_ (por ejemplo, en la contratación) en un criterio fundamental para la formación de equipos en proyectos de IA.

---

## [Cuestionario posterior a la lección](https://ff-quizzes.netlify.app/en/ds/quiz/3) 🎯

## Repaso y estudio autónomo 

Los cursos y los libros ayudan a comprender los conceptos y desafíos éticos fundamentales, mientras que los estudios de caso y las herramientas ayudan a aplicar prácticas éticas en contextos reales. Aquí tienes algunos recursos para empezar.

* [Aprendizaje automático para principiantes](https://github.com/microsoft/ML-For-Beginners/blob/main/1-Introduction/3-fairness/README.md) : lección sobre equidad de Microsoft.
* [Principios de IA responsable](https://docs.microsoft.com/en-us/learn/modules/responsible-ai-principles/) : itinerario de aprendizaje gratuito de Microsoft Learn.
* [Ética y ciencia de datos](https://resources.oreilly.com/examples/0636920203964) : libro electrónico de O'Reilly (M. Loukides, H. Mason y otros)
* [Ética de la ciencia de datos](https://www.coursera.org/learn/data-science-ethics#syllabus) : curso en línea de la Universidad de Michigan.
* [Ethics Unwrapped](https://ethicsunwrapped.utexas.edu/case-studies) : estudios de caso de la Universidad de Texas.

## Tarea

[Escribe un estudio de caso sobre ética de datos](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->