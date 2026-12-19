# Trabalhar com dados: bases de dados relacionaistabases

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/pt-PT/05-RelationalData.af50f5a3e50f7456.webp)|
|:---:|
| Trabalhar com dados: bases de dados relacionais - _Esquema de [@nitya](https://twitter.com/nitya)_ |

É provável que já tenha utilizado uma folha de cálculo para armazenar informações. Tinha um conjunto de linhas e colunas, em que as linhas continham as informações (ou dados), e as colunas descreviam as informações (por vezes chamadas metadados). Uma base de dados relacional assenta neste princípio fundamental de colunas e linhas em tabelas, permitindo distribuir informações por várias tabelas. Isto permite trabalhar com dados mais complexos, evitar duplicações e ter flexibilidade na forma como explora os dados. Vamos explorar os conceitos de uma base de dados relacional.

## [Questionário pré-aula](https://ff-quizzes.netlify.app/en/ds/quiz/8)

## Tudo começa com tabelas

As tabelas estão no centro de uma base de dados relacional. Tal como numa folha de cálculo, uma tabela é um conjunto de colunas e linhas. A linha contém os dados ou informações com que queremos trabalhar, como o nome de uma cidade ou a quantidade de precipitação. As colunas descrevem os dados que armazenam.

Vamos começar a nossa exploração criando uma tabela para armazenar informações sobre cidades. Podemos começar pelo nome e pelo país. Poderíamos armazenar esses dados numa tabela como a seguinte:

| Cidade     | País       |
| -------- | ------------- |
| Tóquio    | Japão         |
| Atlanta  | Estados Unidos |
| Auckland | Nova Zelândia   |

Repare que os nomes das colunas **Cidade** e **País** descrevem os dados armazenados, e cada linha contém informações sobre uma cidade.

## As limitações de uma abordagem com uma única tabela

É provável que a tabela acima lhe seja relativamente familiar. Vamos começar a adicionar alguns dados à nossa base de dados em crescimento: a precipitação anual (em milímetros). Vamos centrar-nos nos anos de 2018, 2019 e 2020. Se os adicionássemos para Tóquio, poderia ficar mais ou menos assim:

| Cidade  | País | Ano | Quantidade |
| ----- | ------- | ---- | ------ |
| Tóquio | Japão   | 2020 | 1690   |
| Tóquio | Japão   | 2019 | 1874   |
| Tóquio | Japão   | 2018 | 1445   |

O que observa na nossa tabela? Talvez repare que estamos a repetir o nome e o país da cidade vezes sem conta. Isso pode ocupar bastante espaço de armazenamento, e é em grande parte desnecessário manter várias cópias. Afinal, Tóquio só tem um nome que nos interessa.

Muito bem, vamos experimentar outra coisa. Vamos adicionar novas colunas para cada ano:

| Cidade     | País       | 2018 | 2019 | 2020 |
| -------- | ------------- | ---- | ---- | ---- |
| Tóquio    | Japão         | 1445 | 1874 | 1690 |
| Atlanta  | Estados Unidos | 1779 | 1111 | 1683 |
| Auckland | Nova Zelândia   | 1386 | 942  | 1176 |

Embora isto evite a duplicação de linhas, cria alguns outros desafios. Teríamos de modificar a estrutura da tabela sempre que surgisse um novo ano. Além disso, à medida que os dados aumentam, ter os anos como colunas dificulta a obtenção e o cálculo dos valores.

É por isso que precisamos de várias tabelas e relações. Ao dividir os dados, podemos evitar duplicações e ter mais flexibilidade na forma como trabalhamos com eles.

## Os conceitos das relações

Voltemos aos nossos dados e decidamos como queremos dividi-los. Sabemos que queremos armazenar o nome e o país das nossas cidades, por isso, provavelmente será melhor fazê-lo numa tabela.

| Cidade     | País       |
| -------- | ------------- |
| Tóquio    | Japão         |
| Atlanta  | Estados Unidos |
| Auckland | Nova Zelândia   |

Mas, antes de criarmos a tabela seguinte, precisamos de descobrir como referenciar cada cidade. Precisamos de algum tipo de identificador, ID ou (em termos técnicos de bases de dados) chave primária. Uma chave primária é um valor utilizado para identificar uma linha específica numa tabela. Embora possa basear-se num valor propriamente dito (por exemplo, poderíamos utilizar o nome da cidade), quase sempre deve ser um número ou outro identificador. Não queremos que o ID alguma vez mude, pois isso quebraria a relação. Na maioria dos casos, a chave primária ou ID será um número gerado automaticamente.

> ✅ A chave primária é frequentemente abreviada como PK

### cidades

| city_id | Cidade     | País       |
| ------- | -------- | ------------- |
| 1       | Tóquio    | Japão         |
| 2       | Atlanta  | Estados Unidos |
| 3       | Auckland | Nova Zelândia   |

> ✅ Nestas tabelas, cada `city_id` é uma chave primária: tem de ser único e não nulo. Um índice de pandas DataFrame, apresentado mais adiante, não é automaticamente uma chave primária; o pandas permite rótulos de índice duplicados, a menos que os verifique ou restrinja.

Com a tabela de cidades criada, vamos armazenar a precipitação. Em vez de repetir a descrição completa de cada cidade, podemos referenciar o respetivo ID. Aqui, atribuímos a cada registo de precipitação uma `rainfall_id` chave primária. Uma chave primária também pode ser constituída por várias colunas: para uma medição anual por cidade, `(city_id, year)` poderia ser uma combinação única.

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

Repare na coluna **city_id** na tabela **precipitação** . Esta coluna contém valores que referenciam os IDs da tabela **cidades** . Em termos técnicos de dados relacionais, isto chama-se uma **chave estrangeira**; é uma chave primária de outra tabela. Pode simplesmente entendê-la como uma referência ou um apontador. **city_id** 1 referencia Tóquio.

> [!NOTE] 
> A chave estrangeira é frequentemente abreviada como FK

## Obter os dados

Com os nossos dados separados em duas tabelas, poderá estar a perguntar-se como os podemos obter. Se estivermos a utilizar uma base de dados relacional, como MySQL, SQL Server ou Oracle, podemos utilizar uma linguagem chamada Structured Query Language, ou SQL. SQL (por vezes pronunciado como «sequel») é uma linguagem padrão utilizada para obter e modificar dados numa base de dados relacional.

Para obter dados, utiliza o comando `SELECT`. No essencial, **select** as colunas que quer ver **from** a tabela onde estão contidas. Se quisesse apresentar apenas os nomes das cidades, poderia utilizar o seguinte:

```sql
SELECT city
FROM cities;

-- Output:
-- Tokyo
-- Atlanta
-- Auckland
```

`SELECT` é onde indica as colunas, e `FROM` é onde indica as tabelas.

> [!NOTE] 
> A sintaxe SQL não distingue maiúsculas de minúsculas, o que significa que `select` e `SELECT` significam o mesmo. No entanto, dependendo do tipo de base de dados que estiver a utilizar, as colunas e as tabelas podem distinguir maiúsculas de minúsculas. Por isso, é uma boa prática tratar sempre tudo na programação como se distinguisse maiúsculas de minúsculas. Ao escrever consultas SQL, é habitual colocar as palavras-chave todas em maiúsculas.

A consulta acima apresenta todas as cidades. Imaginemos que só queríamos apresentar cidades na Nova Zelândia. Precisamos de algum tipo de filtro. A palavra-chave SQL para isso é `WHERE`, ou «onde algo é verdadeiro».

```sql
SELECT city
FROM cities
WHERE country = 'New Zealand';

-- Output:
-- Auckland
```

## Objetivos de aprendizagem e pré-requisitos

Utilizando as tabelas apresentadas acima, irá selecionar colunas, filtrar linhas e juntar registos através de chaves. A leitura não requer uma conta nem um servidor de bases de dados. Para o trabalho, utilize o ficheiro SQLite incluído e um cliente SQLite local; as consultas de referência explicam as contagens esperadas e as linhas sem correspondência.

## Juntar dados

Até agora, obtivemos dados de uma única tabela. Agora queremos reunir os dados de **cidades** e **precipitação**. Isto é feito *juntando* as tabelas. Na prática, criará uma ligação entre as duas tabelas e fará corresponder os valores de uma coluna de cada tabela.

No nosso exemplo, vamos fazer corresponder a coluna **city_id** na tabela **precipitação** à coluna **city_id** na tabela **cidades**. Isto fará corresponder o valor da precipitação à respetiva cidade. O tipo de junção que vamos efetuar chama-se *interna* , o que significa que as linhas sem correspondência na outra tabela não serão apresentadas. No nosso caso, todas as cidades têm precipitação registada, pelo que serão apresentadas todas.

Vamos obter a precipitação de 2019 para todas as nossas cidades.

Vamos fazê-lo por etapas. O primeiro passo é juntar os dados, indicando as colunas que estabelecem a ligação: **city_id** como assinalado anteriormente.

```sql
SELECT cities.city,
    rainfall.amount
FROM cities
    INNER JOIN rainfall ON cities.city_id = rainfall.city_id;
```

Assinalámos as duas colunas que queremos e o facto de pretendermos juntar as tabelas pela **city_id**. Agora podemos adicionar a instrução `WHERE` para filtrar apenas o ano de 2019.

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

As bases de dados relacionais centram-se na divisão das informações por várias tabelas, que depois são reunidas para apresentação e análise. Isto proporciona um elevado grau de flexibilidade para efetuar cálculos e manipular os dados de outras formas. Conheceu os conceitos fundamentais de uma base de dados relacional e aprendeu a efetuar uma junção entre duas tabelas.

## 🚀 Desafio

Existem inúmeras bases de dados relacionais disponíveis na Internet. Pode explorar os dados utilizando as competências que aprendeu acima.

## [Questionário pós-aula](https://ff-quizzes.netlify.app/en/ds/quiz/9)

## Revisão e estudo autónomo

Existem vários recursos disponíveis no [Microsoft Learn](https://docs.microsoft.com/learn?WT.mc_id=academic-77958-bethanycheum) para continuar a explorar SQL e os conceitos de bases de dados relacionais

- [Descrever conceitos de dados relacionais](https://docs.microsoft.com//learn/modules/describe-concepts-of-relational-data?WT.mc_id=academic-77958-bethanycheum)
- [Começar a consultar com Transact-SQL](https://docs.microsoft.com//learn/paths/get-started-querying-with-transact-sql?WT.mc_id=academic-77958-bethanycheum) (Transact-SQL é uma versão de SQL)
- [Conteúdos de SQL no Microsoft Learn](https://docs.microsoft.com/learn/browse/?products=azure-sql-database%2Csql-server&expanded=azure&WT.mc_id=academic-77958-bethanycheum)

## Trabalho

[Apresentar dados de aeroportos](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->