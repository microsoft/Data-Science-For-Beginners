# Introdução à ciência de dados Lifecycle

|![ Sketchnote por [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/pt-BR/14-DataScience-Lifecycle.2c9f277e4d69fbaa.webp)|
|:---:|
| Introdução ao ciclo de vida da ciência de dados - _Esquema de [@nitya](https://twitter.com/nitya)_ |

## [Questionário pré-aula](https://ff-quizzes.netlify.app/en/ds/quiz/26)

## Objetivos de aprendizagem e pré-requisitos

Com base nas aulas 1 a 8: diferencie decisões de captura, processamento e manutenção;
faça perguntas mensuráveis às partes interessadas; e avalie se um conjunto de dados é adequado para
respondê-las. A atividade usa o arquivo CSV de táxis incluído e os conceitos básicos de pandas da aula 7
(ou um visualizador de planilhas). Você não precisa de uma conta na nuvem.

A esta altura, você provavelmente já percebeu que a ciência de dados é um processo. Esse processo pode ser dividido em cinco etapas:

- Captura
- Processamento
- Análise
- Comunicação
- Manutenção


Esta aula se concentra em três partes do ciclo de vida: captura, processamento e manutenção.

![Diagrama do ciclo de vida da ciência de dados](../../../../translated_images/pt-BR/data-science-lifecycle.a1e362637503c4fb.webp)
> Foto de [Berkeley School of Information](https://ischoolonline.berkeley.edu/data-science/what-is-data-science/)

## Captura

Antes de começar a atividade, use o ambiente Python do curso e abra
`notebook.ipynb` com o diretório desta aula definido como diretório de trabalho. Não é necessária uma conta do Azure
: o exemplo de dados de táxi já está incluído no repositório.

A primeira etapa do ciclo de vida é muito importante, pois as etapas seguintes dependem dela. Na prática, ela combina duas etapas em uma: obter os dados e definir o propósito e os problemas que precisam ser abordados. 
Definir os objetivos do projeto exige um entendimento mais profundo do problema ou da pergunta. Primeiro, precisamos identificar e envolver quem precisa ter seu problema resolvido. Essas pessoas podem ser partes interessadas de uma empresa ou patrocinadores do projeto, que podem ajudar a identificar quem ou o que se beneficiará com o projeto, além de explicar o que precisam e por quê. Um objetivo bem definido deve ser mensurável e quantificável, para que seja possível determinar um resultado aceitável. 

Perguntas que um cientista de dados pode fazer:

-	Esse problema já foi abordado antes? O que foi descoberto?
-	Todas as pessoas envolvidas entendem o propósito e o objetivo?
-	Há ambiguidades? Como podemos reduzi-las?
-	Quais são as restrições?
-	Como será, possivelmente, o resultado final?
-	De quantos recursos ((tempo, pessoas, recursos computacionais)) dispomos?

Em seguida, é preciso identificar, coletar e, por fim, explorar os dados necessários para alcançar os objetivos definidos. Nesta etapa de aquisição, os cientistas de dados também devem avaliar a quantidade e a qualidade dos dados. Isso exige explorar os dados para confirmar que o material obtido permitirá alcançar o resultado desejado.  

Perguntas que um cientista de dados pode fazer sobre os dados:

-	Quais dados já estão disponíveis para mim?
-	Quem é o proprietário desses dados?
-	Quais são as questões de privacidade? 
-	Tenho dados suficientes para resolver esse problema?
-	A qualidade dos dados é aceitável para este problema?
-	Se eu descobrir informações adicionais por meio desses dados, devemos considerar alterar ou redefinir os objetivos?

## Processamento

A etapa de processamento do ciclo de vida se concentra em descobrir padrões nos dados e também em criar modelos. Algumas técnicas usadas nessa etapa exigem métodos estatísticos para revelar os padrões. Em geral, essa seria uma tarefa trabalhosa para uma pessoa executar com um conjunto de dados grande, por isso os computadores fazem o trabalho pesado para acelerar o processo. É também nessa etapa que a ciência de dados e o aprendizado de máquina se encontram. Como você aprendeu na primeira aula, o aprendizado de máquina é o processo de criar modelos para compreender os dados. Os modelos representam as relações entre as variáveis nos dados e ajudam a prever resultados.

As técnicas comuns usadas nesta etapa são abordadas no currículo de ML para Iniciantes. Siga os links para saber mais:

- [Classificação](https://github.com/microsoft/ML-For-Beginners/tree/main/4-Classification): organizar os dados em categorias para usá-los com mais eficiência.
- [Agrupamento](https://github.com/microsoft/ML-For-Beginners/tree/main/5-Clustering): agrupar dados semelhantes.
- [Regressão](https://github.com/microsoft/ML-For-Beginners/tree/main/2-Regression): determinar as relações entre variáveis para prever ou estimar valores.

## Manutenção

No diagrama do ciclo de vida, você deve ter notado que a manutenção fica entre a captura e o processamento. A manutenção é um processo contínuo de gerenciamento, armazenamento e proteção dos dados durante todo o projeto e deve ser levada em consideração ao longo de todo o projeto. 

### Armazenamento de dados

As decisões sobre como e onde os dados são armazenados podem influenciar o custo do armazenamento e o desempenho, ou seja, a rapidez com que os dados podem ser acessados. É provável que essas decisões não sejam tomadas apenas por um cientista de dados, mas ele pode precisar escolher como trabalhar com os dados de acordo com a forma como estão armazenados.

Veja alguns aspectos dos sistemas modernos de armazenamento de dados que podem influenciar essas escolhas: 

**No local vs fora do local vs nuvem pública ou privada**

**No local** significa hospedar e gerenciar dados em uma infraestrutura localizada nas instalações da sua organização; **fora do local** significa hospedá-los em outro lugar. Os provedores de nuvem pública compartilham a infraestrutura subjacente entre clientes, mantendo seus recursos logicamente separados. Ainda é necessário escolher regiões adequadas, controles de acesso, configurações de retenção e medidas de proteção de dados; usar a nuvem não elimina essas responsabilidades. Uma nuvem privada atende a uma única organização e pode ser hospedada no local ou fora dele. Você explorará essas opções nas [aulas sobre nuvem](../../5-Data-Science-In-Cloud/README.md).

**Dados frios vs dados quentes**

Ao treinar seus modelos, talvez você precise de mais dados de treinamento. Quando estiver satisfeito com o modelo, mais dados continuarão chegando para que ele cumpra sua função. Em qualquer caso, o custo de armazenar e acessar os dados aumentará à medida que você acumular mais deles. Separar os dados usados raramente, chamados de dados frios, dos dados acessados com frequência, chamados de dados quentes, pode ser uma opção mais econômica de armazenamento, por meio de serviços de hardware ou software. Se for necessário acessar dados frios, a recuperação pode levar um pouco mais de tempo do que a de dados quentes.

### Gerenciamento de dados

Ao trabalhar com dados, você pode descobrir que alguns deles precisam ser limpos usando algumas das técnicas abordadas na aula sobre [preparação de dados](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/2-Working-With-Data/08-data-preparation) para criar modelos precisos. Quando chegam dados novos, algumas das mesmas ferramentas serão necessárias para manter a consistência da qualidade. Alguns projetos envolvem o uso de uma ferramenta automatizada para limpeza, agregação e compactação antes que os dados sejam movidos para o local definitivo. O Azure Data Factory é um exemplo desse tipo de ferramenta.

### Proteção dos dados

Um dos principais objetivos da proteção de dados é garantir que as pessoas que trabalham com eles tenham controle sobre o que é coletado e em que contexto é usado. Manter os dados protegidos envolve limitar o acesso apenas a quem precisa dele, cumprir as leis e regulamentações locais e manter padrões éticos, conforme abordado na [aula sobre ética](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/1-Introduction/02-ethics). 

Veja algumas medidas que uma equipe pode tomar para proteger os dados:

- Confirmar que todos os dados estão criptografados
- Informar os clientes sobre como seus dados são usados
- Remover o acesso aos dados de quem deixou o projeto 
- Permitir que apenas alguns integrantes do projeto alterem os dados


## 🚀 Desafio

Há muitas versões do ciclo de vida da ciência de dados. Cada etapa pode ter nomes diferentes e o número de etapas pode variar, mas todas incluem os mesmos processos mencionados nesta aula.

Explore o [ciclo de vida do Team Data Science Process](https://docs.microsoft.com/en-us/azure/architecture/data-science-process/lifecycle) e o [processo padrão intersetorial para mineração de dados](https://www.datascience-pm.com/crisp-dm-2/). Cite três semelhanças e diferenças entre eles.

|Team Data Science Process (TDSP)|Processo padrão intersetorial para mineração de dados (CRISP-DM)|
|--|--|
|![Ciclo de vida da ciência de dados](../../../../translated_images/pt-BR/tdsp-lifecycle2.e19029d598e2e73d.webp) | ![Imagem do Data Science Process Alliance](../../../../translated_images/pt-BR/CRISP-DM.8bad2b4c66e62aa7.webp) |
| Imagem de [Microsoft](https://learn.microsoft.com/azure/architecture/data-science-process/lifecycle) | Imagem de [Data Science Process Alliance](https://www.datascience-pm.com/crisp-dm-2/) |

## [Questionário pós-aula](https://ff-quizzes.netlify.app/en/ds/quiz/27)

## Revisão e estudo individual

A aplicação do ciclo de vida da ciência de dados envolve várias funções e tarefas, algumas das quais podem se concentrar em partes específicas de cada etapa. O Team Data Science Process oferece alguns recursos que explicam os tipos de funções e tarefas que alguém pode desempenhar em um projeto.

* [Funções e tarefas do Team Data Science Process](https://docs.microsoft.com/en-us/azure/architecture/data-science-process/roles-tasks)
* [Executar tarefas de ciência de dados: exploração, modelagem e implantação](https://docs.microsoft.com/en-us/azure/architecture/data-science-process/execute-data-science-tasks)

## Atividade

[Avaliação de um conjunto de dados](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->