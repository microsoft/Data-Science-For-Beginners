# Explorar em busca de respostas

Esta é uma continuação do trabalho pedido na lição anterior, a [tarefa](../14-Introduction/assignment.md), em que analisámos brevemente o conjunto de dados. Agora vamos analisá-lo com mais detalhe.

Mais uma vez, a pergunta a que o cliente quer obter resposta é: **Os passageiros de táxis amarelos na cidade de Nova Iorque dão mais gorjeta aos motoristas no inverno ou no verão?**

A sua equipa encontra-se na fase de [Análise](README.md) do ciclo de vida da ciência de dados, na qual é responsável por realizar uma análise exploratória dos dados do conjunto de dados. Foi-lhe disponibilizado um notebook e um conjunto de dados com 200 viagens de táxi de janeiro e julho de 2019.

## Instruções

Neste diretório encontra-se um [notebook](assignment.ipynb) e dados da [Comissão de Táxis e Limusinas](https://docs.microsoft.com/en-us/azure/open-datasets/dataset-taxi-yellow?tabs=azureml-opendatasets). Consulte o [dicionário do conjunto de dados](https://www1.nyc.gov/assets/tlc/downloads/pdf/data_dictionary_trip_records_yellow.pdf) e o [guia do utilizador](https://www1.nyc.gov/assets/tlc/downloads/pdf/trip_record_user_guide.pdf) para obter mais informações sobre os dados.


Utilize algumas das técnicas desta lição para fazer a sua própria análise exploratória dos dados no notebook (adicione células, se quiser) e responda às seguintes perguntas:

- Que outros fatores presentes nos dados poderão influenciar o valor da gorjeta?
- Que colunas provavelmente não serão necessárias para responder às perguntas do cliente?
- Com base no que foi fornecido até agora, os dados parecem fornecer alguma evidência de um comportamento sazonal relativamente às gorjetas?


## Grelha de avaliação

| Critério | Excelente | Adequado | A melhorar |
| --- | --- | --- | --- |
| Análise reproduzível | O notebook é executado a partir deste diretório; verifica as 200 linhas, as datas, os valores em falta e as unidades, e documenta qualquer filtragem. | O código é executado e inclui resumos básicos. | Não é possível reproduzir os resultados ou os filtros não são explicados. |
| Comparações | Compara janeiro e julho com resumos e um gráfico identificado; distingue o valor da gorjeta da percentagem da gorjeta e trata explicitamente as tarifas iguais a zero. | Faz uma comparação identificada com um resumo adequado. | Compara valores incompatíveis ou não esclarece as unidades. |
| Viés e fatores de confundimento | Aborda o tipo de pagamento (as gorjetas em numerário não são registadas), as tarifas/, a duração das viagens e a amostra pequena e não representativa. | Explica pelo menos um fator de confundimento relevante ou uma limitação da amostragem. | Trata a correlação como prova de que a estação do ano causa diferenças nas gorjetas. |
| Resposta | Responde às três perguntas com evidências e reconhece a incerteza; «evidência insuficiente» é uma resposta aceitável. | Responde às perguntas com algumas evidências. | Impõe uma conclusão de que o inverno ou o/verão é a estação com mais gorjetas, sem apresentar provas. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->