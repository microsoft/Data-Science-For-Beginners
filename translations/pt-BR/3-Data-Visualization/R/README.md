# Visualizações com R

As alternativas em R em inglês abrangem as aulas 09–12 com os mesmos conjuntos de dados incluídos na trilha de Python. A aula 13 usa o [projeto compartilhado de rede em JavaScript](../13-meaningful-visualizations/README.md), não um aplicativo R separado.

Prepare uma instalação do R atualmente compatível com **ggplot2 4.0 ou mais recente** e **dplyr 1.1 ou mais recente** antes de começar. Use o processo de pacotes do espelho CRAN aprovado pela sua organização/; os exemplos de análise nunca instalam pacotes nem baixam dados. Você não precisa de tidyverse, lubridate, colorspace, webr nem waffle para estes exemplos.

## Executar uma aula

Defina o diretório de trabalho do R como o diretório que contém o README daquela aula (por exemplo `3-Data-Visualization/R/09-visualization-quantities`). Execute seus `r` blocos de código em ordem em uma sessão nova do R. Caminhos de dados como `../../../data/birds.csv` são relativos a esse diretório. As imagens de ilustração existentes são históricas; o código define os rótulos, a agregação e a semântica dos gráficos atuais.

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

O executor extrai somente os blocos R dos quatro READMEs das aulas em inglês e executa cada sequência em um processo **novo** `Rscript --vanilla` , imprime os objetos ggplot em um PDF e verifica os totais e a agregação dos conjuntos de dados. Ele nunca executa blocos de instalação do shell nem conteúdo localizado. Scripts, PDFs e logs são gravados em diretórios ignorados/; nenhum notebook de origem nem ilustração é sobrescrito. `3-Data-Visualization/artifacts/r`A ausência de um runtime do R ou de um pacote é um

bloqueio de validação reprovado **, não uma aprovação. Execute este comando em uma máquina com R para verificar suas alterações; testes de notebooks Python ou de JavaScript não validam R. Consulte o**, registro de validação do repositório [para entender a diferença entre a disponibilidade do runtime local e as execuções de CI do R concluídas.](../../VALIDATION.md) Prática e resultados esperados

## 09: Quantidades

- [: 443 registros de espécies de aves; as contagens por categoria somam 443. Preserve na fonte as observações suspeitas de envergadura.](09-visualization-quantities/README.md)10: Distribuições
- [: 193 registros de espécies no subconjunto de 1–60 g; intervalos compartilhados e rótulos de contagem precisos.](10-visualization-distributions/README.md)11: Proporções
- [: 8.124 observações de cogumelos; 4.208 comestíveis e 3.916 venenosos. Um gráfico waffle de 1.000 blocos usa arredondamento explícito.](11-visualization-proportions/README.md)12: Relações
- [: 626 observações de mel por estado](12-visualization-relationships/README.md)ano: os totais e a produtividade ponderada pelo número de colmeias são distintos do preço médio estadual não ponderado./13: Visualizações significativas
- [: exercício e atividade compartilhados sobre grafos.](13-meaningful-vizualizations/README.md)As atividades continuam sendo trabalho do aluno. A atividade do Excel é um exercício manual de análise de gráficos; executar estas verificações não a conclui.

As atividades continuam sendo trabalho do aluno. A atividade do Excel é um exercício manual de análise de gráficos; executar estas verificações não a conclui.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->