# Ciencia de datos en la nube: el enfoque de bajo código/sin código

## Introducción

Has practicado la captura, el análisis y la comunicación de datos. Ahora utiliza esas
mismas decisiones en **Azure Machine Learning Studio** para configurar un experimento clásico
de AutoML con datos tabulares. AutoML prueba algoritmos y configuraciones; tú sigues
decidiendo si los datos, la variable objetivo y la evaluación son adecuados.

La preparación local se puede completar sin una cuenta de Azure. El entrenamiento y
la implementación opcional utilizan recursos de pago y requieren autorización explícita.
La creación de datos, el entrenamiento con límites, la inspección de resultados y el registro del modelo se han
comprobado en un navegador completo. El servicio opcional superó las comprobaciones del SDK y HTTPS,
pero el panel de prueba del navegador informó de un error de red. El registro de implementación y
validación que aparece a continuación explica esa limitación. Las etiquetas de la interfaz pueden variar; utiliza las
guías oficiales enlazadas y documenta las diferencias en lugar de improvisar durante una
operación de pago.

[Cuestionario previo a la lección](https://ff-quizzes.netlify.app/en/ds/quiz/34)

## Objetivos de aprendizaje

Describirás un problema de clasificación, inspeccionarás un recurso de datos versionado,
configurarás una pequeña búsqueda de AutoML e interpretarás sus resultados de validación. Estas
habilidades se aplican al flujo de trabajo con Python SDK v2 de la lección 19 en la misma plataforma.

También aprenderás a separar el entrenamiento de la inferencia opcional y a mantener un
registro de limpieza. Una acción realizada correctamente en la interfaz no demuestra que un modelo sea
seguro o útil para la población a la que se destina.

## Fundamentos conceptuales

Un **experimento** agrupa trabajos de entrenamiento relacionados. Un **trabajo** es una ejecución concreta,
y sus **trabajos secundarios** son las pruebas que evalúan distintos modelos. Un **recurso de
datos** identifica un conjunto de datos y una versión para que puedas rastrear las entradas más adelante.

Nuestro ejemplo utiliza el conjunto de datos histórico Heart Failure Clinical Records.
`DEATH_EVENT` es la muerte durante el seguimiento de pacientes que ya tenían
insuficiencia cardíaca, no un infarto ni la aparición de insuficiencia cardíaca. Este es solo un
ejercicio de aprendizaje, no un servicio de predicción médica. Los períodos de seguimiento varían, la
cohorte es pequeña y un ejercicio de clasificación binaria no sustituye al análisis de
supervivencia ni a la validación clínica.

```text
Define prediction time → validate data → separate final test rows
→ configure AutoML → inspect validation results → record lineage
→ optionally test HTTPS inference → verify cleanup
```

## 1. Comprender y preparar los datos

Empieza por decidir qué información estaría disponible en el momento de realizar una predicción. Para este
ejercicio usamos mediciones iniciales y excluimos la duración del seguimiento `time`.
Incluir una medición que solo se conoce más tarde constituye una **fuga de información en el momento
de la predicción**: puede mejorar aparentemente la validación sin ayudar a realizar una predicción real.

El CSV original tiene estas 13 columnas. Conserva las columnas binarias numéricas como 0/1;
no las conviertas arbitrariamente en cadenas o valores booleanos JSON entre el
entrenamiento y la inferencia.

| Columna | Significado / unidades |
| --- | --- |
| `age` | Edad en años |
| `anaemia` | Disminución de glóbulos rojos o hemoglobina, codificada como 0/1 |
| `creatinine_phosphokinase` | Nivel de la enzima CPK, mcg/L en la descripción de la fuente |
| `diabetes` | Indicador de diabetes, 0/1 |
| `ejection_fraction` | Porcentaje de sangre que sale del corazón en cada contracción |
| `high_blood_pressure` | Indicador de hipertensión, 0/1 |
| `platelets` | Plaquetas, kiloplaquetas/mL en la descripción de la fuente |
| `serum_creatinine` | Creatinina sérica, mg/dL |
| `serum_sodium` | Sodio sérico, mEq/L |
| `sex` | Codificación binaria del sexo en la fuente; no infieras una definición exhaustiva de género |
| `smoking` | Indicador de tabaquismo, 0/1 |
| `time` | Período de seguimiento en días; excluir de los predictores iniciales |
| `DEATH_EVENT` | Muerte durante el seguimiento, 0/1; variable objetivo, nunca una característica de entrada |

Utiliza el [conjunto de datos de UCI](https://archive.ics.uci.edu/dataset/519/heart+failure+clinical+records)
([descargar ZIP](https://archive.ics.uci.edu/static/public/519/heart+failure+clinical+records.zip)).
La [copia en Kaggle](https://www.kaggle.com/andrewmvd/heart-failure-clinical-data)
es una fuente alternativa solo si el CSV coincide con la suma de comprobación indicada a continuación.
Conserva la [atribución CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
y cita la fuente: Chicco y Jurman (2020), *El aprendizaje automático puede predecir
la supervivencia de pacientes con insuficiencia cardíaca a partir únicamente de la creatinina sérica y la fracción
de eyección*. La cohorte clínica original se describe en la
documentación del conjunto de datos enlazada. El título del artículo no constituye un respaldo clínico.

La fuente comprobada contiene **299 filas, 203 ceros y 96 unos en la variable objetivo**. El SHA-256
de su CSV es:

```text
9c73cea7468ff5d517801ec050fe9993da5912fce4b56f296f8df3b38dd75912
```

Utiliza [las instrucciones de preparación local de la lección 19](../19-Azure/README.md#acquire-and-prepare-the-data)
para obtener la división exacta de 239 filas de entrenamiento/60 filas de prueba. Ejecutar ese pequeño
auxiliar local es una preparación opcional para esta lección de bajo código, no entrenamiento con Azure SDK.
Un instructor puede proporcionar las carpetas preparadas y el manifiesto a quienes
prefieran seguir un proceso basado íntegramente en la interfaz. No sustituyas sin aviso el
conjunto de datos por uno no verificado.

Carga únicamente la `artifacts/train` carpeta. Contiene `records.csv`, con 11
predictores iniciales y `DEATH_EVENT`, y un archivo `MLTable` . `MLTable` es un pequeño
archivo de texto con instrucciones de lectura: indica el nombre del CSV y especifica su delimitador,
codificación, encabezados y el tipo entero de `DEATH_EVENT`. El texto CSV no contiene
los tipos de columna. Sin una conversión explícita a entero, Studio puede inferir etiquetas
decimales y rechazarlas para la clasificación, incluso si todos los valores son 0 o 1.
El flujo de trabajo **Tabla (mltable)** de Studio requiere este archivo junto con los datos;
no basta con cargar solo el CSV.

Comprueba que esta carpeta contenga únicamente esos dos archivos y que `time` se haya
eliminado del CSV. Mantén `artifacts/test/records.csv` y `request.json` en el equipo local
para la evaluación final. Hay 19 casos positivos de prueba. No cargues toda la
carpeta artifacts, ya que mezclaría las filas de entrenamiento y de prueba.

## 2. Configurar un pequeño experimento en Studio

Antes de entrar en Studio, acuerda qué área de trabajo existente, suscripción/grupo de
recursos, región, permisos aprobados por el administrador, cuota de CPU, presupuesto monetario
y responsable de la limpieza se utilizarán. No crees un área de trabajo ni solicites un amplio rol de propietario
solo para sortear un error de permisos. Una oferta o crédito de suscripción no
garantiza que este experimento sea gratuito.

Inicia sesión en [Azure Machine Learning Studio](https://ml.azure.com) solo después de obtener
la aprobación. El [tutorial oficial sin código](https://learn.microsoft.com/azure/machine-learning/tutorial-first-experiment-automated-ml?view=azureml-api-2)
documenta las pantallas de creación de trabajos, pero utiliza un **conjunto de datos diferente**. Algunos de
los ejemplos de implementación de esa página todavía describen servicios ACI/con la autenticación deshabilitada
; **no utilices aquí esas configuraciones**. Nuestra implementación opcional sigue, en cambio, la
guía actual de puntos de conexión administrados de MLflow.

Utiliza un navegador completo para el inicio de sesión interactivo y completa allí cualquier solicitud de Windows Hello,
clave de seguridad o autenticación multifactor. Comprueba **Perfil** y **Cambiar
directorio** para que el navegador utilice la cuenta, el directorio y la suscripción aprobados.
La autenticación de Azure CLI es independiente: una sesión de CLI activa no confirma
qué cuenta está utilizando Studio.

1. Selecciona el área de trabajo aprobada. Ve a **Creación → ML automatizado → Nuevo
   trabajo de ML automatizado**. El asistente comprobado agrupa sus opciones en **Método de
   entrenamiento**, **Configuración básica**, **Tipo de tarea y datos**, **Configuración de la tarea**,
   **Proceso** y **Revisar**. Elige el entrenamiento automatizado si se te solicita un método.
2. En **Configuración básica**, asigna al experimento un nombre como `heart-failure-education`
   y asigna al trabajo un nombre único que debes registrar.
3. En **Tipo de tarea y datos**, elige **Clasificación**. Para un recurso nuevo,
   elige **Crear** y asígnale el nombre `heart-failure-baseline-studio`. Si ese nombre
   ya existe, mantén abierto el asistente de trabajos y abre la lista de **Datos**
   del área de trabajo en otra pestaña del navegador. Selecciona el recurso existente y elige
   **Nueva versión** en lugar de crear un nombre duplicado. En cualquiera de los dos procesos, mantén
   **Tabla (mltable)** como tipo y luego elige **Desde archivos locales**.
4. Selecciona el almacén de datos aprobado y después **Cargar carpeta** y elige únicamente
   `artifacts/train`. Su `MLTable` debe hacer referencia a `./records.csv` con una coma
   como delimitador, codificación UTF-8, encabezados en la primera fila y una conversión a entero para
   `DEATH_EVENT`; el auxiliar de preparación escribe esta configuración. Confirma que ambos
   archivos terminen de cargarse, con
   **Sobrescribir si ya existe** desactivado. Este proceso utiliza las `MLTable`
   instrucciones de lectura en lugar de una pantalla independiente de formato CSV.
5. Revisa y crea el recurso. Un recurso nuevo comienza en la versión `1`; una corrección
   crea una nueva versión. Registra su tipo, ID y versión. Vuelve al asistente del
   trabajo, **actualiza** la lista de datos y vuelve a seleccionar explícitamente el recurso:
   actualizar por sí solo puede conservar la selección anterior. No sobrescribas los archivos
   que respaldan una versión anterior. El nombre diferente evita confundirlo con el MLTable
   `heart-failure-baseline-train:1` de la lección 19. Comprueba que el archivo de origen tenga 239 filas
   y 12 columnas numéricas, con ambas clases de la variable objetivo y sin `time`, e inspecciona
   las columnas que lee Studio antes del entrenamiento.
6. Selecciona `DEATH_EVENT` como variable objetivo y comprueba que Studio indique un tipo
   entero, no **Decimal**. Elige **AUCWeighted** como métrica principal
   (nombre en el SDK: `AUC_weighted`). Selecciona **Validación cruzada de k particiones** y establece
   **Número de validaciones cruzadas** en **3**. Cambiar la selección de datos puede
   restablecer este campo, así que vuelve a comprobarlo antes del envío. Deja **Datos de prueba** como
   **Ninguno**; no utilices el archivo de prueba reservado para seleccionar el modelo.
7. Abre **Ver opciones de configuración adicionales**. Desmarca **Explicar el mejor
   modelo** y **Habilitar el apilamiento de conjuntos**. Desactiva **Usar todos los
   modelos admitidos**, y luego selecciona **LogisticRegression** y **RandomForest** en
   **Modelos permitidos**. Deja la opción **Etiqueta de clase positiva** en blanco para la
   selección automática. Es una configuración del modelo, no un campo de inicio de sesión: descarta las
   sugerencias del gestor de contraseñas y elimina los datos de cuenta rellenados automáticamente.
   Guarda esta configuración. Registra una lista de bloqueo equivalente si tu interfaz
   ofrece esa opción en su lugar.
8. Despliega **Límites**. Establece **Máximo de pruebas** en **3**, **Máximo de pruebas simultáneas**
   en **1**, **Máximo de nodos** en **1**, **Tiempo de espera del experimento (minutos)** en **20**
   y **Tiempo de espera de iteración (minutos)** en **15**. La interfaz de Studio comprobada
   rechaza tiempos de espera de iteración inferiores a 15 minutos; no copies en este campo el
   límite de cinco minutos del ejemplo del SDK. Comprueba si hay mensajes de validación en línea
   antes de continuar.
9. Selecciona un **clúster de proceso**, de CPU aprobado, con un mínimo de **0**, y un máximo de **1** nodo,
   con **120 segundos** antes de reducir los recursos por inactividad. No utilices una
   instancia de proceso que funcione permanentemente ni valores predeterminados sin servidor que no se hayan revisado. Elige el SKU
   concreto solo después de comprobar la memoria, el precio, la capacidad regional y la cuota.
10. Revisa toda la configuración antes de **Enviar trabajo de entrenamiento**. Si la interfaz actual no permite
    establecer los límites, detente antes de enviar y utiliza la configuración explícita de SDK v2
    de la lección 19 en lugar de aceptar valores predeterminados sin restricciones.

La interfaz de Studio comprobada ofrece un interruptor de apilamiento, pero no uno independiente
para la votación. Ambos métodos combinan modelos entrenados; desactivar solo el apilamiento no
demuestra que la votación esté desactivada. Un trabajo de conjunto por votación puede añadir trabajo después de
las pruebas de búsqueda. El perfil de SDK de la lección 19 desactiva explícitamente ambos métodos y
utiliza tiempos de espera de cinco minutos por prueba. Elige el perfil que se ajuste a tu
presupuesto aprobado en lugar de considerar idénticas las dos configuraciones.

Supervisa el trabajo y el coste. Al alcanzar un límite de 30 minutos de tiempo transcurrido, cancela la
ejecución inacabada en Studio, verifica la cancelación y luego realiza la limpieza. Los tiempos de espera de búsqueda no son un
límite estricto de gasto: el aprovisionamiento, las explicaciones y otras operaciones pueden añadir tiempo
y coste. Un presupuesto pequeño puede agotarse legítimamente sin obtener un modelo satisfactorio.

## 3. Inspeccionar el resultado, no solo la clasificación

Cuando el trabajo principal alcance el estado **Completado**, abre **Modelos + trabajos secundarios** e inspecciona
las **Métricas**. de la prueba elegida. Registra los ID de los trabajos principal y secundario, la versión
de los datos de entrenamiento, la versión efectiva del entorno, la métrica y el método de validación.
Revisa la matriz de confusión y la exhaustividad por clase, además del AUC.

«Mejor» significa el mejor entre las pruebas realizadas según esta métrica, no el mejor posible,
imparcial o clínicamente válido. Las explicaciones de características describen el comportamiento del modelo
ajustado, no relaciones causales. Generar explicaciones es un trabajo opcional
con presupuesto independiente.

En **Salidas y registros**, del trabajo secundario seleccionado, busca la carpeta del modelo MLflow
que contiene `MLmodel`, su firma, `conda.yaml`, `python_env.yaml`,
`requirements.txt` y el modelo guardado. Lee los metadatos del entorno de ejecución, así como
los nombres de las características; el entorno de ejecución de entrenamiento es independiente de tu entorno
local de Python.

En la barra de herramientas del trabajo secundario, abre **Más comandos → Registrar modelo**. Selecciona la
salida con nombre que contiene esa carpeta, confirma el tipo **MLflow** e introduce un
nombre y una versión para el modelo. Revisa antes de **Registrar**. Sigue el enlace de confirmación y comprueba que
el tipo, la versión y el enlace **Creado por el trabajo** del modelo correspondan al trabajo secundario seleccionado.
Si faltan los artefactos, investiga el trabajo en lugar de seleccionar un
pickle aleatorio. Compárese con
[la guía oficial de registro](https://learn.microsoft.com/azure/machine-learning/how-to-deploy-mlflow-models-online-endpoints?view=azureml-api-2).

## 4. Implementación HTTPS opcional y limpieza

Puede terminar la lección de entrenamiento sin dejar un servicio web en ejecución.
La implementación es opcional y tiene cuotas,/permisos/y límites de presupuesto independientes.
Las instancias en línea administradas pueden generar cargos aunque no reciban solicitudes.

Para probar la inferencia, use **Endpoints → Real-time endpoints → Create** y seleccione
el modelo MLflow registrado. Elija **More options** en lugar de enviar inmediatamente
el panel de implementación rápida: la opción predeterminada marcada era de tres instancias.
En **Endpoint**, elija un nombre único, **Managed** compute y **Microsoft Entra
basada en tokens (Azure AD)** autenticación (`aad_token`). Verifique que la identidad con la sesión iniciada
tenga permiso para realizar puntuaciones. Revise la configuración de implementación y de proceso,
incluida exactamente una instancia de servicio aprobada, antes de enviar nada.

La implementación sin código de MLflow puede generar un entorno de puntuación a partir del modelo.
Revise sus dependencias y las fuentes de paquetes aprobadas por su organización antes de
autorizar una compilación. En cambio, la lección 19 proporciona un
entorno resuelto y seleccionado por Microsoft con un adaptador de puntuación explícito, y verifica los artefactos
del modelo descargados.

El paso **Code + environment** del asistente avanzado tiene un **Customize environment
y un interruptor de script de puntuación** . Para seguir esa ruta explícita, seleccione
[el adaptador de puntuación de la lección 19](../../../../5-Data-Science-In-Cloud/19-Azure/scoring/score.py) y la versión exacta del entorno seleccionado
registrada para el modelo. No la sustituya por la versión más reciente del selector. En la interfaz revisada,
aparecía `ai-ml-automl:65` pero
al filtrar por la versión resuelta del modelo `41` no se obtuvieron resultados. La
página del registro con versiones y la referencia del SDK seguían disponibles. Si la versión requerida
o la configuración de autenticación no están disponibles en el asistente, deténgase antes de
**Deploy** y use la configuración explícita del SDK de la lección 19, con aprobación; no
deshabilite la autenticación ni compile un entorno sustituto que no se haya revisado.

Registre si la implementación se creó desde Studio o con el SDK. Después, compruebe
el entorno de servicio real y que la firma del modelo coincida con la solicitud de 11 características.
Espere a que la implementación alcance el estado **Succeeded**; En la interfaz revisada,
no se mostró **Test** mientras la implementación aún se estaba creando. Abra **Test**,
seleccione explícitamente la implementación prevista y pegue el contenido preparado `request.json`.
Este ejemplo más breve muestra la misma estructura con una fila:

```json
{
  "input_data": {
    "columns": [
      "age", "anaemia", "creatinine_phosphokinase",
      "diabetes", "ejection_fraction", "high_blood_pressure",
      "platelets", "serum_creatinine", "serum_sodium", "sex", "smoking"
    ],
    "index": [0],
    "data": [[60, 0, 582, 0, 35, 1, 265000, 1.2, 137, 1, 0]]
  }
}
```

La fila anterior es sintética y solo sirve para mostrar la estructura. Nunca incluya el objetivo
ni la duración del seguimiento en la solicitud. Este `input_data` sobre coincide con el servicio sin código de MLflow
y con el adaptador de la lección 19; otros scripts personalizados pueden requerir un formato
distinto. Verifique que
el URI del endpoint empiece por **HTTPS**, mantenga activada la verificación TLS y nunca
pegue credenciales en un cuaderno guardado.

Seleccione **Test** y revise la respuesta real. Si el panel muestra
**Network Error**, no considere ese mensaje una predicción ni cambie
la autenticación, TLS o las protecciones del navegador para que desaparezca. Registre el fallo
del navegador por separado de cualquier comprobación HTTPS autorizada del SDK. Durante/la
validación, una solicitud de una fila del conjunto de prueba reservado se completó mediante
HTTPS autenticado, pero Studio mostró para la misma solicitud
**Failed to test model: Network Error**.

Se espera una etiqueta de clase por fila, no una `[true, false]` secuencia. Un cero
significa que el modelo ajustado seleccionó la clase «sin muerte registrada durante el seguimiento»;
no certifica que una persona esté a salvo ni que no vaya a sufrir un infarto. Use
las etiquetas reales del conjunto reservado una sola vez para informar la exactitud, la exhaustividad y una
referencia de la clase mayoritaria. Documente la incertidumbre en vez de ajustar el modelo al conjunto de prueba final.

Después de probarlo —o de que falle la implementación—, elimine **únicamente el endpoint y las implementaciones de**
este ejercicio. Cancele los trabajos sin terminar, elimine el clúster de entrenamiento dedicado
y detenga/elimine cualquier instancia de proceso creada por separado. Compruebe que esos
nombres ya no estén y que no haya nodos en ejecución. Registre un comprobante de limpieza. Los datos cargados,
los activos del modelo, el almacenamiento, las imágenes del registro y los registros pueden seguir generando cargos;
archivar los activos no elimina sus bytes. La eliminación de todo el grupo de recursos
requiere confirmar por separado que todos los recursos pertenecen a este ejercicio.
La retención de eliminación temporal de Azure ML puede reservar el nombre de un área de trabajo eliminada; use un
nombre nuevo para un ejercicio desechable en vez de recuperar o purgar un área de trabajo
cuya titularidad no haya verificado.

## Integración

Studio y SDK v2 representan las mismas decisiones de ML, aunque sus asistentes de
activos de datos sean distintos. Mantenga juntos el hash de los datos originales, el manifiesto de división preparado, los
identificadores de activos/y versiones, el trabajo, el/entorno, los/identificadores de modelos, la evaluación y la limpieza.

El 11 de diciembre de 2026, el recorrido completo en el navegador cargó los datos de entrenamiento
preparados, creó una versión corregida del activo con el objetivo entero y envió un único
trabajo acotado de Studio. Se completó en unos 12 minutos. La tabla de clasificación contenía dos
pruebas de RandomForest y un VotingEnsemble ganador, con validación cruzada
y AUC ponderada **0.7644**. Se revisaron las métricas del modelo ganador, los archivos de MLflow y los metadatos de ejecución
antes de registrarlo en Studio.

La matriz de confusión sin procesar agrupó los tres pliegues de validación. Las filas corresponden a las etiquetas
reales y las columnas a las etiquetas predichas:

| Clase real | Predicha 0 | Predicha 1 |
| --- | --- | --- |
| 0 | 143 | 19 |
| 1 | 39 | 38 |

Para la clase 1, la **exhaustividad** es la fracción de positivos reales detectados:
`38 / (39 + 38)`, o **49.35%**. Esto es una advertencia útil para no juzgar el
modelo únicamente por el AUC. Estos recuentos describen las filas de validación cruzada del entrenamiento,
no el conjunto de prueba reservado de 60 filas. Las proporciones calculadas a partir de recuentos agrupados también pueden
diferir de los promedios de las métricas por pliegue de Studio.

El asistente de endpoints se revisó por separado: estaban disponibles la autenticación de Entra y un script
de puntuación personalizado, pero no aparecía el entorno de ejecución seleccionado exacto.
La alternativa aprobada con el SDK implementó el modelo registrado en Studio con el
adaptador del curso y el entorno de ejecución exacto. Tanto la invocación del SDK como el HTTPS autenticado devolvieron
las mismas 60 predicciones reservadas. Las solicitudes con columnas faltantes y enteros demasiado grandes
se rechazaron con HTTP 424 y estado del modelo 400; no se contabilizaron como predicciones.

En ese conjunto reservado intacto, la exactitud fue del **71.67%**, frente a una **68.33%**
referencia de clase mayoritaria. La exhaustividad para la clase de muerte fue del **26.32%** (en 5 de 19 casos;);
la exhaustividad para la clase sin muerte fue del **92.68%** (en 38 de 41 casos). Se trata de filas y
métricas distintas de los resultados de validación cruzada anteriores. Solo se
recopilaron etiquetas de clase, por lo que no se calculó el AUC del conjunto reservado.

Se revisó la pestaña Test nativa después de la implementación. Una solicitud iniciada por el usuario
mostró **Failed to test model: Network Error**, por lo que la inferencia en el navegador sigue
sin verificar, pese a las comprobaciones satisfactorias del servicio. Esto no significa que la
implementación se haya realizado solo desde la interfaz de usuario ni que la interfaz haya funcionado de principio a fin. Consulte la lección 19 para ver los resultados distintos
del modelo entrenado con el SDK. Aún debe verificar su propia cuota, permisos, compatibilidad del entorno,
implementación, costos y limpieza; una comprobación
anterior no constituye una garantía ni una validación clínica.

## Tiempo de práctica

Complete la [tarea](assignment.md). Si no tiene acceso a la nube, entregue
un contrato de datos y un plan de configuración anotado en el que se indiquen explícitamente los pasos en vivo
que estén bloqueados; no invente capturas de pantalla ni métricas.

Para conocer más sobre el aprendizaje automático clásico, consulte el plan de estudios de clasificación de
[ML para principiantes de Microsoft](https://github.com/microsoft/ML-For-Beginners/tree/main/4-Classification).
. Complementa los conceptos de evaluación sin cambiar la plataforma de esta lección.

Para explorar otro tema opcional, consulte
[IA generativa para principiantes de Microsoft](https://github.com/microsoft/generative-ai-for-beginners).
Sus lecciones sobre aplicaciones de IA generativa no sustituyen este experimento clásico de Azure ML
Studio ni añaden requisitos a la tarea.

## Recorrido de la solución

Compare su configuración con la tabla y los parámetros del trabajo acotado en la
[lección 19](../19-Azure/README.md). Su referencia incluye comprobaciones locales de solicitudes
y un flujo de trabajo opcional y protegido de Azure. Que el algoritmo ganador o la
predicción sean distintos no significa, por sí solo, que haya un error.

Compruebe, en cambio, que el objetivo y las/características sean correctos, que el conjunto de prueba se haya mantenido aparte,
que las métricas sean finitas, que se haya registrado el linaje y que se haya verificado la limpieza. La falta de cuota
o un entrenamiento fallido deben documentarse con honestidad.

## Comprobación de conocimientos

1. ¿Por qué debe excluirse una medición de seguimiento de una predicción de referencia?
2. ¿Por qué un AUC de validación alto no demuestra utilidad clínica?

## Resumen del capítulo

Relacionó las decisiones sobre conjuntos de datos con el flujo de trabajo AutoML de Studio y aprendió a
distinguir un pequeño experimento educativo de un sistema operativo. En la
siguiente lección expresará esas mismas decisiones con el SDK v2 compatible.

[Cuestionario posterior a la lección](https://ff-quizzes.netlify.app/en/ds/quiz/35)

## Repaso y estudio autónomo

Fuentes consultadas el 11 de diciembre de 2026:

- [Configurar AutoML](https://learn.microsoft.com/azure/machine-learning/how-to-configure-auto-train?view=azureml-api-2).
- [Endpoints de MLflow administrados y formato de entrada](https://learn.microsoft.com/azure/machine-learning/how-to-deploy-mlflow-models-online-endpoints?view=azureml-api-2).
- [Autenticar endpoints en línea](https://learn.microsoft.com/azure/machine-learning/how-to-authenticate-online-endpoint?view=azureml-api-2).
- [Conjunto de datos de UCI y atribución](https://archive.ics.uci.edu/dataset/519/heart+failure+clinical+records).

Las capturas de pantalla antiguas del repositorio son ilustraciones históricas, no pruebas
del comportamiento actual de la interfaz. No se da a entender que Azure Container Instances vaya a retirarse;
este curso ahora elige endpoints administrados autenticados.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->