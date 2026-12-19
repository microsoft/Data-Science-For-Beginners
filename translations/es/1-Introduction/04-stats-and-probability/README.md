# Breve introducción a la estadísticacs and Probability

|![ Sesquema ilustrado por [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/es/04-Statistics-Probability.cfc569d84a9f1867.webp)|
|:---:|
| Estadística y probabilidad - _Esquema ilustrado por [@nitya](https://twitter.com/nitya)_ |

La teoría de la estadística y la probabilidad son dos áreas de las matemáticas estrechamente relacionadas y muy relevantes para la ciencia de datos. Es posible trabajar con datos sin tener conocimientos profundos de matemáticas, pero aun así es mejor conocer al menos algunos conceptos básicos. Aquí presentaremos una breve introducción que te ayudará a empezar.

[![Video introductorio](../../../../translated_images/es/video-prob-and-stats.e4282e5efa2f2543.webp)](https://youtu.be/Z5Zy85g4Yjw)


## Objetivos de aprendizaje y requisitos previos

Usa promedios y gráficos para resumir datos, interpreta cuidadosamente los intervalos de confianza y los valores p, y distingue la correlación lineal de la causalidad. Para esta lectura basta con estar familiarizado con la lección 03 y la aritmética básica. Para practicar con Python, sigue la guía principal de [instalación](../../INSTALLATION.md) y ejecuta el cuaderno principal desde este directorio (la tarea de referencia de `solution`).

## [Cuestionario previo a la clase](https://ff-quizzes.netlify.app/en/ds/quiz/6)

## Probabilidad y variables aleatorias

**La probabilidad** es un número entre 0 y 1 que expresa la probabilidad de que ocurra un **suceso** Se define como el número de resultados favorables (que dan lugar al suceso), dividido por el número total de resultados, suponiendo que todos son igualmente probables. Por ejemplo, al lanzar un dado, la probabilidad de obtener un número par es 3/6 = 0.5.

Cuando hablamos de sucesos, usamos **variables aleatorias**. Por ejemplo, la variable aleatoria que representa el número obtenido al lanzar un dado tomaría valores del 1 al 6. El conjunto de números del 1 al 6 se llama **espacio muestral**. Podemos hablar de la probabilidad de que una variable aleatoria tome un valor determinado, por ejemplo P(X=3)=1/6.

La variable aleatoria del ejemplo anterior se llama **discreta**, porque tiene un espacio muestral contable, es decir, hay valores separados que se pueden enumerar. En algunos casos, el espacio muestral es un intervalo de números reales o el conjunto de todos los números reales. Estas variables se llaman **continuas**. Un buen ejemplo es la hora a la que llega el autobús.

## Distribución de probabilidad

En el caso de las variables aleatorias discretas, es fácil describir la probabilidad de cada suceso mediante una función P(X). Para cada valor *s* del espacio muestral *S* dará un número entre 0 y 1, de modo que la suma de todos los valores de P(X=s) para todos los sucesos sea 1.

La distribución discreta más conocida es la **distribución uniforme**, en la que hay un espacio muestral de N elementos, todos con la misma probabilidad de 1/N. 

Es más difícil describir la distribución de probabilidad de una variable continua, cuyos valores se extraen de algún intervalo [a,b], o del conjunto de todos los números reales &Ropf;. Consideremos la hora de llegada del autobús. De hecho, para cada hora exacta de llegada *t*, la probabilidad de que el autobús llegue exactamente a esa hora es 0!

> Ahora sabes que los sucesos con probabilidad 0 ocurren, y muy a menudo! Al menos, cada vez que llega el autobús!

Solo podemos hablar de la probabilidad de que una variable caiga dentro de un intervalo de valores determinado, por ejemplo, P(t<sub>1</sub>&le;X&lt;t<sub>2</sub>). En este caso, la distribución de probabilidad se describe mediante una **función de densidad de probabilidad** p(x), tal que

![P(t_1\le X<t_2)=\int_{t_1}^{t_2}p(x)dx](../../../../translated_images/es/probability-density.a8aad29f17a14afb.webp)
  
El análogo continuo de la distribución uniforme se llama **uniforme continua**, y se define en un intervalo finito. La probabilidad de que el valor X caiga en un intervalo de longitud l es proporcional a l y aumenta hasta 1.

Otra distribución importante es la **distribución normal**, de la que hablaremos con más detalle a continuación.

## Media, varianza y desviación estándar

Supongamos que observamos n valores de una variable aleatoria X: x<sub>1</sub>, x<sub>2</sub>, ..., x<sub>n</sub>. Su **media** (o **promedio aritmético**) es (x<sub>1</sub>+x<sub>2</sub>+...+x<sub>n</sub>)/n. La media poblacional también se llama **esperanza**, y se denota **E**(X). Bajo supuestos de muestreo adecuados, la media muestral se aproxima a esta esperanza a medida que aumenta el tamaño de la muestra; volveremos a esos supuestos al tratar la ley de los grandes números.

> Se puede demostrar que, para cualquier distribución discreta con valores {x<sub>1</sub>, x<sub>2</sub>, ..., x<sub>N</sub>} y probabilidades correspondientes p<sub>1</sub>, p<sub>2</sub>, ..., p<sub>N</sub>, la esperanza sería igual a E(X)=x<sub>1</sub>p<sub>1</sub>+x<sub>2</sub>p<sub>2</sub>+...+x<sub>N</sub>p<sub>N</sub>.

Para determinar cuánto se dispersan los valores, podemos calcular la varianza &sigma;<sup>2</sup> = &sum;(x<sub>i</sub> - &mu;)<sup>2</sup>/n, donde &mu; es la media de la secuencia. El valor &sigma; se llama **desviación estándar**, y &sigma;<sup>2</sup> se llama **varianza**.

Esta fórmula describe la varianza de los valores observados (valor predeterminado de NumPy). Al estimar la varianza poblacional a partir de una muestra, usa la varianza muestral con denominador `n - 1`; pandas `var()` y `std()` usan esta convención de forma predeterminada. La varianza tiene unidades al cuadrado; la desviación estándar conserva las unidades originales.

## Moda, mediana y cuartiles

A veces la media no representa adecuadamente un valor «típico»: unas pocas observaciones extremas pueden alterarla considerablemente. La **mediana** es el valor central después de ordenar los datos; si hay un número par de observaciones, normalmente se calcula el promedio de los dos valores centrales. Al menos la mitad de las observaciones son iguales o inferiores a ella, y al menos la mitad son iguales o superiores, incluidos los empates.

Para comprender la distribución de los datos, resulta útil hablar de **cuartiles**:

* El primer cuartil, o Q1, es un valor por debajo del cual se encuentra el 25 % de los datos
* El tercer cuartil, o Q3, es un valor por debajo del cual se encuentra el 75 % de los datos

Gráficamente, podemos representar la relación entre la mediana y los cuartiles en un diagrama llamado **diagrama de caja**:

<img src="../../../../translated_images/es/boxplot_explanation.4039b7de08780fd4.webp" alt="Box Plot Explanation" width="50%">

Aquí también calculamos el **rango intercuartílico** IQR=Q3-Q1, y los llamados **valores atípicos** : valores que quedan fuera de los límites [Q1-1.5*IQR,Q3+1.5*IQR].

La **moda** es el valor observado con mayor frecuencia y resulta útil para datos categóricos, como los colores favoritos. Si el rojo se codifica como 1 y el azul como 2, la media de esos códigos no representa un color favorito significativo; los códigos son etiquetas arbitrarias. La moda es el color más popular. Si dos o más colores empatan en el recuento más alto, hay varias modas.

## Datos del mundo real

Cuando analizamos datos de la vida real, a menudo no son variables aleatorias como tales, en el sentido de que no realizamos experimentos cuyo resultado desconocemos. Por ejemplo, consideremos un equipo de jugadores de béisbol y sus datos físicos, como la estatura, el peso y la edad. Esos números no son exactamente aleatorios, pero aun así podemos aplicar los mismos conceptos matemáticos. Por ejemplo, una secuencia de pesos de personas puede considerarse una secuencia de valores extraídos de alguna variable aleatoria. A continuación se muestra la secuencia de pesos de jugadores de béisbol reales de [las Grandes Ligas de Béisbol](http://mlb.mlb.com/index.jsp), tomada de [este conjunto de datos](http://wiki.stat.ucla.edu/socr/index.php/SOCR_Data_MLB_HeightsWeights) (para mayor comodidad, solo se muestran los primeros 20 valores):

```text
[180.0, 215.0, 210.0, 210.0, 188.0, 176.0, 209.0, 200.0, 231.0, 180.0, 188.0, 180.0, 185.0, 160.0, 180.0, 185.0, 197.0, 189.0, 185.0, 219.0]
```

> **Nota**: Para ver un ejemplo de cómo trabajar con este conjunto de datos, consulta el [cuaderno complementario](notebook.ipynb). También hay varios desafíos a lo largo de esta lección, que puedes resolver añadiendo código a ese cuaderno. Si no tienes claro cómo trabajar con datos, no te preocupes: más adelante volveremos a trabajar con datos usando Python. Si no sabes cómo ejecutar código en Jupyter Notebook, consulta [este artículo](https://soshnikov.com/education/how-to-execute-notebooks-from-github/).

Este es el diagrama de caja que muestra la media, la mediana y los cuartiles de nuestros datos:

![Diagrama de caja de los pesos](../../../../translated_images/es/weight-boxplot.1dbab1c03af26f8a.webp)

Como nuestros datos contienen información sobre los distintos **puestos**, de los jugadores, también podemos hacer un diagrama de caja por puesto; esto nos permitirá hacernos una idea de cómo varían los valores de los parámetros según el puesto. Esta vez consideraremos la estatura:

![Diagrama de caja por puesto](../../../../translated_images/es/boxplot_byrole.036b27a1c3f52d42.webp)

Este diagrama sugiere que los primera base de esta muestra son, en promedio, más altos que los segunda base. Más adelante analizaremos la diferencia de manera más formal, indicando los supuestos y las limitaciones de esa comparación.

> Un modelo de probabilidad puede ayudarnos a razonar sobre las observaciones, pero debemos tener en cuenta cómo se recopilaron los datos. Los registros pueden ser dependientes o no representativos. Aplicar un método estadístico no hace, por sí solo, que una predicción sea fiable.

Para ver cómo se distribuyen nuestros datos, podemos trazar un gráfico llamado **histograma**. El eje X contendría varios intervalos de peso (llamados **intervalos**), y el eje vertical mostraría cuántas veces la muestra de nuestra variable aleatoria estuvo dentro de un intervalo determinado. 

![Histograma de datos del mundo real](../../../../translated_images/es/weight-histogram.bfd00caf7fc30b14.webp)

En este histograma puedes ver que todos los valores se agrupan en torno a cierto peso medio y que, cuanto más nos alejamos de ese peso, menos valores de ese tipo encontramos. Es decir, es muy improbable que el peso de un jugador de béisbol sea muy distinto del peso medio. La varianza de los pesos muestra en qué medida es probable que se aparten de la media.

> Una población distinta, como la de los estudiantes universitarios, puede tener una media, una varianza **y una forma diferentes**. Un modelo entrenado con jugadores de béisbol no es automáticamente adecuado para esa población. Por eso conviene examinar quiénes están representados en un conjunto de datos.
>
## Distribución normal

La distribución de los pesos que hemos visto anteriormente es muy común, y muchas mediciones del mundo real siguen el mismo tipo de distribución, aunque con una media y una varianza diferentes. Esta distribución se llama **distribución normal**, y desempeña un papel muy importante en la estadística.

La distribución normal es una aproximación útil para algunas mediciones, no una regla que sigan todas las mediciones. Después de comprobar que la aproximación es adecuada, podemos simular pesos usando la media y la desviación estándar observadas:

```python
samples = np.random.normal(mean,std,1000)
``` 

Si trazamos el histograma de las muestras generadas, veremos una imagen muy similar a la mostrada anteriormente. Y si aumentamos el número de muestras y el número de intervalos, podemos generar una imagen de una distribución normal más parecida a la ideal:

![Distribución normal con media=0 y desv. est.=1](../../../../translated_images/es/normal-histogram.dfae0d67c202137d.webp)

*Distribución normal con media=0 y desv. est.=1*

## Intervalos de confianza

Cuando hablamos de los pesos de los jugadores de béisbol, suponemos que existe cierta **variable aleatoria W** que corresponde a la distribución de probabilidad ideal de los pesos de todos los jugadores de béisbol (la llamada **población**). Nuestra secuencia de pesos corresponde a un subconjunto de todos los jugadores de béisbol, al que llamamos **muestra**. Una pregunta interesante es si podemos conocer los parámetros de la distribución de W, es decir, la media y la varianza de la población.

La respuesta más sencilla sería calcular la media y la varianza de nuestra muestra. Sin embargo, puede ocurrir que nuestra muestra aleatoria no represente adecuadamente a toda la población. Por eso tiene sentido hablar de **intervalo de confianza**.

> Un **intervalo de confianza del 95 %** se obtiene mediante un procedimiento que incluiría la media poblacional fija en aproximadamente el 95 % de las muestras independientes repetidas, bajo los supuestos del procedimiento. No significa que el 95 % de los jugadores esté dentro del intervalo ni que un intervalo ya calculado tenga un 95 % de probabilidad de contener la media.

En muestras repetidas, la media muestral y los extremos del intervalo varían; la media poblacional &mu; no. Necesitamos un proceso de muestreo representativo y supuestos de independencia adecuados. Un intervalo estrecho no puede corregir un muestreo sesgado.

El cuaderno usa un **intervalo t de Student**. Para observaciones independientes con distribución normal, la media muestral estandarizada usando la desviación estándar estimada sigue una distribución t de Student. Para otras poblaciones, esto puede ser una aproximación; examina el tamaño de la muestra, la asimetría y la dependencia.

> **Dato interesante**: La distribución t de Student lleva el nombre del matemático William Sealy Gosset, quien publicó su artículo bajo el seudónimo «Student». Trabajaba en la cervecería Guinness y, según una de las versiones, su empleador no quería que el público en general supiera que utilizaban pruebas estadísticas para determinar la calidad de las materias primas.

Para un nivel de confianza p, toma el cuantil positivo `(1+p)/2` A de la distribución t de Student con `n-1` grados de libertad. El intervalo es X&pm;A*D/&radic;n, donde X es la media muestral y D es la desviación estándar de la muestra.

> **Nota**: También omitimos la explicación de un concepto importante: los [grados de libertad](https://en.wikipedia.org/wiki/Degrees_of_freedom_(statistics)), que son importantes en relación con la distribución de Student. Puedes consultar libros de estadística más completos para profundizar en este concepto.

En los [cuadernos adjuntos](notebook.ipynb).

| p | Media del peso |
|-----|-----------|
| 0.85 | 201.69±0.94 |
| 0.90 | 201.69±1.08 |
| 0.95 | 201.69±1.28 |

Los pesos están en libras y las alturas en pulgadas. El archivo TSV incluido contiene **primero la altura y después el peso**. Omitimos el único peso faltante en lugar de inventar un valor a partir del jugador anterior; 1.033 pesos observados contribuyen a estos intervalos.

Observa que cuanto mayor es la probabilidad de confianza, más amplio es el intervalo de confianza. 

## Prueba de hipótesis 

En nuestro conjunto de datos de jugadores de béisbol, hay diferentes roles de jugador, que se pueden resumir a continuación (consulta el [cuaderno adjunto](notebook.ipynb) para ver cómo se puede calcular esta tabla):

| Rol | Altura | Peso | Cantidad |
|------|--------|--------|-------|
| Catcher | 72.723684 | 204.328947 | 76 |
| Designated_Hitter | 74.222222 | 220.888889 | 18 |
| First_Baseman | 74.000000 | 213.109091 | 55 |
| Outfielder | 73.010309 | 199.113402 | 194 |
| Relief_Pitcher | 74.374603 | 203.517460 | 315 |
| Second_Baseman | 71.362069 | 184.344828 | 58 |
| Shortstop | 71.903846 | 182.923077 | 52 |
| Starting_Pitcher | 74.719457 | 205.163636 | 221 |
| Third_Baseman | 73.044444 | 200.955556 | 45 |

Podemos observar que la altura media de los primera base es mayor que la de los segunda base. Por lo tanto, podríamos sentirnos tentados a concluir que **los primera base son más altos que los segunda base**.

> Esta afirmación se denomina **hipótesis**, porque no sabemos si realmente es cierta.

Sin embargo, no siempre es evidente si podemos llegar a esta conclusión. De lo expuesto anteriormente sabemos que cada media tiene un intervalo de confianza asociado y, por lo tanto, esta diferencia podría deberse simplemente a un error estadístico. Necesitamos una forma más formal de poner a prueba nuestra hipótesis.

Calculemos por separado los intervalos de confianza de las alturas de los primera y segunda base:

| Confianza | Primera base | Segunda base |
|------------|---------------|----------------|
| 0.85 | 73.62..74.38 | 71.04..71.69 |
| 0.90 | 73.56..74.44 | 70.99..71.73 |
| 0.95 | 73.47..74.53 | 70.92..71.81 |

Los intervalos mostrados no se superponen, lo que sugiere que existe una diferencia. Comparar intervalos separados no equivale a probar una diferencia, y ninguno de los dos métodos demuestra una afirmación sobre todos los jugadores o toda la población.

De forma más formal, el problema que estamos resolviendo consiste en determinar si **dos distribuciones de probabilidad son iguales**, o al menos tienen los mismos parámetros. Según la distribución, debemos usar pruebas distintas. Si sabemos que nuestras distribuciones son normales, podemos aplicar la **[prueba t de Student](https://en.wikipedia.org/wiki/Student%27s_t-test)**. 

Aquí usamos la **prueba t de Welch para dos muestras**, que no supone que las varianzas poblacionales sean iguales. Su hipótesis nula es que las alturas medias de las dos poblaciones son iguales. El estadístico t expresa la diferencia observada entre las medias en relación con su error estándar estimado.

de SciPy `ttest_ind(..., equal_var=False)` devuelve un estadístico t y un valor p bilateral. El valor p es la probabilidad, **suponiendo que la hipótesis nula y los supuestos de la prueba son válidos,**, de obtener un resultado al menos tan extremo como el observado. No es la probabilidad de que la hipótesis nula sea cierta. Elige un nivel de significación antes de realizar la prueba e informa tanto la diferencia en pulgadas como el valor p.

Por ejemplo, nuestra comparación entre las alturas de los primera y segunda base da los siguientes resultados: 

```python
from scipy.stats import ttest_ind

tval, pval = ttest_ind(df.loc[df['Role']=='First_Baseman',['Height']], df.loc[df['Role']=='Second_Baseman',['Height']],equal_var=False)
print(f"T-value = {tval[0]:.2f}\nP-value: {pval[0]}")
```

```text
T-value = 7.65
P-value: 9.137321189738925e-12
```

El bajo valor p constituye evidencia en contra de que las alturas medias sean iguales, bajo los supuestos de la prueba. En esta muestra, la altura media de los primera base es aproximadamente 2,64 pulgadas mayor. Esta comparación observacional no demuestra que jugar en una posición cause una diferencia de altura.

También hay otros tipos de hipótesis que podríamos querer poner a prueba, por ejemplo:

* Evaluar si los datos observados son compatibles con una distribución especificada; no rechazarla no demuestra que esa distribución sea correcta.
* Contrastar una media poblacional con un valor especificado
* Comparar las medias de varias muestras (por ejemplo, ¿cuál es la diferencia en los niveles de felicidad entre distintos grupos de edad?)

## Ley de los grandes números y teorema del límite central

El **teorema del límite central** explica por qué aparecen aproximaciones normales para los promedios. Para observaciones independientes e idénticamente distribuidas, con media finita &mu; y varianza positiva finita &sigma;<sup>2</sup>, la media muestral estandarizada se aproxima a una distribución normal a medida que N crece. Para valores de N suficientemente grandes, la media muestral `(X₁ + ... + Xₙ)/N` es aproximadamente normal, con media &mu; y varianza &sigma;<sup>2</sup>/N.

> Esto se refiere a la distribución de las medias muestrales obtenidas en muestras repetidas, no a la distribución de las observaciones originales. No se aplica a observaciones dependientes arbitrarias ni a distribuciones de varianza infinita sin condiciones adicionales.

La **ley de los grandes números** es un resultado distinto: bajo ciertos supuestos, la media muestral se acerca arbitrariamente a &mu; a medida que aumenta el tamaño de la muestra. No garantiza una igualdad exacta en una muestra finita.

## Covarianza y correlación

Una de las tareas de la ciencia de datos es encontrar relaciones entre los datos. Decimos que dos secuencias **se correlacionan** cuando presentan un comportamiento similar al mismo tiempo; es decir, ambas suben/y bajan simultáneamente, o una secuencia sube cuando la otra baja y viceversa. En otras palabras, parece haber cierta relación entre las dos secuencias.

> La correlación por sí sola no demuestra una relación causal. Las variables de confusión, los efectos de selección y el azar pueden producir una asociación. Antes de interpretar una correlación, representa los datos gráficamente y examina cómo se recopilaron.

 Matemáticamente, el concepto principal que muestra la relación entre dos variables aleatorias es la **covarianza**, que se calcula así: Cov(X,Y) = **E**\[(X-**E**(X))(Y-**E**(Y))\]. Calculamos la desviación de ambas variables respecto de sus medias y luego multiplicamos esas desviaciones. Si ambas variables se desvían en la misma dirección, el producto siempre será positivo, lo que dará una covarianza positiva. Si las variables se desvían en direcciones opuestas (es decir, una cae por debajo del promedio cuando la otra sube por encima del promedio), siempre obtendremos números negativos, que darán una covarianza negativa. Si las desviaciones no dependen entre sí, su suma será aproximadamente cero.

La covarianza depende de las unidades de medida. Al dividirla por ambas desviaciones estándar se obtiene la **correlación de Pearson**, entre -1 y 1, cuando ambas variables tienen varianza distinta de cero. Los valores 1 y -1 indican relaciones lineales positivas y negativas perfectas; 0 significa que no hay relación lineal, **no que haya independencia**. Por ejemplo, X y X² pueden tener una correlación igual a cero para una distribución simétrica de X y, aun así, ser dependientes.

**Ejemplo**: Podemos calcular la correlación entre los pesos y las alturas de los jugadores de béisbol del conjunto de datos mencionado anteriormente:

```python
complete = df[['Weight', 'Height']].dropna()
print(complete.corr().to_numpy())
```

Como resultado, obtenemos una **matriz de correlación** como esta:

```text
[[1.         0.53188586]
 [0.53188586 1.        ]]
```

> En una matriz de correlación C, C<sub>ij</sub> es la correlación entre las variables S<sub>i</sub> y S<sub>j</sub>. Las entradas de la diagonal son 1 cuando la variable tiene varianza distinta de cero y suficientes observaciones válidas. Las columnas constantes o con observaciones insuficientes pueden producir entradas (`NaN`) indefinidas.

En nuestro caso, el valor 0,53 indica que existe cierta correlación entre el peso y la altura de una persona. También podemos crear un gráfico de dispersión de un valor frente al otro para observar visualmente la relación:

![Relación entre el peso y la altura](../../../../translated_images/es/weight-height-relationship.3f06bde4ca2aba99.webp)

> Puedes encontrar más ejemplos de correlación y covarianza en el [cuaderno adjunto](notebook.ipynb).

## Conclusión

En esta sección hemos aprendido:

* propiedades estadísticas básicas de los datos, como la media, la varianza, la moda y los cuartiles
* diferentes distribuciones de variables aleatorias, incluida la distribución normal
* cómo encontrar correlaciones entre distintas propiedades
* cómo usar pruebas estadísticas para evaluar la evidencia en favor de hipótesis, sin afirmar que constituyen una prueba definitiva,
* cómo calcular intervalos de confianza para una variable aleatoria a partir de una muestra de datos

Aunque esta no es, sin duda, una lista exhaustiva de los temas que existen en probabilidad y estadística, debería bastar para darte un buen comienzo en este curso.

## 🚀 Reto

Usa el código de ejemplo del cuaderno para poner a prueba otras hipótesis, como que: 

1. Los primera base son mayores que los segunda base
2. Los primera base son más altos que los tercera base
3. Los shortstops son más altos que los segunda base

## [Cuestionario posterior a la clase](https://ff-quizzes.netlify.app/en/ds/quiz/7)

## Repaso y estudio autónomo

La probabilidad y la estadística son temas tan amplios que merecen un curso propio. Si te interesa profundizar en la teoría, puedes seguir leyendo algunos de los siguientes libros:

1. [Carlos Fernandez-Granda](https://cims.nyu.edu/~cfgranda/) de la Universidad de Nueva York tiene excelentes apuntes de clase [Probabilidad y estadística para la ciencia de datos](https://cims.nyu.edu/~cfgranda/pages/stuff/probability_stats_for_DS.pdf) (disponible en línea)
1. [Peter y Andrew Bruce. Estadística práctica para científicos de datos.](https://www.oreilly.com/library/view/practical-statistics-for/9781491952955/) [[código de ejemplo en R](https://github.com/andrewgbruce/statistics-for-data-scientists)]. 
1. [James D. Miller. Estadística para la ciencia de datos](https://www.packtpub.com/product/statistics-for-data-science/9781788290678) [[código de ejemplo en R](https://github.com/PacktPublishing/Statistics-for-Data-Science)]

## Tarea

[Estudio pequeño sobre diabetes](assignment.md)

## Créditos

Esta lección ha sido creada con ♥️ por [Dmitry Soshnikov](http://soshnikov.com)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->