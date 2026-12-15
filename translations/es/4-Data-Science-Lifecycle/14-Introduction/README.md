# Introducción a la ciencia de datos Lifecycle

|![ Sketchnote por [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/es/14-DataScience-Lifecycle.2c9f277e4d69fbaa.webp)|
|:---:|
| Introducción al ciclo de vida de la ciencia de datos - _Apunte visual de [@nitya](https://twitter.com/nitya)_ |

## [Cuestionario previo a la lección](https://ff-quizzes.netlify.app/en/ds/quiz/26)

## Objetivos de aprendizaje y requisitos previos

A partir de las lecciones 1–8: distingue las decisiones de captura, procesamiento y mantenimiento;
formula preguntas medibles para las partes interesadas y evalúa si un conjunto de datos permite
responderlas. La tarea utiliza el archivo CSV de taxis incluido y pandas básico de la lección 7
(o un visor de hojas de cálculo). No necesitas una cuenta en la nube.

A estas alturas, probablemente te habrás dado cuenta de que la ciencia de datos es un proceso. Este proceso puede dividirse en 5 etapas:

- Captura
- Procesamiento
- Análisis
- Comunicación
- Mantenimiento


Esta lección se centra en 3 partes del ciclo de vida: captura, procesamiento y mantenimiento.

![Diagrama del ciclo de vida de la ciencia de datos](../../../../translated_images/es/data-science-lifecycle.a1e362637503c4fb.webp)
> Foto de [Escuela de Información de Berkeley](https://ischoolonline.berkeley.edu/data-science/what-is-data-science/)

## Captura

Antes de comenzar la tarea, usa el entorno de Python del curso y abre
`notebook.ipynb` con este directorio de la lección como directorio de trabajo. No necesitas una cuenta de Azure
: la muestra de datos de taxis ya está incluida en el repositorio.

La primera etapa del ciclo de vida es muy importante, ya que las etapas siguientes dependen de ella. En la práctica, combina dos etapas en una: adquirir los datos y definir el propósito y los problemas que deben abordarse. 
Definir los objetivos del proyecto requiere comprender mejor el problema o la pregunta. Primero, debemos identificar y contactar a quienes necesitan que se resuelva su problema. Pueden ser partes interesadas de una empresa o patrocinadores del proyecto, que pueden ayudar a identificar quién o qué se beneficiará del proyecto, así como qué necesitan y por qué. Un objetivo bien definido debe ser medible y cuantificable para establecer un resultado aceptable. 

Preguntas que podría plantearse un científico de datos:

-	¿Se ha abordado este problema antes? ¿Qué se descubrió?
-	¿Todas las personas involucradas comprenden el propósito y el objetivo?
-	¿Hay ambigüedades y cómo pueden reducirse?
-	¿Cuáles son las restricciones?
-	¿Cómo podría ser el resultado final?
-	¿De cuántos recursos ((tiempo, personas, capacidad de cómputo)) se dispone?

A continuación, hay que identificar, recopilar y, por último, explorar los datos necesarios para alcanzar estos objetivos definidos. En esta etapa de adquisición, los científicos de datos también deben evaluar la cantidad y la calidad de los datos. Esto requiere explorar algunos datos para confirmar que lo adquirido permitirá alcanzar el resultado deseado.  

Preguntas que podría plantearse un científico de datos sobre los datos:

-	¿Qué datos tengo disponibles?
-	¿Quién es el propietario de estos datos?
-	¿Qué cuestiones de privacidad hay que tener en cuenta? 
-	¿Tengo suficiente información para resolver este problema?
-	¿La calidad de los datos es aceptable para este problema?
-	Si descubro información adicional a través de estos datos, ¿deberíamos considerar cambiar o redefinir los objetivos?

## Procesamiento

La etapa de procesamiento del ciclo de vida se centra en descubrir patrones en los datos y crear modelos. Algunas técnicas utilizadas en esta etapa requieren métodos estadísticos para descubrir los patrones. Por lo general, esta sería una tarea tediosa para una persona si se trata de un conjunto de datos grande, por lo que se recurre a las computadoras para hacer el trabajo pesado y acelerar el proceso. Esta etapa también es donde se cruzan la ciencia de datos y el aprendizaje automático. Como aprendiste en la primera lección, el aprendizaje automático consiste en crear modelos para comprender los datos. Los modelos representan las relaciones entre las variables de los datos y ayudan a predecir resultados.

En el plan de estudios ML for Beginners se explican las técnicas habituales de esta etapa. Sigue los enlaces para obtener más información:

- [Clasificación](https://github.com/microsoft/ML-For-Beginners/tree/main/4-Classification): Organizar los datos en categorías para utilizarlos de forma más eficiente.
- [Agrupamiento](https://github.com/microsoft/ML-For-Beginners/tree/main/5-Clustering): Agrupar los datos en conjuntos similares.
- [Regresión](https://github.com/microsoft/ML-For-Beginners/tree/main/2-Regression): Determinar las relaciones entre las variables para predecir o pronosticar valores.

## Mantenimiento

En el diagrama del ciclo de vida, quizá hayas observado que el mantenimiento se sitúa entre la captura y el procesamiento. El mantenimiento es un proceso continuo de gestión, almacenamiento y protección de los datos durante todo el proyecto, y debe tenerse en cuenta a lo largo del proyecto. 

### Almacenamiento de datos

Las decisiones sobre cómo y dónde se almacenan los datos pueden influir tanto en el costo del almacenamiento como en la velocidad de acceso a los datos. Es probable que estas decisiones no las tome un científico de datos por sí solo, pero puede que tenga que decidir cómo trabajar con los datos según la forma en que estén almacenados.

Estos son algunos aspectos de los sistemas modernos de almacenamiento de datos que pueden influir en estas decisiones: 

**En las instalaciones frente a fuera de las instalaciones, y nube pública o privada**

**En las instalaciones** significa alojar y gestionar los datos en infraestructura ubicada en las instalaciones de tu organización; **fuera de las instalaciones** significa alojarlos en otro lugar. Los proveedores de nube pública comparten la infraestructura subyacente entre sus clientes y separan sus recursos de forma lógica. Aun así, debes elegir las regiones adecuadas, los controles de acceso, la configuración de retención y las medidas de protección de datos; usar la nube no elimina esas responsabilidades. Una nube privada sirve a una sola organización y puede alojarse dentro o fuera de sus instalaciones. Explorarás estas opciones en las [lecciones sobre la nube](../../5-Data-Science-In-Cloud/README.md).

**Datos fríos frente a datos calientes**

Al entrenar tus modelos, quizá necesites más datos de entrenamiento. Si estás conforme con tu modelo, seguirán llegando datos para que el modelo cumpla su propósito. En cualquier caso, el costo de almacenar y acceder a los datos aumentará a medida que acumules más. Separar los datos que se usan con poca frecuencia, conocidos como datos fríos, de los datos a los que se accede con frecuencia, llamados datos calientes, puede ser una opción de almacenamiento más económica mediante servicios de hardware o software. Si es necesario acceder a los datos fríos, su recuperación puede tardar un poco más que la de los datos calientes.

### Gestión de datos

Al trabajar con datos, puede que descubras que algunos deben limpiarse con técnicas como las que se explican en la lección sobre [preparación de datos](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/2-Working-With-Data/08-data-preparation) para crear modelos precisos. Cuando llegan datos nuevos, habrá que aplicar algunos de los mismos métodos para mantener una calidad uniforme. Algunos proyectos utilizan una herramienta automatizada para limpiar, agregar y comprimir los datos antes de trasladarlos a su ubicación final. Azure Data Factory es un ejemplo de este tipo de herramientas.

### Protección de los datos

Uno de los principales objetivos de proteger los datos es garantizar que quienes trabajan con ellos tengan control sobre qué se recopila y en qué contexto se utiliza. Proteger los datos implica limitar el acceso a quienes lo necesitan, cumplir las leyes y normativas locales y mantener estándares éticos, como se explica en la [lección sobre ética](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/1-Introduction/02-ethics). 

Estas son algunas medidas de seguridad que un equipo puede tomar:

- Confirmar que todos los datos estén cifrados
- Informar a los clientes sobre cómo se utilizan sus datos
- Retirar el acceso a los datos a quienes hayan dejado el proyecto 
- Permitir que solo ciertos miembros del proyecto modifiquen los datos


## 🚀 Desafío

Hay muchas versiones del ciclo de vida de la ciencia de datos. Cada una puede asignar nombres distintos a las etapas y tener un número diferente de ellas, pero todas incluyen los mismos procesos mencionados en esta lección.

Explora el [ciclo de vida del proceso de ciencia de datos en equipo](https://docs.microsoft.com/en-us/azure/architecture/data-science-process/lifecycle) y el [proceso estándar intersectorial para la minería de datos](https://www.datascience-pm.com/crisp-dm-2/). Nombra 3 similitudes y diferencias entre ambos.

|Proceso de ciencia de datos en equipo (TDSP)|Proceso estándar intersectorial para la minería de datos (CRISP-DM)|
|--|--|
|![Ciclo de vida de la ciencia de datos](../../../../translated_images/es/tdsp-lifecycle2.e19029d598e2e73d.webp) | ![Imagen de Data Science Process Alliance](../../../../translated_images/es/CRISP-DM.8bad2b4c66e62aa7.webp) |
| Imagen de [Microsoft](https://learn.microsoft.com/azure/architecture/data-science-process/lifecycle) | Imagen de [Data Science Process Alliance](https://www.datascience-pm.com/crisp-dm-2/) |

## [Cuestionario posterior a la lección](https://ff-quizzes.netlify.app/en/ds/quiz/27)

## Repaso y estudio autónomo

La aplicación del ciclo de vida de la ciencia de datos implica múltiples funciones y tareas; algunas pueden centrarse en partes concretas de cada etapa. El proceso de ciencia de datos en equipo ofrece algunos recursos que explican los tipos de funciones y tareas que una persona puede desempeñar en un proyecto.

* [Funciones y tareas del proceso de ciencia de datos en equipo](https://docs.microsoft.com/en-us/azure/architecture/data-science-process/roles-tasks)
* [Ejecutar tareas de ciencia de datos: exploración, modelado e implementación](https://docs.microsoft.com/en-us/azure/architecture/data-science-process/execute-data-science-tasks)

## Tarea

[Evaluación de un conjunto de datos](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->