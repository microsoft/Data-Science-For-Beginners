# Uma breve introdução à Estatísticacs and Probability

|![ Snota visual por [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/pt-PT/04-Statistics-Probability.cfc569d84a9f1867.webp)|
|:---:|
| Estatística e Probabilidade - _Nota visual por [@nitya](https://twitter.com/nitya)_ |

A Teoria da Estatística e das Probabilidades são duas áreas da Matemática muito relacionadas e de grande relevância para a Ciência de Dados. É possível trabalhar com dados sem um conhecimento profundo de matemática, mas é preferível conhecer pelo menos alguns conceitos básicos. Aqui apresentamos uma breve introdução que o ajudará a começar.

[![Vídeo introdutório](../../../../translated_images/pt-PT/video-prob-and-stats.e4282e5efa2f2543.webp)](https://youtu.be/Z5Zy85g4Yjw)


## Objetivos de aprendizagem e pré-requisitos

Utilize médias e gráficos para resumir dados, interprete cuidadosamente intervalos de confiança e valores-p e distinga correlação linear de causalidade. Para acompanhar a leitura, basta conhecer a lição 03 e a aritmética básica. Para praticar Python, siga o [guia de instalação](../../INSTALLATION.md) e execute o notebook principal deste diretório (o trabalho de referência de `solution`).

## [Questionário pré-aula](https://ff-quizzes.netlify.app/en/ds/quiz/6)

## Probabilidade e variáveis aleatórias

**A probabilidade** é um número entre 0 e 1 que exprime a probabilidade de um **acontecimento** . É definida como o número de resultados favoráveis (que conduzem ao acontecimento), dividido pelo número total de resultados, partindo do princípio de que todos os resultados são igualmente prováveis. Por exemplo, ao lançar um dado, a probabilidade de obter um número par é 3/6 = 0.5.

Quando falamos de acontecimentos, usamos **variáveis aleatórias**. Por exemplo, a variável aleatória que representa o número obtido ao lançar um dado pode assumir valores de 1 a 6. O conjunto dos números de 1 a 6 chama-se **espaço amostral**. Podemos falar da probabilidade de uma variável aleatória assumir um determinado valor, por exemplo, P(X=3)=1/6.

A variável aleatória do exemplo anterior chama-se **discreta**, porque tem um espaço amostral contável, ou seja, existem valores distintos que podem ser enumerados. Há casos em que o espaço amostral é um intervalo de números reais ou o conjunto dos números reais. Essas variáveis chamam-se **contínuas**. Um bom exemplo é a hora a que o autocarro chega.

## Distribuição de probabilidade

No caso das variáveis aleatórias discretas, é fácil descrever a probabilidade de cada acontecimento através de uma função P(X). Para cada valor *s* do espaço amostral *S* , esta função dá um número entre 0 e 1, de modo que a soma de todos os valores de P(X=s) para todos os acontecimentos seja igual a 1.

A distribuição discreta mais conhecida é a **distribuição uniforme**, , na qual o espaço amostral tem N elementos, todos com probabilidade igual a 1/N. 

É mais difícil descrever a distribuição de probabilidade de uma variável contínua, cujos valores são retirados de algum intervalo [a,b], ou do conjunto dos números reais &Ropf;. Consideremos a hora de chegada do autocarro. Na verdade, para cada hora exata de chegada *t*, , a probabilidade de o autocarro chegar exatamente nessa hora é 0!

> Agora já sabe que acontecem eventos com probabilidade 0, e isso acontece frequentemente! Pelo menos sempre que o autocarro chega!

Só podemos falar da probabilidade de uma variável pertencer a determinado intervalo de valores, por exemplo, P(t<sub>1</sub>&le;X&lt;t<sub>2</sub>). Neste caso, a distribuição de probabilidade é descrita por uma **função densidade de probabilidade** p(x), tal que

![P(t_1\le X<t_2)=\int_{t_1}^{t_2}p(x)dx](../../../../translated_images/pt-PT/probability-density.a8aad29f17a14afb.webp)
  
Um análogo contínuo da distribuição uniforme chama-se **uniforme contínua**, e está definida num intervalo finito. A probabilidade de o valor de X pertencer a um intervalo de comprimento l é proporcional a l, e aumenta até 1.

Outra distribuição importante é a **distribuição normal**, , de que falaremos com mais pormenor abaixo.

## Média, variância e desvio-padrão

Suponha que observamos n valores de uma variável aleatória X: x<sub>1</sub>, x<sub>2</sub>, ..., x<sub>n</sub>. A sua **média** (ou **média aritmética**) é (x<sub>1</sub>+x<sub>2</sub>+...+x<sub>n</sub>)/n. A média da população também se chama **valor esperado**, e é representada por **E**(X). Sob pressupostos de amostragem adequados, a média amostral aproxima-se deste valor esperado à medida que a amostra aumenta; voltaremos a estes pressupostos na lei dos grandes números.

> Pode demonstrar-se que, para qualquer distribuição discreta com valores {x<sub>1</sub>, x<sub>2</sub>, ..., x<sub>N</sub>} e probabilidades correspondentes p<sub>1</sub>, p<sub>2</sub>, ..., p<sub>N</sub>, o valor esperado será igual a E(X)=x<sub>1</sub>p<sub>1</sub>+x<sub>2</sub>p<sub>2</sub>+...+x<sub>N</sub>p<sub>N</sub>.

Para determinar a dispersão dos valores, podemos calcular a variância &sigma;<sup>2</sup> = &sum;(x<sub>i</sub> - &mu;)<sup>2</sup>/n, em que &mu; é a média da sequência. O valor &sigma; chama-se **desvio-padrão**, e &sigma;<sup>2</sup> chama-se **variância**.

Esta fórmula descreve a variância dos valores observados (predefinição do NumPy). Ao estimar a variância da população a partir de uma amostra, utilize a variância amostral, com denominador `n - 1`; pandas `var()` e `std()` utilizam esta convenção por predefinição. A variância tem unidades ao quadrado; o desvio-padrão tem as unidades originais.

## Moda, mediana e quartis

Por vezes, a média não representa adequadamente um valor «típico»: algumas observações extremas podem alterá-la consideravelmente. A **mediana** é o valor central depois de ordenar os dados; quando o número de observações é par, costuma calcular-se a média dos dois valores centrais. Pelo menos metade das observações é igual ou inferior à mediana e pelo menos metade é igual ou superior, incluindo os empates.

Para compreender a distribuição dos dados, é útil falar de **quartis**:

* O primeiro quartil, ou Q1, é um valor abaixo do qual se encontram 25% dos dados
* O terceiro quartil, ou Q3, é um valor abaixo do qual se encontram 75% dos dados

Graficamente, podemos representar a relação entre a mediana e os quartis num diagrama chamado **diagrama de caixa**:

<img src="../../../../translated_images/pt-PT/boxplot_explanation.4039b7de08780fd4.webp" alt="Box Plot Explanation" width="50%">

Calculamos também a **amplitude interquartil** IQR=Q3-Q1, e os chamados **valores atípicos** — valores que se encontram fora dos limites [Q1-1.5*IQR,Q3+1.5*IQR].

A **moda** é o valor observado com maior frequência e é útil para dados categóricos, como a cor favorita. Se o vermelho for codificado como 1 e o azul como 2, a média desses códigos não representa uma cor favorita com significado; os códigos são etiquetas arbitrárias. A moda é a cor mais popular. Se duas ou mais cores tiverem a frequência mais elevada, haverá várias modas.

## Dados do mundo real

Ao analisar dados da vida real, muitas vezes estes não são variáveis aleatórias propriamente ditas, no sentido em que não realizamos experiências cujo resultado seja desconhecido. Por exemplo, consideremos uma equipa de jogadores de basebol e os seus dados físicos, como a altura, o peso e a idade. Esses números não são propriamente aleatórios, mas podemos aplicar-lhes os mesmos conceitos matemáticos. Por exemplo, uma sequência de pesos de pessoas pode ser considerada uma sequência de valores provenientes de uma variável aleatória. Abaixo encontra-se a sequência de pesos de jogadores de basebol reais da [Major League Baseball](http://mlb.mlb.com/index.jsp), retirados de [este conjunto de dados](http://wiki.stat.ucla.edu/socr/index.php/SOCR_Data_MLB_HeightsWeights) (para sua conveniência, são apresentados apenas os primeiros 20 valores):

```text
[180.0, 215.0, 210.0, 210.0, 188.0, 176.0, 209.0, 200.0, 231.0, 180.0, 188.0, 180.0, 185.0, 160.0, 180.0, 185.0, 197.0, 189.0, 185.0, 219.0]
```

> **Nota**: Para ver um exemplo de utilização deste conjunto de dados, consulte o [notebook correspondente](notebook.ipynb). Há também vários desafios ao longo desta lição, que pode resolver adicionando algum código a esse notebook. Se não souber como trabalhar com dados, não se preocupe: voltaremos a trabalhar com dados em Python mais adiante. Se não souber como executar código no Jupyter Notebook, consulte [este artigo](https://soshnikov.com/education/how-to-execute-notebooks-from-github/).

Eis o diagrama de caixa que apresenta a média, a mediana e os quartis dos nossos dados:

![Diagrama de caixa do peso](../../../../translated_images/pt-PT/weight-boxplot.1dbab1c03af26f8a.webp)

Uma vez que os nossos dados incluem informação sobre diferentes **posições**, , também podemos criar um diagrama de caixa por posição — isso permitir-nos-á perceber como os valores dos parâmetros diferem entre posições. Desta vez, consideraremos a altura:

![Diagrama de caixa por posição](../../../../translated_images/pt-PT/boxplot_byrole.036b27a1c3f52d42.webp)

Este diagrama sugere que, nesta amostra, os jogadores da primeira base são, em média, mais altos do que os da segunda base. Mais adiante, testaremos a diferença de forma mais rigorosa, explicitando os pressupostos e os limites dessa comparação.

> Um modelo de probabilidade pode ajudar-nos a raciocinar sobre as observações, mas temos de considerar a forma como os dados foram recolhidos. Os registos podem ser dependentes ou não representativos. A aplicação de um método estatístico não torna, por si só, uma previsão fiável.

Para observar a distribuição dos nossos dados, podemos traçar um gráfico chamado **histograma**. O eixo X apresentaria vários intervalos de peso (os chamados **intervalos**), e o eixo vertical mostraria o número de vezes que a amostra da nossa variável aleatória se encontrava num determinado intervalo. 

![Histograma de dados do mundo real](../../../../translated_images/pt-PT/weight-histogram.bfd00caf7fc30b14.webp)

Neste histograma, pode ver-se que todos os valores se concentram em torno de determinado peso médio e que, quanto mais nos afastamos desse peso, menos valores desse tipo encontramos. Ou seja, é muito improvável que o peso de um jogador de basebol seja muito diferente do peso médio. A variância dos pesos indica até que ponto é provável que os pesos difiram da média.

> Uma população diferente, como a dos estudantes universitários, pode ter uma média, uma variância **e uma forma**. Um modelo treinado com jogadores de basebol não é automaticamente adequado a essa população. Esta é uma das razões para analisar quem está representado num conjunto de dados.
>
## Distribuição normal

A distribuição dos pesos que vimos acima é muito típica, e muitas medições do mundo real seguem o mesmo tipo de distribuição, mas com médias e variâncias diferentes. Esta distribuição chama-se **distribuição normal**, e desempenha um papel muito importante na estatística.

A distribuição normal é uma aproximação útil para algumas medições, não uma regra que todas as medições seguem. Depois de verificar essa aproximação, podemos simular pesos utilizando a média e o desvio-padrão observados:

```python
samples = np.random.normal(mean,std,1000)
``` 

Se representarmos num histograma as amostras geradas, veremos uma imagem muito semelhante à apresentada acima. E, se aumentarmos o número de amostras e o número de intervalos, podemos gerar uma imagem de uma distribuição normal mais próxima da ideal:

![Distribuição normal com média=0 e desvio-padrão=1](../../../../translated_images/pt-PT/normal-histogram.dfae0d67c202137d.webp)

*Distribuição normal com média=0 e desvio-padrão=1*

## Intervalos de confiança

Ao falar dos pesos dos jogadores de basebol, partimos do princípio de que existe uma determinada **variável aleatória W** que corresponde à distribuição de probabilidade ideal dos pesos de todos os jogadores de basebol (a chamada **população**). A nossa sequência de pesos corresponde a um subconjunto de todos os jogadores de basebol, que chamamos **amostra**. Uma questão interessante é: podemos conhecer os parâmetros da distribuição de W, ou seja, a média e a variância da população?

A resposta mais simples seria calcular a média e a variância da nossa amostra. No entanto, a nossa amostra aleatória pode não representar corretamente a população completa. Por isso, faz sentido falar de **intervalo de confiança**.

> Um **intervalo de confiança de 95%** é produzido por um procedimento que, sob os seus pressupostos, incluiria a média fixa da população em cerca de 95% de amostras independentes repetidas. Não significa que 95% dos jogadores se encontrem dentro do intervalo, nem que um intervalo já calculado tenha 95% de probabilidade de conter a média.

Em amostras repetidas, a média amostral e os extremos do intervalo variam; a média da população &mu; não varia. É necessário um processo de amostragem representativo e pressupostos de independência adequados. Um intervalo estreito não corrige uma amostragem enviesada.

O notebook utiliza um **intervalo t de Student**. Para observações independentes com distribuição normal, a média amostral padronizada, utilizando o desvio-padrão estimado, segue uma distribuição t de Student. Para outras populações, pode ser uma aproximação; analise a dimensão da amostra, a assimetria e a dependência.

> **Curiosidade**: A distribuição t de Student tem o nome do matemático William Sealy Gosset, que publicou o seu artigo sob o pseudónimo «Student». Trabalhou na cervejaria Guinness e, segundo uma das versões, o seu empregador não queria que o público em geral soubesse que eram utilizados testes estatísticos para determinar a qualidade das matérias-primas.

Para uma probabilidade de confiança p, tome o quantil positivo `(1+p)/2` A da distribuição t de Student com `n-1` graus de liberdade. O intervalo é X&pm;A*D/&radic;n, em que X é a média amostral e D é o desvio-padrão amostral.

> **Nota**: Também omitimos a discussão de um conceito importante de [graus de liberdade](https://en.wikipedia.org/wiki/Degrees_of_freedom_(statistics)), importante para a distribuição t de Student. Pode consultar livros de estatística mais completos para compreender melhor este conceito.

Um exemplo do cálculo do intervalo de confiança para os pesos e as alturas é apresentado nos [cadernos correspondentes](notebook.ipynb).

| p | Média do peso |
|-----|-----------|
| 0.85 | 201.69±0.94 |
| 0.90 | 201.69±1.08 |
| 0.95 | 201.69±1.28 |

Os pesos estão em libras e as alturas em polegadas. O ficheiro TSV incluído armazena a **altura antes do peso**. Omitimos o único peso em falta em vez de inventar um valor com base no jogador anterior; 1 033 pesos observados contribuem para estes intervalos.

Note-se que, quanto maior for a probabilidade de confiança, mais amplo é o intervalo de confiança. 

## Teste de hipóteses 

No conjunto de dados dos nossos jogadores de basebol, existem diferentes posições de jogador, que podem ser resumidas abaixo (consulte o [caderno correspondente](notebook.ipynb) para ver como esta tabela pode ser calculada):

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

Podemos observar que a altura média dos jogadores da primeira base é superior à dos jogadores da segunda base. Assim, podemos sentir-nos tentados a concluir que **os jogadores da primeira base são mais altos do que os jogadores da segunda base**.

> Esta afirmação chama-se **uma hipótese**, porque não sabemos se o facto é realmente verdadeiro ou não.

Contudo, nem sempre é óbvio se podemos tirar esta conclusão. Da discussão acima, sabemos que cada média tem um intervalo de confiança associado e, por isso, esta diferença pode ser apenas um erro estatístico. Precisamos de uma forma mais formal de testar a nossa hipótese.

Vamos calcular separadamente os intervalos de confiança para as alturas dos jogadores da primeira e da segunda base:

| Confiança | Primeira base | Segunda base |
|------------|---------------|----------------|
| 0.85 | 73.62..74.38 | 71.04..71.69 |
| 0.90 | 73.56..74.44 | 70.99..71.73 |
| 0.95 | 73.47..74.53 | 70.92..71.81 |

Os intervalos apresentados não se sobrepõem, o que sugere uma diferença. Comparar intervalos separados não é o mesmo que testar uma diferença, e nenhuma das abordagens prova uma afirmação sobre todos os jogadores ou sobre toda a população.

De forma mais formal, o problema que estamos a resolver consiste em determinar se **duas distribuições de probabilidade são iguais**, ou, pelo menos, se têm os mesmos parâmetros. Dependendo da distribuição, temos de utilizar testes diferentes. Se soubermos que as nossas distribuições são normais, podemos aplicar o **[teste t de Student](https://en.wikipedia.org/wiki/Student%27s_t-test)**. 

Aqui utilizamos o **teste t de Welch para duas amostras**, que não pressupõe variâncias populacionais iguais. A sua hipótese nula é que as alturas médias das duas populações são iguais. A estatística t exprime a diferença observada entre as médias em relação ao seu erro-padrão estimado.

A função `ttest_ind(..., equal_var=False)` devolve uma estatística t e um valor p bilateral. O valor p é a probabilidade, **assumindo a hipótese nula e os pressupostos do teste**, de obter um resultado pelo menos tão extremo como o observado. Não é a probabilidade de a hipótese nula ser verdadeira. Escolha um nível de significância antes do teste e indique a diferença em polegadas, bem como o valor p.

Por exemplo, a comparação entre as alturas dos jogadores da primeira e da segunda base dá-nos os seguintes resultados: 

```python
from scipy.stats import ttest_ind

tval, pval = ttest_ind(df.loc[df['Role']=='First_Baseman',['Height']], df.loc[df['Role']=='Second_Baseman',['Height']],equal_var=False)
print(f"T-value = {tval[0]:.2f}\nP-value: {pval[0]}")
```

```text
T-value = 7.65
P-value: 9.137321189738925e-12
```

O valor p baixo constitui evidência contra a igualdade das alturas médias, sob os pressupostos do teste. Os jogadores da primeira base nesta amostra têm, em média, cerca de 2,64 polegadas a mais. Esta comparação observacional não demonstra que jogar numa posição cause uma diferença de altura.

Existem também outros tipos de hipóteses que podemos querer testar, por exemplo:

* Avaliar se os dados observados são compatíveis com uma distribuição especificada; não rejeitar a hipótese não prova que essa distribuição seja verdadeira.
* Testar a média de uma população face a um valor especificado
* Comparar as médias de várias amostras (por exemplo, qual é a diferença nos níveis de felicidade entre diferentes grupos etários)

## Lei dos Grandes Números e Teorema do Limite Central

O **teorema do limite central** explica por que razão surgem aproximações normais para as médias. Para observações independentes e identicamente distribuídas, com média finita &mu; e variância finita positiva &sigma;<sup>2</sup>, a média amostral padronizada aproxima-se de uma distribuição normal à medida que N aumenta. Para um N suficientemente grande, a média amostral `(X₁ + ... + Xₙ)/N` tem aproximadamente uma distribuição normal com média &mu; e variância &sigma;<sup>2</sup>/N.

> Isto diz respeito à distribuição de médias amostrais repetidas, não à distribuição das observações originais. Não se aplica a observações dependentes arbitrárias nem a distribuições com variância infinita, sem condições adicionais.

A **lei dos grandes números** é um resultado distinto: sob pressupostos adequados, a média amostral aproxima-se arbitrariamente de &mu; à medida que a dimensão da amostra aumenta. Não garante igualdade exata numa amostra finita.

## Covariância e correlação

Uma das tarefas da ciência de dados é encontrar relações entre dados. Dizemos que duas sequências **estão correlacionadas** quando apresentam um comportamento semelhante ao mesmo tempo, isto é, ambas sobem ou/descem simultaneamente, ou uma sequência sobe enquanto a outra desce e vice-versa. Por outras palavras, parece existir alguma relação entre as duas sequências.

> A correlação, por si só, não estabelece uma relação causal. Variáveis de confundimento, efeitos de seleção e o acaso podem produzir uma associação. Represente graficamente os dados e examine a forma como foram recolhidos antes de interpretar uma correlação.

 Matematicamente, o principal conceito que mostra a relação entre duas variáveis aleatórias é a **covariância**, que se calcula da seguinte forma: Cov(X,Y) = **E**\[(X-**E**(X))(Y-**E**(Y))\]. Calculamos os desvios de ambas as variáveis em relação às respetivas médias e, em seguida, o produto desses desvios. Se ambas as variáveis se desviarem na mesma direção, o produto será sempre positivo, o que resultará numa covariância positiva. Se os desvios ocorrerem em sentidos opostos (isto é, uma fica abaixo da média quando a outra fica acima da média), obteremos sempre números negativos, que resultarão numa covariância negativa. Se os desvios não forem dependentes, a soma será aproximadamente zero.

A covariância depende das unidades de medida. Dividir pelos dois desvios-padrão dá a **correlação de Pearson**, entre -1 e 1, quando ambas as variáveis têm variância diferente de zero. Os valores 1 e -1 indicam relações lineares positivas e negativas perfeitas; 0 significa ausência de relação linear, **não independência**. Por exemplo, X e X² podem ter correlação zero para uma distribuição simétrica de X, apesar de serem dependentes.

**Exemplo**: Podemos calcular a correlação entre os pesos e as alturas dos jogadores de basebol do conjunto de dados mencionado acima:

```python
complete = df[['Weight', 'Height']].dropna()
print(complete.corr().to_numpy())
```

Como resultado, obtemos uma **matriz de correlação** como esta:

```text
[[1.         0.53188586]
 [0.53188586 1.        ]]
```

> Numa matriz de correlação C, C<sub>ij</sub> é a correlação entre as variáveis S<sub>i</sub> e S<sub>j</sub>. Os elementos diagonais são 1 quando a variável tem variância diferente de zero e existem observações válidas suficientes. Colunas constantes ou com observações insuficientes podem produzir valores (`NaN`) indefinidos.

No nosso caso, o valor 0,53 indica que existe alguma correlação entre o peso e a altura de uma pessoa. Também podemos criar um gráfico de dispersão de um valor em função do outro para observar visualmente a relação:

![Relação entre o peso e a altura](../../../../translated_images/pt-PT/weight-height-relationship.3f06bde4ca2aba99.webp)

> Mais exemplos de correlação e covariância podem ser encontrados no [caderno correspondente](notebook.ipynb).

## Conclusão

Nesta secção, aprendemos:

* propriedades estatísticas básicas dos dados, como média, variância, moda e quartis
* diferentes distribuições de variáveis aleatórias, incluindo a distribuição normal
* como encontrar correlações entre diferentes propriedades
* como utilizar testes estatísticos para avaliar evidências a favor de hipóteses, sem afirmar que constituem provas,
* como calcular intervalos de confiança para uma variável aleatória a partir de uma amostra de dados

Embora esta não seja, de forma alguma, uma lista exaustiva dos tópicos existentes no âmbito da probabilidade e da estatística, deverá ser suficiente para lhe proporcionar um bom começo neste curso.

## 🚀 Desafio

Utilize o código de exemplo do caderno para testar outras hipóteses de que: 

1. Os jogadores da primeira base são mais velhos do que os jogadores da segunda base
2. Os jogadores da primeira base são mais altos do que os jogadores da terceira base
3. Os shortstops são mais altos do que os jogadores da segunda base

## [Questionário pós-aula](https://ff-quizzes.netlify.app/en/ds/quiz/7)

## Revisão e estudo autónomo

A probabilidade e a estatística são temas tão abrangentes que justificam um curso próprio. Se tiver interesse em aprofundar a teoria, poderá continuar a ler alguns dos seguintes livros:

1. [Carlos Fernandez-Granda](https://cims.nyu.edu/~cfgranda/) da Universidade de Nova Iorque tem excelentes notas de aulas [Probabilidade e Estatística para Ciência de Dados](https://cims.nyu.edu/~cfgranda/pages/stuff/probability_stats_for_DS.pdf) (disponível online)
1. [Peter e Andrew Bruce. Estatística prática para cientistas de dados.](https://www.oreilly.com/library/view/practical-statistics-for/9781491952955/) [[código de exemplo em R](https://github.com/andrewgbruce/statistics-for-data-scientists)]. 
1. [James D. Miller. Estatística para Ciência de Dados](https://www.packtpub.com/product/statistics-for-data-science/9781788290678) [[código de exemplo em R](https://github.com/PacktPublishing/Statistics-for-Data-Science)]

## Trabalho

[Pequeno estudo sobre diabetes](assignment.md)

## Créditos

Esta lição foi elaborada com ♥️ por [Dmitry Soshnikov](http://soshnikov.com)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->