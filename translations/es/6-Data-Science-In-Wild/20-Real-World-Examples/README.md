# Ciencia de datos en el mundo real

| ![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/es/20-DataScience-RealWorld.976976229ee11342.webp) |
| :--------------------------------------------------------------------------------------------------------------: |
|               Ciencia de datos en el mundo real - _Apunte visual de [@nitya](https://twitter.com/nitya)_               |

Estamos casi al final de este recorrido de aprendizaje!

Empezamos con definiciones de ciencia de datos y ética, exploramos diversas herramientas y técnicas para el análisis y la visualización de datos, repasamos el ciclo de vida de la ciencia de datos y analizamos cómo escalar y automatizar los flujos de trabajo de ciencia de datos con servicios de computación en la nube. Así que probablemente te estés preguntando: _"¿Cómo aplico exactamente todo lo aprendido a situaciones del mundo real?"_

En esta lección, exploraremos aplicaciones de la ciencia de datos en el mundo real en distintos sectores y veremos ejemplos específicos de investigación, humanidades digitales y sostenibilidad. Analizaremos oportunidades para proyectos estudiantiles y concluiremos con recursos útiles para que continúes tu recorrido de aprendizaje!

## Cuestionario previo a la lección

## [Cuestionario previo a la lección](https://ff-quizzes.netlify.app/en/ds/quiz/38)

## Ciencia de datos + industria

Gracias a la democratización de la IA, a los desarrolladores les resulta ahora más fácil diseñar e integrar la toma de decisiones basada en IA y los conocimientos derivados de los datos en las experiencias de usuario y los flujos de trabajo de desarrollo. Aquí tienes algunos ejemplos de cómo se «aplica» la ciencia de datos en aplicaciones del mundo real en distintos sectores:

 * [Google Flu Trends](https://www.wired.com/2015/10/can-learn-epic-failure-google-flu-trends/) usó la ciencia de datos para correlacionar términos de búsqueda con las tendencias de la gripe. Aunque el enfoque tenía deficiencias, ayudó a generar conciencia sobre las posibilidades (y los desafíos) de las predicciones sanitarias basadas en datos.

 * [Predicciones de rutas de UPS](https://www.technologyreview.com/2018/11/21/139000/how-ups-uses-ai-to-outsmart-bad-weather/) - explica cómo UPS usa la ciencia de datos y el aprendizaje automático para predecir rutas óptimas de entrega, teniendo en cuenta las condiciones meteorológicas, los patrones de tráfico, los plazos de entrega y otros factores.

 * [Visualización de rutas de taxis de Nueva York](http://chriswhong.github.io/nyctaxi/) - los datos recopilados mediante [las leyes de libertad de información](https://chriswhong.com/open-data/foil_nyc_taxi/) ayudaron a visualizar un día en la vida de los taxis de Nueva York, lo que nos permite comprender cómo se desplazan por la ciudad ajetreada, cuánto ganan y cuánto duran los trayectos en cada período de 24 horas.

 * [Banco de trabajo de ciencia de datos de Uber](https://eng.uber.com/dsw/) - utiliza datos (sobre lugares de recogida y destino, duración del viaje, rutas preferidas, etc.) recopilados de millones de viajes de Uber *diarios* para crear una herramienta de análisis de datos que ayude a tomar decisiones sobre precios, seguridad, detección de fraude y navegación.

 * [Analítica deportiva](https://towardsdatascience.com/scope-of-analytics-in-sports-world-37ed09c39860) - se centra en _el análisis predictivo_ (el análisis de equipos y jugadores; piensa en [Moneyball](https://datasciencedegree.wisconsin.edu/blog/moneyball-proves-importance-big-data-big-ideas/) - y la gestión de aficionados) y _la visualización de datos_ (paneles de equipos y aficionados, partidos, etc.) con aplicaciones como la detección de talentos, las apuestas deportivas y la gestión de inventario/de las instalaciones.

 * [Ciencia de datos en la banca](https://data-flair.training/blogs/data-science-in-banking/) - destaca el valor de la ciencia de datos en el sector financiero, con aplicaciones que van desde la modelización de riesgos y la detección de fraude hasta la segmentación de clientes, la predicción en tiempo real y los sistemas de recomendación. El análisis predictivo también impulsa medidas fundamentales, como las [puntuaciones crediticias](https://dzone.com/articles/using-big-data-and-predictive-analytics-for-credit).

 * [Ciencia de datos en la atención sanitaria](https://data-flair.training/blogs/data-science-in-healthcare/) - destaca aplicaciones como las imágenes médicas (p. ej., resonancia magnética, rayos X, tomografía computarizada), la genómica (la secuenciación del ADN), el desarrollo de fármacos (la evaluación de riesgos y la predicción del éxito), el análisis predictivo (la atención al paciente y la logística de suministros), el seguimiento y la prevención de enfermedades, etc.

![Aplicaciones de la ciencia de datos en el mundo real](../../../../translated_images/es/data-science-applications.4e5019cd8790ebac.webp) Crédito de la imagen: [Data Flair: 6 aplicaciones increíbles de la ciencia de datos ](https://data-flair.training/blogs/data-science-applications/)

La figura muestra otros ámbitos y ejemplos de aplicación de técnicas de ciencia de datos. ¿Quieres explorar otras aplicaciones? Consulta la sección [Repaso y estudio autónomo](?id=review-amp-self-study) más abajo.

## Ciencia de datos + investigación

| ![ Apunte visual de [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/es/20-DataScience-Research.da434814c51b4ef8.webp) |
| :---------------------------------------------------------------------------------------------------------------: |
|              Ciencia de datos e investigación - _Apunte visual de [@nitya](https://twitter.com/nitya)_              |

Aunque las aplicaciones del mundo real suelen centrarse en casos de uso industrial a gran escala, las aplicaciones y los proyectos de _investigación_ pueden ser útiles desde dos perspectivas:

* _oportunidades de innovación_ - explorar la creación rápida de prototipos de conceptos avanzados y probar experiencias de usuario para aplicaciones de próxima generación.
* _desafíos de implementación_ - investigar posibles daños o consecuencias imprevistas de las tecnologías de ciencia de datos en contextos del mundo real.

Para los estudiantes, estos proyectos de investigación pueden ofrecer oportunidades tanto de aprendizaje como de colaboración, que les permitan comprender mejor el tema y ampliar su conocimiento y contacto con personas o equipos relevantes que trabajan en áreas de interés. Entonces, ¿cómo son los proyectos de investigación y cómo pueden generar impacto?

Veamos un ejemplo: el estudio [MIT Gender Shades](http://gendershades.org/overview.html) de Joy Buolamwini (de MIT Media Labs) con un [artículo de investigación emblemático](http://proceedings.mlr.press/v81/buolamwini18a/buolamwini18a.pdf) en coautoría con Timnit Gebru (quien entonces trabajaba en Microsoft Research) que se centró en 

 * **Qué:** El objetivo del proyecto de investigación era _evaluar los sesgos presentes en los algoritmos y conjuntos de datos de análisis facial automatizado_ según el género y el tipo de piel. 
 * **Por qué:** El análisis facial se utiliza en ámbitos como la aplicación de la ley, la seguridad aeroportuaria, los sistemas de contratación y otros: contextos en los que las clasificaciones inexactas (por ejemplo, debido a sesgos) pueden causar posibles daños económicos y sociales a las personas o grupos afectados. Comprender (y eliminar o mitigar) los sesgos es fundamental para garantizar la equidad en su uso.
 * **Cómo:** Los investigadores reconocieron que los conjuntos de referencia existentes incluían predominantemente sujetos de piel más clara y seleccionaron un nuevo conjunto de datos de (más de 1000 imágenes) que estaba _más equilibrado_ en cuanto al género y el tipo de piel. El conjunto de datos se utilizó para evaluar la precisión de tres productos de clasificación de género (de Microsoft, IBM y Face++). 

Los resultados mostraron que, aunque la precisión general de la clasificación era buena, había una diferencia notable en las tasas de error entre distintos subgrupos: la **asignación errónea de género** era más frecuente en mujeres y personas con tonos de piel más oscuros, lo que indicaba la presencia de sesgos.

**Resultados clave:** Se generó conciencia de que la ciencia de datos necesita conjuntos de datos más _representativos_ (con subgrupos equilibrados) y equipos más _inclusivos_ (y de orígenes diversos) para reconocer y eliminar o mitigar esos sesgos antes en las soluciones de IA. Los esfuerzos de investigación como este también son fundamentales para que muchas organizaciones definan principios y prácticas de _IA responsable_ que mejoren la equidad en sus productos y procesos de IA.


**¿Quieres conocer los esfuerzos de investigación pertinentes de Microsoft?** 

* Consulta [los proyectos de investigación de Microsoft](https://www.microsoft.com/research/research-area/artificial-intelligence/?facet%5Btax%5D%5Bmsr-research-area%5D%5B%5D=13556&facet%5Btax%5D%5Bmsr-content-type%5D%5B%5D=msr-project) sobre inteligencia artificial.
* Explora proyectos estudiantiles de [Microsoft Research Data Science Summer School](https://www.microsoft.com/en-us/research/academic-program/data-science-summer-school/).
* Consulta el proyecto [Fairlearn](https://fairlearn.org/) y las iniciativas de [IA responsable](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1%3aprimaryr6) .



## Ciencia de datos + humanidades

| ![ Apunte visual de [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/es/20-DataScience-Humanities.1d1a155f4d12a667.webp) |
| :---------------------------------------------------------------------------------------------------------------: |
|              Ciencia de datos y humanidades digitales - _Apunte visual de [@nitya](https://twitter.com/nitya)_              |


Las humanidades digitales [se han definido](https://digitalhumanities.stanford.edu/about-dh-stanford) como «un conjunto de prácticas y enfoques que combinan métodos computacionales con la investigación humanística». [Proyectos de Stanford](https://digitalhumanities.stanford.edu/projects) como _"reinventar la historia"_ y _"el pensamiento poético"_ ilustran el vínculo entre [las humanidades digitales y la ciencia de datos](https://digitalhumanities.stanford.edu/digital-humanities-and-data-science) y destacan técnicas como el análisis de redes, la visualización de información y el análisis espacial y textual, que pueden ayudarnos a revisar conjuntos de datos históricos y literarios para obtener nuevos conocimientos y perspectivas.

*¿Quieres explorar y ampliar un proyecto en este ámbito?*

Consulta [«Emily Dickinson y la métrica del estado de ánimo»](https://gist.github.com/jlooper/ce4d102efd057137bc000db796bfd671), un recorrido histórico de [Jen Looper](https://twitter.com/jenlooper). Explora cómo el análisis de texto puede ayudarnos a plantear nuevas preguntas sobre poesía conocida, como si las puntuaciones de sentimiento varían entre poemas asociados con distintas estaciones. Una puntuación de sentimiento describe la interpretación del texto por parte de un modelo: no determina el estado mental del autor ni demuestra que una estación haya causado un cambio de tono.

Usa el recorrido para analizar estas etapas del ciclo de vida, en lugar de considerar la configuración antigua del servicio como instrucciones actuales de implementación:

 * [`Data Acquisition`](https://gist.github.com/jlooper/ce4d102efd057137bc000db796bfd671#acquiring-the-dataset) - para recopilar un conjunto de datos pertinente para el análisis. Entre las opciones está usar una API ( por ejemplo, [Poetry DB API](https://poetrydb.org/index.html)) o extraer datos de páginas web  (por ejemplo, [Project Gutenberg](https://www.gutenberg.org/files/12242/12242-h/12242-h.htm)) con herramientas como [Scrapy](https://scrapy.org/).
 * [`Data Cleaning`](https://gist.github.com/jlooper/ce4d102efd057137bc000db796bfd671#clean-the-data) - explica cómo dar formato, depurar y simplificar texto con herramientas básicas como Visual Studio Code y Microsoft Excel.
 * [`Data Analysis`](https://gist.github.com/jlooper/ce4d102efd057137bc000db796bfd671#working-with-the-data-in-a-notebook) - explica cómo podemos importar ahora el conjunto de datos en «Notebooks» para analizarlo con paquetes de Python (como pandas, numpy y matplotlib) y organizar y visualizar los datos.
 * [`Sentiment Analysis`](https://gist.github.com/jlooper/ce4d102efd057137bc000db796bfd671#sentiment-analysis-using-cognitive-services) - ilustra una integración histórica de análisis de texto. Compara sus resultados con las lecturas humanas de los poemas y considera cómo el lenguaje figurado, el contexto histórico y el sesgo de selección afectan a la interpretación.

El análisis de sentimiento y la minería de opiniones de Azure Language tienen previsto [retirarse el 31 de marzo de 2029](https://learn.microsoft.com/azure/ai-services/language-service/sentiment-opinion-mining/overview). Las instrucciones del servicio dirigen los proyectos nuevos a Microsoft Foundry. Para una introducción opcional a ese tema aparte, consulta [IA generativa para principiantes](https://github.com/microsoft/generative-ai-for-beginners); las lecciones sobre la nube de este curso siguen usando Azure Machine Learning clásico.

Usa las técnicas locales de análisis y visualización de las lecciones anteriores para comparar patrones de texto, documentar la incertidumbre y proponer otra pregunta. No se requiere implementar nada en la nube para este análisis.

> Puedes usar algunas de las herramientas del [conjunto de herramientas de humanidades digitales](https://github.com/Digital-Humanities-Toolkit) para explorar estas líneas de investigación


## Ciencia de datos + sostenibilidad

Para esta actividad, aplica lo aprendido sobre el ciclo de vida y la visualización para evaluar
un ejemplo geoespacial público. Registrarás una consulta acotada, interpretarás una
visualización y explicarás sus limitaciones. Basta con un navegador; la tarea
también ofrece una evaluación alternativa sin conexión si no se puede usar el servicio público.

| ![ Apunte visual de [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/es/20-DataScience-Sustainability.d4097bc684431da6.webp) |
| :---------------------------------------------------------------------------------------------------------------: |
|              Ciencia de datos y sostenibilidad - _Apunte visual de [@nitya](https://twitter.com/nitya)_              |

La [Agenda 2030 para el Desarrollo Sostenible](https://sdgs.un.org/2030agenda) - adoptada por todos los miembros de las Naciones Unidas en 2015 - identifica 17 objetivos, incluidos los centrados en **proteger el planeta** de la degradación y del impacto del cambio climático. La iniciativa de [sostenibilidad de Microsoft](https://www.microsoft.com/en-us/sustainability) contribuye a estos objetivos explorando formas en que las soluciones tecnológicas pueden apoyar y construir futuros más sostenibles, con un [enfoque en 4 objetivos](https://dev.to/azure/a-visual-guide-to-sustainable-software-engineering-53hh) - ser carbono negativo, generar un balance hídrico positivo, producir cero residuos y ser biodiversos para 2030.

Abordar estos desafíos requiere tomar decisiones cuidadosas sobre la escala y la evidencia.
Empieza por el catálogo público de [Planetary Computer](https://planetarycomputer.microsoft.com/catalog)
y [Explorer](https://planetarycomputer.microsoft.com/explore), no por un entorno de computación de pago. El
API de STAC [permite buscar metadatos por ubicación y fecha. STAC significa SpatioTemporal Asset](https://planetarycomputer.microsoft.com/docs/reference/stac/)
Catalog: una forma estándar de describir dónde y cuándo existen observaciones geoespaciales.
Para un ejemplo acotado, examina

Landsat Collection 2 Level-2
[elige una zona pequeña alrededor de Seattle y un intervalo de fechas de julio de 2023, y genera una representación de una](https://planetarycomputer.microsoft.com/catalog/landsat-c2-l2),
escena. Registra el identificador del elemento de la colección
, el área, las fechas, las bandas y las opciones de representación./La cobertura de nubes, la resolución del sensor, la estación y la escala de colores elegida pueden afectar a
lo que puedes inferir. Una sola imagen no demuestra una tendencia climática.
La

tarea [incluye una consulta pública de metadatos para un solo elemento y una alternativa ilustrativa local. Ninguna requiere una suscripción de Azure ni una cuenta de Hub. Lee la licencia y la atribución del proveedor de cada colección antes de copiar recursos; el acceso público no significa que todos los conjuntos de datos tengan las mismas condiciones de reutilización.](assignment.md) Las descargas de grandes rásteres, su procesamiento y la transferencia de datos también pueden tener costos.
El 11 de diciembre de 2026, la API pública del catálogo devolvió los metadatos del ejemplo acotado, y se recuperó e inspeccionó visualmente su
archivo PNG.
Eso confirma la ruta de vista previa de una escena a través de la API pública, no todas las colecciones ni la interfaz interactiva de Explorer. Las páginas de Catalog Explorer devolvieron el armazón de su aplicación JavaScript; eso por sí solo no
valida la interacción en el navegador. El

Planetary Computer Hub se retiró el 6 de junio de 2024
; el aviso de retirada distingue ese servicio de computación alojado de los datos y las API públicos. Las instrucciones históricas de Hub no son requisitos previos para esta lección. `rendered_preview` El catálogo Explorer devolvió el armazón de su aplicación JavaScript; eso por sí solo no
El 11 de diciembre de 2026, la API pública del catálogo devolvió los metadatos del ejemplo acotado, y se recuperó e inspeccionó visualmente su/Eso confirma la ruta de vista previa de una escena a través de la API pública, no todas las colecciones ni
las páginas de Catalog/la interfaz interactiva de Explorer.
valida la interacción en el navegador. El **no** Planetary Computer Hub se retiró el 6 de junio de 2024
[Planetary Computer Hub se retiró el 6 de junio de 2024](https://github.com/microsoft/PlanetaryComputer/discussions/347);
; el aviso de retirada distingue ese servicio de computación alojado de los datos y las API públicos.
Las instrucciones históricas de Hub no son requisitos previos para esta lección.
  
Piensa en cómo puedes usar la visualización de datos para revelar o destacar información pertinente sobre temas como el cambio climático y la deforestación. O piensa en cómo se puede usar la información para crear nuevas experiencias de usuario que motiven cambios de comportamiento y permitan llevar una vida más sostenible. 

## Ciencia de datos + estudiantes

Hemos hablado de aplicaciones en el mundo real en la industria y la investigación, y hemos explorado ejemplos de aplicaciones de la ciencia de datos en las humanidades digitales y la sostenibilidad. Entonces, ¿cómo puedes desarrollar tus habilidades y compartir tus conocimientos como principiante en ciencia de datos?

Aquí tienes algunos ejemplos de proyectos estudiantiles de ciencia de datos que pueden servirte de inspiración.

 * [MSR Data Science Summer School](https://www.microsoft.com/en-us/research/academic-program/data-science-summer-school/#!projects) con GitHub [proyectos](https://github.com/msr-ds3) que exploran temas como:
    - [Sesgo racial en el uso de la fuerza por parte de la policía](https://www.microsoft.com/en-us/research/video/data-science-summer-school-2019-replicating-an-empirical-analysis-of-racial-differences-in-police-use-of-force/) | [Github](https://github.com/msr-ds3/stop-question-frisk)
    - [Fiabilidad del sistema de metro de NYC](https://www.microsoft.com/en-us/research/video/data-science-summer-school-2018-exploring-the-reliability-of-the-nyc-subway-system/) | [Github](https://github.com/msr-ds3/nyctransit)
 * [Digitalización de la cultura material: exploración de las distribuciones socioeconómicas en Sirkap](https://claremont.maps.arcgis.com/apps/Cascade/index.html?appid=bdf2aef0f45a4674ba41cd373fa23afc)- de [Ornella Altunyan](https://twitter.com/ornelladotcom) y su equipo de Claremont, usando [ArcGIS StoryMaps](https://storymaps.arcgis.com/).

## 🚀 Reto

Busca artículos que recomienden proyectos de ciencia de datos aptos para principiantes, como [estas 50 áreas temáticas](https://www.upgrad.com/blog/data-science-project-ideas-topics-beginners/) o [estas 21 ideas de proyectos](https://www.intellspot.com/data-science-project-ideas) o [estos 16 proyectos con código fuente](https://data-flair.training/blogs/data-science-project-ideas/) que puedes analizar y remezclar. Y no olvides escribir en un blog sobre tu proceso de aprendizaje y compartir tus ideas con todos nosotros.

## Cuestionario posterior a la clase

## [Cuestionario posterior a la clase](https://ff-quizzes.netlify.app/en/ds/quiz/39)

## Repaso y autoestudio

¿Quieres explorar más casos de uso? Aquí tienes algunos artículos pertinentes:

 * [17 aplicaciones y ejemplos de ciencia de datos](https://builtin.com/data-science/data-science-applications-examples) - julio de 2021
 * [11 impresionantes aplicaciones de ciencia de datos en el mundo real](https://myblindbird.com/data-science-applications-real-world/) - mayo de 2021
 * [La ciencia de datos en el mundo real](https://towardsdatascience.com/data-science-in-the-real-world/home) - Colección de artículos
 * [12 aplicaciones de ciencia de datos en el mundo real con ejemplos](https://www.scaler.com/blog/data-science-applications/) - mayo de 2024
 * Ciencia de datos en: [Educación](https://data-flair.training/blogs/data-science-in-education/), [Agricultura](https://data-flair.training/blogs/data-science-in-agriculture/), [Finanzas](https://data-flair.training/blogs/data-science-in-finance/), [Películas](https://data-flair.training/blogs/data-science-at-movies/), [Atención médica](https://onlinedegrees.sandiego.edu/data-science-health-care/) y más.

## Tarea

[Explora un conjunto de datos de Planetary Computer](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->