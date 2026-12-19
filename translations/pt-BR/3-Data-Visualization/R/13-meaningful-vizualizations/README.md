# Criando visualizações significativas

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../../translated_images/pt-BR/13-MeaningfulViz.4db6f1997e519908.webp)|
|:---:|
| Visualizações significativas - _Esquema visual por [@nitya](https://twitter.com/nitya)_ |

> "Se você torturar os dados por tempo suficiente, eles confessarão qualquer coisa" -- [Ronald Coase](https://en.wikiquote.org/wiki/Ronald_Coase)

Uma das habilidades básicas de um cientista de dados é a capacidade de criar uma visualização significativa que ajude a responder às perguntas que você possa ter. Antes de visualizar seus dados, é preciso garantir que eles tenham sido limpos e preparados, como você fez nas lições anteriores. Depois disso, você pode começar a decidir qual é a melhor forma de apresentar os dados.

Nesta lição, você vai revisar:

1. Como escolher o tipo certo de gráfico
2. Como evitar gráficos enganosos
3. Como trabalhar com cores
4. Como estilizar seus gráficos para facilitar a leitura
5. Quando a animação ou o 3D ajudam e quando ocultam os dados
6. Como criar uma visualização criativa

## [Questionário pré-aula](https://ff-quizzes.netlify.app/en/ds/quiz/24)

## Escolha o tipo certo de gráfico

Nas lições anteriores, você usou ggplot2 e o R base para criar gráficos. Escolha o [tipo certo de gráfico](https://chartio.com/learn/charts/how-to-select-a-data-vizualization/) para a pergunta que você está fazendo, usando esta tabela:

| Você precisa:               | Use:                 |
| -------------------------- | ------------------------------- |
| Mostrar tendências dos dados ao longo do tempo | Linha                            |
| Comparar categorias         | Barras com linha de base zero        |
| Comparar totais e partes   | Barras, barras empilhadas                |
| Mostrar relações         | Dispersão; use facetas para comparar grupos |
| Mostrar distribuições         | Histograma, caixa, violino          |
| Mostrar proporções           | Barras; pizza, rosca ou waffle para poucas partes de um todo |

> ✅ Converta textos numéricos em números antes de plotar e confira as unidades e os valores ausentes. Use linhas somente quando conectar as observações fizer sentido, como em uma sequência temporal; nomes de categorias não formam automaticamente uma escala contínua.

## Evite enganar

Mesmo que um cientista de dados tenha o cuidado de escolher o gráfico certo para os dados certos, há muitas maneiras de exibir os dados para comprovar um argumento, muitas vezes prejudicando os próprios dados. Há muitos exemplos de gráficos e infográficos enganosos!

[![Como os gráficos mentem, de Alberto Cairo](../../../../../translated_images/pt-BR/tornado.2880ffc7f135f82b.webp)](https://www.youtube.com/watch?v=oX74Nge8Wkw "How charts lie")

> 🎥 Clique na imagem acima para assistir a uma palestra sobre gráficos enganosos

Este gráfico inverte o eixo X para mostrar o oposto da verdade, com base nas datas:

![gráfico ruim 1](../../../../../translated_images/pt-BR/bad-chart-1.596bc93425a8ac30.webp)

[Este gráfico](https://media.firstcoastnews.com/assets/WTLV/images/170ae16f-4643-438f-b689-50d66ca6a8d8/170ae16f-4643-438f-b689-50d66ca6a8d8_1140x641.jpg) é ainda mais enganoso, pois o olhar é atraído para a direita e leva à conclusão de que, ao longo do tempo, os casos de COVID diminuíram nos vários condados. Na verdade, se você observar as datas com atenção, verá que elas foram reorganizadas para criar essa tendência enganosa de queda.

![gráfico ruim 2](../../../../../translated_images/pt-BR/bad-chart-2.62edf4d2f30f4e51.webp)

Este exemplo usa cores e um eixo vertical invertido: as contagens maiores de mortes aparecem mais abaixo na página. Isso pode fazer um aumento parecer uma queda. O momento em que uma lei aparece no gráfico não prova, por si só, que ela causou uma mudança:

![gráfico ruim 3](../../../../../translated_images/pt-BR/bad-chart-3.e201e2e915a230bc.webp)

Este gráfico estranho mostra como as proporções podem ser manipuladas, com resultados hilários:

![gráfico ruim 4](../../../../../translated_images/pt-BR/bad-chart-4.8872b2b881ffa96c.webp)

Uma **correlação espúria** é uma associação estatística aparente que não demonstra uma relação causal significativa. [Correlações espúrias](https://tylervigen.com/spurious-correlations) ilustra isso com séries temporais sem relação entre si, como taxas de divórcio e consumo de margarina. Um grupo do Reddit também reúne [gráficos enganosos ou confusos](https://www.reddit.com/r/dataisugly/top/?t=all).

É importante entender como é fácil enganar o olhar com gráficos enganosos. Mesmo quando a intenção do cientista de dados é boa, a escolha de um tipo de gráfico inadequado, como um gráfico de pizza com categorias demais, pode induzir ao erro.

## Cores

No gráfico sobre violência armada na Flórida, acima, você viu como as cores podem acrescentar uma camada de significado aos gráficos, especialmente àqueles que não foram criados com bibliotecas como ggplot2 e RColorBrewer, que incluem diversas bibliotecas e paletas de cores testadas. Se você estiver criando um gráfico manualmente, estude um pouco a [teoria das cores](https://colormatters.com/color-and-design/basic-color-theory)

> ✅ Não dependa apenas das cores. Use rótulos diretos, formas de marcadores ou estilos de linha distinguíveis, contraste adequado e um resumo em texto ou uma tabela de dados. As dicas de ferramenta devem complementar as informações disponíveis, não substituí-las.

O significado das cores varia conforme a cultura e o contexto; vermelho nem sempre significa perigo, nem verde significa sucesso. Explique o que as cores representam com rótulos, em vez de esperar que os leitores deduzam isso.

Escolha uma paleta adequada ao tipo de variável que você tem:

| Variável | Paleta | Exemplo |
| --- | --- | --- |
| Categorias sem ordem | Cores distintas, sem indicar uma classificação | Espécies de aves |
| Valores numéricos ordenados | Sequencial: progressão clara do claro ao escuro | Produção de baixa a alta |
| Valores em torno de um ponto médio significativo | Divergente: duas direções que se afastam de um centro neutro | Variação abaixo ou acima de zero |

## Estilizando seus gráficos para facilitar a leitura

Os gráficos não são significativos se não forem legíveis. Escolha um tamanho que mantenha os rótulos fáceis de ler. Se uma variável categórica tiver muitos rótulos longos, como nomes de estados, use barras horizontais ou divida o gráfico em painéis menores.

Identifique os eixos, inclua uma legenda se necessário e ofereça dicas de ferramenta para facilitar a compreensão dos dados.

Se os rótulos forem longos, experimente quebrar as linhas antes de girá-los. O pacote opcional [plot3D](https://cran.r-project.org/web/packages/plot3D/index.html) pode plotar dados tridimensionais, mas a perspectiva pode ocultar pontos e distorcer comparações. Prefira uma visualização bidimensional ou painéis pequenos, a menos que a terceira dimensão responda à sua pergunta. Esta lição não exige a instalação do plot3D.

![gráficos 3D](../../../../../translated_images/pt-BR/3d.db1734c151eee87d.webp)

## Animação e exibição de gráficos 3D

A animação pode ajudar os leitores a acompanhar uma transição, mas também pode distrair ou dificultar a memorização de comparações. Ao criar um gráfico animado, ofereça controles de pausa, respeite as preferências de movimento reduzido e forneça um resumo estático.

Um exemplo histórico é o *Bussed Out*, do Guardian, que combina mapas e gráficos interativos com um artigo rolável para investigar programas que realocam pessoas em situação de rua pelos Estados Unidos. Considere-o um exemplo de narrativa, não um guia atual de configuração de bibliotecas.

![transporte de pessoas em situação de rua](../../../../../translated_images/pt-BR/busing.8157cf1bc89a3f65.webp)

> "Bussed Out: How America Moves its Homeless", do [Guardian](https://www.theguardian.com/us-news/ng-interactive/2017/dec/20/bussed-out-america-moves-homeless-people-country-study). Visualizações de Nadieh Bremer e Shirley Wu

Esta lição não é suficiente para ensinar em profundidade essas poderosas bibliotecas de visualização, mas experimente usar D3 em um aplicativo Vue.js com uma biblioteca para exibir uma visualização animada em rede social do livro "Ligações Perigosas".

> *As Ligações Perigosas* (1782), de Choderlos de Laclos, é um **romance epistolar**: — uma história contada por meio de cartas. Entre seus personagens estão o visconde de Valmont e a marquesa de Merteuil. Mapear remetentes e destinatários permite explorar quem se comunica com quem, sem tratar o grafo como um relato completo da história.

Você vai concluir um aplicativo web usando [vue-d3-network](https://github.com/emiliorizzo/vue-d3-network), D3 e a compilação de compatibilidade do Vue. Um **nó** representa um personagem; um **link**, ou aresta representa uma carta. Uma simulação de forças move os nós para produzir um layout legível. Arrastar os nós altera suas posições, não os dados subjacentes da correspondência. As distâncias são escolhas de layout, não medidas de amizade ou importância.

O componente de grafo antigo foi mantido para este exercício; ele não é apresentado como uma implementação nativa do Vue 3. Use as dependências incluídas no projeto em vez de substituí-las por versões de um tutorial externo. A visualização animada não oferece uma alternativa acessível completa: ao adaptá-la para outras pessoas, inclua uma tabela de remetentes e destinatários e um resumo em texto.

![ligações](../../../../../translated_images/pt-BR/liaisons.90ce7360bcf84765.webp)

## Projeto: crie um gráfico para mostrar uma rede usando D3.js

> Esta trilha de R compartilha o [projeto inicial](../../13-meaningful-visualizations/starter/README.md) e a [solução](../../13-meaningful-visualizations/solution/README.md) com a trilha de Python; não há aplicativos web locais separados.

1. Siga as instruções no README do projeto inicial compartilhado, indicado no link acima. Antes de instalar as dependências do projeto, verifique se você tem npm e uma versão compatível do Node.js.

2. Abra `3-Data-Visualization/13-meaningful-visualizations/starter/src`. A `assets` pasta contém as cartas numeradas, com anotações de 'para' e 'de'.

3. Preencha `createLinks()` em `components/Nodes.vue` usando a tabela de consulta abaixo. Os nomes devem corresponder exatamente; os dois conjuntos de dados usam consistentemente `Cécile Volanges` (inclusive na carta 1, cuja grafia original era `Cécile de Volanges`).

Crie uma tabela de consulta que associe nomes de personagens a IDs de nós e, em seguida, crie uma entrada no array `links` para cada carta. Rejeite nomes não reconhecidos em vez de conectar silenciosamente uma carta ao personagem errado:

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

Verifique se o nome está presente com `Map.has`: o ID do nó `0` é válido, mas um nome desconhecido deve gerar um erro, em vez de reutilizar os pontos finais da carta anterior. Recrie o array em vez de duplicar as arestas. Consulte a [lição compartilhada](../../13-meaningful-visualizations/README.md) para ver o comando de teste de regressão do grafo e os 176 links esperados entre 15 nós.

Execute `npm run serve` no diretório do projeto inicial compartilhado e examine o grafo. Compare vários links com os registros das cartas antes de interpretar a rede.

## 🚀 Desafio

Explore a internet para descobrir visualizações enganosas. Como o autor engana o usuário, e isso é intencional? Tente corrigir as visualizações para mostrar como elas deveriam ser.

## [Questionário pós-aula](https://ff-quizzes.netlify.app/en/ds/quiz/25)

## Revisão e estudo individual

Aqui estão alguns artigos sobre visualização enganosa de dados:

https://gizmodo.com/how-to-lie-with-data-visualization-1563576606

http://ixd.prattsi.org/2017/12/visual-lies-usability-in-deceptive-data-visualizations/

Explore estas visualizações de bens e artefatos históricos:

https://handbook.pubpub.org/

Leia este artigo sobre como a animação pode aprimorar suas visualizações:

https://medium.com/@EvanSinar/use-animation-to-supercharge-data-visualization-cd905a882ad4

## Tarefa

[Crie sua própria visualização personalizada](../../13-meaningful-visualizations/assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->