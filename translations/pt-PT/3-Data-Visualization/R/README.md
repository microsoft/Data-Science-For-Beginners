# Visualizações com R

As alternativas em R em inglês abrangem as lições 09–12 com os mesmos conjuntos de dados incluídos que o percurso de Python. A lição 13 utiliza o [projeto de rede partilhado em JavaScript](../13-meaningful-visualizations/README.md), e não uma aplicação R separada.

Prepare uma instalação de R atualmente suportada com **ggplot2 4.0 ou posterior** e **dplyr 1.1 ou posterior** antes de começar. Utilize o processo de gestão de pacotes do espelho CRAN aprovado pela sua organização/; os exemplos de análise nunca instalam pacotes nem transferem dados. Não precisa de tidyverse, lubridate, colorspace, webr ou waffle para estes exemplos.

## Executar uma lição

Defina o diretório de trabalho do R como o diretório que contém o README dessa lição (por exemplo `3-Data-Visualization/R/09-visualization-quantities`). Execute os seus `r` blocos de código pela ordem indicada numa sessão R nova. Os caminhos dos dados, como `../../../data/birds.csv` são relativos a esse diretório. As imagens de ilustração existentes são históricas; o código define os rótulos, a agregação e a semântica dos gráficos atuais.

É possível verificar os pacotes necessários sem instalar nada:

```r
stopifnot(requireNamespace("ggplot2", quietly=TRUE),
          requireNamespace("dplyr", quietly=TRUE))
stopifnot(packageVersion("ggplot2") >= "4.0.0",
          packageVersion("dplyr") >= "1.1.0")
sessionInfo()
```

## Validar os exemplos em inglês

A partir da raiz do repositório, com Python e `Rscript` no PATH:

```shell
python 3-Data-Visualization/tests/validate_r.py
```

O executor extrai apenas os blocos R dos quatro ficheiros README das lições em inglês, executa cada sequência num processo **novo** `Rscript --vanilla` , apresenta os objetos ggplot num PDF e verifica os totais dos conjuntos de dados e a agregação. Nunca executa blocos de instalação da shell nem conteúdo localizado. Os scripts, PDFs e registos são escritos em/; nenhum notebook de origem ou ilustração é substituído. `3-Data-Visualization/artifacts/r`; nenhum notebook de origem ou ilustração é substituído.

A ausência do ambiente de execução R ou de um pacote é uma **falha no controlo de validação**, e não uma aprovação. Execute este comando numa máquina com R para verificar as suas alterações; os testes de notebooks Python ou de JavaScript não validam R. Consulte o [registo de validação](../../VALIDATION.md) do repositório para distinguir a disponibilidade local do ambiente de execução das execuções de CI de R concluídas.

## Prática e resultados esperados

- [09: Quantidades](09-visualization-quantities/README.md): 443 registos de espécies de aves; as contagens por categoria totalizam 443. Preserve na origem as observações suspeitas de envergadura.
- [10: Distribuições](10-visualization-distributions/README.md): 193 registos de espécies no subconjunto de 1–60 g; intervalos partilhados e rótulos de contagem rigorosos.
- [11: Proporções](11-visualization-proportions/README.md): 8,124 observações de cogumelos; 4,208 comestíveis e 3,916 venenosos. Um gráfico waffle de 1,000 peças utiliza arredondamento explícito.
- [12: Relações](12-visualization-relationships/README.md): 626 observações de mel por estado/e ano; os totais e o rendimento ponderado pelo número de colónias são distintos do preço médio estadual não ponderado.
- [13: Visualizações significativas](13-meaningful-vizualizations/README.md): exercício e trabalho de projeto de grafos partilhados.

Os trabalhos são da responsabilidade dos alunos. A atividade de Excel consiste numa análise manual de gráficos; executar estas verificações não a conclui.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->