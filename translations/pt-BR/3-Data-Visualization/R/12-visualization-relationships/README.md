# Visualizando relações: tudo sbout Honey 🍯

|![ Sketchnobre, por [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../../translated_images/pt-BR/12-Visualizing-Relationships.4466f9bd260f03dd.webp)|
|:---:|
|Visualizando relações - _Esquema de [@nitya](https://twitter.com/nitya)_ |

Dando continuidade aos exemplos sobre a natureza, explore as relações entre a produção de mel, o número de colmeias, o rendimento e o preço usando um conjunto de dados derivado do [Departamento de Agricultura dos Estados Unidos](https://www.nass.usda.gov/About_NASS/index.php). As linhas descrevem estados e anos, não variedades de mel.

O conjunto de dados contém 626 observações de estado declarante/por ano, de 1998 a 2012. As colunas registram o número de colmeias, o rendimento por colmeia, a produção total, os estoques, o preço por libra e o valor da produção. Nem todos os estados aparecem em todos os anos.

Você pode investigar como a produção e o preço variam dentro de um estado ou comparar o rendimento por colmeia entre estados. O período coincide com relatos da [síndrome do colapso das colônias](https://npic.orst.edu/envir/ccd.html), mas este conjunto de dados não contém medidas diretas dessa síndrome, de doenças ou da saúde de abelhas individuais.

## [Questionário pré-aula](https://ff-quizzes.netlify.app/en/ds/quiz/22)

Use o recurso do ggplot2 `geom_point()` e `geom_line()` para explorar [relações estatísticas](https://ggplot2.tidyverse.org/). Comece com observações individuais e, em seguida, resuma explicitamente os valores necessários para uma linha anual.

## Gráficos de dispersão

Use um gráfico de dispersão para mostrar como o preço do mel evoluiu, ano a ano, por estado. O ggplot2, usando `ggplot` e `geom_point`, agrupa convenientemente os dados dos estados e exibe pontos de dados para variáveis categóricas e numéricas. 

Vamos começar importando os dados:

Inicie o R neste diretório da lição com `ggplot2` já instalado; consulte o [guia de configuração e validação do R](../README.md). As 626 observações abrangem 44 estados declarantes entre 1998 e 2012, com cobertura variável por ano. A produção é medida em libras, o rendimento em libras por colmeia e os preços em USD nominais por libra (sem ajuste pela inflação). Este conjunto de dados históricos não permite estabelecer as causas de mudanças na saúde das abelhas nem descrever as condições atuais.

```r
honey=read.csv('../../../data/honey.csv')
head(honey)
```

Você percebe que os dados sobre o mel têm várias colunas interessantes, incluindo ano e preço por libra. Vamos explorar esses dados agrupados por estado dos EUA:

| estado | número de colmeias | rendimento por colmeia | produção total | estoques   | preço por libra | valor da produção | ano |
| ----- | ------ | ----------- | --------- | -------- | ---------- | --------- | ---- |
| AL    | 16000  | 71          | 1136000   | 159000   | 0.72       | 818000    | 1998 |
| AZ    | 55000  | 60          | 3300000   | 1485000  | 0.64       | 2112000   | 1998 |
| AR    | 53000  | 65          | 3445000   | 1688000  | 0.59       | 2033000   | 1998 |
| CA    | 450000 | 83          | 37350000  | 12326000 | 0.62       | 23157000  | 1998 |
| CO    | 27000  | 72          | 1944000   | 1594000  | 0.7        | 1361000   | 1998 |
| FL    | 230000 | 98          |22540000   | 4508000  | 0.64       | 14426000  | 1998 |


Crie um gráfico de dispersão básico para mostrar a relação entre o preço por libra do mel e seu estado de origem nos EUA. Deixe o eixo `y` alto o suficiente para exibir todos os estados:

```r
library(ggplot2)
ggplot(honey, aes(x = priceperlb, y = state)) +
  geom_point(colour = "blue")
```

![gráfico de dispersão 1](../../../../../translated_images/pt-BR/scatter1.86b8900674d88b26.webp)

Agora mapeie o ano para uma escala de cores contínua para mostrar quando cada observação foi registrada:

> ✅ Saiba mais sobre as escalas [viridis](https://ggplot2.tidyverse.org/reference/scale_viridis.html), projetadas para continuar úteis nas formas mais comuns de deficiência na visão de cores.

```r
ggplot(honey, aes(x = priceperlb, y = state, color=year)) +
  geom_point()+scale_color_viridis_c(name="Year")
```

![gráfico de dispersão 2](../../../../../translated_images/pt-BR/scatter2.4d1cbc693bad20e2.webp)

Confira os valores reais de um estado, em vez de confiar apenas nas cores. O preço nominal do Arizona é maior no fim do período do que no início, mas não aumenta todos os anos. Mantenha a tabela junto ao gráfico como uma forma acessível de consultar os valores exatos:

| estado | número de colmeias | rendimento por colmeia | produção total | estoques  | preço por libra | valor da produção | ano |
| ----- | ------ | ----------- | --------- | ------- | ---------- | --------- | ---- |
| AZ    | 55000  | 60          | 3300000   | 1485000 | 0.64       | 2112000   | 1998 |
| AZ    | 52000  | 62          | 3224000   | 1548000 | 0.62       | 1999000   | 1999 |
| AZ    | 40000  | 59          | 2360000   | 1322000 | 0.73       | 1723000   | 2000 |
| AZ    | 43000  | 59          | 2537000   | 1142000 | 0.72       | 1827000   | 2001 |
| AZ    | 38000  | 63          | 2394000   | 1197000 | 1.08       | 2586000   | 2002 |
| AZ    | 35000  | 72          | 2520000   | 983000  | 1.34       | 3377000   | 2003 |
| AZ    | 32000  | 55          | 1760000   | 774000  | 1.11       | 1954000   | 2004 |
| AZ    | 36000  | 50          | 1800000   | 720000  | 1.04       | 1872000   | 2005 |
| AZ    | 30000  | 65          | 1950000   | 839000  | 0.91       | 1775000   | 2006 |
| AZ    | 30000  | 64          | 1920000   | 902000  | 1.26       | 2419000   | 2007 |
| AZ    | 25000  | 64          | 1600000   | 336000  | 1.26       | 2016000   | 2008 |
| AZ    | 20000  | 52          | 1040000   | 562000  | 1.45       | 1508000   | 2009 |
| AZ    | 24000  | 77          | 1848000   | 665000  | 1.52       | 2809000   | 2010 |
| AZ    | 23000  | 53          | 1219000   | 427000  | 1.55       | 1889000   | 2011 |
| AZ    | 22000  | 46          | 1012000   | 253000  | 1.79       | 1811000   | 2012 |


Outra forma de codificar o ano é pelo tamanho dos pontos. Pontos maiores representam anos posteriores, não preços mais altos; a posição horizontal continua mostrando o preço. Mantenha a legenda de tamanho para distinguir essas codificações.

```r
ggplot(honey, aes(x = priceperlb, y = state)) +
  geom_point(aes(size = year),colour = "blue") +
  scale_size_continuous(range = c(0.25, 3))
```

Você pode ver os pontos aumentando gradualmente de tamanho.

![gráfico de dispersão 3](../../../../../translated_images/pt-BR/scatter3.722d21e6f20b3ea2.webp)

As mudanças na produção poderiam ajudar a explicar os padrões de preço? Essa é uma questão a investigar, não uma conclusão. Esses registros, por si só, não permitem separar oferta, demanda, inflação, mudanças nos métodos de registro ou efeitos ambientais. Comece comparando os resumos anuais.

## Gráficos de linhas

Pergunta: há um aumento claro no preço do mel por libra ao longo dos anos? A maneira mais fácil de descobrir é criar um único gráfico de linhas:

```r
annual <- aggregate(cbind(totalprod, numcol) ~ year, honey, sum)
prices <- aggregate(priceperlb ~ year, honey, mean)
annual <- merge(annual, prices, by="year")
annual$yieldpercol <- annual$totalprod / annual$numcol
ggplot(annual, aes(year, priceperlb)) +
  geom_line() + labs(x="Year", y="Mean state price (USD/lb)")
```

`priceperlb` é a média não ponderada dos preços dos estados declarantes, não um preço nacional ponderado. `totalprod` e `numcol` são os totais dos estados declarantes; `yieldpercol` é a produção total dividida pelo número total de colmeias. `geom_line()` conecta esses resumos anuais explícitos sem suavização nem faixa de confiança. Um intervalo em torno das médias dos estados não mediria a incerteza sobre um total nacional.

Em geral, o preço médio dos estados aumenta ao longo de todo o período, mas não em todos os anos. Por exemplo, ele sobe de cerca de $1.37/por libra em 2002 para $1.49/por libra em 2003 e, depois, cai para $1.28/por libra em 2004. O número de estados declarantes também muda de 44 para 41 em 2004.

![gráfico de linhas 1](../../../../../translated_images/pt-BR/line1.299b576fbb2a59e6.webp)

A produção de mel dos estados declarantes aumentou ou diminuiu de 2002 para 2003? Compare os totais anuais:

```r
ggplot(annual, aes(year, totalprod)) +
  geom_line() + labs(x="Year", y="Reporting-state production (lb)")
```

![gráfico de linhas 2](../../../../../translated_images/pt-BR/line2.3b18fcda7176ceba.webp)

A produção aumenta de 171.265.000 lb em 2002 para 181.372.000 lb em 2003, com 44 estados declarantes em ambos os anos. Tanto a produção quanto o preço médio dos estados aumentaram nesse intervalo; uma explicação simples de que “menos produção significa preço mais alto” não descreve essa comparação.

Essa comparação não identifica a causa da mudança de preço. Em seguida, examine as observações por estado para ver quais padrões ficam ocultos nos totais anuais.

## Grades de painéis

Uma **grade facetada** repete o mesmo gráfico em painéis separados para grupos de observações (aqui, um ano por painel). Use as mesmas variáveis e escalas dos eixos para facilitar as comparações. O ggplot2 representa cada observação de estado/por ano como um ponto; não conecte estados diferentes com uma linha, pois eles não têm uma ordenação natural nesse eixo.

Crie uma grade facetada usando `facet_wrap` conforme recomendado pela [documentação do ggplot2](https://ggplot2.tidyverse.org/reference/facet_wrap.html). 

```r
ggplot(honey, aes(x=yieldpercol, y=numcol)) +
  geom_point() + facet_wrap(vars(year), ncol=3) +
  labs(x="Yield per colony (lb)", y="Number of colonies")
```

Nesta visualização, você pode comparar lado a lado o rendimento por colmeia e o número de colmeias ao longo dos anos, com a quebra definida como 3 para as colunas:

![grade facetada](../../../../../translated_images/pt-BR/facet.491ad90d61c2a7cc.webp)

Procure estados com números de colmeias ou rendimentos excepcionalmente altos e confira na tabela qualquer ponto de interesse. Painéis parecidos não provam que as condições permaneceram inalteradas.

## Gráficos com duas linhas

Um **gráfico de linhas com dois eixos** compartilha um eixo horizontal, mas dá a cada série uma escala vertical própria. As funções do R `par()` e `plot()` permitem comparar o número total de colmeias com o rendimento por colmeia, que têm unidades diferentes. Leia cada linha usando seu próprio eixo identificado:


```r
old_par <- par(mar=c(5, 4, 4, 4) + 0.3)
plot(annual$year, annual$numcol, col="blue", type="l",
     xlab="Year", ylab="Reporting-state colonies")
par(new=TRUE)
plot(annual$year, annual$yieldpercol, col="red", type="l",
     axes=FALSE, xlab="", ylab="")
axis(side=4, at=pretty(range(annual$yieldpercol)))
mtext("Colony-weighted yield (lb)", side=4, line=3)
legend("topright", c("Total colonies", "Weighted yield"), col=c("blue", "red"), lty=1)
par(old_par)
```

![gráficos sobrepostos](../../../../../translated_images/pt-BR/dual-line.fc4665f360a54018.webp)

Os eixos duplos usam escalas escolhidas independentemente; seus cruzamentos não indicam valores iguais nem causalidade. Como alternativa, experimente gráficos separados e alinhados verticalmente. As imagens históricas acima são anteriores aos totais explícitos e aos painéis de dispersão: interprete o código atual, o período de 1998 a 2012 e a cobertura variável dos estados declarantes, não a saúde atual das abelhas.

Vamos, abelhas, vamos!

🐝❤️

## 🚀 Desafio

Nesta lição, você aprendeu um pouco mais sobre outros usos de gráficos de dispersão e grades de linhas, incluindo grades facetadas. Desafie-se a criar uma grade facetada usando outro conjunto de dados, talvez um que você tenha usado antes destas lições. Observe quanto tempo leva para criá-la e lembre-se de considerar com cuidado quantas grades você precisa desenhar usando essas técnicas.

## [Questionário pós-aula](https://ff-quizzes.netlify.app/en/ds/quiz/23)

## Revisão e estudo individual

Os gráficos de linhas podem ser simples ou bastante complexos. Leia um pouco a [documentação do ggplot2](https://ggplot2.tidyverse.org/reference/geom_path.html#:~:text=geom_line()%20connects%20them%20in,which%20cases%20are%20connected%20together) sobre as várias maneiras de criá-los. Experimente aprimorar os gráficos de linhas que você criou nesta lição usando outros métodos listados na documentação.

## Tarefa

[Mergulhe na colmeia](../../12-visualization-relationships/assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->