# Lucros com refrigerantes

## Instruções

A [planilha da Coca-Cola Co.](../../../../2-Working-With-Data/06-non-relational/CocaColaCo.xlsx) está sem alguns cálculos. Primeiro, abra uma cópia separada no Excel ou LibreOffice Calc. Subtração básica e `AVERAGE` são compatíveis em ambos, embora a formatação possa variar. Mantenha as macros desativadas; este exercício não precisa delas.

Sua tarefa é:

1. Calcule os lucros brutos dos anos fiscais de 2015, 2016, 2017 e 2018
    - Lucro bruto = Receita operacional líquida - Custo dos produtos vendidos
1. Calcule a média de todos os lucros brutos. Tente fazer isso usando uma função.
    - Média = Soma dos lucros brutos dividida pelo número de anos fiscais (10)
    - Documentação da função [AVERAGE](https://support.microsoft.com/en-us/office/average-function-047bac88-d466-426c-a32b-8f33eb960cf6)

[Crédito da fonte de dados: Yiyi Wang](https://www.kaggle.com/yiyiwang0826/cocacola-excel)

## Critérios de avaliação

Excelente | Adequado | Precisa melhorar
--- | --- | -- |
Todos os quatro lucros ausentes usam fórmulas, a média de dez anos referencia dez lucros numéricos e um resultado é verificado de forma independente | Lucros e média corretos, mas faltam fórmulas ou uma verificação independente | Anos ausentes, subtração incorreta ou média calculada com o intervalo errado |

## Método de referência

Para cada coluna de ano fiscal, insira `=<revenue cell>-<cost cell>` na linha de Lucro bruto e, em seguida, preencha as quatro colunas dos anos ausentes. Use `=AVERAGE(<ten gross-profit cells>)` para o resumo e verifique se o intervalo contém dez números, e não rótulos ou células vazias. Selecione uma célula preenchida para verificar se as referências apontam para **o mesmo ano**. `SUM` dos dez lucros, dividida por 10, deve corresponder a `AVERAGE`.

Na pasta de trabalho incluída, insira `=I4-I5` em `I6` e preencha até `L6`. Lucros esperados (milhões de USD) são **26,812**, **25,398**, **22,155**, e **20,086**. Em `C8`, `=AVERAGE(C6:L6)` resulta em **25.061,2 milhões de USD**. Confira `=SUM(C6:L6)/10` de forma independente. Esses valores correspondem aos anos fiscais de 2009 a 2018, não às finanças atuais da empresa.

Salve uma cópia separada da pasta de trabalho preenchida e envie os quatro lucros, a média de dez anos, as referências das fórmulas e uma captura de tela ou exportação de texto acessível. Abrir o contêiner ZIP com sucesso não valida as fórmulas recalculadas.

Para verificações reproduzíveis por mantenedores, execute `python 2-Working-With-Data/tests/validate_spreadsheets.py` a partir da raiz do repositório com o LibreOffice Calc e o Poppler (`pdftotext` e `pdftoppm`) instalados. O processo conclui e recalcula cópias descartáveis, altera uma entrada de receita para verificar se os resultados dependentes são atualizados e verifica separadamente o exemplo de gráfico da lição 16. Os relatórios e artefatos renderizados ficam em `2-Working-With-Data/tests/artifacts/spreadsheets-*`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->