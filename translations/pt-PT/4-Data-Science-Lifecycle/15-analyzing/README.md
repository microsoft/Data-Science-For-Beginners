# O ciclo de vida da ciência de dados: análiseyzing

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/pt-PT/15-Analyzing.b501f3dbdc958f6f.webp)|
|:---:|
| Ciclo de vida da ciência de dados: análise - _Esquema de [@nitya](https://twitter.com/nitya)_ |

## [Questionário pré-aula](https://ff-quizzes.netlify.app/en/ds/quiz/28)

## Objetivos de aprendizagem e pré-requisitos

Utilize o ambiente Python do curso e inicie o notebook nesta lição
diretório. Com base nas lições 7 e 14, irá resumir, recolher amostras e
consultar dados; identificar inconsistências; e explicar por que razão os padrões não
estabelecem, por si só, causalidade nem representatividade.

A análise no ciclo de vida dos dados investiga se os dados disponíveis podem ajudar a responder a uma pergunta. Pode revelar que são necessárias mais evidências ou evidências diferentes. Esta etapa também pode avaliar se um modelo aborda o problema pretendido. Esta lição centra-se na Análise Exploratória de Dados (AED): técnicas para descobrir características, relações e limitações antes da modelação.

 Vamos utilizar um conjunto de dados de exemplo do [Kaggle](https://www.kaggle.com/balaka18/email-spam-classification-dataset-csv/version/1) para mostrar como isto pode ser aplicado com Python e a biblioteca Pandas. Este conjunto de dados contém uma contagem de algumas palavras comuns encontradas em mensagens de correio eletrónico; as fontes destas mensagens são anónimas. Utilize o [notebook](notebook.ipynb) neste diretório para acompanhar.

## Análise Exploratória de Dados

Na fase de recolha do ciclo de vida, os dados são adquiridos e definem-se os problemas e as perguntas em causa, mas como sabemos se os dados podem contribuir para o resultado final? 
Lembre-se de que, ao adquirir os dados, um cientista de dados pode fazer as seguintes perguntas:

-   Tenho dados suficientes para resolver este problema?
-   Os dados têm qualidade aceitável para este problema?
-   Se descobrir informações adicionais através destes dados, devemos considerar alterar ou redefinir os objetivos?
A Análise Exploratória de Dados é o processo de conhecer os dados. Pode ser utilizada para responder a estas perguntas e também para identificar os desafios de trabalhar com o conjunto de dados. Vamos analisar algumas das técnicas utilizadas para o conseguir.

## Criação de perfis de dados, estatística descritiva e Pandas

Como avaliamos se temos dados suficientes para resolver este problema? A criação de perfis de dados pode resumir e reunir algumas informações gerais sobre o nosso conjunto de dados através de técnicas de estatística descritiva. A criação de perfis de dados ajuda-nos a perceber o que está disponível, e a estatística descritiva ajuda-nos a perceber quantos elementos estão disponíveis. 

Nas lições anteriores, utilizámos o método [`describe()` method](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.describe.html) do pandas para resumir colunas numéricas. Este apresenta contagens de valores não omissos, valores mínimos e máximos, médias, desvios-padrão e quantis. Estes resumos ajudam a inspecionar a cobertura e os valores invulgares, mas não demonstram, por si só, que os dados são suficientes ou representativos.

## Amostragem e consulta

Explorar um conjunto de dados de grandes dimensões pode consumir muito tempo. Uma amostra é uma seleção mais pequena que nos ajuda a inspecionar os dados. Uma amostra maior e bem concebida pode reduzir a incerteza aleatória, mas a dimensão, por si só, não corrige o enviesamento de seleção. Para generalizar a uma população, é necessário compreender como foram selecionadas as observações. O notebook utiliza `random_state=42` para que a sua inspeção de dez linhas possa ser repetida; isto não torna representativa a fonte subjacente das mensagens de correio eletrónico.
O Pandas tem a função [`sample()` function in its library](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.sample.html) na sua biblioteca, à qual pode passar um argumento que indica quantas amostras aleatórias pretende obter e utilizar. 

A consulta geral dos dados pode ajudar a responder a algumas perguntas gerais e a testar algumas teorias. Ao contrário da amostragem, as consultas permitem controlar e centrar a análise em partes específicas dos dados sobre as quais tem dúvidas. 
O [`query()` method](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.query.html) filtra **linhas** com base numa condição. No notebook, `email_df.query("the < to")` seleciona as mensagens de correio eletrónico que contêm mais ocorrências de «to» do que de «the». A seleção de colunas é uma operação distinta, como `email_df[["the", "to"]]`.

## Explorar através de visualizações

Não precisa de esperar até os dados estarem totalmente limpos e analisados para começar a criar visualizações. Na verdade, uma representação visual durante a exploração pode ajudar a identificar padrões, relações e problemas nos dados. Além disso, as visualizações permitem comunicar com pessoas que não estão envolvidas na gestão dos dados e podem ser uma oportunidade para partilhar e esclarecer outras perguntas que não foram abordadas na fase de recolha. Consulte a [secção sobre visualizações](../../3-Data-Visualization/README.md) para saber mais sobre algumas formas populares de explorar os dados visualmente.

## Explorar para identificar inconsistências

Todos os tópicos desta lição podem ajudar a identificar valores omissos ou inconsistentes, mas o pandas disponibiliza funções para verificar alguns deles. [isna() or isnull()](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.isna.html) podem verificar a existência de valores omissos. Um aspeto importante da exploração destes valores nos dados é investigar por que razão ficaram assim. Isto pode ajudar a decidir que [medidas tomar para os resolver](../../2-Working-With-Data/08-data-preparation/notebook.ipynb).

## [Questionário pós-aula](https://ff-quizzes.netlify.app/en/ds/quiz/29)

## Trabalho de casa

[Explorar para encontrar respostas](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->