# Visualización de datos de aeropuertos

Se te ha proporcionado una [base de datos](https://raw.githubusercontent.com/Microsoft/Data-Science-For-Beginners/main/2-Working-With-Data/05-relational-databases/airports.db) basada en [SQLite](https://sqlite.org/index.html) que contiene información sobre aeropuertos. El esquema se muestra a continuación. Usarás la [extensión de SQLite](https://marketplace.visualstudio.com/items?itemName=alexcvzz.vscode-sqlite&WT.mc_id=academic-77958-bethanycheum) en [Visual Studio Code](https://code.visualstudio.com?WT.mc_id=academic-77958-bethanycheum) para mostrar información sobre los aeropuertos de distintas ciudades.

## Instrucciones

Para empezar la tarea, tendrás que realizar un par de pasos. Tendrás que instalar algunas herramientas y descargar la base de datos de ejemplo.

### Configura tu sistema

Puedes usar Visual Studio Code y la extensión de SQLite para interactuar con la base de datos.

1. Ve a [code.visualstudio.com](https://code.visualstudio.com?WT.mc_id=academic-77958-bethanycheum) y sigue las instrucciones para instalar Visual Studio Code
1. Instala la [extensión de SQLite](https://marketplace.visualstudio.com/items?itemName=alexcvzz.vscode-sqlite&WT.mc_id=academic-77958-bethanycheum) siguiendo las instrucciones de la página de Marketplace

### Descarga y abre la base de datos

A continuación, descargarás y abrirás la base de datos.

1. Descarga el [archivo de base de datos de GitHub](https://raw.githubusercontent.com/Microsoft/Data-Science-For-Beginners/main/2-Working-With-Data/05-relational-databases/airports.db) y guárdalo en un directorio
1. Abre Visual Studio Code
1. Abre la base de datos en la extensión de SQLite seleccionando **Ctl-Shift-P** (o **Cmd-Shift-P** en Mac) y escribiendo `SQLite: Open database`
1. Selecciona **Elegir base de datos desde archivo** y abre el archivo **airports.db** que descargaste anteriormente
1. Después de abrir la base de datos (no verás ningún cambio en la pantalla), crea una nueva ventana de consulta seleccionando **Ctl-Shift-P** (o **Cmd-Shift-P** en Mac) y escribiendo `SQLite: New query`

Una vez abierta, puedes usar la nueva ventana de consulta para ejecutar sentencias SQL en la base de datos. Puedes usar el comando **Ctl-Shift-Q** (o **Cmd-Shift-Q** en Mac) para ejecutar consultas en la base de datos.

> [!NOTE] 
> Para obtener más información sobre la extensión de SQLite, puedes consultar la [documentación](https://marketplace.visualstudio.com/items?itemName=alexcvzz.vscode-sqlite&WT.mc_id=academic-77958-bethanycheum)

## Esquema de la base de datos

El esquema de una base de datos es el diseño y la estructura de sus tablas. La base de datos **airports** tiene dos tablas, `cities`, que contiene una lista de ciudades del Reino Unido e Irlanda, y `airports`, que contiene la lista de todos los aeropuertos. Como algunas ciudades pueden tener varios aeropuertos, se crearon dos tablas para almacenar la información. En este ejercicio usarás uniones para mostrar información de distintas ciudades.

| Ciudades           |
| ---------------- |
| id (PK, entero) |
| ciudad (texto)      |
| país (texto)   |

| Aeropuertos                         |
| -------------------------------- |
| id (PK, entero)                 |
| nombre (texto)                      |
| código (texto)                      |
| city_id (FK a id en **Cities**) |

## Tarea

Crea consultas que devuelvan la siguiente información:

1. todos los nombres de ciudades de la tabla `Cities` tabla
1. todas las ciudades de Irlanda de la tabla `Cities` tabla
1. todos los nombres de aeropuertos junto con su ciudad y país
1. todos los aeropuertos de Londres, Reino Unido

## Criterios de evaluación

| Sobresaliente | Adecuado | Necesita mejorar |
| --------- | -------- | ----------------- |
| Cuatro consultas ejecutables y de solo lectura devuelven las columnas solicitadas y las filas correctas; explica los aeropuertos sin coincidencia | Funcionan al menos tres consultas, pero las uniones o la interpretación necesitan aclaraciones | Menos de tres consultas correctas o una unión sin una clave coincidente |

## Consultas de referencia y comprobaciones

El repositorio ya incluye `airports.db`; no hace falta descargar nada después de clonar. Un editor compatible con SQLite o la biblioteca estándar de Python `sqlite3` pueden consultarla localmente. No edites la base de datos para que coincidan los recuentos.

```sql
SELECT city FROM cities ORDER BY city;
SELECT city FROM cities WHERE country = 'Ireland' ORDER BY city;
SELECT airports.name, cities.city, cities.country
FROM airports INNER JOIN cities ON airports.city_id = cities.id
ORDER BY airports.name;
SELECT airports.name, airports.code
FROM airports INNER JOIN cities ON airports.city_id = cities.id
WHERE cities.city = 'London' AND cities.country = 'United Kingdom'
ORDER BY airports.name;
```

Para la versión incluida, se esperan **170**, **16**, **180** y **6** filas, respectivamente. Hay 181 aeropuertos, pero uno no tiene una ciudad correspondiente; una unión interna lo excluye. Encuéntralo con una `LEFT JOIN` y `WHERE cities.id IS NULL`. Una unión también puede aumentar el número de filas cuando las claves no son únicas, así que inspecciona siempre las claves en lugar de suponer que las tablas tienen el mismo tamaño.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->