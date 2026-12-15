# O ciclo de vida da ciência de dados: análiseyzing

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/pt-BR/15-Analyzing.b501f3dbdc958f6f.webp)|
|:---:|
| Ciclo de vida da ciência de dados: analisando - _Esquema de [@nitya](https://twitter.com/nitya)_ |

## [Questionário pré-aula](https://ff-quizzes.netlify.app/en/ds/quiz/28)

## Objetivos de aprendizagem e pré-requisitos

Use o ambiente Python do curso e inicie o notebook no diretório
desta aula. Com base nas aulas 7 e 14, você vai resumir, amostrar e
consultar dados; identificar inconsistências; e explicar por que padrões não
estabelecem, por si só, causalidade nem representatividade.

A etapa de análise no ciclo de vida dos dados investiga se os dados disponíveis podem ajudar a responder a uma pergunta. Ela pode revelar que são necessárias evidências adicionais ou diferentes. Essa etapa também pode avaliar se um modelo aborda o problema pretendido. Esta aula se concentra na Análise Exploratória de Dados (EDA): técnicas para descobrir características, relações e limitações antes da modelagem.

 Vamos usar um conjunto de dados de exemplo do [Kaggle](https://www.kaggle.com/balaka18/email-spam-classification-dataset-csv/version/1) para mostrar como isso pode ser aplicado com Python e a biblioteca Pandas. Esse conjunto de dados contém a contagem de algumas palavras comuns encontradas em e-mails, cujas fontes são anônimas. Use o [notebook](notebook.ipynb) neste diretório para acompanhar.

## Análise exploratória de dados

A etapa de captura do ciclo de vida é quando os dados são obtidos e os problemas e as perguntas são definidos, mas como sabemos se os dados podem ajudar a alcançar o resultado desejado? 
Lembre-se de que, ao obter os dados, um cientista de dados pode fazer as seguintes perguntas:

-   Tenho dados suficientes para resolver este problema?
-   A qualidade dos dados é aceitável para este problema?
-   Se eu descobrir informações adicionais por meio desses dados, devemos considerar mudar ou redefinir os objetivos?
A análise exploratória de dados é o processo de conhecer os dados e pode ser usada para responder a essas perguntas, além de identificar os desafios de trabalhar com o conjunto de dados. Vamos nos concentrar em algumas das técnicas usadas para isso.

## Perfilamento de dados, estatísticas descritivas e Pandas

Como avaliamos se temos dados suficientes para resolver este problema? O perfilamento de dados pode resumir e reunir informações gerais sobre nosso conjunto de dados usando técnicas de estatística descritiva. O perfilamento de dados nos ajuda a entender o que está disponível, e as estatísticas descritivas nos ajudam a entender quantos itens estão disponíveis. 

Nas aulas anteriores, usamos o [`describe()` método](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.describe.html) para resumir colunas numéricas. Ele informa as contagens de valores não ausentes, os valores mínimo e máximo, as médias, os desvios padrão e os quantis. Esses resumos ajudam a inspecionar a cobertura e os valores incomuns, mas não demonstram, por si só, que os dados são suficientes ou representativos.

## Amostragem e consulta

Explorar tudo em um conjunto de dados grande pode levar muito tempo. Uma amostra é uma seleção menor que nos ajuda a inspecionar os dados. Uma amostra maior e bem planejada pode reduzir a incerteza aleatória, mas o tamanho, por si só, não corrige o viés de seleção. Para generalizar para uma população, é preciso entender como as observações foram selecionadas. O notebook usa `random_state=42` para que a inspeção de dez linhas possa ser repetida; isso não torna representativa a fonte de e-mails subjacente.
O Pandas tem a [`sample()` função na biblioteca](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.sample.html) à qual você pode passar um argumento indicando quantas amostras aleatórias deseja obter e usar. 

Consultar os dados de forma geral pode ajudar a responder a perguntas e hipóteses gerais que você tenha. Ao contrário da amostragem, as consultas permitem controlar e focar em partes específicas dos dados sobre as quais você tem dúvidas. 
O [`query()` método](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.query.html) filtra **linhas** usando uma condição. No notebook, `email_df.query("the < to")` seleciona e-mails que contêm mais ocorrências de “to” do que de “the”. A seleção de colunas é uma operação separada, como `email_df[["the", "to"]]`.

## Explorando com visualizações

Você não precisa esperar até que os dados estejam completamente limpos e analisados para começar a criar visualizações. Na verdade, uma representação visual durante a exploração pode ajudar a identificar padrões, relações e problemas nos dados. Além disso, as visualizações são um meio de comunicação com quem não está envolvido no gerenciamento dos dados e podem ser uma oportunidade de compartilhar e esclarecer outras perguntas que não foram abordadas na etapa de captura. Consulte a [seção sobre visualizações](../../3-Data-Visualization/README.md) para saber mais sobre algumas formas populares de explorar os dados visualmente.

## Explorando para identificar inconsistências

Todos os tópicos desta aula podem ajudar a identificar valores ausentes ou inconsistentes, mas o Pandas oferece funções para verificar alguns deles. [isna() ou isnull()](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.isna.html) permitem verificar valores ausentes. Um aspecto importante ao explorar esses valores nos dados é investigar por que eles ficaram assim. Isso pode ajudar você a decidir quais [ações tomar para resolvê-los](../../2-Working-With-Data/08-data-preparation/notebook.ipynb).

## [Questionário pós-aula](https://ff-quizzes.netlify.app/en/ds/quiz/29)

## Tarefa

[Explorando em busca de respostas](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->