# Pequeno estudo sobre diabetes

Nesta tarefa, vamos trabalhar com um pequeno conjunto de dados de doentes com diabetes retirado de [aqui](https://www4.stat.ncsu.edu/~boos/var.select/diabetes.html).

|   | AGE | SEX | BMI | BP | S1 | S2 | S3 | S4 | S5 | S6 | Y  |
|---|-----|-----|-----|----|----|----|----|----|----|----|----|
| 0 | 59 | 2 | 32.1 | 101. | 157 | 93.2 | 38.0 | 4. | 4.8598 | 87 | 151 |
| 1 | 48 | 1 | 21.6 | 87.0 | 183 | 103.2 | 70. | 3. | 3.8918 | 69 | 75 |
| 2 | 72 | 2 | 30.5 | 93.0 | 156 | 93.6 | 41.0 | 4.0 | 4. | 85 | 141 |
| ... | ... | ... | ... | ...| ...| ...| ...| ...| ...| ...| ... |

## Instruções

* Abra o [bloco de notas da tarefa](assignment.ipynb) num ambiente Jupyter Notebook
* Conclua todas as tarefas indicadas no bloco de notas, nomeadamente:
   * [ ] Calcule os valores médios e a variância de todos os valores
   * [ ] Crie diagramas de caixa para BMI, BP e Y por categoria SEX registada; não infira a identidade de género a partir deste código
   * [ ] Qual é a distribuição das variáveis Age, Sex, BMI e Y?
   * [ ] Teste a correlação entre as diferentes variáveis e a progressão da doença (Y)
   * [ ] Utilize um teste de Welch bilateral para comparar a média de Y entre as duas categorias SEX registadas; indique a estatística, o valor de p e as limitações

Execute a partir deste diretório da lição usando o ambiente Python da raiz. O conjunto de dados incluído tem **442 linhas e 11 colunas**. Y é uma medida quantitativa da progressão da doença ao fim de um ano. SEX é categórica, apesar da sua codificação numérica, pelo que a sua média aritmética não representa uma quantidade física significativa. S5 corresponde ao logaritmo dos triglicéridos séricos e S6 à glicemia.

## Resultado de referência

O [bloco de notas da solução](solution/assignment.ipynb) é executado a partir do seu `solution` diretório. BMI e S5 apresentam as maiores correlações positivas com Y entre as características. O teste de Welch devolve aproximadamente `p = 0.3674`: com um limiar predefinido de 0,05, isto constitui evidência insuficiente de que as médias de Y sejam diferentes, não prova que sejam iguais nem constitui evidência de causalidade. Os histogramas, por si só, não provam que os dados sigam uma determinada família de distribuições. Este exercício observacional histórico não constitui aconselhamento clínico.
   
## Critérios de avaliação

Excelente | Adequado | Precisa de melhorar
--- | --- | -- |
Todas as tarefas obrigatórias estão concluídas, ilustradas graficamente e explicadas | A maioria das tarefas está concluída; faltam explicações ou conclusões retiradas dos gráficos e/ou dos valores obtidos | Apenas estão concluídas tarefas básicas, como o cálculo da média/da variância e a criação de gráficos básicos; não são apresentadas conclusões com base nos dados

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->