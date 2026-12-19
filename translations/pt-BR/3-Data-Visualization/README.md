# Visualizações

![uma abelha em uma flor de lavanda](../../../translated_images/pt-BR/bee.0aa1d91132b12e3a.webp)
> Foto de <a href="https://unsplash.com/@jenna2980?utm_source=unsplash&utm_medium=referral&utm_content=creditCopyText">Jenna Lee</a> no <a href="https://unsplash.com/s/photos/bees-in-a-meadow?utm_source=unsplash&utm_medium=referral&utm_content=creditCopyText">Unsplash</a>


A visualização de dados é uma das tarefas mais importantes de um cientista de dados. Uma imagem vale mais que mil palavras, e uma visualização pode ajudar você a identificar todos os tipos de aspectos interessantes dos seus dados, como picos, valores atípicos, agrupamentos, tendências e muito mais, ajudando a entender a história que seus dados tentam contar.

Nestas cinco lições, você explorará dados provenientes da natureza e criará visualizações interessantes e bonitas usando diversas técnicas.

Prepare o [ambiente Python compartilhado](../INSTALLATION.md) antes de abrir os notebooks (pandas, NumPy, Matplotlib, Seaborn e PyWaffle). Execute cada notebook usando seu próprio diretório como diretório de trabalho: os exemplos nos arquivos README das lições usam `../../data`, enquanto os notebooks de referência em `solution` usam `../../../data`. Os notebooks iniciais, que contêm apenas títulos, deixam intencionalmente a análise a seu cargo. Para pacotes R, diretórios de trabalho e verificações de execução, siga o [guia de configuração do R](R/README.md).

Execute as verificações específicas de Python a partir da raiz do repositório com `python -m unittest discover -s 3-Data-Visualization/tests -v`. Elas executam os quatro notebooks de referência, o notebook de correlação e os blocos de código Python em inglês das lições, salvam os gráficos gerados em `artifacts`, e verificam os resultados numéricos. Para praticar mais com previsões clássicas, o curso da Microsoft [Aprendizado de Máquina para Iniciantes](https://github.com/microsoft/ML-For-Beginners) amplia essas habilidades de exploração de dados.

| Número do tópico | Tópico | Lição vinculada | Autor |
| :-----------: | :--: | :-----------: | :----: |
| 1. | Visualizando quantidades | <ul> <li> [Python](09-visualization-quantities/README.md)</li>  <li>[R](../../../3-Data-Visualization/R/09-visualization-quantities) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 2. | Visualizando distribuições | <ul> <li> [Python](10-visualization-distributions/README.md)</li>  <li>[R](../../../3-Data-Visualization/R/10-visualization-distributions) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 3. | Visualizando proporções | <ul> <li> [Python](11-visualization-proportions/README.md)</li>  <li>[R](R/11-visualization-proportions/README.md) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 4. | Visualizando relações | <ul> <li> [Python](12-visualization-relationships/README.md)</li>  <li>[R](R/12-visualization-relationships/README.md) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 5. | Criando visualizações significativas | <ul> <li> [Python](13-meaningful-visualizations/README.md)</li>  <li>[R](R/13-meaningful-vizualizations/README.md) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |

## Créditos

Estas lições de visualização foram escritas com 🌸 por [Jen Looper](https://twitter.com/jenlooper), [Jasleen Sondhi](https://github.com/jasleen101010) e [Vidushi Gupta](https://github.com/Vidushi-Gupta).

🍯 Os dados sobre a produção de mel nos EUA têm como fonte o projeto de Jessica Li no [Kaggle](https://www.kaggle.com/jessicali9530/honey-production). Os [dados](https://usda.library.cornell.edu/concern/publications/rn301137d) são derivados do [Departamento de Agricultura dos Estados Unidos](https://www.nass.usda.gov/About_NASS/index.php).

🍄 Os dados sobre cogumelos Agaricus/e Lepiota têm como fonte o [Kaggle](https://www.kaggle.com/hatterasdunton/mushroom-classification-updated-dataset), com revisão de Hatteras Dunton. Eles descrevem amostras hipotéticas correspondentes a 23 espécies de cogumelos com lamelas, com base em *The Audubon Society Field Guide to North American Mushrooms* (1981). O conjunto de dados original foi doado ao UCI Machine Learning Repository em 1987. Trata-se de um exercício de análise, não de um guia para identificar cogumelos comestíveis.

🦆 Os dados sobre as aves de Minnesota são do [Kaggle](https://www.kaggle.com/hannahcollins/minnesota-birds) extraídos da [Wikipedia](https://en.wikipedia.org/wiki/List_of_birds_of_Minnesota) por Hannah Collins.

Todos esses conjuntos de dados estão licenciados sob [CC0: Creative Commons](https://creativecommons.org/publicdomain/zero/1.0/).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->