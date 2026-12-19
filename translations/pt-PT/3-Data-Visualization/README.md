# Visualizações

![uma abelha numa flor de lavanda](../../../translated_images/pt-PT/bee.0aa1d91132b12e3a.webp)
> Fotografia de <a href="https://unsplash.com/@jenna2980?utm_source=unsplash&utm_medium=referral&utm_content=creditCopyText">Jenna Lee</a> no <a href="https://unsplash.com/s/photos/bees-in-a-meadow?utm_source=unsplash&utm_medium=referral&utm_content=creditCopyText">Unsplash</a>


A visualização de dados é uma das tarefas mais importantes de um cientista de dados. Uma imagem vale mais do que mil palavras, e uma visualização pode ajudar a identificar todo o tipo de aspetos interessantes nos dados, como picos, valores atípicos, agrupamentos, tendências e muito mais, que podem ajudar a compreender a história que os dados procuram contar.

Nestas cinco lições, irá explorar dados provenientes da natureza e criar visualizações interessantes e apelativas com várias técnicas.

Prepare o [ambiente Python partilhado](../INSTALLATION.md) antes de abrir os notebooks (pandas, NumPy, Matplotlib, Seaborn e PyWaffle). Execute cada notebook com o respetivo diretório como diretório de trabalho: os exemplos nos ficheiros README das lições usam `../../data`, enquanto os notebooks de referência em `solution` usam `../../../data`. Os notebooks iniciais, que contêm apenas títulos, deixam intencionalmente a análise a seu cargo. Para obter informações sobre pacotes R, diretórios de trabalho e verificações de execução, siga o [guia de configuração de R](R/README.md).

Execute as verificações Python específicas a partir da raiz do repositório com `python -m unittest discover -s 3-Data-Visualization/tests -v`. Estas executam os quatro notebooks de referência, o notebook de correlação e os blocos de código Python das lições em inglês, guardam os gráficos gerados em `artifacts`Para praticar mais a previsão clássica, o projeto da Microsoft [Aprendizagem automática para principiantes](https://github.com/microsoft/ML-For-Beginners) desenvolve estas competências de exploração de dados.

| Número do tópico | Tópico | Lição associada | Autor |
| :-----------: | :--: | :-----------: | :----: |
| 1. | Visualizar quantidades | <ul> <li> [Python](09-visualization-quantities/README.md)</li>  <li>[R](../../../3-Data-Visualization/R/09-visualization-quantities) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 2. | Visualizar distribuições | <ul> <li> [Python](10-visualization-distributions/README.md)</li>  <li>[R](../../../3-Data-Visualization/R/10-visualization-distributions) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 3. | Visualizar proporções | <ul> <li> [Python](11-visualization-proportions/README.md)</li>  <li>[R](R/11-visualization-proportions/README.md) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 4. | Visualizar relações | <ul> <li> [Python](12-visualization-relationships/README.md)</li>  <li>[R](R/12-visualization-relationships/README.md) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 5. | Criar visualizações com significado | <ul> <li> [Python](13-meaningful-visualizations/README.md)</li>  <li>[R](R/13-meaningful-vizualizations/README.md) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |

## Créditos

Estas lições sobre visualização foram escritas com 🌸 por [Jen Looper](https://twitter.com/jenlooper), [Jasleen Sondhi](https://github.com/jasleen101010) e [Vidushi Gupta](https://github.com/Vidushi-Gupta).

🍯 Os dados sobre a produção de mel nos EUA têm origem no projeto de Jessica Li no [Kaggle](https://www.kaggle.com/jessicali9530/honey-production). Os [dados](https://usda.library.cornell.edu/concern/publications/rn301137d) têm origem no [Departamento de Agricultura dos Estados Unidos](https://www.nass.usda.gov/About_NASS/index.php).

🍄 Os cogumelos Agaricus/Lepiota têm como fonte de dados [Kaggle](https://www.kaggle.com/hatterasdunton/mushroom-classification-updated-dataset), revistos por Hatteras Dunton. Descrevem amostras hipotéticas correspondentes a 23 espécies de cogumelos com lamelas, com base no *Guia de campo da Audubon Society sobre cogumelos da América do Norte* (1981). O conjunto de dados original foi doado ao UCI Machine Learning Repository em 1987. Trata-se de um exercício de análise, não de um guia para identificar cogumelos comestíveis.

🦆 Os dados sobre as aves do Minnesota são do [Kaggle](https://www.kaggle.com/hannahcollins/minnesota-birds) extraídos da [Wikipédia](https://en.wikipedia.org/wiki/List_of_birds_of_Minnesota) por Hannah Collins.

Todos estes conjuntos de dados estão licenciados ao abrigo da [CC0: Creative Commons](https://creativecommons.org/publicdomain/zero/1.0/).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->