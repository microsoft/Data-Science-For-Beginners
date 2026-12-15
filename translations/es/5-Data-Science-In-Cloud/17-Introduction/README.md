# Introducción a la ciencia de datos en the Cloud

|![ Sketchnote por [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/es/17-DataScience-Cloud.0df76ac874805c14.webp)|
|:---:|
| Ciencia de datos en la nube: introducción - _Dibujado por [@nitya](https://twitter.com/nitya)_ |


En esta lección aprenderás los principios fundamentales de la nube y descubrirás por qué puede resultarte interesante usar servicios en la nube para ejecutar tus proyectos de ciencia de datos. También veremos algunos ejemplos de proyectos de ciencia de datos ejecutados en la nube. 


## [Cuestionario previo a la lección](https://ff-quizzes.netlify.app/en/ds/quiz/32)


## ¿Qué es la nube?

La nube, o computación en la nube, consiste en ofrecer por Internet una amplia gama de servicios informáticos alojados en una infraestructura, con un modelo de pago por uso. Estos servicios incluyen soluciones de almacenamiento, bases de datos, redes, software, análisis y servicios inteligentes. 

Por lo general, distinguimos entre nubes públicas, privadas e híbridas de la siguiente manera: 

* Nube pública: una nube pública es propiedad de un proveedor externo de servicios en la nube, que la administra y ofrece sus recursos informáticos al público a través de Internet. 
* Nube privada: se refiere a los recursos de computación en la nube que utiliza exclusivamente una empresa u organización, con servicios e infraestructura mantenidos en una red privada. 
* Nube híbrida: conecta la infraestructura de una nube privada o local con servicios de nube pública, lo que permite a las organizaciones elegir dónde ubicar las distintas cargas de trabajo y los datos.

La mayoría de los servicios de computación en la nube pertenecen a tres categorías: infraestructura como servicio (IaaS), plataforma como servicio (PaaS) y software como servicio (SaaS).

* Infraestructura como servicio (IaaS): los usuarios alquilan una infraestructura informática, como servidores y máquinas virtuales (VM), almacenamiento, redes y sistemas operativos 
* Plataforma como servicio (PaaS): los usuarios alquilan un entorno para desarrollar, probar, implementar y administrar aplicaciones de software. No tienen que preocuparse por configurar ni administrar la infraestructura subyacente de servidores, almacenamiento, redes y bases de datos necesaria para el desarrollo. 
* Software como servicio (SaaS): los usuarios acceden a aplicaciones de software por Internet, a pedido y, normalmente, mediante una suscripción. No tienen que preocuparse por alojar ni administrar la aplicación de software, la infraestructura subyacente ni el mantenimiento, como las actualizaciones del software y la aplicación de parches de seguridad. 

Algunos de los mayores proveedores de nube son Amazon Web Services, Google Cloud Platform y Microsoft Azure.

La responsabilidad es compartida: aunque un proveedor administre los servidores y las actualizaciones
del software, sigues necesitando permisos de datos, controles de acceso,
decisiones adecuadas de configuración y retención. El pago por uso no limita el gasto.
El almacenamiento y un punto de conexión de inferencia aprovisionado pueden seguir generando cargos aunque no se esté ejecutando ningún
trabajo de entrenamiento.

## ¿Por qué elegir la nube para la ciencia de datos? 

Los desarrolladores y profesionales de TI eligen trabajar con la nube por muchos motivos, entre ellos los siguientes:

* Innovación: puedes potenciar tus aplicaciones integrando directamente en ellas servicios innovadores creados por proveedores de nube.
* Flexibilidad: solo pagas por los servicios que necesitas y puedes elegir entre una amplia variedad de ellos. Por lo general, pagas según el uso y adaptas los servicios a medida que cambian tus necesidades. 
* Presupuesto: no tienes que realizar inversiones iniciales para comprar hardware y software ni para instalar y operar centros de datos locales; simplemente pagas por lo que usas. 
* Escalabilidad: tus recursos pueden escalarse según las necesidades de tu proyecto. Esto significa que tus aplicaciones pueden usar más o menos potencia informática, almacenamiento y ancho de banda, adaptándose en cualquier momento a factores externos. 
* Productividad: puedes centrarte en tu negocio en lugar de dedicar tiempo a tareas que otra persona puede realizar, como administrar centros de datos. 
* Confiabilidad: la computación en la nube ofrece varias formas de realizar copias de seguridad continuas de tus datos y permite configurar planes de recuperación ante desastres para mantener tu negocio y tus servicios en funcionamiento, incluso en tiempos de crisis.
* Seguridad: puedes beneficiarte de políticas, tecnologías y controles que refuerzan la seguridad de tu proyecto. 

 Estos son algunos de los motivos más comunes por los que la gente elige usar servicios en la nube. Ahora que entendemos mejor qué es la nube y cuáles son sus principales ventajas, veamos con más detalle el trabajo de los científicos de datos y los desarrolladores que trabajan con datos, y cómo la nube puede ayudarles a afrontar varios de los desafíos que podrían encontrar: 

* Almacenar grandes cantidades de datos: en lugar de comprar, administrar y proteger grandes servidores, puedes almacenar tus datos directamente en la nube con soluciones como Azure Cosmos DB, Azure SQL Database y Azure Data Lake Storage.
* Realizar la integración de datos: la integración de datos es una parte esencial de la ciencia de datos que permite pasar de la recopilación de datos a la acción. Con los servicios de integración de datos que ofrece la nube, puedes recopilar, transformar e integrar datos de diversas fuentes en un único almacén de datos con Data Factory. 
* Procesar datos: procesar grandes cantidades de datos requiere mucha potencia informática, y no todo el mundo tiene acceso a máquinas suficientemente potentes. Por eso, muchas personas optan por aprovechar directamente la enorme potencia informática de la nube para ejecutar e implementar sus soluciones. 
* Usar servicios de análisis de datos: servicios en la nube como Azure Synapse Analytics, Azure Stream Analytics y Azure Databricks te ayudan a convertir tus datos en información útil para la toma de decisiones. 
* Usar servicios de aprendizaje automático e inteligencia de datos: en lugar de empezar desde cero, puedes utilizar los algoritmos de aprendizaje automático que ofrece el proveedor de nube, con servicios como AzureML. También puedes usar servicios cognitivos como voz a texto, texto a voz, visión artificial y mucho más.

## Objetivos de aprendizaje y requisitos previos

A partir del ciclo de vida de los datos, explicar cuándo es útil la computación remota y el/almacenamiento,
comparar las responsabilidades y los costos de los servicios en la nube, e identificar cuándo basta con el análisis local. Esta es una lección de lectura e
investigación/: no se necesitan cuentas, implementaciones
ni recursos de pago. Las dos lecciones siguientes se centran en Azure Machine
Learning para el aprendizaje automático clásico con datos tabulares.

## Ejemplos de ciencia de datos en la nube 

Para hacerlo más concreto, veamos un par de situaciones. 
 
### Análisis de sentimientos en tiempo real en redes sociales

Esta es una ilustración histórica de una arquitectura, no un ejercicio que se pueda ejecutar. A fecha de la revisión de este curso, el
curso se revisó el (11 de diciembre de 2026), los datos en directo de X/Twitter requieren acceso a la API verificado por separado, además de decisiones sobre las condiciones de uso, la privacidad, el consentimiento y los precios. Los recursos de streaming de Azure también pueden generar costos. No los aprovisiones para la tarea de investigación de esta lección; usa una muestra estática con la licencia adecuada para analizar el diseño.
condiciones de uso, privacidad/y decisiones sobre el consentimiento y los precios. Los recursos de streaming de Azure
también pueden generar costos. No los aprovisiones para la tarea de investigación
de esta lección; usa una muestra estática con la licencia adecuada para analizar el diseño.

Empezaremos con una situación que suelen estudiar quienes se inician en el aprendizaje automático: el análisis de sentimientos en tiempo real en redes sociales. 

Imagina que administras un sitio web de noticias y quieres aprovechar los datos en directo para entender qué contenido podría interesarles a tus lectores. Para averiguarlo, puedes crear un programa que analice en tiempo real los sentimientos expresados en publicaciones de Twitter sobre temas relevantes para tus lectores. 

Los indicadores clave que observarás son el volumen de tuits sobre temas específicos (etiquetas) y el sentimiento, que se determina mediante herramientas de análisis que evalúan los sentimientos relacionados con los temas especificados. 

Estos son los pasos necesarios para crear este proyecto: 

* Crea un centro de eventos para la entrada de datos en streaming, que recopilará datos de Twitter 
* Configura e inicia una aplicación cliente de Twitter, que llamará a las API de streaming de Twitter 
* Crea un trabajo de Stream Analytics 
* Especifica la entrada y la consulta del trabajo 
* Crea un receptor de salida y especifica la salida del trabajo 
* Inicia el trabajo 

Para ver el proceso completo, consulta la [documentación](https://docs.microsoft.com/azure/stream-analytics/stream-analytics-twitter-sentiment-analysis-trends?WT.mc_id=academic-77958-bethanycheum&ocid=AID30411099).

### Análisis de artículos científicos

Veamos otro ejemplo de un proyecto creado por [Dmitry Soshnikov](http://soshnikov.com), uno de los autores de este plan de estudios. 

Dmitry creó una herramienta que analiza artículos sobre la COVID. Al revisar este proyecto, verás cómo puedes crear una herramienta que extraiga conocimiento de artículos científicos, obtenga información útil y ayude a los investigadores a explorar grandes colecciones de artículos de manera eficiente.

Veamos los distintos pasos que se siguieron: 

* Extracción y preprocesamiento de información con [Text Analytics for Health](https://docs.microsoft.com/azure/cognitive-services/text-analytics/how-tos/text-analytics-for-health?WT.mc_id=academic-77958-bethanycheum&ocid=AID3041109)
* Uso de [Azure ML](https://azure.microsoft.com/services/machine-learning?WT.mc_id=academic-77958-bethanycheum&ocid=AID3041109) para paralelizar el procesamiento
* Almacenamiento y consulta de información con [Cosmos DB](https://azure.microsoft.com/services/cosmos-db?WT.mc_id=academic-77958-bethanycheum&ocid=AID3041109)
* Crea un panel interactivo para explorar y visualizar datos con Power BI

Para ver el proceso completo, visita el [blog de Dmitry](https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/). 
 
Como puedes ver, podemos aprovechar los servicios en la nube de muchas maneras para realizar tareas de ciencia de datos. 

## Nota al pie

Fuentes:

* https://azure.microsoft.com/overview/what-is-cloud-computing?ocid=AID3041109  
* https://docs.microsoft.com/azure/stream-analytics/stream-analytics-twitter-sentiment-analysis-trends?ocid=AID3041109  
* https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/  

## Cuestionario posterior a la lección

## [Cuestionario posterior a la lección](https://ff-quizzes.netlify.app/en/ds/quiz/33)

## Tarea

[Estudio de mercado](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->