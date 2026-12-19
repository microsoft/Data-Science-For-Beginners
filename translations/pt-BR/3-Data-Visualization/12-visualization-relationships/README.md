# Visualizando relações: tudo About Honey 🍯

|![ Sketchnote por [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/pt-BR/12-Visualizing-Relationships.4466f9bd260f03dd.webp)|
|:---:|
|Visualizando relações - _Esquema visual por [@nitya](https://twitter.com/nitya)_ |

Dando continuidade aos exemplos com foco na natureza, explore as relações entre a produção de mel, a quantidade de colmeias, o rendimento e o preço usando um conjunto de dados derivado do [Departamento de Agricultura dos Estados Unidos](https://www.nass.usda.gov/About_NASS/index.php). As linhas descrevem estados e anos, não variedades de mel.

Este conjunto de dados históricos contém 626 observações de 44 estados dos EUA, de 1998 a 2012, com uma linha por estado de registro/e ano. A cobertura varia de um ano para outro. Os preços são nominais, em dólares americanos por libra (e não foram ajustados pela inflação); a produção é medida em libras e o rendimento, em libras por colmeia. Essas observações podem revelar associações, mas não permitem estabelecer o que causou mudanças na saúde das abelhas nem descrever as condições atuais.

Você pode investigar como a produção e o preço variam dentro de um estado ou comparar o rendimento por colmeia entre estados. O período coincide com relatos de [desordem do colapso das colônias](https://npic.orst.edu/envir/ccd.html), mas este conjunto de dados não contém medidas diretas dessa desordem, de doenças ou da saúde de abelhas individuais.

## [Questionário pré-aula](https://ff-quizzes.netlify.app/en/ds/quiz/22)

Nesta aula, você pode usar o Seaborn, que já conhece, como uma boa biblioteca para visualizar relações entre variáveis. É especialmente interessante usar a `relplot` função que permite criar rapidamente gráficos de dispersão e de linhas para visualizar “[relações estatísticas](https://seaborn.pydata.org/tutorial/relational.html?highlight=relationships)”, ajudando os cientistas de dados a entender melhor como as variáveis se relacionam entre si.

## Gráficos de dispersão

Use um gráfico de dispersão para mostrar como o preço do mel evoluiu, ano a ano, em cada estado. O Seaborn, usando `relplot`, agrupa convenientemente os dados por estado e exibe pontos de dados para dados categóricos e numéricos. 

Vamos começar importando os dados e o Seaborn:

```python
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
honey = pd.read_csv('../../data/honey.csv')
honey.head()
```

Você verá que os dados sobre o mel têm várias colunas interessantes, incluindo o ano e o preço por libra. Vamos explorar esses dados agrupados por estado dos EUA:

| estado | numcol | yieldpercol | totalprod | stocks   | priceperlb | prodvalue | ano |
| ----- | ------ | ----------- | --------- | -------- | ---------- | --------- | ---- |
| AL    | 16000  | 71          | 1136000   | 159000   | 0.72       | 818000    | 1998 |
| AZ    | 55000  | 60          | 3300000   | 1485000  | 0.64       | 2112000   | 1998 |
| AR    | 53000  | 65          | 3445000   | 1688000  | 0.59       | 2033000   | 1998 |
| CA    | 450000 | 83          | 37350000  | 12326000 | 0.62       | 23157000  | 1998 |
| CO    | 27000  | 72          | 1944000   | 1594000  | 0.7        | 1361000   | 1998 |


Crie um gráfico de dispersão básico para mostrar a relação entre o preço por libra do mel e seu estado de origem nos EUA. Deixe o `y` eixo alto o suficiente para exibir todos os estados:

```python
sns.relplot(x="priceperlb", y="state", data=honey, height=15, aspect=.5);
```

![gráfico de dispersão 1](../../../../translated_images/pt-BR/scatter1.5e1aa5fd6706c5d1.webp)

Agora, mostre os mesmos dados com uma paleta de cores de mel para ilustrar como o preço evolui ao longo dos anos. Você pode fazer isso adicionando um parâmetro “hue” para mostrar a mudança ano a ano:

> ✅ Para valores ordenados, como o ano, escolha uma paleta sequencial com uma progressão clara do claro ao escuro. Consulte o [guia de paletas de cores do Seaborn](https://seaborn.pydata.org/tutorial/color_palettes.html). Mantenha uma legenda e uma alternativa tabular; as cores, por si só, não são acessíveis a todos os leitores.

```python
sns.relplot(x="priceperlb", y="state", hue="year", palette="YlOrBr", data=honey, height=15, aspect=.5);
```

![gráfico de dispersão 2](../../../../translated_images/pt-BR/scatter2.c0041a58621ca702.webp)

Confira os valores reais de um estado em vez de confiar apenas nas cores. O preço nominal do Arizona é mais alto no fim do período do que no início, mas não aumenta todos os anos:

| estado | numcol | yieldpercol | totalprod | stocks  | priceperlb | prodvalue | ano |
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


Outra maneira de representar o ano é usar o tamanho dos pontos em vez da cor. Pontos maiores representam anos mais recentes, não preços mais altos; a posição horizontal continua indicando o preço. Uma legenda de tamanhos ajuda os leitores a distinguir as duas representações:

```python
sns.relplot(x="priceperlb", y="state", size="year", data=honey, height=15, aspect=.5);
```

Você pode ver que os pontos aumentam gradualmente de tamanho.

![gráfico de dispersão 3](../../../../translated_images/pt-BR/scatter3.3c160a3d1dcb36b3.webp)

Mudanças na produção poderiam ajudar a explicar os padrões de preço? Essa é uma questão a investigar, não uma conclusão. Esses registros, por si só, não permitem separar efeitos de oferta, demanda, inflação, mudanças nos registros ou fatores ambientais. Comece comparando os resumos anuais.

## Gráficos de linhas

Pergunta: há um aumento claro no preço do mel por libra ano após ano? A maneira mais fácil de descobrir é criar um único gráfico de linhas:

```python
annual = honey.groupby('year', as_index=False).agg(
    mean_price=('priceperlb', 'mean'), totalprod=('totalprod', 'sum'),
    numcol=('numcol', 'sum'), states=('state', 'nunique'))
annual['yieldpercol'] = annual['totalprod'] / annual['numcol']
sns.relplot(x='year', y='mean_price', kind='line', data=annual,
            estimator=None, errorbar=None).set_axis_labels('Year', 'Mean state price (USD/lb)')
```

O preço médio por estado geralmente aumenta ao longo de todo o período, mas não todos os anos. Por exemplo, ele sobe de cerca de $1.37/por libra em 2002 para $1.49/por libra em 2003 e, em seguida, cai para $1.28/por libra em 2004. O número de estados com registros também muda de 44 para 41 em 2004.

![gráfico de linhas 1](../../../../translated_images/pt-BR/line1.f36eb465229a3b1f.webp)

✅ Fazemos a agregação explicitamente antes de gerar o gráfico: `mean_price` é a média não ponderada dos preços dos estados com registros, não um preço nacional ponderado pela produção. `totalprod` e `numcol` são totais dos estados com registros. `yieldpercol` é a produção total dividida pelo total de colmeias (um rendimento ponderado pelo número de colmeias). `estimator=None, errorbar=None` evita uma segunda agregação ou uma faixa de confiança de bootstrap. Um intervalo em torno da média dos estados não expressaria a incerteza sobre um total nacional. Consulte o [tutorial de relações do Seaborn](https://seaborn.pydata.org/tutorial/relational.html).

A produção de mel dos estados com registros aumentou ou diminuiu de 2002 para 2003? Compare os totais anuais:

```python
sns.relplot(x='year', y='totalprod', kind='line', data=annual,
            estimator=None, errorbar=None).set_axis_labels('Year', 'Reporting-state production (lb)')
```

![gráfico de linhas 2](../../../../translated_images/pt-BR/line2.a5b3493dc01058af.webp)

A produção aumenta de 171.265.000 lb em 2002 para 181.372.000 lb em 2003, com 44 estados com registros em ambos os anos. Tanto a produção quanto o preço médio por estado aumentaram nesse intervalo; uma explicação simples como “menos produção significa preço mais alto” não descreve essa comparação.

Essa comparação não identifica a causa da mudança de preço. Em seguida, examine as observações por estado para ver quais padrões ficam ocultos nos totais anuais.

## Grades de facetas

Uma **grade de facetas** repete o mesmo gráfico em painéis separados para grupos de observações. Aqui, cada painel mostra um ano, com as mesmas variáveis e escalas nos eixos, facilitando as comparações. Quinze painéis anuais já são muitos: evite dividir tanto por estado quanto por ano, a menos que os leitores ainda consigam acompanhar os resultados.

Crie uma grade de facetas continuando a usar `relplot` conforme recomendado pela [documentação do Seaborn](https://seaborn.pydata.org/generated/seaborn.FacetGrid.html?highlight=facetgrid#seaborn.FacetGrid). 

```python
sns.relplot(
    data=honey, 
    x="yieldpercol", y="numcol",
    col="year", 
    col_wrap=3,
    kind="scatter"
    ).set_axis_labels('Yield per colony (lb)', 'Number of colonies')
```

Cada ponto corresponde a uma observação de estado/e ano. Não conecte estados diferentes com uma linha: não há uma sequência natural entre eles neste eixo. Compare o rendimento e a quantidade de colmeias em cada ano, com três facetas por linha:

![grade de facetas](../../../../translated_images/pt-BR/facet.6a34851dcd540050.webp)

Procure estados com quantidades de colmeias ou rendimentos excepcionalmente altos e confira na tabela qualquer ponto de interesse. Painéis parecidos não provam que as condições permaneceram inalteradas.

## Gráficos com duas linhas

Um **gráfico de linhas com dois eixos** compartilha um eixo horizontal, mas atribui uma escala vertical separada a cada série. O [`ax.twinx()`](https://matplotlib.org/stable/api/_as_gen/matplotlib.axes.Axes.twinx.html) do Matplotlib permite comparar o total de colmeias com o rendimento por colmeia, que usam unidades diferentes. Leia cada linha usando seu próprio eixo identificado:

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

![gráficos sobrepostos](../../../../translated_images/pt-BR/dual-line.a4c28ce659603fab.webp)

Os dois eixos têm escalas escolhidas de forma independente: cruzamentos não indicam valores iguais nem causalidade. Experimente usar gráficos separados, alinhados verticalmente, como alternativa menos ambígua. As imagens históricas acima ilustram versões anteriores; os exemplos executáveis agora mostram explicitamente os totais dos estados com registros, o rendimento ponderado e facetas de dispersão. Interprete apenas o período de 1998 a 2012 e confira `annual['states']` se houve mudanças na cobertura.

Vamos, abelhas, vamos!

🐝❤️

## 🚀 Desafio

Nesta aula, você aprendeu um pouco mais sobre outros usos de gráficos de dispersão e grades de linhas, incluindo grades de facetas. Desafie-se a criar uma grade de facetas usando outro conjunto de dados, talvez um que você tenha usado antes destas aulas. Observe quanto tempo leva para criá-la e tome cuidado com a quantidade de grades que precisa desenhar usando essas técnicas.

## [Questionário pós-aula](https://ff-quizzes.netlify.app/en/ds/quiz/23)

## Revisão e estudo individual

Gráficos de linhas podem ser simples ou bastante complexos. Leia um pouco a [documentação do Seaborn](https://seaborn.pydata.org/generated/seaborn.lineplot.html) sobre as várias maneiras de criá-los. Experimente aprimorar os gráficos de linhas desta aula usando outros métodos listados na documentação.

## Tarefa

[Mergulhe na colmeia](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->