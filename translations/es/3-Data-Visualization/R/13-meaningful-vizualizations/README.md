# Crear visualizaciones significativas

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../../translated_images/es/13-MeaningfulViz.4db6f1997e519908.webp)|
|:---:|
| Visualizaciones significativas - _Apunte visual de [@nitya](https://twitter.com/nitya)_ |

> «Si torturas los datos el tiempo suficiente, confesarán cualquier cosa» -- [Ronald Coase](https://en.wikiquote.org/wiki/Ronald_Coase)

Una de las habilidades básicas de un científico de datos es la capacidad de crear una visualización de datos significativa que ayude a responder las preguntas que puedas tener. Antes de visualizar tus datos, debes asegurarte de que se hayan limpiado y preparado, como hiciste en las lecciones anteriores. Después, puedes empezar a decidir cuál es la mejor manera de presentar los datos.

En esta lección, repasarás:

1. Cómo elegir el tipo de gráfico adecuado
2. Cómo evitar gráficos engañosos
3. Cómo trabajar con el color
4. Cómo dar estilo a tus gráficos para que sean legibles
5. Cuándo la animación o el 3D ayudan y cuándo ocultan los datos
6. Cómo crear una visualización creativa

## [Cuestionario previo a la lección](https://ff-quizzes.netlify.app/en/ds/quiz/24)

## Elige el tipo de gráfico adecuado

En lecciones anteriores, utilizaste ggplot2 y base R para crear gráficos. Elige el [tipo de gráfico adecuado](https://chartio.com/learn/charts/how-to-select-a-data-vizualization/) para la pregunta que estás planteando con esta tabla:

| Necesitas:               | Deberías usar:                 |
| -------------------------- | ------------------------------- |
| Mostrar tendencias de datos a lo largo del tiempo | Líneas                            |
| Comparar categorías         | Barras con una línea de base en cero        |
| Comparar totales y partes   | Barras, barras apiladas                |
| Mostrar relaciones         | Dispersión; usa facetas para comparar grupos |
| Mostrar distribuciones         | Histograma, caja, violín          |
| Mostrar proporciones           | Barras; gráfico circular, de anillo o de waffle para unas pocas partes de un todo |

> ✅ Convierte el texto numérico en números antes de graficar y comprueba las unidades y los valores faltantes. Usa líneas solo cuando tenga sentido conectar las observaciones, como en una secuencia temporal; los nombres de categorías no forman automáticamente una escala continua.

## Evita engañar

Aunque un científico de datos tenga cuidado de elegir el gráfico adecuado para los datos correctos, hay muchas maneras de presentar los datos para demostrar algo, a menudo a costa de socavar los propios datos. Hay muchos ejemplos de gráficos e infografías engañosos!

[![Cómo mienten los gráficos, de Alberto Cairo](../../../../../translated_images/es/tornado.2880ffc7f135f82b.webp)](https://www.youtube.com/watch?v=oX74Nge8Wkw "How charts lie")

> 🎥 Haz clic en la imagen de arriba para ver una charla sobre gráficos engañosos

Este gráfico invierte el eje X para mostrar lo contrario de la realidad según la fecha:

![gráfico malo 1](../../../../../translated_images/es/bad-chart-1.596bc93425a8ac30.webp)

[Este gráfico](https://media.firstcoastnews.com/assets/WTLV/images/170ae16f-4643-438f-b689-50d66ca6a8d8/170ae16f-4643-438f-b689-50d66ca6a8d8_1140x641.jpg) es aún más engañoso, ya que la vista se dirige hacia la derecha y lleva a concluir que, con el tiempo, los casos de COVID han disminuido en los distintos condados. De hecho, si miras las fechas con atención, verás que se han reorganizado para crear esa engañosa tendencia descendente.

![gráfico malo 2](../../../../../translated_images/es/bad-chart-2.62edf4d2f30f4e51.webp)

Este ejemplo usa el color y un eje vertical invertido: las cifras de muertes más altas aparecen en la parte inferior de la página. Esto puede hacer que un aumento parezca una disminución. La fecha de una ley en el gráfico no demuestra por sí sola que la ley haya causado un cambio:

![gráfico malo 3](../../../../../translated_images/es/bad-chart-3.e201e2e915a230bc.webp)

Este extraño gráfico muestra cómo se puede manipular una proporción, con resultados hilarantes:

![gráfico malo 4](../../../../../translated_images/es/bad-chart-4.8872b2b881ffa96c.webp)

Una **correlación espuria** es una asociación estadística aparente que no demuestra una relación causal significativa. [Correlaciones espurias](https://tylervigen.com/spurious-correlations) lo ilustra con series temporales no relacionadas, como las tasas de divorcio y el consumo de margarina. Un grupo de Reddit también recopila [gráficos engañosos o confusos](https://www.reddit.com/r/dataisugly/top/?t=all).

Es importante entender lo fácil que es engañar a la vista con gráficos engañosos. Aunque la intención del científico de datos sea buena, elegir un tipo de gráfico inadecuado, como un gráfico circular con demasiadas categorías, puede resultar engañoso.

## Color

En el gráfico «Violencia armada en Florida» de arriba, viste cómo el color puede aportar una capa adicional de significado a los gráficos, sobre todo a los que no se diseñan con bibliotecas como ggplot2 y RColorBrewer, que incluyen diversas paletas y bibliotecas de colores revisadas. Si vas a hacer un gráfico a mano, dedica un poco de tiempo a estudiar la [teoría del color](https://colormatters.com/color-and-design/basic-color-theory)

> ✅ No dependas únicamente del color. Añade etiquetas directas, formas de marcador o estilos de línea distinguibles, contraste suficiente y un resumen textual o una tabla de datos. La información sobre herramientas debe complementar, no sustituir, la información disponible sin pasar el cursor por encima.

El significado de los colores varía según la cultura y el contexto; el rojo no siempre significa peligro ni el verde, éxito. Explica la correspondencia mediante etiquetas en vez de esperar que los lectores la deduzcan.

Elige una paleta según el tipo de variable que tengas:

| Variable | Paleta | Ejemplo |
| --- | --- | --- |
| Categorías sin orden | Colores distintos sin jerarquía implícita | Especies de aves |
| Valores numéricos ordenados | Secuencial: progresión clara de claro a oscuro | Producción de menor a mayor |
| Valores en torno a un punto medio significativo | Divergente: dos direcciones que se alejan de un centro neutro | Cambio por debajo o por encima de cero |

## Dale estilo a tus gráficos para que sean legibles

Los gráficos no son significativos si no se pueden leer. Elige un tamaño que mantenga legibles las etiquetas. Si una variable categórica tiene muchas etiquetas largas, como nombres de estados, usa barras horizontales o divide el gráfico en paneles más pequeños.

Etiqueta los ejes, incluye una leyenda si es necesario y ofrece información sobre herramientas para facilitar la comprensión de los datos.

Si las etiquetas son largas, prueba a ajustarlas en varias líneas antes de girarlas. El paquete opcional [plot3D](https://cran.r-project.org/web/packages/plot3D/index.html) puede representar datos tridimensionales, pero la perspectiva puede ocultar puntos y distorsionar las comparaciones. Prefiere una vista bidimensional o paneles pequeños, a menos que la tercera dimensión responda a tu pregunta. Esta lección no requiere instalar plot3D.

![gráficos 3D](../../../../../translated_images/es/3d.db1734c151eee87d.webp)

## Visualización de gráficos con animación y en 3D

La animación puede ayudar a los lectores a seguir una transición, pero también puede distraer o dificultar recordar las comparaciones. Al diseñar un gráfico animado, ofrece controles de pausa, respeta las preferencias de movimiento reducido y proporciona un resumen estático.

Un ejemplo histórico es el proyecto del Guardian *Bussed Out*, que combina mapas y gráficos interactivos con un artículo con desplazamiento para investigar programas que trasladan a personas sin hogar por todo Estados Unidos. Tómalo como ejemplo de narración, no como una guía actual para configurar una biblioteca.

![traslado en autobús](../../../../../translated_images/es/busing.8157cf1bc89a3f65.webp)

> «Bussed Out: How America Moves its Homeless» de [The Guardian](https://www.theguardian.com/us-news/ng-interactive/2017/dec/20/bussed-out-america-moves-homeless-people-country-study). Visualizaciones de Nadieh Bremer y Shirley Wu

Aunque esta lección no basta para enseñar en profundidad estas potentes bibliotecas de visualización, prueba D3 en una aplicación Vue.js usando una biblioteca para mostrar una visualización del libro «Las amistades peligrosas» como una red social animada.

> *Las amistades peligrosas* (1782), de Choderlos de Laclos, es una **novela epistolar**: una historia contada a través de cartas. Entre sus personajes están el vizconde de Valmont y la marquesa de Merteuil. Mapear remitentes y destinatarios permite explorar quién se comunica con quién sin tratar el gráfico como una representación completa de la historia.

Completarás una aplicación web usando [vue-d3-network](https://github.com/emiliorizzo/vue-d3-network), D3 y la compilación de compatibilidad de Vue. Un **nodo** representa a un personaje; un **enlace**, o arista, representa una carta. Una simulación de fuerzas mueve los nodos para crear una distribución legible. Al arrastrar los nodos, cambian sus posiciones, no los datos de correspondencia subyacentes. Las distancias son decisiones de distribución, no medidas de amistad o importancia.

El componente de grafo antiguo se conserva para este ejercicio; no se presenta como una implementación nativa de Vue 3. Usa las dependencias incluidas en el proyecto en lugar de sustituirlas por versiones de un tutorial externo. La vista animada no ofrece una alternativa accesible completa: al adaptarla para otras personas, incluye una tabla de remitentes y destinatarios y un resumen textual.

![amistades peligrosas](../../../../../translated_images/es/liaisons.90ce7360bcf84765.webp)

## Proyecto: crea un gráfico para mostrar una red con D3.js

> Esta ruta de R comparte el proyecto inicial de JavaScript [inicial](../../13-meaningful-visualizations/starter/README.md) y la [solución](../../13-meaningful-visualizations/solution/README.md) con la ruta de Python; no hay aplicaciones web locales separadas.

1. Sigue las instrucciones del archivo README del proyecto inicial compartido que se enlaza arriba. Asegúrate de tener npm y una versión compatible de Node.js antes de instalar las dependencias del proyecto.

2. Abre `3-Data-Visualization/13-meaningful-visualizations/starter/src`. Su `assets` carpeta contiene las cartas, numeradas y anotadas con los campos «to» y «from».

3. Completa `createLinks()` en `components/Nodes.vue` usando la tabla de consulta de abajo. Los nombres deben coincidir exactamente; ambos conjuntos de datos usan de forma coherente `Cécile Volanges` (incluida la carta 1, cuyo nombre original estaba escrito `Cécile de Volanges`).

Crea una tabla de consulta que relacione los nombres de los personajes con los ID de nodo y, luego, crea una entrada en el arreglo `links` por cada carta. Rechaza los nombres desconocidos en vez de conectar silenciosamente una carta con el personaje equivocado:

```javascript
const ids = new Map(characters.map((name, id) => [name, id]));
if (ids.size !== characters.length) {
  throw new Error("Character names must be unique");
}
this.links = letters.map((letter) => {
  if (!ids.has(letter.from) || !ids.has(letter.to)) {
    throw new Error(`Unknown character in letter ${letter.letter_num}`);
  }
  return { sid: ids.get(letter.from), tid: ids.get(letter.to) };
});
```

Comprueba la pertenencia con `Map.has`: el ID del nodo `0` es válido, pero un nombre desconocido debe generar un error en vez de reutilizar los extremos de la carta anterior. Al reconstruir el arreglo, reemplázalo en lugar de duplicar las aristas. Consulta la [lección compartida](../../13-meaningful-visualizations/README.md) para ver el comando de regresión del grafo y los 176 enlaces esperados entre 15 nodos.

Ejecuta `npm run serve` desde el directorio compartido del proyecto inicial e inspecciona el grafo. Compara varios enlaces con los registros de las cartas antes de interpretar la red.

## 🚀 Desafío

Haz un recorrido por internet para descubrir visualizaciones engañosas. ¿Cómo engaña el autor al usuario y lo hace intencionalmente? Intenta corregir las visualizaciones para mostrar cómo deberían verse.

## [Cuestionario posterior a la lección](https://ff-quizzes.netlify.app/en/ds/quiz/25)

## Repaso y estudio autónomo

Aquí tienes algunos artículos sobre visualización engañosa de datos:

https://gizmodo.com/how-to-lie-with-data-visualization-1563576606

http://ixd.prattsi.org/2017/12/visual-lies-usability-in-deceptive-data-visualizations/

Explora estas visualizaciones de bienes y artefactos históricos:

https://handbook.pubpub.org/

Lee este artículo sobre cómo la animación puede mejorar tus visualizaciones:

https://medium.com/@EvanSinar/use-animation-to-supercharge-data-visualization-cd905a882ad4

## Tarea

[Crea tu propia visualización personalizada](../../13-meaningful-visualizations/assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->