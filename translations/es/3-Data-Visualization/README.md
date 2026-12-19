# Visualizaciones

![una abeja sobre una flor de lavanda](../../../translated_images/es/bee.0aa1d91132b12e3a.webp)
> Foto de <a href="https://unsplash.com/@jenna2980?utm_source=unsplash&utm_medium=referral&utm_content=creditCopyText">Jenna Lee</a> en <a href="https://unsplash.com/s/photos/bees-in-a-meadow?utm_source=unsplash&utm_medium=referral&utm_content=creditCopyText">Unsplash</a>


Visualizar datos es una de las tareas más importantes de un científico de datos. Una imagen vale más que mil palabras, y una visualización puede ayudarte a identificar todo tipo de aspectos interesantes de tus datos, como picos, valores atípicos, agrupaciones, tendencias y más, que pueden ayudarte a comprender la historia que intentan contar tus datos.

En estas cinco lecciones, explorarás datos procedentes de la naturaleza y crearás visualizaciones interesantes y atractivas con diversas técnicas.

Prepara el [entorno compartido de Python](../INSTALLATION.md) antes de abrir los notebooks (pandas, NumPy, Matplotlib, Seaborn y PyWaffle). Ejecuta cada notebook con su propio directorio como directorio de trabajo: los ejemplos de README de las lecciones usan `../../data`, mientras que los notebooks de referencia de `solution` usan `../../../data`. Los notebooks iniciales que solo contienen encabezados dejan intencionalmente el análisis en tus manos. Para los paquetes de R, los directorios de trabajo y las comprobaciones de ejecución, sigue la [guía de configuración de R](R/README.md).

Ejecuta las comprobaciones específicas de Python desde la raíz del repositorio con `python -m unittest discover -s 3-Data-Visualization/tests -v`. Ejecutan los cuatro notebooks de referencia, el notebook de correlación y los bloques de código de las lecciones de Python en inglés; guardan los gráficos generados en `artifacts`ignorado y comprueban los resultados numéricos. Para seguir practicando con la predicción clásica, el curso de Microsoft [Aprendizaje automático para principiantes](https://github.com/microsoft/ML-For-Beginners) se basa en estas habilidades de exploración de datos.

| Número del tema | Tema | Lección enlazada | Autor |
| :-----------: | :--: | :-----------: | :----: |
| 1. | Visualización de cantidades | <ul> <li> [Python](09-visualization-quantities/README.md)</li>  <li>[R](../../../3-Data-Visualization/R/09-visualization-quantities) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 2. | Visualización de distribuciones | <ul> <li> [Python](10-visualization-distributions/README.md)</li>  <li>[R](../../../3-Data-Visualization/R/10-visualization-distributions) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 3. | Visualización de proporciones | <ul> <li> [Python](11-visualization-proportions/README.md)</li>  <li>[R](R/11-visualization-proportions/README.md) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 4. | Visualización de relaciones | <ul> <li> [Python](12-visualization-relationships/README.md)</li>  <li>[R](R/12-visualization-relationships/README.md) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 5. | Creación de visualizaciones con significado | <ul> <li> [Python](13-meaningful-visualizations/README.md)</li>  <li>[R](R/13-meaningful-vizualizations/README.md) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |

## Créditos

Estas lecciones de visualización fueron escritas con 🌸 por [Jen Looper](https://twitter.com/jenlooper), [Jasleen Sondhi](https://github.com/jasleen101010) y [Vidushi Gupta](https://github.com/Vidushi-Gupta).

🍯 Los datos sobre la producción de miel de EE. UU. provienen del proyecto de Jessica Li en [Kaggle](https://www.kaggle.com/jessicali9530/honey-production). Los [datos](https://usda.library.cornell.edu/concern/publications/rn301137d) se derivan del [Departamento de Agricultura de Estados Unidos](https://www.nass.usda.gov/About_NASS/index.php).

🍄 Los datos de los hongos Agaricus/y Lepiota provienen de [Kaggle](https://www.kaggle.com/hatterasdunton/mushroom-classification-updated-dataset), revisados por Hatteras Dunton. Describen muestras hipotéticas correspondientes a 23 especies de hongos con láminas, basadas en *The Audubon Society Field Guide to North American Mushrooms* (1981). El conjunto de datos original fue donado al UCI Machine Learning Repository en 1987. Es un ejercicio de análisis, no una guía para identificar hongos comestibles.

🦆 Los datos sobre las aves de Minnesota provienen de [Kaggle](https://www.kaggle.com/hannahcollins/minnesota-birds) y se extrajeron de [Wikipedia](https://en.wikipedia.org/wiki/List_of_birds_of_Minnesota) por Hannah Collins.

Todos estos conjuntos de datos se distribuyen bajo la licencia [CC0: Creative Commons](https://creativecommons.org/publicdomain/zero/1.0/).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->