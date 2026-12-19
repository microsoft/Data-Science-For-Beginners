# Visualizando quantidades

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/pt-BR/09-Visualizing-Quantities.5c846edd805a5238.webp)|
|:---:|
| Visualizando quantidades - _Esquema visual de [@nitya](https://twitter.com/nitya)_ |

Nesta lição, você usará Python para comparar medidas e contar categorias em um conjunto de dados de espécies de aves de Minnesota. Cada uma das 443 linhas descreve uma espécie, não uma ave individual nem um levantamento populacional. Você também investigará medidas suspeitas, em vez de presumir que um conjunto de dados preparado não contém erros.

## [Questionário pré-aula](https://ff-quizzes.netlify.app/en/ds/quiz/16)

## Observe a envergadura com Matplotlib

Uma excelente biblioteca para criar gráficos e diagramas simples e sofisticados de vários tipos é [Matplotlib](https://matplotlib.org/stable/index.html). Em termos gerais, o processo de plotar dados usando essas bibliotecas inclui identificar as partes do seu dataframe que você quer analisar, realizar as transformações necessárias nesses dados, atribuir valores aos eixos x e y, decidir que tipo de gráfico exibir e, então, exibi-lo. Matplotlib oferece uma grande variedade de visualizações, mas, para esta lição, vamos nos concentrar nas mais adequadas para visualizar quantidades: gráficos de linhas, gráficos de dispersão e gráficos de barras.

> ✅ Escolha o gráfico mais adequado à estrutura dos seus dados e à história que você quer contar. 
>
> - Para analisar tendências ao longo do tempo: linhas
> - Para comparar valores entre categorias: barras ou colunas
> - Para mostrar como as partes se relacionam com o todo: pizza
> - Para mostrar uma distribuição numérica: histograma ou gráfico de caixa
> - Para mostrar relações entre duas medidas: gráfico de dispersão

Se você tem um conjunto de dados e precisa descobrir quanto de determinado item está incluído nele, uma das primeiras tarefas será examinar seus valores. 

✅ Há ótimos “guias de consulta rápida” disponíveis para Matplotlib [aqui](https://matplotlib.org/cheatsheets/cheatsheets.pdf).

## Crie um gráfico de linhas com os valores da envergadura das aves

Abra o `notebook.ipynb` arquivo na raiz da pasta desta lição e adicione uma célula.

> Observação: os dados estão armazenados na pasta `/data` na raiz deste repositório.

```python
import pandas as pd
import matplotlib.pyplot as plt
birds = pd.read_csv('../../data/birds.csv')
birds.head()
```

Estes dados são uma combinação de texto e números:


|      | Name                         | ScientificName         | Category              | Order        | Family   | Genus       | ConservationStatus | MinLength | MaxLength | MinBodyMass | MaxBodyMass | MinWingspan | MaxWingspan |
| ---: | :--------------------------- | :--------------------- | :-------------------- | :----------- | :------- | :---------- | :----------------- | --------: | --------: | ----------: | ----------: | ----------: | ----------: |
|    0 | Marreca-caneleira | Dendrocygna autumnalis | Patos/Gansos/Aves aquáticas | Anseriformes | Anatidae | Dendrocygna | LC                 |        47 |        56 |         652 |        1020 |          76 |          94 |
|    1 | Marreca-cabocla       | Dendrocygna bicolor    | Patos/Gansos/Aves aquáticas | Anseriformes | Anatidae | Dendrocygna | LC                 |        45 |        53 |         712 |        1050 |          85 |          93 |
|    2 | Ganso-das-neves                   | Anser caerulescens     | Patos/Gansos/Aves aquáticas | Anseriformes | Anatidae | Anser       | LC                 |        64 |        79 |        2050 |        4050 |         135 |         165 |
|    3 | Ganso-de-Ross                 | Anser rossii           | Patos/Gansos/Aves aquáticas | Anseriformes | Anatidae | Anser       | LC                 |      57.3 |        64 |        1066 |        1567 |         113 |         116 |
|    4 | Ganso-de-testa-branca  | Anser albifrons        | Patos/Gansos/Aves aquáticas | Anseriformes | Anatidae | Anser       | LC                 |        64 |        81 |        1930 |        3310 |         130 |         165 |

Vamos plotar os valores máximos da envergadura. Esta primeira linha conecta as linhas na ordem em que aparecem no conjunto de dados, não em ordem temporal: os segmentos que as conectam servem apenas para demonstrar a plotagem, não são evidência de uma tendência. O comprimento e a envergadura são tratados como centímetros (cm), e a massa corporal como gramas (g), com os valores suspeitos sendo investigados abaixo.

```python
wingspan = birds['MaxWingspan'] 
wingspan.plot()
```

![Envergadura máxima](../../../../translated_images/pt-BR/max-wingspan-02.e79fd847b2640b89.webp)

O que você percebe de imediato? Parece haver pelo menos um valor discrepante — é uma envergadura e tanto! Uma envergadura de 2300 centímetros equivale a 23 metros. Será que há pterodáctilos vagando por Minnesota? Vamos investigar.

Você poderia ordenar as medidas no Excel para localizar esses valores incomuns. Aqui, continue investigando-os diretamente no gráfico; não os corrija sem verificar a fonte e as unidades.

Adicione rótulos ao eixo x para mostrar de que tipo de aves estamos falando:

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

![envergadura com rótulos](../../../../translated_images/pt-BR/max-wingspan-labels-02.aa90e826ca49a9d1.webp)

Mesmo com os rótulos girados em 45 graus, há muitos para conseguir ler. Vamos tentar outra estratégia: rotule apenas os valores discrepantes e coloque os rótulos dentro do gráfico. Você pode usar um gráfico de dispersão para abrir mais espaço para os rótulos:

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

O que está acontecendo aqui? Você usou `tick_params` para ocultar os rótulos inferiores e, em seguida, criou um loop sobre o conjunto de dados das aves. Ao plotar o gráfico com pequenos pontos azuis usando `bo`, você verificou se alguma ave tinha uma envergadura máxima superior a 500 e, nesse caso, exibiu seu rótulo ao lado do ponto. Você deslocou um pouco os rótulos no eixo y (`y * (1 - 0.05)`) e usou o nome da ave como rótulo.

O que você descobriu?

![valores discrepantes](../../../../translated_images/pt-BR/labeled-wingspan-02.6110e2d2401cd523.webp)

## Filtre seus dados

A águia-careca e o falcão-da-pradaria têm registros de envergadura excepcionalmente grandes. Um **valor discrepante** é um valor muito distante da maioria dos outros; pode refletir uma incompatibilidade de unidades, um erro de registro ou uma observação genuína. O gráfico, por si só, não permite saber qual dessas possibilidades é correta. Para comparar, desenhe um gráfico que omita temporariamente essas duas espécies:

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

Este gráfico exclui temporariamente duas envergaduras suspeitas; ele não altera `birds`. Verifique as unidades na fonte antes de corrigir as medidas. Mantenha todas as aves na contagem e nos comprimentos, que não dependem dessas envergaduras.

![gráfico de dispersão das envergaduras](../../../../translated_images/pt-BR/scatterplot-wingspan-02.1c33790094ce36a7.webp)

Agora que ficou mais fácil comparar as envergaduras restantes, volte ao conjunto de dados completo para investigar outras questões.

Embora os gráficos de linhas e de dispersão possam exibir informações sobre os valores e suas distribuições, queremos pensar nos valores inerentes a este conjunto de dados. Você poderia criar visualizações para responder às seguintes perguntas sobre quantidades:

> - Quantas espécies listadas pertencem a cada categoria de ave?
> - Quantas espécies listadas têm cada status de conservação registrado?
> - Quantas espécies listadas pertencem a cada gênero ou ordem (grupos de classificação biológica)?

## Explore gráficos de barras

Os gráficos de barras são úteis quando você precisa mostrar agrupamentos de dados. Vamos explorar as categorias de aves presentes neste conjunto de dados para descobrir qual é a mais comum em número de espécies.

No arquivo do notebook, crie um gráfico de barras básico.

✅ Use os registros das 443 espécies para contar as categorias. Uma envergadura suspeita não invalida a categoria de uma espécie.

Escolha uma quantidade com uma única unidade clara. Conte as espécies em cada categoria em vez de empilhar comprimentos e massas, que não podem ser somados de forma significativa:

```python
category_count = birds['Category'].value_counts()
category_count.plot.bar(title='Birds of Minnesota', ylabel='Number of species')

```

Muitos nomes de categorias se amontoam no eixo horizontal. Gire as barras para que os rótulos fiquem mais fáceis de ler, sem alterar as contagens.

✅ Observe que você usa Pandas para gerenciar os dados e, em seguida, deixa o Matplotlib cuidar dos gráficos.

Como há muitas categorias, coloque os rótulos no eixo vertical e use barras horizontais:

```python
category_count = birds['Category'].value_counts()
plt.rcParams['figure.figsize'] = [6, 12]
category_count.plot.barh(xlabel='Number of species', ylabel='Category')
```

![categoria e comprimento](../../../../translated_images/pt-BR/category-counts-02.0b9a0a4de42275ae.webp)

A categoria Patos,/Gansos/e Aves aquáticas tem o maior número de espécies listadas: 45. Isso não significa que ela contenha o maior número de aves individuais em Minnesota; o conjunto de dados não mede a abundância. Inclua as contagens por categoria em uma tabela junto com o gráfico, para que os leitores possam consultar os valores exatos sem depender da imagem.

✅ Experimente contar outras coisas neste conjunto de dados. Algo surpreendeu você?

## Comparando dados

Você pode experimentar diferentes comparações de dados agrupados criando novos eixos. Experimente comparar o MaxLength de uma ave com base em sua categoria:

```python
lengths = birds.groupby('Category').agg(MinLength=('MinLength', 'min'),
                                       MaxLength=('MaxLength', 'max'))
plt.barh(y=lengths.index, width=lengths['MaxLength'])
plt.xlabel('Maximum length (cm)')
plt.rcParams['figure.figsize'] = [6, 12]
plt.show()
```

![comparando dados](../../../../translated_images/pt-BR/category-length-02.7304bf519375c980.webp)

Compare os valores com o que você espera dessas aves, mas confira a tabela antes de aceitar o resultado. Um gráfico que parece plausível não prova que as medidas subjacentes estejam corretas.

Você pode criar visualizações mais interessantes com gráficos de barras sobrepondo dados. Vamos sobrepor o comprimento mínimo e o máximo em uma determinada categoria de ave:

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

Cada categoria tem uma barra para seu comprimento máximo mais longo e outra para seu comprimento mínimo mais curto. Esses extremos podem pertencer a espécies diferentes, portanto, a diferença não representa a faixa de crescimento de uma ave individual. As imagens históricas mostram versões anteriores; use a agregação explícita e a legenda no código atual.

![valores sobrepostos](../../../../translated_images/pt-BR/superimposed-02.f03058536baeb2ed.webp)

## 🚀 Desafio

Este conjunto de dados sobre aves oferece muitas informações sobre diferentes tipos de aves em um ecossistema específico. Pesquise na internet para encontrar outros conjuntos de dados sobre aves. Pratique a criação de gráficos e diagramas com esses dados para descobrir fatos que você ainda não conhecia.

## [Questionário pós-aula](https://ff-quizzes.netlify.app/en/ds/quiz/17)

## Revisão e estudo individual

Esta primeira lição apresentou algumas informações sobre como usar Matplotlib para visualizar quantidades. Pesquise outras maneiras de trabalhar com conjuntos de dados para visualização. [Plotly](https://github.com/plotly/plotly.py) é uma ferramenta que não abordaremos nestas lições; então, confira o que ela oferece.

## Tarefa

[Linhas, dispersões e barras](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->