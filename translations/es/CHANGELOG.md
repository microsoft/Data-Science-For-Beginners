# Registro de cambios

Este registro documenta los cambios dirigidos al alumnado del currículo de inglés y
las comprobaciones que se usan para mantenerlo. Si vuelves al curso, empieza por
la entrada más reciente.

Para seguir una ruta por las lecciones, consulta la [guía de estudio](study_guide.md).
Para ver comandos reproducibles y los límites de cada comprobación, consulta
[VALIDATION.md](VALIDATION.md). Una entrada aún no publicada no significa que los
cambios ya se hayan fusionado o implementado.

## Próximamente

Las preguntas sobre el curso y la configuración ahora se hacen en el
[canal dedicado de Discord](https://aka.ms/foundry/discord).
Los errores reproducibles y las solicitudes de funciones siguen en GitHub Issues, y los informes de seguridad
siguen siendo privados, tal como se describe en `SECURITY.md`.

Estas correcciones posteriores de Studio y las notas de validación no se incluyeron en
la actualización fusionada que se describe a continuación.

### Seguimiento de Studio

- **Diseño del PDF**: Se añadieron márgenes laterales y se mantuvieron los encabezados junto con el contenido que les sigue
  para mejorar la legibilidad del curso exportado.
- **Instrucciones para iniciar sesión en Studio**: Se añadieron instrucciones y comprobaciones para iniciar sesión en Studio
  desde el navegador completo, que confirman que Studio usa la cuenta aprobada en vez de asumir que comparte la identidad
  de CLI.
- **Validación de la evidencia de servicio**: Una corrección posterior en vivo confirmó solicitudes válidas
  y malformadas a través del SDK y de HTTPS autenticado, y verificó una limpieza limitada al ámbito. La evidencia de la interfaz de Studio sigue separada de estas
  comprobaciones del servicio en vivo y de las regresiones de manejo de errores sin conexión.
  y las regresiones de manejo de errores sin conexión.
- **Carga de datos en Studio**: Se corrigieron las instrucciones exclusivas para CSV del asistente actual de
  Tabla (mltable) . Sube únicamente la carpeta de entrenamiento preparada que contiene
  el CSV y sus `MLTable` instrucciones de lectura; mantén los datos de reserva en local.
- **Esquema del objetivo de clasificación**: Ahora, el asistente de preparación convierte explícitamente
  a `DEATH_EVENT` entero en las instrucciones de MLTable. Studio
  rechazaba las etiquetas decimales inferidas aunque sus valores fueran 0 y 1.
  La corrección conserva los bytes del CSV y la partición reservada; los recursos existentes
  necesitan una nueva versión en lugar de sobrescribir los archivos subyacentes. Studio confirmó
  el objetivo Integer corregido. El tutorial también vuelve a seleccionar los recursos actualizados
  y vuelve a comprobar los pliegues de validación después de cambiar la selección de datos.
- **Límites de trabajos en Studio**: Se documentaron el tiempo de espera mínimo de prueba de 15 minutos de la interfaz
  y su control de apilamiento independiente. Las pruebas de cinco minutos del SDK y
  la desactivación explícita de ambos métodos de conjunto corresponden a otro perfil;
  ni los tiempos de espera de búsqueda ni un clúster con mínimo cero garantizan un límite de gasto.
- **Inspección de resultados en Studio**: Se sustituyó la evidencia limitada a la navegación por un
  experimento completado y enviado desde el navegador, interpretación de la matriz de confusión,
  inspección del entorno de ejecución de MLflow y registro del modelo. Las instrucciones de implementación avanzada
  ahora distinguen la compatibilidad de puntuación personalizada de Entra/de la disponibilidad
  de una versión exacta de entorno seleccionada; una versión que no aparezca en la lista requiere la
  alternativa explícita del SDK, no un entorno de ejecución más reciente que no se haya revisado.
- **Evidencia del servicio de Studio**: Se verificó el modelo entrenado en Studio mediante el SDK
  y HTTPS autenticado con solicitudes válidas y malformadas. El panel
  Test del navegador mostró un error de red; el tutorial documenta esta ruta de interfaz
  sin resolver, sin afirmar que las comprobaciones del servicio demuestren inferencia en el navegador
  ni sugerir una autenticación más débil.

## 2026-12-11

La actualización en inglés se fusionó en
[#877](https://github.com/microsoft/Data-Science-For-Beginners/pull/877).
Conserva la estructura existente de 20 lecciones y la ruta clásica de Azure Machine Learning,
a la vez que actualiza los ejemplos, las explicaciones y la validación.

Las traducciones y las secciones de traducción generadas quedan fuera de esta actualización.
Los ejercicios existentes para el alumnado siguen siendo ejercicios: no se rellenan los TODO intencionales
solo para hacer que pasen las comprobaciones automatizadas.

### Añadido

- **Una guía de estudio para principiantes**: Una ruta de diez semanas, puntos de control por lección, ejemplos progresivos de
  Python, explicaciones de prácticas y cursos opcionales de seguimiento de Microsoft para
  principiantes.
- **Cobertura de validación explícita**: Los inventarios distinguen las referencias ejecutables,
  las configuraciones de ejercicios, los esqueletos vacíos y las rutas independientes de/R cloud.
  La ejecución de notebooks usa núcleos nuevos y escribe los resultados fuera del
  directorio de trabajo.
- **Comprobaciones de regresión**: Las pruebas cubren scripts introductorios, datos de SQL locales,
  estadística, preparación con pandas, cálculos en R, gráficos, cuestionarios, rutas del navegador,
  comportamiento de grafos, entrega de PDF y contratos del SDK de Azure sin conexión.
- **Controles de calidad de Markdown y flujos de trabajo**: Las comprobaciones exclusivas para inglés abarcan la estructura de los documentos
  y las referencias locales. Las comprobaciones de PR también verifican los contratos de los flujos de trabajo,
  la sintaxis de los flujos de trabajo y la limpieza del navegador en caso de error.
- **Comprobaciones con un motor de hojas de cálculo real**: Se recalculan copias de libros desechables
  y se representan sus gráficos en un perfil de CI de Linux; los casos con entradas modificadas
  detectan resultados obsoletos de fórmulas y series de gráficos.
- **Validación de NoSQL opcional**: Un perfil independiente del SDK de Cosmos y un ejecutor comprueban
  las importaciones, consultas y casos de rechazo de la lección. Las PR solo ejecutan las comprobaciones
  de aislamiento de datos de prueba/sin conexión; las pruebas en vivo requieren un destino dedicado autorizado
  y la asignación explícita de responsabilidades de limpieza.
- **Perfiles reproducibles**: Las comprobaciones de Linux y Windows abarcan Python 3.12, 3.13
  y la versión de referencia exacta 3.13.5 usada en la enseñanza, junto con una comprobación independiente de compatibilidad con
  pandas 3. La versión de referencia exacta anterior no es una recomendación de
  evitar las actualizaciones de seguridad actuales.

### Modificado

- **Lecciones de Azure ML clásico**: Se sustituyó el flujo de trabajo obsoleto del SDK v1 por
  clientes del SDK v2, entradas de datos con versiones, trabajos de AutoML con límites y contratos de puntos de conexión autenticados. Se mantuvieron explícitos
  los permisos de la nube, las cuotas, los límites del entorno de ejecución y
  la limpieza.
- **Orientación de aprendizaje**: Se actualizaron las instrucciones de configuración, solución de problemas y enseñanza,
  incluida la ausencia de un Dev Container registrado en el repositorio,
  el comportamiento actual del desarrollo de cuestionarios y los requisitos de red de Docsify.
- **Contexto de herramientas y servicios**: Se distinguieron los recursos históricos y
  los servicios retirados de las rutas de aprendizaje compatibles. El material relacionado con la IA generativa
  es una continuación opcional, no un sustituto del ML clásico.
- **Orientación para mantenedores**: Se actualizó `AGENTS.md` para describir los
  entornos reales, los límites de contenido exclusivo en inglés, los inventarios de fuentes y las responsabilidades de validación.
  y las responsabilidades de validación.

### Corregido

- **Análisis y preparación**: Se corrigieron las explicaciones estadísticas, los ejemplos de SQL,
  la agregación de pandas,/el comportamiento de imputación, el manejo del calendario y las
  rutas que dependían del directorio inicial del terminal. Ahora se explica correctamente que la imputación por la media usa las medias por columna y cómo se manejan las columnas completamente vacías.
  Ahora se explica correctamente que la imputación por la media usa las medias por columna y cómo se manejan las columnas completamente vacías.
- **Interpretación de los datos**: Se distinguieron los recuentos de especies de la densidad de población,
  la categoría de casi amenazada de las categorías de amenazada, la asociación de
  la causalidad y el sentimiento del texto de la evidencia sobre el estado mental de una persona.
- **Visualización y cuestionarios**: Se corrigieron las conexiones del grafo de referencia,
  la interpretación de gráficos y las claves de respuesta en inglés ambiguas o incorrectas,
  conservando los identificadores de los cuestionarios y el estado inicial intencional.
- **Entrega**: Se sustituyó la configuración obsoleta de enrutamiento de Static Web Apps,
  se volvió a generar el resultado del cuestionario registrado y se reforzaron las comprobaciones de enlaces del/PDF.
- **Inventario de fuentes**: Se excluyeron los directorios `artifacts` generados para que los resultados de validación local no se confundan con el código fuente del currículo.
  generados para que los resultados de validación local no se confundan con el código fuente del currículo.
- **Contratos de servicio**: Se añadió un adaptador de puntuación que tiene en cuenta la firma del modelo,
  respuestas estructuradas para solicitudes no válidas, metadatos verificados de artefactos de modelo
  y tiempos de espera limitados para operaciones de Azure. La evidencia en vivo sigue separada de
  las regresiones de manejo de errores sin conexión.

### Consolidación y base de seguridad

- **Requisito previo de seguridad**: Este trabajo incluye la actualización de seguridad anterior
  en [#876](https://github.com/microsoft/Data-Science-For-Beginners/pull/876),
  incluido el `css-what` override. Esa actualización es un requisito previo, no una nueva corrección de
  seguridad introducida por este registro de cambios.
- **Seguridad de dependencias de Markdown**: Se limitó la dependencia matemática del validador a
  KaTeX 0.18.2 con parches y se añadieron comprobaciones de regresión para la configuración de confianza heredada,
  sin cambiar el perfil de compatibilidad existente del frontend.
- **Una PR de actualización**: Se incorporaron mejoras complementarias seleccionadas de
  [#878](https://github.com/microsoft/Data-Science-For-Beginners/pull/878)
  en #877. El duplicado se cerró conservando su rama y
  su historial.
- **Se conservaron las correcciones de los colaboradores**: La intención útil de
  [#840](https://github.com/microsoft/Data-Science-For-Beginners/pull/840)
  de @kmsudhir y
  [#842](https://github.com/microsoft/Data-Science-For-Beginners/pull/842) /
  [#843](https://github.com/microsoft/Data-Science-For-Beginners/pull/843)
  de @aman7052 queda cubierta por la actualización consolidada, incluida la explicación de la media por columna. Estas PR se cerraron como obsoletas tras
  la revisión y confirmación, y se conservaron sus ramas.
  la revisión y confirmación, y se conservaron sus ramas.

### Límites de la validación

- **Las comprobaciones locales y los servicios en vivo son cosas distintas**: Una compilación satisfactoria o una prueba
  del SDK sin conexión no demuestra que haya permisos de Azure, registro del modelo,
  inferencia implementada ni que la interfaz actual de Studio funcione.
- **El comportamiento de las hojas de cálculo y del navegador requiere ejecución**: La estructura de un libro
  no demuestra que se haya recalculado, y una página en blanco que se carga correctamente en el navegador no demuestra
  que las rutas e interacciones del curso funcionen.
- **La evidencia corresponde a una revisión concreta**: Registra los comandos exactos, las versiones del software,
  los resultados y las comprobaciones pendientes de la confirmación probada. Usa la evidencia actual de la
  PR en vez de tratar una ejecución correcta anterior como prueba
  de modificaciones posteriores.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->