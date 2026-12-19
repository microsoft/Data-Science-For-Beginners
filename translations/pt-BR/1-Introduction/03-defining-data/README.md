# Definindo Dados

|![ Sketchnote por [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/pt-BR/03-DefiningData.f800817186949e07.webp)|
|:---:|
|Definindo Dados - _Sketchnote por [@nitya](https://twitter.com/nitya)_ |

Os dados consistem em fatos, observações e medições usados para explorar questões e apoiar decisões informadas. Um **ponto de dados** é uma única observação ou valor dentro de um **conjunto de dados**, , uma coleção de dados relacionados. Os conjuntos de dados têm formatos e estruturas diferentes, dependendo de sua origem e finalidade. Por exemplo, os ganhos mensais podem estar em uma planilha, enquanto um smartwatch pode registrar medições de frequência cardíaca em JavaScript Object Notation (**JSON**), um formato de texto para valores nomeados e objetos aninhados. Um conjunto de dados pode conter vários tipos de dados.

Esta lição foca em identificar e classificar dados por suas características e suas fontes.

## Objetivos de aprendizagem e pré-requisitos

Após as aulas introdutórias, você classificará representações, distinguirá quantidades de códigos de categoria e explicará a diferença entre dados primários e secundários do ponto de vista de um pesquisador. Não é necessário programar. Pratique justificar uma classificação em vez de memorizar extensões.

## [Pré-quiz da aula](https://ff-quizzes.netlify.app/en/ds/quiz/4)

## Como os Dados são Descritos

### Dados Brutos

Dados brutos são dados mantidos na forma em que foram coletados, antes das transformações usadas em uma análise. Eles já podem ter uma estrutura: a exportação CSV original de um sensor ainda é um dado bruto. Inspecione o formato de origem, as unidades e os valores ausentes antes de alterá-los e preserve uma cópia original. Estruturado, semiestruturado e não estruturado descrevem a organização, não se os dados foram analisados.

### Dados Quantitativos

Dados quantitativos são observações numéricas dentro de um conjunto de dados e normalmente podem ser analisados, medidos e usados matematicamente. Alguns exemplos de dados quantitativos são: a população de um país, a altura de uma pessoa ou os ganhos trimestrais de uma empresa. Com alguma análise adicional, dados quantitativos podem ser usados para descobrir tendências sazonais do Índice de Qualidade do Ar (AQI) ou estimar a probabilidade de tráfego intenso no horário de pico de um dia típico de trabalho.

### Dados Qualitativos

Dados qualitativos descrevem categorias ou qualidades, em vez de quantidades. As categorias podem ser registradas objetivamente (o modelo de um carro) ou subjetivamente (a opinião de uma pessoa). Um número de telefone é um identificador, não uma quantidade: calcular a média de números de telefone não tem significado útil. Armazene identificadores como strings para preservar zeros à esquerda e prefixos internacionais. Marcas de data e hora são dados temporais: diferenças entre marcas de data e hora podem medir durações. Comentários em texto livre são conteúdo qualitativo, mas não necessariamente um conjunto fixo de categorias.

### Dados Estruturados

Dados estruturados seguem um esquema definido, geralmente organizado em linhas e colunas. Cada coluna tem um significado definido e um tipo esperado. Regras de validação ajudam a garantir valores úteis: um campo de número de telefone pode exigir um prefixo internacional e uma quantidade adequada de dígitos, enquanto o valor é armazenado como texto para preservar `+` e os zeros à esquerda. Uma regra deve atender à finalidade e às pessoas representadas, em vez de presumir que o formato seja igual em todos os países.

Um benefício dos dados estruturados é que eles podem ser organizados de modo a se relacionarem com outros dados estruturados. No entanto, porque os dados são projetados para serem organizados de uma forma específica, fazer alterações em sua estrutura geral pode exigir muito esforço. Por exemplo, adicionar uma coluna de e-mail à planilha de clientes que não pode ficar vazia significa que será preciso descobrir como adicionar esses valores às linhas existentes dos clientes no conjunto de dados.

Exemplos de dados estruturados: uma planilha organizada de forma consistente em tabelas, uma tabela relacional ou transações bancárias exportadas com um esquema fixo. Um número de telefone é um valor de campo, não uma estrutura de conjunto de dados; um extrato bancário digitalizado é uma imagem, não uma tabela, até que seu conteúdo seja extraído.

### Dados Não Estruturados

Conteúdo não estruturado não se encaixa diretamente em uma tabela fixa de campos. Exemplos incluem o texto de um comentário de cliente, uma gravação de áudio ou uma fotografia. Esses arquivos ainda têm formatos técnicos e regras de codificação; “não estruturado” não significa “sem nenhuma estrutura.”

Para analisar este conteúdo como uma tabela, você pode primeiro extrair características, como contagens de palavras ou dimensões de imagem. Mantenha o conteúdo original e documente como essas características foram derivadas. Um registro de sensor com campos nomeados de temperatura e pressão geralmente é estruturado ou semiestruturado, mesmo que alguns valores estejam ausentes ou sejam inválidos.

Exemplos de dados não estruturados: arquivos de texto, mensagens de texto, arquivos de vídeo

### Semi-estruturado

Dados semi-estruturados têm características que combinam dados estruturados e não estruturados. Normalmente não seguem um formato de linhas e colunas, mas são organizados de uma forma considerada estruturada e podem seguir um formato fixo ou conjunto de regras. A estrutura varia entre fontes, podendo ser uma hierarquia bem definida até algo mais flexível que permite fácil integração de novas informações. Metadados são indicadores que ajudam a decidir como os dados são organizados e armazenados e terão vários nomes, dependendo do tipo de dado. Alguns nomes comuns para metadados são tags, elementos, entidades e atributos. Por exemplo, uma mensagem típica de e-mail terá um assunto, corpo e conjunto de destinatários e pode ser organizada por quem ou quando foi enviada.

Exemplos de dados semiestruturados: HTML e JavaScript Object Notation aninhado (JSON). Um CSV com colunas consistentes normalmente é dado tabular estruturado; um documento JSON também pode estar em conformidade com um esquema rígido. Classifique a representação e os campos reais, não apenas a extensão do nome do arquivo. Um conjunto de dados pode conter, juntos, valores quantitativos, identificadores categóricos e comentários não estruturados.

## Fontes de Dados

Uma fonte de dados é o local onde os dados foram gerados ou obtidos. **Dados primários** são coletados diretamente para o estudo atual do pesquisador; **dados secundários** foram coletados anteriormente ou por outra pessoa e são reutilizados. A distinção depende de quem está fazendo a pergunta e por que os dados foram coletados, não de terem chegado por uma API ou um arquivo. As observações da floresta tropical podem ser primárias para a equipe de pesquisa de campo e secundárias para outra equipe que as reutiliza.

Bancos de dados são uma fonte comum e dependem de um sistema de gerenciamento de banco de dados para hospedar e manter os dados onde usuários usam comandos chamados de consultas para explorar os dados. Arquivos como fontes de dados podem ser arquivos de áudio, imagem e vídeo, assim como planilhas como Excel. Fontes da internet são um local comum para hospedar dados, onde bancos de dados e arquivos podem ser encontrados. Interfaces de programação de aplicativos, também conhecidas como APIs, permitem que programadores criem formas de compartilhar dados com usuários externos pela internet, enquanto o processo de web scraping extrai dados de páginas web. As [lições em Trabalhando com Dados](../../../../../../../../../2-Working-With-Data) focam em como usar várias fontes de dados.

## Conclusão

Nesta lição aprendemos:

- O que são dados
- Como os dados são descritos
- Como os dados são classificados e categorizados
- Onde os dados podem ser encontrados

## 🚀 Desafio

Use a [ferramenta de busca de conjuntos de dados do Kaggle](https://www.kaggle.com/datasets) para encontrar 3–5 conjuntos de dados. Verifique a licença e os requisitos de acesso de cada conjunto de dados e, em seguida, classifique seu conteúdo real:

- Quais campos são quantitativos, qualitativos ou temporais? Um conjunto de dados pode incluir os três tipos.
- Os dados são estruturados, não estruturados ou semiestruturados?

## [Quiz pós-aula](https://ff-quizzes.netlify.app/en/ds/quiz/5)



## Revisão & Estudo Autônomo

- Esta unidade do Microsoft Learn, intitulada [Identificar formatos de dados](https://learn.microsoft.com/en-us/training/modules/explore-core-data-concepts/2-data-formats?pivots=text) tem uma análise detalhada de dados estruturados, semi-estruturados e não estruturados.

## Tarefa

[Classificando Conjuntos de Dados](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->