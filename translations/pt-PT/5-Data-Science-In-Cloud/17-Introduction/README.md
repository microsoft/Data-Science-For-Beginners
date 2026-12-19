# Introdução à Ciência de Dados em the Cloud

|![ Sketchnote por [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/pt-PT/17-DataScience-Cloud.0df76ac874805c14.webp)|
|:---:|
| Ciência de Dados na Cloud: Introdução - _Esquema ilustrado por [@nitya](https://twitter.com/nitya)_ |


Nesta aula, irá aprender os princípios fundamentais da Cloud e, em seguida, verá porque pode ser interessante utilizar serviços na Cloud para executar os seus projetos de ciência de dados. Também veremos alguns exemplos de projetos de ciência de dados executados na Cloud. 


## [Questionário antes da aula](https://ff-quizzes.netlify.app/en/ds/quiz/32)


## O que é a Cloud?

A Cloud, ou computação na Cloud, consiste na disponibilização, através da Internet, de uma vasta gama de serviços informáticos alojados numa infraestrutura, com pagamento conforme a utilização. Os serviços incluem soluções como armazenamento, bases de dados, redes, software, análise de dados e serviços inteligentes. 

Normalmente, distinguimos as Clouds públicas, privadas e híbridas da seguinte forma: 

* Cloud pública: uma Cloud pública é propriedade de um fornecedor de serviços na Cloud externo, que a gere e disponibiliza os seus recursos informáticos ao público através da Internet. 
* Cloud privada: refere-se a recursos de computação na Cloud utilizados exclusivamente por uma única empresa ou organização, com serviços e infraestrutura mantidos numa rede privada. 
* Cloud híbrida: liga infraestruturas de Cloud privada ou locais a serviços de Cloud pública, permitindo às organizações escolher onde se devem encontrar diferentes cargas de trabalho e dados.

A maioria dos serviços de computação na Cloud enquadra-se em três categorias: infraestrutura como serviço (IaaS), plataforma como serviço (PaaS) e software como serviço (SaaS).

* Infraestrutura como serviço (IaaS): os utilizadores alugam uma infraestrutura informática, como servidores e máquinas virtuais (VMs), armazenamento, redes e sistemas operativos 
* Plataforma como serviço (PaaS): os utilizadores alugam um ambiente para desenvolver, testar, disponibilizar e gerir aplicações de software. Não precisam de se preocupar com a configuração ou gestão da infraestrutura subjacente de servidores, armazenamento, rede e bases de dados necessária para o desenvolvimento. 
* Software como serviço (SaaS): os utilizadores têm acesso a aplicações de software através da Internet, a pedido e, normalmente, mediante uma subscrição. Não precisam de se preocupar com o alojamento e a gestão da aplicação de software, da infraestrutura subjacente ou da manutenção, como atualizações de software e aplicação de correções de segurança. 

Alguns dos maiores fornecedores de Cloud são a Amazon Web Services, a Google Cloud Platform e o Microsoft Azure.

A responsabilidade é partilhada: mesmo quando um fornecedor gere servidores e atualizações de
software, continua a ser necessário definir permissões de dados, controlos de acesso,
configuração e retenção adequados. O pagamento conforme a utilização não limita as despesas.
O armazenamento e um ponto final de inferência aprovisionado podem continuar a gerar custos mesmo quando não está a decorrer nenhum trabalho de
treino.

## Porquê escolher a Cloud para a ciência de dados? 

Os programadores e os profissionais de TI optam por trabalhar com a Cloud por vários motivos, incluindo os seguintes:

* Inovação: pode potenciar as suas aplicações integrando diretamente nas mesmas serviços inovadores criados pelos fornecedores de Cloud.
* Flexibilidade: só paga pelos serviços de que necessita e pode escolher entre uma vasta gama de serviços. Normalmente, paga conforme a utilização e adapta os serviços às suas necessidades em constante evolução. 
* Orçamento: não precisa de fazer investimentos iniciais na compra de hardware e software, nem de configurar e gerir centros de dados locais; pode simplesmente pagar aquilo que utiliza. 
* Escalabilidade: os seus recursos podem ser ajustados às necessidades do projeto, o que significa que as suas aplicações podem utilizar mais ou menos capacidade de computação, armazenamento e largura de banda, adaptando-se a fatores externos a qualquer momento. 
* Produtividade: pode concentrar-se na sua atividade em vez de gastar tempo em tarefas que podem ser geridas por outra pessoa, como a gestão de centros de dados. 
* Fiabilidade: a computação na Cloud oferece várias formas de criar continuamente cópias de segurança dos seus dados e permite configurar planos de recuperação após desastre para manter a sua atividade e os seus serviços em funcionamento, mesmo em situações de crise.
* Segurança: pode beneficiar de políticas, tecnologias e controlos que reforçam a segurança do seu projeto. 

 Estes são alguns dos motivos mais comuns que levam as pessoas a optar pelos serviços na Cloud. Agora que compreendemos melhor o que é a Cloud e quais são as suas principais vantagens, vamos analisar mais especificamente o trabalho dos cientistas de dados e dos programadores que trabalham com dados, e a forma como a Cloud os pode ajudar a enfrentar vários desafios: 

* Armazenar grandes quantidades de dados: em vez de comprar, gerir e proteger grandes servidores, pode armazenar os seus dados diretamente na Cloud, com soluções como Azure Cosmos DB, Azure SQL Database e Azure Data Lake Storage.
* Efetuar a integração de dados: a integração de dados é uma parte essencial da ciência de dados, que permite passar da recolha de dados à tomada de medidas. Com os serviços de integração de dados disponibilizados na Cloud, pode recolher, transformar e integrar dados de várias fontes num único armazém de dados, com o Data Factory. 
* Processar dados: o processamento de grandes quantidades de dados exige muita capacidade de computação, e nem todos têm acesso a máquinas suficientemente potentes. Por isso, muitas pessoas optam por aproveitar diretamente a enorme capacidade de computação da Cloud para executar e implementar as suas soluções. 
* Utilizar serviços de análise de dados: serviços na Cloud como Azure Synapse Analytics, Azure Stream Analytics e Azure Databricks ajudam a transformar os seus dados em informações úteis para a tomada de decisões. 
* Utilizar serviços de aprendizagem automática e inteligência de dados: em vez de começar do zero, pode utilizar algoritmos de aprendizagem automática disponibilizados pelo fornecedor da Cloud, com serviços como AzureML. Também pode utilizar serviços cognitivos, como conversão de voz em texto, conversão de texto em voz, visão por computador e muito mais.

## Objetivos de aprendizagem e pré-requisitos

Partir do ciclo de vida dos dados para explicar quando a computação remota e o/armazenamento são úteis,
comparar as responsabilidades e os custos dos serviços na Cloud e identificar quando a análise local é
suficiente. Esta é uma aula de leitura e pesquisa:/não são necessárias contas, implementações
ou recursos pagos. As duas aulas seguintes continuam a abordar a aprendizagem automática do Azure
para modelos clássicos com dados tabulares.

## Exemplos de ciência de dados na Cloud 

Para tornar isto mais concreto, vejamos alguns cenários. 
 
### Análise de sentimento em tempo real nas redes sociais

Esta é uma ilustração histórica da arquitetura, não um exercício executável. À data da
revisão deste curso, (11 de dezembro de 2026), os dados em direto do X/Twitter requerem acesso à API verificado separadamente,
bem como decisões sobre os termos de utilização, a privacidade e o consentimento,/além de preços. Os recursos de transmissão em fluxo do Azure
também podem gerar custos. Não os aprovisione para o trabalho de pesquisa desta aula;
utilize um exemplo estático com a licença adequada para debater a conceção.

Começaremos com um cenário frequentemente estudado por quem inicia a aprendizagem automática: a análise de sentimento em tempo real nas redes sociais. 

Imagine que gere um site de notícias e pretende utilizar dados em direto para perceber que conteúdos poderão interessar aos seus leitores. Para o descobrir, pode criar um programa que analise em tempo real o sentimento expresso em publicações do Twitter sobre temas relevantes para os seus leitores. 

Os principais indicadores que irá analisar são o volume de tweets sobre temas específicos ((hashtags)) e o sentimento, determinado através de ferramentas de análise que avaliam o sentimento em torno dos temas especificados. 

Os passos necessários para criar este projeto são os seguintes: 

* Criar um hub de eventos para a entrada de dados em fluxo, que recolherá dados do Twitter 
* Configurar e iniciar uma aplicação cliente do Twitter, que chamará as APIs de transmissão em fluxo do Twitter 
* Criar um trabalho do Stream Analytics 
* Especificar a entrada e a consulta do trabalho 
* Criar um destino de saída e especificar a saída do trabalho 
* Iniciar o trabalho 

Para consultar o processo completo, veja a [documentação](https://docs.microsoft.com/azure/stream-analytics/stream-analytics-twitter-sentiment-analysis-trends?WT.mc_id=academic-77958-bethanycheum&ocid=AID30411099).

### Análise de artigos científicos

Vejamos outro exemplo de um projeto criado por [Dmitry Soshnikov](http://soshnikov.com), um dos autores deste currículo. 

Dmitry criou uma ferramenta que analisa artigos sobre a COVID-19. Ao analisar este projeto, verá como pode criar uma ferramenta que extrai conhecimento de artigos científicos, obtém informações úteis e ajuda os investigadores a explorar grandes coleções de artigos de forma eficiente.

Vejamos os vários passos utilizados: 

* Extrair e pré-processar informações com [Text Analytics for Health](https://docs.microsoft.com/azure/cognitive-services/text-analytics/how-tos/text-analytics-for-health?WT.mc_id=academic-77958-bethanycheum&ocid=AID3041109)
* Utilizar [Azure ML](https://azure.microsoft.com/services/machine-learning?WT.mc_id=academic-77958-bethanycheum&ocid=AID3041109) para paralelizar o processamento
* Armazenar e consultar informações com [Cosmos DB](https://azure.microsoft.com/services/cosmos-db?WT.mc_id=academic-77958-bethanycheum&ocid=AID3041109)
* Criar um dashboard interativo para explorar e visualizar dados com o Power BI

Para consultar o processo completo, visite o [blogue do Dmitry](https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/). 
 
Como pode ver, podemos aproveitar os serviços na Cloud de muitas formas para realizar tarefas de ciência de dados. 

## Nota de rodapé

Fontes:

* https://azure.microsoft.com/overview/what-is-cloud-computing?ocid=AID3041109  
* https://docs.microsoft.com/azure/stream-analytics/stream-analytics-twitter-sentiment-analysis-trends?ocid=AID3041109  
* https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/  

## Questionário depois da aula

## [Questionário depois da aula](https://ff-quizzes.netlify.app/en/ds/quiz/33)

## Trabalho

[Estudo de mercado](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->