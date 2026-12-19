# Explorando respostas

Esta é uma continuação da [atividade](../14-Introduction/assignment.md), na qual demos uma breve olhada no conjunto de dados. Agora vamos examinar os dados mais a fundo.

Mais uma vez, a pergunta que o cliente quer responder é: **Os passageiros de táxi amarelo em Nova York dão gorjetas maiores aos motoristas no inverno ou no verão?**

Sua equipe está na etapa de [Análise](README.md) do Ciclo de Vida da Ciência de Dados, na qual você é responsável por realizar uma análise exploratória dos dados do conjunto. Você recebeu um notebook e um conjunto de dados com 200 corridas de táxi de janeiro e julho de 2019.

## Instruções

Neste diretório há um [notebook](assignment.ipynb) e dados da [Comissão de Táxis e Limusines](https://docs.microsoft.com/en-us/azure/open-datasets/dataset-taxi-yellow?tabs=azureml-opendatasets). Consulte o [dicionário do conjunto de dados](https://www1.nyc.gov/assets/tlc/downloads/pdf/data_dictionary_trip_records_yellow.pdf) e o [guia do usuário](https://www1.nyc.gov/assets/tlc/downloads/pdf/trip_record_user_guide.pdf) para obter mais informações sobre os dados.


Use algumas das técnicas desta lição para fazer sua própria análise exploratória de dados no notebook (adicione células se quiser) e responda às seguintes perguntas:

- Que outros fatores presentes nos dados poderiam afetar o valor da gorjeta?
- Quais colunas provavelmente não serão necessárias para responder às perguntas do cliente?
- Com base no que foi apresentado até agora, os dados parecem fornecer alguma evidência de comportamento sazonal nas gorjetas?


## Rubrica

| Critério | Exemplar | Adequado | Precisa melhorar |
| --- | --- | --- | --- |
| Análise reproduzível | O notebook é executado a partir deste diretório; verifica as 200 linhas, as datas, os valores ausentes e as unidades, e documenta qualquer filtragem. | O código é executado e inclui resumos básicos. | Não é possível reproduzir os resultados ou os filtros não são explicados. |
| Comparações | Compara janeiro e julho usando resumos e um gráfico identificado; diferencia o valor da gorjeta da porcentagem da gorjeta e trata explicitamente as tarifas zero. | Faz uma comparação identificada com um resumo adequado. | Compara quantidades incompatíveis ou não esclarece as unidades. |
| Viés e fatores de confusão | Discute o tipo de pagamento (gorjetas em dinheiro não são registradas), as tarifas/a duração das viagens e a amostra pequena e não representativa. | Explica pelo menos um fator de confusão relevante ou uma limitação da amostragem. | Trata a correlação como prova de que a estação do ano causa diferenças nas gorjetas. |
| Resposta | Responde às três perguntas com evidências e reconhece a incerteza; “evidências insuficientes” é uma resposta aceitável. | Responde às perguntas com algumas evidências. | Força uma conclusão de inverno/ou de verão sem embasamento. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->