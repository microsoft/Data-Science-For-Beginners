# Visualizando proporções

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../../translated_images/pt-BR/11-Visualizing-Proportions.3e82f24af94d206e.webp)|
|:---:|
|Visualizando proporções - _Esquema de [@nitya](https://twitter.com/nitya)_ |

Nesta lição, você visualizará **proporções**: contagens de categorias divididas pelo número total de observações. O conjunto de dados de cogumelos Agaricus/Lepiota contém 8.124 amostras hipotéticas com 23 colunas. O número de linhas não corresponde à contagem de espécies distintas nem é uma estimativa de sua abundância na natureza.

Estas amostras são para aprender análise de dados, não para decidir se um cogumelo real é seguro para consumo. Você vai comparar três maneiras de exibir partes de um todo:

- Gráficos de pizza 🥧
- Gráficos de rosca 🍩
- Gráficos waffle 🧇

> 💡 Use os exemplos com ggplot2 desta lição para explorar o conjunto de dados de cogumelos. O repositório Charticulator da Microsoft [repositório do Charticulator](https://github.com/microsoft/charticulator) está arquivado; seus tutoriais antigos não são um percurso de aprendizagem obrigatório nem mantido.

## [Questionário pré-aula](https://ff-quizzes.netlify.app/en/ds/quiz/20)

## Conheça seus cogumelos 🍄

Inicie o R no diretório desta lição com `ggplot2` e `dplyr` já instalados; consulte o [guia de configuração e validação do R](../README.md). Estas amostras hipotéticas de cogumelos ensinam análise, não identificação segura nem comestibilidade. Vamos importá-las:

```r
mushrooms = read.csv('../../../data/mushrooms.csv')
head(mushrooms)
```

Uma tabela é exibida com ótimos dados para análise:


| class     | cap-shape | cap-surface | cap-color | bruises | odor    | gill-attachment | gill-spacing | gill-size | gill-color | stalk-shape | stalk-root | stalk-surface-above-ring | stalk-surface-below-ring | stalk-color-above-ring | stalk-color-below-ring | veil-type | veil-color | ring-number | ring-type | spore-print-color | population | habitat |
| --------- | --------- | ----------- | --------- | ------- | ------- | --------------- | ------------ | --------- | ---------- | ----------- | ---------- | ------------------------ | ------------------------ | ---------------------- | ---------------------- | --------- | ---------- | ----------- | --------- | ----------------- | ---------- | ------- |
| Poisonous | Convex    | Smooth      | Brown     | Bruises | Pungent | Free            | Close        | Narrow    | Black      | Enlarging   | Equal      | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Black             | Scattered  | Urban   |
| Edible    | Convex    | Smooth      | Yellow    | Bruises | Almond  | Free            | Close        | Broad     | Black      | Enlarging   | Club       | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Brown             | Numerous   | Grasses |
| Edible    | Bell      | Smooth      | White     | Bruises | Anise   | Free            | Close        | Broad     | Brown      | Enlarging   | Club       | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Brown             | Numerous   | Meadows |
| Poisonous | Convex | Scaly | White | Bruises | Pungent | Free | Close | Narrow | Brown | Enlarging | Equal | Smooth | Smooth | White | White | Partial | White | One | Pendant | Black | Scattered | Urban |
| Edible | Convex | Smooth | Green | No Bruises | None | Free | Crowded | Broad | Black | Tapering | Equal | Smooth | Smooth | White | White | Partial | White | One | Evanescent | Brown | Abundant | Grasses |
| Edible | Convex | Scaly | Yellow | Bruises | Almond | Free | Close | Broad | Brown | Enlarging | Club | Smooth | Smooth | White | White | Partial | White | One | Pendant | Black | Numerous | Grasses |
      
As colunas descrevem categorias usando texto. Para representar proporções em um gráfico, conte as linhas de cada categoria; não é necessário atribuir números arbitrários aos nomes das categorias. `names()` lista os nomes das colunas, não seus tipos de dados. Por padrão, `read.csv()` substitui hífens nos nomes das colunas por pontos, por isso o código usa `cap.color` em vez de `cap-color`:

```r
names(mushrooms)
```

O resultado é:

```output
[1] "class"                    "cap.shape"               
 [3] "cap.surface"              "cap.color"               
 [5] "bruises"                  "odor"                    
 [7] "gill.attachment"          "gill.spacing"            
 [9] "gill.size"                "gill.color"              
[11] "stalk.shape"              "stalk.root"              
[13] "stalk.surface.above.ring" "stalk.surface.below.ring"
[15] "stalk.color.above.ring"   "stalk.color.below.ring"  
[17] "veil.type"                "veil.color"              
[19] "ring.number"              "ring.type"               
[21] "spore.print.color"        "population"              
[23] "habitat"            
```

Agrupe as linhas pela coluna `class` e use `n()` para contar as amostras em cada grupo:

```r
library(dplyr)
grouped=mushrooms %>%
  group_by(class) %>%
  summarise(count=n())
```


Exiba o novo resumo `grouped`; as linhas originais em `mushrooms` continuam disponíveis:

```r
print(grouped)
```


| classe | contagem |
| --------- | --------- |
| Edible | 4208 |
| Poisonous| 3916 |



Se você seguir a ordem apresentada nesta tabela para criar os rótulos das categorias de classe, poderá criar um gráfico de pizza. 

## Pizza!

Um **gráfico de pizza** divide um círculo em fatias proporcionais às contagens. As duas classes formam um todo de 8.124 amostras: 51,8% comestíveis e 48,2% venenosos. Mantenha a tabela ao lado do gráfico para que os leitores não precisem estimar os valores pelos ângulos das fatias.

```r
pie(grouped$count,grouped$class, main="Edible?")
```

Voilà, um gráfico de pizza que mostra as proporções desses dados de acordo com as duas classes de cogumelos. É muito importante que a ordem dos rótulos esteja correta, especialmente neste caso; portanto, confira a ordem em que a matriz de rótulos é criada!

![gráfico de pizza](../../../../../translated_images/pt-BR/pie1-wb.685df063673751f4.webp)

## Gráficos de rosca!

Uma versão um pouco mais interessante visualmente do gráfico de pizza é o gráfico de rosca, que tem um buraco no meio. Vamos observar nossos dados usando esse método.

Confira os diversos habitats onde os cogumelos crescem:

```r
library(dplyr)
habitat=mushrooms %>%
  group_by(habitat) %>%
  summarise(count=n())
print(habitat)
```

O resultado é:

| habitat| contagem |
| --------- | --------- |
| Grasses    | 2148 |
| Leaves| 832 |
| Meadows    | 292 |
| Paths| 1144 |
| Urban    | 368 |
| Waste| 192 |
| Wood| 3148 |


Aqui, você está agrupando os dados por habitat. Há 7 habitats listados, então use-os como rótulos no gráfico de rosca:

```r
library(ggplot2)
ggplot(habitat, aes(x=2, y=count, fill=habitat)) +
  geom_col(width=1, color="white") +
  coord_polar(theta="y") + xlim(0.5, 2.5) +
  theme_void() + labs(title="Mushroom habitats", fill="Habitat")
```

![gráfico de rosca](../../../../../translated_images/pt-BR/donut-wb.34e6fb275da9d834.webp)

Este código usa apenas ggplot2: uma coluna empilhada se transforma em um anel em coordenadas polares. Os rótulos vêm da mesma coluna de habitat que as contagens.

Para sete categorias, um gráfico de barras horizontal com rótulos costuma ser mais fácil de comparar do que fatias. Mantenha a tabela de contagens por habitat junto de qualquer um dos gráficos para que os valores continuem disponíveis sem depender das cores.

Agora que você sabe agrupar os dados e exibi-los em um gráfico de pizza ou de rosca, pode explorar outros tipos de gráfico. Experimente um gráfico waffle, que é apenas outra maneira de explorar quantidades.

## Gráficos waffle!

Um gráfico waffle mostra proporções como uma grade de quadrados. Podemos criá-lo com o ggplot2 já carregado, sem instalar outro pacote durante a análise.

Selecione um segmento dos seus dados para agrupar:

```r
library(dplyr)
cap_color=mushrooms %>%
  group_by(cap.color) %>%
  summarise(count=n())
print(cap_color)
```

Crie um gráfico waffle criando rótulos e, em seguida, agrupando seus dados:

```r
quotas <- cap_color$count / sum(cap_color$count) * 1000
tile_counts <- floor(quotas)
remaining <- 1000 - sum(tile_counts)
if (remaining > 0) {
  largest <- order(quotas - tile_counts, decreasing=TRUE)[seq_len(remaining)]
  tile_counts[largest] <- tile_counts[largest] + 1
}
tiles <- data.frame(
  x=rep(seq_len(50), 20), y=rep(seq_len(20), each=50),
  color=rep(cap_color$cap.color, tile_counts))
palette <- c(Brown="brown", Buff="tan", Cinnamon="maroon", Green="green",
             Pink="pink", Purple="purple", Red="red", White="whitesmoke", Yellow="yellow")
ggplot(tiles, aes(x, y, fill=color)) +
  geom_tile(color="white") + coord_equal() + theme_void() +
  scale_fill_manual(values=palette) +
  labs(title="Mushroom cap colors — each tile is approximately 0.1%", fill="Cap color")
```

O método dos maiores restos começa com blocos inteiros e depois distribui os blocos restantes às maiores frações. Os 1.000 blocos totalizam 100%; cada categoria difere de sua proporção exata em menos de um bloco. Os nomes das cores são associados às categorias, não a uma ordem de classificação presumida.

![gráfico waffle](../../../../../translated_images/pt-BR/waffle.aaa75c5337735a6e.webp)

Você praticou três maneiras de exibir partes de um todo. Antes de escolher uma, verifique se as categorias não se sobrepõem e se suas contagens somam o total indicado. Mantenha as contagens exatas disponíveis e use um gráfico de barras quando comparações precisas forem mais importantes do que a visualização de partes de um todo.

## 🚀 Desafio

Use ggplot2 para comparar as contagens das mesmas categorias em um gráfico de pizza e em um gráfico de barras. Mantenha os rótulos e as cores das categorias consistentes e explique qual gráfico facilita a comparação de pequenas diferenças.

## [Questionário pós-aula](https://ff-quizzes.netlify.app/en/ds/quiz/21)

## Revisão e estudo individual

Às vezes, não é óbvio quando usar um gráfico de pizza, de rosca ou waffle. Aqui estão alguns artigos sobre o tema:

https://www.beautiful.ai/blog/battle-of-the-charts-pie-chart-vs-donut-chart

https://medium.com/@hypsypops/pie-chart-vs-donut-chart-showdown-in-the-ring-5d24fd86a9ce

https://www.mit.edu/~mbarker/formula1/f1help/11-ch-c6.htm

https://medium.datadriveninvestor.com/data-visualization-done-the-right-way-with-tableau-waffle-chart-fdf2a19be402

Pesquise para encontrar mais informações sobre essa decisão difícil.

## Tarefa

[Experimente no Excel](../../11-visualization-proportions/assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->