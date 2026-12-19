# Definição de Dados

|![ Sketchnote por [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/pt-PT/03-DefiningData.f800817186949e07.webp)|
|:---:|
|Definição de Dados - _Sketchnote por [@nitya](https://twitter.com/nitya)_ |

Os dados consistem em factos, observações e medições utilizados para explorar questões e apoiar decisões informadas. Um **ponto de dados** é uma única observação ou valor num **conjunto de dados**, uma coleção de dados relacionados. Os conjuntos de dados têm formatos e estruturas diferentes consoante a sua origem e finalidade. Por exemplo, os rendimentos mensais podem estar numa folha de cálculo, enquanto um relógio inteligente pode registar medições da frequência cardíaca em JavaScript Object Notation (**JSON**), um formato de texto para valores nomeados e objetos aninhados. Um conjunto de dados pode conter vários tipos de dados.

Esta lição foca-se em identificar e classificar os dados pelas suas características e fontes.

## Objetivos de aprendizagem e pré-requisitos

Após as lições introdutórias, irá classificar representações, distinguir quantidades de códigos de categoria e explicar a diferença entre dados primários e secundários do ponto de vista de um investigador. Não é necessária programação. Pratique justificar uma classificação em vez de memorizar extensões.

## [Questionário Pré-Aula](https://ff-quizzes.netlify.app/en/ds/quiz/4)

## Como os Dados são Descritos

### Dados Brutos

Dados em bruto são dados conservados na forma em que foram recolhidos, antes das transformações utilizadas numa análise. Podem já ter uma estrutura: a exportação CSV original de um sensor continua a ser dados em bruto. Inspecione o formato de origem, as unidades e os valores em falta antes de os alterar, e preserve uma cópia original. Estruturados, semiestruturados e não estruturados descrevem a organização, não se os dados foram analisados.

### Dados Quantitativos

Dados quantitativos são observações numéricas dentro de um conjunto de dados que tipicamente podem ser analisadas, medidas e usadas matematicamente. Alguns exemplos de dados quantitativos são: a população de um país, a altura de uma pessoa ou os lucros trimestrais de uma empresa. Com alguma análise adicional, dados quantitativos podem ser usados para descobrir tendências sazonais do Índice de Qualidade do Ar (AQI) ou estimar a probabilidade do trânsito nas horas de ponta num dia de trabalho típico.

### Dados Qualitativos

Os dados qualitativos descrevem categorias ou qualidades, em vez de quantidades. As categorias podem ser registadas objetivamente (o modelo de um carro) ou subjetivamente (a opinião de uma pessoa). Um número de telefone é um identificador, não uma quantidade: calcular a média de números de telefone não tem qualquer significado útil. Armazene os identificadores como cadeias de caracteres para preservar os zeros à esquerda e os prefixos internacionais. Os carimbos temporais são dados temporais: as diferenças entre carimbos temporais podem medir durações. Os comentários em texto livre são conteúdo qualitativo, mas não necessariamente um conjunto fixo de categorias.

### Dados Estruturados

Os dados estruturados seguem um esquema definido, normalmente organizado em linhas e colunas. Cada coluna tem um significado próprio e um tipo esperado. As regras de validação ajudam a garantir valores úteis: um campo de número de telefone pode exigir um indicativo internacional e um número adequado de algarismos, enquanto o valor é armazenado como texto para preservar `+` e os zeros à esquerda. Uma regra deve adequar-se à finalidade e às pessoas representadas, em vez de pressupor que o formato é igual em todos os países.

Uma vantagem dos dados estruturados é que podem ser organizados de forma a relacionarem-se com outros dados estruturados. Contudo, como o dado é projetado para estar organizado de forma específica, alterar a sua estrutura global pode requerer muito esforço. Por exemplo, adicionar uma coluna de email à folha de clientes que não pode estar vazia significa que terá de perceber como adicionar esses valores às linhas existentes do conjunto de dados.

Exemplos de dados estruturados: uma folha de cálculo com uma estrutura tabular consistente, uma tabela relacional ou transações bancárias exportadas com um esquema fixo. Um número de telefone é um valor de campo, não uma estrutura de conjunto de dados; um extrato bancário digitalizado é uma imagem, e não uma tabela, até o seu conteúdo ser extraído.

### Dados Não Estruturados

O conteúdo não estruturado não se enquadra diretamente numa tabela fixa de campos. Exemplos incluem o texto de um comentário de cliente, uma gravação de áudio ou uma fotografia. Estes ficheiros continuam a ter formatos técnicos e regras de codificação; «não estruturado» não significa «sem qualquer estrutura».

Para analisar este conteúdo como uma tabela, pode primeiro extrair características como contagens de palavras ou dimensões das imagens. Mantenha o conteúdo original e documente como essas características foram derivadas. Um registo de sensor com campos de temperatura e pressão identificados é normalmente estruturado ou semiestruturado, mesmo que alguns valores estejam em falta ou sejam inválidos.

Exemplos de dados não estruturados: ficheiros de texto, mensagens de texto, ficheiros de vídeo

### Semi-estruturados

Dados semi-estruturados têm características que os colocam como uma combinação entre dados estruturados e não estruturados. Normalmente não seguem um formato de linhas e colunas, mas são organizados de uma forma considerada estruturada e podem seguir um formato fixo ou regras. A estrutura varia consoante a fonte, desde hierarquias bem definidas a algo mais flexível que permite fácil integração de nova informação. Metadados são indicadores que ajudam a decidir como os dados estão organizados e armazenados e podem ter vários nomes, dependendo do tipo de dados. Alguns nomes comuns são etiquetas, elementos, entidades e atributos. Por exemplo, uma mensagem de email típica tem um assunto, corpo e conjunto de destinatários, podendo ser organizada por quem a enviou ou quando.

Exemplos de dados semiestruturados: HTML e JavaScript Object Notation aninhado (JSON). Um ficheiro CSV com colunas consistentes é normalmente composto por dados tabulares estruturados; um documento JSON também pode estar em conformidade com um esquema estrito. Classifique a representação e os campos reais, não apenas a extensão do nome do ficheiro. Um conjunto de dados pode conter simultaneamente valores quantitativos, identificadores categóricos e comentários não estruturados.

## Fontes de Dados 

Uma fonte de dados é o local onde os dados foram gerados ou obtidos. **Dados primários** são recolhidos diretamente para o estudo atual do investigador; **dados secundários** foram recolhidos anteriormente ou por outra pessoa e são reutilizados. A distinção depende de quem coloca a questão e do motivo pelo qual os dados foram recolhidos, não de terem sido obtidos através de uma API ou de um ficheiro. As observações da floresta tropical podem ser dados primários para a equipa de investigação no terreno e dados secundários para outra equipa que os reutilize.

Bases de dados são uma fonte comum, dependendo de um sistema de gestão de base de dados para alojar e manter os dados, onde utilizadores usam comandos chamados queries para explorar os dados. Ficheiros como fontes podem ser áudio, imagens e vídeo, bem como folhas de cálculo como Excel. Fontes na internet são locais comuns para alojar dados, onde bases de dados e ficheiros podem ser encontrados. Interfaces de programação de aplicações, conhecidas por APIs, permitem que programadores criem formas de partilhar dados com utilizadores externos pela internet, enquanto o processo de web scraping extrai dados de páginas da web. As [lições em Trabalhar com Dados](../../../../../../../../../2-Working-With-Data) focam-se em como usar várias fontes de dados.

## Conclusão

Nesta lição aprendemos:

- O que são dados
- Como os dados são descritos
- Como os dados são classificados e categorizados
- Onde os dados podem ser encontrados

## 🚀 Desafio

Utilize a ferramenta do Kaggle [de pesquisa de conjuntos de dados](https://www.kaggle.com/datasets) para encontrar 3–5 conjuntos de dados. Verifique a licença e os requisitos de acesso de cada conjunto de dados e, em seguida, classifique o seu conteúdo real:

- Que campos são quantitativos, qualitativos ou temporais? Um conjunto de dados pode incluir os três.
- Os dados são estruturados, não estruturados ou semiestruturados?

## [Questionário Pós-Aula](https://ff-quizzes.netlify.app/en/ds/quiz/5)



## Revisão & Estudo Autónomo

- Esta unidade da Microsoft Learn, intitulada [Identificar formatos de dados](https://learn.microsoft.com/en-us/training/modules/explore-core-data-concepts/2-data-formats?pivots=text) tem uma descrição detalhada de dados estruturados, semi-estruturados e não estruturados.

## Trabalho

[Classificar Conjuntos de Dados](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->