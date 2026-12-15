# Ciencia de datos en la nube: Azure Machine Learning SDK v2

## Introducción

En la lección 18 usaste Azure Machine Learning Studio para describir un
experimento de entrenamiento. Aquí describes la misma tarea clásica de clasificación tabular en
Python. La plataforma sigue siendo **Azure Machine Learning**, y no un servicio de IA
diferente.

Empieza localmente: puedes validar los datos y construir objetos del SDK sin iniciar
sesión ni gastar dinero. El entrenamiento y la implementación opcional son pasos separados y expresamente
autorizados. **Las comprobaciones sin conexión no demuestran que un trabajo o punto de conexión en la nube
funcione.**

[Cuestionario previo a la lección](https://ff-quizzes.netlify.app/en/ds/quiz/36)

## Objetivos de aprendizaje

Relacionarás las etapas de captura, análisis y mantenimiento del ciclo de vida con
activos versionados de Azure ML. Una versión es una instantánea con nombre que permite
identificar qué entradas produjeron un resultado.

Al terminar, podrás preparar una partición que evite la filtración de datos, describir un trabajo de AutoML acotado, rastrear el linaje de los datos,
trabajo/entorno/modelo/y explicar cómo probar y
eliminar un punto de conexión administrado autenticado opcional.

## Fundamentos conceptuales

El objetivo `DEATH_EVENT` significa **muerte durante el seguimiento entre pacientes con insuficiencia cardíaca
con insuficiencia cardíaca**. No significa un ataque cardíaco ni la aparición de insuficiencia cardíaca. Este
pequeño conjunto de datos históricos es para fines educativos, no para diagnóstico, triaje ni tratamiento.
La variación en los períodos de seguimiento y la población seleccionada limitan la generalización.

Omitimos `time` (la duración del seguimiento) de los predictores porque no se conoce en
el momento de predicción de referencia propuesto. Eliminarla no convierte este ejercicio
en un modelo clínico validado. Consulta la [lección 18](../18-Low-Code/README.md) para conocer
el significado de las características, la atribución de la fuente y la configuración correspondiente en Studio.

```text
source CSV + checksum → fixed train/test split → versioned training data
                                            → AutoML parent/child jobs
                                            → resolved training environment
                                            → versioned MLflow model
                                            → optional HTTPS deployment
```

## 1. Prepara tu entorno local

Usa el entorno Python del curso para los cuadernos. Instala el perfil adicional de
[nube](../../../../5-Data-Science-In-Cloud/19-Azure/requirements.txt) en un entorno aislado, no en el
entorno que ejecuta una aplicación de producción. Python 3.10–3.13 cumple estos
requisitos del paquete cliente; el entorno de entrenamiento de AutoML administrado remotamente
es otro entorno.

Las versiones públicas estables comprobadas el **11 de diciembre de 2026** son
`azure-ai-ml==1.35.2` y `azure-identity==1.27.1`. «SDK v2» es la generación de la API;
la versión del `1.x` paquete no **lo** convierte en SDK v1. No se utiliza la ruta
`azureml.core`/`azureml-sdk` retirada. No copies sus ejemplos de `AutoMLConfig`,
`AciWebservice` ni de `Model.deploy` en este cuaderno.

Desde `5-Data-Science-In-Cloud/19-Azure`:

```console
python -m pip install -r requirements.txt
python -m unittest discover -s . -p test_cloud_workflow.py -v
```

Estas pruebas crean y serializan entidades reales del SDK con la red bloqueada.
También rechazan entradas de puntuación mal formadas. No autentican, envían
trabajos ni validan permisos del servicio.

### Obtén y prepara los datos

Descarga el archivo [ZIP de registros clínicos de insuficiencia cardíaca de UCI](https://archive.ics.uci.edu/static/public/519/heart+failure+clinical+records.zip)
y extráelo en `heart_failure_clinical_records_dataset.csv` la carpeta `artifacts/source`.
Como alternativa, obtén los mismos bytes desde el [espejo de Kaggle del curso](https://www.kaggle.com/andrewmvd/heart-failure-clinical-data).
No cargues datos personales de pacientes. Los bytes de origen se verificaron con este SHA-256:

```text
9c73cea7468ff5d517801ec050fe9993da5912fce4b56f296f8df3b38dd75912
```

El [script de preparación](../../../../5-Data-Science-In-Cloud/19-Azure/cloud_workflow.py) comprueba esta suma de verificación, las 13 columnas de origen,
los valores numéricos finitos, 299 filas y los recuentos de objetivos (203 ceros, 96 unos).
Cualquier descarga distinta debe investigarse, no aceptarse silenciosamente como versión 1.

```console
python cloud_workflow.py artifacts/source/heart_failure_clinical_records_dataset.csv --output artifacts
```

Escribe 239 filas de entrenamiento y 60 filas reservadas para prueba, un archivo `MLTable` junto a cada CSV,
`request.json` y `data-manifest.json`. Un MLTable describe cómo leer una tabla.
Cada archivo convierte explícitamente `DEATH_EVENT` a entero: el texto CSV no
declara tipos de columna y Studio rechaza los objetivos decimales inferidos para la
clasificación. Esta instrucción de lectura no modifica los valores del CSV.
El SDK carga la carpeta solo cuando registras explícitamente los datos.

La partición usa la semilla 42 dentro de cada clase objetivo, con 19 casos positivos en la prueba.
Mantén ese conjunto de prueba fuera de la selección del modelo. Los CSV preparados contienen 11 predictores de referencia
más el objetivo; ninguno incluye `time`.

### Abre los cuadernos

Ejecuta [el cuaderno guiado](notebook.ipynb) desde el directorio de esta lección. Empieza
con entradas sintéticas únicamente para probar el formato de la solicitud, no para simular evidencia clínica. Ejecuta
el cuaderno de referencia [desde](solution/notebook.ipynb) la carpeta `solution`;
; localiza explícitamente la función auxiliar principal y los artefactos.

Todos los interruptores de nube del cuaderno de referencia tienen por defecto el valor `False`. Déjalos desactivados hasta que se cumpla la
condición siguiente. No uses «Ejecutar todo» después de habilitar operaciones en la nube.

## 2. Autoriza una pequeña ejecución de entrenamiento

Usa un espacio de trabajo de Azure ML existente y aprobado explícitamente. Acuerda la suscripción,
el grupo de recursos, la región, los permisos aprobados por el administrador, la cuota de CPU y el
presupuesto antes de iniciar sesión. El cuaderno nunca crea un espacio de trabajo ni
asigna roles. Pide al administrador únicamente las operaciones necesarias del espacio de trabajo para datos,/trabajos,
procesamiento y, (si es necesario,) puntos de conexión; no solicites acceso de propietario en toda la suscripción.

Tras obtener la autorización, autentícate con Azure CLI en tu equipo y selecciona
la suscripción aprobada. La referencia usa `AzureCliCredential` para que
use ese inicio de sesión deliberado en lugar de intentar usar credenciales no relacionadas. Configura
`AZURE_SUBSCRIPTION_ID`, `AZURE_RESOURCE_GROUP`, `AZUREML_WORKSPACE_NAME` y
`AZUREML_TRAINING_SKU` en tu shell local. Estos identificadores son parámetros de configuración,
no secretos; nunca incluyas tokens ni credenciales en un cuaderno.

La SKU se elige deliberadamente tras comprobar la disponibilidad regional, la memoria,
el precio y la cuota. Un tamaño de CPU como `Standard_DS3_v2` es un ejemplo, no una
promesa de capacidad ni de precio fijo.

| Configuración | Valor predeterminado del curso | Motivo |
| --- | --- | --- |
| Nodos de entrenamiento | Mínimo 0, máximo 1 | Reduce la capacidad de proceso de entrenamiento inactiva. |
| Reducción de escala por inactividad | 120 segundos | Evita un nodo mínimo siempre activo. |
| Concurrencia de prueba | 1 | Limita el entrenamiento simultáneo. |
| Tiempo de espera de AutoML / tiempo de espera de la prueba | 20 / 5 minutos | Limita la búsqueda; no se garantiza un modelo útil. |
| Pruebas / pliegues de validación | 3 / 3 | Búsqueda pequeña con validación cruzada solo con los datos de entrenamiento. |
| Ensamblado / trabajos de explicabilidad | Desactivados inicialmente | Evita trabajo adicional fuera del tiempo de espera principal. |
| Instancia de proceso del cuaderno | No es necesaria | Orquesta localmente en lugar de alquilar otra máquina virtual. |
| Implementación en línea | Desactivada | La inferencia aprovisionada puede generar cargos incluso cuando está inactiva. |

Los tiempos de espera no son un límite monetario: la cola,/el aprovisionamiento, el almacenamiento y la limpieza pueden
prolongar el tiempo transcurrido. La referencia también cancela un trabajo de entrenamiento sin terminar
después de una ventana local de supervisión de 30 minutos. Supervisa Cost Management y el
trabajo en Studio; desconectar el cuaderno no **lo** cancela en remoto.

## 3. Crea, inspecciona y rastrea el trabajo

La función auxiliar crea un trabajo sin enviarlo a Azure. Empieza con un objeto pequeño:

```python
from cloud_workflow import build_training_job
job = build_training_job("approved-compute", "azureml:heart-failure-baseline-train:1", "ds19-example")
```

La referencia registra la carpeta preparada como una MLTable con versión explícita,
y luego proporciona a esta función el ID del activo devuelto. Usa clasificación,
`AUC_weighted` y validación cruzada de tres pliegues. AUC mide la clasificación relativa a través de
umbrales; no es una probabilidad individual calibrada ni una aprobación clínica.
Inspecciona también la recuperación por clase, la matriz de confusión y las limitaciones de la población.

Después de que un **trabajo principal se haya completado** usa la opción **Modelos + trabajos secundarios** de Studio para inspeccionar
la prueba seleccionada. Registra el nombre exacto de su trabajo secundario y una métrica principal finita
entre 0 y 1. No selecciones el modelo examinando los resultados del conjunto de prueba reservado. La
referencia te pide deliberadamente que revises ese trabajo secundario en vez de introducir un
segundo entorno de ejecución local de AutoML/MLflow.

En **Salidas + registros**, verifica que la carpeta `outputs/mlflow-model` contenga
`MLmodel`, la firma del modelo y su archivo `conda.yaml`. El cuaderno registra
esa carpeta, no un archivo pickle supuesto, con un nombre y una versión de modelo explícitos.
Luego descarga el modelo registrado mediante la API de activos de modelo y comprueba
la firma de las características, la ubicación del archivo de dependencias y los hashes de los archivos sin
deserializar el modelo. Así también se evita `jobs.download()`, que internamente llama a
la recuperación no admitida del trabajo secundario en algunas ejecuciones de AutoML.
Comprueba que el trabajo seleccionado sea un trabajo secundario completado que figure bajo este principal.
Algunos trabajos secundarios de AutoML pueden aparecer en la lista del SDK, pero no se pueden recuperar con
`jobs.get(child_name)`. La referencia usa el listado, no esa recuperación no admitida.
Si en el listado no aparece el entorno, copia la referencia versionada
resuelta **del entorno** desde Studio en `REVIEWED_ENVIRONMENT_ID`.
. No sustituyas la referencia por una versión supuesta ni una `latest` etiqueta.

La referencia busca esa versión exacta del entorno en su registro o en el espacio de trabajo actual;
un ID bien formado pero inexistente no es suficiente.
Registra el ID del entorno resuelto y su procedencia junto con los ID de los datos,
el trabajo principal, el trabajo secundario y el modelo en `lineage.json`. Conserva la definición del entorno,
el código de entrenamiento generado y los archivos de dependencias del modelo con la evidencia de tu ejecución.
No se afirma que la referencia del entorno revisada manualmente se haya
inferido automáticamente a partir del SDK.

La referencia se niega a sobrescribir un `lineage.json`. Antes de iniciar
otra ejecución, termina y verifica la limpieza; luego conserva ese recibo en el directorio de evidencia, bajo el ID de su ejecución.
Nunca elimines un recibo de una ejecución sin terminar solo para eludir
esta comprobación: es la forma de encontrar recursos tras una sesión fallida del cuaderno.

AutoML elige su entorno de entrenamiento administrado; fijar la versión local del SDK no
fija ese entorno de ejecución remoto. No lo sustituyas por una imagen «latest» inventada.
Para una reproducibilidad estricta del reentrenamiento, revisa el código de entrenamiento exportado y
el entorno resuelto antes de crear un trabajo de comando separado.

## 4. Inferencia HTTPS administrada opcional y limpieza

La referencia combina un modelo MLflow `python_function` registrado con un
[adaptador explícito de puntuación](../../../../5-Data-Science-In-Cloud/19-Azure/scoring/score.py) y el entorno de entrenamiento
resuelto. Para este ejemplo de AutoML, usa el entorno correspondiente, seleccionado por Microsoft, y verifica que admita el modelo exportado y el servidor de
inferencia. No inventes una etiqueta de imagen ni instales paquetes en una
compilación de contenedor no revisada.
contenedor.

Esta es la ruta documentada de puntuación personalizada, no la generación automática de entornos sin código.
El adaptador carga el modelo verificado una vez, obtiene los nombres de sus características
de la firma del modelo, valida las solicitudes y devuelve etiquetas de clase numéricas.
No instala paquetes. Proporcionar solo un entorno de entrenamiento no
demuestra que se iniciará un contenedor de inferencia generado automáticamente.

Comprueba la [reserva de cuota para puntos de conexión administrados](https://learn.microsoft.com/azure/machine-learning/reference-managed-online-endpoints-vm-sku-list?view=azureml-api-2),
no solo el recuento de núcleos de una máquina virtual. Para las SKU sujetas a la reserva del 20 % de instancias,
una instancia requiere cuota para dos, tras redondear hacia arriba. Por lo tanto, una DS3_v2
DS3_v2 de cuatro núcleos necesitaba ocho núcleos de familia disponibles durante la validación, no seis. Elige
una SKU aprobada que satisfaga tanto las necesidades de memoria en tiempo de ejecución como la cuota real;
no omitas esta comprobación ni des por sentado que una instancia más pequeña siempre funcionará.

La función auxiliar vuelve a comprobar los hashes de los artefactos descargados antes de la implementación. Comprueba la
firma del modelo antes de enviar el JSON `input_data` preparado. Un
script de puntuación generado `Inputs` tiene un formato **distinto** de contrato.

Con una cuota de servicio aprobada por separado y un/presupuesto, configura `AZUREML_SERVING_SKU` y
habilita la implementación. El punto de conexión administrado usa autenticación de Microsoft Entra
(`aad_token`), una instancia y HTTPS. La identidad que invoca también necesita el
permiso de puntuación de punto de conexión adecuado. No desactives la verificación de TLS ni
imprimas tokens de portador. El cuaderno verifica un URI de puntuación HTTPS, invoca la
implementación específica y comprueba un resultado de 0 o/1 por entrada. No garantiza
etiquetas concretas. Las solicitudes a las que les falten columnas deben fallar la validación; Azure puede
devolver directamente HTTP 400 o/HTTP 422, o HTTP 424 con un encabezado de error del modelo que identifique
400/el código 422. Los fallos de autenticación no cuentan como pruebas satisfactorias de entradas mal formadas.
Cuando falla la implementación, la función auxiliar intenta guardar localmente los registros de diagnóstico
antes de la limpieza. Mantenlos privados. Un fallo al iniciar el contenedor requiere diagnosticar el entorno de ejecución,
no debilitar la autenticación ni suponer que la causa es la cuota.

Usa una vez las etiquetas reservadas para prueba para informar la exactitud y la recuperación por clase,
incluido el valor de referencia de la clase mayoritaria y el pequeño tamaño de la prueba. Ajustar repetidamente
el modelo a este conjunto de prueba lo convertiría en otro conjunto de validación. Las explicaciones opcionales del modelo
suponen trabajo adicional y explican el modelo ajustado, no la causalidad.

Ejecuta la limpieza de la referencia, confirmada explícitamente, incluso después de fallos. Esta
elimina únicamente el punto de conexión y el clúster de entrenamiento que tienen los nombres únicos
y las etiquetas de propiedad de esta ejecución. Eliminar el punto de conexión también elimina sus implementaciones. Confirma la eliminación
e inspecciona Studio en busca de trabajos en ejecución, nodos y cualquier instancia de proceso creada por separado.
Los activos de datos del modelo,/los blobs cargados, las imágenes del registro y los registros pueden
permanecer y generar cargos. Archivar un activo no elimina los bytes almacenados.
Elimina un grupo de recursos completo únicamente mediante un proceso de limpieza aprobado por separado y
dedicado a esos recursos, no desde este cuaderno.

La [eliminación temporal de espacios de trabajo de Azure ML](https://learn.microsoft.com/azure/machine-learning/concept-soft-delete?view=azureml-api-2)
puede conservar metadatos y reservar el nombre de un espacio de trabajo eliminado durante 14 días. Eliminar
un grupo de recursos no implica que el nombre pueda reutilizarse de inmediato. Para un espacio de trabajo desechable
autorizado por separado, revisa la eliminación permanente **antes de** eliminar
su grupo de recursos; nunca purgues un/espacio de trabajo compartido para evitar un
conflicto de nombres.

## Ponerlo todo en práctica

Ahora tienes dos tipos distintos de evidencia: comprobaciones locales del esquema/de la API y,
solo después de una ejecución autorizada, resultados del servicio en vivo. Regístralos por separado.
Mantén juntos el hash de origen, los hashes de las particiones derivadas, el entorno exacto de los recursos/y/los ID de los trabajos,
la métrica, la firma del modelo, la forma de la respuesta y el comprobante de limpieza.

El 11 de diciembre de 2026, las comprobaciones aisladas de Azure ML clásico completaron el registro de datos,
los tres ensayos acotados de AutoML, el registro del modelo y la verificación de cinco
archivos del modelo descargados. El adaptador explícito de puntuación se implementó en una DS2_v2
instancia con el entorno resuelto, seleccionado por Microsoft, y devolvió 60
predicciones numéricas mediante un punto de conexión HTTPS autenticado.

La exactitud en el conjunto reservado fue del **70%**, en comparación con una **68.3%** mayoría de la clase
de referencia. La recuperación de la clase de fallecimiento fue de solo **36.8%**; la recuperación de la clase de no fallecimiento fue del
**85.4%**. El AUC de validación cruzada del entrenamiento, de **0.7738** es una métrica distinta
sobre filas diferentes. Estos resultados de una cohorte pequeña no constituyen una validación clínica.

La primera comprobación de una solicitud malformada reveló un fallo al analizar errores del SDK, porque
el adaptador devolvió una cadena de error en lugar de un objeto con un código y un
mensaje. Tras corregirlo, un seguimiento acotado en vivo verificó tanto la invocación del SDK
como HTTPS autenticado directo. Ambos devolvieron las mismas 60 predicciones
para una entrada válida. Las solicitudes con una columna ausente y con un entero demasiado grande devolvieron cada una
el código HTTP 424, el estado 400 del modelo y un error estructurado de `InvalidRequest` error. Aquí,
el código 424 indica que el modelo rechazó la entrada; estas son comprobaciones
de rechazo esperadas, no predicciones correctas ni fallos de autenticación.

El seguimiento reutilizó el modelo verificado y el entorno exacto creado previamente sin
volver a entrenar, y el hash del código fuente de puntuación coincidió con el adaptador publicado. Se eliminaron el punto de conexión
y el área de trabajo dedicada, y se verificó de forma independiente la ausencia del grupo de recursos.
Los fallos anteriores de inicio del contenedor y de cuota de servicio
siguen siendo fallos históricos reales, no pruebas negativas esperadas.

Posteriormente, un recorrido completo e independiente por el navegador creó el recurso de entrenamiento versionado,
completó un trabajo acotado enviado desde Studio e inspeccionó sus métricas,
matriz de confusión, cinco archivos de MLflow y metadatos de tiempo de ejecución. El modelo ganador
VotingEnsemble se registró mediante Studio. Su AUC de validación cruzada fue de
**0.7644**; no confundas esa ejecución con el modelo entrenado con el SDK que se evaluó arriba.
Consulta [el recorrido de la lección 18](../18-Low-Code/README.md#putting-it-together)
para ver la configuración de la interfaz de usuario y su interpretación.

El asistente avanzado de puntos de conexión mostró la autenticación de Entra y la puntuación personalizada,
pero su selector de entorno seleccionado no mostraba la versión resuelta del modelo.
La página versionada del registro seguía siendo accesible. Una alternativa aprobada mediante el SDK
implementó ese entorno exacto y el adaptador sin cambios con el modelo
registrado en Studio. La invocación del SDK y HTTPS autenticado volvieron a devolver
60 predicciones coincidentes, y ambos casos de entrada malformada devolvieron el código HTTP 424 con
el estado 400 del modelo y `InvalidRequest`.

Para este modelo entrenado con Studio, la exactitud en el conjunto reservado fue del **71.67%** frente a la
misma **68.33%** línea de referencia. La recuperación de la clase de fallecimiento fue del **26.32%** y la de la clase de no fallecimiento fue del
La **92.68%**. mayor exactitud no significó un mejor reconocimiento de
la clase de fallecimiento. Estos resultados corresponden a la ejecución independiente de VotingEnsemble,
no al modelo RandomForest anterior, entrenado con el SDK. No se calculó el AUC del conjunto reservado a partir de
las etiquetas de clase recopiladas.

La pestaña nativa de **Prueba** de Studio apareció una vez completada la implementación. Su solicitud de una fila iniciada por el
usuario mostró **Error al probar el modelo: Error de red**,
aunque esa misma solicitud se completó correctamente mediante HTTPS autenticado. Por lo tanto, la inferencia en el navegador
no está verificada; el éxito del servicio no anula el fallo de la interfaz de usuario.
No cambies de entorno de ejecución sin avisar, desactives la autenticación ni debilites
las protecciones del navegador. Conserva los comprobantes de limpieza con alcance limitado de cada ejecución; la facturación final
de la nube aún no está verificada.

## Hora de practicar

Completa la [tarea](assignment.md). Si no tienes acceso a Azure, entrega las comprobaciones locales y una especificación del trabajo revisada, indicando explícitamente que los pasos en vivo están bloqueados.
Eso es evidencia útil, no una afirmación de que se haya implementado un modelo.
Compara tu explicación de la clasificación y la evaluación con las lecciones de clasificación de Microsoft

ML for Beginners
[Este material complementario sobre aprendizaje automático clásico no sustituye a la plataforma Azure ML.](https://github.com/microsoft/ML-For-Beginners/tree/main/4-Classification).
Si más adelante quieres crear aplicaciones de IA generativa,

Generative AI for Beginners
[de Microsoft es una ruta de aprendizaje opcional e independiente. Sus modelos y flujos de trabajo de aplicaciones](https://github.com/microsoft/generative-ai-for-beginners)
no sustituyen el experimento clásico de Azure ML SDK v2 de esta lección.
Recorrido de la solución

## El

cuaderno de referencia [separa la preparación, el entrenamiento,](solution/notebook.ipynb) la selección,
el registro, la implementación y la limpieza. Lee la celda explicativa/antes de habilitar cada etapa. El asistente se comparte con el cuaderno guiado, por lo que
sus esquemas de carga útil y la configuración segura de los trabajos no pueden divergir de forma independiente.
Los resultados locales esperados son 239

filas de entrenamiento y 60/filas de prueba, sin columnas de seguimiento del objetivo/en las solicitudes, y pruebas locales satisfactorias. Los modelos ganadores, las métricas y las etiquetas de predicción/en vivo dependen de la ejecución; se deben informar los fallos y la cuota no disponible.
Comprobación de conocimientos
¿Por qué excluir

## reduce la fuga de información en el momento de la predicción sin demostrar la validez clínica?

1. ¿Qué costos pueden persistir después de que un clúster de entrenamiento con mínimo cero quede inactivo? `time` Resumen del capítulo
2. Relacionaste un contrato de datos con un flujo de trabajo de AutoML acotado y versionado, y aprendiste

## dónde termina la evidencia local. A continuación, la lección 20 explora cómo cuestionar la evidencia

en aplicaciones del mundo real.
Cuestionario posterior a la lección
Fuentes y revisión de versiones

[Revisado el 11 de diciembre de 2026:](https://ff-quizzes.netlify.app/en/ds/quiz/37)

## Historial de versiones de Azure ML

y

- [Historial de versiones de Azure Identity](https://github.com/Azure/azure-sdk-for-python/blob/main/sdk/ml/azure-ai-ml/CHANGELOG.md) : versiones estables actuales de los clientes fijados arriba; las entradas aún no publicadas no son objetivos de instalación. [Versiones de PyYAML](https://github.com/Azure/azure-sdk-for-python/blob/main/sdk/identity/azure-identity/CHANGELOG.md): el analizador fijado lee los metadatos del modelo exportado con
- [; el perfil no es un archivo de bloqueo completo de dependencias transitivas.](https://github.com/yaml/pyyaml/releases)Configurar AutoML con SDK v2 `safe_load`: MLTable, clasificación y límites.
- [Ejemplo oficial de AutoML tabular](https://learn.microsoft.com/azure/machine-learning/how-to-configure-auto-train?view=azureml-api-2): trabajos secundarios y artefactos generados; su conjunto de datos es distinto del nuestro.
- [Guía de puntos de conexión administrados de MLflow](https://github.com/Azure/azureml-examples/tree/main/sdk/python/jobs/automl-standalone-jobs/automl-classification-task-bankmarketing): modelos registrados, puntuación sin código y puntuación personalizada explícita, y
- [Autenticación de puntos de conexión](https://learn.microsoft.com/azure/machine-learning/how-to-deploy-mlflow-models-online-endpoints?view=azureml-api-2)y `input_data`.
- [permisos del área de trabajo](https://learn.microsoft.com/azure/machine-learning/how-to-authenticate-online-endpoint?view=azureml-api-2) Aviso de soporte de SDK v1 [: el soporte finalizó el 30 de junio de 2026; esto no afirma que todos los trabajos v1 existentes hayan dejado de ejecutarse.](https://learn.microsoft.com/azure/machine-learning/how-to-assign-roles?view=azureml-api-2).
- [Aviso de soporte de SDK v1](https://learn.microsoft.com/previous-versions/azure/machine-learning/how-to-deploy-azure-container-instance?view=azureml-api-1): el soporte finalizó el 30 de junio de 2026; esto no afirma que todos los trabajos v1 existentes hayan dejado de ejecutarse.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->