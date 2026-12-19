# Trabalhar com dados: não relacionaisl Data

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/pt-PT/06-NoSQL.42a91ea0cd5769fe.webp)|
|:---:|
|Trabalhar com dados NoSQL - _Esquema ilustrado por [@nitya](https://twitter.com/nitya)_ |

## [Questionário pré-aula](https://ff-quizzes.netlify.app/en/ds/quiz/10)

Os dados não se limitam às bases de dados relacionais. Esta aula centra-se nos dados não relacionais e aborda os conceitos básicos das folhas de cálculo e do NoSQL.

## Objetivos de aprendizagem e pré-requisitos

Com base na aula 05, compare livros de folhas de cálculo tabulares com documentos JSON, calcule o lucro utilizando referências a células e filtre campos de documentos. O exercício com folhas de cálculo requer o Excel ou o LibreOffice Calc. O exercício local opcional com o Cosmos DB tem requisitos específicos de cada plataforma, indicados abaixo, e não requer uma subscrição do Azure.

## Folhas de cálculo

As folhas de cálculo são uma forma familiar de armazenar e explorar dados sem configurar primeiro uma base de dados. Nesta aula, aprenderá os seus componentes básicos, fórmulas e funções. Os exemplos utilizam o Microsoft Excel; outras aplicações de folhas de cálculo oferecem frequentemente funcionalidades semelhantes com nomes diferentes.

![Um livro vazio do Microsoft Excel com duas folhas de cálculo](../../../../translated_images/pt-PT/parts-of-spreadsheet.120711c82aa18a45.webp)

Uma folha de cálculo é um ficheiro e estará acessível no sistema de ficheiros de um computador, dispositivo ou sistema de ficheiros baseado na nuvem. O próprio software pode ser baseado no browser ou uma aplicação que tem de ser instalada num computador ou descarregada como aplicação. No Excel, estes ficheiros também são designados por **livros** e esta terminologia será utilizada no resto desta aula.

Um livro contém uma ou mais **folhas de cálculo**, cada uma identificada por um separador. Uma folha de cálculo contém **células**, que contêm valores ou fórmulas. Uma célula é a interseção de uma linha e uma coluna: as colunas são identificadas por letras e as linhas por números. Por exemplo, `B3` é a célula da coluna B, linha 3. As células de cabeçalho descrevem o significado dos valores numa linha ou coluna.

Para praticar estes conceitos, utilizaremos o exemplo de inventário incluído, originalmente distribuído através dos [Modelos da Microsoft](https://templates.office.com/).

### Gerir um inventário 

O ficheiro de folha de cálculo chamado "InventoryExample" é uma folha de cálculo formatada com os artigos de um inventário e contém três folhas de cálculo, cujos separadores se chamam "Inventory List", "Inventory Pick List" e "Bin Lookup". A linha 4 da folha de cálculo Inventory List é o cabeçalho, que descreve o valor de cada célula da coluna de cabeçalho.

Abra uma cópia de `InventoryExample.xltm` no Excel com as **macros desativadas**. O exercício de leitura de fórmulas não requer VBA. No LibreOffice Calc, examine as fórmulas, mas conte com algumas diferenças de formatação; nem carregar o ficheiro nem ver um valor em cache confirma que houve um novo cálculo.

![Uma fórmula realçada de uma lista de inventário de exemplo no Microsoft Excel](../../../../translated_images/pt-PT/formula-excel.ad1068c220892f5e.webp)

Há casos em que o valor de uma célula depende dos valores de outras células. A folha de cálculo Inventory List regista o custo de cada artigo do inventário, mas e se precisarmos de saber o valor de todo o inventário? [**As fórmulas**](https://support.microsoft.com/en-us/office/overview-of-formulas-34519a4e-1e8d-4f4b-84d4-d642c4f63263) executam operações sobre os dados das células e são utilizadas neste exemplo para calcular o valor do inventário. Esta folha de cálculo utiliza uma fórmula na coluna Inventory Value para calcular o valor de cada artigo, multiplicando a quantidade indicada sob o cabeçalho QTY pelo custo indicado nas células sob o cabeçalho COST. Faça duplo clique numa célula ou selecione-a para ver a fórmula. Repare que as fórmulas começam com um sinal de igual, seguido do cálculo ou operação. 

![Uma função realçada de uma lista de inventário de exemplo no Microsoft Excel](../../../../translated_images/pt-PT/function-excel.be2ae4feddc10ca0.webp)

Para calcular o total da coluna Inventory Value, utilize a função [**SUM**](https://support.microsoft.com/en-us/office/sum-function-043e1c7d-7726-4e80-8f32-07b23e057f89). Uma função é um cálculo com nome; os seus **argumentos** são os valores ou intervalos de células que utiliza. Por exemplo, `=SUM(D5:D10)` soma os valores das células D5 a D10. No exemplo do inventário, examine a fórmula em `B3` para ver quais as células de valor do inventário que contribuem para o total.

## NoSQL

NoSQL é um termo abrangente para as diferentes formas de armazenar dados não relacionais e pode ser interpretado como "não SQL", "não relacional" ou "não apenas SQL". Estes tipos de sistemas de bases de dados podem ser classificados em 4 tipos.

![Representação gráfica de um arquivo de dados chave-valor, com 4 chaves numéricas distintas associadas a 4 valores diferentes](../../../../translated_images/pt-PT/kv-db.e8f2b75686bbdfcb.webp)
> Fonte: [Blog de Michał Białecki](https://www.michalbialecki.com/2018/03/18/azure-cosmos-db-key-value-database-cloud/)

[As bases de dados de chave-valor](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data#keyvalue-data-stores) associam chaves únicas, que são identificadores exclusivos ligados a um valor. Estes pares são armazenados numa [tabela hash](https://www.hackerearth.com/practice/data-structures/hash-tables/basics-of-hash-tables/tutorial/) com uma função de hash adequada.


![Representação gráfica de um arquivo de dados em grafo, que mostra as relações entre pessoas, os seus interesses e localizações](../../../../translated_images/pt-PT/graph-db.d13629152f79a9da.webp)
> Fonte: [Microsoft](https://docs.microsoft.com/en-us/azure/cosmos-db/graph/graph-introduction#graph-database-by-example)

[As bases de dados de grafos](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data#graph-data-stores) descrevem relações entre dados e são representadas como uma coleção de nós e arestas. Um nó representa uma entidade, algo que existe no mundo real, como um estudante ou um extrato bancário. As arestas representam a relação entre duas entidades. Cada nó e cada aresta têm propriedades que fornecem informações adicionais sobre os nós e as arestas.

![Representação gráfica de um arquivo de dados colunar, que mostra uma base de dados de clientes com duas famílias de colunas chamadas Identity e Contact Info](../../../../translated_images/pt-PT/columnar-db.ffcfe73c3e9063a8.webp)

[Os arquivos de dados colunares](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data#columnar-data-stores) organizam os dados em colunas e linhas, como numa estrutura de dados relacional, mas cada coluna está dividida em grupos chamados famílias de colunas, em que todos os dados de uma coluna estão relacionados e podem ser obtidos e alterados numa única unidade. 


### Arquivos de dados de documentos com o Azure Cosmos DB 

[Os arquivos de dados de documentos](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data#document-data-stores) baseiam-se no conceito de arquivo de dados chave-valor e são constituídos por uma série de campos e objetos. Esta secção explora bases de dados de documentos com o emulador do Cosmos DB. 

O Azure Cosmos DB for NoSQL armazena documentos JSON e suporta uma linguagem de consulta semelhante a SQL. `SELECT` e `WHERE` será familiar a quem acompanhou a [aula anterior](../05-relational-databases/README.md), mas não se trata do mesmo dialeto SQL nem do mesmo modelo relacional. Por exemplo, as junções do Cosmos DB operam dentro de um item, e não entre contentores, como acontece nas junções relacionais entre tabelas. Utilizaremos o Emulador local do Cosmos DB para praticar a importação de documentos e as consultas.

Um documento é uma coleção de campos e valores de objetos, em que os campos descrevem o que representa o valor do objeto. Abaixo encontra-se um exemplo de documento.

```json
{
    "firstname": "Eva",
    "age": 44,
    "id": "8c74a315-aebf-4a16-bb38-2430a9896ce5",
    "_rid": "bHwDAPQz8s0BAAAAAAAAAA==",
    "_self": "dbs/bHwDAA==/colls/bHwDAPQz8s0=/docs/bHwDAPQz8s0BAAAAAAAAAA==/",
    "_etag": "\"00000000-0000-0000-9f95-010a691e01d7\"",
    "_attachments": "attachments/",
    "_ts": 1630544034
}
```

Os campos relevantes neste documento são: `firstname`, `id`, e `age`. Os restantes campos com sublinhados foram gerados pelo Cosmos DB.

#### Explorar dados com o Emulador do Cosmos DB

Utilize o **Azure Cosmos DB for NoSQL** emulador localmente, e não uma conta Azure paga. O [guia de configuração oficial](https://learn.microsoft.com/en-us/azure/cosmos-db/how-to-develop-emulator) disponibiliza um instalador para Windows (Windows 10 de 64 bits/11 ou Windows Server 2019, instalação com privilégios de administrador, pelo menos 2 GB de RAM e 10 GB de espaço em disco). Siga esse guia para iniciar o emulador e abrir o respetivo Data Explorer local. Instale-o apenas numa máquina em que tenha autorização para alterar certificados e regras da firewall.

Linux/Os utilizadores de macOS devem consultar as [variantes e limitações do emulador](https://learn.microsoft.com/en-us/azure/cosmos-db/emulator) e a [documentação do emulador para Linux](https://learn.microsoft.com/en-us/azure/cosmos-db/emulator-linux), em vez de presumirem que os passos para Windows funcionam sem alterações. As variantes diferem no suporte de plataformas e funcionalidades. Siga as instruções para importar certificados; não desative a validação TLS. Estas instruções da fonte foram revistas em dezembro de 2026; a interface do emulador não foi testada durante esta atualização.

O emulador abre uma janela do browser, onde a vista Explorer permite explorar documentos.

![A vista Explorer do Emulador do Cosmos DB](../../../../translated_images/pt-PT/cosmosdb-emulator-explorer.a1c80b1347206fe2.webp)

Crie uma base de dados local com o nome `SampleDB` e um contentor com o nome `Persons` com a chave de partição `/id`. Um contentor contém documentos. Para tornar os resultados reproduzíveis, utilize os seis registos de `PersonsData.json`, **em vez de** um conjunto de dados “Start with Sample”, que varia consoante a versão. Com **New Item**, cole um objeto de cada vez e adicione uma cadeia de caracteres única `id` (`"person-1"` a `"person-6"`), depois guarde. Não copie o array JSON exterior para um único item. Se utilizar uma interface de carregamento em massa, confirme que importa seis documentos separados e gera ou mantém IDs de cadeia de caracteres únicos.

![Explorar dados de exemplo no Emulador do Cosmos DB](../../../../translated_images/pt-PT/cosmosdb-emulator-persons.bf640586a7077c89.webp)

#### Consultar dados de documentos com o Emulador do Cosmos DB

Também podemos consultar os dados de exemplo clicando no novo botão SQL Query (segundo botão a contar da esquerda).

`SELECT * FROM c` devolve todos os documentos do contentor. Vamos adicionar uma cláusula where e encontrar todas as pessoas com menos de 40 anos.

`SELECT * FROM c where c.age < 40`

 ![Executar uma consulta SELECT sobre dados de exemplo no Emulador do Cosmos DB para encontrar documentos cujo campo age tenha um valor inferior a 40](../../../../translated_images/pt-PT/cosmosdb-emulator-persons-query.6905ebb497e3cd04.webp)

Com as seis pessoas incluídas, a consulta devolve **quatro** documentos: Christophe, Prema, Arthur e Zoe. A captura de ecrã mais antiga mostra um conjunto de dados diferente; os resultados devem corresponder aos registos incluídos.

#### JSON e documentos

JSON representa objetos, arrays e valores primitivos. O `PersonsData.json` ficheiro contém os seis objetos utilizados acima. Confirme os IDs de cadeia de caracteres únicos e a chave de partição antes de importar; uma resposta JSON não é automaticamente um item de base de dados válido.

A resposta JSON de uma API pode precisar de ser preparada antes de se tornar um item de base de dados: verifique a sua estrutura, identificador, chave de partição e campos reservados. O exemplo histórico abaixo representa um tweet obtido da conta Microsoft no Twitter e armazenado como documento.

```json
{
    "created_at": "2021-08-31T19:03:01.000Z",
    "id": "1432780985872142341",
    "text": "Blank slate. Like this tweet if you’ve ever painted in Microsoft Paint before. https://t.co/cFeEs8eOPK",
    "_rid": "dhAmAIUsA4oHAAAAAAAAAA==",
    "_self": "dbs/dhAmAA==/colls/dhAmAIUsA4o=/docs/dhAmAIUsA4oHAAAAAAAAAA==/",
    "_etag": "\"00000000-0000-0000-9f84-a0958ad901d7\"",
    "_attachments": "attachments/",
    "_ts": 1630537000
}
```

Os campos relevantes neste documento são: `created_at`, `id`, e `text`.

Este é um **registo histórico do Twitter de 2021**, e não uma instrução para chamar a API X/Twitter atual. Não é necessária uma conta de API. Ao importar os objetos de tweet fornecidos, mantenha as respetivas cadeias de caracteres `id`, `text` e `created_at`; omita os campos gerados pelo Cosmos `_rid`, `_self`, `_etag`, `_attachments` e `_ts` . O emulador gera os seus próprios metadados.

## 🚀 Desafio


Utilize os dez registos históricos de `TwitterData.json` num contentor separado:

1. Crie uma cópia de trabalho separada do ficheiro JSON. Em cada objeto, mantenha `id`, `text` e `created_at`; remova os campos gerados pelo Cosmos indicados acima.
1. Selecione **New Container**, escolha a `SampleDB` base de dados existente e atribua o nome ao contentor `Tweets`.
1. Defina a chave de partição como `/id`. Confirme que está a utilizar o **emulador local**, e não uma conta Azure faturável.
1. Abra `Tweets` e utilize **Upload Item** para importar a cópia limpa. Se a variante do emulador não tiver carregamento em massa, utilize **New Item** para cada objeto.
1. Execute `SELECT * FROM c` e confirme que existem **dez itens separados**, cada um com a respetiva cadeia de caracteres única original `id`. Não guarde o array exterior como um único item.

Experimente executar algumas consultas select para encontrar os documentos que contêm Microsoft no campo de texto. Sugestão: experimente utilizar a palavra-chave [LIKE](https://docs.microsoft.com/en-us/azure/cosmos-db/sql/sql-query-keywords#using-like-with-the--wildcard-character)

Consulta de referência: `SELECT c.id, c.text FROM c WHERE c.text LIKE '%Microsoft%'`. Tenha em atenção as maiúsculas e minúsculas, tal como no exemplo: seis dos dez objetos de tweet fornecidos contêm `Microsoft`. Se o emulador não estiver disponível, ainda pode examinar o JSON e aplicar um filtro Python equivalente (`'Microsoft' in item['text']`) para compreender os dados, mas isso **não valida a** execução de consultas no Cosmos.

### Validação opcional em tempo de execução

O utilitário auxiliar de manutenção [`validate_cosmos.py`](../../../../2-Working-With-Data/tests/validate_cosmos.py) realiza estas importações e consultas num ponto final **NoSQL** já em execução. No modo de emulador, cria uma base de dados de validação com um nome único, verifica as `/id` chaves de partição e as operações de ida e volta dos documentos e, em seguida, elimina apenas essa base de dados. Também verifica que um item duplicado é rejeitado com HTTP 409 e que uma consulta malformada recebe HTTP 400. Não instala um emulador, não aprovisiona uma conta Azure nem valida a interface do Data Explorer.

Na raiz do repositório, instale as dependências opcionais num ambiente isolado:

```shell
python -m pip install -r 2-Working-With-Data/tests/requirements-cosmos.txt
python 2-Working-With-Data/tests/validate_cosmos.py --run
```

Antes de executar, forneça `COSMOS_KEY` de forma privada através do seu ambiente e defina `COSMOS_ENDPOINT` como o ponto final HTTPS do emulador (o valor predefinido é `https://localhost:8081/`). Siga as instruções oficiais para importar certificados; `COSMOS_CA_BUNDLE` pode apontar para um conjunto de certificados PEM fidedignos. Nunca desative a verificação TLS nem submeta chaves para controlo de versões. Os números esperados são **6 pessoas, 4 com menos de 40 anos, 10 tweets e 6 correspondências de Microsoft sensíveis a maiúsculas e minúsculas**. A falta de dependências ou de configuração é assinalada como uma verificação bloqueada, não como aprovada.

Os testes na cloud constituem um percurso separado, explicitamente autorizado para responsáveis pela manutenção, e utilizam **autenticação Microsoft Entra sem chave**, não `COSMOS_KEY`. Um responsável pela manutenção autorizado tem primeiro de preparar uma `dsbeg-validate-*` conta NoSQL, uma `dsbeg-validation-*` base de dados e `Persons`/`Tweets` contentores vazios com a chave de partição `/id` através das APIs de gestão do Azure. As permissões de plano de dados do Entra não substituem as permissões de gestão necessárias para criar bases de dados e contentores. Utilize as [orientações sobre funções nativas de plano de dados do Cosmos DB](https://learn.microsoft.com/en-us/azure/cosmos-db/how-to-connect-role-based-access-control), limitando a função incorporada Data Contributor a essa base de dados dedicada.

Depois de confirmar a identidade do CLI com sessão iniciada e a subscrição, forneça o ponto final de forma privada e execute:

```shell
python 2-Working-With-Data/tests/validate_cosmos.py --run --allow-cloud --entra --subscription "<verified-subscription>" --database "<dedicated-database>" --report "<report-path>"
```

Neste modo, o auxiliar apenas importa e consulta dados; não cria nem elimina a base de dados preparada. O proprietário do recurso tem de eliminar a conta dedicada/grupo de recursos num `finally` procedimento de limpeza e verificar de forma independente que já não existe, mesmo quando a validação falha. Um relatório de API bem-sucedido não certifica que a limpeza foi efetuada. Nunca conceda permissões ao nível de toda a subscrição para esta verificação.

Os testes na cloud podem gerar custos, e o respetivo resultado não prova que o emulador local ou a respetiva interface funcionem. Os pedidos de pull normais não devem aprovisionar recursos na cloud nem receber credenciais do Azure. Podem executar os testes de fixtures da biblioteca padrão e de isolamento com `python -m unittest discover -s 2-Working-With-Data/tests -p test_cosmos.py -v`.

## [Questionário pós-aula](https://ff-quizzes.netlify.app/en/ds/quiz/11)



## Revisão e estudo autónomo

- Esta folha de cálculo inclui algumas opções de formatação e funcionalidades adicionais que esta aula não aborda. A Microsoft tem uma [vasta biblioteca de documentação e vídeos](https://support.microsoft.com/excel) sobre o Excel, caso tenha interesse em saber mais.

- Esta documentação de arquitetura descreve as características dos diferentes tipos de dados não relacionais: [Dados não relacionais e NoSQL](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data)

- O Cosmos DB é uma base de dados não relacional baseada na cloud que também pode armazenar os diferentes tipos de NoSQL mencionados nesta aula. Saiba mais sobre estes tipos neste [módulo do Microsoft Learn sobre o Cosmos DB](https://docs.microsoft.com/en-us/learn/paths/work-with-nosql-data-in-azure-cosmos-db/)

## Trabalho

[Lucros da Soda](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->