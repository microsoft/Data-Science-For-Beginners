# Trabalhando com dados: não relacionaisl Data

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/pt-BR/06-NoSQL.42a91ea0cd5769fe.webp)|
|:---:|
|Trabalhando com dados NoSQL - _Esquema ilustrado por [@nitya](https://twitter.com/nitya)_ |

## [Questionário pré-aula](https://ff-quizzes.netlify.app/en/ds/quiz/10)

Os dados não se limitam a bancos de dados relacionais. Esta aula se concentra em dados não relacionais e abordará os fundamentos de planilhas e NoSQL.

## Objetivos de aprendizagem e pré-requisitos

Dê continuidade à aula 05 comparando planilhas tabulares com documentos JSON, calculando o lucro usando referências a células e filtrando campos de documentos. O exercício de planilha requer Excel ou LibreOffice Calc. O exercício local opcional com Cosmos DB tem requisitos específicos de plataforma abaixo e não requer uma assinatura do Azure.

## Planilhas

As planilhas são uma forma conhecida de armazenar e explorar dados sem antes configurar um banco de dados. Nesta aula, você aprenderá seus componentes básicos, fórmulas e funções. Os exemplos usam o Microsoft Excel; outros aplicativos de planilha geralmente oferecem recursos semelhantes com nomes diferentes.

![Uma pasta de trabalho vazia do Microsoft Excel com duas planilhas](../../../../translated_images/pt-BR/parts-of-spreadsheet.120711c82aa18a45.webp)

Uma planilha é um arquivo que pode ser acessado no sistema de arquivos de um computador, dispositivo ou sistema de arquivos na nuvem. O próprio software pode ser baseado em navegador ou um aplicativo que precisa ser instalado em um computador ou baixado como app. No Excel, esses arquivos também são chamados de **pastas de trabalho** e essa terminologia será usada no restante desta aula.

Uma pasta de trabalho contém uma ou mais **planilhas**, cada uma identificada por uma guia. Uma planilha contém **células**, que armazenam valores ou fórmulas. Uma célula é a interseção de uma linha com uma coluna: as colunas têm rótulos de letras e as linhas, rótulos de números. Por exemplo, `B3` é a célula da coluna B, linha 3. As células de cabeçalho descrevem o significado dos valores em uma linha ou coluna.

Para praticar esses conceitos, usaremos o exemplo de inventário incluído, originalmente distribuído por meio dos [Modelos da Microsoft](https://templates.office.com/).

### Gerenciando um inventário 

O arquivo de planilha chamado "InventoryExample" é uma planilha formatada com itens de um inventário e contém três planilhas, cujas guias são "Inventory List", "Inventory Pick List" e "Bin Lookup". A linha 4 da planilha Inventory List é o cabeçalho, que descreve o valor de cada célula na coluna do cabeçalho.

Abra uma cópia de `InventoryExample.xltm` no Excel com as **macros desabilitadas**. O exercício de leitura de fórmulas não requer VBA. No LibreOffice Calc, confira as fórmulas, mas espere algumas diferenças de formatação; nem carregar o arquivo nem visualizar um valor em cache verifica se houve recálculo.

![Uma fórmula destacada em um exemplo de lista de inventário no Microsoft Excel](../../../../translated_images/pt-BR/formula-excel.ad1068c220892f5e.webp)

Há casos em que o valor de uma célula depende dos valores de outras células. A planilha Inventory List acompanha o custo de cada item do inventário, mas e se precisarmos saber o valor de tudo o que há no inventário? [**Fórmulas**](https://support.microsoft.com/en-us/office/overview-of-formulas-34519a4e-1e8d-4f4b-84d4-d642c4f63263) executam operações nos dados das células e são usadas para calcular o custo do inventário neste exemplo. Esta planilha usa uma fórmula na coluna Inventory Value para calcular o valor de cada item, multiplicando a quantidade sob o cabeçalho QTY pelo custo nas células sob o cabeçalho COST. Clicar duas vezes em uma célula ou destacá-la exibirá a fórmula. Você verá que as fórmulas começam com um sinal de igual, seguido pelo cálculo ou operação. 

![Uma função destacada em um exemplo de lista de inventário no Microsoft Excel](../../../../translated_images/pt-BR/function-excel.be2ae4feddc10ca0.webp)

Para somar a coluna Inventory Value, use a função [**SUM**](https://support.microsoft.com/en-us/office/sum-function-043e1c7d-7726-4e80-8f32-07b23e057f89). Uma função é um cálculo nomeado; seus **argumentos** são os valores ou intervalos de células que ela usa. Por exemplo, `=SUM(D5:D10)` soma os valores das células D5 a D10. No exemplo de inventário, confira a fórmula em `B3` para ver quais células de valor do inventário contribuem para o total.

## NoSQL

NoSQL é um termo abrangente para as diferentes formas de armazenar dados não relacionais e pode ser interpretado como "não SQL", "não relacional" ou "não apenas SQL". Esses tipos de sistemas de banco de dados podem ser classificados em 4 tipos.

![Representação gráfica de um armazenamento de dados de chave-valor, mostrando 4 chaves numéricas exclusivas associadas a 4 valores diferentes](../../../../translated_images/pt-BR/kv-db.e8f2b75686bbdfcb.webp)
> Fonte: [Blog de Michał Białecki](https://www.michalbialecki.com/2018/03/18/azure-cosmos-db-key-value-database-cloud/)

[Chave-valor](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data#keyvalue-data-stores) bancos de dados emparelham chaves exclusivas, que são identificadores exclusivos associados a um valor. Esses pares são armazenados usando uma [tabela hash](https://www.hackerearth.com/practice/data-structures/hash-tables/basics-of-hash-tables/tutorial/) com uma função de hash apropriada.


![Representação gráfica de um armazenamento de dados em grafo, mostrando as relações entre pessoas, seus interesses e locais](../../../../translated_images/pt-BR/graph-db.d13629152f79a9da.webp)
> Fonte: [Microsoft](https://docs.microsoft.com/en-us/azure/cosmos-db/graph/graph-introduction#graph-database-by-example)

[Grafos](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data#graph-data-stores) bancos de dados descrevem relações nos dados e são representados como uma coleção de nós e arestas. Um nó representa uma entidade, algo que existe no mundo real, como um estudante ou um extrato bancário. As arestas representam a relação entre duas entidades. Cada nó e aresta têm propriedades que fornecem informações adicionais sobre cada nó e aresta.

![Representação gráfica de um armazenamento de dados colunar, mostrando um banco de dados de clientes com duas famílias de colunas chamadas Identity e Contact Info](../../../../translated_images/pt-BR/columnar-db.ffcfe73c3e9063a8.webp)

[Colunares](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data#columnar-data-stores) os armazenamentos de dados organizam os dados em colunas e linhas, como em uma estrutura de dados relacional, mas cada coluna é dividida em grupos chamados famílias de colunas, nos quais todos os dados de uma coluna estão relacionados e podem ser recuperados e alterados como uma unidade. 


### Armazenamentos de dados de documentos com o Azure Cosmos DB 

[Documentos](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data#document-data-stores) os armazenamentos de dados se baseiam no conceito de armazenamento de dados de chave-valor e são compostos por uma série de campos e objetos. Esta seção explorará bancos de dados de documentos com o emulador do Cosmos DB. 

O Azure Cosmos DB for NoSQL armazena documentos JSON e dá suporte a uma linguagem de consulta semelhante a SQL. `SELECT` e `WHERE` será familiar para quem viu a [aula anterior](../05-relational-databases/README.md), mas não se trata do mesmo dialeto SQL nem do mesmo modelo relacional. Por exemplo, as junções do Cosmos DB operam dentro de um item, não entre contêineres como as junções relacionais entre tabelas. Usaremos o Cosmos DB Emulator local para praticar a importação e a consulta de documentos.

Um documento é uma coleção de campos e valores de objetos, em que os campos descrevem o que o valor do objeto representa. Abaixo está um exemplo de documento.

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

Os campos de interesse neste documento são: `firstname`, `id`, e `age`. Os demais campos com sublinhados foram gerados pelo Cosmos DB.

#### Explorando dados com o Cosmos DB Emulator

Use o **Azure Cosmos DB for NoSQL** emulador localmente, e não uma conta paga do Azure. O [guia oficial de configuração](https://learn.microsoft.com/en-us/azure/cosmos-db/how-to-develop-emulator) fornece um instalador para Windows (Windows 10 de 64 bits/11 ou Windows Server 2019, instalação com privilégios administrativos, pelo menos 2 GB de RAM e 10 GB de espaço em disco). Siga esse guia para iniciar o emulador e abrir o Data Explorer local. Instale-o somente em uma máquina na qual você tenha permissão para alterar certificados e regras de firewall.

Linux/os usuários de macOS devem consultar as [variantes e limitações do emulador](https://learn.microsoft.com/en-us/azure/cosmos-db/emulator) e a [documentação do emulador para Linux](https://learn.microsoft.com/en-us/azure/cosmos-db/emulator-linux), em vez de presumir que as etapas para Windows funcionam sem alterações. As variantes diferem quanto à plataforma e ao suporte a recursos. Siga as instruções para importar certificados; não desative a validação de TLS. Estas instruções de origem foram revisadas em dezembro de 2026; a interface do emulador não foi testada durante esta revisão.

O Emulator abre uma janela do navegador, na qual a visualização Explorer permite explorar documentos.

![A visualização Explorer do Cosmos DB Emulator](../../../../translated_images/pt-BR/cosmosdb-emulator-explorer.a1c80b1347206fe2.webp)

Crie um banco de dados local chamado `SampleDB` e um contêiner chamado `Persons` com a chave de partição `/id`. Um contêiner armazena documentos. Para que os resultados sejam reproduzíveis, use os seis registros de `PersonsData.json`, **em vez de** um conjunto de dados “Start with Sample” cuja versão depende do ambiente. Com **New Item**, cole um objeto por vez e adicione uma string exclusiva `id` (`"person-1"` a `"person-6"`), depois salve. Não copie o array JSON externo como um único item. Se estiver usando uma interface de carregamento em lote, verifique se ela importa seis documentos separados e gera ou mantém IDs de string exclusivos.

![Explorando dados de exemplo no Cosmos DB Emulator](../../../../translated_images/pt-BR/cosmosdb-emulator-persons.bf640586a7077c89.webp)

#### Consultando dados de documentos com o Cosmos DB Emulator

Também podemos consultar os dados de exemplo clicando no novo botão SQL Query (segundo botão a partir da esquerda).

`SELECT * FROM c` retorna todos os documentos do contêiner. Vamos adicionar uma cláusula where e encontrar todas as pessoas com menos de 40 anos.

`SELECT * FROM c where c.age < 40`

 ![Executando uma consulta SELECT nos dados de exemplo do Cosmos DB Emulator para encontrar documentos cujo campo age tenha um valor inferior a 40](../../../../translated_images/pt-BR/cosmosdb-emulator-persons-query.6905ebb497e3cd04.webp)

Com as seis pessoas incluídas, a consulta retorna **quatro** documentos: Christophe, Prema, Arthur e Zoe. A captura de tela mais antiga mostra um exemplo diferente; seu resultado deve corresponder aos registros incluídos.

#### JSON e documentos

JSON representa objetos, arrays e valores primitivos. O arquivo `PersonsData.json` contém os seis objetos usados acima. Confirme os IDs de string exclusivos e a chave de partição antes de importar; uma resposta JSON não é automaticamente um item válido do banco de dados.

A resposta JSON de uma API talvez precise ser preparada antes de se tornar um item do banco de dados: verifique sua estrutura, o identificador, a chave de partição e os campos reservados. O exemplo histórico abaixo representa um tuíte recuperado da conta do Twitter da Microsoft e armazenado como documento.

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

Os campos de interesse neste documento são: `created_at`, `id`, e `text`.

Este é um **registro histórico do Twitter de 2021**, e não uma instrução para chamar a API X atual do/Twitter. Não é necessária uma conta de API. Ao importar os objetos de tuíte fornecidos, mantenha suas strings `id`, `text` e `created_at`; omita os campos gerados pelo Cosmos `_rid`, `_self`, `_etag`, `_attachments` e `_ts` . O emulador gera seus próprios metadados.

## 🚀 Desafio


Use os dez registros históricos em `TwitterData.json` em um contêiner separado:

1. Faça uma cópia de trabalho separada do arquivo JSON. Para cada objeto, mantenha `id`, `text` e `created_at`; remova os campos gerados pelo Cosmos listados acima.
1. Selecione **New Container**, escolha o `SampleDB` banco de dados existente e dê ao contêiner o nome `Tweets`.
1. Defina a chave de partição como `/id`. Confirme que está usando o **emulador local**, e não uma conta do Azure cobrada.
1. Abra `Tweets` e use **Upload Item** para importar sua cópia limpa. Se a variante do emulador não tiver carregamento em lote, use **New Item** para cada objeto.
1. Execute `SELECT * FROM c` e verifique se há **dez itens separados**, cada um com sua string exclusiva original `id`. Não salve o array externo como um único item.

Tente executar algumas consultas select para encontrar os documentos que têm Microsoft no campo text. Dica: tente usar a palavra-chave [LIKE](https://docs.microsoft.com/en-us/azure/cosmos-db/sql/sql-query-keywords#using-like-with-the--wildcard-character)

Consulta de referência: `SELECT c.id, c.text FROM c WHERE c.text LIKE '%Microsoft%'`. Use a distinção entre maiúsculas e minúsculas mostrada aqui: seis dos dez objetos de tuíte fornecidos contêm `Microsoft`. Se o emulador não estiver disponível, ainda é possível inspecionar o JSON e aplicar um filtro equivalente em Python (`'Microsoft' in item['text']`) para entender os dados, mas isso **não valida a execução de consultas do** Cosmos.

### Validação opcional em tempo de execução

O auxiliar de manutenção [`validate_cosmos.py`](../../../../2-Working-With-Data/tests/validate_cosmos.py) executa essas importações e consultas em um endpoint **NoSQL** já em execução. No modo emulador, ele cria um banco de dados de validação com nome exclusivo, verifica as `/id` chaves de partição e a ida e volta dos documentos, e então exclui somente esse banco de dados. Também verifica se um item duplicado é rejeitado com HTTP 409 e se uma consulta malformada resulta em HTTP 400. Ele não instala um emulador, provisiona uma conta do Azure nem valida a interface do Data Explorer.

Na raiz do repositório, instale as dependências opcionais em um ambiente isolado:

```shell
python -m pip install -r 2-Working-With-Data/tests/requirements-cosmos.txt
python 2-Working-With-Data/tests/validate_cosmos.py --run
```

Antes de executar, forneça `COSMOS_KEY` de forma privada pelo ambiente e defina `COSMOS_ENDPOINT` como o endpoint HTTPS do emulador (o padrão é `https://localhost:8081/`). Siga as instruções oficiais para importar certificados; `COSMOS_CA_BUNDLE` pode apontar para um pacote de certificados PEM confiável. Nunca desative a verificação de TLS nem faça commit de chaves. As contagens esperadas são **6 pessoas, 4 com menos de 40 anos, 10 tuítes e 6 correspondências de Microsoft que diferenciam maiúsculas de minúsculas**. Dependências ou configurações ausentes indicam uma verificação bloqueada, não aprovada.

Os testes na nuvem são um fluxo separado para mantenedores, explicitamente autorizado, e usam **autenticação sem chave do Microsoft Entra**, não `COSMOS_KEY`. Um mantenedor autorizado deve primeiro preparar uma conta dedicada `dsbeg-validate-*` conta NoSQL, um `dsbeg-validation-*` banco de dados e contêineres vazios `Persons`/`Tweets` contêineres com chave de partição `/id` por meio das APIs de gerenciamento do Azure. As permissões do plano de dados do Entra não substituem as permissões de gerenciamento necessárias para criar bancos de dados e contêineres. Use as [orientações nativas sobre a função de plano de dados do Cosmos DB](https://learn.microsoft.com/en-us/azure/cosmos-db/how-to-connect-role-based-access-control), limitando a função interna de Colaborador de Dados a esse banco de dados dedicado.

Depois de confirmar a identidade e a assinatura da CLI com a sessão iniciada, forneça o endpoint em particular e execute:

```shell
python 2-Working-With-Data/tests/validate_cosmos.py --run --allow-cloud --entra --subscription "<verified-subscription>" --database "<dedicated-database>" --report "<report-path>"
```

Nesse modo, o auxiliar apenas importa e consulta dados; ele não cria nem exclui o banco de dados preparado. O proprietário do recurso deve excluir a conta dedicada/e o grupo de recursos em um `finally` processo de limpeza e verificar, de forma independente, que eles não existem, mesmo quando a validação falhar. Um relatório de API bem-sucedido não atesta que a limpeza foi realizada. Nunca conceda permissões para toda a assinatura para essa verificação.

Os testes na nuvem podem gerar cobranças, e o resultado não comprova que o emulador local ou sua interface funcionem. Solicitações de pull comuns não devem provisionar recursos na nuvem nem receber credenciais do Azure. Elas podem executar o fixture da biblioteca padrão e os testes de isolamento com `python -m unittest discover -s 2-Working-With-Data/tests -p test_cosmos.py -v`.

## [Questionário pós-aula](https://ff-quizzes.netlify.app/en/ds/quiz/11)



## Revisão e estudo autônomo

- Há alguns recursos e formatações adicionais nesta planilha que esta aula não aborda. A Microsoft tem uma [ampla biblioteca de documentação e vídeos](https://support.microsoft.com/excel) sobre o Excel, caso tenha interesse em saber mais.

- Esta documentação de arquitetura detalha as características dos diferentes tipos de dados não relacionais: [Dados não relacionais e NoSQL](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data)

- O Cosmos DB é um banco de dados não relacional baseado na nuvem que também pode armazenar os diferentes tipos de NoSQL mencionados nesta aula. Saiba mais sobre esses tipos neste [módulo do Microsoft Learn sobre o Cosmos DB](https://docs.microsoft.com/en-us/learn/paths/work-with-nosql-data-in-azure-cosmos-db/)

## Atividade

[Lucros do Soda](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->