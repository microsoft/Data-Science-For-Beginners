# Visualizar proporções

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/pt-PT/11-Visualizing-Proportions.3e82f24af94d206e.webp)|
|:---:|
|Visualizar proporções - _Esquema ilustrado por [@nitya](https://twitter.com/nitya)_ |

Nesta lição, vai visualizar **proporções**: contagens de categorias divididas pelo número total de observações. O conjunto de dados de cogumelos Agaricus/Lepiota contém 8 124 amostras hipotéticas com 23 colunas. O número de linhas não corresponde à contagem de espécies distintas nem a uma estimativa da sua abundância na natureza.

Estas amostras destinam-se à aprendizagem da análise de dados, não a decidir se um cogumelo real é seguro para comer. Vai comparar três formas de apresentar partes de um todo:

- Gráficos circulares 🥧
- Gráficos em anel 🍩
- Gráficos waffle 🧇

> 💡 Utilize os exemplos de Matplotlib e PyWaffle desta lição para explorar o conjunto de dados de cogumelos. O repositório [Charticulator](https://github.com/microsoft/charticulator) está arquivado; os respetivos tutoriais históricos não são um percurso de aprendizagem obrigatório nem mantido.

## [Questionário pré-aula](https://ff-quizzes.netlify.app/en/ds/quiz/20)

## Conheça os seus cogumelos 🍄

Os cogumelos são muito interessantes. Vamos importar um conjunto de dados para os estudar:

```python
import pandas as pd
import matplotlib.pyplot as plt
mushrooms = pd.read_csv('../../data/mushrooms.csv')
mushrooms.head()
```

É apresentada uma tabela com dados interessantes para análise:


| class     | cap-shape | cap-surface | cap-color | bruises | odor    | gill-attachment | gill-spacing | gill-size | gill-color | stalk-shape | stalk-root | stalk-surface-above-ring | stalk-surface-below-ring | stalk-color-above-ring | stalk-color-below-ring | veil-type | veil-color | ring-number | ring-type | spore-print-color | population | habitat |
| --------- | --------- | ----------- | --------- | ------- | ------- | --------------- | ------------ | --------- | ---------- | ----------- | ---------- | ------------------------ | ------------------------ | ---------------------- | ---------------------- | --------- | ---------- | ----------- | --------- | ----------------- | ---------- | ------- |
| Poisonous | Convex    | Smooth      | Brown     | Bruises | Pungent | Free            | Close        | Narrow    | Black      | Enlarging   | Equal      | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Black             | Scattered  | Urban   |
| Edible    | Convex    | Smooth      | Yellow    | Bruises | Almond  | Free            | Close        | Broad     | Black      | Enlarging   | Club       | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Brown             | Numerous   | Grasses |
| Edible    | Bell      | Smooth      | White     | Bruises | Anise   | Free            | Close        | Broad     | Brown      | Enlarging   | Club       | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Brown             | Numerous   | Meadows |
| Poisonous | Convex    | Scaly       | White     | Bruises | Pungent | Free            | Close        | Narrow    | Brown      | Enlarging   | Equal      | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Black             | Scattered  | Urban   |

As colunas descrevem categorias com texto. Para representar proporções num gráfico, conte as linhas de cada categoria; não é necessário atribuir números arbitrários aos nomes das categorias. No perfil didático do pandas 2.3 utilizado no curso, estas colunas de texto usam o `object` dtype (tipo de dados):

```python
print(mushrooms.select_dtypes(["object"]).columns)
```

O resultado é:

```output
Index(['class', 'cap-shape', 'cap-surface', 'cap-color', 'bruises', 'odor',
       'gill-attachment', 'gill-spacing', 'gill-size', 'gill-color',
       'stalk-shape', 'stalk-root', 'stalk-surface-above-ring',
       'stalk-surface-below-ring', 'stalk-color-above-ring',
       'stalk-color-below-ring', 'veil-type', 'veil-color', 'ring-number',
       'ring-type', 'spore-print-color', 'population', 'habitat'],
      dtype='object')
```

As versões mais recentes do pandas podem inferir um dtype específico para strings, pelo que a lista acima pode ser diferente. A conversão opcional seguinte altera as colunas de texto detetadas para o dtype `category` ; as etapas de contagem funcionam tanto com colunas de texto como com colunas categóricas.

```python
cols = mushrooms.select_dtypes(["object"]).columns
mushrooms[cols] = mushrooms[cols].astype('category')
```

```python
edibleclass=mushrooms.groupby('class', observed=True).count()
edibleclass
```

`edibleclass` é um novo resumo agrupado pela classe comestível/ou venenosa; as linhas originais de `mushrooms` continuam disponíveis. `count()` conta as entradas não omissas em cada coluna. Neste caso, essas contagens coincidem, porque as colunas utilizadas nestes gráficos não têm valores em falta.


| Classe | Número de amostras | Percentagem das 8 124 amostras |
| --- | ---: | ---: |
| Comestível | 4,208 | 51.8% |
| Venenoso | 3,916 | 48.2% |

Esta tabela compacta resume as contagens utilizadas abaixo. A coluna de origem `population` contém rótulos de categorias como «Scattered»; `edibleclass['population']` contém a **contagem de entradas não omissas**, e não uma população de cogumelos medida.

Se seguir a ordem apresentada nesta tabela para criar os rótulos das categorias, pode criar um gráfico circular:

## Gráficos circulares!

Um **gráfico circular** divide um círculo em setores proporcionais às contagens. Utilize categorias mutuamente exclusivas que, em conjunto, correspondam ao todo indicado. Mantenha uma tabela de contagens junto ao gráfico, para que os leitores não tenham de estimar os valores pelos ângulos dos setores.

```python
labels=edibleclass.index
plt.pie(edibleclass['population'],labels=labels,autopct='%.1f %%')
plt.title('Edible?')
plt.show()
```

Eis um gráfico circular que mostra as proporções destes dados de acordo com estas duas classes de cogumelos. É muito importante respeitar a ordem dos rótulos, sobretudo neste caso. Por isso, confirme a ordem pela qual o conjunto de rótulos é criado!

![gráfico circular](../../../../translated_images/pt-PT/pie1-wb.e201f2fcc3354131.webp)

## Gráficos em anel!

Uma forma visualmente mais interessante de apresentar um gráfico circular é através de um gráfico em anel, que é um gráfico circular com um buraco no centro. Vejamos os nossos dados com este método.

Observe os vários habitats onde os cogumelos crescem:

```python
habitat=mushrooms.groupby('habitat', observed=True).count()
habitat
```

Aqui, está a agrupar os dados por habitat. Há 7 habitats indicados; utilize-os como rótulos do gráfico em anel:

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

![gráfico em anel](../../../../translated_images/pt-PT/donut-wb.be3c12a22712302b.webp)

Este código sobrepõe um círculo branco ao centro do gráfico circular. Altere `0.40` para ajustar o raio do buraco, não as proporções subjacentes. Para sete categorias, um gráfico de barras horizontal com rótulos é muitas vezes mais fácil de comparar do que setores.

Os gráficos em anel podem ser ajustados de várias formas para alterar os rótulos. Em particular, os rótulos podem ser realçados para facilitar a leitura. Saiba mais na [documentação](https://matplotlib.org/stable/gallery/pie_and_polar_charts/pie_and_donut_labels.html?highlight=donut).

Agora que já sabe agrupar os dados e apresentá-los num gráfico circular ou em anel, pode explorar outros tipos de gráficos. Experimente um gráfico waffle, que é apenas outra forma de explorar quantidades.

## Gráficos waffle!

Um gráfico «waffle» apresenta proporções numa grelha de quadrados. Utilize [PyWaffle](https://pywaffle.readthedocs.io/) do [ambiente partilhado do curso](../../INSTALLATION.md); prepare-o antes de abrir o bloco de notas, em vez de instalar pacotes nas células de análise.

Selecione um segmento dos dados para agrupar:

```python
capcolor=mushrooms.groupby('cap-color', observed=True).count()
capcolor
```

Crie um gráfico waffle criando rótulos e, em seguida, agrupando os dados:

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

Cada um dos 1 000 ladrilhos representa aproximadamente 0,1% das observações. Arredondar para baixo as quotas exatas e atribuir os ladrilhos restantes às maiores partes fracionárias garante que o total seja exatamente 1 000; cada categoria difere da sua proporção exata em menos de um ladrilho. Os rótulos e as cores seguem o mesmo índice de categoria, pelo que não podem ficar desalinhados sem se dar por isso. Estas amostras hipotéticas destinam-se à análise e nunca devem ser usadas como orientação sobre a comestibilidade dos cogumelos.

![gráfico waffle](../../../../translated_images/pt-PT/waffle.5455dbae4ccf17d5.webp)

✅ O PyWaffle também suporta ícones dos recursos Font Awesome incluídos no pacote; os ícones disponíveis dependem da versão instalada. Se experimentar ícones, mantenha o respetivo tamanho consistente e indique as contagens ou percentagens em texto, em vez de depender apenas da cor.

Praticou três formas de apresentar partes de um todo. Antes de escolher uma, confirme que as categorias não se sobrepõem e que as respetivas contagens totalizam o valor indicado. Mantenha as contagens exatas disponíveis e utilize um gráfico de barras quando as comparações precisas forem mais importantes do que a representação de partes de um todo.

## 🚀 Desafio

Utilize Matplotlib para comparar as mesmas contagens de categorias num gráfico circular e num gráfico de barras. Mantenha consistentes os rótulos e as cores das categorias e explique qual dos gráficos facilita a comparação de pequenas diferenças.

## [Questionário pós-aula](https://ff-quizzes.netlify.app/en/ds/quiz/21)

## Revisão e estudo autónomo

Por vezes, não é óbvio quando se deve utilizar um gráfico circular, em anel ou waffle. Eis alguns artigos sobre este tema:

https://www.beautiful.ai/blog/battle-of-the-charts-pie-chart-vs-donut-chart

https://medium.com/@hypsypops/pie-chart-vs-donut-chart-showdown-in-the-ring-5d24fd86a9ce

https://www.mit.edu/~mbarker/formula1/f1help/11-ch-c6.htm

https://medium.datadriveninvestor.com/data-visualization-done-the-right-way-with-tableau-waffle-chart-fdf2a19be402

Pesquise para encontrar mais informações sobre esta difícil decisão.

## Trabalho

[Experimente no Excel](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->