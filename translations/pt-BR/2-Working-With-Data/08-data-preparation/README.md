# Trabalhando com dados: preparação de dadosion

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/pt-BR/08-DataPreparation.e3b185c37958e964.webp)|
|:---:|
|Preparação de dados - _Esquema por [@nitya](https://twitter.com/nitya)_ |

## [Questionário pré-aula](https://ff-quizzes.netlify.app/en/ds/quiz/14)



Dependendo da origem, os dados brutos podem conter inconsistências que causarão problemas na análise e na modelagem. Em outras palavras, esses dados podem ser classificados como “sujos” e precisarão ser limpos. Esta lição aborda técnicas para limpar e transformar os dados a fim de lidar com problemas de valores ausentes, imprecisos ou incompletos. Os tópicos desta lição usarão Python e a biblioteca Pandas e serão [demonstrados no notebook](notebook.ipynb) deste diretório.

Use os requisitos de Python da raiz e execute a partir do diretório desta lição. O notebook gera intencionalmente um `TypeError` ao somar um array que contém `None`; leia a explicação e prossiga para a próxima célula. Esta única célula está marcada `raises-exception` para validação limitada. As células de prática que contêm apenas comentários e o TODO final devem ser feitos pelo estudante, não são soluções concluídas.

Atribua explicitamente as colunas preenchidas, por exemplo, `df['age'] = df['age'].fillna(df['age'].median())`. Não use `df['age'].fillna(..., inplace=True)`: alterar uma Series selecionada não atualiza de forma confiável sua origem, especialmente com o Copy-on-Write do pandas. O preenchimento para frente e/para trás usa `.ffill()` e `.bfill()`; use-o somente quando a ordenação das linhas tiver uma relação significativa.

Para valores quase duplicados, `.str.strip()` remove apenas os espaços das extremidades; `.str.replace(r'\s+', ' ', regex=True).str.strip()` também reduz os espaços internos repetidos. Nomes correspondentes são candidatos à revisão, **não IDs exclusivos de pessoas**. O notebook sinaliza os candidatos e preserva IDs distintos e registros de compra, em vez de excluir pessoas silenciosamente.

## Objetivos de aprendizagem e pré-requisitos

Após a lição 07, você examinará valores ausentes, escolherá e justificará uma estratégia de limpeza e distinguirá um registro duplicado de um possível nome compartilhado. O ambiente Python da raiz fornece as bibliotecas; não é necessária uma conta de serviço. Preserve os valores originais e explique cada transformação para que outra pessoa possa revisar suas decisões.

## A importância da limpeza de dados

- **Facilidade de uso e reutilização**: Quando os dados são organizados e normalizados adequadamente, fica mais fácil pesquisá-los, usá-los e compartilhá-los com outras pessoas.

- **Consistência**: A ciência de dados geralmente exige trabalhar com mais de um conjunto de dados, e conjuntos de dados de diferentes origens precisam ser combinados. Garantir que cada conjunto de dados tenha uma padronização comum assegura que os dados continuem úteis quando forem reunidos em um único conjunto.

- **Qualidade do modelo**: Uma limpeza adequada pode melhorar a qualidade do modelo; imputações ou exclusões injustificadas também podem introduzir viés. Ajuste o pré-processamento aprendido apenas com os dados de treinamento e avalie seu efeito, em vez de presumir que toda etapa de limpeza ajuda.

## Objetivos e estratégias comuns de limpeza

- **Explorar um conjunto de dados**: A exploração de dados, abordada em uma [lição posterior](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/4-Data-Science-Lifecycle/15-analyzing) pode ajudar você a descobrir dados que precisam ser limpos. Observar visualmente os valores de um conjunto de dados pode criar expectativas sobre a aparência do restante ou dar uma ideia dos problemas que podem ser resolvidos. A exploração pode envolver consultas básicas, visualizações e amostragem.

-  **Formatação**: Dependendo da origem, os dados podem apresentar inconsistências na forma como são apresentados. Isso pode causar problemas para pesquisar e representar os valores, que aparecem no conjunto de dados, mas não são representados corretamente em visualizações ou resultados de consultas. Problemas comuns de formatação envolvem espaços em branco, datas e tipos de dados. Em geral, cabe às pessoas que usam os dados resolver problemas de formatação. Por exemplo, os padrões de apresentação de datas e números podem variar de um país para outro. 

- **Duplicações**: Linhas repetidas podem resultar de uma importação acidental repetida, de um evento repetido legítimo ou de uma junção um-para-muitos. Defina o que cada registro representa antes de remover qualquer coisa. Verifique identificadores e totais para diferenciar registros duplicados de valores repetidos.

- **Dados ausentes**: Dados ausentes podem causar imprecisões, além de resultados fracos ou enviesados. Às vezes, é possível resolver isso recarregando os dados, preenchendo os valores ausentes com cálculos e código, como Python, ou simplesmente removendo o valor e os dados correspondentes. Há vários motivos para a ausência de dados, e as ações tomadas para resolver esses valores ausentes podem depender de como e por que eles se perderam inicialmente. 

## Explorando informações de DataFrame
>
> **Objetivo de aprendizagem:** Ao final desta subseção, você deverá saber encontrar informações gerais sobre os dados armazenados em DataFrames do pandas.

Depois de carregar seus dados no pandas, é bem provável que eles estejam em um DataFrame(consulte a [lição](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/2-Working-With-Data/07-python#dataframe) anterior para uma visão geral detalhada). No entanto, se o conjunto de dados do seu DataFrame tiver 60.000 linhas e 400 colunas, como você pode começar a entender com o que está trabalhando? Felizmente, [pandas](https://pandas.pydata.org/) oferece algumas ferramentas práticas para consultar rapidamente informações gerais sobre um DataFrame, além das primeiras e das últimas linhas.

Para explorar essa funcionalidade, importaremos a biblioteca scikit-learn do Python e usaremos um conjunto de dados icônico: o **conjunto de dados Iris**.

```python
import pandas as pd
from sklearn.datasets import load_iris

iris = load_iris()
iris_df = pd.DataFrame(data=iris['data'], columns=iris['feature_names'])
```

|                                        |comprimento da sépala (cm)|largura da sépala (cm)|comprimento da pétala (cm)|largura da pétala (cm)|
|----------------------------------------|-----------------|----------------|-----------------|----------------|
|0                                       |5.1              |3.5             |1.4              |0.2             |
|1                                       |4.9              |3.0             |1.4              |0.2             |
|2                                       |4.7              |3.2             |1.3              |0.2             |
|3                                       |4.6              |3.1             |1.5              |0.2             |
|4                                       |5.0              |3.6             |1.4              |0.2             |

- **DataFrame.info**: Para começar, o método `info()` é usado para imprimir um resumo do conteúdo presente em um `DataFrame`. Vamos conferir esse conjunto de dados para ver o que temos:

```python
iris_df.info()
```

```text
RangeIndex: 150 entries, 0 to 149
Data columns (total 4 columns):
 #   Column             Non-Null Count  Dtype  
---  ------             --------------  -----  
 0   sepal length (cm)  150 non-null    float64
 1   sepal width (cm)   150 non-null    float64
 2   petal length (cm)  150 non-null    float64
 3   petal width (cm)   150 non-null    float64
dtypes: float64(4)
memory usage: 4.8 KB
```

Com isso, sabemos que o conjunto de dados *Iris* tem 150 entradas em quatro colunas, sem valores nulos. Todos os dados são armazenados como números de ponto flutuante de 64 bits.

- **DataFrame.head()**: Em seguida, para verificar o conteúdo real do `DataFrame`, usamos o método `head()` . Vamos ver como são as primeiras linhas do nosso `iris_df` :

```python
iris_df.head()
```

```text
   sepal length (cm)  sepal width (cm)  petal length (cm)  petal width (cm)
0                5.1               3.5                1.4               0.2
1                4.9               3.0                1.4               0.2
2                4.7               3.2                1.3               0.2
3                4.6               3.1                1.5               0.2
4                5.0               3.6                1.4               0.2
```

- **DataFrame.tail()**: Por outro lado, para verificar as últimas linhas do `DataFrame`, usamos o método `tail()` :

```python
iris_df.tail()
```

```text
     sepal length (cm)  sepal width (cm)  petal length (cm)  petal width (cm)
145                6.7               3.0                5.2               2.3
146                6.3               2.5                5.0               1.9
147                6.5               3.0                5.2               2.0
148                6.2               3.4                5.4               2.3
149                5.9               3.0                5.1               1.8
```

> **Conclusão:** Mesmo observando apenas os metadados das informações de um DataFrame ou alguns de seus primeiros e últimos valores, você já pode ter uma ideia imediata do tamanho, da estrutura e do conteúdo dos dados com que está trabalhando.

## Como lidar com dados ausentes
>
> **Objetivo de aprendizagem:** Ao final desta subseção, você deverá saber como substituir ou remover valores nulos de DataFrames.

Muitos conjuntos de dados contêm valores ausentes. A forma como você lida com eles pode afetar tanto sua análise quanto as decisões tomadas com base nela.

Um marcador que você já viu é `NaN`, ou NaN (Not a Number, ou “não é um número”). É um valor especial de ponto flutuante que o pandas costuma usar para representar uma observação numérica ausente.

O marcador de valor ausente depende do dtype: colunas de ponto flutuante geralmente usam `NaN`, colunas de data e hora usam `NaT`, e tipos do pandas que aceitam nulos podem usar `pd.NA`. O Python `None` também pode aparecer em colunas do tipo object ou ser convertido no marcador de valor ausente da coluna. Use `isna()`/`notna()` em vez de comparar valores diretamente com esses marcadores e verifique o dtype antes de escolher uma operação.

Explore `NaN` e `None` no [notebook](notebook.ipynb)desta lição. O exemplo `TypeError` demonstra um array de objetos do NumPy, não o comportamento de toda redução do pandas.

- **Detectando valores nulos**: No `pandas`, os métodos `isnull()` e `notnull()` são os principais métodos para detectar dados nulos. Ambos retornam máscaras booleanas para os dados. Usaremos `numpy` para valores `NaN` :

```python
import numpy as np

example1 = pd.Series([0, np.nan, '', None])
example1.isnull()
```

```text
0    False
1     True
2    False
3     True
dtype: bool
```

Observe atentamente o resultado. Zero é um número válido, não um valor ausente. A string vazia `''` também é tratada aqui como um valor presente. Se sua fonte usa uma string vazia com o sentido de “desconhecido”, registre essa convenção e converta explicitamente a string em um marcador de valor ausente antes da análise.

Agora, vamos inverter isso e usar esses métodos de uma maneira mais próxima da prática. Você pode usar máscaras booleanas diretamente como um ``Series`` ou ``DataFrame`` índice, o que pode ser útil ao trabalhar com valores ausentes (ou presentes) isolados.

> **Conclusão**: Os métodos `isnull()` e `notnull()` produzem resultados semelhantes quando usados em `DataFrame`s: eles mostram os resultados e o índice correspondente, o que será muito útil enquanto você lida com seus dados.

- **Descartando valores nulos**: O pandas pode remover entradas ausentes de uma `Series` ou linhas e colunas de um `DataFrame`. O tamanho do conjunto de dados, por si só, não justifica a exclusão: primeiro, considere por que os valores estão ausentes e se removê-los causaria viés nos resultados. Para ver a operação, volte a `example1`:

```python
example1 = example1.dropna()
example1
```

```text
0    0
2     
dtype: object
```

Antes de atribuir o resultado de volta, `example1.dropna()` seleciona os mesmos valores que `example1[example1.notnull()]`. Atribuir o resultado substitui nossa variável pela Series filtrada; os rótulos de índice restantes continuam sendo 0 e 2.

Como `DataFrame`s têm duas dimensões, há mais opções para descartar dados.

```python
example2 = pd.DataFrame([[1,      np.nan, 7], 
                         [2,      5,      8], 
                         [np.nan, 6,      9]])
example2
```

|      | 0 | 1 | 2 |
|------|---|---|---|
|0     |1.0|NaN|7  |
|1     |2.0|5.0|8  |
|2     |NaN|6.0|9  |

(Você percebeu que o pandas converteu duas das colunas para ponto flutuante para acomodar os valores `NaN`?)

Não é possível descartar um único valor de um `DataFrame`, então é preciso descartar linhas ou colunas inteiras. Dependendo do que estiver fazendo, você pode querer fazer uma coisa ou outra, por isso o pandas oferece opções para ambas. Como na ciência de dados as colunas geralmente representam variáveis e as linhas representam observações, é mais provável que você descarte linhas de dados; a configuração padrão de `dropna()` é descartar todas as linhas que contêm algum valor nulo:

```python
example2.dropna()
```

```text
	0	1	2
1	2.0	5.0	8
```

Se necessário, você pode descartar valores NA das colunas. Use `axis=1` para isso:

```python
example2.dropna(axis='columns')
```

```text
	2
0	7
1	8
2	9
```

Observe que isso pode descartar muitos dados que você talvez quisesse manter, especialmente em conjuntos de dados menores. E se você quiser descartar apenas linhas ou colunas que contenham vários valores nulos, ou até mesmo somente aquelas cujos valores sejam todos nulos? Você especifica essas configurações em `dropna` com os parâmetros `how` e `thresh` .

Por padrão, `how='any'`. Use `help(example2.dropna)` para consultar as opções disponíveis. Definir `how='all'` descarta apenas as linhas ou colunas cujos valores estão todos ausentes. Vamos adicionar uma coluna totalmente ausente ao nosso exemplo:

```python
example2[3] = np.nan
example2
```

|      |0  |1  |2  |3  |
|------|---|---|---|---|
|0     |1.0|NaN|7  |NaN|
|1     |2.0|5.0|8  |NaN|
|2     |NaN|6.0|9  |NaN|

O parâmetro `thresh` permite um controle mais refinado: você define o número de valores *não nulos* que uma linha ou coluna precisa ter para ser mantida:

```python
example2.dropna(axis='rows', thresh=3)
```

```text
	0	1	2	3
1	2.0	5.0	8	NaN
```

Aqui, a primeira e a última linha foram descartadas, pois contêm apenas dois valores não nulos.

- **Preenchendo valores nulos**: Dependendo do seu conjunto de dados, às vezes pode fazer mais sentido preencher os valores nulos com valores válidos em vez de removê-los. Você poderia usar `isnull` para fazer isso diretamente, mas pode ser trabalhoso, principalmente se houver muitos valores a preencher. Como essa é uma tarefa muito comum na ciência de dados, o pandas oferece `fillna`, que retorna uma cópia do `Series` ou `DataFrame` com os valores ausentes substituídos por um valor à sua escolha. Vamos criar outro exemplo `Series` para ver como isso funciona na prática.

```python
example3 = pd.Series([1, np.nan, 2, None, 3], index=list('abcde'))
example3
```

```text
a    1.0
b    NaN
c    2.0
d    NaN
e    3.0
dtype: float64
```

Você pode preencher todas as entradas nulas com um único valor, como `0`:

```python
example3.fillna(0)
```

```text
a    1.0
b    0.0
c    2.0
d    0.0
e    3.0
dtype: float64
```

Você pode **preencher para frente** os valores nulos, usando o último valor válido para preencher um valor nulo:

```python
example3.ffill()
```

```text
a    1.0
b    1.0
c    2.0
d    2.0
e    3.0
dtype: float64
```

Você também pode **preencher para trás** para propagar o próximo valor válido para trás e preencher um valor nulo:

```python
example3.bfill()
```

```text
a    1.0
b    2.0
c    2.0
d    3.0
e    3.0
dtype: float64
```

Para um `DataFrame`, você pode especificar um `axis` ao longo do qual preencher os valores ausentes. Usando `example2` novamente:

```python
example2.ffill(axis=1)
```

```text
	0	1	2	3
0	1.0	1.0	7.0	7.0
1	2.0	5.0	8.0	8.0
2	NaN	6.0	9.0	9.0
```

Observe que, quando não há um valor anterior disponível para o preenchimento para frente, o valor nulo permanece.

Esta é uma demonstração mecânica, não uma recomendação para copiar valores entre colunas sem relação entre si. Preencher uma temperatura ausente com um valor de uma coluna de população adjacente não faria sentido. Use o preenchimento para frente somente quando a ordenação e o significado das observações justificarem isso.

> **Conclusão:** Há várias maneiras de lidar com valores ausentes nos seus conjuntos de dados. A estratégia específica que você usar (removê-los, substituí-los ou até mesmo como substituí-los) deve ser determinada pelas características desses dados. Quanto mais você trabalhar com conjuntos de dados e interagir com eles, melhor será sua capacidade de lidar com valores ausentes.

## Removendo dados duplicados

> **Objetivo de aprendizagem:** Ao final desta subseção, você deverá saber identificar e remover valores duplicados de DataFrames.

Além de dados ausentes, você frequentemente encontrará dados duplicados em conjuntos de dados do mundo real. Felizmente, `pandas` oferece uma maneira fácil de detectar e remover entradas duplicadas.

- **Identificando duplicatas: `duplicated`**: Você pode identificar facilmente valores duplicados usando o método `duplicated` no pandas, que retorna uma máscara booleana indicando se uma entrada em um `DataFrame` é uma duplicata de uma entrada anterior. Vamos criar outro exemplo `DataFrame` para ver isso na prática.

```python
example4 = pd.DataFrame({'letters': ['A','B'] * 2 + ['B'],
                         'numbers': [1, 2, 1, 3, 3]})
example4
```

|      |letras|números|
|------|-------|-------|
|0     |A      |1      |
|1     |B      |2      |
|2     |A      |1      |
|3     |B      |3      |
|4     |B      |3      |

```python
example4.duplicated()
```

```text
0    False
1    False
2     True
3    False
4     True
dtype: bool
```

- **Removendo duplicatas: `drop_duplicates`:** simplesmente retorna uma cópia dos dados na qual todos os valores `duplicated` são `False`:

```python
example4.drop_duplicates()
```

```text
	letters	numbers
0	A	1
1	B	2
3	B	3
```

Tanto `duplicated` quanto `drop_duplicates` têm como padrão considerar todas as colunas, mas você pode especificar que examinem apenas um subconjunto de colunas no seu `DataFrame`:

```python
example4.drop_duplicates(['letters'])
```

```text
letters	numbers
0	A	1
1	B	2
```

> **Conclusão:** Investigue os registros duplicados antes de removê-los. Transações, medições ou nomes compartilhados repetidos podem ser legítimos. Defina a chave do registro e verifique o efeito nos totais; documente todas as linhas removidas.


## 🚀 Desafio

Todos os materiais discutidos estão disponíveis como um [Notebook Jupyter](https://github.com/microsoft/Data-Science-For-Beginners/blob/main/2-Working-With-Data/08-data-preparation/notebook.ipynb). Além disso, há exercícios após cada seção; experimente resolvê-los!

## [Questionário pós-aula](https://ff-quizzes.netlify.app/en/ds/quiz/15)



## Revisão e estudo individual

Há muitas maneiras de descobrir como preparar seus dados para análise e modelagem, e a limpeza dos dados é uma etapa importante que exige prática. Experimente estes desafios do Kaggle para explorar técnicas que não foram abordadas nesta aula.

- [Desafio de limpeza de dados: análise de datas](https://www.kaggle.com/rtatman/data-cleaning-challenge-parsing-dates/)

- [Desafio de limpeza de dados: escalonamento e normalização](https://www.kaggle.com/rtatman/data-cleaning-challenge-scale-and-normalize-data)


## Tarefa

[Avaliando dados de um formulário](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->