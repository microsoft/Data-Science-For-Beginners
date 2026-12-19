# Visualizar distribuições

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/pt-PT/10-Visualizing-Distributions.8097fd8abd7221a1.webp)|
|:---:|
| Visualizar distribuições - _Esquema de [@nitya](https://twitter.com/nitya)_ |

Na lição anterior, investigou valores suspeitos de envergadura e comparou categorias de aves por comprimento. Aqui, vai explorar a distribuição das medições entre as espécies indicadas. Um valor suspeito merece ser investigado; um valor atípico não é automaticamente um erro.

## [Questionário pré-aula](https://ff-quizzes.netlify.app/en/ds/quiz/18)

## Explore o conjunto de dados das aves

Outra forma de explorar os dados é observar a sua distribuição, ou seja, a forma como os dados se organizam ao longo de um eixo. Por exemplo, talvez queira conhecer a distribuição geral, neste conjunto de dados, da envergadura máxima ou da massa corporal máxima das aves do Minnesota. 

Vamos descobrir alguns factos sobre a distribuição dos dados neste conjunto de dados. No ficheiro _notebook.ipynb_ na raiz da pasta desta lição, importe Pandas, Matplotlib e os seus dados:

```python
import pandas as pd
import matplotlib.pyplot as plt
birds = pd.read_csv('../../data/birds.csv')
birds.head()
```

|      | Name                         | ScientificName         | Category              | Order        | Family   | Genus       | ConservationStatus | MinLength | MaxLength | MinBodyMass | MaxBodyMass | MinWingspan | MaxWingspan |
| ---: | :--------------------------- | :--------------------- | :-------------------- | :----------- | :------- | :---------- | :----------------- | --------: | --------: | ----------: | ----------: | ----------: | ----------: |
|    0 | Black-bellied whistling-duck | Dendrocygna autumnalis | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        47 |        56 |         652 |        1020 |          76 |          94 |
|    1 | Fulvous whistling-duck       | Dendrocygna bicolor    | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        45 |        53 |         712 |        1050 |          85 |          93 |
|    2 | Snow goose                   | Anser caerulescens     | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        79 |        2050 |        4050 |         135 |         165 |
|    3 | Ross's goose                 | Anser rossii           | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |      57.3 |        64 |        1066 |        1567 |         113 |         116 |
|    4 | Greater white-fronted goose  | Anser albifrons        | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        81 |        1930 |        3310 |         130 |         165 |


Em geral, pode observar rapidamente a forma como os dados estão distribuídos através de um gráfico de dispersão, tal como fizemos na lição anterior:

```python
birds.plot(kind='scatter',x='MaxLength',y='Order',figsize=(12,8))

plt.title('Max Length per Order')
plt.ylabel('Order')
plt.xlabel('Max Length')

plt.show()
```

![comprimento máximo por ordem](../../../../translated_images/pt-PT/scatter-wb.9d98b0ed7f0388af.webp)

Cada ponto representa o comprimento máximo, em centímetros, de uma espécie, agrupada por ordem biológica. Para ver quantas espécies se enquadram em cada intervalo de uma medição, use um histograma.

## Trabalhar com histogramas

Um **histograma** divide os valores numéricos em intervalos chamados **classes**, e, em seguida, conta as observações em cada intervalo. Ao contrário de um gráfico de barras com categorias identificadas, o seu eixo horizontal segue uma escala numérica. Aqui, `kind='hist'` cria um histograma da massa corporal máxima; cada linha conta uma espécie, não uma ave individual.

```python
birds['MaxBodyMass'].plot(kind='hist', bins=10, figsize=(12,12),
                          xlabel='Maximum body mass (g)', ylabel='Number of species')
plt.show()
```

![distribuição de todo o conjunto de dados](../../../../translated_images/pt-PT/dist1-wb.0d0cac82e2974fbb.webp)

A maioria das espécies indicadas tem uma massa corporal máxima inferior a 2 000 g. Experimente usar 30 classes em vez de 10 para ver mais pormenores. A escolha das classes altera a apresentação, não as observações subjacentes:

```python
birds['MaxBodyMass'].plot(kind='hist', bins=30, figsize=(12,12),
                          xlabel='Maximum body mass (g)', ylabel='Number of species')
plt.show()
```

![distribuição de todo o conjunto de dados com mais classes](../../../../translated_images/pt-PT/dist2-wb.2c0a7a3499b2fbf5.webp)

A distribuição completa é **assimétrica à direita**: a maioria das observações está na extremidade inferior, com uma longa cauda em direção a massas maiores. Para estudar espécies mais pequenas, selecione um subconjunto — mas descreva claramente o filtro, porque o novo gráfico já não representa todas as espécies.

Selecione as espécies cuja massa corporal máxima é superior a 1 g e inferior a 60 g e use 40 classes:

```python
filteredBirds = birds[(birds['MaxBodyMass'] > 1) & (birds['MaxBodyMass'] < 60)]      
filteredBirds['MaxBodyMass'].plot(kind='hist', bins=40, figsize=(12,12),
                                  xlabel='Maximum body mass (g)', ylabel='Number of species')
plt.show()     
```

![histograma filtrado](../../../../translated_images/pt-PT/dist3-wb.64b88db7f9780200.webp)

✅ Para voltar à distribuição completa, represente `birds['MaxBodyMass']` em vez de `filteredBirds['MaxBodyMass']`. Selecionar uma coluna e filtrar linhas são operações diferentes.

Também pode experimentar algumas melhorias de cor e rotulagem no histograma:

Um histograma **2D** divide dois eixos numéricos em classes retangulares. A cor de cada retângulo indica quantas observações se enquadram nesse par de intervalos. Compare a massa corporal máxima, em gramas, com o comprimento máximo, em centímetros:

```python
x = filteredBirds['MaxBodyMass']
y = filteredBirds['MaxLength']

fig, ax = plt.subplots(tight_layout=True)
hist = ax.hist2d(x, y)
ax.set(xlabel='Maximum body mass (g)', ylabel='Maximum length (cm)')
fig.colorbar(hist[3], ax=ax, label='Number of species')
```

A barra de cores indica o número de espécies, não a força de uma correlação. Observe onde se concentram as observações e, em seguida, verifique se uma relação aparente se mantém com diferentes escolhas de classes.

![gráfico 2D](../../../../translated_images/pt-PT/2D-wb.ae22fdd33936507a.webp)

Por predefinição, os histogramas funcionam bem com dados numéricos. E se precisar de observar distribuições com base em dados de texto? 

## Explore as distribuições do conjunto de dados com dados de texto 

Este conjunto de dados também inclui informações úteis sobre a categoria e o género, a espécie e a família das aves, bem como o seu estado de conservação. Vamos explorar estas informações sobre conservação. Qual é a distribuição das aves de acordo com o seu estado de conservação?

> ✅ No conjunto de dados, são utilizadas várias siglas para descrever o estado de conservação. Estas siglas provêm das [Categorias da Lista Vermelha da IUCN](https://www.iucnredlist.org/), uma organização que cataloga o estado das espécies.
> 
> - CR: Em perigo crítico
> - EN: Em perigo
> - EX: Extinta
> - LC: Pouco preocupante
> - NT: Quase ameaçada
> - VU: Vulnerável

Agrupe as envergaduras mínimas numéricas por estado de conservação. Use os mesmos limites de classe em todos os grupos, para que as contagens sejam comparáveis. Aqui, **empilhamos** as contagens: a altura total corresponde ao número de espécies nessa classe. Em contrapartida, uma **sobreposição**, desenha barras transparentes umas sobre as outras sem somar as respetivas alturas. O eixo y representa uma contagem, não uma envergadura nem uma massa.

```python
import numpy as np
statuses = {'EX': 'Extinct', 'CR': 'Critically Endangered', 'EN': 'Endangered',
            'NT': 'Near Threatened', 'VU': 'Vulnerable', 'LC': 'Least Concern'}
wingspans = [filteredBirds.loc[filteredBirds.ConservationStatus == code, 'MinWingspan'].dropna()
             for code in statuses]
bins = np.linspace(filteredBirds.MinWingspan.min(), filteredBirds.MinWingspan.max(), 21)
fig, ax = plt.subplots()
counts, edges, patches = ax.hist(wingspans, bins=bins, stacked=True, label=list(statuses.values()))
ax.set(title='Conservation status', xlabel='Minimum wingspan (cm)', ylabel='Number of species')
ax.legend()
plt.show()
```

![agrupamento da envergadura e do estado de conservação](../../../../translated_images/pt-PT/histogram-conservation-wb.3c40450eb072c14d.webp)

A amostra filtrada contém 179 espécies LC, 10 NT, 3 VU e 1 EN; EX e CR não têm observações. Por conseguinte, as contagens absolutas refletem sobretudo o grupo LC, não constituindo prova de que a envergadura permita prever o estado de conservação. Compare proporções ou aplique outros filtros antes de tirar conclusões. A ilustração histórica acima é anterior à versão com classes comuns e barras empilhadas; o gráfico atual deve apresentar os rótulos e as contagens especificados no código.

## Gráficos de densidade

Uma **estimativa de densidade por kernel ((KDE))** representa uma estimativa suavizada de uma distribuição numérica. O eixo vertical é a densidade de probabilidade, não uma contagem: a área sob uma curva normalizada é igual a 1. Isto não tem relação com a densidade populacional das aves, que exigiria contagens de aves individuais por unidade de área.

Para trabalhar com gráficos de densidade, familiarize-se com uma nova biblioteca de gráficos, a [Seaborn](https://seaborn.pydata.org/generated/seaborn.kdeplot.html). 

Depois de carregar o Seaborn, experimente um gráfico de densidade básico:

```python
import seaborn as sns
import matplotlib.pyplot as plt
sns.kdeplot(filteredBirds['MinWingspan'])
plt.show()
```

![Gráfico de densidade](../../../../translated_images/pt-PT/density1.8801043bd4af2567.webp)

A curva resume os mesmos valores de envergadura mínima que o histograma, mas a sua altura não é diretamente comparável à de uma barra de contagem. Como explica a [documentação do Seaborn](https://seaborn.pydata.org/generated/seaborn.kdeplot.html) , a suavização pode ocultar estruturas ou ultrapassar limites válidos. Observações invulgares são motivo para investigar os dados, não para as remover automaticamente.

Agora, estime a distribuição da massa corporal máxima. Esta estimativa da densidade é calculada a partir das observações originais; não suaviza as alturas de um histograma existente:

```python
sns.kdeplot(filteredBirds['MaxBodyMass'])
plt.show()
```

![linha suavizada da massa corporal](../../../../translated_images/pt-PT/density2.8e7647257060ff54.webp)

A **largura de banda** controla a suavização. Um valor menor `bw_adjust` revela mais variação local; um valor maior suaviza mais. Nenhuma das opções é automaticamente mais precisa:

```python
sns.kdeplot(filteredBirds['MaxBodyMass'], bw_adjust=.2)
plt.show()
```

![linha menos suavizada da massa corporal](../../../../translated_images/pt-PT/density3.84ae27da82f31e6b.webp)

✅ Leia sobre os parâmetros disponíveis para este tipo de gráfico e experimente!

Compare as distribuições da massa corporal por ordem biológica. Com `common_norm=False`, a curva de cada grupo tem uma área igual a 1, pelo que compara formas e não dimensões dos grupos. Mantenha uma tabela de contagens junto ao gráfico para mostrar a quantidade de dados que sustenta cada curva:

```python
sns.kdeplot(
   data=filteredBirds.groupby('Order').filter(
       lambda group: len(group) >= 5 and group.MaxBodyMass.nunique() > 1),
   x="MaxBodyMass", hue="Order",
   fill=True, common_norm=False, palette="crest",
   alpha=.5, linewidth=0,
)
```

![massa corporal por ordem](../../../../translated_images/pt-PT/density4.e9d6c033f15c500f.webp)

Também pode comparar duas variáveis. Uma estimativa de densidade por kernel ((KDE)) precisa de um número suficiente de observações com variação. Mantenha todas as espécies como pontos, mas estime a densidade apenas para os grupos com, pelo menos, cinco observações e uma matriz de covariância não singular, ou seja, com (variação em ambas as direções). Esta salvaguarda didática não garante fiabilidade estatística.

```python
pairs = filteredBirds.dropna(subset=['MinLength', 'MaxLength'])
kde_birds = pairs.groupby('ConservationStatus').filter(
    lambda group: len(group) >= 5 and
    np.linalg.matrix_rank(group[['MinLength', 'MaxLength']].cov()) == 2)
fig, ax = plt.subplots()
sns.scatterplot(data=pairs, x='MinLength', y='MaxLength', hue='ConservationStatus', ax=ax)
sns.kdeplot(data=kde_birds, x='MinLength', y='MaxLength', hue='ConservationStatus',
            common_norm=False, legend=False, ax=ax)
ax.set(xlabel='Minimum length (cm)', ylabel='Maximum length (cm)')
plt.show()
```

![várias densidades sobrepostas](../../../../translated_images/pt-PT/multi.56548caa9eae8d0f.webp)

As três observações Vulneráveis e a única observação Em perigo continuam visíveis como pontos, não como contornos de densidade pouco fiáveis. Antes de interpretar o agrupamento aparente, investigue se uma amostra maior o confirmaria.

## 🚀 Desafio

Encontre exemplos de histogramas utilizados noutro domínio. Que medição é representada, o que conta cada classe e de que forma a largura das classes afeta a interpretação? Um gráfico mais complexo não é automaticamente mais útil.

## [Questionário pós-aula](https://ff-quizzes.netlify.app/en/ds/quiz/19)

## Revisão e estudo autónomo

Nesta lição, utilizou Matplotlib e começou a trabalhar com Seaborn para criar gráficos mais sofisticados. Pesquise sobre `kdeplot` no Seaborn, uma «curva contínua de densidade de probabilidade em uma ou mais dimensões». Leia [a documentação](https://seaborn.pydata.org/generated/seaborn.kdeplot.html) para compreender como funciona.

## Trabalho prático

[Aplique as suas competências](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->