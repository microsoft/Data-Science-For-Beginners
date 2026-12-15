# Visualizar relações: tudo sbout Honey 🍯

|![ Sketchnota de [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../../translated_images/pt-PT/12-Visualizing-Relationships.4466f9bd260f03dd.webp)|
|:---:|
|Visualizar relações - _Nota de [@nitya](https://twitter.com/nitya)_ |

Continuando os nossos exemplos centrados na natureza, explore as relações entre a produção de mel, o número de colónias, o rendimento e o preço utilizando um conjunto de dados derivado do [Departamento de Agricultura dos Estados Unidos](https://www.nass.usda.gov/About_NASS/index.php). As linhas descrevem estados e anos, não variedades de mel.

O conjunto de dados contém 626 observações de estado/e ano, referentes ao período de 1998–2012. As colunas registam o número de colónias, o rendimento por colónia, a produção total, as existências, o preço por libra e o valor da produção. Nem todos os estados aparecem em todos os anos.

Pode perguntar como variam a produção e o preço dentro de um estado, ou comparar o rendimento por colónia entre estados. O período coincide com relatos da [perturbação do colapso das colónias](https://npic.orst.edu/envir/ccd.html), mas este conjunto de dados não contém medidas diretas dessa perturbação, de doenças ou da saúde de abelhas individuais.

## [Questionário pré-aula](https://ff-quizzes.netlify.app/en/ds/quiz/22)

Use o `geom_point()` e o `geom_line()` do ggplot2 para explorar [relações estatísticas](https://ggplot2.tidyverse.org/). Comece pelas observações individuais e, em seguida, resuma explicitamente os valores necessários para uma linha anual.

## Gráficos de dispersão

Use um gráfico de dispersão para mostrar como o preço do mel evoluiu, ano após ano, por estado. O ggplot2, utilizando `ggplot` e `geom_point`, agrupa convenientemente os dados dos estados e apresenta pontos de dados para dados categóricos e numéricos. 

Comecemos por importar os dados:

Inicie o R neste diretório da lição, com o `ggplot2` já instalado; consulte o [Guia de configuração e validação do R](../README.md). As 626 observações abrangem 44 estados participantes no reporte entre 1998 e 2012, com cobertura variável por ano. A produção é medida em libras, o rendimento em libras por colónia e os preços em USD nominais por libra (não ajustados à inflação). Este conjunto de dados históricos não permite estabelecer as causas de alterações na saúde das abelhas nem descrever as condições atuais.

```r
honey=read.csv('../../../data/honey.csv')
head(honey)
```

Repare que os dados do mel têm várias colunas interessantes, incluindo o ano e o preço por libra. Vamos explorar estes dados, agrupados por estado dos EUA:

| state | numcol | yieldpercol | totalprod | stocks   | priceperlb | prodvalue | year |
| ----- | ------ | ----------- | --------- | -------- | ---------- | --------- | ---- |
| AL    | 16000  | 71          | 1136000   | 159000   | 0.72       | 818000    | 1998 |
| AZ    | 55000  | 60          | 3300000   | 1485000  | 0.64       | 2112000   | 1998 |
| AR    | 53000  | 65          | 3445000   | 1688000  | 0.59       | 2033000   | 1998 |
| CA    | 450000 | 83          | 37350000  | 12326000 | 0.62       | 23157000  | 1998 |
| CO    | 27000  | 72          | 1944000   | 1594000  | 0.7        | 1361000   | 1998 |
| FL    | 230000 | 98          |22540000   | 4508000  | 0.64       | 14426000  | 1998 |


Crie um gráfico de dispersão básico para mostrar a relação entre o preço por libra do mel e o estado de origem nos EUA. Torne o `y` eixo suficientemente alto para apresentar todos os estados:

```r
library(ggplot2)
ggplot(honey, aes(x = priceperlb, y = state)) +
  geom_point(colour = "blue")
```

![gráfico de dispersão 1](../../../../../translated_images/pt-PT/scatter1.86b8900674d88b26.webp)

Agora associe o ano a uma escala de cores contínua para mostrar quando foi registada cada observação:

> ✅ Saiba mais sobre as escalas [viridis](https://ggplot2.tidyverse.org/reference/scale_viridis.html), concebidas para continuarem a ser úteis em formas comuns de deficiência na visão das cores.

```r
ggplot(honey, aes(x = priceperlb, y = state, color=year)) +
  geom_point()+scale_color_viridis_c(name="Year")
```

![gráfico de dispersão 2](../../../../../translated_images/pt-PT/scatter2.4d1cbc693bad20e2.webp)

Consulte os valores reais de um estado, em vez de se basear apenas nas cores. O preço nominal no Arizona é mais elevado no final do período do que no início, mas não aumenta todos os anos. Mantenha a tabela junto ao gráfico como forma acessível de consultar os valores exatos:

| state | numcol | yieldpercol | totalprod | stocks  | priceperlb | prodvalue | year |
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


Outra forma de codificar o ano é através do tamanho dos pontos. Os pontos maiores representam anos mais recentes, não preços mais altos; a posição horizontal continua a mostrar o preço. Mantenha a legenda do tamanho para distinguir estas codificações.

```r
ggplot(honey, aes(x = priceperlb, y = state)) +
  geom_point(aes(size = year),colour = "blue") +
  scale_size_continuous(range = c(0.25, 3))
```

É possível ver os pontos a aumentar gradualmente de tamanho.

![gráfico de dispersão 3](../../../../../translated_images/pt-PT/scatter3.722d21e6f20b3ea2.webp)

Será que as alterações na produção ajudam a explicar os padrões de preços? Esta é uma questão a investigar, não uma conclusão. Estes registos, por si só, não permitem separar a oferta, a procura, a inflação, as alterações nos métodos de reporte ou os efeitos ambientais. Comece por comparar os resumos anuais.

## Gráficos de linhas

Pergunta: há um aumento claro do preço do mel por libra de ano para ano? A forma mais simples de o descobrir é criar um único gráfico de linhas:

```r
annual <- aggregate(cbind(totalprod, numcol) ~ year, honey, sum)
prices <- aggregate(priceperlb ~ year, honey, mean)
annual <- merge(annual, prices, by="year")
annual$yieldpercol <- annual$totalprod / annual$numcol
ggplot(annual, aes(year, priceperlb)) +
  geom_line() + labs(x="Year", y="Mean state price (USD/lb)")
```

`priceperlb` é a média não ponderada dos preços dos estados participantes no reporte, não um preço nacional ponderado. `totalprod` e `numcol` são os totais dos estados participantes no reporte; `yieldpercol` é a produção total dividida pelo número total de colónias. `geom_line()` liga estes resumos anuais explícitos, sem suavização nem banda de confiança. Um intervalo em torno das médias estaduais não mediria a incerteza sobre um total nacional.

O preço médio por estado aumenta, em geral, ao longo de todo o período, mas não em todos os anos. Por exemplo, aumenta de cerca de $1.37/por libra em 2002 para $1.49/por libra em 2003 e, depois, desce para $1.28/por libra em 2004. O número de estados participantes no reporte também muda de 44 para 41 em 2004.

![gráfico de linhas 1](../../../../../translated_images/pt-PT/line1.299b576fbb2a59e6.webp)

A produção de mel dos estados participantes no reporte aumentou ou diminuiu entre 2002 e 2003? Compare os totais anuais:

```r
ggplot(annual, aes(year, totalprod)) +
  geom_line() + labs(x="Year", y="Reporting-state production (lb)")
```

![gráfico de linhas 2](../../../../../translated_images/pt-PT/line2.3b18fcda7176ceba.webp)

A produção aumenta de 171 265 000 lb em 2002 para 181 372 000 lb em 2003, com 44 estados participantes no reporte em ambos os anos. Tanto a produção como o preço médio por estado aumentaram nesse intervalo; uma explicação simples do tipo «menos produção significa um preço mais alto» não descreve esta comparação.

Esta comparação não identifica a causa da alteração do preço. De seguida, analise as observações ao nível dos estados para ver que padrões ficam ocultos nos totais anuais.

## Grelhas de facetas

Uma **grelha de facetas** repete o mesmo gráfico em painéis separados para grupos de observações (neste caso, um ano por painel). Utilize as mesmas variáveis e escalas dos eixos para facilitar as comparações. O ggplot2 representa cada observação de estado/e ano como um ponto; não una estados diferentes com uma linha, pois não existe uma ordem natural entre eles neste eixo.

Crie uma grelha de facetas utilizando `facet_wrap` conforme recomendado pela [documentação do ggplot2](https://ggplot2.tidyverse.org/reference/facet_wrap.html). 

```r
ggplot(honey, aes(x=yieldpercol, y=numcol)) +
  geom_point() + facet_wrap(vars(year), ncol=3) +
  labs(x="Yield per colony (lb)", y="Number of colonies")
```

Nesta visualização, pode comparar, lado a lado, o rendimento por colónia e o número de colónias ano após ano, definindo em 3 a quebra de linha das colunas:

![grelha de facetas](../../../../../translated_images/pt-PT/facet.491ad90d61c2a7cc.webp)

Procure estados com números de colónias ou rendimentos invulgarmente elevados e confirme na tabela qualquer ponto que lhe interesse. Painéis semelhantes não provam que as condições se mantiveram inalteradas.

## Gráficos de linhas com dois eixos

Um **gráfico de linhas com dois eixos** partilha um eixo horizontal, mas atribui a cada série uma escala vertical própria. O `par()` e o `plot()` permitem comparar o número total de colónias com o rendimento por colónia, que têm unidades diferentes. Leia cada linha usando o seu próprio eixo identificado:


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

![gráficos sobrepostos](../../../../../translated_images/pt-PT/dual-line.fc4665f360a54018.webp)

Os dois eixos utilizam escalas escolhidas independentemente; os pontos em que as linhas se cruzam não implicam valores iguais nem causalidade. Em alternativa, experimente gráficos separados e alinhados verticalmente. As imagens históricas acima são anteriores aos totais explícitos e às facetas de dispersão: interprete o código atual, o período de 1998–2012 e a cobertura variável dos estados participantes no reporte, não a saúde atual das abelhas.

Força, abelhas, força!

🐝❤️

## 🚀 Desafio

Nesta lição, aprendeu um pouco mais sobre outras utilizações de gráficos de dispersão e grelhas de linhas, incluindo grelhas de facetas. Desafie-se a criar uma grelha de facetas com outro conjunto de dados, talvez um que tenha utilizado antes destas lições. Repare no tempo que demora a criá-la e tenha em atenção quantas grelhas precisa de desenhar ao utilizar estas técnicas.

## [Questionário pós-aula](https://ff-quizzes.netlify.app/en/ds/quiz/23)

## Revisão e estudo autónomo

Os gráficos de linhas podem ser simples ou bastante complexos. Leia um pouco da [documentação do ggplot2](https://ggplot2.tidyverse.org/reference/geom_path.html#:~:text=geom_line()%20connects%20them%20in,which%20cases%20are%20connected%20together) sobre as várias formas de os criar. Experimente melhorar os gráficos de linhas que criou nesta lição com outros métodos indicados na documentação.

## Trabalho

[Mergulhe na colmeia](../../12-visualization-relationships/assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->