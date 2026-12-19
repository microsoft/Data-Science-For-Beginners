# Uma breve introdução à estatístics and Probability

|![ Sanotação visual por [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/pt-BR/04-Statistics-Probability.cfc569d84a9f1867.webp)|
|:---:|
| Estatística e probabilidade - _Anotação visual por [@nitya](https://twitter.com/nitya)_ |

A teoria da probabilidade e a estatística são duas áreas da matemática muito relacionadas e altamente relevantes para a ciência de dados. É possível trabalhar com dados sem ter conhecimentos profundos de matemática, mas ainda assim é melhor conhecer pelo menos alguns conceitos básicos. Aqui apresentaremos uma breve introdução que ajudará você a começar.

[![Vídeo introdutório](../../../../translated_images/pt-BR/video-prob-and-stats.e4282e5efa2f2543.webp)](https://youtu.be/Z5Zy85g4Yjw)


## Objetivos de aprendizagem e pré-requisitos

Use médias e gráficos para resumir dados, interprete intervalos de confiança e valores-p com cuidado e diferencie correlação linear de causalidade. Conhecer a lição 03 e saber aritmética básica é suficiente para acompanhar a leitura. Para praticar Python, siga o guia de [instalação](../../INSTALLATION.md) e execute o notebook principal neste diretório (a atividade de referência de `solution`).

## [Questionário pré-aula](https://ff-quizzes.netlify.app/en/ds/quiz/6)

## Probabilidade e variáveis aleatórias

**Probabilidade** é um número entre 0 e 1 que expressa a probabilidade de um **evento** ocorrer. Ela é definida como o número de resultados favoráveis (ao evento), dividido pelo número total de resultados, supondo que todos sejam igualmente prováveis. Por exemplo, ao lançar um dado, a probabilidade de obter um número par é 3/6 = 0.5.

Quando falamos de eventos, usamos **variáveis aleatórias**. Por exemplo, a variável aleatória que representa o número obtido ao lançar um dado pode assumir valores de 1 a 6. O conjunto de números de 1 a 6 é chamado de **espaço amostral**. Podemos falar da probabilidade de uma variável aleatória assumir determinado valor, por exemplo, P(X=3)=1/6.

A variável aleatória do exemplo anterior é chamada de **discreta**, porque tem um espaço amostral enumerável, isto é, seus valores são distintos e podem ser enumerados. Há casos em que o espaço amostral é um intervalo de números reais ou o conjunto de todos os números reais. Essas variáveis são chamadas de **contínuas**. Um bom exemplo é o horário de chegada do ônibus.

## Distribuição de probabilidade

No caso de variáveis aleatórias discretas, é fácil descrever a probabilidade de cada evento por meio de uma função P(X). Para cada valor *s* do espaço amostral *S* ela fornecerá um número de 0 a 1, de modo que a soma de todos os valores de P(X=s) para todos os eventos seja igual a 1.

A distribuição discreta mais conhecida é a **distribuição uniforme**, em que há um espaço amostral com N elementos, todos com probabilidade igual a 1/N cada um. 

É mais difícil descrever a distribuição de probabilidade de uma variável contínua, cujos valores são extraídos de algum intervalo [a,b], ou do conjunto inteiro dos números reais &Ropf;. Considere o horário de chegada do ônibus. Na verdade, para cada horário exato de chegada *t*, a probabilidade de o ônibus chegar exatamente nesse horário é 0!

> Agora você sabe que eventos com probabilidade 0 acontecem, e isso ocorre com muita frequência! pelo menos sempre que o ônibus chega!

Só podemos falar da probabilidade de uma variável cair em determinado intervalo de valores, por exemplo, P(t<sub>1</sub>&le;X&lt;t<sub>2</sub>). Nesse caso, a distribuição de probabilidade é descrita por uma **função densidade de probabilidade** p(x), tal que

![P(t_1\le X<t_2)=\int_{t_1}^{t_2}p(x)dx](../../../../translated_images/pt-BR/probability-density.a8aad29f17a14afb.webp)
  
Um análogo contínuo da distribuição uniforme é chamado de **uniforme contínua**, e é definido em um intervalo finito. A probabilidade de o valor X cair em um intervalo de comprimento l é proporcional a l e aumenta até chegar a 1.

Outra distribuição importante é a **distribuição normal**, sobre a qual falaremos com mais detalhes abaixo.

## Média, variância e desvio padrão

Suponha que observemos n valores de uma variável aleatória X: x<sub>1</sub>, x<sub>2</sub>, ..., x<sub>n</sub>. A **média** (ou **média aritmética**) desses valores (x<sub>1</sub>+x<sub>2</sub>+...+x<sub>n</sub>)/n. A média populacional também é chamada de **esperança**, e denotada por **E**(X). Sob pressupostos de amostragem adequados, a média amostral se aproxima dessa esperança à medida que a amostra cresce; voltaremos a esses pressupostos na lei dos grandes números.

> Pode-se demonstrar que, para qualquer distribuição discreta com valores {x<sub>1</sub>, x<sub>2</sub>, ..., x<sub>N</sub>} e probabilidades correspondentes p<sub>1</sub>, p<sub>2</sub>, ..., p<sub>N</sub>, a esperança será igual a E(X)=x<sub>1</sub>p<sub>1</sub>+x<sub>2</sub>p<sub>2</sub>+...+x<sub>N</sub>p<sub>N</sub>.

Para identificar o quanto os valores estão dispersos, podemos calcular a variância &sigma;<sup>2</sup> = &sum;(x<sub>i</sub> - &mu;)<sup>2</sup>/n, em que &mu; é a média da sequência. O valor &sigma; é chamado de **desvio padrão**, e &sigma;<sup>2</sup> é chamado de **variância**.

Essa fórmula descreve a variância dos valores observados (padrão do NumPy). Ao estimar a variância populacional a partir de uma amostra, use a variância amostral, com denominador `n - 1`; o pandas `var()` e o `std()` usam essa convenção por padrão. A variância tem unidades ao quadrado; o desvio padrão tem as unidades originais.

## Moda, mediana e quartis

Às vezes, a média não representa adequadamente um valor típico: algumas observações extremas podem alterá-la substancialmente. A **mediana** é o valor central após a ordenação; quando há um número par de observações, geralmente calculamos a média dos dois valores centrais. Pelo menos metade das observações está abaixo ou no mesmo nível dela, e pelo menos metade está acima ou no mesmo nível, incluindo os empates.

Para nos ajudar a compreender a distribuição dos dados, é útil falar de **quartis**:

* O primeiro quartil, ou Q1, é um valor abaixo do qual estão 25% dos dados
* O terceiro quartil, ou Q3, é um valor abaixo do qual estão 75% dos dados

Graficamente, podemos representar a relação entre a mediana e os quartis em um diagrama chamado **diagrama de caixa**:

<img src="../../../../translated_images/pt-BR/boxplot_explanation.4039b7de08780fd4.webp" alt="Box Plot Explanation" width="50%">

Aqui também calculamos a **amplitude interquartil** IQR=Q3-Q1, e os chamados **valores discrepantes** — valores que ficam fora dos limites [Q1-1.5*IQR,Q3+1.5*IQR].

A **moda** é o valor observado com maior frequência e é útil para dados categóricos, como cores favoritas. Se vermelho for codificado como 1 e azul como 2, a média desses códigos não representa uma cor favorita significativa; os códigos são rótulos arbitrários. A moda é a cor mais popular. Se duas ou mais cores tiverem a maior contagem, haverá várias modas.

## Dados do mundo real

Quando analisamos dados do mundo real, muitas vezes eles não são variáveis aleatórias propriamente ditas, no sentido de que não realizamos experimentos cujo resultado seja desconhecido. Por exemplo, considere uma equipe de jogadores de beisebol e seus dados corporais, como altura, peso e idade. Esses números não são exatamente aleatórios, mas ainda podemos aplicar os mesmos conceitos matemáticos. Por exemplo, uma sequência de pesos de pessoas pode ser considerada uma sequência de valores extraídos de alguma variável aleatória. Abaixo está a sequência de pesos de jogadores de beisebol reais da [Major League Baseball](http://mlb.mlb.com/index.jsp), extraída deste [conjunto de dados](http://wiki.stat.ucla.edu/socr/index.php/SOCR_Data_MLB_HeightsWeights) (para sua conveniência, são mostrados apenas os 20 primeiros valores):

```text
[180.0, 215.0, 210.0, 210.0, 188.0, 176.0, 209.0, 200.0, 231.0, 180.0, 188.0, 180.0, 185.0, 160.0, 180.0, 185.0, 197.0, 189.0, 185.0, 219.0]
```

> **Observação**: Para ver um exemplo de como trabalhar com esse conjunto de dados, consulte o [notebook correspondente](notebook.ipynb). Há também vários desafios ao longo desta lição, que você pode resolver adicionando código a esse notebook. Se não souber como trabalhar com dados, não se preocupe: voltaremos a trabalhar com dados usando Python mais adiante. Se não souber como executar código no Jupyter Notebook, consulte [este artigo](https://soshnikov.com/education/how-to-execute-notebooks-from-github/).

Este é o diagrama de caixa que mostra a média, a mediana e os quartis dos nossos dados:

![Diagrama de caixa dos pesos](../../../../translated_images/pt-BR/weight-boxplot.1dbab1c03af26f8a.webp)

Como nossos dados contêm informações sobre diferentes **posições dos jogadores**, também podemos criar o diagrama de caixa por posição — isso nos dará uma ideia de como os valores dos parâmetros diferem entre as posições. Desta vez, consideraremos a altura:

![Diagrama de caixa por posição](../../../../translated_images/pt-BR/boxplot_byrole.036b27a1c3f52d42.webp)

Este diagrama sugere que, nesta amostra, os jogadores de primeira base são, em média, mais altos do que os de segunda base. Mais adiante, testaremos a diferença de maneira mais formal, explicitando os pressupostos e as limitações dessa comparação.

> Um modelo de probabilidade pode nos ajudar a raciocinar sobre as observações, mas precisamos considerar como os dados foram coletados. Os registros podem ser dependentes ou não representativos. A aplicação de um método estatístico, por si só, não torna uma previsão confiável.

Para ver como é a distribuição dos nossos dados, podemos traçar um gráfico chamado **histograma**. O eixo X conteria vários intervalos de peso (os chamados **intervalos**), e o eixo vertical mostraria quantas vezes a amostra da nossa variável aleatória esteve dentro de determinado intervalo. 

![Histograma de dados do mundo real](../../../../translated_images/pt-BR/weight-histogram.bfd00caf7fc30b14.webp)

Neste histograma, você pode ver que todos os valores se concentram em torno de determinado peso médio e que, quanto mais nos afastamos desse peso, menos valores desse tipo encontramos. Ou seja, é muito improvável que o peso de um jogador de beisebol seja muito diferente do peso médio. A variância dos pesos mostra o quanto é provável que eles difiram da média.

> Uma população diferente, como a de estudantes universitários, pode ter uma média e uma variância diferentes **e um formato diferente**. Um modelo treinado com jogadores de beisebol não é automaticamente adequado para essa população. Esse é um dos motivos para examinar quem está representado em um conjunto de dados.
>
## Distribuição normal

A distribuição dos pesos que vimos acima é muito comum, e muitas medições do mundo real seguem o mesmo tipo de distribuição, mas com médias e variâncias diferentes. Essa distribuição é chamada de **distribuição normal**, e desempenha um papel muito importante na estatística.

A distribuição normal é uma aproximação útil para algumas medições, não uma regra que todas as medições seguem. Depois de verificar essa aproximação, podemos simular pesos usando a média e o desvio padrão observados:

```python
samples = np.random.normal(mean,std,1000)
``` 

Se traçarmos o histograma das amostras geradas, veremos uma imagem muito parecida com a mostrada acima. E, se aumentarmos o número de amostras e o número de intervalos, poderemos gerar uma imagem de uma distribuição normal ainda mais próxima da ideal:

![Distribuição normal com média=0 e desvio padrão=1](../../../../translated_images/pt-BR/normal-histogram.dfae0d67c202137d.webp)

*Distribuição normal com média=0 e desvio padrão=1*

## Intervalos de confiança

Quando falamos dos pesos dos jogadores de beisebol, supomos que existe determinada **variável aleatória W** que corresponde à distribuição de probabilidade ideal dos pesos de todos os jogadores de beisebol (a chamada **população**). Nossa sequência de pesos corresponde a um subconjunto de todos os jogadores de beisebol, que chamamos de **amostra**. Uma pergunta interessante é: podemos conhecer os parâmetros da distribuição de W, isto é, a média e a variância da população?

A resposta mais simples seria calcular a média e a variância da nossa amostra. No entanto, pode acontecer de nossa amostra aleatória não representar com precisão a população inteira. Por isso, faz sentido falar de **intervalo de confiança**.

> Um **intervalo de confiança de 95%** é produzido por um procedimento que, sob seus pressupostos, incluiria a média populacional fixa em cerca de 95% de amostras independentes repetidas. Isso não significa que 95% dos jogadores estejam dentro do intervalo, nem que um intervalo já calculado tenha 95% de probabilidade de conter a média.

Em amostras repetidas, a média amostral e os limites do intervalo variam; a média populacional &mu; não varia. Precisamos de um processo de amostragem representativo e de pressupostos adequados de independência. Um intervalo estreito não corrige uma amostragem enviesada.

O notebook usa um **intervalo t de Student**. Para observações independentes com distribuição normal, a média amostral padronizada usando o desvio padrão estimado segue a distribuição t de Student. Para outras populações, isso pode ser uma aproximação; examine o tamanho da amostra, a assimetria e a dependência.

> **Curiosidade**: A distribuição de Student recebeu esse nome em homenagem ao matemático William Sealy Gosset, que publicou seu artigo sob o pseudônimo “Student”. Ele trabalhava na cervejaria Guinness e, segundo uma das versões, seu empregador não queria que o público em geral soubesse que usavam testes estatísticos para determinar a qualidade das matérias-primas.

Para um nível de confiança p, tome o quantil positivo `(1+p)/2` A da distribuição t de Student com `n-1` graus de liberdade. O intervalo é X&pm;A*D/&radic;n, em que X é a média amostral e D é o desvio padrão amostral.

> **Observação**: Também omitimos a discussão de um conceito importante: [graus de liberdade](https://en.wikipedia.org/wiki/Degrees_of_freedom_(statistics)), que é importante em relação à distribuição t de Student. Consulte livros de estatística mais completos para entender melhor esse conceito.

Um exemplo de cálculo de intervalo de confiança para pesos e alturas é apresentado nos [notebooks que acompanham o material](notebook.ipynb).

| p | Média do peso |
|-----|-----------|
| 0.85 | 201.69±0.94 |
| 0.90 | 201.69±1.08 |
| 0.95 | 201.69±1.28 |

Os pesos estão em libras e as alturas em polegadas. O arquivo TSV incluído armazena **a altura antes do peso**. Omitimos o único peso ausente, em vez de inventar um valor com base no jogador anterior; 1.033 pesos observados contribuem para esses intervalos.

Observe que, quanto maior a probabilidade de confiança, mais amplo é o intervalo de confiança. 

## Teste de hipóteses 

No nosso conjunto de dados de jogadores de beisebol, há diferentes posições de jogadores, que podem ser resumidas abaixo (consulte o [notebook que acompanha o material](notebook.ipynb) para ver como essa tabela pode ser calculada):

| Posição | Altura | Peso | Contagem |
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

Podemos observar que a altura média dos primeira-base é maior que a dos segunda-base. Assim, podemos ficar tentados a concluir que **os primeira-base são mais altos que os segunda-base**.

> Essa afirmação é chamada de **hipótese**, porque não sabemos se ela é realmente verdadeira ou não.

No entanto, nem sempre é óbvio se podemos chegar a essa conclusão. Pela discussão acima, sabemos que cada média tem um intervalo de confiança associado e, portanto, essa diferença pode ser apenas um erro estatístico. Precisamos de uma maneira mais formal de testar nossa hipótese.

Vamos calcular separadamente os intervalos de confiança das alturas dos primeira-base e dos segunda-base:

| Confiança | Primeira-base | Segunda-base |
|------------|---------------|----------------|
| 0.85 | 73.62..74.38 | 71.04..71.69 |
| 0.90 | 73.56..74.44 | 70.99..71.73 |
| 0.95 | 73.47..74.53 | 70.92..71.81 |

Os intervalos exibidos não se sobrepõem, o que sugere uma diferença. Comparar intervalos separados não é o mesmo que testar uma diferença, e nenhuma das abordagens prova uma afirmação sobre todos os jogadores ou todas as populações.

De maneira mais formal, o problema que estamos resolvendo é verificar se **duas distribuições de probabilidade são iguais**, ou, pelo menos, têm os mesmos parâmetros. Dependendo da distribuição, precisamos usar testes diferentes. Se sabemos que nossas distribuições são normais, podemos aplicar o **[teste t de Student](https://en.wikipedia.org/wiki/Student%27s_t-test)**. 

Aqui usamos o **teste t de Welch para duas amostras**, que não pressupõe variâncias populacionais iguais. Sua hipótese nula é que as alturas médias das duas populações são iguais. A estatística t expressa a diferença observada entre as médias em relação ao erro padrão estimado.

A função do SciPy `ttest_ind(..., equal_var=False)` retorna uma estatística t e um valor p bilateral. O valor p é a probabilidade, **supondo que a hipótese nula e as suposições do teste sejam válidas**, de obter um resultado pelo menos tão extremo quanto o observado. Ele não é a probabilidade de a hipótese nula ser verdadeira. Escolha um nível de significância antes de testar e informe também a diferença em polegadas, além do valor p.

Por exemplo, nossa comparação entre as alturas dos primeira-base e dos segunda-base produz os seguintes resultados: 

```python
from scipy.stats import ttest_ind

tval, pval = ttest_ind(df.loc[df['Role']=='First_Baseman',['Height']], df.loc[df['Role']=='Second_Baseman',['Height']],equal_var=False)
print(f"T-value = {tval[0]:.2f}\nP-value: {pval[0]}")
```

```text
T-value = 7.65
P-value: 9.137321189738925e-12
```

O valor p pequeno é uma evidência contra a igualdade das alturas médias, considerando as suposições do teste. Nesta amostra, os primeira-base têm, em média, cerca de 2,64 polegadas a mais de altura. Essa comparação observacional não demonstra que jogar em determinada posição cause uma diferença de altura.

Há também vários outros tipos de hipóteses que podemos querer testar, por exemplo:

* Avaliar se os dados observados são compatíveis com uma distribuição especificada; não rejeitá-la não prova que essa distribuição seja verdadeira.
* Testar uma média populacional em relação a um valor especificado
* Comparar as médias de várias amostras (por exemplo, qual é a diferença nos níveis de felicidade entre diferentes faixas etárias)

## Lei dos Grandes Números e Teorema do Limite Central

O **teorema do limite central** explica por que surgem aproximações normais para médias. Para observações independentes e identicamente distribuídas, com média finita &mu; e variância positiva finita &sigma;<sup>2</sup>, a média amostral padronizada se aproxima de uma distribuição normal à medida que N cresce. Para N suficientemente grande, a média amostral `(X₁ + ... + Xₙ)/N` é aproximadamente normal, com média &mu; e variância &sigma;<sup>2</sup>/N.

> Isso diz respeito à distribuição de médias amostrais repetidas, não à distribuição das observações originais. Não se aplica a observações dependentes arbitrárias nem a distribuições com variância infinita sem condições adicionais.

A **lei dos grandes números** é um resultado distinto: sob condições adequadas, a média amostral se aproxima arbitrariamente de &mu; à medida que o tamanho da amostra aumenta. Ela não garante igualdade exata em uma amostra finita.

## Covariância e correlação

Uma das coisas que a Ciência de Dados faz é encontrar relações entre dados. Dizemos que duas sequências **se correlacionam** quando apresentam comportamentos semelhantes ao mesmo tempo, isto é, ambas sobem/ou caem simultaneamente, ou uma sequência sobe quando a outra cai, e vice-versa. Em outras palavras, parece haver alguma relação entre as duas sequências.

> A correlação, por si só, não demonstra uma relação causal. Variáveis de confusão, efeitos de seleção e o acaso podem produzir uma associação. Antes de interpretar uma correlação, visualize os dados e examine como foram coletados.

 Matematicamente, o principal conceito que expressa a relação entre duas variáveis aleatórias é a **covariância**, que é calculada assim: Cov(X,Y) = **E**\[(X-**E**(X))(Y-**E**(Y))\]. Calculamos os desvios de ambas as variáveis em relação às suas médias e, em seguida, o produto desses desvios. Se ambas as variáveis se desviam na mesma direção, o produto será sempre positivo, contribuindo para uma covariância positiva. Se os desvios das duas variáveis ocorrerem em direções opostas (isto é, uma fica abaixo da média enquanto a outra fica acima da média), obteremos sempre números negativos, que contribuirão para uma covariância negativa. Se os desvios não forem dependentes, sua soma será aproximadamente zero.

A covariância depende das unidades de medida. Ao dividi-la pelos desvios padrão de ambas as variáveis, obtemos a **correlação de Pearson**, entre -1 e 1 quando ambas as variáveis têm variância diferente de zero. Os valores 1 e -1 indicam relações lineares positivas e negativas perfeitas; 0 significa que não há relação linear, **não independência**. Por exemplo, X e X² podem ter correlação zero para uma distribuição simétrica de X e, ainda assim, serem dependentes.

**Exemplo**: Podemos calcular a correlação entre os pesos e as alturas dos jogadores de beisebol do conjunto de dados mencionado acima:

```python
complete = df[['Weight', 'Height']].dropna()
print(complete.corr().to_numpy())
```

Como resultado, obtemos uma **matriz de correlação** como esta:

```text
[[1.         0.53188586]
 [0.53188586 1.        ]]
```

> Em uma matriz de correlação C, C<sub>ij</sub> é a correlação entre as variáveis S<sub>i</sub> e S<sub>j</sub>. Os elementos da diagonal são iguais a 1 quando a variável tem variância diferente de zero e há observações válidas suficientes. Colunas constantes ou com observações insuficientes podem gerar valores (`NaN`) indefinidos.

No nosso caso, o valor 0,53 indica que há alguma correlação entre o peso e a altura de uma pessoa. Também podemos fazer um gráfico de dispersão de um valor em relação ao outro para visualizar a relação:

![Relação entre peso e altura](../../../../translated_images/pt-BR/weight-height-relationship.3f06bde4ca2aba99.webp)

> Mais exemplos de correlação e covariância podem ser encontrados no [notebook que acompanha o material](notebook.ipynb).

## Conclusão

Nesta seção, aprendemos:

* propriedades estatísticas básicas dos dados, como média, variância, moda e quartis
* diferentes distribuições de variáveis aleatórias, incluindo a distribuição normal
* como encontrar correlações entre diferentes propriedades
* como usar testes estatísticos para avaliar evidências em favor de hipóteses, sem afirmar que elas foram provadas,
* como calcular intervalos de confiança para uma variável aleatória a partir de uma amostra de dados

Embora esta não seja, de forma alguma, uma lista completa dos tópicos existentes em probabilidade e estatística, ela deve ser suficiente para dar a você um bom começo neste curso.

## 🚀 Desafio

Use o código de exemplo no notebook para testar outras hipóteses: 

1. Os primeira-base são mais velhos que os segunda-base
2. Os primeira-base são mais altos que os terceira-base
3. Os interbases são mais altos que os segunda-base

## [Questionário pós-aula](https://ff-quizzes.netlify.app/en/ds/quiz/7)

## Revisão e estudo individual

Probabilidade e estatística são temas tão abrangentes que merecem um curso próprio. Se você quiser aprofundar a teoria, pode continuar lendo alguns dos seguintes livros:

1. [Carlos Fernandez-Granda](https://cims.nyu.edu/~cfgranda/) da Universidade de Nova York tem ótimas notas de aula [Probabilidade e Estatística para Ciência de Dados](https://cims.nyu.edu/~cfgranda/pages/stuff/probability_stats_for_DS.pdf) (disponível on-line)
1. [Peter e Andrew Bruce. Estatística prática para cientistas de dados.](https://www.oreilly.com/library/view/practical-statistics-for/9781491952955/) [[código de exemplo em R](https://github.com/andrewgbruce/statistics-for-data-scientists)]. 
1. [James D. Miller. Estatística para Ciência de Dados](https://www.packtpub.com/product/statistics-for-data-science/9781788290678) [[código de exemplo em R](https://github.com/PacktPublishing/Statistics-for-Data-Science)]

## Tarefa

[Pequeno estudo sobre diabetes](assignment.md)

## Créditos

Esta lição foi escrita com ♥️ por [Dmitry Soshnikov](http://soshnikov.com)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->