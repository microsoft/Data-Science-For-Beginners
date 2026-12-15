# Lucros da Soda

## Instruções

A [folha de cálculo da Coca Cola Co](../../../../2-Working-With-Data/06-non-relational/CocaColaCo.xlsx) não tem alguns cálculos. Primeiro, abra uma cópia separada no Excel ou no LibreOffice Calc. A subtração básica e `AVERAGE` são suportadas em ambos, embora a formatação possa ser diferente. Mantenha as macros desativadas; este exercício não precisa de nenhuma.

A sua tarefa é:

1. Calcular os lucros brutos dos exercícios de 2015, 2016, 2017 e 2018
    - Lucro bruto = receitas operacionais líquidas - custo das mercadorias vendidas
1. Calcular a média de todos os lucros brutos. Tente fazê-lo com uma função.
    - Média = soma dos lucros brutos dividida pelo número de exercícios financeiros (10)
    - Documentação da função [AVERAGE](https://support.microsoft.com/en-us/office/average-function-047bac88-d466-426c-a32b-8f33eb960cf6)

[Crédito da fonte de dados: Yiyi Wang](https://www.kaggle.com/yiyiwang0826/cocacola-excel)

## Critérios de avaliação

Excelente | Adequado | A melhorar
--- | --- | -- |
Os quatro lucros em falta usam fórmulas, a média de dez anos faz referência a dez valores numéricos de lucros e um resultado é verificado de forma independente | Lucros e média corretos, mas faltam fórmulas ou uma verificação independente | Anos em falta, subtração incorreta ou média calculada sobre o intervalo errado |

## Método de referência

Para cada coluna do ano fiscal, introduza `=<revenue cell>-<cost cell>` na linha do lucro bruto e, em seguida, preencha as quatro colunas dos anos em falta. Utilize `=AVERAGE(<ten gross-profit cells>)` para o resumo e confirme que o intervalo contém dez números, e não rótulos ou células vazias. Selecione uma célula preenchida para verificar se as referências apontam para **o mesmo ano**. `SUM` dos dez lucros, dividida por 10, deverá corresponder a `AVERAGE`.

No livro de cálculo incluído, introduza `=I4-I5` em `I6` e preencha até `L6`. Lucros esperados (milhões de USD) são **26,812**, **25,398**, **22,155**, e **20,086**. Em `C8`, `=AVERAGE(C6:L6)` dá **25 061,2 milhões de USD**. Verifique `=SUM(C6:L6)/10` de forma independente. Estes valores dizem respeito aos exercícios de 2009–2018, não à situação financeira atual da empresa.

Guarde um livro de cálculo concluído separado e envie os quatro lucros, a média de dez anos, as referências das fórmulas e uma captura de ecrã ou exportação de texto acessível. Abrir o contentor ZIP com êxito não valida as fórmulas recalculadas.

Para verificações reproduzíveis por parte dos responsáveis pela manutenção, execute `python 2-Working-With-Data/tests/validate_spreadsheets.py` a partir da raiz do repositório, com o LibreOffice Calc e o Poppler (`pdftotext` e `pdftoppm`) instalados. O processo conclui e recalcula cópias descartáveis, altera um valor de receitas para verificar se os resultados dependentes são atualizados e verifica separadamente o exemplo de gráfico da lição 16. Os relatórios e artefactos renderizados são guardados em `2-Working-With-Data/tests/artifacts/spreadsheets-*`. Esta verificação do Calc em modo headless não garante compatibilidade com a interface do Excel nem preenche o livro de cálculo original do aluno.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->