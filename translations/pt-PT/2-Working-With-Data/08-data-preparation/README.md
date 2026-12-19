# Trabalhar com dados: preparação de dadosion

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/pt-PT/08-DataPreparation.e3b185c37958e964.webp)|
|:---:|
|Preparação de dados - _Esquema visual por [@nitya](https://twitter.com/nitya)_ |

## [Questionário pré-aula](https://ff-quizzes.netlify.app/en/ds/quiz/14)



Consoante a sua origem, os dados em bruto podem conter algumas inconsistências que causarão dificuldades na análise e na modelação. Por outras palavras, estes dados podem ser classificados como «sujos» e terão de ser limpos. Esta lição centra-se em técnicas de limpeza e transformação dos dados para lidar com problemas de valores em falta, incorretos ou incompletos. Os tópicos abordados nesta lição recorrem ao Python e à biblioteca Pandas e serão [demonstrados no notebook](notebook.ipynb) deste diretório.

Utilize os requisitos Python da raiz e execute a partir do diretório desta lição. O notebook gera intencionalmente um `TypeError` ao somar um array que contém `None`; leia a explicação e, em seguida, avance para a célula seguinte. Esta única célula está identificada como `raises-exception` para validação limitada. As células de prática que contêm apenas comentários e o TODO final são trabalho dos alunos, não soluções concluídas.

Atribua explicitamente valores às colunas preenchidas, por exemplo `df['age'] = df['age'].fillna(df['age'].median())`. `df['age'].fillna(..., inplace=True)`: modificar uma Series selecionada não atualiza de forma fiável a Series de origem, sobretudo com o Copy-on-Write do pandas. O preenchimento para a frente/para trás utiliza `.ffill()` e `.bfill()`; utilize-o apenas quando a ordenação das linhas tiver uma relação significativa.

Para nomes quase duplicados, `.str.strip()` remove apenas os espaços em branco das extremidades; `.str.replace(r'\s+', ' ', regex=True).str.strip()` também reduz os espaços em branco internos. Os nomes correspondentes são candidatos a revisão, **não identificadores únicos de pessoas**. O notebook assinala os candidatos e preserva os IDs distintos e os registos de compras, em vez de eliminar pessoas silenciosamente.

## Objetivos de aprendizagem e pré-requisitos

Após a lição 07, irá inspecionar valores em falta, escolher e justificar uma estratégia de limpeza e distinguir um registo duplicado de um possível nome partilhado. O ambiente Python da raiz inclui as bibliotecas necessárias; não é necessária nenhuma conta de serviço. Preserve os valores originais e explique cada transformação para que outra pessoa possa rever as suas decisões.

## A importância da limpeza dos dados

- **Facilidade de utilização e reutilização**: Quando os dados estão devidamente organizados e normalizados, é mais fácil pesquisá-los, utilizá-los e partilhá-los com outras pessoas.

- **Consistência**: A ciência de dados exige muitas vezes trabalhar com mais do que um conjunto de dados, sendo necessário combinar conjuntos provenientes de diferentes fontes. Garantir que cada conjunto de dados segue normas comuns permite que os dados continuem a ser úteis quando são todos reunidos num único conjunto.

- **Qualidade do modelo**: Uma limpeza adequada pode melhorar a qualidade do modelo; a imputação ou eliminação sem justificação também pode introduzir enviesamento. Ajuste o pré-processamento aprendido apenas aos dados de treino e avalie o seu efeito, em vez de presumir que todas as etapas de limpeza são benéficas.

## Objetivos e estratégias comuns de limpeza

- **Explorar um conjunto de dados**: A exploração de dados, abordada numa [lição posterior](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/4-Data-Science-Lifecycle/15-analyzing) pode ajudar a descobrir dados que precisam de ser limpos. Observar visualmente os valores de um conjunto de dados pode criar expectativas sobre o aspeto dos restantes dados ou dar uma ideia dos problemas que podem ser resolvidos. A exploração pode incluir consultas básicas, visualizações e amostragem.

-  **Formatação**: Consoante a origem, os dados podem apresentar inconsistências na forma como são apresentados. Isto pode causar problemas na pesquisa e na representação dos valores, que podem estar presentes no conjunto de dados, mas não ser devidamente apresentados em visualizações ou resultados de consultas. Os problemas de formatação mais comuns envolvem a resolução de questões relacionadas com espaços em branco, datas e tipos de dados. Normalmente, cabe às pessoas que utilizam os dados resolver os problemas de formatação. Por exemplo, as normas de apresentação de datas e números podem variar de país para país. 

- **Duplicações**: As linhas repetidas podem resultar de uma importação duplicada acidental, de um evento repetido legítimo ou de uma junção um-para-muitos. Defina o que representa um registo antes de remover qualquer elemento. Verifique os identificadores e os totais para distinguir registos duplicados de valores repetidos.

- **Dados em falta**: Os dados em falta podem causar imprecisões, bem como resultados fracos ou enviesados. Por vezes, é possível resolver estas situações voltando a carregar os dados, preenchendo os valores em falta através de cálculos e código, como Python, ou simplesmente removendo o valor e os dados correspondentes. Há muitas razões para a ausência de dados, e as medidas tomadas para resolver estas lacunas podem depender de como e por que razão os dados se perderam inicialmente. 

## Explorar informações de um DataFrame
>
> **Objetivo de aprendizagem:** No final desta secção, deverá sentir-se à vontade para encontrar informações gerais sobre os dados armazenados em DataFrames do pandas.

Depois de carregar os dados no pandas, é muito provável que estes estejam num DataFrame(consulte a [lição](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/2-Working-With-Data/07-python#dataframe) anterior para obter uma visão geral detalhada). No entanto, se o conjunto de dados do seu DataFrame tiver 60 000 linhas e 400 colunas, como pode começar a perceber com que dados está a trabalhar? Felizmente, o [pandas](https://pandas.pydata.org/) disponibiliza algumas ferramentas práticas para consultar rapidamente informações gerais sobre um DataFrame, além das primeiras e últimas linhas.

Para explorar esta funcionalidade, vamos importar a biblioteca scikit-learn do Python e utilizar um conjunto de dados icónico: o **conjunto de dados Iris**.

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

- **DataFrame.info**: Para começar, o método `info()` é utilizado para apresentar um resumo do conteúdo presente num `DataFrame`. Vejamos este conjunto de dados para perceber o que contém:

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

Com isto, sabemos que o conjunto de dados *Iris* tem 150 entradas em quatro colunas, sem valores nulos. Todos os dados estão armazenados como números de vírgula flutuante de 64 bits.

- **DataFrame.head()**: Em seguida, para verificar o conteúdo real do `DataFrame`, utilizamos o método `head()` . Vejamos o aspeto das primeiras linhas do nosso `iris_df` :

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

- **DataFrame.tail()**: Por outro lado, para verificar as últimas linhas do `DataFrame`, utilizamos o método `tail()` :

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

> **Conclusão:** Mesmo observando apenas os metadados sobre as informações de um DataFrame ou os primeiros e últimos valores, é possível ter uma ideia imediata da dimensão, forma e conteúdo dos dados com que está a trabalhar.

## Lidar com dados em falta
>
> **Objetivo de aprendizagem:** No final desta secção, deverá saber como substituir ou remover valores nulos de DataFrames.

Muitos conjuntos de dados contêm valores em falta. A forma como lida com eles pode afetar tanto a sua análise como as decisões nela baseadas.

Um dos marcadores que já viu é `NaN`, ou «Not a Number» (não é um número). Trata-se de um valor especial de vírgula flutuante que o pandas utiliza frequentemente para representar uma observação numérica em falta.

O marcador de valores em falta depende do dtype: as colunas de vírgula flutuante utilizam normalmente `NaN`, as colunas de data e hora utilizam `NaT`, e os tipos pandas anuláveis podem utilizar `pd.NA`. O valor Python `None` também pode ocorrer em colunas do tipo object ou ser convertido no marcador de valores em falta da coluna. Utilize `isna()`/`notna()` em vez de comparar diretamente os valores com estes marcadores, e inspecione o dtype antes de escolher uma operação.

Explore `NaN` e `None` no [notebook](notebook.ipynb)desta lição. O exemplo intencional `TypeError` demonstra um array de objetos NumPy, não o comportamento de todas as reduções do pandas.

- **Detetar valores nulos**: No `pandas`pandas, os métodos `isnull()` e `notnull()` são os principais métodos para detetar dados nulos. Ambos devolvem máscaras booleanas dos dados. Vamos utilizar `numpy` para os valores `NaN` :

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

Observe atentamente o resultado. Zero é um número válido, não um valor em falta. A cadeia vazia `''` também é tratada aqui como um valor presente. Se a sua origem de dados utilizar uma cadeia vazia para representar «desconhecido», registe essa convenção e converta-a explicitamente num marcador de valor em falta antes da análise.

Agora, vamos inverter o processo e utilizar estes métodos de uma forma mais próxima da sua utilização prática. Pode utilizar máscaras booleanas diretamente como um ``Series`` ou ``DataFrame`` índice, o que pode ser útil quando se pretende trabalhar com valores em falta (ou presentes) .

> **Conclusão**: Tanto os métodos `isnull()` como `notnull()` produzem resultados semelhantes quando os utiliza em `DataFrame`s: apresentam os resultados e os respetivos índices, o que será de grande ajuda enquanto trabalha com os seus dados.

- **Remover valores nulos**: O pandas pode remover entradas em falta de uma `Series` ou linhas e colunas de um `DataFrame`. A dimensão do conjunto de dados, por si só, não justifica a eliminação: primeiro, pondere por que razão faltam valores e se a sua remoção enviesaria os resultados. Para ver a operação, volte a `example1`:

```python
example1 = example1.dropna()
example1
```

```text
0    0
2     
dtype: object
```

Antes de voltar a atribuir o resultado, `example1.dropna()` seleciona os mesmos valores que `example1[example1.notnull()]`. Ao atribuir o resultado, substituímos a nossa variável pela Series filtrada; os rótulos de índice restantes continuam a ser 0 e 2.

Como os `DataFrame`s têm duas dimensões, permitem mais opções para remover dados.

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

(Reparou que o pandas converteu duas das colunas em valores de vírgula flutuante para acomodar os `NaN`s?)

Não é possível remover um único valor de um `DataFrame`, pelo que tem de remover linhas ou colunas completas. Consoante o que estiver a fazer, poderá querer remover umas ou outras, e por isso o pandas disponibiliza opções para ambas. Como na ciência de dados as colunas representam geralmente variáveis e as linhas representam observações, é mais provável que remova linhas de dados; por predefinição, `dropna()` remove todas as linhas que contenham valores nulos:

```python
example2.dropna()
```

```text
	0	1	2
1	2.0	5.0	8
```

Se necessário, pode remover valores NA das colunas. Utilize `axis=1` para o fazer:

```python
example2.dropna(axis='columns')
```

```text
	2
0	7
1	8
2	9
```

Tenha em atenção que isto pode eliminar muitos dados que talvez queira manter, sobretudo em conjuntos de dados mais pequenos. E se quiser remover apenas as linhas ou colunas que contenham vários valores nulos, ou até apenas aquelas em que todos os valores são nulos? Especifique essas opções em `dropna` com os parâmetros `how` e `thresh` .

Por predefinição, `how='any'`. Utilize `help(example2.dropna)` para consultar as opções disponíveis. Definir `how='all'` remove apenas as linhas ou colunas cujos valores estão todos em falta. Vamos adicionar ao nosso exemplo uma coluna totalmente em falta:

```python
example2[3] = np.nan
example2
```

|      |0  |1  |2  |3  |
|------|---|---|---|---|
|0     |1.0|NaN|7  |NaN|
|1     |2.0|5.0|8  |NaN|
|2     |NaN|6.0|9  |NaN|

O parâmetro `thresh` permite um controlo mais preciso: define o número de valores *não nulos* que uma linha ou coluna tem de conter para ser mantida:

```python
example2.dropna(axis='rows', thresh=3)
```

```text
	0	1	2	3
1	2.0	5.0	8	NaN
```

Neste caso, foram removidas a primeira e a última linha, porque contêm apenas dois valores não nulos.

- **Preencher valores nulos**: Consoante o conjunto de dados, por vezes pode fazer mais sentido preencher os valores nulos com valores válidos, em vez de os eliminar. Pode utilizar `isnull` para o fazer diretamente, mas isso pode ser trabalhoso, sobretudo se tiver muitos valores para preencher. Como esta é uma tarefa muito comum na ciência de dados, o pandas disponibiliza `fillna`, que devolve uma cópia do `Series` ou `DataFrame` com os valores em falta substituídos por um valor à sua escolha. Vamos criar outro exemplo `Series` para ver como funciona na prática.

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

Pode preencher todas as entradas nulas com um único valor, como `0`:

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

Pode **preencher para a frente** os valores nulos, utilizando o último valor válido para preencher um valor nulo:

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

Também pode **preencher para trás** para propagar o próximo valor válido para trás e preencher um valor nulo:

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

Num `DataFrame`, pode especificar um `axis` ao longo do qual preencher os valores em falta. Utilizando `example2` novamente:

```python
example2.ffill(axis=1)
```

```text
	0	1	2	3
0	1.0	1.0	7.0	7.0
1	2.0	5.0	8.0	8.0
2	NaN	6.0	9.0	9.0
```

Repare que, quando não existe um valor anterior para preencher para a frente, o valor nulo mantém-se.

Esta é uma demonstração mecânica, não uma recomendação para copiar valores entre colunas sem relação entre si. Preencher uma temperatura em falta com um valor de uma coluna de população adjacente não faria sentido. Utilize o preenchimento para a frente apenas quando a ordenação e o significado das observações o justificarem.

> **Conclusão:** Existem várias formas de lidar com valores em falta nos seus conjuntos de dados. A estratégia específica que utilizar (removê-los, substituí-los ou até a forma como os substitui) deve ser determinada pelas características desses dados. Quanto mais trabalhar com conjuntos de dados e interagir com eles, melhor saberá como lidar com valores em falta.

## Remover dados duplicados

> **Objetivo de aprendizagem:** No final desta subsecção, deverá saber identificar e remover valores duplicados de DataFrames.

Além dos dados em falta, irá encontrar frequentemente dados duplicados em conjuntos de dados do mundo real. Felizmente, `pandas` disponibiliza uma forma simples de detetar e remover entradas duplicadas.

- **Identificar duplicados: `duplicated`**: Pode identificar facilmente valores duplicados utilizando o `duplicated` método do pandas, que devolve uma máscara booleana que indica se uma entrada num `DataFrame` é uma duplicata de uma entrada anterior. Vamos criar outro exemplo `DataFrame` para ver isto em ação.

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

- **Remover duplicados: `drop_duplicates`:** devolve simplesmente uma cópia dos dados em que todos os valores `duplicated` são `False`:

```python
example4.drop_duplicates()
```

```text
	letters	numbers
0	A	1
1	B	2
3	B	3
```

Tanto `duplicated` como `drop_duplicates` consideram todas as colunas por predefinição, mas pode especificar que examinem apenas um subconjunto de colunas no seu `DataFrame`:

```python
example4.drop_duplicates(['letters'])
```

```text
letters	numbers
0	A	1
1	B	2
```

> **Conclusão:** Investigue os registos duplicados antes de os remover. Transações, medições repetidas ou nomes partilhados podem ser legítimos. Defina a chave do registo e verifique o efeito nos totais; documente as linhas removidas.


## 🚀 Desafio

Todos os materiais abordados estão disponíveis como um [Jupyter Notebook](https://github.com/microsoft/Data-Science-For-Beginners/blob/main/2-Working-With-Data/08-data-preparation/notebook.ipynb). Além disso, há exercícios no final de cada secção; experimente resolvê-los!!

## [Questionário pós-aula](https://ff-quizzes.netlify.app/en/ds/quiz/15)



## Revisão e estudo autónomo

Existem muitas formas de descobrir e abordar a preparação dos seus dados para análise e modelação, e a limpeza dos dados é uma etapa importante que exige trabalho prático. Experimente estes desafios do Kaggle para explorar técnicas não abordadas nesta lição.

- [Desafio de limpeza de dados: análise de datas](https://www.kaggle.com/rtatman/data-cleaning-challenge-parsing-dates/)

- [Desafio de limpeza de dados: escalonar e normalizar dados](https://www.kaggle.com/rtatman/data-cleaning-challenge-scale-and-normalize-data)


## Trabalho

[Avaliação de dados de um formulário](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->