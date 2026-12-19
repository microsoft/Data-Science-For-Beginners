# Visualizar relações: tudo sobre About Honey 🍯

|![ Sketchnnota de [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/pt-PT/12-Visualizing-Relationships.4466f9bd260f03dd.webp)|
|:---:|
|Visualizar relações - _Esquema de [@nitya](https://twitter.com/nitya)_ |

Continuando os exemplos centrados na natureza, explore as relações entre a produção de mel, o número de colónias, o rendimento e o preço, usando um conjunto de dados derivado do [Departamento de Agricultura dos Estados Unidos](https://www.nass.usda.gov/About_NASS/index.php). As linhas descrevem estados e anos, não variedades de mel.

Este conjunto de dados históricos tem 626 observações de 44 estados dos EUA, entre 1998 e 2012, com uma linha por estado/e ano de reporte. A cobertura varia consoante o ano. Os preços são nominais, em USD por libra (e não estão ajustados à inflação); a produção é medida em libras e o rendimento em libras por colónia. Estas observações podem revelar associações, mas não permitem estabelecer o que causou alterações na saúde das abelhas nem descrever as condições atuais.

Pode perguntar como variam a produção e o preço num estado, ou comparar o rendimento por colónia entre estados. O período coincide parcialmente com relatos de [síndrome do colapso das colónias](https://npic.orst.edu/envir/ccd.html), mas este conjunto de dados não contém medidas diretas dessa síndrome, de doenças ou da saúde individual das abelhas.

## [Questionário pré-aula](https://ff-quizzes.netlify.app/en/ds/quiz/22)

Nesta lição, pode usar o Seaborn, que já utilizou anteriormente, como uma boa biblioteca para visualizar relações entre variáveis. É particularmente interessante o uso da `relplot` função que permite criar rapidamente gráficos de dispersão e de linhas para visualizar «[relações estatísticas](https://seaborn.pydata.org/tutorial/relational.html?highlight=relationships)», permitindo ao cientista de dados compreender melhor como as variáveis se relacionam entre si.

## Gráficos de dispersão

Use um gráfico de dispersão para mostrar como o preço do mel evoluiu, ano após ano, em cada estado. O Seaborn, usando `relplot`, agrupa convenientemente os dados por estado e apresenta pontos de dados tanto para dados categóricos como numéricos. 

Comecemos por importar os dados e o Seaborn:

```python
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
honey = pd.read_csv('../../data/honey.csv')
honey.head()
```

Repare que os dados do mel incluem várias colunas interessantes, como o ano e o preço por libra. Vamos explorar estes dados, agrupados por estado dos EUA:

| state | numcol | yieldpercol | totalprod | stocks   | priceperlb | prodvalue | year |
| ----- | ------ | ----------- | --------- | -------- | ---------- | --------- | ---- |
| AL    | 16000  | 71          | 1136000   | 159000   | 0.72       | 818000    | 1998 |
| AZ    | 55000  | 60          | 3300000   | 1485000  | 0.64       | 2112000   | 1998 |
| AR    | 53000  | 65          | 3445000   | 1688000  | 0.59       | 2033000   | 1998 |
| CA    | 450000 | 83          | 37350000  | 12326000 | 0.62       | 23157000  | 1998 |
| CO    | 27000  | 72          | 1944000   | 1594000  | 0.7        | 1361000   | 1998 |


Crie um gráfico de dispersão básico para mostrar a relação entre o preço por libra do mel e o estado de origem nos EUA. Faça o `y` eixo suficientemente alto para apresentar todos os estados:

```python
sns.relplot(x="priceperlb", y="state", data=honey, height=15, aspect=.5);
```

![gráfico de dispersão 1](../../../../translated_images/pt-PT/scatter1.5e1aa5fd6706c5d1.webp)

Agora, apresente os mesmos dados usando uma paleta de cores de mel para mostrar como o preço evolui ao longo dos anos. Pode fazê-lo adicionando um parâmetro «hue» para mostrar a alteração, ano após ano:

> ✅ Para valores ordenados, como os anos, escolha uma paleta sequencial com uma progressão nítida de claro para escuro. Consulte o [guia de paletas de cores do Seaborn](https://seaborn.pydata.org/tutorial/color_palettes.html). Mantenha uma legenda e uma alternativa em tabela; a cor, por si só, não é acessível a todos os leitores.

```python
sns.relplot(x="priceperlb", y="state", hue="year", palette="YlOrBr", data=honey, height=15, aspect=.5);
```

![gráfico de dispersão 2](../../../../translated_images/pt-PT/scatter2.c0041a58621ca702.webp)

Consulte os valores reais de um estado, em vez de se basear apenas nas cores. O preço nominal do Arizona é mais elevado no fim do período do que no início, mas não aumenta todos os anos:

| state | numcol | yieldpercol | totalprod | stocks  | priceperlb | prodvalue | year |
| ----- | ------ | ----------- | --------- | ------- | ---------- | --------- | ---- |
| AZ    | 55000  | 60          | 3300000   | 1485000 | 0.64       | 2112000   | 1998 |
| AZ    | 52000  | 62          | 3224000   | 1548000 | 0.62       | 1999000   | 1999 |
| AZ    | 40000  | 59          | 2360000   | 1322000 | 0.73       | 1723000   | 2000 |
| AZ    | 43000  | 59          | 2537000   | 1142000 | 0.72       | 1827000   | 2001 |
| AZ    | 38000  | 63          | 2394000   | 1197000 | 1.08       | 2586000   | 2002 |
| AZ    | 35000  | 72          | 2520000   | 983000  | 1.34       | 3377000   | 2003 |
| AZ    | 32000  | 55          | 1760000   | 774000  | 1.11       | 1954000   | 2004 |
| AZ    | 36000  | 50          | 1800000   | 720000  | 1.04       | 1872000   | 2005 |
| AZ    | 30000  | 65          | 1950000   | 839000  | 0.91       | 1775000   | 2006 |
| AZ    | 30000  | 64          | 1920000   | 902000  | 1.26       | 2419000   | 2007 |
| AZ    | 25000  | 64          | 1600000   | 336000  | 1.26       | 2016000   | 2008 |
| AZ    | 20000  | 52          | 1040000   | 562000  | 1.45       | 1508000   | 2009 |
| AZ    | 24000  | 77          | 1848000   | 665000  | 1.52       | 2809000   | 2010 |
| AZ    | 23000  | 53          | 1219000   | 427000  | 1.55       | 1889000   | 2011 |
| AZ    | 22000  | 46          | 1012000   | 253000  | 1.79       | 1811000   | 2012 |


Outra forma de representar o ano é através do tamanho dos pontos, em vez da cor. Os pontos maiores representam anos mais recentes, não preços mais elevados; a posição horizontal continua a mostrar o preço. Uma legenda de tamanhos ajuda os leitores a distinguir as duas codificações:

```python
sns.relplot(x="priceperlb", y="state", size="year", data=honey, height=15, aspect=.5);
```

Pode ver que os pontos aumentam gradualmente de tamanho.

![gráfico de dispersão 3](../../../../translated_images/pt-PT/scatter3.3c160a3d1dcb36b3.webp)

As alterações na produção poderão ajudar a explicar os padrões de preços? Esta é uma questão a investigar, não uma conclusão. Estes registos, por si só, não permitem separar os efeitos da oferta, da procura, da inflação, das alterações nos métodos de reporte ou do ambiente. Comece por comparar os resumos anuais.

## Gráficos de linhas

Pergunta: há um aumento claro do preço do mel por libra de ano para ano? A forma mais simples de o descobrir é criar um único gráfico de linhas:

```python
annual = honey.groupby('year', as_index=False).agg(
    mean_price=('priceperlb', 'mean'), totalprod=('totalprod', 'sum'),
    numcol=('numcol', 'sum'), states=('state', 'nunique'))
annual['yieldpercol'] = annual['totalprod'] / annual['numcol']
sns.relplot(x='year', y='mean_price', kind='line', data=annual,
            estimator=None, errorbar=None).set_axis_labels('Year', 'Mean state price (USD/lb)')
```

O preço médio por estado aumenta, em geral, ao longo de todo o período, mas não todos os anos. Por exemplo, sobe de cerca de $1.37/por libra, em 2002, para $1.49/por libra, em 2003, e depois desce para $1.28/por libra, em 2004. O número de estados reportados também passa de 44 para 41 em 2004.

![gráfico de linhas 1](../../../../translated_images/pt-PT/line1.f36eb465229a3b1f.webp)

✅ Agregamos explicitamente antes de criar o gráfico: `mean_price` é a média não ponderada dos preços reportados pelos estados, não um preço nacional ponderado pela produção. `totalprod` e `numcol` são os totais dos estados reportados. `yieldpercol` é a produção total dividida pelo número total de colónias (um rendimento ponderado pelo número de colónias). `estimator=None, errorbar=None` evita uma segunda agregação ou uma banda de confiança de bootstrap. Um intervalo em torno da média dos estados não representaria a incerteza relativa a um total nacional. Consulte o [tutorial de relações do Seaborn](https://seaborn.pydata.org/tutorial/relational.html).

A produção de mel dos estados reportados aumentou ou diminuiu entre 2002 e 2003? Compare os totais anuais:

```python
sns.relplot(x='year', y='totalprod', kind='line', data=annual,
            estimator=None, errorbar=None).set_axis_labels('Year', 'Reporting-state production (lb)')
```

![gráfico de linhas 2](../../../../translated_images/pt-PT/line2.a5b3493dc01058af.webp)

A produção aumenta de 171 265 000 lb, em 2002, para 181 372 000 lb, em 2003, com 44 estados reportados em ambos os anos. Tanto a produção como o preço médio por estado aumentaram nesse intervalo; uma explicação simples de que «menos produção significa um preço mais elevado» não descreve esta comparação.

Esta comparação não identifica a causa da alteração do preço. Em seguida, analise as observações por estado para perceber que padrões ficam ocultos nos totais anuais.

## Grelhas de facetas

Uma **grelha de facetas** repete o mesmo gráfico em painéis separados para grupos de observações. Neste caso, cada painel mostra um ano com as mesmas variáveis e escalas nos eixos, facilitando as comparações. Quinze painéis anuais já são muitos: evite dividir simultaneamente por estado e por ano, a menos que os leitores consigam acompanhar os resultados.

Crie uma grelha de facetas continuando a usar `relplot` conforme recomendado pela [documentação do Seaborn](https://seaborn.pydata.org/generated/seaborn.FacetGrid.html?highlight=facetgrid#seaborn.FacetGrid). 

```python
sns.relplot(
    data=honey, 
    x="yieldpercol", y="numcol",
    col="year", 
    col_wrap=3,
    kind="scatter"
    ).set_axis_labels('Yield per colony (lb)', 'Number of colonies')
```

Cada ponto corresponde a uma observação de estado e/ano. Não una estados diferentes com uma linha: não existe uma sequência natural entre eles neste eixo. Compare o rendimento e o número de colónias em cada ano, com três facetas por linha:

![grelha de facetas](../../../../translated_images/pt-PT/facet.6a34851dcd540050.webp)

Procure estados com números de colónias ou rendimentos invulgarmente elevados e confirme na tabela qualquer ponto que lhe interesse. Painéis com aspeto semelhante não provam que as condições se mantiveram inalteradas.

## Gráficos de linhas com dois eixos

Um **gráfico de linhas com dois eixos** partilha um eixo horizontal, mas atribui uma escala vertical separada a cada série. O [`ax.twinx()`](https://matplotlib.org/stable/api/_as_gen/matplotlib.axes.Axes.twinx.html) do Matplotlib permite comparar o número total de colónias com o rendimento por colónia, que têm unidades diferentes. Leia cada linha usando o respetivo eixo identificado:

```python
fig, ax = plt.subplots(figsize=(12,6))
sns.lineplot(data=annual, x='year', y='numcol', ax=ax, estimator=None, errorbar=None,
             label='Reporting-state colonies', legend=False)
ax.set(xlabel='Year', ylabel='Total colonies', title='Honey production, 1998–2012')

ax2 = ax.twinx()
sns.lineplot(data=annual, x='year', y='yieldpercol', ax=ax2, color='r',
             estimator=None, errorbar=None, label='Colony-weighted yield', legend=False)
ax2.set_ylabel('Yield per colony (lb)')
ax.figure.legend();
```

![gráficos sobrepostos](../../../../translated_images/pt-PT/dual-line.a4c28ce659603fab.webp)

Os dois eixos têm escalas escolhidas de forma independente: os cruzamentos não implicam valores iguais nem causalidade. Experimente gráficos separados, alinhados verticalmente, como alternativa menos ambígua. As imagens históricas acima ilustram versões anteriores; os exemplos executáveis apresentam agora explicitamente os totais dos estados reportados, o rendimento ponderado e gráficos de dispersão facetados. Interprete apenas o período de 1998 a 2012 e verifique `annual['states']` as alterações na cobertura.

Vamos, abelhas, vamos!

🐝❤️

## 🚀 Desafio

Nesta lição, aprendeu mais algumas utilizações dos gráficos de dispersão e das grelhas de linhas, incluindo as grelhas de facetas. Desafie-se a criar uma grelha de facetas com um conjunto de dados diferente, talvez um que tenha usado antes destas lições. Repare no tempo que demora a criá-la e tenha atenção ao número de grelhas que precisa de desenhar ao usar estas técnicas.

## [Questionário pós-aula](https://ff-quizzes.netlify.app/en/ds/quiz/23)

## Revisão e estudo autónomo

Os gráficos de linhas podem ser simples ou bastante complexos. Leia um pouco da [documentação do Seaborn](https://seaborn.pydata.org/generated/seaborn.lineplot.html) sobre as várias formas de os criar. Experimente melhorar os gráficos de linhas que criou nesta lição com outros métodos descritos na documentação.

## Trabalho

[Mergulhe na colmeia](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->