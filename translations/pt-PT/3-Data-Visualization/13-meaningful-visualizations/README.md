# Criar visualizações significativas

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/pt-PT/13-MeaningfulViz.4db6f1997e519908.webp)|
|:---:|
| Visualizações significativas - _Esquema visual de [@nitya](https://twitter.com/nitya)_ |

> «Se torturarmos os dados durante tempo suficiente, eles confessarão qualquer coisa» — [Ronald Coase](https://en.wikiquote.org/wiki/Ronald_Coase)

Uma das competências básicas de um cientista de dados é a capacidade de criar uma visualização de dados significativa que ajude a responder às perguntas que possa ter. Antes de visualizar os seus dados, tem de garantir que foram limpos e preparados, tal como fez nas lições anteriores. Depois disso, pode começar a decidir qual a melhor forma de apresentar os dados.

Nesta lição, irá rever:

1. Como escolher o tipo de gráfico adequado
2. Como evitar gráficos enganadores
3. Como trabalhar com cores
4. Como formatar os gráficos para facilitar a leitura
5. Quando a animação ou o 3D ajudam e quando ocultam os dados
6. Como criar uma visualização criativa

## [Questionário pré-aula](https://ff-quizzes.netlify.app/en/ds/quiz/24)

## Escolher o tipo de gráfico adequado

Nas lições anteriores, experimentou criar todo o tipo de visualizações de dados interessantes com Matplotlib e Seaborn para representar os gráficos. Em geral, pode selecionar o [tipo de gráfico adequado](https://chartio.com/learn/charts/how-to-select-a-data-vizualization/) à pergunta que está a fazer, usando esta tabela:

| O que pretende fazer:               | Deve utilizar:                 |
| -------------------------- | ------------------------------- |
| Mostrar tendências dos dados ao longo do tempo | Linhas                            |
| Comparar categorias         | Barras com uma linha de base a zero        |
| Comparar totais e partes   | Barras, barras empilhadas                |
| Mostrar relações         | Dispersão; use facetas para comparar grupos |
| Mostrar distribuições         | Histograma, caixa, violino          |
| Mostrar proporções           | Barras; circular, anel ou waffle para algumas partes de um todo |

> ✅ Converta o texto numérico em números antes de criar o gráfico e verifique as unidades e os valores em falta. Utilize linhas apenas quando fizer sentido ligar as observações, como numa sequência temporal; os nomes das categorias não constituem automaticamente uma escala contínua.

## Evitar interpretações enganadoras

Mesmo que um cientista de dados tenha o cuidado de escolher o gráfico certo para os dados certos, há muitas formas de apresentar os dados de modo a defender um ponto de vista, muitas vezes à custa de comprometer os próprios dados. Existem muitos exemplos de gráficos e infografias enganadores!

[![Como os gráficos mentem, de Alberto Cairo](../../../../translated_images/pt-PT/tornado.9f42168791208f97.webp)](https://www.youtube.com/watch?v=oX74Nge8Wkw "How charts lie")

> 🎥 Clique na imagem acima para ver uma palestra sobre gráficos enganadores

Este gráfico inverte o eixo X para mostrar o oposto da realidade, com base na data:

![gráfico incorreto 1](../../../../translated_images/pt-PT/bad-chart-1.93130f495b748bed.webp)

[Este gráfico](https://media.firstcoastnews.com/assets/WTLV/images/170ae16f-4643-438f-b689-50d66ca6a8d8/170ae16f-4643-438f-b689-50d66ca6a8d8_1140x641.jpg) é ainda mais enganador, pois o olhar é atraído para a direita, levando à conclusão de que, ao longo do tempo, os casos de COVID diminuíram nos vários condados. Na verdade, se observar atentamente as datas, verá que foram reorganizadas para criar essa tendência descendente enganadora.

![gráfico incorreto 2](../../../../translated_images/pt-PT/bad-chart-2.c20e36dd4e6f617c.webp)

Este exemplo utiliza cores e um eixo vertical invertido: os números mais elevados de mortes aparecem mais abaixo na página. Isso pode fazer com que um aumento pareça uma diminuição. A data de uma lei no gráfico não demonstra, por si só, que a lei tenha causado uma alteração:

![gráfico incorreto 3](../../../../translated_images/pt-PT/bad-chart-3.6865d0afac4108d7.webp)

Este gráfico estranho mostra como se pode manipular a proporção, com resultados hilariantes:

![gráfico incorreto 4](../../../../translated_images/pt-PT/bad-chart-4.68cfdf4011b45447.webp)

Uma **correlação espúria** é uma associação estatística aparente que não demonstra a existência de uma relação causal significativa. [Correlação Espúria](https://tylervigen.com/spurious-correlations) ilustra este conceito com séries temporais sem relação entre si, como as taxas de divórcio e o consumo de margarina. Um grupo do Reddit também reúne [gráficos enganadores ou confusos](https://www.reddit.com/r/dataisugly/top/?t=all).

É importante compreender como os gráficos enganadores podem facilmente iludir o olhar. Mesmo que a intenção do cientista de dados seja boa, a escolha de um tipo de gráfico inadequado, como um gráfico circular com demasiadas categorias, pode induzir em erro.

## Cor

No gráfico «Violência armada na Florida», acima, viu como a cor pode acrescentar uma camada de significado aos gráficos, sobretudo aos que não são criados com bibliotecas como Matplotlib e Seaborn, que incluem várias bibliotecas e paletas de cores criteriosamente selecionadas. Se criar um gráfico manualmente, dedique algum tempo a estudar a [teoria da cor](https://colormatters.com/color-and-design/basic-color-theory)

> ✅ Não confie apenas na cor. Utilize rótulos diretamente no gráfico, formas de marcadores ou estilos de linha distinguíveis, contraste adequado e um resumo textual ou uma tabela de dados. As dicas de contexto devem complementar a informação, não substituir a que está disponível sem passar o cursor por cima.

O significado das cores varia consoante as culturas e os contextos; o vermelho nem sempre significa perigo, nem o verde significa sucesso. Explique o significado através de rótulos, em vez de esperar que os leitores o deduzam.

Escolha uma paleta adequada ao tipo de variável que tem:

| Variável | Paleta | Exemplo |
| --- | --- | --- |
| Categorias sem ordem | Cores distintas sem uma classificação implícita | Espécies de aves |
| Valores numéricos ordenados | Sequencial: uma progressão nítida do claro para o escuro | Produção de baixa a alta |
| Valores em torno de um ponto médio significativo | Divergente: duas direções a partir de um centro neutro | Alteração abaixo ou acima de zero |

## Formatar os gráficos para facilitar a leitura

Os gráficos não são significativos se não forem legíveis. Escolha um tamanho que mantenha os rótulos fáceis de ler. Se uma variável categórica tiver muitos rótulos longos, como nomes de estados, utilize barras horizontais ou divida o gráfico em painéis mais pequenos.

Identifique os eixos, inclua uma legenda, se necessário, e disponibilize dicas de contexto para facilitar a compreensão dos dados.

Se os rótulos forem longos, experimente dividi-los em várias linhas antes de os rodar. [o conjunto de ferramentas 3D do Matplotlib](https://matplotlib.org/stable/tutorials/toolkits/mplot3d.html) pode representar dados tridimensionais, mas a perspetiva pode ocultar pontos e distorcer comparações. Prefira uma vista bidimensional ou pequenos painéis, a menos que a terceira dimensão responda à sua pergunta.

![gráficos 3D](../../../../translated_images/pt-PT/3d.0cec12bcc60f0ce7.webp)

## Animação e apresentação de gráficos 3D

A animação pode ajudar os leitores a acompanhar uma transição, mas também pode distrair ou dificultar a memorização de comparações. Ao criar um gráfico animado, disponibilize controlos de pausa, respeite as preferências de movimento reduzido e forneça um resumo estático.

Um exemplo histórico é o artigo do Guardian *Bussed Out*, que combina mapas e gráficos interativos com um artigo que se desenrola durante a deslocação, para investigar programas que transportam pessoas em situação de sem-abrigo pelos Estados Unidos. Considere-o um exemplo de narrativa, não um guia atual de configuração de bibliotecas.

![transporte de pessoas](../../../../translated_images/pt-PT/busing.7b9e3b41cd4b981c.webp)

> «Bussed Out: How America Moves its Homeless», do [Guardian](https://www.theguardian.com/us-news/ng-interactive/2017/dec/20/bussed-out-america-moves-homeless-people-country-study). Visualizações de Nadieh Bremer e Shirley Wu

Embora esta lição não seja suficiente para ensinar em profundidade estas poderosas bibliotecas de visualização, experimente usar D3 numa aplicação Vue.js com uma biblioteca para apresentar uma visualização do livro «Ligações Perigosas» como uma rede social animada.

> *Ligações Perigosas* (1782), de Choderlos de Laclos, é um **romance epistolar**: uma história contada através de cartas. Entre as personagens contam-se o Visconde de Valmont e a Marquesa de Merteuil. Ao mapear remetentes e destinatários, pode explorar quem comunica com quem, sem considerar o grafo um relato completo da história.

Irá completar uma aplicação Web com [vue-d3-network](https://github.com/emiliorizzo/vue-d3-network), D3 e a compilação de compatibilidade do Vue. Um **nó** representa uma personagem; uma **ligação**, ou aresta, representa uma carta. Uma simulação de forças move os nós para criar uma disposição legível. Arrastar os nós altera as respetivas posições, não os dados de correspondência subjacentes. As distâncias são escolhas de disposição, não medidas de amizade ou importância.

O componente de grafos mais antigo é mantido para este exercício, não é apresentado como uma implementação nativa do Vue 3. Utilize as dependências incluídas no projeto, em vez de as substituir por versões de um tutorial externo. A vista animada não oferece uma alternativa acessível completa: ao adaptá-la para outras pessoas, inclua uma tabela de remetentes e destinatários e um resumo textual.

![ligações](../../../../translated_images/pt-PT/liaisons.7b440b28f6d07ea4.webp)

## Projeto: criar um gráfico para mostrar uma rede com D3.js

> Esta pasta da lição inclui uma `solution` pasta onde pode encontrar o projeto concluído, para referência.

1. Siga as instruções do ficheiro README.md na raiz da pasta inicial. Antes de instalar as dependências do projeto, certifique-se de que tem o NPM e o Node.js a funcionar no computador.

2. Abra a `starter/src` pasta. Encontrará uma `assets` pasta onde pode encontrar um ficheiro .json com todas as cartas do romance, numeradas e anotadas com «to» e «from».

3. Complete o código em `components/Nodes.vue` para ativar a visualização. Procure o método chamado `createLinks()` e adicione o seguinte código.

Crie uma tabela de pesquisa que associe o nome de cada personagem ao ID do respetivo nó e, em seguida, crie uma ligação por carta. Os nomes têm de corresponder exatamente: o conjunto de dados utiliza consistentemente `Cécile Volanges`, incluindo na carta 1 (cuja grafia original do remetente era `Cécile de Volanges`). Verifique as duas extremidades antes de criar uma aresta; nunca substitua um nome desconhecido pelo nó zero nem reutilize as extremidades da carta anterior.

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

`Map.has` permite distinguir um nome desconhecido de um ID válido `0`. Substituir `this.links` também evita arestas duplicadas se reconstruir o grafo. A solução de referência extrai este algoritmo para `src/graph.mjs` para que possa ser testado sem um browser. A partir desta pasta da lição, execute `node --test tests/graph.test.mjs`: ambos os conjuntos de dados devem produzir 176 ligações identificadas corretamente entre 15 personagens. As cartas repetidas entre as mesmas personagens continuam a ser arestas distintas.

Para obter contexto adicional sobre matrizes JavaScript e eventos do browser, consulte o recurso da Microsoft [Desenvolvimento Web para Principiantes](https://github.com/microsoft/Web-Dev-For-Beginners). Este recurso complementa, mas não substitui, o exercício de visualização.

Execute `npm run serve` a partir da pasta inicial e examine o grafo. Compare várias ligações com os registos das cartas antes de interpretar a rede.

## 🚀 Desafio

Explore a Internet à procura de visualizações enganadoras. Como é que o autor induz o utilizador em erro? Será intencional? Experimente corrigir as visualizações para mostrar como deveriam ser.

## [Questionário pós-aula](https://ff-quizzes.netlify.app/en/ds/quiz/25)

## Revisão e estudo autónomo

Eis alguns artigos sobre visualização enganadora de dados:

https://gizmodo.com/how-to-lie-with-data-visualization-1563576606

http://ixd.prattsi.org/2017/12/visual-lies-usability-in-deceptive-data-visualizations/

Explore estas visualizações de objetos e artefactos históricos:

https://handbook.pubpub.org/

Leia este artigo sobre como a animação pode enriquecer as suas visualizações:

https://medium.com/@EvanSinar/use-animation-to-supercharge-data-visualization-cd905a882ad4

## Trabalho

[Crie a sua própria visualização personalizada](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->