# Ciência de Dados no Mundo Real

| ![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/pt-PT/20-DataScience-RealWorld.976976229ee11342.webp) |
| :--------------------------------------------------------------------------------------------------------------: |
|               Ciência de Dados no Mundo Real - _Sketchnote de [@nitya](https://twitter.com/nitya)_               |

Estamos quase no fim desta jornada de aprendizagem!

Começámos por definir ciência de dados e ética, explorámos várias ferramentas e técnicas de análise e visualização de dados, revimos o ciclo de vida da ciência de dados e analisámos a expansão e automatização dos fluxos de trabalho de ciência de dados com serviços de computação na cloud. Por isso, provavelmente está a perguntar-se: _"Como posso aplicar exatamente tudo o que aprendi a contextos do mundo real?"_

Nesta lição, exploraremos aplicações reais da ciência de dados em vários setores e analisaremos exemplos específicos nos contextos da investigação, das humanidades digitais e da sustentabilidade. Veremos oportunidades para projetos de estudantes e concluiremos com recursos úteis para continuar a sua jornada de aprendizagem!

## Questionário antes da aula

## [Questionário antes da aula](https://ff-quizzes.netlify.app/en/ds/quiz/38)

## Ciência de Dados + Indústria

Graças à democratização da IA, os programadores estão agora a considerar mais fácil conceber e integrar a tomada de decisões baseada em IA e as perspetivas baseadas em dados nas experiências dos utilizadores e nos fluxos de trabalho de desenvolvimento. Eis alguns exemplos de como a ciência de dados é «aplicada» a aplicações do mundo real em vários setores:

 * [Tendências da Gripe da Google](https://www.wired.com/2015/10/can-learn-epic-failure-google-flu-trends/) utilizou ciência de dados para correlacionar termos de pesquisa com tendências da gripe. Embora a abordagem tivesse falhas, chamou a atenção para as possibilidades (e os desafios) das previsões de saúde baseadas em dados.

 * [Previsões de Rotas da UPS](https://www.technologyreview.com/2018/11/21/139000/how-ups-uses-ai-to-outsmart-bad-weather/) - explica como a UPS utiliza ciência de dados e aprendizagem automática para prever rotas de entrega ideais, tendo em conta as condições meteorológicas, os padrões de tráfego, os prazos de entrega e muito mais.

 * [Visualização de Rotas de Táxi de Nova Iorque](http://chriswhong.github.io/nyctaxi/) - os dados recolhidos ao abrigo das [leis de liberdade de informação](https://chriswhong.com/open-data/foil_nyc_taxi/) ajudaram a visualizar um dia na vida dos táxis de Nova Iorque, permitindo-nos compreender como circulam pela cidade movimentada, quanto ganham e a duração das viagens durante cada período de 24 horas.

 * [Ambiente de Trabalho de Ciência de Dados da Uber](https://eng.uber.com/dsw/) - utiliza dados (sobre os locais de recolha e entrega, a duração das viagens, as rotas preferidas, etc.,) recolhidos em milhões de viagens da Uber *diariamente* para criar uma ferramenta de análise de dados que ajude nas decisões sobre preços, segurança, deteção de fraude e navegação.

 * [Análise de Dados Desportivos](https://towardsdatascience.com/scope-of-analytics-in-sports-world-37ed09c39860) - centra-se na _análise preditiva_ (análise de equipas e jogadores - pense em [Moneyball](https://datasciencedegree.wisconsin.edu/blog/moneyball-proves-importance-big-data-big-ideas/) - e gestão de adeptos) e _visualização de dados_ (painéis de controlo de equipas e adeptos, jogos, etc.,) com aplicações como prospeção de talentos, apostas desportivas e gestão de inventário/e gestão de recintos.

 * [Ciência de Dados na Banca](https://data-flair.training/blogs/data-science-in-banking/) - destaca o valor da ciência de dados no setor financeiro, com aplicações que vão desde a modelação de risco e a deteção de fraude até à segmentação de clientes, previsões em tempo real e sistemas de recomendação. A análise preditiva também impulsiona medidas essenciais como as [pontuações de crédito](https://dzone.com/articles/using-big-data-and-predictive-analytics-for-credit).

 * [Ciência de Dados nos Cuidados de Saúde](https://data-flair.training/blogs/data-science-in-healthcare/) - destaca aplicações como imagiologia médica (por exemplo, RM, raio X, TAC), genómica (sequenciação de ADN), desenvolvimento de medicamentos (avaliação de risco, previsão de sucesso), análise preditiva (cuidados ao paciente e logística de fornecimento), acompanhamento e prevenção de doenças, etc.

![Aplicações da Ciência de Dados no Mundo Real](../../../../translated_images/pt-PT/data-science-applications.4e5019cd8790ebac.webp) Crédito da imagem: [Data Flair: 6 Aplicações Incríveis da Ciência de Dados ](https://data-flair.training/blogs/data-science-applications/)

A figura apresenta outros domínios e exemplos de aplicação de técnicas de ciência de dados. Quer explorar outras aplicações? Consulte a secção [Revisão e estudo autónomo](?id=review-amp-self-study) abaixo.

## Ciência de Dados + Investigação

| ![ Sketchnote de [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/pt-PT/20-DataScience-Research.da434814c51b4ef8.webp) |
| :---------------------------------------------------------------------------------------------------------------: |
|              Ciência de Dados e Investigação - _Sketchnote de [@nitya](https://twitter.com/nitya)_              |

Embora as aplicações no mundo real se centrem frequentemente em casos de utilização industrial em grande escala, _investigação_ as aplicações e os projetos podem ser úteis de duas perspetivas:

* _oportunidades de inovação_ - explorar a prototipagem rápida de conceitos avançados e testar experiências de utilizador para aplicações de próxima geração.
* _desafios de implementação_ - investigar potenciais danos ou consequências não intencionais das tecnologias de ciência de dados em contextos do mundo real.

Para os estudantes, estes projetos de investigação podem proporcionar oportunidades de aprendizagem e colaboração que podem melhorar a compreensão do tema e alargar a sensibilização e o envolvimento com pessoas ou equipas relevantes que trabalham em áreas de interesse. Então, como são os projetos de investigação e como podem ter impacto?

Vejamos um exemplo: o [Estudo Gender Shades do MIT](http://gendershades.org/overview.html) de Joy Buolamwini (MIT Media Labs) com um [artigo de investigação de referência](http://proceedings.mlr.press/v81/buolamwini18a/buolamwini18a.pdf) coescrito com Timnit Gebru (então na Microsoft Research) que se centrou em 

 * **O quê:** O objetivo do projeto de investigação era _avaliar o enviesamento presente nos algoritmos e conjuntos de dados de análise facial automatizada_ com base no género e no tom de pele. 
 * **Porquê:** A análise facial é utilizada em áreas como a aplicação da lei, a segurança aeroportuária, os sistemas de contratação e outras — contextos em que classificações imprecisas (por exemplo, devido a enviesamento) podem causar potenciais danos económicos e sociais às pessoas ou grupos afetados. Compreender (e eliminar ou atenuar) os enviesamentos é essencial para garantir a equidade na utilização.
 * **Como:** Os investigadores reconheceram que os conjuntos de dados de referência existentes utilizavam predominantemente indivíduos de pele mais clara e organizaram um novo conjunto de dados com (mais de 1000 imagens) que era _mais equilibrado_ em termos de género e tom de pele. O conjunto de dados foi utilizado para avaliar a precisão de três produtos de classificação de género (da Microsoft, IBM e Face++). 

Os resultados mostraram que, embora a precisão global da classificação fosse boa, havia uma diferença notória nas taxas de erro entre os vários subgrupos — com **a atribuição incorreta de género** a ser mais frequente para mulheres ou pessoas com tons de pele mais escuros, o que indicava enviesamento.

**Principais resultados:** Chamou a atenção para a necessidade de a ciência de dados utilizar conjuntos de dados mais _representativos_ (com subgrupos equilibrados) e de equipas mais _inclusivas_ (com origens diversas) para reconhecer e eliminar ou atenuar esses enviesamentos mais cedo nas soluções de IA. Esforços de investigação como este também são fundamentais para muitas organizações definirem princípios e práticas de _IA responsável_ para melhorar a equidade em todos os seus produtos e processos de IA.


**Quer saber mais sobre iniciativas de investigação relevantes na Microsoft?** 

* Consulte [Projetos de Investigação da Microsoft](https://www.microsoft.com/research/research-area/artificial-intelligence/?facet%5Btax%5D%5Bmsr-research-area%5D%5B%5D=13556&facet%5Btax%5D%5Bmsr-content-type%5D%5B%5D=msr-project) sobre Inteligência Artificial.
* Explore projetos de estudantes da [Microsoft Research Data Science Summer School](https://www.microsoft.com/en-us/research/academic-program/data-science-summer-school/).
* Consulte o [Fairlearn](https://fairlearn.org/) e as [iniciativas de Responsible AI](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1%3aprimaryr6) .



## Ciência de Dados + Humanidades

| ![ Esquema visual de [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/pt-PT/20-DataScience-Humanities.1d1a155f4d12a667.webp) |
| :---------------------------------------------------------------------------------------------------------------: |
|              Ciência de Dados e Humanidades Digitais - _Esquema visual de [@nitya](https://twitter.com/nitya)_              |


As Humanidades Digitais [foram definidas](https://digitalhumanities.stanford.edu/about-dh-stanford) como «um conjunto de práticas e abordagens que combinam métodos computacionais com investigação humanística». [Projetos de Stanford](https://digitalhumanities.stanford.edu/projects) como _"rebooting history"_ e _"poetic thinking"_ ilustram a ligação entre [as Humanidades Digitais e a Ciência de Dados](https://digitalhumanities.stanford.edu/digital-humanities-and-data-science) — destacando técnicas como a análise de redes, a visualização de informação e a análise espacial e textual, que nos podem ajudar a revisitar conjuntos de dados históricos e literários para obter novas perspetivas e ideias.

*Quer explorar e desenvolver um projeto nesta área?*

Consulte [«Emily Dickinson and the Meter of Mood»](https://gist.github.com/jlooper/ce4d102efd057137bc000db796bfd671), uma exploração histórica guiada por [Jen Looper](https://twitter.com/jenlooper). Explora como a análise de texto nos pode ajudar a colocar novas questões sobre poesia conhecida, como, por exemplo, se as pontuações de sentimento variam entre poemas associados a diferentes estações do ano. Uma pontuação de sentimento descreve a interpretação que um modelo faz do texto: não determina o estado mental do autor nem demonstra que uma estação do ano tenha causado uma alteração do tom.

Utilize a exploração guiada para debater estas etapas do ciclo de vida, em vez de tratar a configuração de serviços, mais antiga, como instruções atuais de implementação:

 * [`Data Acquisition`](https://gist.github.com/jlooper/ce4d102efd057137bc000db796bfd671#acquiring-the-dataset) - para recolher um conjunto de dados relevante para análise. As opções incluem utilizar uma API ( por exemplo, [Poetry DB API](https://poetrydb.org/index.html)) ou recolher dados de páginas Web  (por exemplo, [Project Gutenberg](https://www.gutenberg.org/files/12242/12242-h/12242-h.htm)) utilizando ferramentas como [Scrapy](https://scrapy.org/).
 * [`Data Cleaning`](https://gist.github.com/jlooper/ce4d102efd057137bc000db796bfd671#clean-the-data) - explica como o texto pode ser formatado, limpo e simplificado com ferramentas básicas como o Visual Studio Code e o Microsoft Excel.
 * [`Data Analysis`](https://gist.github.com/jlooper/ce4d102efd057137bc000db796bfd671#working-with-the-data-in-a-notebook) - explica como podemos agora importar o conjunto de dados para «Notebooks» para o analisar com pacotes Python (como pandas, numpy e matplotlib) para organizar e visualizar os dados.
 * [`Sentiment Analysis`](https://gist.github.com/jlooper/ce4d102efd057137bc000db796bfd671#sentiment-analysis-using-cognitive-services) - ilustra uma integração histórica de análise de texto. Compare os resultados com a leitura dos poemas por pessoas e pondere como a linguagem figurativa, o contexto histórico e o enviesamento na seleção afetam a interpretação.

A análise de sentimentos e a extração de opiniões do Azure Language têm [a descontinuação prevista para 31 de março de 2029](https://learn.microsoft.com/azure/ai-services/language-service/sentiment-opinion-mining/overview). As orientações do serviço encaminham os novos projetos para o Microsoft Foundry. Para uma introdução opcional a esse tópico distinto, consulte [Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners); as lições sobre a cloud deste curso continuam a utilizar o Azure Machine Learning clássico.

Utilize as técnicas de análise e visualização local das lições anteriores para comparar padrões no texto, documentar a incerteza e propor outra questão. Não é necessária qualquer implementação na cloud para esta discussão.

> Pode utilizar algumas das ferramentas do [conjunto de ferramentas de Humanidades Digitais](https://github.com/Digital-Humanities-Toolkit) para explorar estas linhas de investigação


## Ciência de Dados + Sustentabilidade

Nesta atividade, recorra às lições sobre o ciclo de vida e a visualização para avaliar
um exemplo geoespacial público. Irá registar uma consulta delimitada, interpretar uma
visualização e explicar as suas limitações. Basta utilizar um navegador; a tarefa
também disponibiliza uma alternativa de análise crítica offline, caso não seja possível utilizar o serviço público.

| ![ Esquema visual de [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/pt-PT/20-DataScience-Sustainability.d4097bc684431da6.webp) |
| :---------------------------------------------------------------------------------------------------------------: |
|              Ciência de Dados e Sustentabilidade - _Esquema visual de [@nitya](https://twitter.com/nitya)_              |

A [Agenda 2030 para o Desenvolvimento Sustentável](https://sdgs.un.org/2030agenda) — adotada por todos os membros das Nações Unidas em 2015 — identifica 17 objetivos, incluindo alguns centrados em **Proteger o Planeta** da degradação e dos efeitos das alterações climáticas. A [iniciativa Microsoft Sustainability](https://www.microsoft.com/en-us/sustainability) apoia estes objetivos ao explorar formas de as soluções tecnológicas contribuírem para futuros mais sustentáveis, com um [foco em 4 objetivos](https://dev.to/azure/a-visual-guide-to-sustainable-software-engineering-53hh) — ser carbono negativo, positivo em termos de água, produzir zero resíduos e promover a biodiversidade até 2030.

A resposta a estes desafios exige escolhas ponderadas quanto à escala e às evidências.
Comece pelo [Planetary Computer Catalog](https://planetarycomputer.microsoft.com/catalog)
público e pelo [Explorer](https://planetarycomputer.microsoft.com/explore), não por um ambiente de computação pago. O
ambiente [STAC API](https://planetarycomputer.microsoft.com/docs/reference/stac/)
permite pesquisar metadados por localização e data. STAC significa SpatioTemporal Asset
Catalog: uma forma normalizada de descrever onde e quando existem observações geoespaciais.

Para um exemplo delimitado, examine
[Landsat Collection 2 Level-2](https://planetarycomputer.microsoft.com/catalog/landsat-c2-l2),
escolha uma pequena área à volta de Seattle e um intervalo de datas em julho de 2023 e apresente uma
cena. Registe o identificador do item da coleção,/a área, as datas, as bandas e as opções de apresentação.
A cobertura de nuvens, a resolução do sensor, a estação do ano e a escala de cores escolhida podem afetar tudo aquilo que se pode inferir.
Uma única imagem não permite estabelecer uma tendência climática.

A [tarefa](assignment.md) inclui uma consulta pública de metadados para um único item e uma
alternativa de ilustração local. Nenhuma das opções requer uma subscrição do Azure ou uma conta do Hub.
Leia a licença e a atribuição do fornecedor de cada coleção antes de copiar os recursos; o acesso público não significa que todos os conjuntos de dados tenham os mesmos termos de reutilização.
Os grandes descarregamentos de dados raster, o processamento e a transferência de dados para fora do serviço podem, ainda assim, ter custos.
A 11 de dezembro de 2026, a API do catálogo público devolveu os

metadados do exemplo delimitado, e o seu
ficheiro `rendered_preview` PNG foi obtido e analisado visualmente.
Isto confirma a via de pré-visualização da API pública para uma única cena,/não para todas as coleções nem para a
interface interativa do Explorer. As páginas do Catalog Explorer/devolveram o invólucro da aplicação JavaScript; só isso não
permite **validar** a interação no navegador. O
[Planetary Computer Hub foi descontinuado a 6 de junho de 2024](https://github.com/microsoft/PlanetaryComputer/discussions/347);
o aviso de descontinuação distingue esse serviço de computação alojado dos dados e das APIs públicos.
As instruções históricas do Hub não são pré-requisitos para esta lição.
  
Pense em como pode utilizar a visualização de dados para revelar ou aprofundar conhecimentos relevantes sobre temas como as alterações climáticas e a desflorestação. Ou pense em como esses conhecimentos podem ser utilizados para criar novas experiências para os utilizadores que incentivem mudanças de comportamento e um estilo de vida mais sustentável. 

## Ciência de Dados + Estudantes

Falámos de aplicações no mundo real, na indústria e na investigação, e explorámos exemplos de aplicações da ciência de dados nas humanidades digitais e na sustentabilidade. Então, como pode desenvolver as suas competências e partilhar os seus conhecimentos enquanto principiante em ciência de dados?

Eis alguns exemplos de projetos de estudantes de ciência de dados que o podem inspirar.

 * [Escola de Verão de Ciência de Dados da MSR](https://www.microsoft.com/en-us/research/academic-program/data-science-summer-school/#!projects) com [projetos](https://github.com/msr-ds3) que exploram temas como:
    - [Preconceito racial no uso da força pela polícia](https://www.microsoft.com/en-us/research/video/data-science-summer-school-2019-replicating-an-empirical-analysis-of-racial-differences-in-police-use-of-force/) | [GitHub](https://github.com/msr-ds3/stop-question-frisk)
    - [Fiabilidade do sistema de metro de Nova Iorque](https://www.microsoft.com/en-us/research/video/data-science-summer-school-2018-exploring-the-reliability-of-the-nyc-subway-system/) | [GitHub](https://github.com/msr-ds3/nyctransit)
 * [Digitalizar a cultura material: explorar as distribuições socioeconómicas em Sirkap](https://claremont.maps.arcgis.com/apps/Cascade/index.html?appid=bdf2aef0f45a4674ba41cd373fa23afc)— de [Ornella Altunyan](https://twitter.com/ornelladotcom) e da equipa da Claremont, utilizando [ArcGIS StoryMaps](https://storymaps.arcgis.com/).

## 🚀 Desafio

Procure artigos que recomendem projetos de ciência de dados adequados para principiantes — como [estas 50 áreas temáticas](https://www.upgrad.com/blog/data-science-project-ideas-topics-beginners/) ou [estas 21 ideias para projetos](https://www.intellspot.com/data-science-project-ideas) ou [estes 16 projetos com código-fonte](https://data-flair.training/blogs/data-science-project-ideas/) que pode desconstruir e adaptar. E não se esqueça de escrever no blogue sobre o seu percurso de aprendizagem e de partilhar as suas ideias connosco.

## Questionário pós-aula

## [Questionário pós-aula](https://ff-quizzes.netlify.app/en/ds/quiz/39)

## Revisão e estudo autónomo

Quer explorar mais casos de utilização? Eis alguns artigos relevantes:

 * [17 aplicações e exemplos de ciência de dados](https://builtin.com/data-science/data-science-applications-examples) — julho de 2021
 * [11 aplicações impressionantes da ciência de dados no mundo real](https://myblindbird.com/data-science-applications-real-world/) — maio de 2021
 * [Ciência de dados no mundo real](https://towardsdatascience.com/data-science-in-the-real-world/home) — coleção de artigos
 * [12 aplicações da ciência de dados no mundo real, com exemplos](https://www.scaler.com/blog/data-science-applications/) — maio de 2024
 * Ciência de dados em: [Educação](https://data-flair.training/blogs/data-science-in-education/), [Agricultura](https://data-flair.training/blogs/data-science-in-agriculture/), [Finanças](https://data-flair.training/blogs/data-science-in-finance/), [Cinema](https://data-flair.training/blogs/data-science-at-movies/), [Cuidados de saúde](https://onlinedegrees.sandiego.edu/data-science-health-care/) e muito mais.

## Trabalho

[Explore um conjunto de dados do Planetary Computer](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->