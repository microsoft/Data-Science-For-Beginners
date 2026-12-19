# Visualizando proporções

|![ Estchnote by [(@sketchthedobo)](https://sketchthedocs.dev) ](../../../../translated_images/pt-BR/11-Visualizing-Proportions.3e82f24af94d206e.webp)|
|:---:|
|Visualizando proporções - _Esboço de [@nitya](https://twitter.com/nitya)_ |

Nesta lição, você vai visualizar **proporções**: contagens de categorias divididas pelo número total de observações. O conjunto de dados de cogumelos Agaricus/Lepiota contém 8.124 amostras hipotéticas com 23 colunas. O número de linhas não representa uma contagem de espécies distintas nem uma estimativa de sua abundância na natureza.

Estas amostras servem para aprender análise de dados, não para decidir se um cogumelo real é seguro para comer. Você vai comparar três maneiras de exibir partes de um todo:

- Gráficos de pizza 🥧
- Gráficos de rosca 🍩
- Gráficos waffle 🧇

> 💡 Use os exemplos com Matplotlib e PyWaffle desta lição para explorar o conjunto de dados de cogumelos. O repositório Charticulator da Microsoft [repositório Charticulator](https://github.com/microsoft/charticulator) está arquivado; seus tutoriais históricos não são um percurso de aprendizagem obrigatório nem mantido.

## [Questionário pré-aula](https://ff-quizzes.netlify.app/en/ds/quiz/20)

## Conheça seus cogumelos 🍄

Cogumelos são muito interessantes. Vamos importar um conjunto de dados para estudá-los:

```python
import pandas as pd
import matplotlib.pyplot as plt
mushrooms = pd.read_csv('../../data/mushrooms.csv')
mushrooms.head()
```

Uma tabela é exibida com alguns dados excelentes para análise:


| class     | cap-shape | cap-surface | cap-color | bruises | odor    | gill-attachment | gill-spacing | gill-size | gill-color | stalk-shape | stalk-root | stalk-surface-above-ring | stalk-surface-below-ring | stalk-color-above-ring | stalk-color-below-ring | veil-type | veil-color | ring-number | ring-type | spore-print-color | population | habitat |
| --------- | --------- | ----------- | --------- | ------- | ------- | --------------- | ------------ | --------- | ---------- | ----------- | ---------- | ------------------------ | ------------------------ | ---------------------- | ---------------------- | --------- | ---------- | ----------- | --------- | ----------------- | ---------- | ------- |
| Poisonous | Convex    | Smooth      | Brown     | Bruises | Pungent | Free            | Close        | Narrow    | Black      | Enlarging   | Equal      | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Black             | Scattered  | Urban   |
| Edible    | Convex    | Smooth      | Yellow    | Bruises | Almond  | Free            | Close        | Broad     | Black      | Enlarging   | Club       | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Brown             | Numerous   | Grasses |
| Edible    | Bell      | Smooth      | White     | Bruises | Anise   | Free            | Close        | Broad     | Brown      | Enlarging   | Club       | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Brown             | Numerous   | Meadows |
| Poisonous | Convex    | Scaly       | White     | Bruises | Pungent | Free            | Close        | Narrow    | Brown      | Enlarging   | Equal      | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Black             | Scattered  | Urban   |

As colunas descrevem categorias usando texto. Para plotar proporções, conte as linhas em cada categoria; não é necessário atribuir números arbitrários aos nomes das categorias. No perfil didático de pandas 2.3 do curso, essas colunas de texto usam o `object` dtype (tipo de dado):

```python
print(mushrooms.select_dtypes(["object"]).columns)
```

A saída é:

```output
Index(['class', 'cap-shape', 'cap-surface', 'cap-color', 'bruises', 'odor',
       'gill-attachment', 'gill-spacing', 'gill-size', 'gill-color',
       'stalk-shape', 'stalk-root', 'stalk-surface-above-ring',
       'stalk-surface-below-ring', 'stalk-color-above-ring',
       'stalk-color-below-ring', 'veil-type', 'veil-color', 'ring-number',
       'ring-type', 'spore-print-color', 'population', 'habitat'],
      dtype='object')
```

Versões mais recentes do pandas podem inferir um dtype string dedicado, portanto a lista acima pode ser diferente. A conversão opcional a seguir altera as colunas de texto detectadas para o `category` dtype; as etapas de contagem funcionam tanto com colunas de texto quanto com colunas categóricas.

```python
cols = mushrooms.select_dtypes(["object"]).columns
mushrooms[cols] = mushrooms[cols].astype('category')
```

```python
edibleclass=mushrooms.groupby('class', observed=True).count()
edibleclass
```

`edibleclass` é um novo resumo agrupado pela classe comestível/venenosa; as linhas originais em `mushrooms` continuam disponíveis. `count()` conta as entradas não ausentes em cada coluna. Neste caso, essas contagens coincidem porque as colunas usadas nestes gráficos não têm entradas ausentes.


| Classe | Contagem de amostras | Proporção das 8.124 amostras |
| --- | ---: | ---: |
| Comestível | 4,208 | 51.8% |
| Venenoso | 3,916 | 48.2% |

Esta tabela compacta resume as contagens usadas abaixo. A coluna de origem `population` contém rótulos de categoria como “Scattered”; `edibleclass['population']` contém a **contagem de entradas não ausentes**, não uma população de cogumelos medida.

Se você seguir a ordem apresentada nesta tabela para criar os rótulos das categorias de classe, poderá criar um gráfico de pizza:

## Pizza!

Um **gráfico de pizza** divide um círculo em fatias proporcionais às contagens. Use categorias mutuamente exclusivas que, juntas, componham o todo indicado. Mantenha uma tabela de contagens ao lado do gráfico para que os leitores não precisem estimar os valores pelos ângulos das fatias.

```python
labels=edibleclass.index
plt.pie(edibleclass['population'],labels=labels,autopct='%.1f %%')
plt.title('Edible?')
plt.show()
```

Voilà, um gráfico de pizza que mostra as proporções desses dados de acordo com estas duas classes de cogumelos. É muito importante acertar a ordem dos rótulos, especialmente neste caso; portanto, verifique a ordem em que a matriz de rótulos é criada!

![gráfico de pizza](../../../../translated_images/pt-BR/pie1-wb.e201f2fcc3354131.webp)

## Gráficos de rosca!

Um gráfico de pizza um pouco mais interessante visualmente é o gráfico de rosca, que tem um furo no meio. Vamos analisar nossos dados usando esse método.

Confira os diferentes habitats onde os cogumelos crescem:

```python
habitat=mushrooms.groupby('habitat', observed=True).count()
habitat
```

Aqui, você está agrupando os dados por habitat. Há 7 listados, então use-os como rótulos do gráfico de rosca:

```python
labels=habitat.index

plt.pie(habitat['class'], labels=labels,
        autopct='%1.1f%%', pctdistance=0.85)
  
center_circle = plt.Circle((0, 0), 0.40, fc='white')
fig = plt.gcf()

fig.gca().add_artist(center_circle)
  
plt.title('Mushroom Habitats')
  
plt.show()
```

![gráfico de rosca](../../../../translated_images/pt-BR/donut-wb.be3c12a22712302b.webp)

Este código adiciona um círculo branco sobre o centro da pizza. Altere `0.40` para ajustar o raio do furo, não as proporções subjacentes. Para sete categorias, um gráfico de barras horizontal com rótulos costuma facilitar a comparação em relação às fatias.

Os gráficos de rosca podem ser ajustados de várias maneiras para alterar os rótulos. Em particular, os rótulos podem ser destacados para facilitar a leitura. Saiba mais na [documentação](https://matplotlib.org/stable/gallery/pie_and_polar_charts/pie_and_donut_labels.html?highlight=donut).

Agora que você sabe como agrupar os dados e exibi-los em um gráfico de pizza ou de rosca, pode explorar outros tipos de gráficos. Experimente um gráfico waffle, que é apenas outra maneira de explorar quantidades.

## Gráficos waffle!

Um gráfico “waffle” exibe proporções como uma grade de quadrados. Use [PyWaffle](https://pywaffle.readthedocs.io/) do [ambiente compartilhado do curso](../../INSTALLATION.md); prepare-o antes de abrir o notebook em vez de instalar pacotes dentro das células de análise.

Selecione um segmento dos seus dados para agrupar:

```python
capcolor=mushrooms.groupby('cap-color', observed=True).count()
capcolor
```

Crie um gráfico waffle criando rótulos e, em seguida, agrupando seus dados:

```python
import numpy as np
from pywaffle import Waffle

quotas = capcolor['class'] / capcolor['class'].sum() * 1000
waffle_counts = np.floor(quotas).astype(int)
remainder = 1000 - waffle_counts.sum()
largest = (quotas - waffle_counts).sort_values(ascending=False, kind='stable').index[:remainder]
waffle_counts.loc[largest] += 1
palette = {'Brown': 'brown', 'Buff': 'tan', 'Cinnamon': 'maroon', 'Green': 'green',
           'Pink': 'pink', 'Purple': 'purple', 'Red': 'red', 'White': 'whitesmoke', 'Yellow': 'yellow'}
fig = plt.figure(
    FigureClass=Waffle, rows=20, columns=50,
    values=waffle_counts.to_dict(), labels=list(waffle_counts.index),
    figsize=(12, 6), colors=[palette[name] for name in waffle_counts.index],
    legend={'loc': 'upper left', 'bbox_to_anchor': (1.02, 1)},
    title={'label': 'Mushroom cap colors — each tile ≈ 0.1%'},
)
```

Cada um dos 1.000 blocos representa aproximadamente 0,1% das observações. Arredondar para baixo as cotas exatas e atribuir os blocos restantes às maiores partes fracionárias mantém o total em exatamente 1.000; cada categoria difere de sua proporção exata em menos de um bloco. Os rótulos e as cores seguem o mesmo índice de categoria, portanto não podem ficar desalinhados sem que isso seja percebido. Estas amostras hipotéticas servem para análise, nunca como orientação sobre a comestibilidade de cogumelos.

![gráfico waffle](../../../../translated_images/pt-BR/waffle.5455dbae4ccf17d5.webp)

✅ O PyWaffle também oferece suporte a ícones dos recursos Font Awesome incluídos no pacote; os ícones disponíveis dependem da versão instalada. Se você experimentar ícones, mantenha o tamanho consistente e forneça contagens ou porcentagens em texto, em vez de depender apenas das cores.

Você praticou três maneiras de exibir partes de um todo. Antes de escolher uma, verifique se as categorias não se sobrepõem e se suas contagens somam o total indicado. Mantenha as contagens exatas disponíveis e use um gráfico de barras quando comparações precisas forem mais importantes que uma visualização de parte para o todo.

## 🚀 Desafio

Use Matplotlib para comparar as mesmas contagens de categorias em um gráfico de pizza e em um gráfico de barras. Mantenha os rótulos e as cores das categorias consistentes e explique qual gráfico facilita a comparação de pequenas diferenças.

## [Questionário pós-aula](https://ff-quizzes.netlify.app/en/ds/quiz/21)

## Revisão e estudo individual

Às vezes, não é óbvio quando usar um gráfico de pizza, de rosca ou waffle. Aqui estão alguns artigos sobre o assunto:

https://www.beautiful.ai/blog/battle-of-the-charts-pie-chart-vs-donut-chart

https://medium.com/@hypsypops/pie-chart-vs-donut-chart-showdown-in-the-ring-5d24fd86a9ce

https://www.mit.edu/~mbarker/formula1/f1help/11-ch-c6.htm

https://medium.datadriveninvestor.com/data-visualization-done-the-right-way-with-tableau-waffle-chart-fdf2a19be402

Pesquise para encontrar mais informações sobre essa decisão difícil.

## Tarefa

[Experimente no Excel](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->