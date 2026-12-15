# Avaliação de um conjunto de dados

Um cliente pediu à sua equipa que investigasse os hábitos de despesa sazonais dos passageiros de táxi em Nova Iorque.

Pretendem saber: **Os passageiros dos táxis amarelos de Nova Iorque dão mais gorjeta aos motoristas no inverno ou no verão?**

A sua equipa está na fase de [Captura](README.md#capturing) do Ciclo de Vida da Ciência de Dados e é responsável por tratar o conjunto de dados. Foi-lhe fornecido um notebook e [dados](../../../../data/taxi.csv) para explorar.

Neste diretório encontra-se um [notebook](notebook.ipynb) que utiliza Python para carregar dados de viagens de táxis amarelos da [Comissão de Táxis e Limusinas de Nova Iorque](https://learn.microsoft.com/azure/open-datasets/dataset-taxi-yellow).
Também pode abrir o ficheiro de dados dos táxis num editor de texto ou num programa de folhas de cálculo, como o Excel.

## Instruções

- Avalie se os dados deste conjunto de dados podem ajudar a responder à pergunta.
- Explore o catálogo [NYC Open Data](https://data.cityofnewyork.us/browse). Identifique um conjunto de dados adicional que possa ajudar a responder à pergunta do cliente.
- Escreva três perguntas que faria ao cliente para clarificar o problema.

Consulte o [dicionário de dados](https://www.nyc.gov/assets/tlc/downloads/pdf/data_dictionary_trip_records_yellow.pdf) e o [guia do utilizador](https://www.nyc.gov/assets/tlc/downloads/pdf/trip_record_user_guide.pdf) para obter mais informações.

## Grelha de avaliação

| Critério | Excelente | Adequado | A melhorar |
| --- | --- | --- | --- |
| Adequação dos dados | Verifica as datas, as unidades, os valores em falta e a amostra de 200 linhas; distingue esta amostra do conjunto de todas as viagens de Nova Iorque. Explica que as gorjetas registadas não incluem as pagas em numerário. | Verifica as datas e as colunas relevantes; identifica pelo menos uma limitação. | Assume que a amostra representa todas as viagens sem o verificar. |
| Evidência adicional | Indica um conjunto de dados adicional e explica as respetivas chaves de junção, cobertura e como ajudaria a responder à pergunta. | Identifica um conjunto de dados relevante e a sua finalidade. | Não indica uma fonte ou não estabelece uma ligação à pergunta. |
| Perguntas às partes interessadas | Faz três perguntas distintas que abordam o significado de «mais» (em quantidade ou percentagem), população/período de tempo e decisão pretendida. | Faz três perguntas relevantes, algumas das quais se sobrepõem. | Faz menos de três perguntas relevantes. |
| Conclusão | Justifica se são necessárias mais evidências, sem afirmar que existe um efeito sazonal causal. | Apresenta uma conclusão que inclui uma limitação. | Aponta uma estação como vencedora sem fundamento. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->