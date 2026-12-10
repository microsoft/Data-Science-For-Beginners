# Definir a Ciência de Dados

| ![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/pt-PT/01-Definitions.1b14ddc9525dc0d9.webp) |
| :----------------------------------------------------------------------------------------------------: |
|              Definir a Ciência de Dados - _Nota visual de [@nitya](https://twitter.com/nitya)_               |

---

[![Vídeo sobre a definição de Ciência de Dados](../../../../translated_images/pt-PT/video-def-ds.6623ee2392ef1abf.webp)](https://youtu.be/beZ7Mb_oz9I)

## [Questionário pré-aula](https://ff-quizzes.netlify.app/en/ds/quiz/0)

## O que são dados?
No nosso dia a dia, estamos constantemente rodeados de dados. O texto que está a ler agora são dados. A lista de números de telefone dos seus amigos no seu smartphone são dados, tal como a hora apresentada no seu relógio. Enquanto seres humanos, lidamos naturalmente com dados ao contar o dinheiro que temos ou ao escrever cartas aos nossos amigos.

No entanto, os dados tornaram-se muito mais importantes com a criação dos computadores. A principal função dos computadores é efetuar cálculos, mas precisam de dados sobre os quais operar. Por isso, precisamos de compreender como os computadores armazenam e processam dados.

Com o aparecimento da Internet, o papel dos computadores enquanto dispositivos de tratamento de dados aumentou. Se pensarmos bem, usamos cada vez mais os computadores para processar dados e comunicar, em vez de efetuar cálculos propriamente ditos. Quando escrevemos um e-mail a um amigo ou procuramos informação na Internet, estamos essencialmente a criar, armazenar, transmitir e manipular dados.
> Consegue recordar-se da última vez que usou um computador para efetuar um cálculo? 

## O que é a Ciência de Dados?

Na [Wikipédia](https://en.wikipedia.org/wiki/Data_science), **Ciência de Dados** é definida como *um campo científico que utiliza métodos científicos para extrair conhecimento e informações relevantes de dados estruturados e não estruturados, e aplicar esse conhecimento e essas informações em que se pode agir numa ampla variedade de domínios de aplicação*. 

Esta definição destaca os seguintes aspetos importantes da ciência de dados:

* O principal objetivo da ciência de dados é **extrair conhecimento** dos dados, ou seja, **compreender** os dados, encontrar relações ocultas e construir um **modelo**.
* A ciência de dados utiliza **métodos científicos**, como a probabilidade e a estatística. Na verdade, quando o termo *ciência de dados* foi introduzido, algumas pessoas defendiam que era apenas um novo nome mais apelativo para a estatística. Hoje em dia, tornou-se evidente que o campo é muito mais abrangente.    
* O conhecimento obtido deve ser aplicado para produzir **informações em que se pode agir**, ou seja, informações práticas que possam ser aplicadas a situações empresariais reais.
* Devemos ser capazes de trabalhar tanto com dados **estruturados** como **não estruturados** . Voltaremos a abordar os diferentes tipos de dados mais adiante no curso.
* **Domínio de aplicação** é um conceito importante, e os cientistas de dados precisam muitas vezes de ter pelo menos algum conhecimento especializado no domínio do problema, por exemplo: finanças, medicina, marketing, etc.

> Outro aspeto importante da Ciência de Dados é o estudo da forma como os dados podem ser recolhidos, armazenados e manipulados com computadores. Enquanto a estatística nos fornece fundamentos matemáticos, a ciência de dados aplica conceitos matemáticos para efetivamente extrair informações relevantes dos dados.

Uma das formas (atribuída a [Jim Gray](https://en.wikipedia.org/wiki/Jim_Gray_(computer_scientist))) de encarar a ciência de dados é considerá-la um paradigma científico autónomo:
* **Empírico**, em que nos baseamos sobretudo em observações e resultados de experiências
* **Teórico**, em que surgem novos conceitos a partir do conhecimento científico existente
* **Computacional**, em que descobrimos novos princípios com base em experiências computacionais
* **Orientado por dados**, baseado na descoberta de relações e padrões nos dados  

## Outros campos relacionados

Como os dados estão presentes em todo o lado, a própria ciência de dados é também um campo abrangente, que toca em muitas outras disciplinas.

<dl>
<dt>Bases de dados</dt>
<dd>
Uma questão essencial é <b>como armazenar</b> os dados, ou seja, como estruturá-los de forma a permitir um processamento mais rápido. Existem diferentes tipos de bases de dados que armazenam dados estruturados e não estruturados, que <a href="../../2-Working-With-Data/README.md">abordaremos no nosso curso</a>.
</dd>
<dt>Big Data</dt>
<dd>
Muitas vezes precisamos de armazenar e processar quantidades muito grandes de dados com uma estrutura relativamente simples. Existem abordagens e ferramentas específicas para armazenar esses dados de forma distribuída num cluster de computadores e processá-los eficientemente.
</dd>
<dt>Aprendizagem automática</dt>
<dd>
Uma forma de compreender os dados é <b>construir um modelo</b> capaz de prever um resultado pretendido. O desenvolvimento de modelos a partir de dados chama-se <b>aprendizagem automática</b>. Para saber mais, pode consultar o nosso <a href="https://aka.ms/ml-beginners">Machine Learning for Beginners</a> .
</dd>
<dt>Inteligência artificial</dt>
<dd>
A inteligência artificial (IA) também se baseia em dados e envolve a construção de modelos de elevada complexidade que imitam os processos de pensamento humanos. A aprendizagem automática é uma área da IA. Os métodos de IA permitem-nos frequentemente transformar dados não estruturados (por exemplo, linguagem natural) em informações estruturadas.
</dd>
<dt>Visualização</dt>
<dd>
Grandes quantidades de dados são incompreensíveis para um ser humano, mas, quando criamos visualizações úteis com esses dados, conseguimos compreendê-los melhor e tirar algumas conclusões. Assim, é importante conhecer várias formas de visualizar informação — algo que abordaremos na <a href="../../3-Data-Visualization/README.md">Secção 3</a> do nosso curso. Os campos relacionados incluem também a <b>infografia</b>e a <b>interação humano-computador</b> em geral. 
</dd>
</dl>

## Tipos de dados

Como já referimos, os dados estão em todo o lado. Só precisamos de os captar da forma correta!  É útil distinguir entre dados **estruturados** e **não estruturados** . Os primeiros são geralmente representados de uma forma bem estruturada, frequentemente numa tabela ou em várias tabelas, enquanto os segundos são apenas uma coleção de ficheiros. Por vezes, também podemos falar de dados **semiestruturados** , que possuem algum tipo de estrutura que pode variar bastante.

| Estruturados                                                                   | Semiestruturados                                                                                | Não estruturados                            |
| ---------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------- | --------------------------------------- |
| Lista de pessoas com os respetivos números de telefone                                      | Páginas da Wikipédia com ligações                                                                     | Texto da Encyclopedia Britannica        |
| Temperatura em todas as divisões de um edifício, a cada minuto, nos últimos 20 anos | Coleção de artigos científicos em formato JSON com autores, data de publicação e resumo | Partilha de ficheiros com documentos empresariais     |
| Dados sobre a idade e o género de todas as pessoas que entram no edifício                  | Páginas da Internet                                                                                 | Fluxo de vídeo bruto de uma câmara de vigilância |

## Onde obter dados

Existem muitas fontes possíveis de dados e seria impossível enumerá-las todas! No entanto, vamos mencionar alguns dos locais habituais onde pode obter dados:

* **Estruturados**
  - **Internet das Coisas** (IoT), incluindo dados de diferentes sensores, como sensores de temperatura ou de pressão, fornece muitos dados úteis. Por exemplo, se um edifício de escritórios estiver equipado com sensores IoT, podemos controlar automaticamente o aquecimento e a iluminação para minimizar os custos. 
  - **Inquéritos** que pedimos aos utilizadores que preencham após uma compra ou depois de visitarem um site.
  - **A análise do comportamento** pode, por exemplo, ajudar-nos a compreender até que ponto um utilizador explora um site e qual é a razão habitual para o abandonar.
* **Não estruturados**
  - **Os textos** podem ser uma fonte rica de informações, como uma **pontuação geral de sentimento**, ou permitir a extração de palavras-chave e do respetivo significado semântico.
  - **Imagens** ou **vídeo**. Um vídeo de uma câmara de vigilância pode ser usado para estimar o trânsito na estrada e informar as pessoas sobre potenciais congestionamentos.
  - Os **registos de um servidor Web** podem ser usados para compreender quais as páginas do nosso site mais visitadas e durante quanto tempo.
* Semiestruturados
  - **Os grafos de redes sociais** podem ser excelentes fontes de dados sobre as personalidades dos utilizadores e a potencial eficácia na divulgação de informação.
  - Quando temos um conjunto de fotografias de uma festa, podemos tentar extrair dados sobre a **dinâmica de grupo** construindo um grafo das pessoas que tiram fotografias umas com as outras.

Ao conhecer diferentes fontes possíveis de dados, pode pensar em vários cenários em que as técnicas de ciência de dados podem ser aplicadas para compreender melhor a situação e melhorar os processos empresariais. 

## O que pode fazer com os dados

Na Ciência de Dados, concentramo-nos nas seguintes etapas do percurso dos dados:

<dl>
<dt>1) Aquisição de dados</dt>
<dd>
O primeiro passo é recolher os dados. Embora em muitos casos possa ser um processo simples, como quando os dados chegam a uma base de dados a partir de uma aplicação Web, por vezes precisamos de usar técnicas especiais. Por exemplo, os dados de sensores IoT podem ser excessivos, pelo que é boa prática usar pontos de entrada com armazenamento temporário, como o IoT Hub, para recolher todos os dados antes do processamento posterior.
</dd>
<dt>2) Armazenamento de dados</dt>
<dd>
Armazenar dados pode ser um desafio, sobretudo quando falamos de big data. Ao decidir como armazenar os dados, faz sentido antecipar a forma como os poderá querer consultar no futuro. Existem várias formas de armazenar dados:
<ul>
<li>Uma base de dados relacional armazena uma coleção de tabelas e utiliza uma linguagem especial chamada SQL para as consultar. Normalmente, as tabelas são organizadas em diferentes grupos chamados esquemas. Em muitos casos, precisamos de converter os dados do seu formato original para que se ajustem ao esquema.</li>
<li><a href="https://en.wikipedia.org/wiki/NoSQL">Uma base de dados NoSQL</a> como a <a href="https://azure.microsoft.com/services/cosmos-db/?WT.mc_id=academic-77958-bethanycheum">CosmosDB</a>, não impõe esquemas aos dados e permite armazenar dados mais complexos, por exemplo, documentos JSON hierárquicos ou grafos. No entanto, as bases de dados NoSQL não têm as amplas capacidades de consulta do SQL e não conseguem impor a integridade referencial, ou seja, regras sobre a forma como os dados são estruturados em tabelas e sobre as relações entre tabelas.</li>
<li><a href="https://en.wikipedia.org/wiki/Data_lake">Data Lake</a> é uma forma de armazenamento utilizada para grandes coleções de dados em bruto e não estruturados. Os data lakes são frequentemente utilizados com big data, quando não é possível guardar todos os dados numa única máquina e estes têm de ser armazenados e processados por um cluster de servidores. <a href="https://en.wikipedia.org/wiki/Apache_Parquet">Parquet</a> é um formato de dados frequentemente utilizado em conjunto com big data.</li> 
</ul>
</dd>
<dt>3) Processamento de dados</dt>
<dd>
Esta é a parte mais estimulante do percurso dos dados e envolve a sua conversão do formato original para um formato que possa ser utilizado para visualização/treino de modelos. Ao lidar com dados não estruturados, como texto ou imagens, podemos precisar de usar algumas técnicas de IA para extrair <b>características</b> dos dados, convertendo-os assim para um formato estruturado.
</dd>
<dt>4) Visualização / Interpretação humana</dt>
<dd>
Muitas vezes, para compreender os dados, precisamos de os visualizar. Tendo ao nosso dispor muitas técnicas de visualização diferentes, podemos encontrar a representação adequada para obter uma conclusão. Frequentemente, um cientista de dados precisa de «brincar com os dados», visualizando-os várias vezes e procurando relações. Podemos também usar técnicas estatísticas para testar uma hipótese ou demonstrar uma correlação entre diferentes conjuntos de dados.   
</dd>
<dt>5) Treino de um modelo preditivo</dt>
<dd>
Como o objetivo final da ciência de dados é permitir tomar decisões com base em dados, podemos querer usar técnicas de <a href="http://github.com/microsoft/ml-for-beginners">aprendizagem automática</a> para construir um modelo preditivo. Podemos depois utilizá-lo para fazer previsões com novos conjuntos de dados com estruturas semelhantes.
</dd>
</dl>

Naturalmente, consoante os dados em questão, algumas etapas podem não ser necessárias (por exemplo, quando já temos os dados na base de dados ou quando não precisamos de treinar um modelo), ou algumas etapas podem ser repetidas várias vezes (como o processamento de dados).

## Digitalização e transformação digital

Na última década, muitas empresas começaram a compreender a importância dos dados na tomada de decisões empresariais. Para aplicar os princípios da ciência de dados à gestão de uma empresa, é primeiro necessário recolher alguns dados, ou seja, converter os processos empresariais para formato digital. Isto é conhecido como **digitalização**.  A aplicação de técnicas de ciência de dados a estes dados para orientar decisões pode conduzir a aumentos significativos de produtividade (ou até a uma mudança de rumo do negócio), num processo chamado **transformação digital**.

Consideremos um exemplo. Suponhamos que temos um curso de ciência de dados (como este) que disponibilizamos online aos alunos e que queremos usar a ciência de dados para o melhorar. Como podemos fazê-lo?

Podemos começar por perguntar «O que pode ser digitalizado?». A forma mais simples seria medir o tempo que cada aluno demora a concluir cada módulo e avaliar os conhecimentos adquiridos através de um teste de escolha múltipla no final de cada módulo. Calculando o tempo médio de conclusão de todos os alunos, podemos descobrir quais os módulos que lhes causam mais dificuldades e trabalhar para os simplificar.

> Poderá argumentar que esta abordagem não é ideal, porque os módulos podem ter comprimentos diferentes. Provavelmente, será mais justo dividir o tempo pelo comprimento do módulo (em número de caracteres)e comparar antes esses valores.

Quando começamos a analisar os resultados de testes de escolha múltipla, podemos tentar determinar quais os conceitos que os alunos têm dificuldade em compreender e usar essa informação para melhorar o conteúdo. Para isso, precisamos de conceber os testes de forma a que cada pergunta corresponda a um determinado conceito ou bloco de conhecimento.

Se quisermos complicar ainda mais as coisas, podemos representar graficamente o tempo que demora cada módulo em função da faixa etária dos alunos. Poderemos descobrir que, para algumas faixas etárias, demora um tempo excessivamente longo a concluir o módulo, ou que os alunos desistem antes de o concluir. Isto pode ajudar-nos a recomendar faixas etárias para o módulo e a minimizar a insatisfação das pessoas causada por expectativas erradas.

## 🚀 Desafio

Neste desafio, vamos tentar encontrar conceitos relevantes para a área da Ciência de Dados através da análise de textos. Vamos obter um artigo da Wikipédia sobre Ciência de Dados, descarregar e processar o texto e, em seguida, criar uma nuvem de palavras como esta:

![Nuvem de palavras sobre Ciência de Dados](../../../../translated_images/pt-PT/ds_wordcloud.664a7c07dca57de0.webp)

Visite [`notebook.ipynb`](../../../../1-Introduction/01-defining-data-science/notebook.ipynb ':ignore') para ler o código. Também pode executar o código e ver como realiza todas as transformações de dados em tempo real. 

> Se não sabe como executar código num Jupyter Notebook, consulte [este artigo](https://soshnikov.com/education/how-to-execute-notebooks-from-github/).



## [Questionário pós-aula](https://ff-quizzes.netlify.app/en/ds/quiz/1)

## Trabalhos

* **Tarefa 1**: Modifique o código acima para descobrir conceitos relacionados com as áreas de **Big Data** e **Aprendizagem Automática**
* **Tarefa 2**: [Pense em cenários de Ciência de Dados](assignment.md)

## Créditos

Esta lição foi elaborada com ♥️ por [Dmitry Soshnikov](http://soshnikov.com)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->