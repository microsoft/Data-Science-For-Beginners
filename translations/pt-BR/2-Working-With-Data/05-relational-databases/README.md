# Trabalhando com dados: bancos de dados relacionaitabases

|![ Sketchnote bs [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/pt-BR/05-RelationalData.af50f5a3e50f7456.webp)|
|:---:|
| Trabalhando com dados: bancos de dados relacionais - _Esquema por [@nitya](https://twitter.com/nitya)_ |

É provável que você já tenha usado uma planilha para armazenar informações. Havia um conjunto de linhas e colunas, em que as linhas continham as informações (ou dados), e as colunas descreviam as informações (às vezes chamadas de metadados). Um banco de dados relacional se baseia nesse princípio fundamental de colunas e linhas em tabelas, permitindo que você distribua informações por várias tabelas. Isso permite trabalhar com dados mais complexos, evitar duplicações e ter flexibilidade na maneira de explorar os dados. Vamos explorar os conceitos de um banco de dados relacional.

## [Questionário pré-aula](https://ff-quizzes.netlify.app/en/ds/quiz/8)

## Tudo começa com tabelas

O elemento central de um banco de dados relacional são as tabelas. Assim como em uma planilha, uma tabela é um conjunto de colunas e linhas. A linha contém os dados ou as informações com que queremos trabalhar, como o nome de uma cidade ou a quantidade de chuva. As colunas descrevem os dados que armazenam.

Vamos começar nossa exploração criando uma tabela para armazenar informações sobre cidades. Podemos começar pelo nome e pelo país. Você poderia armazenar essas informações em uma tabela como esta:

| Cidade     | País       |
| -------- | ------------- |
| Tóquio    | Japão         |
| Atlanta  | Estados Unidos |
| Auckland | Nova Zelândia   |

Observe que os nomes das colunas **Cidade** e **País** descrevem os dados armazenados, e cada linha contém informações sobre uma cidade.

## As limitações de usar uma única tabela

É provável que a tabela acima lhe pareça bastante familiar. Vamos começar a adicionar alguns dados à nossa crescente base de dados: a precipitação anual (em milímetros). Vamos nos concentrar nos anos de 2018, 2019 e 2020. Se adicionássemos os dados de Tóquio, a tabela poderia ficar assim:

| Cidade  | País | Ano | Quantidade |
| ----- | ------- | ---- | ------ |
| Tóquio | Japão   | 2020 | 1690   |
| Tóquio | Japão   | 2019 | 1874   |
| Tóquio | Japão   | 2018 | 1445   |

O que você percebe na nossa tabela? Talvez tenha notado que estamos repetindo o nome e o país da cidade várias vezes. Isso pode ocupar bastante espaço de armazenamento, além de ser em grande parte desnecessário. Afinal, Tóquio só tem um nome que nos interessa.

Certo, vamos tentar outra coisa. Vamos adicionar novas colunas para cada ano:

| Cidade     | País       | 2018 | 2019 | 2020 |
| -------- | ------------- | ---- | ---- | ---- |
| Tóquio    | Japão         | 1445 | 1874 | 1690 |
| Atlanta  | Estados Unidos | 1779 | 1111 | 1683 |
| Auckland | Nova Zelândia   | 1386 | 942  | 1176 |

Embora isso evite a duplicação de linhas, cria outros desafios. Teríamos que modificar a estrutura da tabela sempre que surgisse um novo ano. Além disso, à medida que nossos dados aumentassem, ter os anos como colunas dificultaria a recuperação e o cálculo dos valores.

É por isso que precisamos de várias tabelas e relacionamentos. Ao dividir nossos dados, podemos evitar duplicações e ter mais flexibilidade na maneira de trabalhar com eles.

## Os conceitos de relacionamentos

Vamos voltar aos nossos dados e decidir como queremos dividi-los. Sabemos que queremos armazenar o nome e o país de nossas cidades, então provavelmente é melhor fazer isso em uma tabela.

| Cidade     | País       |
| -------- | ------------- |
| Tóquio    | Japão         |
| Atlanta  | Estados Unidos |
| Auckland | Nova Zelândia   |

Mas, antes de criar a próxima tabela, precisamos descobrir como fazer referência a cada cidade. Precisamos de algum tipo de identificador, ou ID, chamado (em termos técnicos de banco de dados) chave primária. Uma chave primária é um valor usado para identificar uma linha específica em uma tabela. Embora pudesse ser baseada em um valor em si (por exemplo, poderíamos usar o nome da cidade), quase sempre ela deve ser um número ou outro identificador. Não queremos que o ID mude, pois isso quebraria o relacionamento. Na maioria dos casos, você verá que a chave primária, ou ID, será um número gerado automaticamente.

> ✅ Chave primária é frequentemente abreviada como PK

### cidades

| city_id | Cidade     | País       |
| ------- | -------- | ------------- |
| 1       | Tóquio    | Japão         |
| 2       | Atlanta  | Estados Unidos |
| 3       | Auckland | Nova Zelândia   |

> ✅ Nestas tabelas, cada `city_id` é uma chave primária: deve ser exclusiva e não nula. Um índice do DataFrame do pandas, apresentado mais adiante, não é automaticamente uma chave primária; o pandas permite rótulos de índice duplicados, a menos que você os verifique ou restrinja.

Com a tabela de cidades criada, vamos armazenar os dados de precipitação. Em vez de repetir a descrição completa de cada cidade, podemos fazer referência ao seu ID. Aqui, atribuímos a cada registro de precipitação uma `rainfall_id` chave primária. Uma chave primária também pode ser composta por várias colunas: para uma medição anual por cidade, `(city_id, year)` poderia ser uma combinação exclusiva.

### precipitação

| rainfall_id | city_id | Ano | Quantidade |
| ----------- | ------- | ---- | ------ |
| 1           | 1       | 2018 | 1445   |
| 2           | 1       | 2019 | 1874   |
| 3           | 1       | 2020 | 1690   |
| 4           | 2       | 2018 | 1779   |
| 5           | 2       | 2019 | 1111   |
| 6           | 2       | 2020 | 1683   |
| 7           | 3       | 2018 | 1386   |
| 8           | 3       | 2019 | 942    |
| 9           | 3       | 2020 | 1176   |

Observe a coluna **city_id** na tabela **precipitação** . Essa coluna contém valores que fazem referência aos IDs da tabela **cidades** . Em termos técnicos de dados relacionais, isso é chamado de **chave estrangeira**; ; ela é uma chave primária de outra tabela. Você pode simplesmente pensar nela como uma referência ou um ponteiro. **city_id** 1 faz referência a Tóquio.

> [!NOTE] 
> Chave estrangeira é frequentemente abreviada como FK

## Recuperando os dados

Com nossos dados separados em duas tabelas, talvez você esteja se perguntando como recuperá-los. Se estivermos usando um banco de dados relacional, como MySQL, SQL Server ou Oracle, podemos usar uma linguagem chamada Structured Query Language, ou SQL. SQL (às vezes pronunciado como “sequel”) é uma linguagem padrão usada para recuperar e modificar dados em um banco de dados relacional.

Para recuperar dados, use o comando `SELECT`. Em essência, você **select** as colunas que deseja ver **from** a tabela que as contém. Se você quisesse exibir apenas os nomes das cidades, poderia usar o seguinte:

```sql
SELECT city
FROM cities;

-- Output:
-- Tokyo
-- Atlanta
-- Auckland
```

`SELECT` é onde você lista as colunas, e `FROM` é onde você lista as tabelas.

> [!NOTE] 
> A sintaxe SQL não diferencia maiúsculas de minúsculas, o que significa que `select` e `SELECT` significam a mesma coisa. No entanto, dependendo do tipo de banco de dados que você estiver usando, as colunas e tabelas podem diferenciar maiúsculas de minúsculas. Por isso, é recomendável sempre tratar tudo na programação como se houvesse essa distinção. Ao escrever consultas SQL, é comum colocar as palavras-chave todas em maiúsculas.

A consulta acima exibirá todas as cidades. Vamos imaginar que quiséssemos exibir apenas as cidades da Nova Zelândia. Precisamos de algum tipo de filtro. A palavra-chave SQL para isso é `WHERE`, ou “onde algo é verdadeiro”.

```sql
SELECT city
FROM cities
WHERE country = 'New Zealand';

-- Output:
-- Auckland
```

## Objetivos de aprendizagem e pré-requisitos

Usando as tabelas apresentadas acima, você selecionará colunas, filtrará linhas e combinará registros por meio de chaves. A leitura não exige uma conta nem um servidor de banco de dados. Para a atividade, use o arquivo SQLite incluído e um cliente SQLite local; as consultas de referência explicam as contagens esperadas e as linhas sem correspondência.

## Combinando dados

Até agora, recuperamos dados de uma única tabela. Agora queremos reunir os dados de **cities** e **rainfall**. Isso é feito *combinando* as tabelas. Na prática, você criará uma ligação entre elas e fará a correspondência entre os valores de uma coluna de cada tabela.

No nosso exemplo, faremos a correspondência entre a coluna **city_id** da tabela **rainfall** e a coluna **city_id** da tabela **cities**. Isso associará o valor da precipitação à respectiva cidade. O tipo de combinação que faremos é chamado de combinação *interna* , ou seja, se alguma linha não corresponder a nenhuma linha da outra tabela, ela não será exibida. No nosso caso, todas as cidades têm dados de precipitação, então tudo será exibido.

Vamos recuperar os dados de precipitação de 2019 para todas as nossas cidades.

Vamos fazer isso em etapas. A primeira etapa é combinar os dados, indicando as colunas que formarão a ligação: **city_id** como destacado anteriormente.

```sql
SELECT cities.city,
    rainfall.amount
FROM cities
    INNER JOIN rainfall ON cities.city_id = rainfall.city_id;
```

Destacamos as duas colunas que queremos e o fato de que queremos combinar as tabelas pela coluna **city_id**. Agora podemos adicionar a instrução `WHERE` para filtrar apenas o ano de 2019.

```sql
SELECT cities.city,
    rainfall.amount
FROM cities
    INNER JOIN rainfall ON cities.city_id = rainfall.city_id
WHERE rainfall.year = 2019;

-- Output

-- city     | amount
-- -------- | ------
-- Tokyo    | 1874
-- Atlanta  | 1111
-- Auckland |  942
```

## Resumo

Os bancos de dados relacionais se baseiam na divisão das informações entre várias tabelas, que depois são reunidas para exibição e análise. Isso oferece muita flexibilidade para realizar cálculos e manipular os dados de outras maneiras. Você conheceu os principais conceitos de um banco de dados relacional e como combinar duas tabelas.

## 🚀 Desafio

Há inúmeros bancos de dados relacionais disponíveis na internet. Você pode explorar os dados usando as habilidades que aprendeu acima.

## [Questionário pós-aula](https://ff-quizzes.netlify.app/en/ds/quiz/9)

## Revisão e estudo individual

Há vários recursos disponíveis no [Microsoft Learn](https://docs.microsoft.com/learn?WT.mc_id=academic-77958-bethanycheum) para você continuar explorando o SQL e os conceitos de bancos de dados relacionais

- [Descrever os conceitos de dados relacionais](https://docs.microsoft.com//learn/modules/describe-concepts-of-relational-data?WT.mc_id=academic-77958-bethanycheum)
- [Comece a consultar com Transact-SQL](https://docs.microsoft.com//learn/paths/get-started-querying-with-transact-sql?WT.mc_id=academic-77958-bethanycheum) (Transact-SQL é uma versão do SQL)
- [Conteúdo de SQL no Microsoft Learn](https://docs.microsoft.com/learn/browse/?products=azure-sql-database%2Csql-server&expanded=azure&WT.mc_id=academic-77958-bethanycheum)

## Atividade

[Exibindo dados de aeroportos](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->