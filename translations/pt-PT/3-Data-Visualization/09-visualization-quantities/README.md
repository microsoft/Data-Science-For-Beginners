# Visualizar quantidades

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/pt-PT/09-Visualizing-Quantities.5c846edd805a5238.webp)|
|:---:|
| Visualizar quantidades - _Esquema visual por [@nitya](https://twitter.com/nitya)_ |

Nesta lição, utilizará Python para comparar medidas e contar categorias num conjunto de dados de espécies de aves do Minnesota. Cada uma das 443 linhas descreve uma espécie, não uma ave individual nem um levantamento populacional. Também investigará medidas suspeitas, em vez de presumir que um conjunto de dados preparado não contém erros.

## [Questionário pré-aula](https://ff-quizzes.netlify.app/en/ds/quiz/16)

## Observar a envergadura das aves com Matplotlib

Uma excelente biblioteca para criar gráficos simples e sofisticados de vários tipos é a [Matplotlib](https://matplotlib.org/stable/index.html). Em termos gerais, o processo de representação gráfica de dados com estas bibliotecas inclui identificar as partes do dataframe que pretende analisar, aplicar as transformações necessárias a esses dados, atribuir valores aos eixos x e y, decidir que tipo de gráfico apresentar e, por fim, apresentar o gráfico. O Matplotlib oferece uma grande variedade de visualizações, mas, nesta lição, vamos concentrar-nos nas mais adequadas para visualizar quantidades: gráficos de linhas, gráficos de dispersão e gráficos de barras.

> ✅ Escolha o gráfico mais adequado à estrutura dos seus dados e à história que pretende contar. 
>
> - Para analisar tendências ao longo do tempo: linhas
> - Para comparar valores por categoria: barras ou colunas
> - Para mostrar como as partes se relacionam com o todo: circular
> - Para mostrar a distribuição de valores numéricos: histograma ou diagrama de caixa
> - Para mostrar relações entre duas medidas: gráfico de dispersão

Se tiver um conjunto de dados e precisar de descobrir a quantidade de determinado elemento, uma das primeiras tarefas será analisar os respetivos valores. 

✅ Existem excelentes «folhas de consulta rápida» para o Matplotlib [aqui](https://matplotlib.org/cheatsheets/cheatsheets.pdf).

## Criar um gráfico de linhas com os valores da envergadura das aves

Abra o `notebook.ipynb` ficheiro na raiz desta pasta da lição e adicione uma célula.

> Nota: os dados estão armazenados na raiz deste repositório, na pasta `/data` .

```python
import pandas as pd
import matplotlib.pyplot as plt
birds = pd.read_csv('../../data/birds.csv')
birds.head()
```

Estes dados combinam texto e números:


|      | Name                         | ScientificName         | Category              | Order        | Family   | Genus       | ConservationStatus | MinLength | MaxLength | MinBodyMass | MaxBodyMass | MinWingspan | MaxWingspan |
| ---: | :--------------------------- | :--------------------- | :-------------------- | :----------- | :------- | :---------- | :----------------- | --------: | --------: | ----------: | ----------: | ----------: | ----------: |
|    0 | Black-bellied whistling-duck | Dendrocygna autumnalis | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        47 |        56 |         652 |        1020 |          76 |          94 |
|    1 | Fulvous whistling-duck       | Dendrocygna bicolor    | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        45 |        53 |         712 |        1050 |          85 |          93 |
|    2 | Snow goose                   | Anser caerulescens     | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        79 |        2050 |        4050 |         135 |         165 |
|    3 | Ross's goose                 | Anser rossii           | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |      57.3 |        64 |        1066 |        1567 |         113 |         116 |
|    4 | Greater white-fronted goose  | Anser albifrons        | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        81 |        1930 |        3310 |         130 |         165 |

Vamos representar graficamente os valores máximos da envergadura. Esta primeira linha liga as linhas pela ordem em que aparecem no conjunto de dados, não por ordem cronológica: os segmentos de ligação servem apenas para demonstrar a representação gráfica, não são prova de uma tendência. Os comprimentos e as envergaduras são expressos em centímetros (cm), e a massa corporal em gramas (g), sendo os valores suspeitos investigados mais abaixo.

```python
wingspan = birds['MaxWingspan'] 
wingspan.plot()
```

![Envergadura máxima](../../../../translated_images/pt-PT/max-wingspan-02.e79fd847b2640b89.webp)

O que nota de imediato? Parece haver pelo menos um valor atípico — é uma envergadura e tanto! Uma envergadura de 2300 centímetros equivale a 23 metros — haverá pterodáctilos a vaguear pelo Minnesota? Vamos investigar.

Poderia ordenar as medidas no Excel para localizar estes valores invulgares. Aqui, continue a investigá-los diretamente no gráfico; não os corrija sem verificar a fonte e as unidades.

Adicione rótulos ao eixo x para mostrar de que tipo de aves se trata:

```python
plt.title('Max Wingspan in Centimeters')
plt.ylabel('Wingspan (CM)')
plt.xlabel('Birds')
plt.xticks(rotation=45)
x = birds['Name'] 
y = birds['MaxWingspan']

plt.plot(x, y)

plt.show()
```

![envergadura com rótulos](../../../../translated_images/pt-PT/max-wingspan-labels-02.aa90e826ca49a9d1.webp)

Mesmo com os rótulos rodados 45 graus, são demasiados para conseguir lê-los. Vamos experimentar outra estratégia: identificar apenas os valores atípicos e colocar os rótulos dentro do gráfico. Pode usar um gráfico de dispersão para ter mais espaço para os rótulos:

```python
plt.title('Max Wingspan in Centimeters')
plt.ylabel('Wingspan (CM)')
plt.tick_params(axis='both',which='both',labelbottom=False,bottom=False)

for i in range(len(birds)):
    x = birds['Name'][i]
    y = birds['MaxWingspan'][i]
    plt.plot(x, y, 'bo')
    if birds['MaxWingspan'][i] > 500:
        plt.text(x, y * (1 - 0.05), birds['Name'][i], fontsize=12)
    
plt.show()
```

O que se passa aqui? Utilizou `tick_params` para ocultar os rótulos inferiores e, em seguida, criou um ciclo sobre o conjunto de dados das aves. Ao representar o gráfico com pequenos pontos azuis redondos usando `bo`, verificou se alguma ave tinha uma envergadura máxima superior a 500 e, em caso afirmativo, apresentou o respetivo rótulo junto ao ponto. Deslocou ligeiramente os rótulos no eixo y (`y * (1 - 0.05)`) e usou o nome da ave como rótulo.

O que descobriu?

![valores atípicos](../../../../translated_images/pt-PT/labeled-wingspan-02.6110e2d2401cd523.webp)

## Filtrar os dados

A águia-careca e o falcão-da-pradaria têm envergaduras registadas invulgarmente grandes. Um **valor atípico** é um valor muito afastado da maioria dos outros; pode refletir uma incompatibilidade de unidades, um erro de registo ou uma observação real. Só o gráfico não nos permite saber qual das hipóteses é a correta. Para comparar, crie um gráfico que omita temporariamente estas duas espécies:

```python
plt.title('Max Wingspan in Centimeters')
plt.ylabel('Wingspan (CM)')
plt.xlabel('Birds')
plt.tick_params(axis='both',which='both',labelbottom=False,bottom=False)
for i in range(len(birds)):
    x = birds['Name'][i]
    y = birds['MaxWingspan'][i]
    if birds['Name'][i] not in ['Bald eagle', 'Prairie falcon']:
        plt.plot(x, y, 'bo')
plt.show()
```

Este gráfico exclui temporariamente duas envergaduras suspeitas; não altera `birds`. Verifique as unidades na fonte antes de corrigir as medidas. Mantenha todas as aves nas contagens e nos comprimentos, que não dependem destas envergaduras.

![gráfico de dispersão das envergaduras](../../../../translated_images/pt-PT/scatterplot-wingspan-02.1c33790094ce36a7.webp)

Agora que é mais fácil comparar as envergaduras restantes, volte ao conjunto de dados completo para analisar outras questões.

Embora os gráficos de linhas e de dispersão possam apresentar informações sobre os valores dos dados e as respetivas distribuições, queremos analisar os valores inerentes a este conjunto de dados. Poderia criar visualizações para responder às seguintes perguntas sobre quantidades:

> - Quantas espécies listadas pertencem a cada categoria de aves?
> - Quantas espécies listadas têm cada estado de conservação registado?
> - Quantas espécies listadas pertencem a cada género ou ordem (grupos de classificação biológica)?

## Explorar gráficos de barras

Os gráficos de barras são úteis quando é necessário apresentar agrupamentos de dados. Vamos explorar as categorias de aves existentes neste conjunto de dados para descobrir qual é a mais comum em número de espécies.

No ficheiro do notebook, crie um gráfico de barras básico.

✅ Utilize os registos das 443 espécies para contar as categorias. Uma envergadura suspeita não invalida a categoria de uma espécie.

Escolha uma quantidade com uma única unidade clara. Conte as espécies de cada categoria, em vez de empilhar comprimentos e massas, que não podem ser somados de forma significativa:

```python
category_count = birds['Category'].value_counts()
category_count.plot.bar(title='Birds of Minnesota', ylabel='Number of species')

```

Os muitos nomes de categorias sobrecarregam o eixo horizontal. Coloque as barras na horizontal para facilitar a leitura dos rótulos sem alterar as contagens.

✅ Repare que utiliza Pandas para gerir os dados e, em seguida, deixa o Matplotlib tratar da criação do gráfico.

Como existem muitas categorias, coloque os respetivos rótulos no eixo vertical e utilize barras horizontais:

```python
category_count = birds['Category'].value_counts()
plt.rcParams['figure.figsize'] = [6, 12]
category_count.plot.barh(xlabel='Number of species', ylabel='Category')
```

![categoria e comprimento](../../../../translated_images/pt-PT/category-counts-02.0b9a0a4de42275ae.webp)

Patos,/gansos e/aves aquáticas é a categoria com mais espécies listadas: 45. Isto não significa que contenha o maior número de aves individuais no Minnesota; o conjunto de dados não mede a abundância. Inclua as contagens por categoria numa tabela junto ao gráfico, para que os leitores possam consultar os valores exatos sem depender da imagem.

✅ Experimente outras contagens neste conjunto de dados. Há alguma coisa que o surpreenda?

## Comparar dados

Pode experimentar diferentes comparações de dados agrupados criando novos eixos. Experimente comparar MaxLength por categoria de ave:

```python
lengths = birds.groupby('Category').agg(MinLength=('MinLength', 'min'),
                                       MaxLength=('MaxLength', 'max'))
plt.barh(y=lengths.index, width=lengths['MaxLength'])
plt.xlabel('Maximum length (cm)')
plt.rcParams['figure.figsize'] = [6, 12]
plt.show()
```

![comparar dados](../../../../translated_images/pt-PT/category-length-02.7304bf519375c980.webp)

Compare os valores com o que espera destas aves, mas consulte a tabela antes de aceitar o resultado. Um gráfico que parece plausível não prova que as medidas subjacentes estejam corretas.

Pode criar visualizações de gráficos de barras mais interessantes sobrepondo dados. Vamos sobrepor o comprimento mínimo e máximo de uma determinada categoria de aves:

```python
minLength = lengths['MinLength']
maxLength = lengths['MaxLength']
category = lengths.index

plt.barh(category, maxLength, label='Longest maximum')
plt.barh(category, minLength, label='Shortest minimum')
plt.xlabel('Length (cm)')
plt.legend()

plt.show()
```

Cada categoria tem uma barra para o maior valor máximo e outra para o menor valor mínimo. Estes extremos podem corresponder a espécies diferentes, pelo que a diferença não representa a amplitude de crescimento de uma ave individual. As imagens históricas mostram versões anteriores; utilize a agregação explícita e a legenda do código atual.

![valores sobrepostos](../../../../translated_images/pt-PT/superimposed-02.f03058536baeb2ed.webp)

## 🚀 Desafio

Este conjunto de dados sobre aves oferece uma grande quantidade de informações sobre diferentes tipos de aves num determinado ecossistema. Pesquise na Internet outros conjuntos de dados relacionados com aves. Pratique a criação de gráficos com estes dados para descobrir factos que desconhecia.

## [Questionário pós-aula](https://ff-quizzes.netlify.app/en/ds/quiz/17)

## Revisão e estudo autónomo

Nesta primeira lição, aprendeu algumas formas de utilizar o Matplotlib para visualizar quantidades. Pesquise outras formas de trabalhar com conjuntos de dados para os visualizar. [Plotly](https://github.com/plotly/plotly.py) é uma ferramenta que não abordaremos nestas lições, por isso explore o que tem para oferecer.

## Trabalho

[Linhas, gráficos de dispersão e barras](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->