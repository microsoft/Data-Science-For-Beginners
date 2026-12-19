# Visualizar quantidades

|![Esquema que resume formas de visualizar quantidades](../../../../../translated_images/pt-PT/09-Visualizing-Quantities.5c846edd805a5238.webp)|
|:---:|
| Visualizar quantidades - _Esquema de [@nitya](https://twitter.com/nitya)_ |

Nesta lição, vai usar R para comparar medidas e contar categorias num conjunto de dados de espécies de aves do Minnesota. Cada uma das 443 linhas descreve uma espécie, não uma ave individual nem um inquérito populacional. Também irá investigar medidas suspeitas, em vez de presumir que um conjunto de dados preparado não contém erros.

## [Questionário pré-aula](https://ff-quizzes.netlify.app/en/ds/quiz/16)

## Observar a envergadura com ggplot2

Uma excelente biblioteca para criar gráficos simples e sofisticados de vários tipos é [ggplot2](https://cran.r-project.org/web/packages/ggplot2/index.html). Em termos gerais, o processo de representação de dados com estas bibliotecas inclui identificar as partes do seu dataframe que pretende analisar, efetuar as transformações necessárias nesses dados, atribuir os valores dos eixos x e y, decidir que tipo de gráfico pretende apresentar e, por fim, apresentá-lo.

`ggplot2` segue a [Gramática dos Gráficos](https://en.wikipedia.org/wiki/Ggplot2): uma forma de descrever um gráfico em termos de dados, mapeamentos visuais e camadas. Um **mapeamento estético** associa uma coluna a uma propriedade visual, como a posição horizontal ou a cor. Uma **geometria** especifica as marcas a desenhar, como pontos, linhas ou barras.

> ✅ Gráfico = Dados + Estéticas + Geometria
>
> - Os dados referem-se ao conjunto de dados
> - As estéticas indicam as variáveis a estudar (variáveis x e y)
> - A geometria refere-se ao tipo de gráfico (gráfico de linhas, gráfico de barras, etc.)

Escolha a geometria mais adequada (tipo de gráfico) de acordo com os seus dados e a história que pretende contar através do gráfico. 

> - Para analisar tendências ao longo do tempo: linhas
> - Para comparar valores de categorias: barras ou colunas
> - Para mostrar como as partes se relacionam com o todo: circular
> - Para mostrar a distribuição de valores numéricos: histograma ou diagrama de caixa
> - Para mostrar relações entre duas medidas: diagrama de dispersão

✅ Também pode consultar esta [folha de referência](https://nyu-cdsc.github.io/learningr/assets/data-visualization-2.1.pdf) descritiva do ggplot2.

## Criar um gráfico de linhas com os valores da envergadura das aves

Abra a consola do R com o diretório desta lição como diretório de trabalho e importe o conjunto de dados. Antes de começar, prepare o R com `ggplot2` e `dplyr` usando a fonte de pacotes aprovada pela sua instituição. Nenhum exemplo instala pacotes; consulte as [instruções de validação do R](../README.md).
> Nota: O conjunto de dados está guardado na raiz deste repositório, na `/data` pasta.

Vamos importar o conjunto de dados e examinar as primeiras linhas. A função `head()` do R apresenta seis linhas por predefinição; a tabela abaixo é um excerto de cinco linhas.

```r
birds <- read.csv("../../../data/birds.csv",fileEncoding="UTF-8-BOM")
head(birds)
```

As primeiras linhas dos dados contêm uma mistura de texto e números:

|      | Nome                         | Nome científico         | Categoria              | Ordem        | Família   | Género       | Estado de conservação | Comprimento mínimo | Comprimento máximo | Massa corporal mínima | Massa corporal máxima | Envergadura mínima | Envergadura máxima |
| ---: | :--------------------------- | :--------------------- | :-------------------- | :----------- | :------- | :---------- | :----------------- | --------: | --------: | ----------: | ----------: | ----------: | ----------: |
|    0 | Pato-assobiador-de-barriga-preta | Dendrocygna autumnalis | Patos/Gansos/Aves aquáticas | Anseriformes | Anatidae | Dendrocygna | LC                 |        47 |        56 |         652 |        1020 |          76 |          94 |
|    1 | Pato-assobiador-de-barriga-fulva       | Dendrocygna bicolor    | Patos/Gansos/Aves aquáticas | Anseriformes | Anatidae | Dendrocygna | LC                 |        45 |        53 |         712 |        1050 |          85 |          93 |
|    2 | Ganso-das-neves                   | Anser caerulescens     | Patos/Gansos/Aves aquáticas | Anseriformes | Anatidae | Anser       | LC                 |        64 |        79 |        2050 |        4050 |         135 |         165 |
|    3 | Ganso-de-Ross                 | Anser rossii           | Patos/Gansos/Aves aquáticas | Anseriformes | Anatidae | Anser       | LC                 |      57.3 |        64 |        1066 |        1567 |         113 |         116 |
|    4 | Ganso-de-testa-branca-grande  | Anser albifrons        | Patos/Gansos/Aves aquáticas | Anseriformes | Anatidae | Anser       | LC                 |        64 |        81 |        1930 |        3310 |         130 |         165 |

Vamos representar graficamente os valores da envergadura máxima. Os comprimentos e as envergaduras são expressos em centímetros (cm)e a massa corporal em gramas (g), e os valores suspeitos são investigados abaixo.

```r
library("ggplot2")
ggplot(data=birds, aes(x=Name, y=MaxWingspan,group=1)) +
  geom_line() 
```

Aqui, carregue o pacote `ggplot2` já instalado com `library("ggplot2")`. `ggplot()` especifica o conjunto de dados e as variáveis dos eixos; `geom_line()` adiciona uma linha. Os nomes das aves não constituem uma série temporal, pelo que esta primeira linha permite explorar os valores, mas não demonstra uma tendência.

![Gráfico de linhas da envergadura máxima](../../../../../translated_images/pt-PT/MaxWingspan-lineplot.b12169f99d26fdd2.webp)

O que lhe chama imediatamente a atenção? Parece haver pelo menos um valor atípico — é uma envergadura e tanto! Uma envergadura superior a 2000 centímetros corresponde a mais de 20 metros — haverá pterodáctilos a vaguear pelo Minnesota? Vamos investigar.

Poderia ordenar as medidas no Excel para localizar estes valores invulgares. Aqui, continue a investigá-los diretamente no gráfico; não os corrija sem verificar a fonte e as unidades.

Adicione rótulos ao eixo x para indicar de que tipo de aves se trata:

```r
ggplot(data=birds, aes(x=Name, y=MaxWingspan,group=1)) +
  geom_line() +
  theme(axis.text.x = element_text(angle = 45, hjust=1))+
  xlab("Birds") +
  ylab("Wingspan (CM)") +
  ggtitle("Max Wingspan in Centimeters")
```

Especificamos o ângulo em `theme` e os rótulos dos eixos x e y em `xlab()` e `ylab()` respetivamente. O `ggtitle()` atribui um nome ao gráfico/gráfico.

![Gráfico de linhas da envergadura máxima melhorado](../../../../../translated_images/pt-PT/MaxWingspan-lineplot-improved.04b73b4d5a59552a.webp)

Mesmo com os rótulos rodados 45 graus, são demasiados para se conseguir lê-los. Vamos experimentar outra estratégia: identificar apenas os valores atípicos e colocar os rótulos dentro do gráfico. Pode usar um gráfico de dispersão para ter mais espaço para os rótulos:

```r
ggplot(data=birds, aes(x=Name, y=MaxWingspan,group=1)) +
  geom_point() +
  geom_text(aes(label=ifelse(MaxWingspan>500,as.character(Name),'')),hjust=0,vjust=0) + 
  theme(axis.title.x=element_blank(), axis.text.x=element_blank(), axis.ticks.x=element_blank()) +
  ylab("Wingspan (CM)") +
  ggtitle("Max Wingspan in Centimeters")
```

O que se passa aqui? Usou a função `geom_point()` para representar os pontos do gráfico de dispersão. Com ela, adicionou rótulos às aves que tinham a sua `MaxWingspan > 500` e também ocultou os rótulos do eixo x para tornar o gráfico menos confuso. 

O que descobriu?

![Gráfico de dispersão da envergadura máxima](../../../../../translated_images/pt-PT/MaxWingspan-scatterplot.60dc9e0e19d32700.webp)

## Filtrar os dados

A águia-careca e o falcão-da-pradaria têm envergaduras registadas invulgarmente grandes. Um **valor atípico** é um valor muito afastado da maioria dos outros; pode dever-se a uma incompatibilidade de unidades, a um erro de registo ou a uma observação genuína. Só o gráfico não permite saber qual destas hipóteses é correta. Crie um dataframe separado com envergaduras inferiores a 500 cm para comparar os restantes valores:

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

Criámos um dataframe separado `birds_filtered` para esta ilustração da envergadura. Mantenha os dados `birds` originais para as contagens e outras medidas: uma envergadura suspeita não invalida a categoria ou a massa de uma ave. Investigue as unidades com base na fonte antes de corrigir ou remover uma observação.

![Gráfico de dispersão da envergadura máxima melhorado](../../../../../translated_images/pt-PT/MaxWingspan-scatterplot-improved.7d0af81658c65f3e.webp)

Agora que é mais fácil comparar as envergaduras restantes, volte ao conjunto de dados completo para explorar outras questões.

Embora os gráficos de linhas e de dispersão possam apresentar informações sobre os valores e as respetivas distribuições, queremos refletir sobre os valores inerentes a este conjunto de dados. Poderia criar visualizações para responder às seguintes questões sobre quantidades:

> - Quantas espécies listadas pertencem a cada categoria de aves?
> - Quantas espécies listadas têm cada estado de conservação registado?
> - Quantas espécies listadas pertencem a cada género ou ordem (grupos de classificação biológica)?

## Explorar gráficos de barras

Os gráficos de barras são úteis quando precisa de apresentar agrupamentos de dados. Vamos explorar as categorias de aves existentes neste conjunto de dados para descobrir qual é a mais comum em número de espécies.
Vamos contar as espécies no conjunto de dados original. Não junte comprimentos, massas e envergaduras: as diferentes unidades não podem ser somadas de forma significativa.

```r
library(dplyr)
birds_count <- count(birds, Category, sort = TRUE)
ggplot(birds_count, aes(Category, n)) +
  geom_col() + labs(y = "Number of species", title = "Birds of Minnesota")
```

A função [dplyr `count()` agrupa](https://dplyr.tidyverse.org/reference/count.html) devolve uma linha por categoria. `geom_col()` usa estas contagens como alturas das barras. No total, correspondem às 443 espécies.

Os nomes das categorias ficam demasiado apertados no eixo horizontal. Podemos torná-los mais fáceis de ler sem alterar as contagens.

Como existem muitas categorias, coloque os respetivos rótulos no eixo vertical e use barras horizontais:

```r
birds_count<-dplyr::count(birds, Category, sort = TRUE)
birds_count$Category <- factor(birds_count$Category, levels = birds_count$Category)
ggplot(birds_count,aes(Category,n))+geom_col()+coord_flip()+ylab("Number of species")
```

`count()` conta as linhas de cada categoria e `sort = TRUE` ordena as contagens da maior para a menor. Definir os níveis do fator preserva esta ordem das categorias no gráfico. `coord_flip()` troca os eixos para produzir barras horizontais.

![Comprimento por categoria](../../../../../translated_images/pt-PT/category-length.7e34c296690e85d6.webp)

A categoria Patos,/Gansos e/Aves aquáticas tem o maior número de espécies listadas: 45. Isto não significa que inclua o maior número de aves individuais no Minnesota; o conjunto de dados não mede a abundância. Inclua `birds_count` numa tabela juntamente com o gráfico, para que os leitores possam consultar os valores exatos sem depender da imagem.

✅ Experimente outras contagens neste conjunto de dados. Alguma coisa o surpreende?

## Comparar dados

Pode experimentar diferentes comparações de dados agrupados criando novos eixos. Experimente comparar o comprimento máximo de uma ave com base na sua categoria:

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

Resumimos os dados `birds` originais por `Category`: o maior comprimento máximo e o menor comprimento mínimo de cada categoria, em centímetros. Estes dois extremos podem corresponder a espécies diferentes; não representam a amplitude de comprimento de uma única ave.

![comparar dados](../../../../../translated_images/pt-PT/comparingdata.f486a450d61c7ca5.webp)

Compare os valores com o que espera destas aves, mas verifique a tabela antes de aceitar o resultado. Um gráfico aparentemente plausível não prova que as medidas subjacentes estejam corretas.

Pode criar visualizações de barras mais interessantes sobrepondo dados. Vamos sobrepor os comprimentos mínimo e máximo de uma determinada categoria de aves:

```r
ggplot(data=birds_grouped, aes(x=Category)) +
  geom_bar(aes(y=MaxLength), stat="identity", position ="identity",  fill='blue') +
  geom_bar(aes(y=MinLength), stat="identity", position="identity", fill='orange')+
  coord_flip()
```

![valores sobrepostos](../../../../../translated_images/pt-PT/superimposed-values.5363f0705a1da416.webp)

A barra azul mostra o maior comprimento máximo registado na categoria; a laranja mostra o menor comprimento mínimo. Estão sobrepostas, não somadas. Apresente estes valores numa tabela e explique as cores, para que os leitores não tenham de deduzir o significado das duas barras.

## 🚀 Desafio

Este conjunto de dados sobre aves contém uma grande quantidade de informação sobre diferentes tipos de aves num ecossistema específico. Procure na Internet outros conjuntos de dados relacionados com aves. Pratique a criação de gráficos e diagramas com estes dados para descobrir factos que desconhecia.

## [Questionário pós-aula](https://ff-quizzes.netlify.app/en/ds/quiz/17)

## Revisão e estudo autónomo

Usou `ggplot2` para visualizar quantidades. Para praticar opcionalmente, explore outra biblioteca de visualização, como [Lattice](https://stat.ethz.ch/R-manual/R-devel/library/lattice/html/Lattice.html) ou [Plotly](https://github.com/plotly/plotly.R#readme), e compare a forma como apresenta os mesmos dados.

## Trabalho

[Linhas, dispersões e barras](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->