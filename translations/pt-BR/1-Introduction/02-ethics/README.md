# Introdução à Ética de Dados

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/pt-BR/02-Ethics.728d166895302ab0.webp)|
|:---:|
| Ética em Ciência de Dados - _Esquema por [@nitya](https://twitter.com/nitya)_ |

---

Todos somos cidadãos de dados que vivem em um mundo orientado por dados.

Os mercados de dados permitem que as organizações troquem conjuntos de dados. Como **Desenvolvedores de aplicativos**, podemos integrar insights baseados em dados e automação orientada por algoritmos às experiências dos usuários, mas a disponibilidade não estabelece permissão, qualidade ou adequação. Também precisamos considerar os possíveis danos quando algoritmos são usados em larga escala.

Para **Cientistas de dados**, grandes coleções de dados pessoais e comportamentais possibilitam a criação de perfis detalhados. Esses perfis podem influenciar decisões sem que as pessoas entendam como. Isso levanta questões sobre privacidade, autonomia, consentimento informado e se a coleta dos dados é realmente necessária. Os princípios apresentados aqui não dependem de uma previsão específica sobre o volume mundial de dados.

A ética de dados é _uma salvaguarda necessária_ para a ciência e a engenharia de dados, ajudando-nos a minimizar possíveis danos e consequências não intencionais. A ilustração a seguir, da Gartner em 2020, é um exemplo histórico do interesse do setor por essas questões, não uma previsão atual.

![Ciclo de hype da IA da Gartner - 2020](https://images-cdn.newscred.com/Zz1mOWJhNzlkNDA2ZTMxMWViYjRiOGFiM2IyMjQ1YmMwZQ==)

Nesta lição, exploraremos a fascinante área da ética de dados — dos conceitos fundamentais e desafios a estudos de caso e conceitos aplicados de IA, como governança — que ajudam a estabelecer uma cultura ética em equipes e organizações que trabalham com dados e IA.




## Objetivos de aprendizagem e pré-requisitos

Com base no processo de ciência de dados da lição 01, identifique as pessoas afetadas, diferencie preocupações éticas de conclusões jurídicas e proponha salvaguardas práticas. Não é necessário programar nem ter uma conta. Os exemplos históricos ilustram princípios; eles não constituem aconselhamento jurídico atual.

## [Questionário pré-aula](https://ff-quizzes.netlify.app/en/ds/quiz/2) 🎯

## Definições básicas

Vamos começar entendendo a terminologia básica.

A palavra "ética" vem do [termo grego "ethikos"](https://en.wikipedia.org/wiki/Ethics) (e de sua raiz "ethos") que significa _caráter ou natureza moral_. 

**Ética** diz respeito aos valores compartilhados e princípios morais que regem nosso comportamento em sociedade. A ética não se baseia em leis, mas em
normas amplamente aceitas sobre o que é "certo e errado". No entanto, considerações éticas podem influenciar iniciativas de governança corporativa e regulamentações governamentais que criam mais incentivos à conformidade.

**Ética de dados** é um [novo ramo da ética](https://royalsocietypublishing.org/doi/full/10.1098/rsta.2016.0360#sec-1) que "estuda e avalia problemas morais relacionados a _dados, algoritmos e práticas correspondentes_". Aqui, **"dados"** diz respeito a ações relacionadas à geração, ao registro, à curadoria, ao processamento, à disseminação, ao compartilhamento e ao uso; **"algoritmos"** diz respeito à IA, aos agentes, ao aprendizado de máquina e aos robôs; e **"práticas"** diz respeito a temas como inovação responsável, programação, hacking e códigos de ética.

**Ética aplicada** é a [aplicação prática de considerações morais](https://en.wikipedia.org/wiki/Applied_ethics). É o processo de investigar questões éticas em _ações, produtos e processos do mundo real_, e, em seguida, tomar medidas corretivas para mantê-los alinhados aos nossos valores éticos.

**Cultura ética** diz respeito a [_colocar em prática_ a ética aplicada](https://hbr.org/2019/05/how-to-design-an-ethical-organization) para garantir que nossos princípios e práticas éticos sejam adotados de maneira consistente e escalável em toda a organização. Culturas éticas bem-sucedidas definem princípios éticos para toda a organização, oferecem incentivos significativos à conformidade e reforçam as normas éticas incentivando e ampliando os comportamentos desejados em todos os níveis da organização.


## Conceitos de ética

Nesta seção, discutiremos conceitos como **valores compartilhados** (princípios) e **desafios éticos** (problemas) relacionados à ética de dados — e exploraremos **estudos de caso** que ajudam você a entender esses conceitos em contextos do mundo real.

### 1. Princípios éticos

Toda estratégia de ética de dados começa com a definição de _princípios éticos_ — os "valores compartilhados" que descrevem comportamentos aceitáveis e orientam ações em conformidade em nossos projetos de dados e IA. Eles podem ser definidos no nível individual ou de equipe. No entanto, a maioria das grandes organizações os apresenta em uma _declaração de missão de IA ética_ ou estrutura definida no nível corporativo e aplicada de maneira consistente em todas as equipes.

**Exemplo:** A declaração de missão de [IA responsável](https://www.microsoft.com/en-us/ai/responsible-ai) da Microsoft diz: _"Estamos comprometidos com o avanço da IA orientado por princípios éticos que colocam as pessoas em primeiro lugar"_ — identificando seis princípios éticos na estrutura abaixo:

![IA responsável na Microsoft](https://docs.microsoft.com/en-gb/azure/cognitive-services/personalizer/media/ethics-and-responsible-use/ai-values-future-computed.png)

Vamos explorar brevemente esses princípios. _Transparência_ e _responsabilização_ são valores fundamentais que sustentam os outros princípios — então vamos começar por eles:

* [**Responsabilização**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) torna os profissionais _responsáveis_ por suas operações de dados e IA e pela conformidade com esses princípios éticos.
* [**Transparência**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) garante que as ações relacionadas a dados e IA sejam _compreensíveis_ (interpretáveis) para os usuários, explicando o que está por trás das decisões e por quê.
* [**Equidade**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1%3aprimaryr6) — concentra-se em garantir que a IA trate _todas as pessoas_ com equidade, abordando vieses sociotécnicos sistêmicos ou implícitos nos dados e sistemas.
* [**Confiabilidade e segurança**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) — garante que a IA se comporte _de forma consistente_ com os valores definidos, minimizando possíveis danos ou consequências não intencionais.
* [**Privacidade e segurança**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) — diz respeito a compreender a linhagem dos dados e oferecer aos usuários _privacidade de dados e proteções relacionadas_ .
* [**Inclusão**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) — diz respeito a projetar soluções de IA com intencionalidade, adaptando-as para atender a uma _ampla variedade de necessidades humanas_ e capacidades.

> 🚨 Pense em qual poderia ser a sua declaração de missão para a ética de dados. Explore estruturas de IA ética de outras organizações — aqui estão exemplos da [IBM](https://www.ibm.com/cloud/learn/ai-ethics), [Google](https://ai.google/principles), e do [Facebook](https://ai.facebook.com/blog/facebooks-five-pillars-of-responsible-ai/). Quais valores compartilhados elas têm em comum? Como esses princípios se relacionam com o produto de IA ou o setor em que atuam?

### 2. Desafios éticos

Depois de definir os princípios éticos, a próxima etapa é avaliar nossas ações relacionadas a dados e IA para verificar se estão alinhadas a esses valores compartilhados. Pense em suas ações em duas categorias: _coleta de dados_ e _projeto de algoritmos_. 

Na coleta de dados, as ações provavelmente envolverão **dados pessoais** ou informações de identificação pessoal (PII) de pessoas vivas identificáveis. Isso inclui [diversos itens de dados não pessoais](https://ec.europa.eu/info/law/law-topic/data-protection/reform/what-personal-data_en) que _em conjunto_ identificam uma pessoa. Os desafios éticos podem estar relacionados à _privacidade dos dados_, _propriedade dos dados_, e a temas relacionados, como _consentimento informado_ e _direitos de propriedade intelectual_ dos usuários.

No projeto de algoritmos, as ações envolverão a coleta e a curadoria de **conjuntos de dados**, e, em seguida, seu uso para treinar e implantar **modelos de dados** que preveem resultados ou automatizam decisões em contextos do mundo real. Os desafios éticos podem surgir de _viés nos conjuntos de dados_, _problemas de qualidade dos dados_ , _falta de equidade_ e _representação distorcida_ em algoritmos — incluindo problemas de natureza sistêmica.

Em ambos os casos, os desafios éticos destacam áreas em que nossas ações podem entrar em conflito com nossos valores compartilhados. Para detectar, mitigar, minimizar ou eliminar essas preocupações, precisamos fazer perguntas morais de "sim/ou não" sobre nossas ações e, em seguida, tomar as medidas corretivas necessárias. Vamos analisar alguns desafios éticos e as perguntas morais que eles suscitam:


#### 2.1 Propriedade dos dados

A coleta de dados muitas vezes envolve dados pessoais que podem identificar os titulares dos dados. [Propriedade dos dados](https://permission.io/blog/data-ownership) diz respeito ao _controle_ e aos [_direitos dos usuários_](https://permission.io/blog/data-ownership) relacionados à criação, ao processamento e à disseminação de dados. 

As perguntas morais que precisamos fazer são: 

 * Quem é dono dos dados? (usuário ou organização)
 * Quais direitos têm os titulares dos dados? (ex.: acesso, exclusão, portabilidade)
 * Quais direitos têm as organizações? (ex.: corrigir avaliações maliciosas de usuários)

#### 2.2 Consentimento informado

[Consentimento informado](https://legaldictionary.net/informed-consent/) define o ato de os usuários concordarem com uma ação, (como a coleta de dados,) com _pleno conhecimento_ dos fatos relevantes, incluindo a finalidade, os possíveis riscos e as alternativas. 

As perguntas a explorar aqui são:

 * O usuário (titular dos dados) deu permissão para a coleta e o uso dos dados?
 * O usuário entendeu a finalidade para a qual os dados foram coletados?
 * O usuário entendeu os possíveis riscos de sua participação?

#### 2.3 Propriedade intelectual

[Propriedade intelectual](https://en.wikipedia.org/wiki/Intellectual_property) refere-se a criações intangíveis resultantes da iniciativa humana, que podem _ter valor econômico_ para pessoas ou empresas. 

As perguntas a explorar aqui são:

 * Os dados coletados tinham valor econômico para um usuário ou empresa?
 * O **usuário** tem propriedade intelectual neste caso?
 * A **organização** tem propriedade intelectual neste caso?
 * Se esses direitos existirem, como estamos protegendo-os?

#### 2.4 Privacidade dos dados

[Privacidade dos dados](https://www.northeastern.edu/graduate/blog/what-is-data-privacy/) ou privacidade da informação refere-se à preservação da privacidade do usuário e à proteção de sua identidade em relação às informações de identificação pessoal. 

As perguntas a explorar aqui são:

 * Os dados (pessoais) dos usuários estão protegidos contra invasões e vazamentos?
 * Os dados dos usuários são acessíveis somente a usuários e em contextos autorizados?
 * O anonimato dos usuários é preservado quando os dados são compartilhados ou disseminados?
 * Alguém poderia ser reidentificado ao vincular este conjunto de dados a outras informações?


#### 2.5 Direito ao esquecimento

O [Direito ao esquecimento](https://en.wikipedia.org/wiki/Right_to_be_forgotten) ou [Direito à exclusão](https://www.gdpreu.org/right-to-be-forgotten/) oferece proteção adicional aos dados pessoais dos usuários. Especificamente, dá aos usuários o direito de solicitar a exclusão ou remoção de dados pessoais de pesquisas na Internet e de outros locais, _em circunstâncias específicas_ — permitindo que recomecem sua vida online sem que ações passadas sejam usadas contra eles.

As perguntas a explorar aqui são:

 * O sistema permite que os titulares dos dados solicitem a exclusão?
 * A retirada do consentimento do usuário deve acionar a exclusão automatizada?
 * Os dados foram coletados sem consentimento ou por meios ilegais?
 * Estamos em conformidade com as regulamentações governamentais de privacidade de dados?


#### 2.6 Viés nos conjuntos de dados

Viés de conjunto de dados ou [viés de coleta](http://researcharticles.com/index.php/bias-in-data-collection-in-research/) diz respeito à seleção de um _subconjunto não representativo_ de dados para o desenvolvimento de algoritmos, criando a possibilidade de resultados injustos para diferentes grupos. Os tipos de viés incluem viés de seleção ou amostragem, viés de voluntariado e viés de instrumento. 

As perguntas a explorar aqui são:

 * Recrutamos um conjunto representativo de titulares dos dados?
 * Testamos o conjunto de dados coletado ou selecionado para identificar diferentes vieses?
 * Podemos mitigar ou remover os vieses encontrados?

#### 2.7 Qualidade dos dados

[Qualidade dos dados](https://lakefs.io/data-quality-testing/) avalia a validade do conjunto de dados selecionado usado para desenvolver nossos algoritmos, verificando se os atributos e registros atendem aos requisitos de precisão e consistência necessários para a finalidade da nossa IA.

As perguntas a explorar aqui são:

 * Capturamos _atributos_ válidos para nosso caso de uso?
 * Os dados foram capturados _de forma consistente_ em diferentes fontes de dados?
 * O conjunto de dados está _completo_ para diferentes condições ou cenários?
 * As informações foram capturadas _com precisão_ ao refletir a realidade?

#### 2.8 Equidade algorítmica

[Equidade algorítmica](https://towardsdatascience.com/what-is-algorithm-fairness-3182e161cf9f) verifica se o projeto do algoritmo discrimina sistematicamente subgrupos específicos de titulares dos dados, causando [possíveis danos](https://docs.microsoft.com/en-us/azure/machine-learning/concept-fairness-ml) na _alocação,_ (quando recursos são negados ou retidos desse grupo,) e na _qualidade do serviço,_ (quando a IA é menos precisa para alguns subgrupos do que para outros.). 

As perguntas a explorar aqui são:

 * Avaliamos a precisão do modelo para diferentes subgrupos e condições?
 * Examinamos o sistema para identificar possíveis danos, (por exemplo, estereótipos?)?
 * Podemos revisar os dados ou treinar novamente os modelos para mitigar os danos identificados?

Explore recursos como [listas de verificação de equidade em IA](https://query.prod.cms.rt.microsoft.com/cms/api/am/binary/RE4t6dA) para saber mais.

#### 2.9 Representação distorcida

[Representação distorcida de dados](https://www.sciencedirect.com/topics/computer-science/misrepresentation) diz respeito a questionar se estamos comunicando insights de dados relatados honestamente de maneira enganosa para apoiar uma narrativa desejada. 

As perguntas a explorar aqui são:

 * Estamos relatando dados incompletos ou imprecisos?
 * Estamos visualizando os dados de uma maneira que leva a conclusões enganosas?
 * Estamos usando técnicas estatísticas seletivas para manipular os resultados?
 * Existem explicações alternativas que possam levar a uma conclusão diferente?

#### 2.10 Livre escolha

A [ilusão da livre escolha](https://www.datasciencecentral.com/profiles/blogs/the-illusion-of-choice) ocorre quando as "arquiteturas de escolha" do sistema usam algoritmos de tomada de decisão para induzir as pessoas a escolher um resultado preferido, dando a impressão de que elas têm opções e controle. Esses [padrões obscuros](https://www.darkpatterns.org/) podem causar danos sociais e econômicos aos usuários. Como as decisões dos usuários afetam seus perfis comportamentais, essas ações podem influenciar escolhas futuras e ampliar ou prolongar o impacto desses danos.

As perguntas a explorar aqui são:

 * O usuário entendeu as implicações de fazer essa escolha?
 * O usuário sabia da existência de (alternativas) e dos prós e contras de cada uma?
 * O usuário pode reverter posteriormente uma escolha automatizada ou influenciada?

### 3. Estudos de caso

Para contextualizar esses desafios éticos no mundo real, é útil analisar estudos de caso que destacam os possíveis danos e consequências para indivíduos e para a sociedade quando essas violações éticas são ignoradas. 

Aqui estão alguns exemplos:

| Desafio ético | Estudo de caso  | 
|--- |--- |
| **Consentimento informado** | 1972 - [Estudo da sífilis de Tuskegee](https://en.wikipedia.org/wiki/Tuskegee_Syphilis_Study) - Os homens afro-americanos que participaram do estudo receberam a promessa de atendimento médico gratuito _mas foram enganados_ pelos pesquisadores, que não os informaram sobre o diagnóstico nem sobre a disponibilidade de tratamento. Muitos participantes morreram, e seus parceiros ou filhos foram afetados; o estudo durou 40 anos. | 
| **Privacidade de dados** |  2007 - O [prêmio de dados da Netflix](https://www.wired.com/2007/12/why-anonymous-data-sometimes-isnt/) forneceu aos pesquisadores _10 milhões de avaliações anônimas de filmes feitas por 50 mil clientes_ para ajudar a melhorar os algoritmos de recomendação. No entanto, os pesquisadores conseguiram correlacionar dados anonimizados com dados de identificação pessoal em _conjuntos de dados externos_ (por exemplo, comentários no IMDb) — efetivamente “desanonimizando” alguns assinantes da Netflix.|
| **Viés de coleta**  | 2013 - A cidade de Boston [desenvolveu o Street Bump](https://www.boston.gov/transportation/street-bump), um aplicativo que permitia aos cidadãos informar sobre buracos nas ruas, fornecendo à cidade dados melhores sobre as vias para identificar e resolver problemas. No entanto, [pessoas de grupos de baixa renda tinham menos acesso a carros e telefones](https://hbr.org/2013/04/the-hidden-biases-in-big-data), fazendo com que os problemas nas ruas de seus bairros fossem invisíveis no aplicativo. Os desenvolvedores trabalharam com acadêmicos para abordar questões de _acesso equitativo e exclusão digital_ relacionadas à equidade. |
| **Equidade algorítmica** | 2018 - O [estudo Gender Shades](http://gendershades.org/overview.html) mediu diferenças nas taxas de erro entre grupos avaliados por tom de pele e gênero binário em classificadores comerciais. Reclamações separadas sobre o Apple Card, em 2019, levantaram preocupações sobre equidade; a [investigação do órgão regulador de Nova York em 2021](https://www.dfs.ny.gov/reports_and_publications/press_releases/pr202103231) não **encontrou** indícios de discriminação ilegal, mas identificou deficiências de transparência e atendimento ao cliente. Diferencie uma alegação, uma disparidade medida e uma conclusão jurídica. |
| **Representação enganosa de dados** | 2020 - O [Departamento de Saúde Pública da Geórgia divulgou gráficos de COVID-19](https://www.vox.com/covid-19-coronavirus-us-response-trump/2020/5/18/21262265/georgia-covid-19-cases-declining-reopening) que pareciam induzir os cidadãos ao erro sobre as tendências de casos confirmados, usando uma ordenação não cronológica no eixo x. Isso ilustra a representação enganosa por meio de truques de visualização. |
| **Ilusão de livre escolha** | 2020 - O aplicativo de aprendizagem [ABCmouse pagou $US$ 10 milhões para encerrar uma queixa da FTC](https://www.washingtonpost.com/business/2020/09/04/abcmouse-10-million-ftc-settlement/) em que os pais eram levados a pagar assinaturas que não conseguiam cancelar. Isso ilustra padrões obscuros em arquiteturas de escolha, nas quais os usuários eram induzidos a fazer escolhas potencialmente prejudiciais. |
| **Privacidade de dados e direitos dos usuários** | 2021 - Reportagens sobre os [dados de mais de 530 milhões de usuários expostos no Facebook](https://www.npr.org/2021/04/09/986005820/after-data-breach-exposes-530-million-facebook-says-it-will-not-notify-users) levantaram questões sobre notificações e transparência. Isso não foi a causa do acordo separado da FTC de [2019 $US$ 5 bilhões por questões de privacidade](https://www.ftc.gov/news-events/news/press-releases/2019/07/ftc-imposes-5-billion-penalty-sweeping-new-privacy-restrictions-facebook). Diferencie fatos documentados, conclusões jurídicas e sua avaliação ética. |

Quer conhecer mais estudos de caso? Confira estes recursos:

* [Ethics Unwrapped](https://ethicsunwrapped.utexas.edu/case-studies) - dilemas éticos em diversos setores. 
* [curso de Ética em Ciência de Dados](https://www.coursera.org/learn/data-science-ethics#syllabus) - estudos de caso marcantes em análise.
* [Onde as coisas deram errado](https://deon.drivendata.org/examples/) - lista de verificação Deon com exemplos

> 🚨 Pense nos estudos de caso que você viu: já passou por um desafio ético semelhante ou foi afetado por um deles na sua vida? Consegue pensar em pelo menos outro estudo de caso que ilustre um dos desafios éticos discutidos nesta seção?

## Ética aplicada

Conversamos sobre conceitos éticos, desafios e estudos de caso em contextos do mundo real. Mas como começamos a _aplicar_ princípios e práticas éticas em nossos projetos? E como podemos _operacionalizar_ essas práticas para melhorar a governança? Vamos explorar algumas soluções do mundo real: 

### 1. Códigos profissionais

Os códigos profissionais são uma opção para que as organizações “incentivem” seus membros a apoiar seus princípios éticos e sua declaração de missão. Os códigos são _diretrizes morais_ para a conduta profissional, que ajudam funcionários ou membros a tomar decisões alinhadas aos princípios da organização. Sua eficácia depende da adesão voluntária dos membros; ainda assim, muitas organizações oferecem recompensas e penalidades adicionais para motivar essa adesão.

Veja alguns exemplos:

 * [Oxford Munich](http://www.code-of-ethics.org/code-of-conduct/) Código de Ética
 * [Data Science Association](http://datascienceassn.org/code-of-conduct.html) Código de Conduta (criado em 2013)
 * [Código de Ética e Conduta Profissional da ACM](https://www.acm.org/code-of-ethics) (desde 1993)

> 🚨 Você faz parte de uma organização profissional de engenharia ou ciência de dados? Acesse o site dela para ver se define um código de ética profissional. O que isso revela sobre seus princípios éticos? Como ela “incentiva” os membros a seguir o código?

### 2. Listas de verificação de ética

Embora os códigos profissionais definam a _conduta ética_ exigida dos profissionais, eles [têm limitações conhecidas](https://resources.oreilly.com/examples/0636920203964/blob/master/of_oaths_and_checklists.md) de aplicação, especialmente em projetos de grande escala. Em vez deles, muitos especialistas em ciência de dados [defendem o uso de listas de verificação](https://resources.oreilly.com/examples/0636920203964/blob/master/of_oaths_and_checklists.md), que podem **conectar princípios a práticas** de formas mais determinísticas e práticas. 

As listas de verificação transformam perguntas em tarefas de “sim/ou não” que podem ser operacionalizadas e acompanhadas como parte dos fluxos de trabalho padrão para lançamento de produtos. 

Veja alguns exemplos:

 * [Deon](https://deon.drivendata.org/) - uma lista de verificação de ética de dados de uso geral, criada com base em [recomendações do setor](https://deon.drivendata.org/#checklist-citations) e acompanhada de uma ferramenta de linha de comando para facilitar a integração.
 * [Lista de verificação de auditoria de privacidade](https://cyber.harvard.edu/ecommerce/privacyaudit.html) - oferece orientações gerais sobre práticas de tratamento de informações, considerando a exposição jurídica e social.
 * [Lista de verificação de equidade em IA](https://www.microsoft.com/en-us/research/project/ai-fairness-checklist/) - criada por profissionais de IA para apoiar a adoção e a integração de verificações de equidade nos ciclos de desenvolvimento de IA.
 * [22 perguntas sobre ética em dados e IA](https://medium.com/the-organization/22-questions-for-ethics-in-data-and-ai-efb68fd19429) - uma estrutura mais aberta, organizada para a exploração inicial de questões éticas relacionadas ao design, à implementação e ao contexto organizacional.

### 3. Regulamentações de ética

A ética trata de definir valores compartilhados e fazer o que é certo _voluntariamente_. **A conformidade** consiste em _seguir a lei_ quando e onde houver leis aplicáveis. **A governança** abrange, de forma ampla, todas as maneiras pelas quais as organizações atuam para fazer cumprir princípios éticos e obedecer às leis estabelecidas.

Hoje, a governança assume duas formas nas organizações. Primeiro, trata-se de definir princípios de **IA ética** e estabelecer práticas para operacionalizar sua adoção em todos os projetos relacionados à IA na organização. Segundo, trata-se de cumprir todas as **regulamentações de proteção de dados** estabelecidas pelos governos das regiões em que a organização atua.

Veja alguns exemplos de regulamentações de proteção de dados e privacidade:

 * `1974`, [Lei de Privacidade dos EUA](https://www.justice.gov/opcl/privacy-act-1974) - regulamenta a _coleta, o uso e a divulgação pelo governo federal._ de informações pessoais.
 * `1996`, [Lei de Portabilidade e Responsabilidade de Seguros de Saúde dos EUA (HIPAA)](https://www.cdc.gov/phlp/publications/topic/hipaa.html) - protege dados pessoais de saúde.
 * `1998`, [Lei de Proteção à Privacidade Online das Crianças dos EUA (COPPA)](https://www.ftc.gov/enforcement/rules/rulemaking-regulatory-reform-proceedings/childrens-online-privacy-protection-rule) - protege a privacidade dos dados de crianças menores de 13 anos.
 * `2018`, [Regulamento Geral sobre a Proteção de Dados (GDPR)](https://gdpr-info.eu/) - garante direitos aos usuários e proteção e privacidade de dados.
 * `2018`, [Lei de Privacidade do Consumidor da Califórnia (CCPA)](https://www.oag.ca.gov/privacy/ccpa) concede aos consumidores mais _direitos_ sobre seus (dados) pessoais.
 * `2021`, a lei da China [Lei de Proteção de Informações Pessoais](https://www.reuters.com/world/china/china-passes-new-personal-data-privacy-law-take-effect-nov-1-2021-08-20/) foi aprovada e entrou em vigor em 1º de novembro de 2021. Este é um marco histórico, não um resumo de todas as obrigações atuais. Consulte a lei e as orientações regulatórias aplicáveis à sua jurisdição e à data pertinente.

> 🚨 A União Europeia definiu o GDPR (Regulamento Geral sobre a Proteção de Dados) continua sendo uma das regulamentações de privacidade de dados mais influentes da atualidade. Você sabia que ela também define [8 direitos dos usuários](https://www.freeprivacypolicy.com/blog/8-user-rights-gdpr) para proteger a privacidade digital e os dados pessoais dos cidadãos? Saiba quais são e por que são importantes.


### 4. Cultura ética

Observe que ainda existe uma lacuna intangível entre _a conformidade_ (— fazer o suficiente para cumprir “a letra da lei” —) e lidar com [questões sistêmicas](https://www.coursera.org/learn/data-science-ethics/home/week/4) (como a rigidez, a assimetria de informações e a injustiça distributiva) que podem acelerar a instrumentalização da IA. 

Esta última exige [abordagens colaborativas para definir culturas éticas](https://towardsdatascience.com/why-ai-ethics-requires-a-culture-driven-approach-26f451afa29f) que criem conexões emocionais e valores compartilhados consistentes _nas organizações_ do setor. Isso exige culturas de ética de dados mais [formalizadas](https://www.codeforamerica.org/news/formalizing-an-ethical-data-culture/) nas organizações — permitindo que _qualquer pessoa_ possa [acionar o cordão Andon](https://en.wikipedia.org/wiki/Andon_(manufacturing)) (para levantar preocupações éticas no início do processo) e tornando _as avaliações éticas_ (por exemplo, em contratações) um critério essencial para a formação de equipes em projetos de IA.

---

## [Questionário pós-aula](https://ff-quizzes.netlify.app/en/ds/quiz/3) 🎯

## Revisão e estudo individual 

Cursos e livros ajudam a compreender conceitos e desafios éticos fundamentais, enquanto estudos de caso e ferramentas ajudam a aplicar práticas de ética em contextos do mundo real. Aqui estão alguns recursos para começar.

* [Machine Learning For Beginners](https://github.com/microsoft/ML-For-Beginners/blob/main/1-Introduction/3-fairness/README.md) - aula sobre equidade, da Microsoft.
* [Princípios de IA responsável](https://docs.microsoft.com/en-us/learn/modules/responsible-ai-principles/) - trilha de aprendizagem gratuita do Microsoft Learn.
* [Ética e Ciência de Dados](https://resources.oreilly.com/examples/0636920203964) - eBook da O'Reilly (M. Loukides, H. Mason e outros)
* [Ética em Ciência de Dados](https://www.coursera.org/learn/data-science-ethics#syllabus) - curso online da Universidade de Michigan.
* [Ethics Unwrapped](https://ethicsunwrapped.utexas.edu/case-studies) - estudos de caso da Universidade do Texas.

## Tarefa

[Escreva um estudo de caso sobre ética de dados](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->