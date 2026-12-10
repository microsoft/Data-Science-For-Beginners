# Definindo ciência de dados

| ![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/pt-BR/01-Definitions.1b14ddc9525dc0d9.webp) |
| :----------------------------------------------------------------------------------------------------: |
|              Definindo ciência de dados - _Sketchnote de [@nitya](https://twitter.com/nitya)_               |

---

[![Vídeo sobre definição de ciência de dados](../../../../translated_images/pt-BR/video-def-ds.6623ee2392ef1abf.webp)](https://youtu.be/beZ7Mb_oz9I)

## [Quiz pré-aula](https://ff-quizzes.netlify.app/en/ds/quiz/0)

## O que são dados?
No dia a dia, estamos constantemente cercados por dados. O texto que você está lendo agora é um dado. A lista de números de telefone dos seus amigos no smartphone também é um dado, assim como a hora exibida no seu relógio. Como seres humanos, lidamos naturalmente com dados ao contar o dinheiro que temos ou ao escrever cartas para nossos amigos.

No entanto, os dados se tornaram muito mais importantes com a criação dos computadores. A principal função dos computadores é realizar cálculos, mas eles precisam de dados para operar. Por isso, precisamos entender como os computadores armazenam e processam dados.

Com o surgimento da Internet, a importância dos computadores como dispositivos de manipulação de dados aumentou. Se pensarmos bem, hoje usamos computadores cada vez mais para processar dados e nos comunicar do que para realizar cálculos propriamente ditos. Quando escrevemos um e-mail para um amigo ou procuramos alguma informação na Internet, estamos essencialmente criando, armazenando, transmitindo e manipulando dados.
> Você consegue se lembrar da última vez que usou um computador para fazer um cálculo? 

## O que é ciência de dados?

Na [Wikipédia](https://en.wikipedia.org/wiki/Data_science), **ciência de dados** é definida como *um campo científico que utiliza métodos científicos para extrair conhecimento e insights de dados estruturados e não estruturados e aplicar esse conhecimento e esses insights acionáveis em uma ampla variedade de áreas de aplicação*. 

Essa definição destaca os seguintes aspectos importantes da ciência de dados:

* O principal objetivo da ciência de dados é **extrair conhecimento** dos dados, ou seja, **entender** os dados, encontrar relações ocultas e construir um **modelo**.
* A ciência de dados usa **métodos científicos**, como probabilidade e estatística. Na verdade, quando o termo *ciência de dados* foi introduzido, algumas pessoas argumentaram que era apenas um novo nome sofisticado para a estatística. Hoje em dia, ficou evidente que o campo é muito mais amplo.    
* O conhecimento obtido deve ser aplicado para gerar **insights acionáveis**, ou seja, percepções práticas que podem ser aplicadas a situações reais de negócios.
* Devemos ser capazes de trabalhar tanto com dados **estruturados** quanto **não estruturados** . Voltaremos a discutir os diferentes tipos de dados mais adiante no curso.
* **Domínio de aplicação** é um conceito importante, e cientistas de dados frequentemente precisam ter pelo menos algum conhecimento especializado no domínio do problema, por exemplo: finanças, medicina, marketing etc.

> Outro aspecto importante da ciência de dados é que ela estuda como os dados podem ser coletados, armazenados e manipulados usando computadores. Enquanto a estatística fornece fundamentos matemáticos, a ciência de dados aplica conceitos matemáticos para extrair insights dos dados.

Uma das maneiras (atribuída a [Jim Gray](https://en.wikipedia.org/wiki/Jim_Gray_(computer_scientist))) de enxergar a ciência de dados é considerá-la um paradigma científico independente:
* **Empírico**, em que nos baseamos principalmente em observações e resultados de experimentos
* **Teórico**, em que novos conceitos surgem a partir do conhecimento científico existente
* **Computacional**, em que descobrimos novos princípios com base em experimentos computacionais
* **Orientado por dados**, baseado na descoberta de relações e padrões nos dados  

## Outras áreas relacionadas

Como os dados estão por toda parte, a própria ciência de dados também é um campo amplo, que abrange muitas outras disciplinas.

<dl>
<dt>Bancos de dados</dt>
<dd>
Uma questão fundamental é <b>como armazenar</b> os dados, ou seja, como estruturá-los de modo a permitir um processamento mais rápido. Existem diferentes tipos de bancos de dados que armazenam dados estruturados e não estruturados, os quais <a href="../../2-Working-With-Data/README.md">examinaremos em nosso curso</a>.
</dd>
<dt>Big Data</dt>
<dd>
Muitas vezes precisamos armazenar e processar quantidades muito grandes de dados com uma estrutura relativamente simples. Existem abordagens e ferramentas específicas para armazenar esses dados de forma distribuída em um cluster de computadores e processá-los com eficiência.
</dd>
<dt>Aprendizado de máquina</dt>
<dd>
Uma maneira de compreender os dados é <b>construir um modelo</b> capaz de prever um resultado desejado. O desenvolvimento de modelos a partir de dados é chamado de <b>aprendizado de máquina</b>. Você pode consultar nosso <a href="https://aka.ms/ml-beginners">currículo de aprendizado de máquina para iniciantes</a> para saber mais sobre o assunto.
</dd>
<dt>Inteligência artificial</dt>
<dd>
A inteligência artificial (IA) também depende de dados e envolve a construção de modelos de alta complexidade que imitam os processos de pensamento humano. O aprendizado de máquina é uma área da IA. Os métodos de IA frequentemente nos permitem transformar dados não estruturados (por exemplo, linguagem natural) em insights estruturados.
</dd>
<dt>Visualização</dt>
<dd>
Grandes quantidades de dados são incompreensíveis para uma pessoa, mas, ao criar visualizações úteis com esses dados, podemos compreendê-los melhor e tirar algumas conclusões. Por isso, é importante conhecer várias maneiras de visualizar informações, algo que abordaremos na <a href="../../3-Data-Visualization/README.md">Seção 3</a> do nosso curso. As áreas relacionadas também incluem <b>infográficos</b>e <b>interação humano-computador</b> em geral. 
</dd>
</dl>

## Tipos de dados

Como já mencionamos, os dados estão em toda parte. Precisamos apenas capturá-los da maneira correta!  É útil distinguir entre dados **estruturados** e **não estruturados** . Os primeiros geralmente são representados de forma bem estruturada, muitas vezes como uma ou mais tabelas, enquanto os últimos são apenas uma coleção de arquivos. Às vezes, também podemos falar de dados **semiestruturados** , que possuem algum tipo de estrutura que pode variar bastante.

| Estruturados                                                                   | Semiestruturados                                                                                | Não estruturados                            |
| ---------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------- | --------------------------------------- |
| Lista de pessoas com seus números de telefone                                      | Páginas da Wikipédia com links                                                                     | Texto da Encyclopaedia Britannica        |
| Temperatura em todas as salas de um edifício a cada minuto nos últimos 20 anos | Coleção de artigos científicos em formato JSON com autores, data de publicação e resumo | Compartilhamento de arquivos com documentos corporativos     |
| Dados de idade e gênero de todas as pessoas que entram no edifício                  | Páginas da Internet                                                                                 | Fluxo de vídeo bruto de uma câmera de vigilância |

## Onde obter dados

Existem muitas fontes possíveis de dados, e seria impossível listar todas elas! No entanto, vamos mencionar alguns dos lugares mais comuns onde você pode obter dados:

* **Estruturados**
  - **Internet das Coisas** (IoT), incluindo dados de diferentes sensores, como sensores de temperatura ou pressão, fornece muitos dados úteis. Por exemplo, se um edifício de escritórios estiver equipado com sensores IoT, poderemos controlar automaticamente o aquecimento e a iluminação para minimizar os custos. 
  - **Pesquisas** que pedimos aos usuários que respondam após uma compra ou uma visita a um site.
  - **Análise de comportamento** pode, por exemplo, nos ajudar a entender até onde um usuário navega em um site e qual é o motivo mais comum para sair dele.
* **Não estruturados**
  - **Textos** podem ser uma rica fonte de insights, como uma **pontuação geral de sentimento**, ou a extração de palavras-chave e significado semântico.
  - **Imagens** ou **vídeo**. Um vídeo de uma câmera de vigilância pode ser usado para estimar o tráfego em uma via e informar as pessoas sobre possíveis congestionamentos.
  - De servidores web, os **logs** podem ser usados para entender quais páginas do nosso site são visitadas com mais frequência e por quanto tempo.
* Semiestruturados
  - **Redes sociais** podem gerar grafos que são excelentes fontes de dados sobre a personalidade dos usuários e a possível eficácia da disseminação de informações.
  - Quando temos várias fotografias de uma festa, podemos tentar extrair dados de **dinâmica de grupo** criando um grafo das pessoas que tiram fotos umas com as outras.

Ao conhecer diferentes fontes possíveis de dados, você pode pensar em diferentes cenários nos quais técnicas de ciência de dados podem ser aplicadas para compreender melhor a situação e melhorar processos de negócios. 

## O que você pode fazer com dados

Na ciência de dados, nos concentramos nas seguintes etapas da jornada dos dados:

<dl>
<dt>1) Aquisição de dados</dt>
<dd>
A primeira etapa é coletar os dados. Embora em muitos casos isso possa ser um processo simples, como quando os dados chegam a um banco de dados a partir de uma aplicação web, às vezes precisamos usar técnicas especiais. Por exemplo, o volume de dados de sensores IoT pode ser excessivo, e é uma boa prática usar endpoints com buffer, como o IoT Hub, para coletar todos os dados antes de processá-los.
</dd>
<dt>2) Armazenamento de dados</dt>
<dd>
Armazenar dados pode ser um desafio, especialmente quando falamos de big data. Ao decidir como armazenar dados, faz sentido antecipar a maneira como você gostaria de consultá-los no futuro. Há várias formas de armazenar dados:
<ul>
<li>Um banco de dados relacional armazena uma coleção de tabelas e usa uma linguagem especial chamada SQL para consultá-las. Normalmente, as tabelas são organizadas em diferentes grupos chamados esquemas. Em muitos casos, precisamos converter os dados de sua forma original para que se ajustem ao esquema.</li>
<li><a href="https://en.wikipedia.org/wiki/NoSQL">Um NoSQL</a> do tipo banco de dados, como o <a href="https://azure.microsoft.com/services/cosmos-db/?WT.mc_id=academic-77958-bethanycheum">CosmosDB</a>, não impõe esquemas aos dados e permite armazenar dados mais complexos, como documentos JSON hierárquicos ou grafos. No entanto, bancos de dados NoSQL não têm os recursos avançados de consulta do SQL e não podem impor integridade referencial, ou seja, regras sobre como os dados são estruturados em tabelas e como as relações entre tabelas são regidas.</li>
<li><a href="https://en.wikipedia.org/wiki/Data_lake">Data Lake</a> é um tipo de armazenamento usado para grandes coleções de dados brutos e não estruturados. Data lakes são frequentemente usados com big data, quando todos os dados não cabem em uma única máquina e precisam ser armazenados e processados por um cluster de servidores. <a href="https://en.wikipedia.org/wiki/Apache_Parquet">Parquet</a> é o formato de dados frequentemente usado em conjunto com big data.</li> 
</ul>
</dd>
<dt>3) Processamento de dados</dt>
<dd>
Esta é a parte mais empolgante da jornada dos dados e envolve converter os dados de sua forma original para uma forma que possa ser usada para visualização/treinamento de modelos. Ao lidar com dados não estruturados, como textos ou imagens, talvez precisemos usar técnicas de IA para extrair <b>características</b> dos dados, convertendo-os assim para uma forma estruturada.
</dd>
<dt>4) Visualização / Insights humanos</dt>
<dd>
Muitas vezes, para entender os dados, precisamos visualizá-los. Com várias técnicas de visualização em nossa caixa de ferramentas, podemos encontrar a representação adequada para obter um insight. Muitas vezes, um cientista de dados precisa "brincar com os dados", visualizando-os várias vezes e procurando relações. Também podemos usar técnicas estatísticas para testar uma hipótese ou comprovar uma correlação entre diferentes conjuntos de dados.   
</dd>
<dt>5) Treinamento de um modelo preditivo</dt>
<dd>
Como o objetivo final da ciência de dados é permitir a tomada de decisões com base em dados, podemos usar técnicas de <a href="http://github.com/microsoft/ml-for-beginners">aprendizado de máquina</a> para construir um modelo preditivo. Podemos então usá-lo para fazer previsões com novos conjuntos de dados de estruturas semelhantes.
</dd>
</dl>

É claro que, dependendo dos dados em questão, algumas etapas podem não ser necessárias (por exemplo, quando já temos os dados no banco de dados ou quando não precisamos treinar um modelo), ou algumas etapas podem ser repetidas várias vezes (como o processamento de dados).

## Digitalização e transformação digital

Na última década, muitas empresas começaram a entender a importância dos dados na tomada de decisões de negócios. Para aplicar os princípios da ciência de dados à gestão de uma empresa, primeiro é necessário coletar alguns dados, ou seja, converter processos de negócios para o formato digital. Isso é conhecido como **digitalização**.  Aplicar técnicas de ciência de dados a esses dados para orientar decisões pode levar a aumentos significativos de produtividade (ou até mesmo a uma mudança de rumo do negócio), chamada de **transformação digital**.

Vamos considerar um exemplo. Suponha que temos um curso de ciência de dados (como este) que oferecemos on-line a estudantes, e queremos usar a ciência de dados para melhorá-lo. Como podemos fazer isso?

Podemos começar perguntando: "O que pode ser digitalizado?" A maneira mais simples seria medir o tempo que cada estudante leva para concluir cada módulo e avaliar o conhecimento adquirido por meio de um teste de múltipla escolha ao final de cada módulo. Ao calcular a média do tempo de conclusão de todos os estudantes, podemos descobrir quais módulos causam mais dificuldades e trabalhar para simplificá-los.

> Você pode argumentar que essa abordagem não é ideal, pois os módulos podem ter comprimentos diferentes. Provavelmente é mais justo dividir o tempo pelo comprimento do módulo (em número de caracteres)e comparar esses valores.

Quando começamos a analisar os resultados de testes de múltipla escolha, podemos tentar determinar quais conceitos os alunos têm dificuldade para entender e usar essas informações para melhorar o conteúdo. Para isso, precisamos elaborar testes de forma que cada pergunta corresponda a um determinado conceito ou bloco de conhecimento.

Se quisermos complicar ainda mais, podemos comparar o tempo gasto em cada módulo com a faixa etária dos alunos. Podemos descobrir que, para algumas faixas etárias, leva um tempo excessivamente longo para concluir o módulo, ou que os alunos desistem antes de concluí-lo. Isso pode nos ajudar a fornecer recomendações de idade para o módulo e minimizar a insatisfação das pessoas causada por expectativas equivocadas.

## 🚀 Desafio

Neste desafio, tentaremos encontrar conceitos relevantes para a área de Ciência de Dados analisando textos. Vamos usar um artigo da Wikipédia sobre Ciência de Dados, baixar e processar o texto e, em seguida, criar uma nuvem de palavras como esta:

![Nuvem de palavras sobre Ciência de Dados](../../../../translated_images/pt-BR/ds_wordcloud.664a7c07dca57de0.webp)

Acesse [`notebook.ipynb`](../../../../1-Introduction/01-defining-data-science/notebook.ipynb ':ignore') para ler o código. Você também pode executar o código e ver como ele realiza todas as transformações de dados em tempo real. 

> Se você não sabe como executar código em um Jupyter Notebook, consulte [este artigo](https://soshnikov.com/education/how-to-execute-notebooks-from-github/).



## [Questionário pós-aula](https://ff-quizzes.netlify.app/en/ds/quiz/1)

## Tarefas

* **Tarefa 1**: Modifique o código acima para descobrir conceitos relacionados às áreas de **Big Data** e **Aprendizado de Máquina**
* **Tarefa 2**: [Pense em cenários de Ciência de Dados](assignment.md)

## Créditos

Esta aula foi criada com ♥️ por [Dmitry Soshnikov](http://soshnikov.com)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->