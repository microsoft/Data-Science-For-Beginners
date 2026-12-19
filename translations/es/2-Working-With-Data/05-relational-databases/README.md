# Trabajar con datos: bases de datotabases

|![ Sketchnote bs [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/es/05-RelationalData.af50f5a3e50f7456.webp)|
|:---:|
| Trabajar con datos: bases de datos - _Apunte visual de [@nitya](https://twitter.com/nitya)_ |

Es probable que hayas usado una hoja de cálculo para almacenar información. Tenías un conjunto de filas y columnas, donde las filas contenían la información (o los datos), y las columnas describían la información (a veces llamada metadatos). Una base de datos relacional se basa en este principio fundamental de columnas y filas en tablas, lo que permite distribuir la información entre varias tablas. Esto permite trabajar con datos más complejos, evitar la duplicación y tener flexibilidad en la forma de explorar los datos. Exploremos los conceptos de una base de datos relacional.

## [Cuestionario previo a la lección](https://ff-quizzes.netlify.app/en/ds/quiz/8)

## Todo empieza con las tablas

Una base de datos relacional tiene como elemento central las tablas. Al igual que una hoja de cálculo, una tabla es un conjunto de columnas y filas. La fila contiene los datos o la información con la que queremos trabajar, como el nombre de una ciudad o la cantidad de lluvia. Las columnas describen los datos que almacenan.

Empecemos nuestra exploración creando una tabla para almacenar información sobre ciudades. Podríamos empezar con su nombre y país. Podrías almacenarla en una tabla de la siguiente manera:

| Ciudad     | País       |
| -------- | ------------- |
| Tokio    | Japón         |
| Atlanta  | Estados Unidos |
| Auckland | Nueva Zelanda   |

Observa que los nombres de las columnas **Ciudad** y **País** describen los datos que se almacenan, y cada fila contiene información sobre una ciudad.

## Las limitaciones de usar una sola tabla

Es probable que la tabla anterior te resulte bastante familiar. Empecemos a añadir algunos datos a nuestra creciente base de datos: las precipitaciones anuales (en milímetros). Nos centraremos en los años 2018, 2019 y 2020. Si añadiéramos los datos de Tokio, podría verse así:

| Ciudad  | País | Año | Cantidad |
| ----- | ------- | ---- | ------ |
| Tokio | Japón   | 2020 | 1690   |
| Tokio | Japón   | 2019 | 1874   |
| Tokio | Japón   | 2018 | 1445   |

¿Qué observas en nuestra tabla? Quizá notes que estamos repitiendo el nombre y el país de la ciudad una y otra vez. Eso podría ocupar bastante espacio de almacenamiento y, en gran medida, no hace falta tener varias copias. Al fin y al cabo, Tokio solo tiene un nombre que nos interesa.

Bien, probemos otra cosa. Añadamos nuevas columnas para cada año:

| Ciudad     | País       | 2018 | 2019 | 2020 |
| -------- | ------------- | ---- | ---- | ---- |
| Tokio    | Japón         | 1445 | 1874 | 1690 |
| Atlanta  | Estados Unidos | 1779 | 1111 | 1683 |
| Auckland | Nueva Zelanda   | 1386 | 942  | 1176 |

Aunque esto evita la duplicación de filas, plantea otros problemas. Tendríamos que modificar la estructura de nuestra tabla cada vez que hubiera un año nuevo. Además, a medida que crezcan nuestros datos, tener los años como columnas hará más difícil recuperar y calcular valores.

Por eso necesitamos varias tablas y relaciones. Al dividir los datos, podemos evitar la duplicación y tener más flexibilidad para trabajar con ellos.

## Los conceptos de las relaciones

Volvamos a nuestros datos y determinemos cómo queremos dividirlos. Sabemos que queremos almacenar el nombre y el país de nuestras ciudades, así que probablemente convenga hacerlo en una tabla.

| Ciudad     | País       |
| -------- | ------------- |
| Tokio    | Japón         |
| Atlanta  | Estados Unidos |
| Auckland | Nueva Zelanda   |

Pero antes de crear la siguiente tabla, tenemos que averiguar cómo hacer referencia a cada ciudad. Necesitamos algún tipo de identificador, ID o (en términos técnicos de bases de datos) una clave principal. Una clave principal es un valor que se utiliza para identificar una fila específica de una tabla. Aunque podría basarse en un valor en sí mismo (por ejemplo, podríamos usar el nombre de la ciudad), casi siempre debería ser un número u otro identificador. No queremos que el id cambie nunca, ya que eso rompería la relación. En la mayoría de los casos, la clave principal o id será un número generado automáticamente.

> ✅ La clave principal suele abreviarse como PK

### ciudades

| city_id | Ciudad     | País       |
| ------- | -------- | ------------- |
| 1       | Tokio    | Japón         |
| 2       | Atlanta  | Estados Unidos |
| 3       | Auckland | Nueva Zelanda   |

> ✅ En estas tablas, cada `city_id` es una clave principal: debe ser único y no nulo. El índice de un DataFrame de pandas, que se presentará más adelante, no es automáticamente una clave principal; pandas permite etiquetas de índice duplicadas, a menos que se comprueben o restrinjan.

Una vez creada la tabla de ciudades, almacenemos las precipitaciones. En lugar de repetir la descripción completa de cada ciudad, podemos hacer referencia a su ID. Aquí asignamos a cada registro de precipitaciones una `rainfall_id` clave principal. Una clave principal también puede constar de varias columnas: para una medición anual por ciudad, `(city_id, year)` puede ser una combinación única.

### precipitaciones

| rainfall_id | city_id | Año | Cantidad |
| ----------- | ------- | ---- | ------ |
| 1           | 1       | 2018 | 1445   |
| 2           | 1       | 2019 | 1874   |
| 3           | 1       | 2020 | 1690   |
| 4           | 2       | 2018 | 1779   |
| 5           | 2       | 2019 | 1111   |
| 6           | 2       | 2020 | 1683   |
| 7           | 3       | 2018 | 1386   |
| 8           | 3       | 2019 | 942    |
| 9           | 3       | 2020 | 1176   |

Observa la columna **city_id** dentro de la tabla recién creada de **precipitaciones** . Esta columna contiene valores que hacen referencia a los ID de la tabla de **ciudades** . En términos técnicos de los datos relacionales, esto se llama **clave externa**; ; es una clave principal de otra tabla. Puedes pensar en ella simplemente como una referencia o un puntero. **city_id** 1 hace referencia a Tokio.

> [!NOTE] 
> La clave externa suele abreviarse como FK

## Recuperación de los datos

Con nuestros datos separados en dos tablas, quizá te preguntes cómo recuperarlos. Si usamos una base de datos relacional como MySQL, SQL Server u Oracle, podemos utilizar un lenguaje llamado lenguaje de consulta estructurado o SQL. SQL (a veces pronunciado «sequel») es un lenguaje estándar que se utiliza para recuperar y modificar datos en una base de datos relacional.

Para recuperar datos, se usa el comando `SELECT`. En esencia, **seleccionas** las columnas que quieres ver **de** la tabla que las contiene. Si quisieras mostrar solo los nombres de las ciudades, podrías usar lo siguiente:

```sql
SELECT city
FROM cities;

-- Output:
-- Tokyo
-- Atlanta
-- Auckland
```

`SELECT` es donde se enumeran las columnas, y `FROM` es donde se enumeran las tablas.

> [!NOTE] 
> La sintaxis de SQL no distingue entre mayúsculas y minúsculas, lo que significa que `select` y `SELECT` significan lo mismo. Sin embargo, dependiendo del tipo de base de datos que utilices, puede que se distinga entre mayúsculas y minúsculas en los nombres de las columnas y las tablas. Por eso, es recomendable tratar siempre todo lo relacionado con la programación como si distinguiera entre mayúsculas y minúsculas. Al escribir consultas SQL, lo habitual es poner las palabras clave en mayúsculas.

La consulta anterior mostrará todas las ciudades. Imaginemos que solo queremos mostrar las ciudades de Nueva Zelanda. Necesitamos algún tipo de filtro. La palabra clave de SQL para esto es `WHERE`, o «donde algo sea verdadero».

```sql
SELECT city
FROM cities
WHERE country = 'New Zealand';

-- Output:
-- Auckland
```

## Objetivos de aprendizaje y requisitos previos

Con las tablas presentadas anteriormente, seleccionarás columnas, filtrarás filas y unirás registros mediante claves. Para leer este material no necesitas una cuenta ni un servidor de bases de datos. Para la tarea, usa el archivo SQLite incluido y un cliente SQLite local; las consultas de referencia explican los recuentos esperados y las filas sin coincidencias.

## Unión de datos

Hasta ahora hemos recuperado datos de una sola tabla. Ahora queremos combinar los datos de **ciudades** y **precipitaciones**. Esto se hace *uniéndolas* . De hecho, crearás una conexión entre las dos tablas y harás coincidir los valores de una columna de cada tabla.

En nuestro ejemplo, haremos coincidir la columna **city_id** de la tabla **precipitaciones** con la columna **city_id** de la tabla **ciudades**. . Así, el valor de las precipitaciones coincidirá con su ciudad correspondiente. El tipo de unión que realizaremos se llama *interna* . Esto significa que las filas que no coincidan con ninguna de la otra tabla no se mostrarán. En nuestro caso, todas las ciudades tienen datos de precipitaciones, así que se mostrarán todas.

Recuperemos las precipitaciones de 2019 para todas nuestras ciudades.

Lo haremos paso a paso. El primer paso es unir los datos indicando las columnas que conectan ambas tablas: **city_id** como se destacó anteriormente.

```sql
SELECT cities.city,
    rainfall.amount
FROM cities
    INNER JOIN rainfall ON cities.city_id = rainfall.city_id;
```

Hemos destacado las dos columnas que queremos y el hecho de que queremos unir las tablas mediante **city_id**. Ahora podemos añadir la instrucción `WHERE` para filtrar solo el año 2019.

```sql
SELECT cities.city,
    rainfall.amount
FROM cities
    INNER JOIN rainfall ON cities.city_id = rainfall.city_id
WHERE rainfall.year = 2019;

-- Output

-- city     | amount
-- -------- | ------
-- Tokyo    | 1874
-- Atlanta  | 1111
-- Auckland |  942
```

## Resumen

Las bases de datos relacionales se centran en dividir la información entre varias tablas, que luego se vuelven a combinar para mostrarla y analizarla. Esto proporciona un alto grado de flexibilidad para realizar cálculos y manipular los datos de otras formas. Has aprendido los conceptos fundamentales de una base de datos relacional y cómo unir dos tablas.

## 🚀 Reto

Hay numerosas bases de datos relacionales disponibles en Internet. Puedes explorar los datos usando las habilidades que has aprendido anteriormente.

## [Cuestionario posterior a la lección](https://ff-quizzes.netlify.app/en/ds/quiz/9)

## Repaso y estudio individual

Hay varios recursos disponibles en [Microsoft Learn](https://docs.microsoft.com/learn?WT.mc_id=academic-77958-bethanycheum) para que sigas explorando SQL y los conceptos de las bases de datos relacionales

- [Describe los conceptos de los datos relacionales](https://docs.microsoft.com//learn/modules/describe-concepts-of-relational-data?WT.mc_id=academic-77958-bethanycheum)
- [Empieza a consultar datos con Transact-SQL](https://docs.microsoft.com//learn/paths/get-started-querying-with-transact-sql?WT.mc_id=academic-77958-bethanycheum) (Transact-SQL es una versión de SQL)
- [Contenido sobre SQL en Microsoft Learn](https://docs.microsoft.com/learn/browse/?products=azure-sql-database%2Csql-server&expanded=azure&WT.mc_id=academic-77958-bethanycheum)

## Tarea

[Visualización de datos de aeropuertos](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->