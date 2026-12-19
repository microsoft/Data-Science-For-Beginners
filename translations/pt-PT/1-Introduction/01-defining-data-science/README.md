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
Uma consideração crítica é <b>como armazenar</b> os dados, ou seja, como estruturá-los de forma a permitir um processamento mais rápido. Existem diferentes tipos de bases de dados que armazenam dados estruturados e não estruturados, que <a href="../../2-Working-With-Data/README.md">iremos abordar no nosso curso</a>.
</dd>
<dt>Big Data</dt>
<dd>
Muitas vezes, precisamos de armazenar e processar quantidades muito grandes de dados com uma estrutura relativamente simples. Existem abordagens e ferramentas especiais para armazenar esses dados de forma distribuída num cluster de computadores e processá-los de forma eficiente.
</dd>
<dt>Aprendizagem automática</dt>
<dd>
Uma forma de compreender os dados é <b>criar um modelo</b> capaz de prever um resultado pretendido. O desenvolvimento de modelos a partir de dados chama-se <b>aprendizagem automática</b>. Talvez queira consultar o nosso <a href="https://aka.ms/ml-beginners">Currículo de Aprendizagem Automática para Principiantes</a> para saber mais sobre o assunto.
</dd>
<dt>Inteligência artificial</dt>
<dd>
A inteligência artificial (IA) desenvolve sistemas que executam tarefas como o raciocínio, a perceção e o processamento da linguagem. Algumas abordagens usam modelos aprendidos; outras usam regras explícitas. A aprendizagem automática é uma área da IA. Estes sistemas podem ajudar a extrair informação estruturada de texto ou imagens, mas as suas previsões não demonstram uma compreensão semelhante à humana.
</dd>
<dt>Visualização</dt>
<dd>
Grandes quantidades de dados são incompreensíveis para uma pessoa, mas, quando criamos visualizações úteis com esses dados, conseguimos compreendê-los melhor e tirar algumas conclusões. Assim, é importante conhecer muitas formas de visualizar informação — algo que iremos abordar na <a href="../../3-Data-Visualization/README.md">Secção 3</a> do nosso curso. As áreas relacionadas incluem também <b>infografia</b>, e <b>Interação Humano-Computador</b> em geral. 
</dd>
</dl>

## Tipos de dados

Como já referimos, os dados estão por toda a parte. É útil distinguir entre **estruturados** e **não estruturados** representações. Os dados estruturados seguem um esquema definido, muitas vezes sob a forma de uma tabela ou de um conjunto de tabelas. Os conteúdos não estruturados, como prosa ou uma imagem, não seguem diretamente um esquema tabular. **semiestruturados** dados utilizam características como campos nomeados ou etiquetas, sem necessariamente partilharem uma única disposição fixa de tabela. Um ficheiro pode conter qualquer uma destas representações.

| Estruturados                                                                   | Semiestruturados                                                                                | Não estruturados                            |
| ---------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------- | --------------------------------------- |
| Lista de pessoas com os respetivos números de telefone                                      | Páginas da Wikipédia com ligações                                                                     | Texto da Encyclopaedia Britannica        |
| Temperatura em todas as divisões de um edifício, a cada minuto, nos últimos 20 anos | Coleção de artigos científicos em formato JSON com autores, data de publicação e resumo | Partilha de ficheiros com documentos empresariais     |
| Número de visitantes que entram num edifício por hora                              | Páginas da Internet                                                                                 | Imagens utilizadas com autorização             |

## Onde obter dados

Existem muitas fontes possíveis de dados e seria impossível enumerá-las todas! No entanto, vamos mencionar alguns dos locais habituais onde pode obter dados:

* **Estruturados**
  - **Internet das Coisas** (IoT), que, com dados provenientes de diferentes sensores, como sensores de temperatura ou de pressão, fornece muitos dados úteis. Por exemplo, se um edifício de escritórios estiver equipado com sensores IoT, podemos controlar automaticamente o aquecimento e a iluminação para minimizar os custos. 
  - **Inquéritos** que pedimos aos utilizadores que preencham depois de uma compra ou de visitarem um sítio Web.
  - **Análise do comportamento** pode, por exemplo, ajudar-nos a perceber até que ponto um utilizador explora um sítio e qual é o motivo mais comum para sair do sítio.
* **Não estruturados**
  - **Textos** podem ser uma fonte rica de informação, como uma pontuação global de **sentimento**, ou a extração de palavras-chave e do significado semântico.
  - **Imagens** ou **vídeo**. Um vídeo de uma câmara de vigilância pode ser usado para estimar o trânsito na estrada e informar as pessoas sobre possíveis congestionamentos.
* **Semiestruturados**
  - Servidor Web: **registos**, como registos JSON, podem ajudar a contar os pedidos a diferentes páginas. O registo da hora de um pedido, por si só, não nos diz quanto tempo alguém leu uma página.
  - **Registos das redes sociais** podem descrever ligações e interações. Não permitem determinar a personalidade ou as intenções de alguém. Recolha e analise dados pessoais apenas para uma finalidade adequada e com autorização.

Ao conhecer diferentes fontes possíveis de dados, pode pensar em vários cenários em que as técnicas de ciência de dados podem ser aplicadas para compreender melhor a situação e melhorar os processos empresariais. 

## O que pode fazer com os dados

Na Ciência de Dados, concentramo-nos nas seguintes etapas do percurso dos dados:

<dl>
<dt>1) Aquisição de dados</dt>
<dd>
O primeiro passo consiste em recolher os dados. Em muitos casos, este processo pode ser simples, como quando os dados chegam a uma base de dados provenientes de uma aplicação Web; por vezes, porém, é necessário recorrer a técnicas especiais. Por exemplo, os dados provenientes de sensores IoT podem ser avassaladores, pelo que é boa prática utilizar pontos finais de buffering, como o IoT Hub, para recolher todos os dados antes de os processar.
</dd>
<dt>2) Armazenamento de dados</dt>
<dd>
O armazenamento de dados pode ser desafiante, especialmente quando se trata de grandes volumes de dados. Ao decidir como armazenar os dados, faz sentido antecipar a forma como gostaria de os consultar no futuro. Existem várias formas de armazenar dados:
<ul>
<li>Uma base de dados relacional armazena um conjunto de tabelas e utiliza uma linguagem especial, denominada SQL, para as consultar. Normalmente, as tabelas estão organizadas em diferentes grupos denominados esquemas. Em muitos casos, é necessário converter os dados do formato original para que se ajustem ao esquema.</li>
<li><a href="https://en.wikipedia.org/wiki/NoSQL">NoSQL</a> permitem armazenar documentos, pares chave-valor, grafos ou outros modelos. Por exemplo, o Azure Cosmos DB para NoSQL armazena documentos JSON e suporta consultas semelhantes a SQL. A validação de esquemas, as junções e as restrições de relações variam consoante o produto; um esquema flexível não elimina a necessidade de validar os dados.</li>
<li>Um <a href="https://en.wikipedia.org/wiki/Data_lake">lago de dados</a> pode conter dados estruturados, semiestruturados e não estruturados, nos formatos original ou processado. Grandes conjuntos de dados podem exigir processamento distribuído. <a href="https://en.wikipedia.org/wiki/Apache_Parquet">Parquet</a>, por exemplo, é um formato orientado a colunas para dados tabulares estruturados, frequentemente armazenados num lago de dados.</li>
</ul>
</dd>
<dt>3) Processamento de dados</dt>
<dd>
Esta é a parte mais entusiasmante da jornada dos dados, que envolve converter os dados do seu formato original para um formato que possa ser utilizado para visualização/treino de modelos. Ao lidar com dados não estruturados, como texto ou imagens, poderá ser necessário recorrer a técnicas de IA para extrair <b>características</b> dos dados, convertendo-os assim para um formato estruturado.
</dd>
<dt>4) Visualização / Perceções humanas</dt>
<dd>
Muitas vezes, para compreender os dados, é necessário visualizá-los. Diferentes visualizações podem revelar padrões, lacunas ou valores surpreendentes. As técnicas estatísticas ajudam a avaliar hipóteses e a quantificar associações, mas uma correlação observada não comprova uma relação de causa e efeito.
</dd>
<dt>5) Treino de um modelo preditivo</dt>
<dd>
Uma vez que o objetivo último da ciência de dados é poder tomar decisões com base nos dados, podemos querer utilizar as técnicas de <a href="http://github.com/microsoft/ml-for-beginners">Aprendizagem automática</a> para criar um modelo preditivo. Podemos então utilizá-lo para fazer previsões com novos conjuntos de dados com estruturas semelhantes.
</dd>
</dl>

Naturalmente, consoante os dados em questão, algumas etapas podem não ser necessárias (por exemplo, quando já temos os dados na base de dados ou quando não precisamos de treinar um modelo), ou algumas etapas podem ser repetidas várias vezes (como o processamento de dados).

## Digitalização e transformação digital

Na última década, muitas empresas começaram a compreender a importância dos dados na tomada de decisões empresariais. Para aplicar os princípios da ciência de dados à gestão de uma empresa, é primeiro necessário recolher alguns dados, ou seja, converter os processos empresariais para formato digital. Isto é conhecido como **digitalização**.  A aplicação de técnicas de ciência de dados a estes dados para orientar decisões pode conduzir a aumentos significativos de produtividade (ou até a uma mudança de rumo do negócio), num processo chamado **transformação digital**.

Consideremos um exemplo. Suponhamos que temos um curso de ciência de dados (como este) que disponibilizamos online aos alunos e que queremos usar a ciência de dados para o melhorar. Como podemos fazê-lo?

Podemos começar por perguntar «O que pode ser digitalizado?». A forma mais simples seria medir o tempo que cada aluno demora a concluir cada módulo e avaliar os conhecimentos adquiridos através de um teste de escolha múltipla no final de cada módulo. Calculando o tempo médio de conclusão de todos os alunos, podemos descobrir quais os módulos que lhes causam mais dificuldades e trabalhar para os simplificar.

> Poderá argumentar que esta abordagem não é ideal, porque os módulos podem ter comprimentos diferentes. Provavelmente, será mais justo dividir o tempo pelo comprimento do módulo (em número de caracteres)e comparar antes esses valores.

Quando começamos a analisar os resultados de testes de escolha múltipla, podemos tentar determinar quais os conceitos que os alunos têm dificuldade em compreender e usar essa informação para melhorar o conteúdo. Para isso, precisamos de conceber os testes de forma a que cada pergunta corresponda a um determinado conceito ou bloco de conhecimento.

Também poderíamos comparar padrões de conclusão entre condições de aprendizagem, como o tipo de dispositivo ou o acesso a um espaço de estudo tranquilo, quando essa informação puder ser recolhida de forma adequada. O tempo de conclusão, por si só, não mede a capacidade: a experiência prévia, a acessibilidade, as interrupções e a conectividade podem afetá-lo. Combine as medições com o feedback voluntário dos aprendentes antes de alterar o curso, em vez de excluir aprendentes com base na idade ou noutra categoria demográfica.

## Objetivos de aprendizagem e pré-requisitos

Irá descrever o processo de ciência de dados, distinguir uma observação de uma conclusão fundamentada e acompanhar um exemplo de texto desde a aquisição até à visualização. Não são necessários conhecimentos prévios de estatística; conhecimentos básicos de Python são úteis para o notebook opcional. Consulte o diretório raiz [guia de instalação](../../INSTALLATION.md).

Antes de recolher dados, defina uma finalidade, as permissões e o período de retenção. Uma análise útil pode ficar-se por uma visualização clara ou uma decisão; nem sempre é necessário treinar um modelo preditivo.

## 🚀 Desafio

### Configuração e resultado esperado

Siga o [guia de instalação na raiz](../../INSTALLATION.md) e instale as dependências antes de selecionar o kernel do seu notebook. Execute cada notebook a partir do respetivo diretório. Por predefinição, é necessário acesso à Wikipédia em direto; o notebook explica como fornecer um artigo HTML guardado com `WIKIPEDIA_HTML` quando estiver offline. Um artigo indisponível é uma etapa de obtenção bloqueada, não uma análise bem-sucedida com resultado vazio.

O notebook produz texto de artigo não vazio, pontuações de palavras-chave, um gráfico de barras e uma nuvem de palavras em `outputs` (ou `COURSE_OUTPUT_DIR`). Nunca substitui a ilustração versionada. O [notebook de referência](solution/notebook.ipynb) analisa Machine Learning; as classificações dependem do artigo obtido. Compare pelo menos três expressões e explique por que uma pontuação de palavra-chave não é uma conclusão científica.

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