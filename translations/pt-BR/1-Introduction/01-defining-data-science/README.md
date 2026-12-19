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
Uma consideração crítica é <b>como armazenar</b> os dados, ou seja, como estruturá-los de modo a permitir um processamento mais rápido. Há diferentes tipos de bancos de dados que armazenam dados estruturados e não estruturados, que <a href="../../2-Working-With-Data/README.md">abordaremos em nosso curso</a>.
</dd>
<dt>Big Data</dt>
<dd>
Muitas vezes, precisamos armazenar e processar grandes quantidades de dados com uma estrutura relativamente simples. Existem abordagens e ferramentas especiais para armazenar esses dados de forma distribuída em um cluster de computadores e processá-los com eficiência.
</dd>
<dt>Aprendizado de máquina</dt>
<dd>
Uma maneira de compreender os dados é <b>criar um modelo</b> que seja capaz de prever um resultado desejado. O desenvolvimento de modelos a partir de dados é chamado de <b>aprendizado de máquina</b>. Talvez você queira conhecer nosso <a href="https://aka.ms/ml-beginners">Currículo de Aprendizado de Máquina para Iniciantes</a> para saber mais sobre o assunto.
</dd>
<dt>Inteligência Artificial</dt>
<dd>
A inteligência artificial (IA) desenvolve sistemas que executam tarefas como raciocínio, percepção e processamento de linguagem. Algumas abordagens usam modelos treinados; outras, regras explícitas. O aprendizado de máquina é uma área da IA. Esses sistemas podem ajudar a extrair informações estruturadas de textos ou imagens, mas suas previsões não demonstram uma compreensão semelhante à humana.
</dd>
<dt>Visualização</dt>
<dd>
Grandes quantidades de dados são incompreensíveis para as pessoas, mas, quando criamos visualizações úteis com esses dados, conseguimos compreendê-los melhor e tirar algumas conclusões. Por isso, é importante conhecer várias maneiras de visualizar informações — algo que abordaremos na <a href="../../3-Data-Visualization/README.md">Seção 3</a> do nosso curso. Campos relacionados também incluem <b>Infográficos</b>, e <b>Interação Humano-Computador</b> em geral. 
</dd>
</dl>

## Tipos de dados

Como já mencionamos, os dados estão em toda parte. É útil distinguir entre o que é **estruturado** e **não estruturado** em termos de representação. Os dados estruturados seguem um esquema definido, geralmente na forma de uma tabela ou coleção de tabelas. Conteúdos não estruturados, como prosa ou uma imagem, não seguem diretamente um esquema tabular. **Semiestruturados** são dados que usam recursos como campos nomeados ou tags sem necessariamente compartilhar um único layout de tabela fixo. Um arquivo pode conter qualquer uma dessas representações.

| Estruturado                                                                   | Semiestruturado                                                                                | Não estruturado                            |
| ---------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------- | --------------------------------------- |
| Lista de pessoas com seus números de telefone                                      | Páginas da Wikipédia com links                                                                     | Texto da Encyclopedia Britannica        |
| Temperatura em todos os cômodos de um edifício a cada minuto nos últimos 20 anos | Coleção de artigos científicos em formato JSON com autores, data de publicação e resumo | Compartilhamento de arquivos com documentos corporativos     |
| Contagem de visitantes que entram em um edifício por hora                              | Páginas da internet                                                                                 | Imagens usadas com permissão             |

## Onde obter dados

Existem muitas fontes possíveis de dados, e seria impossível listar todas elas! No entanto, vamos mencionar alguns dos lugares mais comuns onde você pode obter dados:

* **Estruturados**
  - **Internet das Coisas** (IoT), incluindo dados de diferentes sensores, como sensores de temperatura ou pressão, fornecem muitos dados úteis. Por exemplo, se um prédio comercial estiver equipado com sensores de IoT, podemos controlar automaticamente o aquecimento e a iluminação para minimizar os custos. 
  - **Pesquisas** que pedimos aos usuários que preencham após uma compra ou depois de visitar um site.
  - **Análise do comportamento** pode, por exemplo, nos ajudar a entender até que ponto um usuário navega por um site e qual é o motivo mais comum para sair dele.
* **Não estruturados**
  - **Textos** podem ser uma rica fonte de insights, como uma pontuação geral de **sentimento**, ou a extração de palavras-chave e significado semântico.
  - **Imagens** ou **Vídeos**. Um vídeo de uma câmera de vigilância pode ser usado para estimar o tráfego na via e informar as pessoas sobre possíveis congestionamentos.
* **Semiestruturados**
  - Servidor web **logs**, como registros JSON, podem ajudar a contar as solicitações a diferentes páginas. O registro de data e hora de uma solicitação, por si só, não nos diz quanto tempo alguém leu uma página.
  - **Registros de redes sociais** podem descrever conexões e interações. Eles não determinam a personalidade nem as intenções de alguém. Colete e analise dados pessoais somente com uma finalidade e autorização apropriadas.

Ao conhecer diferentes fontes possíveis de dados, você pode pensar em diferentes cenários nos quais técnicas de ciência de dados podem ser aplicadas para compreender melhor a situação e melhorar processos de negócios. 

## O que você pode fazer com dados

Na ciência de dados, nos concentramos nas seguintes etapas da jornada dos dados:

<dl>
<dt>1) Aquisição de dados</dt>
<dd>
A primeira etapa é coletar os dados. Em muitos casos, esse processo pode ser simples, como quando os dados chegam a um banco de dados por meio de um aplicativo da Web, mas às vezes precisamos usar técnicas especiais. Por exemplo, os dados de sensores de IoT podem ser avassaladores, e é uma boa prática usar endpoints de buffer, como o IoT Hub, para coletar todos os dados antes de processá-los.
</dd>
<dt>2) Armazenamento de dados</dt>
<dd>
Armazenar dados pode ser um desafio, especialmente quando estamos falando de big data. Ao decidir como armazenar os dados, faz sentido antecipar como você gostaria de consultá-los no futuro. Há várias maneiras de armazenar dados:
<ul>
<li>Um banco de dados relacional armazena uma coleção de tabelas e usa uma linguagem especial chamada SQL para consultá-las. Normalmente, as tabelas são organizadas em grupos diferentes chamados esquemas. Em muitos casos, precisamos converter os dados de sua forma original para que se ajustem ao esquema.</li>
<li><a href="https://en.wikipedia.org/wiki/NoSQL">NoSQL</a> podem armazenar documentos, pares de chave-valor, grafos ou outros modelos. Por exemplo, o Azure Cosmos DB for NoSQL armazena documentos JSON e oferece suporte a consultas semelhantes a SQL. A validação de esquema, as junções e as restrições de relacionamento variam de acordo com o produto; um esquema flexível não elimina a necessidade de validar os dados.</li>
<li>Um <a href="https://en.wikipedia.org/wiki/Data_lake">lago de dados</a> pode armazenar dados estruturados, semiestruturados e não estruturados em sua forma original ou processada. Grandes coleções podem exigir processamento distribuído. <a href="https://en.wikipedia.org/wiki/Apache_Parquet">Parquet</a>, por exemplo, é um formato orientado a colunas para dados tabulares estruturados, frequentemente armazenado em um lago de dados.</li>
</ul>
</dd>
<dt>3) Processamento de dados</dt>
<dd>
Esta é a parte mais empolgante da jornada dos dados, que envolve converter os dados de sua forma original para uma forma que possa ser usada para visualização/treinamento de modelos. Ao lidar com dados não estruturados, como texto ou imagens, talvez precisemos usar algumas técnicas de IA para extrair <b>características</b> dos dados, convertendo-os assim para uma forma estruturada.
</dd>
<dt>4) Visualização / Insights humanos</dt>
<dd>
Muitas vezes, para entender os dados, precisamos visualizá-los. Diferentes visualizações podem revelar padrões, lacunas ou valores surpreendentes. Técnicas estatísticas ajudam a avaliar hipóteses e quantificar associações, mas uma correlação observada não estabelece causalidade.
</dd>
<dt>5) Treinamento de um modelo preditivo</dt>
<dd>
Como o objetivo final da ciência de dados é poder tomar decisões com base em dados, talvez queiramos usar as técnicas de <a href="http://github.com/microsoft/ml-for-beginners">aprendizado de máquina</a> para criar um modelo preditivo. Então, podemos usá-lo para fazer previsões com novos conjuntos de dados com estruturas semelhantes.
</dd>
</dl>

É claro que, dependendo dos dados em questão, algumas etapas podem não ser necessárias (por exemplo, quando já temos os dados no banco de dados ou quando não precisamos treinar um modelo), ou algumas etapas podem ser repetidas várias vezes (como o processamento de dados).

## Digitalização e transformação digital

Na última década, muitas empresas começaram a entender a importância dos dados na tomada de decisões de negócios. Para aplicar os princípios da ciência de dados à gestão de uma empresa, primeiro é necessário coletar alguns dados, ou seja, converter processos de negócios para o formato digital. Isso é conhecido como **digitalização**.  Aplicar técnicas de ciência de dados a esses dados para orientar decisões pode levar a aumentos significativos de produtividade (ou até mesmo a uma mudança de rumo do negócio), chamada de **transformação digital**.

Vamos considerar um exemplo. Suponha que temos um curso de ciência de dados (como este) que oferecemos on-line a estudantes, e queremos usar a ciência de dados para melhorá-lo. Como podemos fazer isso?

Podemos começar perguntando: "O que pode ser digitalizado?" A maneira mais simples seria medir o tempo que cada estudante leva para concluir cada módulo e avaliar o conhecimento adquirido por meio de um teste de múltipla escolha ao final de cada módulo. Ao calcular a média do tempo de conclusão de todos os estudantes, podemos descobrir quais módulos causam mais dificuldades e trabalhar para simplificá-los.

> Você pode argumentar que essa abordagem não é ideal, pois os módulos podem ter comprimentos diferentes. Provavelmente é mais justo dividir o tempo pelo comprimento do módulo (em número de caracteres)e comparar esses valores.

Quando começamos a analisar os resultados de testes de múltipla escolha, podemos tentar determinar quais conceitos os alunos têm dificuldade para entender e usar essas informações para melhorar o conteúdo. Para isso, precisamos elaborar testes de forma que cada pergunta corresponda a um determinado conceito ou bloco de conhecimento.

Também poderíamos comparar os padrões de conclusão entre diferentes condições de aprendizagem, como o tipo de dispositivo ou o acesso a um espaço tranquilo para estudar, quando essas informações puderem ser coletadas de forma adequada. O tempo de conclusão, por si só, não mede a capacidade: experiência prévia, acessibilidade, interrupções e conectividade podem afetá-lo. Combine as medições com o feedback voluntário dos alunos antes de alterar o curso, em vez de excluir alunos com base na idade ou em outra categoria demográfica.

## Objetivos de aprendizagem e pré-requisitos

Você descreverá o processo de ciência de dados, distinguirá uma observação de uma conclusão justificada e acompanhará um exemplo de texto desde a aquisição até a visualização. Não é necessário ter conhecimentos prévios de estatística; conhecimentos básicos de Python ajudam com o notebook opcional. Consulte o guia principal de [instalação](../../INSTALLATION.md).

Antes de coletar dados, defina uma finalidade, as permissões e o período de retenção. Uma análise útil pode terminar em uma visualização clara ou em uma decisão; nem sempre é necessário treinar um modelo preditivo.

## 🚀 Desafio

### Configuração e resultado esperado

Siga o [guia de instalação](../../INSTALLATION.md) principal e instale os requisitos antes de selecionar o kernel do notebook. Execute cada notebook em seu próprio diretório. Por padrão, é necessário acesso à Wikipédia em tempo real; o notebook explica como fornecer um artigo HTML salvo com `WIKIPEDIA_HTML` quando estiver offline. Um artigo indisponível é uma etapa de aquisição bloqueada, não uma análise bem-sucedida com resultado vazio.

O notebook produz texto não vazio do artigo, pontuações de palavras-chave, um gráfico de barras e uma nuvem de palavras em `outputs` (ou `COURSE_OUTPUT_DIR`). Ele nunca sobrescreve a ilustração rastreada. O [notebook de referência](solution/notebook.ipynb) analisa Aprendizado de Máquina; as classificações dependem do artigo recuperado. Compare pelo menos três frases e explique por que uma pontuação de palavra-chave não é uma conclusão científica.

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