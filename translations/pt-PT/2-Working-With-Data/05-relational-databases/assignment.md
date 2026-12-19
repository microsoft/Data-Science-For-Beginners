# Apresentar dados de aeroportos

Foi-lhe fornecida uma [base de dados](https://raw.githubusercontent.com/Microsoft/Data-Science-For-Beginners/main/2-Working-With-Data/05-relational-databases/airports.db) criada com [SQLite](https://sqlite.org/index.html) que contém informações sobre aeroportos. O esquema é apresentado abaixo. Vai utilizar a [extensão SQLite](https://marketplace.visualstudio.com/items?itemName=alexcvzz.vscode-sqlite&WT.mc_id=academic-77958-bethanycheum) no [Visual Studio Code](https://code.visualstudio.com?WT.mc_id=academic-77958-bethanycheum) para apresentar informações sobre os aeroportos de diferentes cidades.

## Instruções

Para começar a tarefa, terá de realizar alguns passos. Terá de instalar algumas ferramentas e transferir a base de dados de exemplo.

### Configurar o sistema

Pode utilizar o Visual Studio Code e a extensão SQLite para interagir com a base de dados.

1. Aceda a [code.visualstudio.com](https://code.visualstudio.com?WT.mc_id=academic-77958-bethanycheum) e siga as instruções para instalar o Visual Studio Code
1. Instale a extensão [SQLite](https://marketplace.visualstudio.com/items?itemName=alexcvzz.vscode-sqlite&WT.mc_id=academic-77958-bethanycheum) conforme indicado na página da extensão no Marketplace

### Transferir e abrir a base de dados

Em seguida, irá transferir e abrir a base de dados.

1. Transfira o [ficheiro da base de dados do GitHub](https://raw.githubusercontent.com/Microsoft/Data-Science-For-Beginners/main/2-Working-With-Data/05-relational-databases/airports.db) e guarde-o num diretório
1. Abra o Visual Studio Code
1. Abra a base de dados na extensão SQLite selecionando **Ctl-Shift-P** (ou **Cmd-Shift-P** num Mac) e escrevendo `SQLite: Open database`
1. Selecione **Escolher base de dados a partir de ficheiro** e abra o ficheiro **airports.db** que transferiu anteriormente
1. Depois de abrir a base de dados (não verá nenhuma alteração no ecrã), crie uma nova janela de consulta selecionando **Ctl-Shift-P** (ou **Cmd-Shift-P** num Mac) e escrevendo `SQLite: New query`

Depois de aberta, pode utilizar a nova janela de consulta para executar instruções SQL na base de dados. Pode utilizar o comando **Ctl-Shift-Q** (ou **Cmd-Shift-Q** num Mac) para executar consultas na base de dados.

> [!NOTE] 
> Para obter mais informações sobre a extensão SQLite, pode consultar a [documentação](https://marketplace.visualstudio.com/items?itemName=alexcvzz.vscode-sqlite&WT.mc_id=academic-77958-bethanycheum)

## Esquema da base de dados

O esquema de uma base de dados corresponde ao desenho e à estrutura das suas tabelas. A base de dados **airports** tem duas tabelas: `cities`, que contém uma lista de cidades do Reino Unido e da Irlanda, e `airports`, que contém a lista de todos os aeroportos. Como algumas cidades podem ter vários aeroportos, foram criadas duas tabelas para armazenar as informações. Neste exercício, irá utilizar junções para apresentar informações sobre diferentes cidades.

| Cidades           |
| ---------------- |
| id (chave primária, inteiro) |
| cidade (texto)      |
| país (texto)   |

| Aeroportos                         |
| -------------------------------- |
| id (chave primária, inteiro)                 |
| nome (texto)                      |
| código (texto)                      |
| city_id (chave estrangeira para id em **Cidades**) |

## Tarefa

Crie consultas que devolvam as seguintes informações:

1. todos os nomes das cidades na tabela `Cities` tabela
1. todas as cidades da Irlanda na tabela `Cities` tabela
1. todos os nomes dos aeroportos, juntamente com a respetiva cidade e país
1. todos os aeroportos de Londres, Reino Unido

## Critérios de avaliação

| Excelente | Adequado | Precisa de melhorar |
| --------- | -------- | ----------------- |
| Quatro consultas executáveis e só de leitura devolvem as colunas e linhas corretas pedidas; explica os aeroportos sem correspondência | Pelo menos três consultas funcionam, mas é necessário esclarecer as junções ou a interpretação | Menos de três consultas corretas ou uma junção sem uma chave correspondente |

## Consultas de referência e verificações

O repositório já inclui `airports.db`; não é necessário transferir nada depois de o clonar. Um editor compatível com SQLite ou a biblioteca da Python incluída na biblioteca padrão `sqlite3` pode consultá-la localmente. Não edite a base de dados para fazer corresponder as contagens.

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

Na versão incluída, espere obter **170**, **16**, **180** e **6** linhas, respetivamente. Existem 181 aeroportos, mas um não tem uma cidade correspondente; uma junção interna exclui-o. Encontre-o com uma `LEFT JOIN` junção `WHERE cities.id IS NULL`. Uma junção também pode aumentar o número de linhas quando as chaves não são únicas, por isso verifique sempre as chaves em vez de presumir que as tabelas têm o mesmo tamanho.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->