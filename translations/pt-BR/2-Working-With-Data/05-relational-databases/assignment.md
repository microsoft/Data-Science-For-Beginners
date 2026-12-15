# Exibindo dados de aeroportos

Você recebeu um [banco de dados](https://raw.githubusercontent.com/Microsoft/Data-Science-For-Beginners/main/2-Working-With-Data/05-relational-databases/airports.db) criado com [SQLite](https://sqlite.org/index.html) que contém informações sobre aeroportos. O esquema é exibido abaixo. Você usará a [extensão SQLite](https://marketplace.visualstudio.com/items?itemName=alexcvzz.vscode-sqlite&WT.mc_id=academic-77958-bethanycheum) no [Visual Studio Code](https://code.visualstudio.com?WT.mc_id=academic-77958-bethanycheum) para exibir informações sobre os aeroportos de diferentes cidades.

## Instruções

Para começar a atividade, você precisará seguir algumas etapas. Será necessário instalar algumas ferramentas e baixar o banco de dados de exemplo.

### Configure seu sistema

Você pode usar o Visual Studio Code e a extensão SQLite para interagir com o banco de dados.

1. Acesse [code.visualstudio.com](https://code.visualstudio.com?WT.mc_id=academic-77958-bethanycheum) e siga as instruções para instalar o Visual Studio Code
1. Instale a [extensão SQLite](https://marketplace.visualstudio.com/items?itemName=alexcvzz.vscode-sqlite&WT.mc_id=academic-77958-bethanycheum) conforme as instruções na página do Marketplace

### Baixe e abra o banco de dados

Em seguida, você baixará e abrirá o banco de dados.

1. Baixe o [arquivo do banco de dados no GitHub](https://raw.githubusercontent.com/Microsoft/Data-Science-For-Beginners/main/2-Working-With-Data/05-relational-databases/airports.db) e salve-o em um diretório
1. Abra o Visual Studio Code
1. Abra o banco de dados na extensão SQLite selecionando **Ctl-Shift-P** (ou **Cmd-Shift-P** no Mac) e digitando `SQLite: Open database`
1. Selecione **Escolher banco de dados de arquivo** e abra o arquivo **airports.db** que você baixou anteriormente
1. Depois de abrir o banco de dados (você não verá nenhuma atualização na tela), crie uma nova janela de consulta selecionando **Ctl-Shift-P** (ou **Cmd-Shift-P** no Mac) e digitando `SQLite: New query`

Depois de aberta, a nova janela de consulta pode ser usada para executar instruções SQL no banco de dados. Você pode usar o comando **Ctl-Shift-Q** (ou **Cmd-Shift-Q** no Mac) para executar consultas no banco de dados.

> [!NOTE] 
> Para obter mais informações sobre a extensão SQLite, consulte a [documentação](https://marketplace.visualstudio.com/items?itemName=alexcvzz.vscode-sqlite&WT.mc_id=academic-77958-bethanycheum)

## Esquema do banco de dados

O esquema de um banco de dados é o design e a estrutura de suas tabelas. O banco de dados **airports** tem duas tabelas, `cities`que contém uma lista de cidades do Reino Unido e da Irlanda, e `airports`que contém a lista de todos os aeroportos. Como algumas cidades podem ter vários aeroportos, foram criadas duas tabelas para armazenar as informações. Neste exercício, você usará junções para exibir informações de diferentes cidades.

| Cidades           |
| ---------------- |
| id (PK, inteiro) |
| city (texto)      |
| country (texto)   |

| Aeroportos                         |
| -------------------------------- |
| id (PK, inteiro)                 |
| name (texto)                      |
| code (texto)                      |
| city_id (FK para id em **Cidades**) |

## Atividade

Crie consultas que retornem as seguintes informações:

1. todos os nomes de cidades na tabela `Cities` tabela
1. todas as cidades da Irlanda na tabela `Cities` tabela
1. todos os nomes de aeroportos com suas respectivas cidades e países
1. todos os aeroportos de Londres, Reino Unido

## Critérios de avaliação

| Excelente | Adequado | Precisa melhorar |
| --------- | -------- | ----------------- |
| Quatro consultas executáveis e somente de leitura retornam as colunas e linhas corretas solicitadas; explica os aeroportos sem correspondência | Pelo menos três consultas funcionam, mas as junções ou a interpretação precisam de esclarecimentos | Menos de três consultas corretas ou uma junção sem uma chave correspondente |

## Consultas de referência e verificações

O repositório já inclui `airports.db`; não é necessário baixar nada depois de cloná-lo. Um editor compatível com SQLite ou a biblioteca padrão do Python `sqlite3` pode consultá-lo localmente. Não edite o banco de dados para fazer as contagens coincidirem.

```sql
SELECT city FROM cities ORDER BY city;
SELECT city FROM cities WHERE country = 'Ireland' ORDER BY city;
SELECT airports.name, cities.city, cities.country
FROM airports INNER JOIN cities ON airports.city_id = cities.id
ORDER BY airports.name;
SELECT airports.name, airports.code
FROM airports INNER JOIN cities ON airports.city_id = cities.id
WHERE cities.city = 'London' AND cities.country = 'United Kingdom'
ORDER BY airports.name;
```

Na versão incluída, espere **170**, **16**, **180** e **6** linhas, respectivamente. Há 181 aeroportos, mas um deles não tem uma cidade correspondente; uma junção interna o exclui. Encontre-o com uma consulta `LEFT JOIN` e `WHERE cities.id IS NULL`. Uma junção também pode aumentar a quantidade de linhas quando as chaves não são exclusivas; portanto, sempre examine as chaves em vez de presumir que as tabelas têm o mesmo tamanho.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->