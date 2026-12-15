# Visualizando distribuições

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/pt-BR/10-Visualizing-Distributions.8097fd8abd7221a1.webp)|
|:---:|
| Visualizando distribuições - _Esquema visual por [@nitya](https://twitter.com/nitya)_ |

Na lição anterior, você investigou valores suspeitos de envergadura e comparou categorias de aves por comprimento. Aqui, você explorará como as medidas se distribuem entre as espécies listadas. Um valor suspeito merece ser investigado; um valor atípico não é necessariamente um erro.

## [Questionário pré-aula](https://ff-quizzes.netlify.app/en/ds/quiz/18)

## Explore o conjunto de dados de aves

Outra maneira de explorar os dados é observar sua distribuição, ou seja, como os dados estão organizados ao longo de um eixo. Por exemplo, talvez você queira conhecer a distribuição geral da envergadura máxima ou da massa corporal máxima das aves de Minnesota neste conjunto de dados. 

Vamos descobrir alguns fatos sobre as distribuições dos dados neste conjunto de dados. No arquivo _notebook.ipynb_ na raiz da pasta desta lição, importe Pandas, Matplotlib e seus dados:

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


Em geral, você pode observar rapidamente como os dados estão distribuídos usando um gráfico de dispersão, como fizemos na lição anterior:

```python
birds.plot(kind='scatter',x='MaxLength',y='Order',figsize=(12,8))

plt.title('Max Length per Order')
plt.ylabel('Order')
plt.xlabel('Max Length')

plt.show()
```

![comprimento máximo por ordem](../../../../translated_images/pt-BR/scatter-wb.9d98b0ed7f0388af.webp)

Cada ponto representa o comprimento máximo de uma espécie, em centímetros, agrupada por ordem biológica. Para ver quantas espécies estão em cada intervalo de uma medida, use um histograma.

## Trabalhando com histogramas

Um **histograma** divide valores numéricos em intervalos chamados **classes**, e, em seguida, conta as observações em cada intervalo. Ao contrário de um gráfico de barras com categorias nomeadas, seu eixo horizontal segue uma escala numérica. Aqui, `kind='hist'` gera um histograma da massa corporal máxima; cada barra conta uma espécie, não uma ave individual.

```python
birds['MaxBodyMass'].plot(kind='hist', bins=10, figsize=(12,12),
                          xlabel='Maximum body mass (g)', ylabel='Number of species')
plt.show()
```

![distribuição de todo o conjunto de dados](../../../../translated_images/pt-BR/dist1-wb.0d0cac82e2974fbb.webp)

A maioria das espécies listadas tem massa corporal máxima abaixo de 2.000 g. Experimente usar 30 classes em vez de 10 para ver mais detalhes. A escolha das classes altera a visualização, não as observações subjacentes:

```python
birds['MaxBodyMass'].plot(kind='hist', bins=30, figsize=(12,12),
                          xlabel='Maximum body mass (g)', ylabel='Number of species')
plt.show()
```

![distribuição de todo o conjunto de dados com um parâmetro de classes maior](../../../../translated_images/pt-BR/dist2-wb.2c0a7a3499b2fbf5.webp)

A distribuição completa é **assimétrica à direita**: a maioria das observações está próxima do limite inferior, com uma longa cauda em direção a massas maiores. Para estudar espécies menores, selecione um subconjunto — mas descreva o filtro com clareza, pois o novo gráfico já não representa todas as espécies.

Selecione as espécies cuja massa corporal máxima seja maior que 1 g e menor que 60 g e use 40 classes:

```python
filteredBirds = birds[(birds['MaxBodyMass'] > 1) & (birds['MaxBodyMass'] < 60)]      
filteredBirds['MaxBodyMass'].plot(kind='hist', bins=40, figsize=(12,12),
                                  xlabel='Maximum body mass (g)', ylabel='Number of species')
plt.show()     
```

![histograma filtrado](../../../../translated_images/pt-BR/dist3-wb.64b88db7f9780200.webp)

✅ Para voltar à distribuição completa, plote `birds['MaxBodyMass']` em vez de `filteredBirds['MaxBodyMass']`. Selecionar uma coluna e filtrar linhas são operações diferentes.

O histograma também permite experimentar algumas melhorias interessantes de cor e rotulagem:

Um **histograma 2D** divide dois eixos numéricos em classes retangulares. A cor de cada retângulo indica quantas observações se enquadram naquele par de intervalos. Compare a massa corporal máxima, em gramas, com o comprimento máximo, em centímetros:

```python
x = filteredBirds['MaxBodyMass']
y = filteredBirds['MaxLength']

fig, ax = plt.subplots(tight_layout=True)
hist = ax.hist2d(x, y)
ax.set(xlabel='Maximum body mass (g)', ylabel='Maximum length (cm)')
fig.colorbar(hist[3], ax=ax, label='Number of species')
```

A barra de cores indica a contagem de espécies, não a intensidade de uma correlação. Observe onde as observações se agrupam e, em seguida, verifique se uma relação aparente persiste com diferentes escolhas de classes.

![gráfico 2D](../../../../translated_images/pt-BR/2D-wb.ae22fdd33936507a.webp)

Por padrão, histogramas funcionam bem com dados numéricos. E se você precisar ver distribuições de acordo com dados textuais? 

## Explore as distribuições usando dados textuais 

Este conjunto de dados também inclui informações úteis sobre a categoria das aves, seu gênero, espécie e família, além de seu status de conservação. Vamos explorar essas informações sobre conservação. Como as aves se distribuem de acordo com seu status de conservação?

> ✅ No conjunto de dados, são usadas várias siglas para descrever o status de conservação. Essas siglas vêm da [Lista Vermelha de Categorias da IUCN](https://www.iucnredlist.org/), uma organização que cataloga o status das espécies.
> 
> - CR: Criticamente em perigo
> - EN: Em perigo
> - EX: Extinta
> - LC: Pouco preocupante
> - NT: Quase ameaçada
> - VU: Vulnerável

Agrupe as envergaduras mínimas numéricas por status de conservação. Use os mesmos limites de classes para cada grupo, para que as contagens sejam comparáveis. Aqui, nós **empilhamos** as contagens: a altura total representa todas as espécies naquela classe. Já uma **sobreposição**, desenha barras transparentes umas sobre as outras, sem somar suas alturas. O eixo y representa uma contagem, não a envergadura nem a massa.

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

![envergadura e agrupamento por status de conservação](../../../../translated_images/pt-BR/histogram-conservation-wb.3c40450eb072c14d.webp)

A amostra filtrada tem 179 espécies LC, 10 NT, 3 VU e 1 EN; EX e CR não têm observações. Portanto, as contagens brutas refletem principalmente o grupo LC, e não são evidência de que a envergadura prevê o status de conservação. Compare proporções ou aplique outros filtros antes de tirar conclusões. A ilustração histórica acima é anterior à versão com classes compartilhadas e barras empilhadas; o gráfico atual deve apresentar os rótulos e as contagens especificados no código.

## Gráficos de densidade

Uma **estimativa de densidade por kernel (KDE)** gera uma estimativa suavizada de uma distribuição numérica. Seu eixo vertical representa densidade de probabilidade, não uma contagem: a área sob uma curva normalizada é 1. Isso não tem relação com a densidade populacional de aves, que exigiria contagens de aves individuais por unidade de área.

Para trabalhar com gráficos de densidade, familiarize-se com uma nova biblioteca de gráficos, [Seaborn](https://seaborn.pydata.org/generated/seaborn.kdeplot.html). 

Depois de carregar o Seaborn, experimente um gráfico de densidade básico:

```python
import seaborn as sns
import matplotlib.pyplot as plt
sns.kdeplot(filteredBirds['MinWingspan'])
plt.show()
```

![Gráfico de densidade](../../../../translated_images/pt-BR/density1.8801043bd4af2567.webp)

A curva resume os mesmos valores de envergadura mínima do histograma, mas sua altura não é diretamente comparável à altura de uma barra de contagem. Como a [documentação do Seaborn](https://seaborn.pydata.org/generated/seaborn.kdeplot.html) explica, a suavização pode ocultar estruturas ou se estender além dos limites válidos. Observações incomuns são motivo para investigar os dados, não para removê-las automaticamente.

Agora estime a distribuição da massa corporal máxima. Isso estima a densidade a partir das observações originais; não suaviza as alturas de um histograma existente:

```python
sns.kdeplot(filteredBirds['MaxBodyMass'])
plt.show()
```

![linha suavizada da massa corporal](../../../../translated_images/pt-BR/density2.8e7647257060ff54.webp)

A **largura de banda** controla a suavização. Um valor menor `bw_adjust` revela mais variação local; um valor maior suaviza mais. Nenhuma configuração é automaticamente mais precisa:

```python
sns.kdeplot(filteredBirds['MaxBodyMass'], bw_adjust=.2)
plt.show()
```

![linha menos suavizada da massa corporal](../../../../translated_images/pt-BR/density3.84ae27da82f31e6b.webp)

✅ Leia sobre os parâmetros disponíveis para esse tipo de gráfico e experimente!

Compare as distribuições de massa corporal por ordem biológica. Com `common_norm=False`, a curva de cada grupo tem área 1, então você compara as formas, não o tamanho dos grupos. Mantenha uma tabela de contagens ao lado do gráfico para mostrar quantos dados sustentam cada curva:

```python
sns.kdeplot(
   data=filteredBirds.groupby('Order').filter(
       lambda group: len(group) >= 5 and group.MaxBodyMass.nunique() > 1),
   x="MaxBodyMass", hue="Order",
   fill=True, common_norm=False, palette="crest",
   alpha=.5, linewidth=0,
)
```

![massa corporal por ordem](../../../../translated_images/pt-BR/density4.e9d6c033f15c500f.webp)

Você também pode comparar duas variáveis. Uma estimativa de densidade por kernel (KDE) precisa de observações variadas em quantidade suficiente. Mantenha todas as espécies visíveis como pontos, mas estime a densidade apenas para grupos com pelo menos cinco observações e covariância não singular (variação nas duas direções). Essa verificação didática não garante confiabilidade estatística.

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

![densidades múltiplas sobrepostas](../../../../translated_images/pt-BR/multi.56548caa9eae8d0f.webp)

As três observações Vulneráveis e a única observação Em perigo continuam visíveis como pontos, e não como contornos de densidade pouco confiáveis. Investigue se uma amostra maior sustentaria o agrupamento aparente antes de interpretá-lo.

## 🚀 Desafio

Encontre exemplos de histogramas usados em outra área. Que medida é representada, o que cada classe conta e como a largura das classes afeta a interpretação? Um gráfico mais complexo não é automaticamente mais útil.

## [Questionário pós-aula](https://ff-quizzes.netlify.app/en/ds/quiz/19)

## Revisão e estudo individual

Nesta lição, você usou Matplotlib e começou a trabalhar com Seaborn para criar gráficos mais sofisticados. Pesquise sobre `kdeplot` no Seaborn, uma "curva contínua de densidade de probabilidade em uma ou mais dimensões". Leia [a documentação](https://seaborn.pydata.org/generated/seaborn.kdeplot.html) para entender como funciona.

## Tarefa

[Aplique suas habilidades](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->