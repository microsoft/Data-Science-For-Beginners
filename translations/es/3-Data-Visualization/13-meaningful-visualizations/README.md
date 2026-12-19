# Crear visualizaciones significativas

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/es/13-MeaningfulViz.4db6f1997e519908.webp)|
|:---:|
| Visualizaciones significativas - _Apunte visual de [@nitya](https://twitter.com/nitya)_ |

> «Si torturas los datos durante suficiente tiempo, confesarán cualquier cosa» -- [Ronald Coase](https://en.wikiquote.org/wiki/Ronald_Coase)

Una de las habilidades básicas de un científico de datos es la capacidad de crear una visualización significativa que ayude a responder las preguntas que puedas tener. Antes de visualizar tus datos, debes asegurarte de que se hayan limpiado y preparado, como hiciste en lecciones anteriores. Después, puedes empezar a decidir cuál es la mejor manera de presentar los datos.

En esta lección, repasarás:

1. Cómo elegir el tipo de gráfico adecuado
2. Cómo evitar gráficos engañosos
3. Cómo trabajar con el color
4. Cómo dar estilo a tus gráficos para que sean legibles
5. Cuándo la animación o el 3D ayudan y cuándo ocultan los datos
6. Cómo crear una visualización creativa

## [Cuestionario previo a la lección](https://ff-quizzes.netlify.app/en/ds/quiz/24)

## Elegir el tipo de gráfico adecuado

En lecciones anteriores, experimentaste con la creación de todo tipo de visualizaciones de datos interesantes usando Matplotlib y Seaborn para elaborar gráficos. En general, puedes seleccionar el [tipo de gráfico adecuado](https://chartio.com/learn/charts/how-to-select-a-data-vizualization/) para la pregunta que te planteas usando esta tabla:

| Necesitas:               | Deberías usar:                 |
| -------------------------- | ------------------------------- |
| Mostrar tendencias de datos a lo largo del tiempo | Líneas                            |
| Comparar categorías         | Barras con una línea base en cero        |
| Comparar totales y partes   | Barras, barras apiladas                |
| Mostrar relaciones         | Dispersión; usar facetas para comparar grupos |
| Mostrar distribuciones         | Histograma, caja, violín          |
| Mostrar proporciones           | Barras; circular, anillo o waffle para unas pocas partes de un todo |

> ✅ Convierte el texto numérico en números antes de graficar y comprueba las unidades y los valores faltantes. Usa líneas solo cuando tenga sentido conectar las observaciones, como en una secuencia temporal; los nombres de las categorías no forman automáticamente una escala continua.

## Evitar el engaño

Aunque un científico de datos tenga cuidado de elegir el gráfico adecuado para los datos correctos, hay muchas maneras de mostrar los datos para demostrar algo, a menudo a costa de tergiversar los propios datos. Hay muchos ejemplos de gráficos e infografías engañosos!

[![Cómo mienten los gráficos, de Alberto Cairo](../../../../translated_images/es/tornado.9f42168791208f97.webp)](https://www.youtube.com/watch?v=oX74Nge8Wkw "How charts lie")

> 🎥 Haz clic en la imagen de arriba para ver una charla sobre gráficos engañosos

Este gráfico invierte el eje X para mostrar lo contrario de la verdad, según la fecha:

![gráfico incorrecto 1](../../../../translated_images/es/bad-chart-1.93130f495b748bed.webp)

[Este gráfico](https://media.firstcoastnews.com/assets/WTLV/images/170ae16f-4643-438f-b689-50d66ca6a8d8/170ae16f-4643-438f-b689-50d66ca6a8d8_1140x641.jpg) es aún más engañoso, porque la mirada se dirige hacia la derecha y lleva a concluir que, con el tiempo, los casos de COVID han disminuido en los distintos condados. De hecho, si observas las fechas con atención, verás que se han reordenado para crear esa engañosa tendencia descendente.

![gráfico incorrecto 2](../../../../translated_images/es/bad-chart-2.c20e36dd4e6f617c.webp)

Este ejemplo usa el color y un eje vertical invertido: las cifras más altas de muertes aparecen en la parte inferior de la página. Esto puede hacer que un aumento parezca una disminución. La fecha de una ley en el gráfico no demuestra por sí sola que esa ley haya causado un cambio:

![gráfico incorrecto 3](../../../../translated_images/es/bad-chart-3.6865d0afac4108d7.webp)

Este extraño gráfico muestra cómo se pueden manipular las proporciones, con resultados hilarantes:

![gráfico incorrecto 4](../../../../translated_images/es/bad-chart-4.68cfdf4011b45447.webp)

Una **correlación espuria** es una asociación estadística aparente que no demuestra una relación causal significativa. [Correlaciones espurias](https://tylervigen.com/spurious-correlations) lo ilustra con series temporales sin relación, como las tasas de divorcio y el consumo de margarina. Un grupo de Reddit también recopila [gráficos engañosos o confusos](https://www.reddit.com/r/dataisugly/top/?t=all).

Es importante entender con qué facilidad los gráficos engañosos pueden llevar a error a la vista. Aunque la intención del científico de datos sea buena, elegir un tipo de gráfico inadecuado, como un gráfico circular con demasiadas categorías, puede resultar engañoso.

## Color

En el gráfico sobre la violencia con armas de fuego en Florida de arriba, viste cómo el color puede añadir una capa adicional de significado a los gráficos, especialmente a los que no se crean con bibliotecas como Matplotlib y Seaborn, que incluyen varias bibliotecas y paletas de colores revisadas. Si vas a crear un gráfico a mano, estudia un poco la [teoría del color](https://colormatters.com/color-and-design/basic-color-theory)

> ✅ No dependas únicamente del color. Añade etiquetas directas, formas de marcador o estilos de línea distinguibles, contraste suficiente y un resumen de texto o una tabla de datos. La información sobre herramientas debe complementar, no reemplazar, la información disponible sin pasar el cursor por encima.

El significado de los colores varía según las culturas y los contextos; el rojo no siempre significa peligro ni el verde, éxito. Explica la correspondencia con etiquetas en lugar de esperar que los lectores la deduzcan.

Elige una paleta adecuada al tipo de variable que tienes:

| Variable | Paleta | Ejemplo |
| --- | --- | --- |
| Categorías sin orden | Colores distintos sin una clasificación implícita | Especies de aves |
| Valores numéricos ordenados | Secuencial: progresión clara de claro a oscuro | Producción de menor a mayor |
| Valores en torno a un punto medio significativo | Divergente: dos direcciones que se alejan de un centro neutro | Cambio por debajo o por encima de cero |

## Dar estilo a los gráficos para que sean legibles

Los gráficos no son significativos si no se pueden leer. Elige un tamaño que mantenga las etiquetas legibles. Si una variable categórica tiene muchas etiquetas largas, como los nombres de estados, usa barras horizontales o divide el gráfico en paneles más pequeños.

Etiqueta los ejes, incluye una leyenda si es necesario y ofrece información sobre herramientas para facilitar la comprensión de los datos.

Si las etiquetas son largas, prueba a dividirlas en varias líneas antes de girarlas. [El conjunto de herramientas 3D de Matplotlib](https://matplotlib.org/stable/tutorials/toolkits/mplot3d.html) puede representar datos tridimensionales, pero la perspectiva puede ocultar puntos y distorsionar las comparaciones. Prefiere una vista bidimensional o paneles pequeños, a menos que la tercera dimensión responda a tu pregunta.

![gráficos 3D](../../../../translated_images/es/3d.0cec12bcc60f0ce7.webp)

## Animación y visualización de gráficos 3D

La animación puede ayudar a los lectores a seguir una transición, pero también puede distraer o dificultar recordar las comparaciones. Al diseñar un gráfico animado, ofrece controles de pausa, respeta las preferencias de movimiento reducido y proporciona un resumen estático.

Un ejemplo histórico es el artículo de The Guardian *Bussed Out*, que combina mapas y gráficos interactivos con un artículo que se desplaza para investigar programas que trasladan a personas sin hogar por todo Estados Unidos. Considéralo un ejemplo de narrativa, no una guía actual para configurar bibliotecas.

![traslado en autobús](../../../../translated_images/es/busing.7b9e3b41cd4b981c.webp)

> «Bussed Out: cómo Estados Unidos traslada a las personas sin hogar», de [The Guardian](https://www.theguardian.com/us-news/ng-interactive/2017/dec/20/bussed-out-america-moves-homeless-people-country-study). Visualizaciones de Nadieh Bremer y Shirley Wu

Aunque esta lección no basta para enseñar en profundidad estas potentes bibliotecas de visualización, prueba D3 en una aplicación Vue.js usando una biblioteca para mostrar una visualización de la novela «Las amistades peligrosas» como una red social animada.

> *Las amistades peligrosas* (1782), de Choderlos de Laclos, es una **novela epistolar**: una historia contada mediante cartas. Entre sus personajes están el vizconde de Valmont y la marquesa de Merteuil. Representar a remitentes y destinatarios te permite explorar quién se comunica con quién sin tratar el grafo como un relato completo de la historia.

Completarás una aplicación web usando [vue-d3-network](https://github.com/emiliorizzo/vue-d3-network), D3 y la compilación de compatibilidad de Vue. Un **nodo** representa a un personaje; un **enlace**, o arista representa una carta. Una simulación de fuerzas mueve los nodos para producir una disposición legible. Arrastrar los nodos cambia sus posiciones, no los datos de correspondencia subyacentes. Las distancias son decisiones de diseño, no medidas de amistad ni de importancia.

El componente de grafo antiguo se conserva para este ejercicio; no se presenta como una implementación nativa de Vue 3. Usa las dependencias incluidas en el proyecto en lugar de sustituirlas por versiones de un tutorial externo. La vista animada no ofrece una alternativa accesible completa: si la adaptas para otras personas, incluye una tabla de remitentes y destinatarios y un resumen textual.

![amistades peligrosas](../../../../translated_images/es/liaisons.7b440b28f6d07ea4.webp)

## Proyecto: crear un gráfico de red con D3.js

> Esta carpeta de la lección incluye una `solution` carpeta donde puedes encontrar el proyecto terminado como referencia.

1. Sigue las instrucciones del archivo README.md en la raíz de la carpeta inicial. Asegúrate de tener NPM y Node.js instalados y funcionando en tu máquina antes de instalar las dependencias del proyecto.

2. Abre la `starter/src` carpeta. Encontrarás una `assets` carpeta donde puedes encontrar un archivo .json con todas las cartas de la novela, numeradas y anotadas con los campos «to» y «from».

3. Completa el código en `components/Nodes.vue` para habilitar la visualización. Busca el método llamado `createLinks()` y añade el siguiente código.

Crea una tabla de búsqueda que asocie el nombre de cada personaje con su ID de nodo y, después, crea un enlace por cada carta. Los nombres deben coincidir exactamente: el conjunto de datos usa de forma coherente `Cécile Volanges`, incluso en la carta 1 (que originalmente se escribía `Cécile de Volanges`). Comprueba ambos extremos antes de crear una arista; nunca sustituyas un nombre desconocido por el nodo cero ni reutilices los extremos de la carta anterior.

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

`Map.has` distingue un nombre desconocido de un ID válido `0`. Sustituir `this.links` también evita las aristas duplicadas si vuelves a crear el grafo. La solución de referencia extrae este algoritmo en `src/graph.mjs` para que pueda probarse sin un navegador. Desde el directorio de esta lección, ejecuta `node --test tests/graph.test.mjs`: ambos conjuntos de datos deben producir 176 enlaces identificados correctamente entre 15 personajes. Las cartas repetidas entre los mismos personajes siguen siendo aristas separadas.

Para consultar información opcional sobre los arreglos de JavaScript y los eventos del navegador, visita [Desarrollo web para principiantes](https://github.com/microsoft/Web-Dev-For-Beginners). Este recurso complementa el ejercicio de visualización, pero no lo sustituye.

Ejecuta `npm run serve` desde el directorio inicial y examina el grafo. Compara varios enlaces con los registros de las cartas antes de interpretar la red.

## 🚀 Desafío

Explora internet para descubrir visualizaciones engañosas. ¿Cómo engaña el autor al usuario y lo hace intencionadamente? Prueba a corregir las visualizaciones para mostrar cómo deberían verse.

## [Cuestionario posterior a la lección](https://ff-quizzes.netlify.app/en/ds/quiz/25)

## Repaso y estudio autónomo

Aquí tienes algunos artículos sobre visualización de datos engañosa:

https://gizmodo.com/how-to-lie-with-data-visualization-1563576606

http://ixd.prattsi.org/2017/12/visual-lies-usability-in-deceptive-data-visualizations/

Explora estas visualizaciones de bienes y artefactos históricos:

https://handbook.pubpub.org/

Lee este artículo sobre cómo la animación puede mejorar tus visualizaciones:

https://medium.com/@EvanSinar/use-animation-to-supercharge-data-visualization-cd905a882ad4

## Tarea

[Crea tu propia visualización personalizada](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->