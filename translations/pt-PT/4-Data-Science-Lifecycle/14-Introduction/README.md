# Introdução à Ciência de Dados Lifecycle

|![ Sketchnotpor [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/pt-PT/14-DataScience-Lifecycle.2c9f277e4d69fbaa.webp)|
|:---:|
| Introdução ao ciclo de vida da Ciência de Dados - _Esquema de notas por [@nitya](https://twitter.com/nitya)_ |

## [Questionário pré-aula](https://ff-quizzes.netlify.app/en/ds/quiz/26)

## Objetivos de aprendizagem e pré-requisitos

Com base nas aulas 1–8: distinga as decisões de captura, processamento e manutenção;
coloque perguntas mensuráveis às partes interessadas; e avalie se um conjunto de dados lhes dá resposta.
A tarefa utiliza o ficheiro CSV de táxis incluído e o pandas básico da aula 7
(ou um programa de folhas de cálculo). Não precisa de uma conta na cloud.

Nesta fase, provavelmente já percebeu que a ciência de dados é um processo. Este processo pode ser dividido em 5 etapas:

- Captura
- Processamento
- Análise
- Comunicação
- Manutenção


Esta aula centra-se em 3 partes do ciclo de vida: captura, processamento e manutenção.

![Diagrama do ciclo de vida da ciência de dados](../../../../translated_images/pt-PT/data-science-lifecycle.a1e362637503c4fb.webp)
> Fotografia de [Berkeley School of Information](https://ischoolonline.berkeley.edu/data-science/what-is-data-science/)

## Captura

Antes de começar a tarefa, utilize o ambiente Python do curso e abra
`notebook.ipynb` com o diretório desta aula como diretório de trabalho. Não é necessária uma conta Azure
: o exemplo de dados de táxis já está incluído no repositório.

A primeira etapa do ciclo de vida é muito importante, uma vez que as etapas seguintes dependem dela. Na prática, combina duas etapas numa só: adquirir os dados e definir a finalidade e os problemas a resolver. 
Definir os objetivos do projeto exige um conhecimento mais aprofundado do problema ou da questão. Primeiro, precisamos de identificar e envolver as pessoas que precisam de resolver o seu problema. Podem ser partes interessadas numa empresa ou patrocinadores do projeto, que podem ajudar a identificar quem ou o que beneficiará do projeto, bem como o que precisam e porquê. Um objetivo bem definido deve ser mensurável e quantificável, para permitir definir um resultado aceitável. 

Perguntas que um cientista de dados poderá fazer:

-	Este problema já foi abordado anteriormente? O que foi descoberto?
-	A finalidade e o objetivo são compreendidos por todas as pessoas envolvidas?
-	Há ambiguidades e como podem ser reduzidas?
-	Quais são as restrições?
-	Qual poderá ser o aspeto do resultado final?
-	De que recursos ((tempo, pessoas, capacidade de computação)) dispomos?

Segue-se a identificação, a recolha e, por fim, a exploração dos dados necessários para atingir os objetivos definidos. Nesta etapa de aquisição, os cientistas de dados também têm de avaliar a quantidade e a qualidade dos dados. Isto exige alguma exploração dos dados para confirmar que os dados adquiridos permitirão alcançar o resultado pretendido.  

Perguntas que um cientista de dados poderá fazer sobre os dados:

-	Que dados já estão disponíveis?
-	A quem pertencem estes dados?
-	Que questões de privacidade se colocam? 
-	Tenho dados suficientes para resolver este problema?
-	Os dados têm uma qualidade aceitável para este problema?
-	Se descobrir informações adicionais através destes dados, devemos considerar alterar ou redefinir os objetivos?

## Processamento

A etapa de processamento do ciclo de vida centra-se na descoberta de padrões nos dados, bem como na modelação. Algumas técnicas utilizadas nesta etapa exigem métodos estatísticos para revelar os padrões. Normalmente, esta seria uma tarefa morosa para uma pessoa realizar com um conjunto de dados de grandes dimensões, pelo que se recorre aos computadores para executar o trabalho mais pesado e acelerar o processo. É também nesta etapa que a ciência de dados e a aprendizagem automática se cruzam. Como aprendeu na primeira aula, a aprendizagem automática consiste em criar modelos para compreender os dados. Os modelos representam as relações entre as variáveis dos dados e ajudam a prever resultados.

As técnicas habitualmente utilizadas nesta etapa são abordadas no currículo ML for Beginners. Siga as ligações para saber mais:

- [Classificação](https://github.com/microsoft/ML-For-Beginners/tree/main/4-Classification): organiza os dados em categorias para uma utilização mais eficiente.
- [Agrupamento](https://github.com/microsoft/ML-For-Beginners/tree/main/5-Clustering): agrupa os dados em grupos semelhantes.
- [Regressão](https://github.com/microsoft/ML-For-Beginners/tree/main/2-Regression): determina as relações entre variáveis para prever ou estimar valores.

## Manutenção

No diagrama do ciclo de vida, poderá ter reparado que a manutenção se situa entre a captura e o processamento. A manutenção é um processo contínuo de gestão, armazenamento e proteção dos dados ao longo do projeto e deve ser tida em conta durante todo o projeto. 

### Armazenamento de dados

As decisões sobre como e onde os dados são armazenados podem influenciar o custo do armazenamento, bem como a rapidez com que os dados podem ser acedidos. É pouco provável que estas decisões sejam tomadas apenas por um cientista de dados, mas este poderá ter de escolher como trabalhar com os dados com base na forma como estão armazenados.

Eis alguns aspetos dos sistemas modernos de armazenamento de dados que podem influenciar estas escolhas: 

**Instalações locais vs instalações externas vs cloud pública ou privada**

**Nas instalações locais** significa alojar e gerir os dados em infraestrutura localizada nas instalações da sua organização; **fora das instalações** significa alojá-los noutro local. Os fornecedores de cloud pública partilham a infraestrutura subjacente entre clientes, mantendo os seus recursos logicamente separados. Ainda assim, é necessário escolher regiões, controlos de acesso, definições de retenção e medidas de proteção de dados adequados; utilizar a cloud não elimina essas responsabilidades. Uma cloud privada serve uma única organização e pode estar alojada nas instalações ou fora delas. Irá explorar estas opções nas [aulas sobre cloud](../../5-Data-Science-In-Cloud/README.md).

**Dados frios vs dados quentes**

Ao treinar os seus modelos, poderá precisar de mais dados de treino. Quando estiver satisfeito com o seu modelo, continuarão a chegar mais dados para que este cumpra a sua finalidade. Em qualquer caso, o custo de armazenamento e acesso aos dados aumentará à medida que acumula mais dados. Separar os dados utilizados raramente, conhecidos como dados frios, dos dados acedidos frequentemente, conhecidos como dados quentes, pode ser uma opção de armazenamento mais económica através de serviços de hardware ou software. Se for necessário aceder aos dados frios, a sua recuperação poderá demorar um pouco mais do que a dos dados quentes.

### Gestão de dados

Ao trabalhar com dados, poderá descobrir que alguns têm de ser limpos recorrendo a algumas das técnicas abordadas na aula dedicada à [preparação de dados](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/2-Working-With-Data/08-data-preparation) para criar modelos precisos. Quando chegam novos dados, serão necessárias algumas das mesmas aplicações para manter uma qualidade consistente. Alguns projetos recorrem a uma ferramenta automatizada para limpar, agregar e comprimir os dados antes de os transferir para a localização final. O Azure Data Factory é um exemplo deste tipo de ferramenta.

### Proteção dos dados

Um dos principais objetivos da proteção dos dados é garantir que as pessoas que trabalham com eles controlam o que é recolhido e em que contexto é utilizado. Manter os dados seguros implica limitar o acesso a quem precisa dele, cumprir as leis e os regulamentos locais e respeitar as normas éticas, tal como abordado na [aula sobre ética](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/1-Introduction/02-ethics). 

Eis algumas medidas de segurança que uma equipa poderá adotar:

- Confirmar que todos os dados estão encriptados
- Informar os clientes sobre a forma como os seus dados são utilizados
- Retirar o acesso aos dados às pessoas que abandonaram o projeto 
- Permitir que apenas determinados membros do projeto alterem os dados


## 🚀 Desafio

Existem muitas versões do ciclo de vida da ciência de dados. Cada uma pode dar nomes diferentes às etapas e incluir um número diferente de etapas, mas todas contêm os mesmos processos mencionados nesta aula.

Explore o [ciclo de vida do Team Data Science Process](https://docs.microsoft.com/en-us/azure/architecture/data-science-process/lifecycle) e o [processo padrão interindustrial para a prospeção de dados](https://www.datascience-pm.com/crisp-dm-2/). Indique 3 semelhanças e diferenças entre os dois.

|Team Data Science Process (TDSP)|Processo padrão interindustrial para a prospeção de dados (CRISP-DM)|
|--|--|
|![Ciclo de vida da ciência de dados](../../../../translated_images/pt-PT/tdsp-lifecycle2.e19029d598e2e73d.webp) | ![Imagem da Data Science Process Alliance](../../../../translated_images/pt-PT/CRISP-DM.8bad2b4c66e62aa7.webp) |
| Imagem de [Microsoft](https://learn.microsoft.com/azure/architecture/data-science-process/lifecycle) | Imagem de [Data Science Process Alliance](https://www.datascience-pm.com/crisp-dm-2/) |

## [Questionário pós-aula](https://ff-quizzes.netlify.app/en/ds/quiz/27)

## Revisão e estudo autónomo

A aplicação do ciclo de vida da ciência de dados envolve várias funções e tarefas, algumas das quais podem centrar-se em partes específicas de cada etapa. O Team Data Science Process disponibiliza alguns recursos que explicam os tipos de funções e tarefas que alguém poderá desempenhar num projeto.

* [Funções e tarefas do Team Data Science Process](https://docs.microsoft.com/en-us/azure/architecture/data-science-process/roles-tasks)
* [Executar tarefas de ciência de dados: exploração, modelação e implementação](https://docs.microsoft.com/en-us/azure/architecture/data-science-process/execute-data-science-tasks)

## Tarefa

[Avaliar um conjunto de dados](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->