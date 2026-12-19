# Visualizando quantidades

|![Esquema visual que resume maneiras de visualizar quantidades](../../../../../translated_images/pt-BR/09-Visualizing-Quantities.5c846edd805a5238.webp)|
|:---:|
| Visualizando quantidades - _Esquema visual de [@nitya](https://twitter.com/nitya)_ |

Nesta lição, você usará R para comparar medidas e contar categorias em um conjunto de dados de espécies de aves de Minnesota. Cada uma das 443 linhas descreve uma espécie, não uma ave individual nem um levantamento populacional. Você também investigará medidas suspeitas, em vez de presumir que um conjunto de dados preparado não contém erros.

## [Questionário pré-aula](https://ff-quizzes.netlify.app/en/ds/quiz/16)

## Observe a envergadura das aves com ggplot2

Uma excelente biblioteca para criar gráficos simples e sofisticados de vários tipos é a [ggplot2](https://cran.r-project.org/web/packages/ggplot2/index.html). Em termos gerais, o processo de criar gráficos com essas bibliotecas inclui identificar as partes do seu dataframe que você quer analisar, aplicar as transformações necessárias aos dados, atribuir valores aos eixos x e y, decidir que tipo de gráfico mostrar e, então, exibi-lo.

`ggplot2` segue a [Gramática dos Gráficos](https://en.wikipedia.org/wiki/Ggplot2): uma maneira de descrever um gráfico como dados, mapeamentos visuais e camadas. Um **mapeamento estético** associa uma coluna a uma propriedade visual, como a posição horizontal ou a cor. Uma **geometria** especifica as marcas a serem desenhadas, como pontos, linhas ou barras.

> ✅ Gráfico = Dados + Estéticas + Geometria
>
> - Dados se referem ao conjunto de dados
> - Estéticas indicam as variáveis a serem analisadas (variáveis x e y)
> - Geometria se refere ao tipo de gráfico (gráfico de linhas, gráfico de barras etc.)

Escolha a geometria mais adequada (tipo de gráfico) de acordo com seus dados e com a história que você quer contar por meio do gráfico. 

> - Para analisar tendências ao longo do tempo: linhas
> - Para comparar valores entre categorias: barras ou colunas
> - Para mostrar como as partes se relacionam com o todo: pizza
> - Para mostrar a distribuição de valores numéricos: histograma ou diagrama de caixa
> - Para mostrar relações entre duas medidas: gráfico de dispersão

✅ Você também pode consultar esta [folha de referência](https://nyu-cdsc.github.io/learningr/assets/data-visualization-2.1.pdf) descritiva do ggplot2.

## Crie um gráfico de linhas com os valores da envergadura das aves

Abra o console do R com o diretório desta lição definido como diretório de trabalho e importe o conjunto de dados. Antes de começar, prepare o R com `ggplot2` e `dplyr` usando a fonte de pacotes aprovada pela sua instituição. Nenhum exemplo instala pacotes; consulte as [instruções de validação do R](../README.md).
> Observação: o conjunto de dados está armazenado na raiz deste repositório, na `/data` pasta.

Vamos importar o conjunto de dados e examinar as primeiras linhas. A função `head()` exibe seis linhas por padrão; a tabela abaixo é um trecho de cinco linhas.

```r
birds <- read.csv("../../../data/birds.csv",fileEncoding="UTF-8-BOM")
head(birds)
```

O início dos dados contém uma mistura de texto e números:

|      | Nome                         | Nome científico         | Categoria              | Ordem        | Família   | Gênero       | Status de conservação | Comprimento mínimo | Comprimento máximo | Massa corporal mínima | Massa corporal máxima | Envergadura mínima | Envergadura máxima |
| ---: | :--------------------------- | :--------------------- | :-------------------- | :----------- | :------- | :---------- | :----------------- | --------: | --------: | ----------: | ----------: | ----------: | ----------: |
|    0 | Marreca-cabocla | Dendrocygna autumnalis | Patos/Gansos/Aves aquáticas | Anseriformes | Anatidae | Dendrocygna | LC                 |        47 |        56 |         652 |        1020 |          76 |          94 |
|    1 | Marreca-parda       | Dendrocygna bicolor    | Patos/Gansos/Aves aquáticas | Anseriformes | Anatidae | Dendrocygna | LC                 |        45 |        53 |         712 |        1050 |          85 |          93 |
|    2 | Ganso-das-neves                   | Anser caerulescens     | Patos/Gansos/Aves aquáticas | Anseriformes | Anatidae | Anser       | LC                 |        64 |        79 |        2050 |        4050 |         135 |         165 |
|    3 | Ganso-de-ross                 | Anser rossii           | Patos/Gansos/Aves aquáticas | Anseriformes | Anatidae | Anser       | LC                 |      57.3 |        64 |        1066 |        1567 |         113 |         116 |
|    4 | Ganso-de-testa-branca  | Anser albifrons        | Patos/Gansos/Aves aquáticas | Anseriformes | Anatidae | Anser       | LC                 |        64 |        81 |        1930 |        3310 |         130 |         165 |

Vamos criar um gráfico dos valores máximos de envergadura. Os comprimentos e as envergaduras são considerados em centímetros (cm), e a massa corporal, em gramas (g), e os valores suspeitos serão investigados abaixo.

```r
library("ggplot2")
ggplot(data=birds, aes(x=Name, y=MaxWingspan,group=1)) +
  geom_line() 
```

Aqui, você carrega o pacote já instalado `ggplot2` com `library("ggplot2")`. `ggplot()` especifica o conjunto de dados e as variáveis dos eixos; `geom_line()` adiciona uma linha. Os nomes das aves não formam uma série temporal, portanto, esta primeira linha é uma exploração dos valores, não uma evidência de tendência.

![Gráfico de linhas da envergadura máxima](../../../../../translated_images/pt-BR/MaxWingspan-lineplot.b12169f99d26fdd2.webp)

O que você percebe imediatamente? Parece haver pelo menos um valor discrepante — que envergadura impressionante! Uma envergadura de mais de 2.000 centímetros equivale a mais de 20 metros — será que há pterodáctilos rondando Minnesota? Vamos investigar.

Você poderia ordenar as medidas no Excel para localizar esses valores incomuns. Aqui, continue investigando diretamente no gráfico; não os corrija sem verificar a fonte e as unidades.

Adicione rótulos ao eixo x para mostrar de que tipo de aves estamos falando:

```r
ggplot(data=birds, aes(x=Name, y=MaxWingspan,group=1)) +
  geom_line() +
  theme(axis.text.x = element_text(angle = 45, hjust=1))+
  xlab("Birds") +
  ylab("Wingspan (CM)") +
  ggtitle("Max Wingspan in Centimeters")
```

Especificamos o ângulo em `theme` e especificamos os rótulos dos eixos x e y em `xlab()` e `ylab()` respectivamente. O `ggtitle()` dá um nome ao gráfico/gráfico.

![Gráfico de linhas da envergadura máxima com melhorias](../../../../../translated_images/pt-BR/MaxWingspan-lineplot-improved.04b73b4d5a59552a.webp)

Mesmo com a rotação dos rótulos definida como 45 graus, há rótulos demais para ler. Vamos tentar outra estratégia: rotular apenas os valores discrepantes e colocar os rótulos dentro do gráfico. Você pode usar um gráfico de dispersão para ter mais espaço para os rótulos:

```r
ggplot(data=birds, aes(x=Name, y=MaxWingspan,group=1)) +
  geom_point() +
  geom_text(aes(label=ifelse(MaxWingspan>500,as.character(Name),'')),hjust=0,vjust=0) + 
  theme(axis.title.x=element_blank(), axis.text.x=element_blank(), axis.ticks.x=element_blank()) +
  ylab("Wingspan (CM)") +
  ggtitle("Max Wingspan in Centimeters")
```

O que está acontecendo aqui? Você usou a função `geom_point()` para plotar pontos de dispersão. Com ela, você adicionou rótulos às aves cujos valores de `MaxWingspan > 500` e também ocultou os rótulos do eixo x para deixar o gráfico menos carregado. 

O que você descobriu?

![Gráfico de dispersão da envergadura máxima](../../../../../translated_images/pt-BR/MaxWingspan-scatterplot.60dc9e0e19d32700.webp)

## Filtre seus dados

A águia-careca e o falcão-da-pradaria têm envergaduras registradas excepcionalmente grandes. Um **valor discrepante** é um valor distante da maioria dos outros; pode refletir uma incompatibilidade de unidades, um erro de registro ou uma observação genuína. O gráfico, por si só, não permite saber qual é o caso. Crie um dataframe separado com envergaduras abaixo de 500 cm para comparar os valores restantes:

```r
birds_filtered <- subset(birds, MaxWingspan < 500)

ggplot(data=birds_filtered, aes(x=Name, y=MaxWingspan,group=1)) +
  geom_point() +
  ylab("Wingspan (CM)") +
  xlab("Birds") +
  ggtitle("Max Wingspan in Centimeters") + 
  geom_text(aes(label=ifelse(MaxWingspan>500,as.character(Name),'')),hjust=0,vjust=0) +
  theme(axis.text.x=element_blank(), axis.ticks.x=element_blank())
```

Criamos um dataframe separado `birds_filtered` para esta ilustração da envergadura. Mantenha os dados `birds` originais para contagens e outras medidas: uma envergadura suspeita não invalida a categoria ou a massa de uma ave. Investigue as unidades consultando a fonte antes de corrigir ou remover uma observação.

![Gráfico de dispersão da envergadura máxima com melhorias](../../../../../translated_images/pt-BR/MaxWingspan-scatterplot-improved.7d0af81658c65f3e.webp)

Agora que ficou mais fácil comparar as envergaduras restantes, volte ao conjunto de dados completo para explorar outras questões.

Embora gráficos de linhas e de dispersão possam exibir informações sobre os valores dos dados e suas distribuições, queremos pensar nos valores inerentes a este conjunto de dados. Você poderia criar visualizações para responder às seguintes perguntas sobre quantidades:

> - Quantas espécies listadas pertencem a cada categoria de aves?
> - Quantas espécies listadas têm cada status de conservação registrado?
> - Quantas espécies listadas pertencem a cada gênero ou ordem (grupos de classificação biológica)?

## Explore gráficos de barras

Gráficos de barras são práticos quando você precisa mostrar agrupamentos de dados. Vamos explorar as categorias de aves existentes neste conjunto de dados para ver qual é a mais comum em número de espécies.
Vamos contar as espécies no conjunto de dados original. Não some comprimentos, massas e envergaduras: as diferentes unidades não podem ser somadas de forma significativa.

```r
library(dplyr)
birds_count <- count(birds, Category, sort = TRUE)
ggplot(birds_count, aes(Category, n)) +
  geom_col() + labs(y = "Number of species", title = "Birds of Minnesota")
```

A função [dplyr `count()` retorna uma linha por categoria.](https://dplyr.tidyverse.org/reference/count.html) usa essas contagens como alturas das barras. A soma corresponde às 443 espécies. `geom_col()` Os nomes das categorias ficam amontoados no eixo horizontal. Podemos facilitar a leitura sem alterar as contagens.

Como há muitas categorias, coloque os rótulos no eixo vertical e use barras horizontais:

conta as linhas de cada categoria, e

```r
birds_count<-dplyr::count(birds, Category, sort = TRUE)
birds_count$Category <- factor(birds_count$Category, levels = birds_count$Category)
ggplot(birds_count,aes(Category,n))+geom_col()+coord_flip()+ylab("Number of species")
```

`count()` ordena as contagens da maior para a menor. Definir os níveis do fator preserva essa ordem de categorias no gráfico. `sort = TRUE` inverte os eixos para produzir barras horizontais. `coord_flip()` comprimento por categoria

![A categoria Patos](../../../../../translated_images/pt-BR/category-length.7e34c296690e85d6.webp)

Gansos/Aves aquáticas tem o maior número de espécies listadas: 45. Isso não significa que ela tenha o maior número de aves individuais em Minnesota; o conjunto de dados não mede a abundância. Inclua/como uma tabela ao lado do gráfico, para que os leitores possam consultar os valores exatos sem depender da imagem. `birds_count` ✅ Experimente outras contagens neste conjunto de dados. Algo surpreende você?

Comparando dados

## Você pode experimentar diferentes comparações de dados agrupados criando novos eixos. Tente comparar o MaxLength das aves de acordo com a categoria:

Resumimos os dados

```r
birds_grouped <- birds %>%
  group_by(Category) %>%
  summarise(
  MaxLength = max(MaxLength, na.rm = T),
  MinLength = min(MinLength, na.rm = TRUE),
  .groups = "drop"
           ) %>%
  arrange(Category)
  
ggplot(birds_grouped,aes(Category,MaxLength))+geom_bar(stat="identity")+coord_flip()
```

originais por `birds` : o maior comprimento máximo e o menor comprimento mínimo de cada categoria, em centímetros. Esses dois extremos podem pertencer a espécies diferentes; não representam a amplitude de comprimento de uma única ave. `Category`comparando dados

![Compare os valores com o que você espera dessas aves, mas confira a tabela antes de aceitar o resultado. Um gráfico aparentemente plausível não prova que as medidas subjacentes estão corretas.](../../../../../translated_images/pt-BR/comparingdata.f486a450d61c7ca5.webp)

Você pode criar visualizações mais interessantes de gráficos de barras sobrepondo dados. Vamos sobrepor o comprimento mínimo e o máximo em uma determinada categoria de aves:

valores sobrepostos

```r
ggplot(data=birds_grouped, aes(x=Category)) +
  geom_bar(aes(y=MaxLength), stat="identity", position ="identity",  fill='blue') +
  geom_bar(aes(y=MinLength), stat="identity", position="identity", fill='orange')+
  coord_flip()
```

![A barra azul mostra o maior comprimento máximo registrado na categoria; a laranja mostra o menor comprimento mínimo. Elas estão sobrepostas, não somadas. Apresente esses valores em uma tabela e explique as cores para que os leitores não precisem deduzir o significado das duas barras.](../../../../../translated_images/pt-BR/superimposed-values.5363f0705a1da416.webp)

🚀 Desafio

## Este conjunto de dados de aves oferece uma grande variedade de informações sobre diferentes tipos de aves em um ecossistema específico. Pesquise na internet e veja se consegue encontrar outros conjuntos de dados sobre aves. Pratique a criação de gráficos e diagramas com esses dados para descobrir fatos que você desconhecia.

Questionário pós-aula

## [Revisão e estudo individual](https://ff-quizzes.netlify.app/en/ds/quiz/17)

## Você usou

para visualizar quantidades. Para praticar opcionalmente, explore outra biblioteca de visualização, como `ggplot2` Lattice [ou](https://stat.ethz.ch/R-manual/R-devel/library/lattice/html/Lattice.html) Plotly [, e compare como ela apresenta os mesmos dados.](https://github.com/plotly/plotly.R#readme)Tarefa

## Linhas, dispersões e barras

[Linhas, dispersões e barras](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->