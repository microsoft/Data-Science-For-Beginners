# Visualizando distribuições

|![Esquema que resume distribuições e histogramas](../../../../../translated_images/pt-BR/10-Visualizing-Distributions.8097fd8abd7221a1.webp)|
|:---:|
| Visualizando distribuições - _Esquema de [@nitya](https://twitter.com/nitya)_ |

Na lição anterior, você investigou valores suspeitos de envergadura e comparou categorias de aves por comprimento. Aqui, você vai explorar como as medidas se distribuem entre as espécies listadas. Um valor suspeito merece ser investigado; um valor discrepante não é automaticamente um erro.

## [Questionário pré-aula](https://ff-quizzes.netlify.app/en/ds/quiz/18)

## Explore o conjunto de dados de aves

Outra forma de explorar os dados é observar sua distribuição, ou seja, como eles se organizam ao longo de um eixo. Por exemplo, talvez você queira conhecer a distribuição geral, neste conjunto de dados, da envergadura máxima ou da massa corporal máxima das aves de Minnesota. 

Inicie o R neste diretório da lição com `ggplot2` já instalado (consulte o [guia de configuração e validação do R](../README.md)). Mantenha todas as aves nos histogramas de massa corporal: o filtro que considera apenas a envergadura da lição 09 não se aplica à massa.

```r
library(ggplot2)

birds <- read.csv("../../../data/birds.csv",fileEncoding="UTF-8-BOM")

birds_filtered <- birds
head(birds_filtered)
```

|      | Nome                         | Nome científico         | Categoria              | Ordem        | Família   | Gênero       | Status de conservação | Comprimento mínimo | Comprimento máximo | Massa corporal mínima | Massa corporal máxima | Envergadura mínima | Envergadura máxima |
| ---: | :--------------------------- | :--------------------- | :-------------------- | :----------- | :------- | :---------- | :----------------- | --------: | --------: | ----------: | ----------: | ----------: | ----------: |
|    0 | Marreca-de-barriga-preta | Dendrocygna autumnalis | Patos/Gansos/Aves aquáticas | Anseriformes | Anatidae | Dendrocygna | LC                 |        47 |        56 |         652 |        1020 |          76 |          94 |
|    1 | Marreca-caneleira       | Dendrocygna bicolor    | Patos/Gansos/Aves aquáticas | Anseriformes | Anatidae | Dendrocygna | LC                 |        45 |        53 |         712 |        1050 |          85 |          93 |
|    2 | Ganso-das-neves                   | Anser caerulescens     | Patos/Gansos/Aves aquáticas | Anseriformes | Anatidae | Anser       | LC                 |        64 |        79 |        2050 |        4050 |         135 |         165 |
|    3 | Ganso-de-ross                 | Anser rossii           | Patos/Gansos/Aves aquáticas | Anseriformes | Anatidae | Anser       | LC                 |      57.3 |        64 |        1066 |        1567 |         113 |         116 |
|    4 | Ganso-de-testa-branca  | Anser albifrons        | Patos/Gansos/Aves aquáticas | Anseriformes | Anatidae | Anser       | LC                 |        64 |        81 |        1930 |        3310 |         130 |         165 |

Em geral, você pode observar rapidamente como os dados se distribuem usando um gráfico de dispersão, como fizemos na lição anterior:

```r
ggplot(data=birds_filtered, aes(x=Order, y=MaxLength,group=1)) +
  geom_point() +
  ggtitle("Max Length per order") + coord_flip()
```

![comprimento máximo por ordem](../../../../../translated_images/pt-BR/max-length-per-order.e5b283d952c78c12.webp)

Cada ponto representa o comprimento máximo, em centímetros, de uma espécie, agrupada por ordem biológica. Para ver quantas espécies se enquadram em cada intervalo de uma medida, use um histograma.

## Trabalhando com histogramas

Um **histograma** divide valores numéricos em intervalos chamados de **classes**, e então conta as observações em cada intervalo. Diferentemente de um gráfico de barras de categorias nomeadas, seu eixo horizontal segue uma escala numérica. No ggplot2, `geom_histogram()` desenha essas barras. Aqui, cada linha conta uma espécie, não uma ave individual.

```r
ggplot(data = birds_filtered, aes(x = MaxBodyMass)) + 
  geom_histogram(bins=10)+labs(x="Maximum body mass (g)", y="Number of species")
```

![distribuição do conjunto de dados inteiro](../../../../../translated_images/pt-BR/distribution-over-the-entire-dataset.d22afd3fa96be854.webp)

A maioria das espécies listadas tem massa corporal máxima abaixo de 2.000 g. Experimente usar 30 classes em vez de 10 para ver mais detalhes. A escolha das classes altera a exibição, não as observações subjacentes:

```r
ggplot(data = birds_filtered, aes(x = MaxBodyMass)) +
  geom_histogram(bins=30)+labs(x="Maximum body mass (g)", y="Number of species")
```

![distribuição com 30 classes](../../../../../translated_images/pt-BR/distribution-30bins.6a3921ea7a421bf7.webp)

A distribuição completa é **assimétrica à direita**: a maioria das observações está próxima da extremidade inferior, com uma longa cauda em direção a massas maiores. Para estudar espécies menores, selecione um subconjunto — mas descreva claramente o filtro, pois o novo gráfico já não representa todas as espécies.

Filtre os dados para obter apenas as aves cuja massa corporal máxima seja maior que 1 e menor que 60 gramas e mostre 40 `bins`:

```r
birds_filtered_1 <- subset(birds_filtered, MaxBodyMass > 1 & MaxBodyMass < 60)
ggplot(data = birds_filtered_1, aes(x = MaxBodyMass)) + 
  geom_histogram(bins=40)+labs(x="Maximum body mass (g)", y="Number of species")
```

![histograma filtrado](../../../../../translated_images/pt-BR/filtered-histogram.6bf5d2bfd8253322.webp)

✅ Para voltar a todas as 443 espécies, use `data=birds` em vez de `data=birds_filtered_1`. Use `aes(x=MaxBodyMass)` para selecionar a mesma medida.

O histograma também permite experimentar alguns aprimoramentos interessantes de cores e rótulos:

Um **histograma 2D** divide dois eixos numéricos em classes retangulares. A cor de cada retângulo mostra quantas observações se enquadram naquele par de intervalos. Compare a massa corporal máxima, em gramas, com o comprimento máximo, em centímetros:

```r
ggplot(data=birds_filtered_1, aes(x=MaxBodyMass, y=MaxLength) ) +
  geom_bin2d() +scale_fill_continuous(type = "viridis")
```

A escala de cores mostra a contagem de espécies, não a intensidade de uma correlação. Observe onde as observações se agrupam e, em seguida, verifique se uma relação aparente persiste com diferentes escolhas de classes.

![gráfico 2D](../../../../../translated_images/pt-BR/2d-plot.c504786f439bd7eb.webp)

Por padrão, os histogramas funcionam bem com dados numéricos. E se você quiser ver distribuições de acordo com dados textuais? 

## Explore o conjunto de dados para ver distribuições usando dados textuais 

Este conjunto de dados também traz boas informações sobre a categoria e o gênero, a espécie e a família das aves, além de seu status de conservação. Vamos explorar essas informações de conservação. Como as aves se distribuem de acordo com seu status de conservação?

> ✅ No conjunto de dados, várias siglas são usadas para descrever o status de conservação. Essas siglas vêm das [Categorias da Lista Vermelha da IUCN](https://www.iucnredlist.org/), uma organização que cataloga o status das espécies.
> 
> - CR: Criticamente ameaçada
> - EN: Ameaçada
> - EX: Extinta
> - LC: Pouco preocupante
> - NT: Quase ameaçada
> - VU: Vulnerável

Agrupe as envergaduras mínimas por status de conservação, usando limites de classes compartilhados. Um histograma empilhado soma as contagens verticalmente; uma sobreposição desenha barras transparentes umas sobre as outras sem somar suas alturas. Mantenha os códigos de status originais e associe os rótulos pelos nomes, não pela ordem casual em que aparecem.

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

![agrupamento de envergadura e status de conservação](../../../../../translated_images/pt-BR/wingspan-conservation-collation.4024e9aa6910866a.webp)

O subconjunto de 193 espécies contém LC=179, NT=10, VU=3 e EN=1. As contagens brutas refletem principalmente o grupo LC; elas não provam que a envergadura prevê o status de conservação. As imagens históricas mostram versões anteriores; use os rótulos e totais das classes compartilhadas no código atual.

## Gráficos de densidade

Uma **estimativa de densidade por kernel (KDE)** desenha uma estimativa suavizada de uma distribuição numérica. O eixo vertical representa a densidade de probabilidade, não uma contagem: a área sob uma curva normalizada é 1. Isso não tem relação com a densidade populacional de aves, que exigiria contar aves individuais por unidade de área.

Use `geom_density()` para estimar a distribuição da envergadura mínima:

```r
ggplot(data = birds_filtered_1, aes(x = MinWingspan)) + 
  geom_density()
```

![gráfico de densidade](../../../../../translated_images/pt-BR/density-plot.675ccf865b76c690.webp)

A curva resume as mesmas observações de envergadura mínima que o histograma, mas sua altura não é diretamente comparável à altura de uma barra de contagem. A suavização pode ocultar estruturas ou se estender para além dos limites válidos das medidas. Agora, estime a distribuição da massa corporal máxima a partir de suas observações:

```r
ggplot(data = birds_filtered_1, aes(x = MaxBodyMass)) + 
  geom_density()
```

![densidade da massa corporal](../../../../../translated_images/pt-BR/bodymass-smooth.d31ce526d82b0a1f.webp)

A **largura de banda** controla a suavização. Uma `adjust` revela mais variações locais; um valor maior suaviza mais. Nenhuma das configurações é automaticamente mais precisa:

```r
ggplot(data = birds_filtered_1, aes(x = MaxBodyMass)) + 
  geom_density(adjust = 1/5)
```

![massa corporal menos suavizada](../../../../../translated_images/pt-BR/less-smooth-bodymass.10f4db8b683cc17d.webp)

✅ Leia sobre os parâmetros disponíveis para esse tipo de gráfico e experimente!

Compare as distribuições de massa corporal por ordem biológica. A curva de cada grupo tem área 1, então você compara formatos, não tamanhos de grupos. Mantenha uma tabela de contagens ao lado do gráfico para mostrar quantos dados sustentam cada curva:

```r
density_groups <- split(birds_filtered_1, birds_filtered_1$Order)
density_groups <- Filter(function(group) nrow(group) >= 5 &&
                           length(unique(group$MaxBodyMass)) > 1, density_groups)
density_birds <- do.call(rbind, density_groups)
ggplot(data=density_birds,aes(x = MaxBodyMass, fill = Order)) +
  geom_density(alpha=0.5)
```

Somente grupos com pelo menos cinco observações variáveis recebem uma curva de densidade. Esse recurso didático evita ajustar uma curva suavizada a uma única observação; não é uma garantia estatística. Examine grupos pequenos usando pontos.
![massa corporal por ordem](../../../../../translated_images/pt-BR/bodymass-per-order.9d2b065dd931b928.webp)

## 🚀 Desafio

Encontre exemplos de histogramas usados em outra área. Qual medida está representada, o que cada classe conta e como a largura das classes afeta a interpretação? Um gráfico mais complexo não é automaticamente mais útil.

## [Questionário pós-aula](https://ff-quizzes.netlify.app/en/ds/quiz/19)

## Revisão e estudo individual

Você usou `ggplot2` para comparar distribuições numéricas. Para praticar mais, explore `geom_density_2d()`, que desenha linhas de contorno da densidade estimada para duas variáveis numéricas. Leia [a documentação](https://ggplot2.tidyverse.org/reference/geom_density_2d.html) e compare os contornos com um gráfico de dispersão das mesmas observações.

## Tarefa

[Aplique suas habilidades](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->