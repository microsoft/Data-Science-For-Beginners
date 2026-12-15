# Criando visualizações significativas

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/pt-BR/13-MeaningfulViz.4db6f1997e519908.webp)|
|:---:|
| Visualizações significativas - _Esboço de [@nitya](https://twitter.com/nitya)_ |

> "Se você torturar os dados por tempo suficiente, eles confessarão qualquer coisa" -- [Ronald Coase](https://en.wikiquote.org/wiki/Ronald_Coase)

Uma das habilidades básicas de um cientista de dados é saber criar uma visualização significativa que ajude a responder às perguntas que você possa ter. Antes de visualizar seus dados, é preciso garantir que eles tenham sido limpos e preparados, como você fez nas lições anteriores. Depois disso, você pode começar a decidir qual é a melhor maneira de apresentar os dados.

Nesta lição, você vai revisar:

1. Como escolher o tipo certo de gráfico
2. Como evitar gráficos enganosos
3. Como trabalhar com cores
4. Como estilizar seus gráficos para facilitar a leitura
5. Quando animações ou 3D ajudam e quando ocultam os dados
6. Como criar uma visualização criativa

## [Questionário pré-aula](https://ff-quizzes.netlify.app/en/ds/quiz/24)

## Escolha o tipo certo de gráfico

Nas lições anteriores, você experimentou criar vários tipos de visualizações de dados interessantes usando Matplotlib e Seaborn para fazer gráficos. Em geral, você pode escolher o [tipo certo de gráfico](https://chartio.com/learn/charts/how-to-select-a-data-vizualization/) para a pergunta que está fazendo usando esta tabela:

| Você precisa:               | Use:                 |
| -------------------------- | ------------------------------- |
| Exibir tendências dos dados ao longo do tempo | Linha                            |
| Comparar categorias         | Barras com linha de base zero        |
| Comparar totais e partes   | Barras, barras empilhadas                |
| Exibir relações         | Dispersão; use facetas para comparar grupos |
| Exibir distribuições         | Histograma, caixa, violino          |
| Exibir proporções           | Barras; pizza, rosca ou waffle para poucas partes de um todo |

> ✅ Converta textos numéricos em números antes de plotar e confira as unidades e os valores ausentes. Use linhas somente quando conectar observações fizer sentido, como em uma sequência temporal; nomes de categorias não formam automaticamente uma escala contínua.

## Evite enganar

Mesmo que um cientista de dados tenha o cuidado de escolher o gráfico certo para os dados certos, há muitas maneiras de exibir os dados de modo a provar um ponto, muitas vezes prejudicando os próprios dados. Há muitos exemplos de gráficos e infográficos enganosos!

[![Como os gráficos mentem, de Alberto Cairo](../../../../translated_images/pt-BR/tornado.9f42168791208f97.webp)](https://www.youtube.com/watch?v=oX74Nge8Wkw "How charts lie")

> 🎥 Clique na imagem acima para assistir a uma palestra sobre gráficos enganosos

Este gráfico inverte o eixo X para mostrar o oposto da verdade, com base nas datas:

![gráfico ruim 1](../../../../translated_images/pt-BR/bad-chart-1.93130f495b748bed.webp)

[Este gráfico](https://media.firstcoastnews.com/assets/WTLV/images/170ae16f-4643-438f-b689-50d66ca6a8d8/170ae16f-4643-438f-b689-50d66ca6a8d8_1140x641.jpg) é ainda mais enganoso, pois o olhar é levado para a direita, dando a entender que, ao longo do tempo, os casos de COVID diminuíram nos vários condados. Na verdade, se você observar as datas com atenção, verá que elas foram reorganizadas para criar essa tendência enganosa de queda.

![gráfico ruim 2](../../../../translated_images/pt-BR/bad-chart-2.c20e36dd4e6f617c.webp)

Este exemplo usa cores e um eixo vertical invertido: os números maiores de mortes aparecem mais abaixo na página. Isso pode fazer um aumento parecer uma diminuição. A presença de uma lei no gráfico, por si só, não demonstra que ela causou uma mudança:

![gráfico ruim 3](../../../../translated_images/pt-BR/bad-chart-3.6865d0afac4108d7.webp)

Este gráfico estranho mostra como as proporções podem ser manipuladas, com resultados hilários:

![gráfico ruim 4](../../../../translated_images/pt-BR/bad-chart-4.68cfdf4011b45447.webp)

Uma **correlação espúria** é uma associação estatística aparente que não comprova uma relação causal significativa. [Correlações espúrias](https://tylervigen.com/spurious-correlations) ilustra isso com séries temporais sem relação entre si, como taxas de divórcio e consumo de margarina. Um grupo no Reddit também reúne [gráficos enganosos ou confusos](https://www.reddit.com/r/dataisugly/top/?t=all).

É importante entender como os gráficos enganosos podem facilmente iludir o olhar. Mesmo que a intenção do cientista de dados seja boa, a escolha de um tipo de gráfico inadequado, como um gráfico de pizza com categorias demais, pode ser enganosa.

## Cores

No gráfico sobre violência armada na Flórida acima, você viu como as cores podem acrescentar uma camada de significado aos gráficos, especialmente aos que não foram criados com bibliotecas como Matplotlib e Seaborn, que incluem várias bibliotecas e paletas de cores avaliadas. Se você estiver criando um gráfico à mão, estude um pouco a [teoria das cores](https://colormatters.com/color-and-design/basic-color-theory)

> ✅ Não dependa apenas das cores. Adicione rótulos diretos, formas de marcadores ou estilos de linha distinguíveis, contraste adequado e um resumo em texto ou uma tabela de dados. As dicas de ferramenta devem complementar, não substituir, as informações disponíveis sem passar o cursor sobre elas.

Os significados das cores variam entre culturas e contextos; vermelho nem sempre significa perigo, assim como verde nem sempre significa sucesso. Explique o mapeamento com rótulos em vez de esperar que os leitores o deduzam.

Escolha uma paleta adequada ao tipo de variável:

| Variável | Paleta | Exemplo |
| --- | --- | --- |
| Categorias sem ordem | Cores distintas sem sugerir uma classificação | Espécies de aves |
| Valores numéricos ordenados | Sequencial: progressão clara do claro para o escuro | Produção de baixa a alta |
| Valores em torno de um ponto médio significativo | Divergente: duas direções que partem de um centro neutro | Variação abaixo ou acima de zero |

## Estilize seus gráficos para facilitar a leitura

Os gráficos não são significativos se não forem legíveis. Escolha um tamanho que mantenha os rótulos fáceis de ler. Se uma variável categórica tiver muitos rótulos longos, como nomes de estados, use barras horizontais ou divida o gráfico em painéis menores.

Identifique os eixos, inclua uma legenda se necessário e ofereça dicas de ferramenta para facilitar a compreensão dos dados.

Se os rótulos forem longos, experimente quebrá-los em linhas antes de girá-los. [O conjunto de ferramentas 3D do Matplotlib](https://matplotlib.org/stable/tutorials/toolkits/mplot3d.html) pode plotar dados tridimensionais, mas a perspectiva pode ocultar pontos e distorcer comparações. Prefira uma visualização bidimensional ou painéis pequenos, a menos que a terceira dimensão ajude a responder à sua pergunta.

![gráficos 3D](../../../../translated_images/pt-BR/3d.0cec12bcc60f0ce7.webp)

## Exibição de gráficos com animação e em 3D

A animação pode ajudar os leitores a acompanhar uma transição, mas também pode distrair ou dificultar a memorização de comparações. Ao criar um gráfico animado, ofereça controles de pausa, respeite as preferências de movimento reduzido e forneça um resumo estático.

Um exemplo histórico é *Bussed Out*, do Guardian, que combina mapas e gráficos interativos com um artigo rolável para investigar programas que transferem pessoas em situação de rua pelos Estados Unidos. Considere este um exemplo de narrativa, não um guia atual de configuração de bibliotecas.

![transferência de pessoas em situação de rua](../../../../translated_images/pt-BR/busing.7b9e3b41cd4b981c.webp)

> "Bussed Out: How America Moves its Homeless", do [Guardian](https://www.theguardian.com/us-news/ng-interactive/2017/dec/20/bussed-out-america-moves-homeless-people-country-study). Visualizações de Nadieh Bremer e Shirley Wu

Esta lição não é suficiente para ensinar em profundidade essas poderosas bibliotecas de visualização, mas experimente usar D3 em um aplicativo Vue.js com uma biblioteca para exibir uma visualização do livro "Ligações Perigosas" como uma rede social animada.

> *Ligações Perigosas* (1782), de Choderlos de Laclos, é um **romance epistolar**: uma história contada por meio de cartas. Entre seus personagens estão o Visconde de Valmont e a Marquesa de Merteuil. Mapear remetentes e destinatários permite explorar quem se comunica com quem, sem tratar o grafo como um relato completo da história.

Você vai concluir um aplicativo Web usando [vue-d3-network](https://github.com/emiliorizzo/vue-d3-network), D3 e a compilação de compatibilidade do Vue. Um **nó** representa um personagem; uma **ligação**, ou aresta representa uma carta. Uma simulação de forças movimenta os nós para produzir um layout legível. Arrastar os nós altera suas posições, não os dados da correspondência subjacente. As distâncias são escolhas de layout, não medidas de amizade ou importância.

O componente de grafo mais antigo foi mantido para este exercício, não é apresentado como uma implementação nativa do Vue 3. Use as dependências incluídas no projeto em vez de substituir versões por aquelas de um tutorial externo. A visualização animada não oferece uma alternativa acessível completa: ao adaptá-la para outras pessoas, inclua uma tabela de remetentes e destinatários e um resumo em texto.

![ligações](../../../../translated_images/pt-BR/liaisons.7b440b28f6d07ea4.webp)

## Projeto: crie um gráfico para mostrar uma rede usando D3.js

> Esta pasta da lição inclui uma `solution` pasta onde você pode encontrar o projeto concluído, para consulta.

1. Siga as instruções no arquivo README.md, na raiz da pasta inicial. Antes de instalar as dependências do projeto, verifique se o NPM e o Node.js estão funcionando no computador.

2. Abra a `starter/src` pasta. Você encontrará uma `assets` pasta onde há um arquivo .json com todas as cartas do romance, numeradas e anotadas com os campos 'to' e 'from'.

3. Conclua o código em `components/Nodes.vue` para habilitar a visualização. Procure o método chamado `createLinks()` e adicione o seguinte código.

Crie um mapeamento do nome de cada personagem para o ID do nó e, em seguida, crie um link para cada carta. Os nomes devem corresponder exatamente: o conjunto de dados usa consistentemente `Cécile Volanges`, inclusive na carta 1 (cuja grafia na fonte era `Cécile de Volanges`). Confira as duas extremidades antes de criar uma aresta; nunca substitua um nó desconhecido pelo nó zero nem reutilize as extremidades da carta anterior.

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

`Map.has` distingue um nome desconhecido de um ID válido `0`. Substituir `this.links` também evita arestas duplicadas se você recriar o grafo. A solução de referência extrai esse algoritmo para `src/graph.mjs` para que possa ser testado sem um navegador. No diretório desta lição, execute `node --test tests/graph.test.mjs`: os dois conjuntos de dados devem produzir 176 links identificados corretamente entre 15 personagens. Cartas repetidas entre os mesmos personagens continuam sendo arestas separadas.

Para consultar uma introdução opcional às matrizes de JavaScript e aos eventos do navegador, veja o material da Microsoft [Desenvolvimento Web para Iniciantes](https://github.com/microsoft/Web-Dev-For-Beginners). Esse material complementa, mas não substitui, o exercício de visualização.

Execute `npm run serve` a partir do diretório inicial e inspecione o grafo. Compare vários links com os registros das cartas antes de interpretar a rede.

## 🚀 Desafio

Explore a internet para encontrar visualizações enganosas. Como o autor engana o usuário e isso é intencional? Experimente corrigir as visualizações para mostrar como deveriam ser.

## [Questionário pós-aula](https://ff-quizzes.netlify.app/en/ds/quiz/25)

## Revisão e estudo autônomo

Veja alguns artigos sobre visualização enganosa de dados:

https://gizmodo.com/how-to-lie-with-data-visualization-1563576606

http://ixd.prattsi.org/2017/12/visual-lies-usability-in-deceptive-data-visualizations/

Explore estas visualizações de artefatos e bens históricos:

https://handbook.pubpub.org/

Leia este artigo sobre como a animação pode aprimorar suas visualizações:

https://medium.com/@EvanSinar/use-animation-to-supercharge-data-visualization-cd905a882ad4

## Tarefa

[Crie sua própria visualização personalizada](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->