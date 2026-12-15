# Trabalhando com Dados: Python e a Biblioteca Pandas

| ![ Sketchnote por [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/pt-BR/07-WorkWithPython.8bf4a5013718bef9.webp) |
| :-------------------------------------------------------------------------------------------------------: |
|                 Trabalhando com Python - _Sketchnote por [@nitya](https://twitter.com/nitya)_                 |

[![Vídeo Introdutório](../../../../translated_images/pt-BR/video-ds-python.245247dc811db8e4.webp)](https://youtu.be/dZjWOGbsN4Y)

Embora bancos de dados ofereçam maneiras muito eficientes de armazenar dados e consultá-los usando linguagens de consulta, a forma mais flexível de processar dados é escrever seu próprio programa para manipulá-los. Em muitos casos, fazer uma consulta ao banco de dados seria um modo mais eficaz. No entanto, em alguns casos, quando são necessários processamentos de dados mais complexos, isso não pode ser feito facilmente usando SQL. 
O processamento de dados pode ser programado em qualquer linguagem de programação, mas existem certas linguagens que são de nível mais alto com respeito ao trabalho com dados. Cientistas de dados normalmente preferem uma das seguintes linguagens:

* **[Python](https://www.python.org/)**, uma linguagem de programação de uso geral, frequentemente considerada uma das melhores opções para iniciantes devido à sua simplicidade. Python tem muitas bibliotecas adicionais que podem ajudar você a resolver diversos problemas práticos, como extrair dados de um arquivo ZIP ou converter uma imagem para tons de cinza. Além da ciência de dados, Python também é frequentemente usado para desenvolvimento web. 
* **[R](https://www.r-project.org/)** é uma linguagem e um ambiente de programação projetados para computação estatística e gráficos. Seu repositório de pacotes CRAN oferece muitas ferramentas para análise.
* **[Julia](https://julialang.org/)** é uma linguagem de uso geral projetada para computação numérica de alto desempenho. O desempenho depende da implementação e da carga de trabalho, não apenas da linguagem.

Nesta lição, vamos focar no uso do Python para processamento simples de dados. Assumiremos familiaridade básica com a linguagem. Se quiser um tour mais profundo pelo Python, você pode consultar um dos seguintes recursos:

* [Aprenda Python de Forma Divertida com Turtle Graphics e Fractais](https://github.com/shwars/pycourse) - Curso rápido baseado no GitHub sobre Programação em Python
* [Dê seus Primeiros Passos com Python](https://docs.microsoft.com/en-us/learn/paths/python-first-steps/?WT.mc_id=academic-77958-bethanycheum) Trilha de Aprendizagem na [Microsoft Learn](http://learn.microsoft.com/?WT.mc_id=academic-77958-bethanycheum)

Dados podem vir em muitas formas. Nesta lição, consideraremos três formas de dados - **dados tabulares**, **texto** e **imagens**.

Vamos focar em alguns exemplos de processamento de dados, em vez de oferecer uma visão completa de todas as bibliotecas relacionadas. Isso permitirá que você obtenha a ideia principal do que é possível, e deixará você com a compreensão de onde encontrar soluções para seus problemas quando precisar.

> **Conselho mais útil**. Quando você precisar realizar certa operação nos dados que não sabe como fazer, tente buscar isso na internet. O [Stackoverflow](https://stackoverflow.com/) geralmente contém muitos exemplos úteis de código Python para muitas tarefas típicas. 



## [Quiz pré-aula](https://ff-quizzes.netlify.app/en/ds/quiz/12)

## Objetivos de aprendizagem e pré-requisitos

Você alinhará Series por índice, filtrará e agrupará DataFrames, lidará com contagens indexadas por tempo e extrairá coocorrências simples de termos. Conhecimentos básicos de Python e os requisitos da raiz são pré-requisitos. Execute os notebooks neste diretório da lição; use os dados de entrada sintéticos históricos locais/antes de tentar usar dados externos opcionais.

## Dados Tabulares e Dataframes

Você já conheceu dados tabulares quando falamos sobre bancos de dados relacionais. Quando você tem muitos dados, e eles estão contidos em várias tabelas vinculadas, definitivamente faz sentido usar SQL para trabalhar com eles. Contudo, há muitos casos em que temos uma tabela de dados, e precisamos obter alguma **compreensão** ou **insight** sobre esses dados, como a distribuição, correlação entre valores, etc. Na ciência de dados, há muitos casos em que precisamos realizar algumas transformações dos dados originais, seguidas de visualização. Ambos esses passos podem ser facilmente feitos usando Python.

Existem duas das bibliotecas mais úteis em Python que podem ajudar você a lidar com dados tabulares:

* **[Pandas](https://pandas.pydata.org/)** permite manipular os chamados **Dataframes**, que são análogos a tabelas relacionais. Você pode ter colunas nomeadas, e realizar diferentes operações em linhas, colunas e dataframes em geral. 
* **[Numpy](https://numpy.org/)** é uma biblioteca para trabalhar com **tensores**, ou seja, **arrays** multidimensionais. Array tem valores do mesmo tipo subjacente, e é mais simples que um dataframe, mas oferece mais operações matemáticas, e cria menos overhead.

Há também algumas outras bibliotecas que você deve conhecer:

* **[Matplotlib](https://matplotlib.org/)** é uma biblioteca usada para visualização de dados e desenho de gráficos
* **[SciPy](https://www.scipy.org/)** é uma biblioteca com algumas funções científicas adicionais. Já nos deparamos com essa biblioteca quando falamos sobre probabilidade e estatística

Aqui está um trecho de código que você normalmente usaria para importar essas bibliotecas no início do seu programa Python:

```python
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy import stats
``` 

Pandas é centrada em alguns conceitos básicos.

### Series 

**Series** é uma sequência de valores, similar a uma lista ou array numpy. A principal diferença é que series também tem um **índice**, e quando operamos com series (ex., somá-las), o índice é levado em conta. O índice pode ser tão simples quanto número inteiro da linha (é o índice usado por padrão ao criar uma series a partir de uma lista ou array), ou pode ter uma estrutura complexa, como intervalo de datas.

> **Nota**: Há um código introdutório de Pandas no notebook acompanhante [`notebook.ipynb`](notebook.ipynb). Aqui apenas delineamos alguns exemplos, e você definitivamente está convidado a conferir o notebook completo.

Considere um exemplo: queremos analisar vendas do nosso quiosque de sorvete. Vamos gerar uma series de números de vendas (número de itens vendidos a cada dia) para algum período de tempo:

```python
start_date = "Jan 1, 2020"
end_date = "Mar 31, 2020"
idx = pd.date_range(start_date,end_date)
print(f"Length of index is {len(idx)}")
items_sold = pd.Series(np.random.randint(25,50,size=len(idx)),index=idx)
items_sold.plot()
```

![Gráfico de Séries Temporais](../../../../translated_images/pt-BR/timeseries-1.80de678ab1cf727e.webp)

Agora suponha que toda semana estamos organizando uma festa para amigos, e levamos 10 pacotes adicionais de sorvete para a festa. Podemos criar outra series, indexada por semana, para demonstrar isso:

```python
additional_items = pd.Series(10,index=pd.date_range(start_date,end_date,freq="W"))
```

Quando somamos duas series, obtemos o número total:

```python
total_items = items_sold.add(additional_items,fill_value=0)
total_items.plot()
```

![Gráfico de Séries Temporais](../../../../translated_images/pt-BR/timeseries-2.aae51d575c55181c.webp)

> **Observação** que `items_sold + additional_items` produziria `NaN` (*Não é um Número*) em datas ausentes de `additional_items`. O pandas alinha as duas Series pelos respectivos rótulos de data. Aqui `fill_value=0` é apropriado porque uma entrada semanal ausente significa zero pacotes extras, não um número desconhecido de vendas.

Com séries temporais, também podemos **reesamostrar** a series com diferentes intervalos de tempo. Por exemplo, suponha que queremos calcular volume médio de vendas mensalmente. Podemos usar o código a seguir:

```python
monthly = total_items.resample("1ME").mean()
ax = monthly.plot(kind='bar')
```

![Médias Mensais de Séries Temporais](../../../../translated_images/pt-BR/timeseries-3.f3147cbc8c624881.webp)

### DataFrame

Um DataFrame é essencialmente uma coleção de series com o mesmo índice. Podemos combinar várias series juntas em um DataFrame:

```python
a = pd.Series(range(1,10))
b = pd.Series(["I","like","to","use","Python","and","Pandas","very","much"],index=range(0,9))
df = pd.DataFrame([a,b])
```

Isso criará uma tabela horizontal assim:

|     | 0   | 1    | 2   | 3   | 4      | 5   | 6      | 7    | 8    |
| --- | --- | ---- | --- | --- | ------ | --- | ------ | ---- | ---- |
| 0   | 1   | 2    | 3   | 4   | 5      | 6   | 7      | 8    | 9    |
| 1   | I   | like | to  | use | Python | and | Pandas | very | much |

Também podemos usar Series como colunas, e especificar os nomes das colunas usando dicionário:

```python
df = pd.DataFrame({ 'A' : a, 'B' : b })
```

Isso nos dará uma tabela assim:

|     | A   | B      |
| --- | --- | ------ |
| 0   | 1   | I      |
| 1   | 2   | like   |
| 2   | 3   | to     |
| 3   | 4   | use    |
| 4   | 5   | Python |
| 5   | 6   | and    |
| 6   | 7   | Pandas |
| 7   | 8   | very   |
| 8   | 9   | much   |

**Nota** que também podemos obter essa disposição da tabela transpondo a tabela anterior, ex. escrevendo 

```python
df = pd.DataFrame([a,b]).T.rename(columns={ 0 : 'A', 1 : 'B' })
```

Aqui `.T` significa a operação de transpor o DataFrame, ou seja, trocar linhas por colunas, e a operação `rename` permite renomear colunas para corresponder ao exemplo anterior.

Aqui estão algumas das operações mais importantes que podemos realizar em DataFrames:

**Seleção de colunas**. Podemos selecionar colunas individuais escrevendo `df['A']` - essa operação retorna uma Series. Também podemos selecionar um subconjunto de colunas para outro DataFrame escrevendo `df[['B','A']]` - isso retorna outro DataFrame.

**Filtro** de apenas certas linhas por critério. Por exemplo, para deixar apenas as linhas com coluna `A` maior que 5, podemos escrever `df[df['A']>5]`.

> **Nota**: A forma como o filtro funciona é a seguinte. A expressão `df['A']<5` retorna uma series booleana, que indica se a expressão é `True` ou `False` para cada elemento da series original `df['A']`. Quando uma series booleana é usada como índice, ela retorna o subconjunto de linhas do DataFrame. Portanto, não é possível usar expressões booleanas arbitrárias do Python, por exemplo, escrever `df[df['A']>5 and df['A']<7]` estaria errado. Em vez disso, você deve usar a operação especial `&` em series booleanas, escrevendo `df[(df['A']>5) & (df['A']<7)]` (*os colchetes são importantes aqui*).

**Criar novas colunas computáveis**. Podemos facilmente criar novas colunas computáveis para nosso DataFrame usando expressões intuitivas como esta:

```python
df['DivA'] = df['A']-df['A'].mean() 
``` 

Este exemplo calcula a divergência de A em relação ao seu valor médio. O que realmente acontece aqui é que estamos computando uma series, e então atribuindo essa series ao lado esquerdo, criando outra coluna. Portanto, não podemos usar nenhuma operação que não seja compatível com series, por exemplo, o código abaixo está errado:

```python
# Código errado -> df['ADescr'] = "Low" se df['A'] < 5 senão "Hi"
df['LenB'] = len(df['B']) # <- Resultado errado
``` 

O exemplo acima, embora sintaticamente correto, nos dá um resultado errado, porque atribui o comprimento da series `B` a todos os valores na coluna, e não o comprimento dos elementos individuais como pretendíamos.

Se precisarmos computar expressões complexas como essa, podemos usar a função `apply`. O último exemplo pode ser escrito da seguinte forma:

```python
df['LenB'] = df['B'].apply(lambda x : len(x))
# ou
df['LenB'] = df['B'].apply(len)
```

Após as operações acima, teremos o seguinte DataFrame:

|     | A   | B      | DivA | LenB |
| --- | --- | ------ | ---- | ---- |
| 0   | 1   | I      | -4.0 | 1    |
| 1   | 2   | like   | -3.0 | 4    |
| 2   | 3   | to     | -2.0 | 2    |
| 3   | 4   | use    | -1.0 | 3    |
| 4   | 5   | Python | 0.0  | 6    |
| 5   | 6   | and    | 1.0  | 3    |
| 6   | 7   | Pandas | 2.0  | 6    |
| 7   | 8   | very   | 3.0  | 4    |
| 8   | 9   | much   | 4.0  | 4    |

**Selecionar linhas com base em números** pode ser feito usando a construção `iloc`. Por exemplo, para selecionar as primeiras 5 linhas do DataFrame:

```python
df.iloc[:5]
```

**Agrupamento** é frequentemente usado para obter um resultado similar a *tabelas dinâmicas* no Excel. Suponha que queremos calcular o valor médio da coluna `A` para cada determinado número de `LenB`. Então podemos agrupar nosso DataFrame por `LenB`, e chamar `mean`:

```python
df.groupby(by='LenB')[['A','DivA']].mean()
```

Se precisarmos calcular a média e o número de elementos no grupo, podemos usar a função mais complexa `aggregate`:

```python
df.groupby(by='LenB') \
 .aggregate({ 'DivA' : len, 'A' : lambda x: x.mean() }) \
 .rename(columns={ 'DivA' : 'Count', 'A' : 'Mean'})
```

Isso nos dá a seguinte tabela:

| LenB | Count | Mean     |
| ---- | ----- | -------- |
| 1    | 1     | 1.000000 |
| 2    | 1     | 3.000000 |
| 3    | 2     | 5.000000 |
| 4    | 3     | 6.333333 |
| 6    | 2     | 6.000000 |

### Obtendo Dados

Vimos como construir Series e DataFrames a partir de objetos Python. Os dados também podem vir de um arquivo CSV. A partir deste diretório da lição, carregue o conjunto de dados de mel incluído com:

```python
df = pd.read_csv('../../data/honey.csv')
```

Veremos mais exemplos de carregamento de dados, incluindo a obtenção deles de sites externos, na seção "Desafio"


### Impressão e Plotagem

Um Cientista de Dados frequentemente precisa explorar os dados, portanto é importante ser capaz de visualizá-los. Quando o DataFrame é grande, muitas vezes queremos apenas garantir que estamos fazendo tudo corretamente imprimindo as primeiras linhas. Isso pode ser feito chamando `df.head()`. Se você estiver executando no Jupyter Notebook, ele exibirá o DataFrame em uma forma tabular agradável.

Também vimos o uso da função `plot` para visualizar algumas colunas. Embora `plot` seja muito útil para muitas tarefas e suporte muitos tipos diferentes de gráfico via parâmetro `kind=`, você sempre pode usar a biblioteca pura `matplotlib` para plotar algo mais complexo. Cobriremos visualização de dados em detalhe em lições separadas do curso.

Esta visão geral cobre os conceitos mais importantes do Pandas, entretanto, a biblioteca é muito rica, e não há limite para o que você pode fazer com ela! Agora vamos aplicar esse conhecimento para resolver um problema específico.

## 🚀 Desafio 1: Analisando a Propagação do COVID

Primeiro, explore **os casos históricos de COVID-19 notificados**, usando o snapshot incluído da Johns Hopkins CSSE, que abrange **22 de janeiro a 15 de junho de 2020**. O [repositório original](https://github.com/CSSEGISandData/COVID-19) parou de publicar atualizações diárias em 10 de março de 2023. Essas são contagens notificadas, não todas as infecções nem dados de vigilância atuais. O notebook exibe seu intervalo de datas e lê a tabela local de população, portanto a análise padrão funciona offline.

Como queremos demonstrar como lidar com dados, convidamos você a abrir [`notebook-covidspread.ipynb`](notebook-covidspread.ipynb) e lê-lo de cima a baixo. Você também pode executar as células e fazer alguns desafios que deixamos para você no final.

![COVID Spread](../../../../translated_images/pt-BR/covidspread.f3d131c4f1d260ab.webp)

> Se você não sabe como executar código no Jupyter Notebook, dê uma olhada [neste artigo](https://soshnikov.com/education/how-to-execute-notebooks-from-github/).

## Trabalhando com Dados Não Estruturados

Embora os dados frequentemente venham em forma tabular, em alguns casos precisamos lidar com dados menos estruturados, por exemplo, texto ou imagens. Neste caso, para aplicar as técnicas de processamento de dados que vimos acima, precisamos de alguma forma **extrair** dados estruturados. Aqui estão alguns exemplos:

* Extraindo palavras-chave de um texto e verificando com que frequência elas aparecem
* Usando redes neurais para extrair informações sobre os objetos na imagem
* Extraindo as dimensões da imagem ou os rótulos dos objetos, enquanto verifica as permissões e a incerteza

## 🚀 Desafio 2: Analisando Artigos sobre COVID

Pratique o processamento de texto usando oito **resumos fictícios** incorporados ao notebook. Esse pequeno conjunto de dados de teste, licenciado pelo repositório, torna o exercício padrão reproduzível sem um download grande. Não é um corpus biomédico real e não pode embasar recomendações de tratamento.

O caminho opcional para dados reais usa o histórico [conjunto de dados CORD-19](https://github.com/allenai/cord19). Sua versão final foi **2 de junho de 2022**, com mais de um milhão de artigos indexados, segundo seus mantenedores. Obtenha-o `metadata.csv` nas instruções oficiais de lançamento ou no Kaggle (talvez seja necessário se cadastrar), revise as licenças do conjunto de dados e de cada artigo, e defina `CORD19_METADATA` como caminho para um arquivo CSV local. Registre o URL da fonte, a data de lançamento, o tamanho em bytes e o hash SHA-256. O arquivo completo final está listado como **18,7 GB**; evite baixar textos completos apenas para obter metadados. Nenhum download externo é feito automaticamente.

Ambos os caminhos exigem `abstract` e `publish_time` colunas. Resumos ausentes são convertidos em texto vazio; datas não analisáveis são informadas e omitidas das análises por data, mas não de todas as contagens de termos. O notebook conta menções de palavras inteiras e produz uma **matriz de coocorrência não negativa de 11 × 7**. A menção conjunta não é evidência de que um medicamento trata uma condição; a negação, o viés de publicação e as mudanças no volume de publicações são importantes. As contagens de janeiro não são apagadas para deixar os gráficos mais suaves.

Abra [`notebook-papers.ipynb`](notebook-papers.ipynb) e leia-o de cima a baixo. Você também pode executar as células e fazer alguns desafios que deixamos para você no final.

![Covid Medical Treatment](../../../../translated_images/pt-BR/covidtreat.b2ba59f57ca45fbc.webp)

## Processamento de Dados de Imagem

Recentemente, modelos de IA muito poderosos foram desenvolvidos, permitindo que entendamos imagens. Existem muitas tarefas que podem ser resolvidas usando redes neurais pré-treinadas ou serviços em nuvem. Alguns exemplos incluem:

* **Classificação de imagens** atribui uma imagem a uma categoria predefinida.
* **Detecção de objetos** localiza objetos e prevê suas categorias.
* **Detecção de rostos** localiza rostos; é diferente de identificar uma pessoa e não determina sua emoção, identidade de gênero ou idade.

Esses são conceitos opcionais, não um requisito para provisionar um serviço de nuvem. As [lições de visão computacional do AI for Beginners](https://github.com/microsoft/AI-For-Beginners/tree/main/lessons/4-ComputerVision) oferecem um caminho conceitual complementar. Este curso mantém a ciência de dados clássica e o Azure Machine Learning para seus exercícios posteriores na nuvem.

**Nota de serviço (revisada em dezembro de 2026):** Sobre a Face API, a [documentação de atributos](https://learn.microsoft.com/en-us/azure/ai-services/face/concept-face-detection) afirma que os recursos de emoção e gênero foram descontinuados e que os recursos relacionados à idade são limitados. Não siga workshops antigos que prometem inferência irrestrita. Consulte a [visão geral atual](https://learn.microsoft.com/en-us/azure/ai-services/face/overview-identity) e [política de acesso limitado](https://learn.microsoft.com/en-us/legal/cognitive-services/computer-vision/limited-access-identity) antes de considerar um serviço biométrico. Os recursos de reconhecimento têm requisitos de elegibilidade e aprovação. Obtenha o consentimento adequado, minimize o período de retenção e evite inferir estados internos das pessoas com base em sua aparência.

## Conclusão

Seja você já tenha dados estruturados ou não estruturados, usando Python você pode realizar todas as etapas relacionadas ao processamento e entendimento dos dados. Provavelmente é a forma mais flexível de processar dados, e é por isso que a maioria dos cientistas de dados usa Python como sua ferramenta principal. Aprender Python em profundidade provavelmente é uma boa ideia se você está sério sobre sua jornada em ciência de dados!

## [Quiz pós-aula](https://ff-quizzes.netlify.app/en/ds/quiz/13)

## Revisão & Autoestudo

**Livros**

* [Wes McKinney. Python para Análise de Dados: Tratamento de Dados com Pandas, NumPy, e IPython](https://www.amazon.com/gp/product/1491957662)

**Recursos Online**

* Oficial [10 minutos para Pandas](https://pandas.pydata.org/pandas-docs/stable/user_guide/10min.html) tutorial
* [Documentação sobre visualização do Pandas](https://pandas.pydata.org/pandas-docs/stable/user_guide/visualization.html)
* [ML para iniciantes: preparando dados para regressão](https://github.com/microsoft/ML-For-Beginners/tree/main/2-Regression) conecta essas tabelas e gráficos à predição clássica; é um material complementar, não substitui esta lição.

### Configuração e resultados de referência

Use o principal [guia de instalação](../../INSTALLATION.md) e os requisitos e, em seguida, execute os notebooks Python neste diretório da lição. Nenhum notebook instala pacotes. O exemplo básico de agrupamento seleciona explicitamente colunas numéricas `A` e `DivA` colunas explicitamente; as contagens dos grupos somam nove. `ME` é a frequência de reamostragem no fim do mês. Os caminhos COVID e synthetic-papers não exigem acesso à rede.

Opcionalmente, o [notebook R](R/notebook.ipynb) usa um kernel R e os `dplyr`, `ggplot2`, `lubridate`, `xts`, `stringr`, e `repr` pacotes. Execute-o em `R`; ele usa dados gerados e não é validado por uma execução do Python. Instale as dependências de R fora do notebook seguindo as instruções do seu ambiente R.

Com `Rscript` e aqueles seis pacotes já disponíveis, execute a etapa de validação sem instalação a partir da raiz do repositório:

```shell
python 2-Working-With-Data/tests/validate_r.py
```

O executor usa apenas a biblioteca padrão do Python para extrair cada célula de código R sem alterações e, em seguida, invoca `Rscript --vanilla` com o deste notebook `R` diretório como diretório de trabalho. Ele verifica datas de anos bissextos, 52 adições de domingos, tratamento de valores ausentes, médias mensais, médias por grupo/contagens e cinco gráficos PDF de uma página. As expressões ggplot visíveis são impressas explicitamente, reproduzindo o comportamento de exibição do notebook. Ele nunca preenche exercícios, instala pacotes nem edita o notebook.

Os artefatos são armazenados em um diretório exclusivo dentro de `2-Working-With-Data/tests/artifacts`; use `--output-dir <directory>` para escolher outra raiz de artefatos. A ausência do R ou de pacotes é informada como **BLOQUEADO** com status diferente de zero, não como aprovação. A execução tem um tempo limite de 180 segundos. Os testes estruturais podem ser executados sem R usando `python -m unittest discover -s 2-Working-With-Data/tests -p test_r_runner.py -v`, mas eles **não** comprovam que os exemplos de R são executados.

**Aprendendo Python**

* [Aprenda Python de forma divertida com Turtle Graphics e Fractais](https://github.com/shwars/pycourse)
* [Dê seus primeiros passos com Python](https://docs.microsoft.com/learn/paths/python-first-steps/?WT.mc_id=academic-77958-bethanycheum) Trilha de Aprendizado no [Microsoft Learn](http://learn.microsoft.com/?WT.mc_id=academic-77958-bethanycheum)

## Exercício

[Realize um estudo mais detalhado dos dados para os desafios acima](assignment.md)

## Créditos

Esta lição foi criada com ♥️ por [Dmitry Soshnikov](http://soshnikov.com)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->