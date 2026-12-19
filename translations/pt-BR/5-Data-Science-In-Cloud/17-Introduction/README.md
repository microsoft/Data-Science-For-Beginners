# Introdução à Ciência de Dados em the Cloud

|![ Sketchnote por [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/pt-BR/17-DataScience-Cloud.0df76ac874805c14.webp)|
|:---:|
| Ciência de Dados na Nuvem: Introdução - _Esquema visual de [@nitya](https://twitter.com/nitya)_ |


Nesta lição, você aprenderá os princípios fundamentais da nuvem e verá por que pode ser interessante usar serviços de nuvem para executar seus projetos de ciência de dados. Também veremos alguns exemplos de projetos de ciência de dados executados na nuvem. 


## [Questionário pré-aula](https://ff-quizzes.netlify.app/en/ds/quiz/32)


## O que é a nuvem?

A nuvem, ou computação em nuvem, é a oferta de uma ampla variedade de serviços de computação hospedados em uma infraestrutura pela internet, com pagamento conforme o uso. Os serviços incluem soluções como armazenamento, bancos de dados, redes, software, análise e serviços inteligentes. 

Geralmente diferenciamos as nuvens públicas, privadas e híbridas da seguinte forma: 

* Nuvem pública: uma nuvem pública pertence a um provedor de serviços de nuvem terceirizado, que opera e disponibiliza seus recursos de computação ao público pela internet. 
* Nuvem privada: refere-se a recursos de computação em nuvem usados exclusivamente por uma única empresa ou organização, com serviços e infraestrutura mantidos em uma rede privada. 
* Nuvem híbrida: conecta a infraestrutura de uma nuvem privada ou local aos serviços de nuvem pública, permitindo que as organizações escolham onde manter diferentes cargas de trabalho e dados.

A maioria dos serviços de computação em nuvem se enquadra em três categorias: Infraestrutura como Serviço (IaaS), Plataforma como Serviço (PaaS) e Software como Serviço (SaaS).

* Infraestrutura como Serviço (IaaS): os usuários alugam uma infraestrutura de TI, como servidores e máquinas virtuais (VMs), armazenamento, redes e sistemas operacionais 
* Plataforma como Serviço (PaaS): os usuários alugam um ambiente para desenvolver, testar, entregar e gerenciar aplicativos de software. Eles não precisam se preocupar em configurar ou gerenciar a infraestrutura subjacente de servidores, armazenamento, rede e bancos de dados necessária para o desenvolvimento. 
* Software como Serviço (SaaS): os usuários têm acesso a aplicativos de software pela internet, sob demanda e, geralmente, mediante assinatura. Eles não precisam se preocupar em hospedar e gerenciar o aplicativo de software, a infraestrutura subjacente nem a manutenção, como atualizações de software e aplicação de patches de segurança. 

Alguns dos maiores provedores de nuvem são Amazon Web Services, Google Cloud Platform e Microsoft Azure.

A responsabilidade é compartilhada: mesmo quando um provedor gerencia servidores e atualizações de software
, você ainda precisa definir permissões de dados, controles de acesso,
configurações e políticas de retenção adequados. Pagar conforme o uso não estabelece um limite de gastos.
O armazenamento e um ponto de extremidade de inferência provisionado podem continuar gerando cobranças mesmo quando não há nenhum trabalho de treinamento
em execução.

## Por que escolher a nuvem para a ciência de dados? 

Desenvolvedores e profissionais de TI escolhem trabalhar com a nuvem por vários motivos, incluindo os seguintes:

* Inovação: você pode potencializar seus aplicativos integrando diretamente a eles serviços inovadores criados por provedores de nuvem.
* Flexibilidade: você paga apenas pelos serviços de que precisa e pode escolher entre uma ampla variedade de serviços. Normalmente, você paga conforme o uso e adapta os serviços de acordo com suas necessidades, que evoluem ao longo do tempo. 
* Orçamento: você não precisa fazer investimentos iniciais para comprar hardware e software nem configurar e operar datacenters locais; basta pagar pelo que usar. 
* Escalabilidade: seus recursos podem ser dimensionados de acordo com as necessidades do projeto. Isso significa que seus aplicativos podem usar mais ou menos capacidade de computação, armazenamento e largura de banda, adaptando-se a fatores externos a qualquer momento. 
* Produtividade: você pode se concentrar nos negócios em vez de gastar tempo com tarefas que podem ser gerenciadas por outra pessoa, como o gerenciamento de datacenters. 
* Confiabilidade: a computação em nuvem oferece várias maneiras de fazer backups contínuos dos seus dados, e você pode configurar planos de recuperação de desastres para manter seus negócios e serviços em funcionamento, mesmo em momentos de crise.
* Segurança: você pode se beneficiar de políticas, tecnologias e controles que reforçam a segurança do seu projeto. 

 Esses são alguns dos motivos mais comuns pelos quais as pessoas escolhem usar serviços de nuvem. Agora que entendemos melhor o que é a nuvem e quais são seus principais benefícios, vamos analisar mais especificamente o trabalho de cientistas de dados e desenvolvedores que trabalham com dados, e como a nuvem pode ajudá-los com vários desafios que talvez enfrentem: 

* Armazenamento de grandes quantidades de dados: em vez de comprar, gerenciar e proteger grandes servidores, você pode armazenar seus dados diretamente na nuvem, com soluções como Azure Cosmos DB, Azure SQL Database e Azure Data Lake Storage.
* Integração de dados: a integração de dados é uma parte essencial da ciência de dados, que permite passar da coleta de dados à tomada de ações. Com os serviços de integração de dados oferecidos na nuvem, você pode coletar, transformar e integrar dados de várias fontes em um único data warehouse, usando o Data Factory. 
* Processamento de dados: processar grandes quantidades de dados exige muito poder de computação, e nem todos têm acesso a máquinas suficientemente potentes. Por isso, muitas pessoas optam por aproveitar diretamente o enorme poder de computação da nuvem para executar e implantar suas soluções. 
* Uso de serviços de análise de dados: serviços de nuvem como Azure Synapse Analytics, Azure Stream Analytics e Azure Databricks ajudam você a transformar seus dados em informações úteis para a tomada de decisões. 
* Uso de serviços de aprendizado de máquina e inteligência de dados: em vez de começar do zero, você pode usar algoritmos de aprendizado de máquina oferecidos pelo provedor de nuvem, com serviços como AzureML. Também pode usar serviços cognitivos, como conversão de fala em texto, conversão de texto em fala, visão computacional e muito mais.

## Objetivos de aprendizagem e pré-requisitos

Use o ciclo de vida dos dados para explicar quando a computação remota/e o armazenamento são úteis,
compare as responsabilidades e os custos dos serviços de nuvem e identifique quando a
análise local é suficiente. Esta é uma lição de leitura e/pesquisa: não é necessário ter uma conta, fazer implantações
nem usar recursos pagos. As duas próximas lições continuam com o Azure Machine
Learning para aprendizado de máquina clássico com dados tabulares.

## Exemplos de ciência de dados na nuvem 

Vamos tornar isso mais concreto analisando alguns cenários. 
 
### Análise de sentimento em tempo real nas redes sociais

Esta é uma ilustração histórica de arquitetura, não um exercício executável. Na revisão deste curso, em
11 de dezembro de 2026 (11 de dezembro de 2026), dados ao vivo do X/(Twitter) exigem acesso verificado à API, separadamente,
decisões sobre termos, privacidade e consentimento/e os recursos de streaming do Azure
também podem gerar custos. Não os provisione para a atividade de pesquisa desta lição;
use uma amostra estática devidamente licenciada para discutir o design.

Começaremos com um cenário comumente estudado por quem está começando com aprendizado de máquina: análise de sentimento em tempo real nas redes sociais. 

Digamos que você administre um site de notícias e queira aproveitar dados ao vivo para entender quais conteúdos podem interessar aos seus leitores. Para saber mais sobre isso, você pode criar um programa que analise em tempo real o sentimento dos dados de publicações no Twitter sobre assuntos relevantes para seus leitores. 

Os principais indicadores que você analisará são o volume de tweets sobre tópicos específicos (hashtags) e o sentimento, determinado com o uso de ferramentas de análise que avaliam o sentimento sobre os tópicos especificados. 

As etapas necessárias para criar este projeto são as seguintes: 

* Crie um hub de eventos para receber dados de streaming, que coletará dados do Twitter 
* Configure e inicie um aplicativo cliente do Twitter, que chamará as APIs de streaming do Twitter 
* Crie um trabalho do Stream Analytics 
* Especifique a entrada e a consulta do trabalho 
* Crie um destino de saída e especifique a saída do trabalho 
* Inicie o trabalho 

Para ver o processo completo, consulte a [documentação](https://docs.microsoft.com/azure/stream-analytics/stream-analytics-twitter-sentiment-analysis-trends?WT.mc_id=academic-77958-bethanycheum&ocid=AID30411099).

### Análise de artigos científicos

Vamos ver outro exemplo de um projeto criado por [Dmitry Soshnikov](http://soshnikov.com), um dos autores deste currículo. 

Dmitry criou uma ferramenta que analisa artigos sobre COVID. Ao examinar este projeto, você verá como criar uma ferramenta que extrai conhecimento de artigos científicos, gera insights e ajuda pesquisadores a navegar com eficiência por grandes coleções de artigos.

Vamos ver as diferentes etapas usadas neste projeto: 

* Extração e pré-processamento de informações com [Text Analytics for Health](https://docs.microsoft.com/azure/cognitive-services/text-analytics/how-tos/text-analytics-for-health?WT.mc_id=academic-77958-bethanycheum&ocid=AID3041109)
* Uso do [Azure ML](https://azure.microsoft.com/services/machine-learning?WT.mc_id=academic-77958-bethanycheum&ocid=AID3041109) para paralelizar o processamento
* Armazenamento e consulta de informações com [Cosmos DB](https://azure.microsoft.com/services/cosmos-db?WT.mc_id=academic-77958-bethanycheum&ocid=AID3041109)
* Crie um painel interativo para exploração e visualização de dados usando o Power BI

Para ver o processo completo, acesse o [blog do Dmitry](https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/). 
 
Como você pode ver, podemos aproveitar os serviços de nuvem de muitas maneiras para fazer ciência de dados. 

## Nota de rodapé

Fontes:

* https://azure.microsoft.com/overview/what-is-cloud-computing?ocid=AID3041109  
* https://docs.microsoft.com/azure/stream-analytics/stream-analytics-twitter-sentiment-analysis-trends?ocid=AID3041109  
* https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/  

## Questionário pós-aula

## [Questionário pós-aula](https://ff-quizzes.netlify.app/en/ds/quiz/33)

## Atividade

[Pesquisa de mercado](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->