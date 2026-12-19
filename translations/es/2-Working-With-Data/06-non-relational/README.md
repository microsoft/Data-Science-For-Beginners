# Trabajo con datos: no relacionalesl Data

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/es/06-NoSQL.42a91ea0cd5769fe.webp)|
|:---:|
|Trabajar con datos NoSQL - _Apunte visual de [@nitya](https://twitter.com/nitya)_ |

## [Cuestionario previo a la lección](https://ff-quizzes.netlify.app/en/ds/quiz/10)

Los datos no se limitan a las bases de datos relacionales. Esta lección se centra en los datos no relacionales y cubrirá los fundamentos de las hojas de cálculo y NoSQL.

## Objetivos de aprendizaje y requisitos previos

Partiendo de la lección 05, compararemos libros de hojas de cálculo tabulares con documentos JSON, calcularemos beneficios mediante referencias a celdas y filtraremos campos de documentos. El ejercicio con hojas de cálculo requiere Excel o LibreOffice Calc. El ejercicio opcional local con Cosmos DB tiene requisitos específicos de cada plataforma que se indican más adelante y no requiere una suscripción a Azure.

## Hojas de cálculo

Las hojas de cálculo son una forma conocida de almacenar y explorar datos sin tener que configurar primero una base de datos. En esta lección aprenderás sus componentes básicos, fórmulas y funciones. Los ejemplos usan Microsoft Excel; otras aplicaciones de hojas de cálculo suelen ofrecer funciones similares con nombres distintos.

![Un libro de Microsoft Excel vacío con dos hojas de cálculo](../../../../translated_images/es/parts-of-spreadsheet.120711c82aa18a45.webp)

Una hoja de cálculo es un archivo al que se puede acceder desde el sistema de archivos de una computadora, dispositivo o sistema de archivos en la nube. El software puede estar basado en el navegador o ser una aplicación que debe instalarse en una computadora o descargarse como aplicación. En Excel, estos archivos también se denominan **libros** y se utilizará esta terminología durante el resto de la lección.

Un libro contiene una o más **hojas de cálculo**, cada una identificada por una pestaña. Una hoja de cálculo contiene **celdas**, que contienen valores o fórmulas. Una celda es la intersección de una fila y una columna: las columnas se identifican con letras y las filas con números. Por ejemplo, `B3` es la celda de la columna B, fila 3. Las celdas de encabezado describen el significado de los valores de una fila o columna.

Para practicar estos conceptos, usaremos el ejemplo de inventario incluido, distribuido originalmente a través de [Plantillas de Microsoft](https://templates.office.com/).

### Administrar un inventario 

El archivo de hoja de cálculo llamado "InventoryExample" es una hoja de cálculo con formato que contiene artículos de un inventario y tres hojas de cálculo, cuyas pestañas se llaman "Inventory List", "Inventory Pick List" y "Bin Lookup". La fila 4 de la hoja Inventory List es el encabezado, que describe el valor de cada celda de la columna de encabezado.

Abre una copia de `InventoryExample.xltm` en Excel con las **macros deshabilitadas**. El ejercicio de lectura de fórmulas no requiere VBA. En LibreOffice Calc, revisa las fórmulas, pero ten en cuenta que puede haber algunas diferencias de formato; ni cargar el archivo ni ver un valor almacenado en caché confirma que se haya recalculado.

![Una fórmula resaltada de una lista de inventario de ejemplo en Microsoft Excel](../../../../translated_images/es/formula-excel.ad1068c220892f5e.webp)

Hay casos en los que el valor de una celda depende de los valores de otras celdas. La hoja de cálculo Inventory List lleva un registro del costo de cada artículo del inventario, pero ¿qué ocurre si necesitamos conocer el valor de todo lo que hay en el inventario? [**Las fórmulas**](https://support.microsoft.com/en-us/office/overview-of-formulas-34519a4e-1e8d-4f4b-84d4-d642c4f63263) realizan operaciones con los datos de las celdas y se usan para calcular el costo del inventario en este ejemplo. Esta hoja de cálculo utiliza una fórmula en la columna Inventory Value para calcular el valor de cada artículo, multiplicando la cantidad bajo el encabezado QTY por sus costos en las celdas bajo el encabezado COST. Al hacer doble clic en una celda o resaltarla, se muestra la fórmula. Verás que las fórmulas empiezan con un signo igual, seguido del cálculo o la operación. 

![Una función resaltada de una lista de inventario de ejemplo en Microsoft Excel](../../../../translated_images/es/function-excel.be2ae4feddc10ca0.webp)

Para sumar la columna Inventory Value, usa la función [**SUM**](https://support.microsoft.com/en-us/office/sum-function-043e1c7d-7726-4e80-8f32-07b23e057f89). Una función es un cálculo con nombre; sus **argumentos** son los valores o rangos de celdas que utiliza. Por ejemplo, `=SUM(D5:D10)` suma los valores de las celdas D5 a D10. En el ejemplo de inventario, revisa la fórmula de `B3` para ver qué celdas de valor del inventario se incluyen en el total.

## NoSQL

NoSQL es un término general que abarca las distintas formas de almacenar datos no relacionales y puede interpretarse como "no SQL", "no relacional" o "no solo SQL". Estos tipos de sistemas de bases de datos pueden clasificarse en 4 categorías.

![Representación gráfica de un almacén de datos de clave-valor que muestra 4 claves numéricas únicas asociadas a 4 valores distintos](../../../../translated_images/es/kv-db.e8f2b75686bbdfcb.webp)
> Fuente: [Blog de Michał Białecki](https://www.michalbialecki.com/2018/03/18/azure-cosmos-db-key-value-database-cloud/)

[Clave-valor](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data#keyvalue-data-stores) Las bases de datos emparejan claves únicas, que son identificadores únicos asociados a un valor. Estos pares se almacenan mediante una [tabla hash](https://www.hackerearth.com/practice/data-structures/hash-tables/basics-of-hash-tables/tutorial/) con una función hash adecuada.


![Representación gráfica de un almacén de datos de grafos que muestra las relaciones entre personas, sus intereses y sus ubicaciones](../../../../translated_images/es/graph-db.d13629152f79a9da.webp)
> Fuente: [Microsoft](https://docs.microsoft.com/en-us/azure/cosmos-db/graph/graph-introduction#graph-database-by-example)

[Los grafos](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data#graph-data-stores) describen las relaciones entre los datos y se representan como una colección de nodos y aristas. Un nodo representa una entidad, algo que existe en el mundo real, como un estudiante o un extracto bancario. Las aristas representan la relación entre dos entidades. Cada nodo y arista tiene propiedades que proporcionan información adicional sobre ellos.

![Representación gráfica de un almacén de datos columnar que muestra una base de datos de clientes con dos familias de columnas llamadas Identity y Contact Info](../../../../translated_images/es/columnar-db.ffcfe73c3e9063a8.webp)

[Los almacenes de datos](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data#columnar-data-stores) columnares organizan los datos en columnas y filas, como una estructura de datos relacional, pero cada columna se divide en grupos llamados familias de columnas, donde todos los datos de una columna están relacionados y se pueden recuperar y modificar como una unidad. 


### Almacenes de datos de documentos con Azure Cosmos DB 

[Los almacenes de datos de](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data#document-data-stores) documentos se basan en el concepto de almacén de datos de clave-valor y están compuestos por una serie de campos y objetos. En esta sección exploraremos las bases de datos de documentos con el emulador de Cosmos DB. 

Azure Cosmos DB for NoSQL almacena documentos JSON y admite un lenguaje de consulta similar a SQL. `SELECT` y `WHERE` te resultará familiar por la [lección anterior](../05-relational-databases/README.md), pero no es el mismo dialecto de SQL ni el mismo modelo relacional. Por ejemplo, las uniones de Cosmos DB operan dentro de un elemento, no entre contenedores como las uniones relacionales entre tablas. Usaremos el emulador local de Cosmos DB para practicar la importación y las consultas de documentos.

Un documento es una colección de campos y valores de objeto, donde los campos describen lo que representa el valor del objeto. A continuación se muestra un ejemplo de documento.

```json
{
    "firstname": "Eva",
    "age": 44,
    "id": "8c74a315-aebf-4a16-bb38-2430a9896ce5",
    "_rid": "bHwDAPQz8s0BAAAAAAAAAA==",
    "_self": "dbs/bHwDAA==/colls/bHwDAPQz8s0=/docs/bHwDAPQz8s0BAAAAAAAAAA==/",
    "_etag": "\"00000000-0000-0000-9f95-010a691e01d7\"",
    "_attachments": "attachments/",
    "_ts": 1630544034
}
```

Los campos de interés de este documento son: `firstname`, `id`, y `age`. El resto de los campos con guiones bajos fueron generados por Cosmos DB.

#### Explorar datos con el emulador de Cosmos DB

Usa localmente el emulador de **Azure Cosmos DB for NoSQL** , no una cuenta de Azure de pago. La [guía de configuración oficial](https://learn.microsoft.com/en-us/azure/cosmos-db/how-to-develop-emulator) proporciona un instalador para Windows (Windows 10/de 64 bits, 11 o Windows Server 2019, instalación con permisos administrativos, al menos 2 GB de RAM y 10 GB de espacio en disco). Sigue esa guía para iniciar el emulador y abrir su Explorador de datos local. Instálalo únicamente en una máquina en la que tengas permiso para cambiar certificados y reglas del firewall.

Los usuarios de Linux/y macOS deben consultar las [variantes y limitaciones del emulador](https://learn.microsoft.com/en-us/azure/cosmos-db/emulator) y la [documentación del emulador para Linux](https://learn.microsoft.com/en-us/azure/cosmos-db/emulator-linux), en lugar de dar por sentado que los pasos para Windows funcionan sin cambios. Las variantes difieren en cuanto a plataformas y funciones compatibles. Sigue las instrucciones para importar certificados; no desactives la validación TLS. Estas instrucciones de origen se revisaron en diciembre de 2026; no se probó la interfaz del emulador durante esta actualización.

El emulador abre una ventana del navegador, donde la vista Explorer permite explorar documentos.

![La vista Explorer del emulador de Cosmos DB](../../../../translated_images/es/cosmosdb-emulator-explorer.a1c80b1347206fe2.webp)

Crea una base de datos local llamada `SampleDB` y un contenedor llamado `Persons` con la clave de partición `/id`. Un contenedor almacena documentos. Para que los resultados sean reproducibles, usa los seis registros de `PersonsData.json`, **en lugar de** un conjunto de datos “Start with Sample” que depende de la versión. Con **New Item**, pega un objeto a la vez y añade una cadena única `id` (`"person-1"` a `"person-6"`), luego guárdalo. No copies el arreglo JSON externo en un único elemento. Si usas una interfaz para cargar datos en bloque, verifica que importe seis documentos distintos y genere o conserve identificadores de cadena únicos.

![Explorar datos de ejemplo en el emulador de Cosmos DB](../../../../translated_images/es/cosmosdb-emulator-persons.bf640586a7077c89.webp)

#### Consultar datos de documentos con el emulador de Cosmos DB

También podemos consultar los datos de ejemplo haciendo clic en el nuevo botón SQL Query (el segundo botón desde la izquierda).

`SELECT * FROM c` devuelve todos los documentos del contenedor. Añadamos una cláusula where y busquemos a todas las personas menores de 40 años.

`SELECT * FROM c where c.age < 40`

 ![Ejecutar una consulta SELECT sobre datos de ejemplo en el emulador de Cosmos DB para encontrar documentos cuyo campo de edad tenga un valor inferior a 40](../../../../translated_images/es/cosmosdb-emulator-persons-query.6905ebb497e3cd04.webp)

Con las seis personas incluidas, la consulta devuelve **cuatro** documentos: Christophe, Prema, Arthur y Zoe. La captura de pantalla anterior muestra otro conjunto de datos; los resultados deben corresponder a los registros incluidos.

#### JSON y documentos

JSON representa objetos, arreglos y valores primitivos. El `PersonsData.json` archivo contiene los seis objetos usados anteriormente. Confirma que los identificadores sean cadenas únicas y comprueba la clave de partición antes de importar; una respuesta JSON no es automáticamente un elemento válido de la base de datos.

Puede que sea necesario preparar la respuesta JSON de una API antes de convertirla en un elemento de base de datos: comprueba su estructura, identificador, clave de partición y campos reservados. El ejemplo histórico a continuación representa un tuit recuperado de la cuenta de Twitter de Microsoft y almacenado como documento.

```json
{
    "created_at": "2021-08-31T19:03:01.000Z",
    "id": "1432780985872142341",
    "text": "Blank slate. Like this tweet if you’ve ever painted in Microsoft Paint before. https://t.co/cFeEs8eOPK",
    "_rid": "dhAmAIUsA4oHAAAAAAAAAA==",
    "_self": "dbs/dhAmAA==/colls/dhAmAIUsA4o=/docs/dhAmAIUsA4oHAAAAAAAAAA==/",
    "_etag": "\"00000000-0000-0000-9f84-a0958ad901d7\"",
    "_attachments": "attachments/",
    "_ts": 1630537000
}
```

Los campos de interés de este documento son: `created_at`, `id`, y `text`.

Esta es una **captura histórica de Twitter de 2021**, , no una instrucción para llamar a la API de X/Twitter actual. No se necesita una cuenta de API. Al importar los objetos de tuits proporcionados, conserva sus valores de cadena `id`, `text` y `created_at`; omite los campos generados por Cosmos `_rid`, `_self`, `_etag`, `_attachments` y `_ts` . El emulador genera sus propios metadatos.

## 🚀 Desafío


Usa los diez registros históricos de `TwitterData.json` en un contenedor independiente:

1. Crea una copia de trabajo independiente del archivo JSON. Para cada objeto, conserva `id`, `text` y `created_at`; elimina los campos generados por Cosmos indicados anteriormente.
1. Selecciona **New Container**, elige la base de datos existente `SampleDB` y asigna un nombre al contenedor `Tweets`.
1. Establece la clave de partición en `/id`. Confirma que estás usando el **emulador local**, y no una cuenta de Azure con cargos.
1. Abre `Tweets` y usa **Upload Item** para importar tu copia depurada. Si tu variante del emulador no permite la carga en bloque, usa **New Item** para cada objeto.
1. Ejecuta `SELECT * FROM c` y verifica que haya **diez elementos distintos**, cada uno con su cadena única original `id`. No guardes el arreglo externo como un único elemento.

Prueba a ejecutar algunas consultas select para encontrar los documentos que contienen Microsoft en el campo de texto. Sugerencia: intenta usar la palabra clave [LIKE](https://docs.microsoft.com/en-us/azure/cosmos-db/sql/sql-query-keywords#using-like-with-the--wildcard-character)

Consulta de referencia: `SELECT c.id, c.text FROM c WHERE c.text LIKE '%Microsoft%'`. Respeta las mayúsculas y minúsculas que se muestran aquí: seis de los diez objetos de tuits proporcionados contienen `Microsoft`. Si el emulador no está disponible, puedes inspeccionar el JSON y aplicar un filtro Python equivalente (`'Microsoft' in item['text']`) para entender los datos, pero esto **no valida** la ejecución de consultas de Cosmos.

### Validación opcional en tiempo de ejecución

El ayudante de mantenimiento [`validate_cosmos.py`](../../../../2-Working-With-Data/tests/validate_cosmos.py) realiza estas importaciones y consultas en un punto de conexión **NoSQL** que ya esté en ejecución. En el modo emulador, crea una base de datos de validación con un nombre único, comprueba las claves de partición y los recorridos de ida y vuelta de los documentos y, luego, elimina únicamente esa base de datos. También comprueba que se rechace un elemento duplicado con HTTP 409 y una consulta mal formada con HTTP 400. No instala un emulador, aprovisiona una cuenta de Azure ni valida la interfaz del Explorador de datos. `/id` Desde la raíz del repositorio, instala las dependencias opcionales en un entorno aislado:

Antes de ejecutarlo, proporciona

```shell
python -m pip install -r 2-Working-With-Data/tests/requirements-cosmos.txt
python 2-Working-With-Data/tests/validate_cosmos.py --run
```

de forma privada mediante tu entorno y establece `COSMOS_KEY` como el punto de conexión HTTPS de tu emulador `COSMOS_ENDPOINT` el valor predeterminado es (. Sigue las instrucciones oficiales para importar certificados; `https://localhost:8081/`)puede apuntar a un paquete de certificados PEM de confianza. Nunca desactives la verificación TLS ni confirmes claves en el repositorio. Los recuentos esperados son `COSMOS_CA_BUNDLE` 6 personas, 4 menores de 40 años, 10 tuits y 6 coincidencias de Microsoft que distinguen entre mayúsculas y minúsculas **. Si faltan dependencias o configuración, el resultado indica una comprobación bloqueada, no aprobada.**. Missing dependencies or configuration report a blocked check, not a pass.

Las pruebas en la nube son una ruta independiente para mantenedores, autorizada explícitamente, y utilizan **autenticación sin clave de Microsoft Entra**, no `COSMOS_KEY`. Un mantenedor autorizado primero debe preparar una cuenta específica de `dsbeg-validate-*` NoSQL, una `dsbeg-validation-*` base de datos y contenedores vacíos `Persons`/`Tweets` con clave de partición `/id` a través de las API de administración de Azure. Los permisos del plano de datos de Entra no reemplazan los permisos de administración necesarios para crear bases de datos y contenedores. Usa la [guía nativa sobre roles del plano de datos de Cosmos DB](https://learn.microsoft.com/en-us/azure/cosmos-db/how-to-connect-role-based-access-control), limitando el rol integrado de Colaborador de datos a esa base de datos específica.

Después de confirmar la identidad de la CLI con la sesión iniciada y la suscripción, proporciona el punto de conexión de forma privada y ejecuta:

```shell
python 2-Working-With-Data/tests/validate_cosmos.py --run --allow-cloud --entra --subscription "<verified-subscription>" --database "<dedicated-database>" --report "<report-path>"
```

En este modo, el asistente solo importa y consulta datos; no crea ni elimina la base de datos preparada. El propietario del recurso debe eliminar el grupo de recursos dedicado/en una `finally` ruta de limpieza y verificar de forma independiente que ya no esté presente, incluso si falla la validación. Un informe de API satisfactorio no certifica que se haya realizado la limpieza. Nunca concedas permisos para toda la suscripción para esta comprobación.

Las pruebas en la nube pueden generar cargos, y sus resultados no demuestran que el emulador local o su interfaz de usuario funcionen. Las solicitudes de incorporación de cambios habituales no deben aprovisionar recursos en la nube ni recibir credenciales de Azure. Pueden ejecutar las pruebas de aislamiento y de fixtures de la biblioteca estándar con `python -m unittest discover -s 2-Working-With-Data/tests -p test_cosmos.py -v`.

## [Cuestionario posterior a la lección](https://ff-quizzes.netlify.app/en/ds/quiz/11)



## Repaso y estudio autónomo

- Esta hoja de cálculo incluye algunas características y opciones de formato adicionales que no se tratan en esta lección. Microsoft tiene una [amplia biblioteca de documentación y videos](https://support.microsoft.com/excel) sobre Excel, por si te interesa aprender más.

- Esta documentación de arquitectura detalla las características de los distintos tipos de datos no relacionales: [Datos no relacionales y NoSQL](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data)

- Cosmos DB es una base de datos no relacional en la nube que también puede almacenar los distintos tipos de NoSQL mencionados en esta lección. Obtén más información sobre estos tipos en este [módulo de Microsoft Learn sobre Cosmos DB](https://docs.microsoft.com/en-us/learn/paths/work-with-nosql-data-in-azure-cosmos-db/)

## Tarea

[Ganancias de Soda](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->