# Visualizar distribuições

|![Esquema visual que resume distribuições e histogramas](../../../../../translated_images/pt-PT/10-Visualizing-Distributions.8097fd8abd7221a1.webp)|
|:---:|
| Visualizar distribuições - _Esquema visual de [@nitya](https://twitter.com/nitya)_ |

Na lição anterior, investigou valores suspeitos da envergadura e comparou categorias de aves por comprimento. Aqui, vai explorar a distribuição das medidas entre as espécies listadas. Um valor suspeito merece ser investigado; um valor atípico não é automaticamente um erro.

## [Questionário pré-aula](https://ff-quizzes.netlify.app/en/ds/quiz/18)

## Explorar o conjunto de dados das aves

Outra forma de explorar os dados é observar a sua distribuição, ou seja, a forma como estão organizados ao longo de um eixo. Por exemplo, talvez queira conhecer a distribuição geral, neste conjunto de dados, da envergadura máxima ou da massa corporal máxima das aves do Minnesota. 

Inicie o R neste diretório da lição com `ggplot2` já instalado (consulte o [guia de configuração e validação do R](../README.md)). Mantenha todas as aves nos histogramas de massa corporal: o filtro aplicado apenas à envergadura na lição 09 não se aplica à massa.

```r
library(ggplot2)

birds <- read.csv("../../../data/birds.csv",fileEncoding="UTF-8-BOM")

birds_filtered <- birds
head(birds_filtered)
```

|      | Name                         | ScientificName         | Category              | Order        | Family   | Genus       | ConservationStatus | MinLength | MaxLength | MinBodyMass | MaxBodyMass | MinWingspan | MaxWingspan |
| ---: | :--------------------------- | :--------------------- | :-------------------- | :----------- | :------- | :---------- | :----------------- | --------: | --------: | ----------: | ----------: | ----------: | ----------: |
|    0 | Black-bellied whistling-duck | Dendrocygna autumnalis | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        47 |        56 |         652 |        1020 |          76 |          94 |
|    1 | Fulvous whistling-duck       | Dendrocygna bicolor    | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        45 |        53 |         712 |        1050 |          85 |          93 |
|    2 | Snow goose                   | Anser caerulescens     | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        79 |        2050 |        4050 |         135 |         165 |
|    3 | Ross's goose                 | Anser rossii           | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |      57.3 |        64 |        1066 |        1567 |         113 |         116 |
|    4 | Greater white-fronted goose  | Anser albifrons        | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        81 |        1930 |        3310 |         130 |         165 |

Em geral, pode observar rapidamente a forma como os dados estão distribuídos através de um gráfico de dispersão, como fizemos na lição anterior:

```r
ggplot(data=birds_filtered, aes(x=Order, y=MaxLength,group=1)) +
  geom_point() +
  ggtitle("Max Length per order") + coord_flip()
```

![comprimento máximo por ordem](../../../../../translated_images/pt-PT/max-length-per-order.e5b283d952c78c12.webp)

Cada ponto representa o comprimento máximo, em centímetros, de uma espécie, agrupado por ordem biológica. Para ver quantas espécies se encontram em cada intervalo de uma medida, utilize um histograma.

## Trabalhar com histogramas

Um **histograma** divide os valores numéricos em intervalos chamados **classes**, e, em seguida, conta as observações em cada intervalo. Ao contrário de um gráfico de barras de categorias nomeadas, o seu eixo horizontal segue uma escala numérica. No ggplot2, `geom_histogram()` desenha estas barras. Aqui, cada linha corresponde a uma espécie, não a uma ave individual.

```r
ggplot(data = birds_filtered, aes(x = MaxBodyMass)) + 
  geom_histogram(bins=10)+labs(x="Maximum body mass (g)", y="Number of species")
```

![distribuição do conjunto de dados completo](../../../../../translated_images/pt-PT/distribution-over-the-entire-dataset.d22afd3fa96be854.webp)

A maioria das espécies listadas tem uma massa corporal máxima inferior a 2 000 g. Experimente 30 classes em vez de 10 para observar mais pormenores. A escolha das classes altera a visualização, não as observações subjacentes:

```r
ggplot(data = birds_filtered, aes(x = MaxBodyMass)) +
  geom_histogram(bins=30)+labs(x="Maximum body mass (g)", y="Number of species")
```

![distribuição com 30 classes](../../../../../translated_images/pt-PT/distribution-30bins.6a3921ea7a421bf7.webp)

A distribuição completa é **assimétrica à direita**: a maioria das observações concentra-se nos valores mais baixos, com uma cauda longa em direção às massas maiores. Para estudar espécies mais pequenas, selecione um subconjunto, mas descreva claramente o filtro, pois o novo gráfico já não representa todas as espécies.

Filtre os dados para incluir apenas as aves cuja massa corporal máxima seja superior a 1 e inferior a 60 gramas e apresente 40 `bins`:

```r
birds_filtered_1 <- subset(birds_filtered, MaxBodyMass > 1 & MaxBodyMass < 60)
ggplot(data = birds_filtered_1, aes(x = MaxBodyMass)) + 
  geom_histogram(bins=40)+labs(x="Maximum body mass (g)", y="Number of species")
```

![histograma filtrado](../../../../../translated_images/pt-PT/filtered-histogram.6bf5d2bfd8253322.webp)

✅ Para voltar às 443 espécies, utilize `data=birds` em vez de `data=birds_filtered_1`. Mantenha `aes(x=MaxBodyMass)` para selecionar a mesma medida.

Também pode experimentar alguns melhoramentos de cor e de identificação no histograma:

Um **histograma 2D** divide dois eixos numéricos em classes retangulares. A cor de cada retângulo indica quantas observações se encontram nesse par de intervalos. Compare a massa corporal máxima, em gramas, com o comprimento máximo, em centímetros:

```r
ggplot(data=birds_filtered_1, aes(x=MaxBodyMass, y=MaxLength) ) +
  geom_bin2d() +scale_fill_continuous(type = "viridis")
```

A escala de cores indica o número de espécies, não a intensidade de uma correlação. Observe onde as observações se concentram e, em seguida, verifique se uma relação aparente persiste com diferentes escolhas de classes.

![gráfico 2D](../../../../../translated_images/pt-PT/2d-plot.c504786f439bd7eb.webp)

Por predefinição, os histogramas funcionam bem com dados numéricos. E se precisar de observar distribuições com base em dados de texto? 

## Explorar distribuições no conjunto de dados com dados de texto 

Este conjunto de dados também inclui informações úteis sobre a categoria e o género das aves, bem como sobre a espécie, a família e o estado de conservação. Vamos explorar estas informações sobre conservação. Qual é a distribuição das aves de acordo com o seu estado de conservação?

> ✅ No conjunto de dados, são utilizadas várias siglas para descrever o estado de conservação. Estas siglas provêm das [Categorias da Lista Vermelha da IUCN](https://www.iucnredlist.org/), uma organização que cataloga o estado das espécies.
> 
> - CR: Em Perigo Crítico
> - EN: Em Perigo
> - EX: Extinta
> - LC: Pouco Preocupante
> - NT: Quase Ameaçada
> - VU: Vulnerável

Agrupe as envergaduras mínimas por estado de conservação, utilizando limites de classes comuns. Um histograma empilhado adiciona as contagens na vertical; uma sobreposição desenha barras transparentes umas sobre as outras sem somar as alturas. Mantenha os códigos de estado originais e associe os rótulos pelo nome, não pela sua ordem ocasional.

```r
status_labels <- c(EX="Extinct", CR="Critically Endangered", EN="Endangered",
                   NT="Near Threatened", VU="Vulnerable", LC="Least Concern")
status_colors <- c(EX="red", CR="orange", EN="gold", NT="green", VU="blue", LC="grey")
bin_edges <- seq(min(birds_filtered_1$MinWingspan), max(birds_filtered_1$MinWingspan), length.out=21)
ggplot(data=birds_filtered_1, aes(x = MinWingspan, fill = ConservationStatus)) +
  geom_histogram(position="stack", breaks=bin_edges) +
  scale_fill_manual(name="Conservation status", values=status_colors, labels=status_labels) +
  labs(x="Minimum wingspan (cm)", y="Number of species")
```

![envergadura e estado de conservação agrupados](../../../../../translated_images/pt-PT/wingspan-conservation-collation.4024e9aa6910866a.webp)

O subconjunto de 193 espécies contém LC=179, NT=10, VU=3 e EN=1. As contagens absolutas refletem sobretudo o grupo LC; não provam que a envergadura permita prever o estado de conservação. As imagens históricas mostram versões anteriores; utilize os rótulos e totais das classes comuns do código atual.

## Gráficos de densidade

Uma **estimativa de densidade por kernel (KDE)** representa uma estimativa suavizada de uma distribuição numérica. O eixo vertical indica a densidade de probabilidade, não uma contagem: a área sob uma curva normalizada é igual a 1. Isto não está relacionado com a densidade populacional de aves, que exigiria contagens de aves individuais por unidade de área.

Utilize `geom_density()` para estimar a distribuição da envergadura mínima:

```r
ggplot(data = birds_filtered_1, aes(x = MinWingspan)) + 
  geom_density()
```

![gráfico de densidade](../../../../../translated_images/pt-PT/density-plot.675ccf865b76c690.webp)

A curva resume as mesmas observações de envergadura mínima que o histograma, mas a sua altura não é diretamente comparável à de uma barra de contagem. A suavização pode ocultar estruturas ou prolongar-se para além dos limites válidos das medidas. Agora, estime a distribuição da massa corporal máxima a partir das respetivas observações:

```r
ggplot(data = birds_filtered_1, aes(x = MaxBodyMass)) + 
  geom_density()
```

![densidade da massa corporal](../../../../../translated_images/pt-PT/bodymass-smooth.d31ce526d82b0a1f.webp)

A **largura de banda** controla a suavização. Um valor mais pequeno `adjust` revela mais variação local; um valor maior suaviza mais. Nenhuma das opções é automaticamente mais precisa:

```r
ggplot(data = birds_filtered_1, aes(x = MaxBodyMass)) + 
  geom_density(adjust = 1/5)
```

![massa corporal menos suavizada](../../../../../translated_images/pt-PT/less-smooth-bodymass.10f4db8b683cc17d.webp)

✅ Leia sobre os parâmetros disponíveis para este tipo de gráfico e experimente!

Compare as distribuições da massa corporal por ordem biológica. A curva de cada grupo tem área igual a 1, pelo que compara as formas e não as dimensões dos grupos. Mantenha uma tabela de contagens junto ao gráfico para mostrar quantos dados sustentam cada curva:

```r
density_groups <- split(birds_filtered_1, birds_filtered_1$Order)
density_groups <- Filter(function(group) nrow(group) >= 5 &&
                           length(unique(group$MaxBodyMass)) > 1, density_groups)
density_birds <- do.call(rbind, density_groups)
ggplot(data=density_birds,aes(x = MaxBodyMass, fill = Order)) +
  geom_density(alpha=0.5)
```

Só os grupos com pelo menos cinco observações variáveis recebem uma curva de densidade. Esta salvaguarda didática evita ajustar uma curva suavizada a uma única observação; não é uma garantia estatística. Analise os grupos pequenos com pontos.
![massa corporal por ordem](../../../../../translated_images/pt-PT/bodymass-per-order.9d2b065dd931b928.webp)

## 🚀 Desafio

Procure exemplos de histogramas utilizados noutro domínio. Que medida é representada, o que conta cada classe e de que forma a largura da classe influencia a interpretação? Um gráfico mais complexo não é automaticamente mais útil.

## [Questionário pós-aula](https://ff-quizzes.netlify.app/en/ds/quiz/19)

## Revisão e estudo autónomo

Utilizou `ggplot2` para comparar distribuições numéricas. Para praticar mais, explore `geom_density_2d()`, que traça linhas de contorno da densidade estimada para duas variáveis numéricas. Leia [a documentação](https://ggplot2.tidyverse.org/reference/geom_density_2d.html) e compare os contornos com um gráfico de dispersão das mesmas observações.

## Trabalho

[Aplique as suas competências](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->