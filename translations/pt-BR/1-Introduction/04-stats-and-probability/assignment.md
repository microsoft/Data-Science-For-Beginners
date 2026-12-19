# Pequeno estudo sobre diabetes

Nesta tarefa, trabalharemos com um pequeno conjunto de dados de pacientes com diabetes obtido de [aqui](https://www4.stat.ncsu.edu/~boos/var.select/diabetes.html).

|   | AGE | SEX | BMI | BP | S1 | S2 | S3 | S4 | S5 | S6 | Y  |
|---|-----|-----|-----|----|----|----|----|----|----|----|----|
| 0 | 59 | 2 | 32.1 | 101. | 157 | 93.2 | 38.0 | 4. | 4.8598 | 87 | 151 |
| 1 | 48 | 1 | 21.6 | 87.0 | 183 | 103.2 | 70. | 3. | 3.8918 | 69 | 75 |
| 2 | 72 | 2 | 30.5 | 93.0 | 156 | 93.6 | 41.0 | 4.0 | 4. | 85 | 141 |
| ... | ... | ... | ... | ...| ...| ...| ...| ...| ...| ...| ... |

## Instruções

* Abra o [notebook da tarefa](assignment.ipynb) em um ambiente de notebook Jupyter
* Conclua todas as tarefas listadas no notebook, a saber:
   * [ ] Calcule as médias e as variâncias de todos os valores
   * [ ] Trace boxplots de BMI, BP e Y por categoria SEX registrada; não infira a identidade de gênero a partir deste código
   * [ ] Qual é a distribuição das variáveis Age, Sex, BMI e Y?
   * [ ] Teste a correlação entre diferentes variáveis e a progressão da doença (Y)
   * [ ] Use um teste de Welch bilateral para comparar a média de Y entre as duas categorias SEX registradas; informe a estatística, o valor-p e as limitações

Execute a partir deste diretório da aula usando o ambiente Python raiz. O conjunto de dados incluído tem **442 linhas e 11 colunas**. Y é uma medida quantitativa da progressão da doença após um ano. SEX é categórica, apesar de sua codificação numérica, portanto sua média aritmética não representa uma quantidade física significativa. S5 é o logaritmo dos triglicerídeos séricos e S6 é a glicemia.

## Resultado de referência

O [notebook da solução](solution/assignment.ipynb) é executado a partir do seu `solution` diretório. BMI e S5 têm as maiores correlações positivas com Y entre as características. O teste de Welch retorna aproximadamente `p = 0.3674`: com um limiar de 0,05 pré-selecionado, isso não constitui evidência suficiente de diferença entre as médias de Y, mas não prova que as médias sejam iguais nem representa evidência de causalidade. Histogramas, por si só, não comprovam uma família de distribuições. Este exercício observacional histórico não é aconselhamento clínico.
   
## Critérios de avaliação

Excelente | Adequado | Precisa melhorar
--- | --- | -- |
Todas as tarefas exigidas estão concluídas, ilustradas graficamente e explicadas | A maioria das tarefas está concluída, mas faltam explicações ou conclusões dos gráficos e/dos valores obtidos | Somente tarefas básicas, como o cálculo da média/variância e gráficos básicos estão concluídos; não são apresentadas conclusões com base nos dados

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->