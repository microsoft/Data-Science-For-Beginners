# Introdução à Ética dos Dados

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/pt-PT/02-Ethics.728d166895302ab0.webp)|
|:---:|
| Ética da Ciência de Dados - _Esquema de [@nitya](https://twitter.com/nitya)_ |

---

Somos todos cidadãos de dados que vivem num mundo orientado por dados.

Os mercados de dados permitem que as organizações troquem conjuntos de dados. Enquanto **Programadores de Aplicações**, podemos integrar informações baseadas em dados e automatização baseada em algoritmos nas experiências dos utilizadores, mas a disponibilidade não significa que haja autorização, qualidade ou adequação. Temos também de considerar os possíveis danos quando os algoritmos são utilizados em grande escala.

Para **Cientistas de Dados**, grandes coleções de dados pessoais e comportamentais permitem a criação de perfis detalhados. Estes perfis podem influenciar decisões sem que as pessoas compreendam como. Isto levanta questões sobre privacidade, autonomia, consentimento informado e se a recolha dos dados é sequer necessária. Os princípios aqui apresentados não dependem de uma previsão específica do volume mundial de dados.

A ética dos dados é constituída por _salvaguardas necessárias_ para a ciência e engenharia de dados, ajudando-nos a minimizar possíveis danos e consequências não intencionais. A ilustração seguinte da Gartner, de 2020, é um exemplo histórico do interesse da indústria nestas questões, não uma previsão atual.

![Ciclo de Hype da Gartner para a IA - 2020](https://images-cdn.newscred.com/Zz1mOWJhNzlkNDA2ZTMxMWViYjRiOGFiM2IyMjQ1YmMwZQ==)

Nesta lição, vamos explorar a fascinante área da ética dos dados — desde conceitos fundamentais e desafios a estudos de caso e conceitos de IA aplicada, como a governação — que ajudam a estabelecer uma cultura ética nas equipas e organizações que trabalham com dados e IA.




## Objetivos de aprendizagem e pré-requisitos

Com base no processo de ciência de dados da lição 01, identifique as pessoas afetadas, distinga preocupações éticas de conclusões jurídicas e proponha salvaguardas práticas. Não é necessária programação nem uma conta. Os exemplos históricos ilustram princípios; não constituem aconselhamento jurídico atual.

## [Questionário pré-aula](https://ff-quizzes.netlify.app/en/ds/quiz/2) 🎯

## Definições básicas

Comecemos por compreender a terminologia básica.

A palavra «ética» vem da [palavra grega «ethikos»](https://en.wikipedia.org/wiki/Ethics) (e da sua raiz «ethos») que significa _caráter ou natureza moral_. 

**A ética** diz respeito aos valores partilhados e aos princípios morais que regem o nosso comportamento na sociedade. A ética não se baseia em leis, mas em
normas amplamente aceites sobre o que é «certo ou errado». No entanto, as considerações éticas podem influenciar iniciativas de governação empresarial e regulamentação governamental que criem mais incentivos ao cumprimento.

**A ética dos dados** é um [novo ramo da ética](https://royalsocietypublishing.org/doi/full/10.1098/rsta.2016.0360#sec-1) que «estuda e avalia problemas morais relacionados com _os dados, os algoritmos e as práticas correspondentes_". Aqui, **"dados"** diz respeito a ações relacionadas com a geração, o registo, a curadoria, o processamento, a divulgação, a partilha e a utilização; **"algoritmos"** diz respeito à IA, aos agentes, à aprendizagem automática e aos robôs; e **"práticas"** diz respeito a temas como a inovação responsável, a programação, a pirataria informática e os códigos de ética.»

**A ética aplicada** é a [aplicação prática de considerações morais](https://en.wikipedia.org/wiki/Applied_ethics). É o processo de investigar questões éticas em _ações, produtos e processos do mundo real_, e, em seguida, tomar medidas corretivas para os manter alinhados com os nossos valores éticos.

**A cultura ética** diz respeito à [_operacionalização_ da ética aplicada](https://hbr.org/2019/05/how-to-design-an-ethical-organization) para garantir que os nossos princípios e práticas éticos são adotados de forma consistente e escalável em toda a organização. As culturas éticas bem-sucedidas definem princípios éticos para toda a organização, proporcionam incentivos significativos ao cumprimento e reforçam as normas éticas, incentivando e amplificando os comportamentos desejados a todos os níveis da organização.


## Conceitos de ética

Nesta secção, abordaremos conceitos como **valores partilhados** (princípios) e **desafios éticos** (problemas) relacionados com a ética dos dados — e exploraremos **estudos de caso** que ajudam a compreender estes conceitos em contextos do mundo real.

### 1. Princípios éticos

Todas as estratégias de ética dos dados começam por definir _princípios éticos_ — os «valores partilhados» que descrevem os comportamentos aceitáveis e orientam ações conformes nos nossos projetos de dados e IA. Estes princípios podem ser definidos a nível individual ou de equipa. No entanto, a maioria das grandes organizações apresenta-os numa _declaração de missão ou num quadro de IA ética_ definidos a nível empresarial e aplicados de forma consistente por todas as equipas.

**Exemplo:** A declaração de missão de IA [Responsável da Microsoft](https://www.microsoft.com/en-us/ai/responsible-ai) afirma: _"Estamos empenhados no avanço da IA, orientado por princípios éticos que colocam as pessoas em primeiro lugar"_ — identificando 6 princípios éticos no quadro abaixo:

![IA Responsável na Microsoft](https://docs.microsoft.com/en-gb/azure/cognitive-services/personalizer/media/ethics-and-responsible-use/ai-values-future-computed.png)

Vamos explorar brevemente estes princípios. _Transparência_ e _responsabilização_ são valores fundamentais nos quais assentam os outros princípios — por isso, comecemos por estes:

* [**A responsabilização**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) torna os profissionais _responsáveis_ pelas suas operações de dados e IA e pelo cumprimento destes princípios éticos.
* [**A transparência**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) garante que as ações de dados e IA são _compreensíveis_ (interpretáveis) pelos utilizadores, explicando o que está por detrás das decisões e porquê.
* [**Equidade**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1%3aprimaryr6) — centra-se em garantir que a IA trata _todas as pessoas_ de forma justa, abordando quaisquer enviesamentos sociotécnicos sistémicos ou implícitos nos dados e sistemas.
* [**Fiabilidade e segurança**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) — garantem que a IA se comporta _de forma consistente_ com os valores definidos, minimizando possíveis danos ou consequências não intencionais.
* [**Privacidade e segurança**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) — dizem respeito à compreensão da proveniência dos dados e à disponibilização de _proteções da privacidade dos dados e proteções relacionadas_ aos utilizadores.
* [**Inclusividade**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) — diz respeito à conceção intencional de soluções de IA, adaptando-as para responder a uma _ampla variedade de necessidades humanas_ e capacidades.

> 🚨 Pense na declaração de missão de ética dos dados que poderia criar. Explore os quadros de IA ética de outras organizações — aqui estão exemplos da [IBM](https://www.ibm.com/cloud/learn/ai-ethics), [Google](https://ai.google/principles), e da [Facebook](https://ai.facebook.com/blog/facebooks-five-pillars-of-responsible-ai/). Que valores partilhados têm em comum? De que forma estes princípios se relacionam com o produto de IA ou o setor em que operam?

### 2. Desafios éticos

Depois de definidos os princípios éticos, o passo seguinte é avaliar as nossas ações relacionadas com dados e IA para verificar se estão alinhadas com esses valores partilhados. Pense nas suas ações em duas categorias: _recolha de dados_ e _conceção de algoritmos_. 

No caso da recolha de dados, as ações envolverão provavelmente **dados pessoais** ou informações de identificação pessoal ((PII)) relativas a pessoas singulares vivas identificáveis. Incluem [diversos elementos de dados não pessoais](https://ec.europa.eu/info/law/law-topic/data-protection/reform/what-personal-data_en) que, _em conjunto,_ identificam uma pessoa. Os desafios éticos podem estar relacionados com _a privacidade dos dados_, _a titularidade dos dados_, e temas relacionados, como _o consentimento informado_ e _os direitos de propriedade intelectual_ dos utilizadores.

No caso da conceção de algoritmos, as ações envolverão a recolha e curadoria de **conjuntos de dados**, e a sua utilização para treinar e implementar **modelos de dados** que prevejam resultados ou automatizem decisões em contextos do mundo real. Os desafios éticos podem decorrer de _enviesamentos nos conjuntos de dados_, _problemas de qualidade dos dados_ , _injustiça_ e _deturpação_ nos algoritmos — incluindo problemas de natureza sistémica.

Em ambos os casos, os desafios éticos evidenciam áreas em que as nossas ações podem entrar em conflito com os nossos valores partilhados. Para detetar, atenuar, minimizar ou eliminar estas preocupações, temos de fazer perguntas morais de «sim/ou não» sobre as nossas ações e, em seguida, tomar as medidas corretivas necessárias. Vejamos alguns desafios éticos e as questões morais que suscitam:


#### 2.1 Titularidade dos dados

A recolha de dados envolve frequentemente dados pessoais que podem identificar os titulares dos dados. [A titularidade dos dados](https://permission.io/blog/data-ownership) diz respeito ao _controlo_ e aos [_direitos dos utilizadores_](https://permission.io/blog/data-ownership) relacionados com a criação, o processamento e a divulgação dos dados. 

As questões morais que temos de colocar são: 

 * Quem é o titular dos dados? (o utilizador ou a organização)
 * Que direitos têm os titulares dos dados? (por exemplo: acesso, apagamento, portabilidade)
 * Que direitos têm as organizações? (por exemplo: retificar avaliações maliciosas de utilizadores)

#### 2.2 Consentimento informado

[O consentimento informado](https://legaldictionary.net/informed-consent/) define o ato de os utilizadores concordarem com uma ação, (como a recolha de dados,) com uma _compreensão completa_ dos factos relevantes, incluindo a finalidade, os riscos potenciais e as alternativas. 

Questões a explorar:

 * O utilizador ((titular dos dados)) deu autorização para a recolha e utilização dos dados?
 * O utilizador compreendeu a finalidade para a qual os dados foram recolhidos?
 * O utilizador compreendeu os riscos potenciais da sua participação?

#### 2.3 Propriedade intelectual

[A propriedade intelectual](https://en.wikipedia.org/wiki/Intellectual_property) refere-se a criações imateriais resultantes da iniciativa humana, que podem _ter valor económico_ para pessoas ou empresas. 

Questões a explorar:

 * Os dados recolhidos tinham valor económico para um utilizador ou uma empresa?
 * O **utilizador** tem direitos de propriedade intelectual neste caso?
 * A **organização** tem direitos de propriedade intelectual neste caso?
 * Se estes direitos existirem, como os estamos a proteger?

#### 2.4 Privacidade dos dados

[A privacidade dos dados](https://www.northeastern.edu/graduate/blog/what-is-data-privacy/) ou privacidade da informação refere-se à preservação da privacidade dos utilizadores e à proteção da sua identidade no que respeita a informações de identificação pessoal. 

Questões a explorar:

 * Os dados (pessoais) dos utilizadores estão protegidos contra pirataria informática e fugas?
 * Os dados dos utilizadores só estão acessíveis a utilizadores e em contextos autorizados?
 * O anonimato dos utilizadores é preservado quando os dados são partilhados ou divulgados?
 * Alguém poderia voltar a identificar uma pessoa cruzando este conjunto de dados com outras informações?


#### 2.5 Direito a ser esquecido

O [direito a ser esquecido](https://en.wikipedia.org/wiki/Right_to_be_forgotten) ou [direito ao apagamento](https://www.gdpreu.org/right-to-be-forgotten/) proporciona proteção adicional dos dados pessoais aos utilizadores. Mais especificamente, confere aos utilizadores o direito de solicitar a eliminação ou remoção de dados pessoais de pesquisas na Internet e de outros locais, _em circunstâncias específicas_ — permitindo-lhes começar de novo em linha, sem que ações passadas sejam usadas contra si.

Questões a explorar:

 * O sistema permite que os titulares dos dados solicitem o apagamento?
 * A retirada do consentimento do utilizador deve desencadear o apagamento automático?
 * Os dados foram recolhidos sem consentimento ou por meios ilícitos?
 * Estamos em conformidade com a regulamentação governamental relativa à privacidade dos dados?


#### 2.6 Enviesamento dos conjuntos de dados

O enviesamento dos conjuntos de dados ou [enviesamento da recolha](http://researcharticles.com/index.php/bias-in-data-collection-in-research/) diz respeito à seleção de um _subconjunto não representativo_ de dados para o desenvolvimento de algoritmos, criando uma possível injustiça nos resultados para grupos diversos. Os tipos de enviesamento incluem o enviesamento de seleção ou amostragem, o enviesamento de voluntários e o enviesamento do instrumento. 

Questões a explorar:

 * Recrutámos um conjunto representativo de titulares dos dados?
 * Testámos o conjunto de dados recolhidos ou organizados para detetar vários enviesamentos?
 * Podemos atenuar ou eliminar os enviesamentos detetados?

#### 2.7 Qualidade dos dados

[A qualidade dos dados](https://lakefs.io/data-quality-testing/) avalia a validade do conjunto de dados organizado utilizado para desenvolver os nossos algoritmos, verificando se as características e os registos cumprem os requisitos de exatidão e consistência necessários para a finalidade da nossa IA.

Questões a explorar:

 * Recolhemos características _válidas_ para o nosso caso de utilização?
 * Os dados foram recolhidos _de forma consistente_ em diversas fontes de dados?
 * O conjunto de dados está _completo_ para diferentes condições ou cenários?
 * As informações foram recolhidas _com exatidão_ de modo a refletir a realidade?

#### 2.8 Equidade dos algoritmos

[A equidade dos algoritmos](https://towardsdatascience.com/what-is-algorithm-fairness-3182e161cf9f) verifica se a conceção do algoritmo discrimina sistematicamente determinados subgrupos de titulares dos dados, levando a [possíveis danos](https://docs.microsoft.com/en-us/azure/machine-learning/concept-fairness-ml) na _distribuição_ (de recursos, que são negados ou retidos a esse grupo,) e na _qualidade do serviço,_ (quando a IA é menos precisa para alguns subgrupos do que para outros.). 

Questões a explorar:

 * Avaliámos a exatidão do modelo em diferentes subgrupos e condições?
 * Analisámos atentamente o sistema para detetar possíveis danos, (por exemplo, estereótipos?)?
 * Podemos rever os dados ou voltar a treinar os modelos para atenuar os danos identificados?

Explore recursos como as [listas de verificação de equidade da IA](https://query.prod.cms.rt.microsoft.com/cms/api/am/binary/RE4t6dA) para saber mais.

#### 2.9 Deturpação

[A deturpação dos dados](https://www.sciencedirect.com/topics/computer-science/misrepresentation) consiste em perguntar se estamos a comunicar, de forma enganadora, informações obtidas a partir de dados reportados honestamente, para apoiar uma narrativa desejada. 

Questões a explorar:

 * Estamos a reportar dados incompletos ou inexatos?
 * Estamos a visualizar os dados de forma a levar a conclusões enganadoras?
 * Estamos a utilizar técnicas estatísticas seletivas para manipular os resultados?
 * Existem explicações alternativas que possam levar a uma conclusão diferente?

#### 2.10 Livre escolha

A [ilusão da livre escolha](https://www.datasciencecentral.com/profiles/blogs/the-illusion-of-choice) ocorre quando as «arquiteturas de escolha» de um sistema utilizam algoritmos de tomada de decisão para induzir as pessoas a escolherem um resultado preferido, parecendo dar-lhes opções e controlo. Estes [padrões obscuros](https://www.darkpatterns.org/) podem causar danos sociais e económicos aos utilizadores. Como as decisões dos utilizadores afetam os perfis comportamentais, estas ações podem influenciar escolhas futuras e amplificar ou prolongar o impacto destes danos.

Questões a explorar:

 * O utilizador compreendeu as implicações dessa escolha?
 * O utilizador estava ciente das (alternativas) e das vantagens e desvantagens de cada uma?
 * O utilizador pode reverter posteriormente uma escolha automatizada ou influenciada?

### 3. Estudos de caso

Para contextualizar estes desafios éticos no mundo real, é útil analisar estudos de caso que salientem os potenciais danos e consequências para as pessoas e a sociedade quando estas violações éticas são ignoradas. 

Eis alguns exemplos:

| Desafio ético | Estudo de caso  | 
|--- |--- |
| **Consentimento informado** | 1972 - [Estudo da sífilis de Tuskegee](https://en.wikipedia.org/wiki/Tuskegee_Syphilis_Study) - Aos homens afro-americanos que participaram no estudo foi prometido acesso gratuito a cuidados médicos _mas foram enganados_ pelos investigadores, que não os informaram do diagnóstico nem da existência de tratamento. Muitos participantes morreram e os seus companheiros ou filhos foram afetados; o estudo durou 40 anos. | 
| **Privacidade dos dados** |  2007 - O [prémio de dados da Netflix](https://www.wired.com/2007/12/why-anonymous-data-sometimes-isnt/) forneceu aos investigadores _10 milhões de classificações de filmes anonimizadas de 50 mil clientes_ para ajudar a melhorar os algoritmos de recomendação. No entanto, os investigadores conseguiram associar dados anonimizados a dados de identificação pessoal em _conjuntos de dados externos_ (por exemplo, comentários no IMDb) - «desanonimizando», na prática, alguns subscritores da Netflix.|
| **Enviesamento na recolha**  | 2013 - A cidade de Boston [desenvolveu o Street Bump](https://www.boston.gov/transportation/street-bump), uma aplicação que permitia aos cidadãos comunicar a existência de buracos na estrada, fornecendo à cidade melhores dados rodoviários para identificar e resolver problemas. No entanto, [as pessoas com rendimentos mais baixos tinham menos acesso a automóveis e telemóveis](https://hbr.org/2013/04/the-hidden-biases-in-big-data), o que tornava invisíveis nesta aplicação os problemas das suas estradas. Os programadores colaboraram com académicos para abordar questões de _acesso equitativo e exclusão digital_ em prol da justiça. |
| **Equidade algorítmica** | 2018 - O [estudo Gender Shades](http://gendershades.org/overview.html) mediu diferenças nas taxas de erro entre grupos avaliados de tons de pele e de género binário em sistemas comerciais de classificação. Queixas distintas, em 2019, relativas ao Apple Card suscitaram preocupações quanto à equidade; a [investigação de 2021 do regulador de Nova Iorque](https://www.dfs.ny.gov/reports_and_publications/press_releases/pr202103231) não **encontrou** provas de discriminação ilegal, mas identificou deficiências em matéria de transparência e serviço ao cliente. É importante distinguir entre uma alegação, uma disparidade medida e uma conclusão jurídica. |
| **Representação incorreta dos dados** | 2020 - O [Departamento de Saúde Pública da Geórgia publicou gráficos sobre a COVID-19](https://www.vox.com/covid-19-coronavirus-us-response-trump/2020/5/18/21262265/georgia-covid-19-cases-declining-reopening) que pareciam induzir os cidadãos em erro quanto às tendências dos casos confirmados, devido à ordenação não cronológica do eixo x. Este exemplo ilustra a representação incorreta através de artifícios de visualização. |
| **Ilusão de livre escolha** | 2020 - A aplicação de aprendizagem [ABCmouse pagou $10 milhões para resolver uma queixa da FTC](https://www.washingtonpost.com/business/2020/09/04/abcmouse-10-million-ftc-settlement/) em que os pais ficavam presos a subscrições pagas que não conseguiam cancelar. Este exemplo ilustra padrões obscuros nas arquiteturas de escolha, que orientam os utilizadores para escolhas potencialmente prejudiciais. |
| **Privacidade dos dados e direitos dos utilizadores** | 2021 - A notícia de que os [dados de mais de 530 milhões de utilizadores do Facebook foram expostos](https://www.npr.org/2021/04/09/986005820/after-data-breach-exposes-530-million-facebook-says-it-will-not-notify-users) levantou questões sobre a notificação e a transparência. Este caso não esteve na origem do acordo separado da FTC relativo à privacidade, no valor de [2019 $5 mil milhões](https://www.ftc.gov/news-events/news/press-releases/2019/07/ftc-imposes-5-billion-penalty-sweeping-new-privacy-restrictions-facebook). Distingue os acontecimentos documentados, as conclusões jurídicas e a tua avaliação ética. |

Queres explorar mais estudos de caso? Consulta estes recursos:

* [Ethics Unwrapped](https://ethicsunwrapped.utexas.edu/case-studies) - dilemas éticos em diversos setores. 
* [curso de Ética da Ciência de Dados](https://www.coursera.org/learn/data-science-ethics#syllabus) - estudos de caso marcantes analisados.
* [Onde as coisas correram mal](https://deon.drivendata.org/examples/) - lista de verificação deon com exemplos

> 🚨 Pensa nos estudos de caso que já conheces: já passaste por um desafio ético semelhante na tua vida ou foste afetado por um? Consegues pensar em pelo menos mais um estudo de caso que ilustre um dos desafios éticos abordados nesta secção?

## Ética aplicada

Falámos de conceitos e desafios éticos, bem como de estudos de caso em contextos reais. Mas como podemos começar a _aplicar_ princípios e práticas éticas nos nossos projetos? E como podemos _operacionalizar_ estas práticas para melhorar a governação? Vamos explorar algumas soluções do mundo real: 

### 1. Códigos profissionais

Os códigos profissionais são uma opção para as organizações «incentivarem» os seus membros a apoiarem os princípios éticos e a declaração de missão da organização. Os códigos são _orientações morais_ para a conduta profissional, que ajudam os trabalhadores ou membros a tomar decisões alinhadas com os princípios da sua organização. A sua eficácia depende do cumprimento voluntário por parte dos membros; no entanto, muitas organizações oferecem recompensas e sanções adicionais para os motivar a cumprir o código.

Alguns exemplos:

 * [Oxford Munich](http://www.code-of-ethics.org/code-of-conduct/) Código de ética
 * [Data Science Association](http://datascienceassn.org/code-of-conduct.html) Código de conduta (criado em 2013)
 * [Código de Ética e Conduta Profissional da ACM](https://www.acm.org/code-of-ethics) (desde 1993)

> 🚨 Pertences a uma organização profissional de engenharia ou ciência de dados? Explora o respetivo site para ver se define um código de ética profissional. O que revela esse código sobre os seus princípios éticos? Como é que a organização «incentiva» os membros a cumprir o código?

### 2. Listas de verificação ética

Embora os códigos profissionais definam a _conduta ética_ exigida aos profissionais, têm [limitações conhecidas](https://resources.oreilly.com/examples/0636920203964/blob/master/of_oaths_and_checklists.md) no que respeita à aplicação, sobretudo em projetos de grande escala. Em vez disso, muitos especialistas em Ciência de Dados [defendem a utilização de listas de verificação](https://resources.oreilly.com/examples/0636920203964/blob/master/of_oaths_and_checklists.md), que podem **associar princípios a práticas** de forma mais determinística e prática. 

As listas de verificação transformam perguntas em tarefas de «sim/ou não» que podem ser operacionalizadas e acompanhadas como parte dos processos habituais de lançamento de produtos. 

Alguns exemplos:

 * [Deon](https://deon.drivendata.org/) - uma lista de verificação ética de dados para fins gerais, criada com base em [recomendações do setor](https://deon.drivendata.org/#checklist-citations) e com uma ferramenta de linha de comandos para facilitar a integração.
 * [Lista de verificação de auditoria de privacidade](https://cyber.harvard.edu/ecommerce/privacyaudit.html) - fornece orientações gerais sobre práticas de tratamento da informação, do ponto de vista da exposição jurídica e social.
 * [Lista de verificação da equidade em IA](https://www.microsoft.com/en-us/research/project/ai-fairness-checklist/) - criada por profissionais de IA para apoiar a adoção e integração de verificações de equidade nos ciclos de desenvolvimento de IA.
 * [22 perguntas sobre ética em dados e IA](https://medium.com/the-organization/22-questions-for-ethics-in-data-and-ai-efb68fd19429) - um quadro mais aberto, estruturado para a exploração inicial de questões éticas relacionadas com a conceção, a implementação e o contexto organizacional.

### 3. Regulamentação ética

A ética consiste em definir valores partilhados e fazer o que é correto _voluntariamente_. **A conformidade** consiste em _cumprir a lei_ quando e onde esta se aplica. **A governação** abrange, em termos gerais, todas as formas como as organizações funcionam para fazer cumprir os princípios éticos e cumprir as leis estabelecidas.

Atualmente, a governação assume duas formas nas organizações. Em primeiro lugar, consiste em definir princípios de **IA ética** e estabelecer práticas para operacionalizar a sua adoção em todos os projetos relacionados com IA na organização. Em segundo lugar, consiste em cumprir todos os **regulamentos de proteção de dados** aplicáveis nas regiões onde a organização opera.

Exemplos de regulamentos de proteção de dados e privacidade:

 * `1974`, [Lei de Privacidade dos EUA](https://www.justice.gov/opcl/privacy-act-1974) - regula a _administração federal._ no que respeita à recolha, utilização e divulgação de informações pessoais.
 * `1996`, [Lei dos EUA sobre Portabilidade e Responsabilidade dos Seguros de Saúde (HIPAA)](https://www.cdc.gov/phlp/publications/topic/hipaa.html) - protege os dados pessoais de saúde.
 * `1998`, [Lei dos EUA sobre a Proteção da Privacidade das Crianças na Internet (COPPA)](https://www.ftc.gov/enforcement/rules/rulemaking-regulatory-reform-proceedings/childrens-online-privacy-protection-rule) - protege a privacidade dos dados de crianças com menos de 13 anos.
 * `2018`, [Regulamento Geral sobre a Proteção de Dados (RGPD)](https://gdpr-info.eu/) - estabelece direitos dos utilizadores e protege os dados e a privacidade.
 * `2018`, [Lei da Privacidade do Consumidor da Califórnia (CCPA)](https://www.oag.ca.gov/privacy/ccpa) concede aos consumidores mais _direitos_ sobre os seus (dados) pessoais.
 * `2021`, a lei chinesa [de Proteção de Informações Pessoais](https://www.reuters.com/world/china/china-passes-new-personal-data-privacy-law-take-effect-nov-1-2021-08-20/) foi aprovada e entrou em vigor a 1 de novembro de 2021. Trata-se de um marco histórico, não de um resumo de todas as obrigações atualmente em vigor. Consulta a lei e as orientações do regulador aplicáveis à tua jurisdição e à data em questão.

> 🚨 A União Europeia definiu o RGPD (Regulamento Geral sobre a Proteção de Dados) continua a ser um dos regulamentos de privacidade de dados mais influentes da atualidade. Sabias que também define [8 direitos dos utilizadores](https://www.freeprivacypolicy.com/blog/8-user-rights-gdpr) para proteger a privacidade digital e os dados pessoais dos cidadãos? Descobre quais são e porque são importantes.


### 4. Cultura ética

Nota que continua a existir uma lacuna intangível entre _a conformidade_ (— fazer o suficiente para cumprir «a letra da lei» —) e abordar [problemas sistémicos](https://www.coursera.org/learn/data-science-ethics/home/week/4) (como a rigidez, a assimetria da informação e a desigualdade distributiva) que podem acelerar a instrumentalização da IA. 

Para tal, é necessário adotar [abordagens colaborativas para definir culturas éticas](https://towardsdatascience.com/why-ai-ethics-requires-a-culture-driven-approach-26f451afa29f) que criem ligações emocionais e valores partilhados consistentes _nas organizações_ do setor. Isto exige culturas de ética de dados mais [formalizadas](https://www.codeforamerica.org/news/formalizing-an-ethical-data-culture/) nas organizações, permitindo que _qualquer pessoa_ possa [acionar o cordão Andon](https://en.wikipedia.org/wiki/Andon_(manufacturing)) (para assinalar preocupações éticas numa fase inicial do processo) e fazendo das _avaliações éticas_ (por exemplo, no recrutamento) um critério fundamental na formação de equipas para projetos de IA.

---

## [Questionário pós-aula](https://ff-quizzes.netlify.app/en/ds/quiz/3) 🎯

## Revisão e estudo autónomo 

Os cursos e os livros ajudam a compreender os principais conceitos e desafios éticos, enquanto os estudos de caso e as ferramentas ajudam a aplicar práticas de ética em contextos reais. Eis alguns recursos para começar.

* [Aprendizagem automática para principiantes](https://github.com/microsoft/ML-For-Beginners/blob/main/1-Introduction/3-fairness/README.md) - uma lição sobre equidade, da Microsoft.
* [Princípios de IA responsável](https://docs.microsoft.com/en-us/learn/modules/responsible-ai-principles/) - percurso de aprendizagem gratuito do Microsoft Learn.
* [Ética e Ciência de Dados](https://resources.oreilly.com/examples/0636920203964) - livro eletrónico da O'Reilly (M. Loukides, H. Mason e outros)
* [Ética da Ciência de Dados](https://www.coursera.org/learn/data-science-ethics#syllabus) - curso em linha da Universidade do Michigan.
* [Ethics Unwrapped](https://ethicsunwrapped.utexas.edu/case-studies) - estudos de caso da Universidade do Texas.

## Trabalho

[Escreve um estudo de caso sobre ética de dados](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->