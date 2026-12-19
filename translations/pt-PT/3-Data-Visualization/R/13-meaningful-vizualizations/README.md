# Visualizações com significado

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../../translated_images/pt-PT/13-MeaningfulViz.4db6f1997e519908.webp)|
|:---:|
| Visualizações com significado - _Esquema visual de [@nitya](https://twitter.com/nitya)_ |

> «Se torturarmos os dados durante tempo suficiente, eles confessarão qualquer coisa» — [Ronald Coase](https://en.wikiquote.org/wiki/Ronald_Coase)

Uma das competências básicas de um cientista de dados é a capacidade de criar uma visualização de dados com significado que ajude a responder às perguntas que possa ter. Antes de visualizar os dados, tem de garantir que foram limpos e preparados, tal como fez nas lições anteriores. Depois disso, pode começar a decidir qual é a melhor forma de apresentar os dados.

Nesta lição, irá rever:

1. Como escolher o tipo de gráfico adequado
2. Como evitar gráficos enganadores
3. Como trabalhar com cores
4. Como estilizar os gráficos para facilitar a leitura
5. Quando a animação ou o 3D ajudam e quando ocultam os dados
6. Como criar uma visualização criativa

## [Questionário pré-aula](https://ff-quizzes.netlify.app/en/ds/quiz/24)

## Escolher o tipo de gráfico adequado

Nas lições anteriores, utilizou ggplot2 e R base para criar gráficos. Escolha o [tipo de gráfico adequado](https://chartio.com/learn/charts/how-to-select-a-data-vizualization/) à pergunta que está a fazer, recorrendo a esta tabela:

| O que precisa de fazer:               | O que deve utilizar:                 |
| -------------------------- | ------------------------------- |
| Mostrar tendências dos dados ao longo do tempo | Linhas                            |
| Comparar categorias         | Barras com uma linha de base igual a zero        |
| Comparar totais e partes   | Barras, barras empilhadas                |
| Mostrar relações         | Dispersão; utilize facetas para comparar grupos |
| Mostrar distribuições         | Histograma, caixa, violino          |
| Mostrar proporções           | Barras; circular, em anel ou waffle para algumas partes de um todo |

> ✅ Converta o texto numérico em números antes de criar o gráfico e verifique as unidades e os valores em falta. Utilize linhas apenas quando a ligação entre observações fizer sentido, como numa sequência temporal; os nomes das categorias não constituem automaticamente uma escala contínua.

## Evitar enganar

Mesmo que um cientista de dados tenha o cuidado de escolher o gráfico adequado para os dados certos, há muitas formas de apresentar os dados de modo a provar um ponto, muitas vezes à custa de distorcer os próprios dados. Existem muitos exemplos de gráficos e infografias enganadores!

[![Como os gráficos mentem, de Alberto Cairo](../../../../../translated_images/pt-PT/tornado.2880ffc7f135f82b.webp)](https://www.youtube.com/watch?v=oX74Nge8Wkw "How charts lie")

> 🎥 Clique na imagem acima para ver uma palestra sobre gráficos enganadores

Este gráfico inverte o eixo X para mostrar o oposto da verdade, com base nas datas:

![gráfico mau 1](../../../../../translated_images/pt-PT/bad-chart-1.596bc93425a8ac30.webp)

[Este gráfico](https://media.firstcoastnews.com/assets/WTLV/images/170ae16f-4643-438f-b689-50d66ca6a8d8/170ae16f-4643-438f-b689-50d66ca6a8d8_1140x641.jpg) é ainda mais enganador, pois o olhar é atraído para a direita, levando à conclusão de que, ao longo do tempo, os casos de COVID diminuíram nos vários condados. Na verdade, se observar atentamente as datas, verá que foram reorganizadas para criar essa tendência descendente enganadora.

![gráfico mau 2](../../../../../translated_images/pt-PT/bad-chart-2.62edf4d2f30f4e51.webp)

Este exemplo utiliza cores e inverte o eixo vertical: os valores mais elevados de mortes aparecem mais abaixo na página. Isso pode fazer com que um aumento pareça uma diminuição. A indicação de uma lei no gráfico não prova, por si só, que essa lei tenha causado uma alteração:

![gráfico mau 3](../../../../../translated_images/pt-PT/bad-chart-3.e201e2e915a230bc.webp)

Este gráfico estranho mostra como se pode manipular uma proporção, com resultados hilariante:

![gráfico mau 4](../../../../../translated_images/pt-PT/bad-chart-4.8872b2b881ffa96c.webp)

Uma **correlação espúria** é uma associação estatística aparente que não demonstra uma relação causal com significado. [Correlações espúrias](https://tylervigen.com/spurious-correlations) ilustra isto com séries temporais sem relação entre si, como as taxas de divórcio e o consumo de margarina. Um grupo do Reddit também reúne [gráficos enganadores ou confusos](https://www.reddit.com/r/dataisugly/top/?t=all).

É importante compreender como é fácil deixar-se enganar por gráficos. Mesmo que a intenção do cientista de dados seja boa, a escolha de um tipo de gráfico inadequado, como um gráfico circular com demasiadas categorias, pode ser enganadora.

## Cor

No gráfico «Violência armada na Florida», acima, viu como a cor pode acrescentar uma camada de significado aos gráficos, sobretudo aos que não são criados com bibliotecas como ggplot2 e RColorBrewer, que incluem várias bibliotecas e paletas de cores criteriosamente selecionadas. Se estiver a criar um gráfico manualmente, estude um pouco a [teoria das cores](https://colormatters.com/color-and-design/basic-color-theory)

> ✅ Não dependa apenas da cor. Acrescente rótulos diretamente, formas de marcadores ou estilos de linha distinguíveis, contraste suficiente e um resumo textual ou uma tabela de dados. As dicas de ferramenta devem complementar, e não substituir, a informação disponível sem passar o cursor sobre o gráfico.

O significado das cores varia consoante as culturas e os contextos; o vermelho nem sempre significa perigo, nem o verde sucesso. Explique a correspondência através de rótulos, em vez de esperar que os leitores a deduzam.

Escolha uma paleta adequada ao tipo de variável que tem:

| Variável | Paleta | Exemplo |
| --- | --- | --- |
| Categorias sem ordem | Cores distintas sem uma classificação implícita | Espécies de aves |
| Valores numéricos ordenados | Sequencial: progressão clara do claro para o escuro | Produção de baixa a elevada |
| Valores em torno de um ponto médio com significado | Divergente: duas direções a partir de um centro neutro | Variação abaixo ou acima de zero |

## Estilizar os gráficos para facilitar a leitura

Os gráficos não têm significado se não forem legíveis. Escolha um tamanho que mantenha os rótulos legíveis. Se uma variável categórica tiver muitos rótulos longos, como nomes de estados, utilize barras horizontais ou divida o gráfico em painéis mais pequenos.

Identifique os eixos, inclua uma legenda, se necessário, e disponibilize dicas de ferramenta para facilitar a compreensão dos dados.

Se os rótulos forem longos, experimente quebrar as linhas antes de os rodar. O pacote opcional [plot3D](https://cran.r-project.org/web/packages/plot3D/index.html) permite representar dados tridimensionais, mas a perspetiva pode ocultar pontos e distorcer comparações. Prefira uma vista bidimensional ou painéis pequenos, a menos que a terceira dimensão responda à sua pergunta. Esta lição não requer a instalação de plot3D.

![gráficos 3D](../../../../../translated_images/pt-PT/3d.db1734c151eee87d.webp)

## Apresentação de gráficos com animação e em 3D

A animação pode ajudar os leitores a acompanhar uma transição, mas também pode distrair ou dificultar a memorização das comparações. Ao conceber um gráfico animado, disponibilize controlos de pausa, respeite as preferências de movimento reduzido e forneça um resumo estático.

Um exemplo histórico é o artigo do Guardian *Bussed Out*, que combina mapas e gráficos interativos com um artigo de leitura contínua para investigar programas que transferem pessoas em situação de sem-abrigo por todos os Estados Unidos. Considere-o um exemplo de narrativa, não um guia atual de configuração de bibliotecas.

![transporte de pessoas sem-abrigo](../../../../../translated_images/pt-PT/busing.8157cf1bc89a3f65.webp)

> «Bussed Out: How America Moves its Homeless», do [Guardian](https://www.theguardian.com/us-news/ng-interactive/2017/dec/20/bussed-out-america-moves-homeless-people-country-study). Visualizações de Nadieh Bremer e Shirley Wu

Esta lição não permite aprofundar o ensino destas poderosas bibliotecas de visualização, mas experimente utilizar D3 numa aplicação Vue.js com uma biblioteca para apresentar uma visualização do livro «Ligações Perigosas» como uma rede social animada.

> *Ligações Perigosas* (1782), de Choderlos de Laclos, é um **romance epistolar**: uma história contada através de cartas. Entre as suas personagens contam-se o Visconde de Valmont e a Marquesa de Merteuil. Mapear remetentes e destinatários permite explorar quem comunica com quem, sem tratar o grafo como uma representação completa da história.

Irá concluir uma aplicação web utilizando [vue-d3-network](https://github.com/emiliorizzo/vue-d3-network), D3 e a compilação de compatibilidade do Vue. Um **nó** representa uma personagem; uma **ligação**, ou aresta representa uma carta. Uma simulação de forças desloca os nós para produzir uma disposição legível. Arrastar os nós altera as respetivas posições, não os dados de correspondência subjacentes. As distâncias são escolhas de disposição, não medidas de amizade ou importância.

O componente de grafo mais antigo é mantido para este exercício, não sendo apresentado como uma implementação nativa de Vue 3. Utilize as dependências incluídas no projeto em vez de as substituir por versões de um tutorial externo. A vista animada não oferece uma alternativa acessível completa: se a adaptar para outras pessoas, inclua uma tabela de remetentes e destinatários e um resumo textual.

![ligações](../../../../../translated_images/pt-PT/liaisons.90ce7360bcf84765.webp)

## Projeto: criar um gráfico de rede com D3.js

> Esta vertente de R partilha o [projeto inicial](../../13-meaningful-visualizations/starter/README.md) e a [solução](../../13-meaningful-visualizations/solution/README.md) com a vertente de Python; não existem aplicações web locais separadas.

1. Siga as instruções do README do projeto inicial partilhado, ligado acima. Antes de instalar as dependências do projeto, certifique-se de que tem o npm e uma versão suportada do Node.js.

2. Abra `3-Data-Visualization/13-meaningful-visualizations/starter/src`. A pasta `assets` contém as cartas numeradas, com uma anotação «para» e «de».

3. Preencha `createLinks()` em `components/Nodes.vue` utilizando a tabela de consulta abaixo. Os nomes têm de corresponder exatamente; ambos os conjuntos de dados utilizam de forma consistente `Cécile Volanges` (incluindo a carta 1, originalmente escrita como `Cécile de Volanges`).

Crie uma tabela de consulta dos nomes das personagens para os IDs dos nós e, em seguida, crie uma entrada na matriz `links` para cada carta. Rejeite os nomes não reconhecidos em vez de ligar silenciosamente uma carta à personagem errada:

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

Verifique a pertença com `Map.has`: o ID do nó `0` é válido, mas um nome desconhecido tem de gerar um erro, em vez de reutilizar os pontos de ligação da carta anterior. A reconstrução substitui a matriz em vez de duplicar as arestas. Consulte a [lição partilhada](../../13-meaningful-visualizations/README.md) para ver o comando de regressão do grafo e os 176 nós esperados distribuídos por 15 nós.

Execute `npm run serve` a partir do diretório partilhado do projeto inicial e examine o grafo. Compare várias ligações com os registos das cartas antes de interpretar a rede.

## 🚀 Desafio

Explore a Internet para descobrir visualizações enganadoras. Como é que o autor engana o utilizador e será intencional? Experimente corrigir as visualizações para mostrar o aspeto que deveriam ter.

## [Questionário pós-aula](https://ff-quizzes.netlify.app/en/ds/quiz/25)

## Revisão e estudo autónomo

Eis alguns artigos sobre visualização de dados enganadora:

https://gizmodo.com/how-to-lie-with-data-visualization-1563576606

http://ixd.prattsi.org/2017/12/visual-lies-usability-in-deceptive-data-visualizations/

Explore estas visualizações de bens e artefactos históricos:

https://handbook.pubpub.org/

Leia este artigo sobre como a animação pode melhorar as suas visualizações:

https://medium.com/@EvanSinar/use-animation-to-supercharge-data-visualization-cd905a882ad4

## Trabalho

[Crie a sua própria visualização personalizada](../../13-meaningful-visualizations/assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->