# Validación del curso en inglés

El curso incluye ejemplos de referencia ejecutables, ejercicios para estudiantes deliberadamente incompletos
y actividades que requieren un navegador, una hoja de cálculo, R o una cuenta de Azure.
Estos requieren comprobaciones diferentes. Que la importación de Python o la compilación de JavaScript se realicen correctamente no
demuestra que todas las lecciones funcionen.

Sigue [INSTALLATION.md](INSTALLATION.md) primero. Usa un entorno de Python aislado
y el perfil de dependencias incluido en el repositorio. El perfil local es independiente del perfil del SDK de
[Azure Machine Learning](../../5-Data-Science-In-Cloud/19-Azure/requirements.txt).
La ruta de nube sigue siendo aprendizaje automático clásico con datos tabulares en Azure ML Studio
y SDK v2, no una migración a otra plataforma de IA.

## Alcance exclusivo en inglés

`scripts/english-manifest.json` identifica la lección en inglés y los archivos fuente de
entrega. `scripts/python-assets.json` clasifica los notebooks según su función y sus requisitos de
ejecución. Incluye el catálogo de cuestionarios en inglés creado para el curso debajo de
`quiz-app/src/assets/translations/en`; excluye todos los catálogos en otros idiomas,
la raíz/los árboles de traducción anidados y los directorios `translated_images`.
generados `artifacts` se excluyen para que los resultados de validación locales
no se cuenten como contenido fuente del curso.

No completes los TODO de los estudiantes solo para obtener una ejecución satisfactoria. No repares el
formulario HTML deliberadamente defectuoso de la tarea de preparación como si fuera la
solución de referencia. No modifiques las secciones de traducción generadas en los archivos de la raíz.
Al agregar un recurso en inglés, actualiza su inventario y las comprobaciones de aceptación.

## Ejemplos locales de Python

Desde la raíz del repositorio:

```console
python -m pip install -r requirements.txt
python -m pip check
python -m unittest discover -s scripts -p "test_*.py" -v
```

Las pruebas de ejemplo ejecutan scripts desde la raíz del repositorio, su propio directorio
y un directorio ajeno; comprueban resultados significativos y seis archivos PNG
reales. También cubren la salida redirigida de Windows y los modos
interactivo/y no interactivo del flujo de trabajo de aves. Los archivos generados permanecen en un directorio temporal.

El perfil fijado se resolvió en Windows/Python 3.13; las dependencias exclusivas de Windows
están marcadas como tales. CI lo instala en entornos Linux y Windows nuevos
para la línea de base de enseñanza exacta de CPython 3.13.5 y las versiones de mantenimiento actuales de/3.13
y 3.12. La línea de base anterior no es una recomendación de actualización de seguridad; consulta
[INSTALLATION.md](INSTALLATION.md). Registra la versión real del intérprete y el
resultado de cada trabajo en lugar de inferir compatibilidad a partir de otra ejecución local.
`requirements.in` documenta los rangos de dependencias directas; los responsables del mantenimiento deben resolver
y probar los cambios deliberadamente, en lugar de quitar las restricciones de versión de todo el entorno para corregir
un paquete. Este perfil de enseñanza fija pandas 2.3. Un trabajo de compatibilidad separado en Linux/con CPython 3.13.5
actualiza solo pandas a la versión 3.x actual y ejecuta las mismas comprobaciones
sin cambiar el archivo de bloqueo de enseñanza. Informa por separado la versión real de
pandas y el resultado de ese trabajo.

## Notebooks con kernel nuevo

Primero valida la estructura e informa la función de cada recurso:

```console
python scripts/validate_notebooks.py
```

Ejecuta los notebooks locales de referencia de Python revisados:

```console
python scripts/validate_notebooks.py --execute --output-dir <absolute-directory-outside-the-repository>
```

Usa `--only <path-fragment>` para volver a ejecutar un subconjunto específico. El ejecutor usa el kernel de este intérprete,
no un kernel de Jupyter cualquiera instalado por el usuario. Copia los recursos de apoyo a un directorio temporal, ejecuta
desde la ubicación declarada de cada notebook, limita el tiempo de ejecución de las celdas y escribe los notebooks ejecutados además de
fuera del repositorio. No escribe los resultados de ejecución en los archivos fuente de las lecciones. `notebook-results.json`
fuera del repositorio. No escribe los resultados de ejecución en los archivos fuente de las lecciones.

Los errores inesperados hacen que la ejecución falle. La excepción didáctica deliberada de la lección de preparación de datos
se identifica por celda y tipo de excepción; no es permiso para
permitir todos los errores. Las celdas de shell de/instalación se rechazan en la ruta de ejecución local. Instala las dependencias antes de ejecutar el análisis.
Instala las dependencias antes de ejecutar el análisis.

Informa **aprobado**, **fallido**, **bloqueado**, **ejercicio intencional**, o
**aprobación estructural** con precisión. Una aprobación estructural no constituye evidencia de ejecución.
Las entradas de notebooks de nube y R permanecen bloqueadas en el ejecutor de Python hasta que se realicen sus
comprobaciones independientes. `--require-all` devuelve un resultado de fallo si una entrada de referencia sigue bloqueada; el comando local habitual comprueba deliberadamente solo su
alcance local declarado.
alcance local declarado.

## Gráficos, R, bases de datos y tareas

Después de ejecutar un notebook de gráficos, inspecciona los gráficos además del estado de salida:
las unidades, las etiquetas, la agregación, las leyendas, las advertencias sobre grupos poco numerosos y las conclusiones deben
coincidir con los datos. Que una imagen no esté vacía no demuestra que un gráfico sea correcto.

Sigue la [guía de R en inglés](3-Data-Visualization/R/README.md) en un entorno real de R
. Los resultados de Python y las imágenes históricas no validan el código R. Ejecuta
los ejemplos que no requieren instalación con `Rscript --vanilla`y luego inspecciona los gráficos generados.

Valida los ejemplos de SQL con datos de prueba locales nuevos y la base de datos de aeropuertos suministrada,
incluidos los recuentos de uniones esperados. Los ejercicios de hojas de cálculo requieren una aplicación real
de hojas de cálculo o un motor de cálculo compatible; la integridad del ZIP no
demuestra que las fórmulas o los gráficos sean correctos. No habilites las macros del libro
solo para inspeccionar una lección de fórmulas. Sigue la rúbrica de cada tarea para el análisis abierto
en lugar de exigir conclusiones idénticas a las de los estudiantes.

### Recalcular y representar hojas de cálculo

La comprobación repetible de hojas de cálculo requiere LibreOffice Calc y las herramientas
Poppler (`pdftotext` instaladas `pdftoppm`). Usa copias desechables del libro financiero de la
lección 6 y del libro de comunicación de la lección 16:

```console
python -m unittest discover -s 2-Working-With-Data/tests -p "test_spreadsheets.py" -v
python 2-Working-With-Data/tests/validate_spreadsheets.py
```

El ejecutor elimina las respuestas en caché de las fórmulas, pide a Calc que vuelva a calcularlas y comprueba
los cálculos de beneficio bruto y promedio. Cambia los valores de entrada en copias independientes para verificar que las fórmulas y las series de gráficos se actualicen. También representa los
gráficos de comunicación en PDF y PNG y comprueba las etiquetas esperadas de los gráficos.
Los informes y los libros desechables se guardan en
; los hashes de los libros fuente
`2-Working-With-Data/tests/artifacts/spreadsheets-<run-id>`deben permanecer sin cambios.
deben permanecer sin cambios.

Si falta un motor, se devuelve el código de salida 2 y queda **bloqueado**, en lugar de aprobado. Una aprobación de Calc sin interfaz gráfica demuestra compatibilidad en los cálculos y la representación, no el comportamiento de la interfaz de
Microsoft Excel. Registra por separado una demostración en Excel para introducir fórmulas,
cambiar los datos de los gráficos y observar los valores y las etiquetas resultantes.
cambiar los datos de los gráficos y observar los valores y las etiquetas resultantes.

### Cosmos DB para NoSQL

El perfil opcional de Cosmos es independiente del entorno local de Python:

```console
python -m pip install -r 2-Working-With-Data/tests/requirements-cosmos.txt
python -m unittest discover -s 2-Working-With-Data/tests -p "test_cosmos.py" -v
```

Estas pruebas unitarias comprueban los datos de prueba, las restricciones de los endpoints, la propiedad de la limpieza y
el manejo de errores sin conectarse a un servicio. No demuestran que funcione un
emulador o una cuenta de Azure.

Para un emulador local existente, configura `COSMOS_KEY` de forma privada y confía en su
certificado mediante `COSMOS_CA_BUNDLE` cuando sea necesario. No desactives la verificación
de TLS. El endpoint predeterminado es `https://localhost:8081/`:

```console
python 2-Working-With-Data/tests/validate_cosmos.py --run --report <artifact-directory>/cosmos.json
```

Las pruebas en Azure activo también requieren una
`dsbeg-validate-*` cuenta dedicada autorizada explícitamente, una `dsbeg-validation-*` base de datos `Persons` y
`Tweets` contenedores con clave de partición `/id`. Aprovisiónalos mediante las API
de administración, usa los permisos mínimos y limitados del plano de datos y configura `COSMOS_ENDPOINT`
de forma privada el endpoint HTTPS de esa cuenta. Sustituye los marcadores de posición de abajo
por la suscripción y la base de datos de prueba verificadas:

```console
python 2-Working-With-Data/tests/validate_cosmos.py --run --allow-cloud --entra --subscription <subscription-id> --database <database-id> --report <artifact-directory>/cosmos.json
```

El ejecutor comprueba seis personas, cuatro menores de 40 años, diez tuits y seis
coincidencias de Microsoft que distinguen mayúsculas de minúsculas. Exige HTTP 409 para un elemento duplicado
y HTTP 400 para una consulta mal formada, y verifica que los archivos de datos de prueba
no hayan cambiado. Los informes excluyen las credenciales y el texto sin procesar de errores del proveedor.

El asistente de nube no aprovisiona ni elimina la cuenta preparada ni la/base de datos:
el propietario autorizado del grupo de recursos debe eliminar esos recursos de prueba y verificar
la limpieza, incluso si se produce un fallo. La ruta del emulador local elimina solo su propia
base de datos temporal. Las dependencias faltantes o las opciones de activación explícita están **bloqueadas**, y no
aprobadas. La evidencia del SDK NoSQL en vivo no es evidencia de la interfaz del emulador.

## Cuestionarios en inglés, sitio web y PDF

Instala las dependencias de la raíz y de los cuestionarios desde sus respectivos archivos de bloqueo:

```console
npm ci
npm --prefix quiz-app ci
npm --prefix quiz-app test
npm --prefix quiz-app run build
npm run test:pdf
npm run convert
```

Usa los comandos de validación en inglés indicados en la raíz `package.json` para las comprobaciones de
catálogo, enlaces locales y navegador. Ejecuta las comprobaciones de lint,/compilación y comportamiento del grafo
de la lección 13 en sus directorios de solución inicial/y de referencia. Que una solución inicial no tenga aristas
antes de completar el ejercicio es intencional; no lo es que una solución de referencia asigne
una arista al carácter incorrecto.

Para cambios en Markdown, ejecuta:

```console
npm run test:markdown
npm run validate:markdown
```

La comprobación de calidad usa el inventario en inglés e incluye también el de la raíz
`AGENTS.md`. Comprueba la estructura de encabezados, los bloques de código con etiquetas y delimitadores de cierre,
las columnas de las tablas, el espaciado necesario para bloques legibles, los enlaces vacíos y los
destinos locales/y los anclajes. Los bloques de traducción generados se excluyen sin alterar
los números de línea fuente informados. Aún es necesaria una revisión humana para evaluar el
sentido de una explicación, la descripción accesible de un gráfico o una afirmación científica;
un linter no puede establecer la exactitud factual.

El conjunto de pruebas de Python introductorio también ejecuta los tres ejemplos revisados
en `study_guide.md` independientemente y comprueba sus cálculos y el comportamiento con entradas vacías.
No ejecuta comandos arbitrarios de shell copiados de Markdown.

La aceptación en el navegador incluye el primer y el último cuestionario en inglés, los ID no válidos,
la puntuación/y la finalización, la recarga directa y la base de implementación documentada. Las comprobaciones del sitio web
incluyen la navegación y algunas imágenes locales representativas. Conserva el comportamiento en otros idiomas
sin modificar su contenido generado.

La aceptación del PDF debe comprobar los 20 capítulos, texto e imágenes representativos
y los destinos de los enlaces, no solo una `%PDF-` firma. Los enlaces de un PDF distribuido
no deben exponer la ruta local del repositorio de un desarrollador. Los PDF generados y las compilaciones de prueba aisladas
no son cambios en los archivos fuente; no los confirmes. El archivo existente bajo control de versiones
`quiz-app/dist` es una excepción deliberada: vuelve a generarlo a partir del código fuente definitivo
con `npm --prefix quiz-app run build`y nunca copies un paquete de otra rama.

## Comprobación en vivo de Azure Machine Learning

Ejecuta las [pruebas sin conexión de la lección 19](5-Data-Science-In-Cloud/19-Azure/README.md)
antes de solicitar un trabajo en la nube. Construyen entidades reales del SDK sin acceso a la red
y validan el esquema de origen, la división determinista y la carga útil de puntuación.
No **demuestran** los permisos de Azure, el entrenamiento, el registro del modelo ni la inferencia.

Para la aceptación en vivo, selecciona explícitamente la suscripción, el área de trabajo, el/grupo de
recursos y la región; luego verifica los permisos, la cuota, la disponibilidad de SKU y un presupuesto.
Usa una ejecución de prueba única y etiquetada; cero nodos de entrenamiento como mínimo, uno como máximo;
pruebas de AutoML y tiempo de ejecución limitados; e inferencia HTTPS autenticada opcional de corta duración.
Nunca reutilices el endpoint de otra persona ni debilites las políticas de la organización para lograr que una
prueba pase.

Registra los hashes del código fuente y los derivados, los del conjunto de datos,/el modelo,/las versiones del entorno, los ID de los trabajos/principal y secundarios,
las métricas de evaluación finitas, la forma de la respuesta de puntuación y el comportamiento esperado ante entradas mal formadas.
Las predicciones no son etiquetas garantizadas ni consejos clínicos. Prueba
el flujo actual de Studio por separado de la orquestación del SDK.

El adaptador de puntuación de la lección se ejecuta en un entorno remoto revisado y versionado,
no en el entorno local del SDK. Verifica las predicciones válidas y una solicitud mal formada
contra el adaptador realmente implementado. La respuesta de rechazo esperada es HTTP 400/422,
o HTTP 424, con el encabezado de error del modelo que identifica 400/o 422. Un fallo de autenticación, una excepción de análisis del SDK
o un HTTP 404 después de la eliminación no demuestra que el contrato de entrada funcione.
Captura la respuesta antes de la limpieza y registra el hash exacto del código fuente de puntuación para que una corrección local posterior
no se confunda con una aprobación en vivo.

Cancela los trabajos sin terminar, elimina solo los recursos de prueba autorizados
y verifica la limpieza. El almacenamiento, las imágenes y los registros pueden seguir generando cargos después de que se detenga el proceso de cómputo.
Elimina un grupo de recursos completo solo si se dedicó explícitamente a esta
ejecución y se aprobó su eliminación. Un objetivo de gasto no es un límite de facturación
aplicado por Azure.

## Automatización de solicitudes de incorporación de cambios

El flujo de trabajo del plan de estudios en inglés se ejecuta ante cambios en las lecciones en inglés, los datos de apoyo,
los ejemplos, el código de entrega y sus propias comprobaciones. Se excluyen las rutas que solo contienen traducciones,
y se incluye explícitamente el catálogo de cuestionarios en inglés creado para el curso.

El flujo de trabajo comprueba Markdown y los enlaces locales, los cuestionarios, el comportamiento del navegador, las interacciones
con grafos, la entrega en PDF, los ejemplos de Python y los notebooks con kernel nuevo. Trabajos separados
prueban R y los contratos del SDK de Azure sin conexión. El trabajo del SDK instala y
comprueba los perfiles independientes de ML y Cosmos, y ejecuta las pruebas de datos de prueba
y aislamiento de Cosmos sin autenticación. Un trabajo Linux con bloqueo de dependencias/y Python 3.13
instala el motor real de hojas de cálculo y conserva la evidencia de recálculo y representación,
incluidos los informes de las ejecuciones fallidas.

Las pruebas del contrato del flujo de trabajo y actionlint con checksums fijados comprueban la propia automatización.
Las acciones usan revisiones inmutables, checkout no conserva credenciales
y los permisos de las solicitudes de incorporación de cambios son de solo lectura. Las ejecuciones habituales de solicitudes de incorporación de cambios no reciben credenciales de Azure
ni crean recursos de nube de pago. Las pruebas en Azure activo y las demostraciones autenticadas
en el portal siguen siendo comprobaciones de aceptación autorizadas por separado.

## Evidencia de finalización

Registra las versiones del intérprete,/Node,/R,/el navegador y/el SDK, los comandos exactos, los resultados, las aserciones significativas
y los impedimentos pendientes en la solicitud de incorporación de cambios o en el informe de validación.
No confirmes credenciales, URL privadas de paquetes, configuraciones específicas de una suscripción,
resultados de ejecución de notebooks ni conjuntos de datos generados/ni modelos.

Las 20 lecciones deben tener un resultado práctico revisado y un estado de validación explícito.
Las comprobaciones no disponibles de R, hojas de cálculo, Studio o nube activa siguen siendo impedimentos visibles
para afirmar que el curso está «totalmente operativo», incluso cuando CI local se complete correctamente.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->