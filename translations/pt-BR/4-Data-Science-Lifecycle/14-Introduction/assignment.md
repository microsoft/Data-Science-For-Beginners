# Avaliação de um conjunto de dados

Um cliente procurou sua equipe para pedir ajuda na investigação dos hábitos sazonais de gastos de um passageiro de táxi em Nova York.

Ele quer saber: **Os passageiros de táxis amarelos em Nova York dão mais gorjetas aos motoristas no inverno ou no verão?**

Sua equipe está na [etapa de captura](README.md#capturing) do Ciclo de Vida da Ciência de Dados, e você é responsável por lidar com o conjunto de dados. Foi fornecido a você um notebook e [dados](../../../../data/taxi.csv) para explorar.

Neste diretório há um [notebook](notebook.ipynb) que usa Python para carregar dados de viagens de táxis amarelos da [NYC Taxi & Limousine Commission](https://learn.microsoft.com/azure/open-datasets/dataset-taxi-yellow).
Você também pode abrir o arquivo de dados de táxi em um editor de texto ou software de planilha, como o Excel.

## Instruções

- Avalie se os dados deste conjunto de dados podem ajudar a responder à pergunta.
- Explore o catálogo [NYC Open Data](https://data.cityofnewyork.us/browse). Identifique um conjunto de dados adicional que possa ajudar a responder à pergunta do cliente.
- Escreva três perguntas que você faria ao cliente para esclarecer o problema.

Consulte o [dicionário de dados](https://www.nyc.gov/assets/tlc/downloads/pdf/data_dictionary_trip_records_yellow.pdf) e o [guia do usuário](https://www.nyc.gov/assets/tlc/downloads/pdf/trip_record_user_guide.pdf) para obter mais informações.

## Rubrica

| Critério | Excelente | Adequado | Precisa melhorar |
| --- | --- | --- | --- |
| Adequação dos dados | Verifica as datas, as unidades, os valores ausentes e a amostra de 200 linhas; diferencia essa amostra de todas as viagens em Nova York. Explica que as gorjetas registradas não incluem gorjetas em dinheiro. | Verifica as datas e as colunas relevantes; identifica pelo menos uma limitação. | Presume que a amostra representa todas as viagens sem verificar. |
| Evidências adicionais | Cita um conjunto de dados adicional e explica suas chaves de junção, abrangência e como ele ajudaria a responder à pergunta. | Identifica um conjunto de dados relevante e sua finalidade. | Não apresenta fonte ou não estabelece relação com a pergunta. |
| Perguntas às partes interessadas | Faz três perguntas distintas que abrangem o significado de “mais” (quantia ou porcentagem), população,/período e decisão pretendida. | Faz três perguntas relevantes, com alguma sobreposição. | Faz menos de três perguntas relevantes. |
| Conclusão | Justifica se são necessárias mais evidências sem afirmar que há um efeito sazonal causal. | Apresenta uma conclusão com uma ressalva. | Apresenta uma conclusão não fundamentada sobre qual estação é melhor. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->