# Visualizar proporções

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../../translated_images/pt-PT/11-Visualizing-Proportions.3e82f24af94d206e.webp)|
|:---:|
|Visualizar proporções - _Esquema visual por [@nitya](https://twitter.com/nitya)_ |

Nesta lição, irá visualizar **proporções**: contagens de categorias divididas pelo número total de observações. O conjunto de dados de cogumelos Agaricus/Lepiota contém 8 124 amostras hipotéticas com 23 colunas. O número de linhas não corresponde à contagem de espécies distintas nem a uma estimativa da sua abundância na natureza.

Estas amostras destinam-se à aprendizagem da análise de dados, não a decidir se um cogumelo real é seguro para comer. Irá comparar três formas de representar partes de um todo:

- Gráficos circulares 🥧
- Gráficos em anel 🍩
- Gráficos waffle 🧇

> 💡 Use os exemplos de ggplot2 desta lição para explorar o conjunto de dados de cogumelos. O repositório [Charticulator](https://github.com/microsoft/charticulator) da Microsoft foi arquivado; os respetivos tutoriais históricos não são um percurso de aprendizagem obrigatório nem mantido.

## [Questionário pré-aula](https://ff-quizzes.netlify.app/en/ds/quiz/20)

## Conheça os seus cogumelos 🍄

Inicie o R neste diretório da lição com `ggplot2` e `dplyr` já instalado; consulte o [Guia de configuração e validação do R](../README.md). Estas amostras hipotéticas de cogumelos ensinam análise, não identificação segura nem comestibilidade. Vamos importá-las:

```r
mushrooms = read.csv('../../../data/mushrooms.csv')
head(mushrooms)
```

É apresentada uma tabela com dados interessantes para analisar:


| class     | cap-shape | cap-surface | cap-color | bruises | odor    | gill-attachment | gill-spacing | gill-size | gill-color | stalk-shape | stalk-root | stalk-surface-above-ring | stalk-surface-below-ring | stalk-color-above-ring | stalk-color-below-ring | veil-type | veil-color | ring-number | ring-type | spore-print-color | population | habitat |
| --------- | --------- | ----------- | --------- | ------- | ------- | --------------- | ------------ | --------- | ---------- | ----------- | ---------- | ------------------------ | ------------------------ | ---------------------- | ---------------------- | --------- | ---------- | ----------- | --------- | ----------------- | ---------- | ------- |
| Poisonous | Convex    | Smooth      | Brown     | Bruises | Pungent | Free            | Close        | Narrow    | Black      | Enlarging   | Equal      | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Black             | Scattered  | Urban   |
| Edible    | Convex    | Smooth      | Yellow    | Bruises | Almond  | Free            | Close        | Broad     | Black      | Enlarging   | Club       | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Brown             | Numerous   | Grasses |
| Edible    | Bell      | Smooth      | White     | Bruises | Anise   | Free            | Close        | Broad     | Brown      | Enlarging   | Club       | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Brown             | Numerous   | Meadows |
| Poisonous | Convex | Scaly | White | Bruises | Pungent | Free | Close | Narrow | Brown | Enlarging | Equal | Smooth | Smooth | White | White | Partial | White | One | Pendant | Black | Scattered | Urban |
| Edible | Convex | Smooth | Green | No Bruises | None | Free | Crowded | Broad | Black | Tapering | Equal | Smooth | Smooth | White | White | Partial | White | One | Evanescent | Brown | Abundant | Grasses |
| Edible | Convex | Scaly | Yellow | Bruises | Almond | Free | Close | Broad | Brown | Enlarging | Club | Smooth | Smooth | White | White | Partial | White | One | Pendant | Black | Numerous | Grasses |
      
As colunas descrevem categorias através de texto. Para representar proporções num gráfico, conte as linhas de cada categoria; não precisa de atribuir números arbitrários aos nomes das categorias. `names()` lista os nomes das colunas, não os respetivos tipos de dados. Por predefinição, `read.csv()` substitui os hífenes nos nomes das colunas por pontos, razão pela qual o código usa `cap.color` em vez de `cap-color`:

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

Agrupe as linhas pela coluna `class` e, em seguida, use `n()` para contar as amostras de cada grupo:

```r
library(dplyr)
grouped=mushrooms %>%
  group_by(class) %>%
  summarise(count=n())
```


Imprima o novo resumo `grouped`; as linhas originais em `mushrooms` continuam disponíveis:

```r
print(grouped)
```


| class | count |
| --------- | --------- |
| Edible | 4208 |
| Poisonous| 3916 |



Se seguir a ordem apresentada nesta tabela para criar as etiquetas das categorias, pode construir um gráfico circular. 

## Gráfico circular!

Um **gráfico circular** divide um círculo em fatias proporcionais às contagens. As duas classes formam um todo de 8 124 amostras: 51,8% comestíveis e 48,2% venenosas. Mantenha a tabela junto ao gráfico para que os leitores não tenham de estimar os valores com base nos ângulos das fatias.

```r
pie(grouped$count,grouped$class, main="Edible?")
```

Voilà, um gráfico circular que mostra as proporções destes dados segundo estas duas classes de cogumelos. É muito importante respeitar a ordem das etiquetas, sobretudo neste caso; por isso, confirme a ordem pela qual a matriz de etiquetas é construída!

![gráfico circular](../../../../../translated_images/pt-PT/pie1-wb.685df063673751f4.webp)

## Gráficos em anel!

Um gráfico circular um pouco mais interessante do ponto de vista visual é o gráfico em anel, que é um gráfico circular com um buraco no meio. Vamos observar os nossos dados com este método.

Observe os vários habitats onde os cogumelos crescem:

```r
library(dplyr)
habitat=mushrooms %>%
  group_by(habitat) %>%
  summarise(count=n())
print(habitat)
```

O resultado é:

| habitat| count |
| --------- | --------- |
| Grasses    | 2148 |
| Leaves| 832 |
| Meadows    | 292 |
| Paths| 1144 |
| Urban    | 368 |
| Waste| 192 |
| Wood| 3148 |


Aqui, está a agrupar os dados por habitat. Existem 7 habitats listados, por isso use-os como etiquetas do gráfico em anel:

```r
library(ggplot2)
ggplot(habitat, aes(x=2, y=count, fill=habitat)) +
  geom_col(width=1, color="white") +
  coord_polar(theta="y") + xlim(0.5, 2.5) +
  theme_void() + labs(title="Mushroom habitats", fill="Habitat")
```

![gráfico em anel](../../../../../translated_images/pt-PT/donut-wb.34e6fb275da9d834.webp)

Este código usa apenas ggplot2: uma coluna empilhada transforma-se num anel em coordenadas polares. As etiquetas provêm da mesma coluna de habitat que as contagens.

Para sete categorias, um gráfico de barras horizontal com etiquetas é muitas vezes mais fácil de comparar do que fatias. Mantenha a tabela de contagens por habitat junto de qualquer um dos gráficos, para que os valores continuem disponíveis sem depender da cor.

Agora que já sabe agrupar os dados e apresentá-los num gráfico circular ou em anel, pode explorar outros tipos de gráfico. Experimente um gráfico waffle, que é apenas uma forma diferente de explorar quantidades.

## Gráficos waffle!

Um gráfico waffle apresenta proporções numa grelha de quadrados. Podemos criá-lo com o ggplot2 já carregado, sem instalar outro pacote durante a análise.

Selecione um segmento dos dados para agrupar:

```r
library(dplyr)
cap_color=mushrooms %>%
  group_by(cap.color) %>%
  summarise(count=n())
print(cap_color)
```

Crie um gráfico waffle criando etiquetas e, em seguida, agrupando os dados:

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

O método dos maiores restos começa com quadrados inteiros e, em seguida, atribui os quadrados restantes às maiores frações. Os 1 000 quadrados totalizam 100%; a diferença entre cada categoria e a sua proporção exata é inferior a um quadrado. Os nomes das cores correspondem às categorias, não a uma ordem presumida.

![gráfico waffle](../../../../../translated_images/pt-PT/waffle.aaa75c5337735a6e.webp)

Praticou três formas de representar partes de um todo. Antes de escolher uma, confirme que as categorias não se sobrepõem e que as respetivas contagens somam o total indicado. Mantenha as contagens exatas disponíveis e use um gráfico de barras quando as comparações precisas forem mais importantes do que a representação de partes de um todo.

## 🚀 Desafio

Use ggplot2 para comparar as contagens das mesmas categorias num gráfico circular e num gráfico de barras. Mantenha as etiquetas e as cores das categorias consistentes e explique qual dos gráficos facilita a comparação de pequenas diferenças.

## [Questionário pós-aula](https://ff-quizzes.netlify.app/en/ds/quiz/21)

## Revisão e estudo autónomo

Por vezes, não é evidente quando se deve usar um gráfico circular, em anel ou waffle. Seguem-se alguns artigos sobre o tema:

https://www.beautiful.ai/blog/battle-of-the-charts-pie-chart-vs-donut-chart

https://medium.com/@hypsypops/pie-chart-vs-donut-chart-showdown-in-the-ring-5d24fd86a9ce

https://www.mit.edu/~mbarker/formula1/f1help/11-ch-c6.htm

https://medium.datadriveninvestor.com/data-visualization-done-the-right-way-with-tableau-waffle-chart-fdf2a19be402

Pesquise mais informações sobre esta decisão difícil.

## Trabalho de casa

[Experimente no Excel](../../11-visualization-proportions/assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->