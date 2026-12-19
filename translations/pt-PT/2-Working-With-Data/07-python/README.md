# Trabalhar com Dados: Python e a Biblioteca Pandas

| ![ Sketchnote por [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/pt-PT/07-WorkWithPython.8bf4a5013718bef9.webp) |
| :-------------------------------------------------------------------------------------------------------: |
|               Trabalhar com Python - _Sketchnote por [@nitya](https://twitter.com/nitya)_               |

[![Vídeo Introdutório](../../../../translated_images/pt-PT/video-ds-python.245247dc811db8e4.webp)](https://youtu.be/dZjWOGbsN4Y)

Enquanto as bases de dados oferecem formas muito eficientes de armazenar dados e interroga-los usando linguagens de consulta, a forma mais flexível de processar dados é escrever o seu próprio programa para manipular dados. Em muitos casos, fazer uma consulta na base de dados seria um método mais eficaz. No entanto, em alguns casos, quando é necessário um processamento de dados mais complexo, não é fácil fazê-lo usando SQL. 
O processamento de dados pode ser programado em qualquer linguagem de programação, mas existem certas linguagens que são de nível mais elevado para trabalhar com dados. Os cientistas de dados normalmente preferem uma das seguintes linguagens:

* **[Python](https://www.python.org/)**, uma linguagem de programação de uso geral, frequentemente considerada uma das melhores opções para principiantes devido à sua simplicidade. Python dispõe de muitas bibliotecas adicionais que podem ajudar a resolver muitos problemas práticos, como extrair os seus dados de um arquivo ZIP ou converter uma imagem para tons de cinzento. Além da ciência de dados, Python também é frequentemente utilizado no desenvolvimento Web. 
* **[R](https://www.r-project.org/)** é uma linguagem e um ambiente de programação concebidos para computação estatística e gráficos. O seu repositório de pacotes CRAN disponibiliza muitas ferramentas de análise.
* **[Julia](https://julialang.org/)** é uma linguagem de uso geral concebida para computação numérica de alto desempenho. O desempenho depende da implementação e da carga de trabalho, não apenas da linguagem.

Nesta lição, vamos focar no uso de Python para processamento simples de dados. Assumiremos uma familiaridade básica com a linguagem. Se quiser uma exploração mais aprofundada do Python, pode consultar um dos seguintes recursos:

* [Aprenda Python de Forma Divertida com Turtle Graphics e Fractais](https://github.com/shwars/pycourse) - Curso rápido baseado em GitHub para introdução à Programação em Python
* [Dê os seus Primeiros Passos com Python](https://docs.microsoft.com/en-us/learn/paths/python-first-steps/?WT.mc_id=academic-77958-bethanycheum) Percurso de Aprendizagem na [Microsoft Learn](http://learn.microsoft.com/?WT.mc_id=academic-77958-bethanycheum)

Os dados podem surgir de várias formas. Nesta lição, consideraremos três formas de dados - **dados tabulares**, **texto** e **imagens**.

Vamos focar em alguns exemplos de processamento de dados, em vez de dar uma visão geral completa de todas as bibliotecas relacionadas. Isto permitirá que obtenha a ideia principal do que é possível, e dar-lhe-á compreensão de onde encontrar soluções para os seus problemas quando precisar delas.

> **Conselho mais útil**. Quando precisar de realizar uma operação qualquer sobre dados que não saiba como fazer, tente pesquisar na internet. O [Stackoverflow](https://stackoverflow.com/) geralmente contém muitos exemplos úteis de código em Python para muitas tarefas típicas. 



## [Questionário pré-aula](https://ff-quizzes.netlify.app/en/ds/quiz/12)

## Objetivos de aprendizagem e pré-requisitos

Irá alinhar Series por índice, filtrar e agrupar DataFrames, lidar com contagens indexadas temporalmente e extrair coocorrências simples de termos. Python básico e os requisitos da raiz são pré-requisitos. Execute os notebooks a partir do diretório desta lição; utilize os dados de entrada históricos locais/sintéticos antes de tentar utilizar dados externos opcionais.

## Dados Tabulares e Dataframes

Já encontrou dados tabulares quando falámos de bases de dados relacionais. Quando se tem muitos dados, contidos em várias tabelas ligadas, faz definitivamente sentido usar SQL para trabalhar com eles. Contudo, existem muitos casos em que temos uma tabela de dados e precisamos de obter alguma **compreensão** ou **insights** sobre esses dados, como a distribuição, correlação entre valores, etc. Na ciência de dados, existem muitos casos em que é necessário realizar algumas transformações dos dados originais, seguidas por visualização. Ambas essas etapas podem ser feitas facilmente usando Python.

Existem duas bibliotecas mais úteis em Python que podem ajudá-lo a lidar com dados tabulares:

* **[Pandas](https://pandas.pydata.org/)** permite manipular os chamados **Dataframes**, que são análogos a tabelas relacionais. Pode ter colunas com nomes, e realizar diferentes operações em linhas, colunas e dataframes em geral. 
* **[Numpy](https://numpy.org/)** é uma biblioteca para trabalhar com **tensores**, i.e., **arrays** multidimensionais. O array tem valores do mesmo tipo base e é mais simples que um dataframe, mas oferece mais operações matemáticas e cria menos overhead.

Existem também outras duas bibliotecas que deverá conhecer:

* **[Matplotlib](https://matplotlib.org/)** é uma biblioteca usada para visualização de dados e plotagem de gráficos
* **[SciPy](https://www.scipy.org/)** é uma biblioteca com algumas funções científicas adicionais. Já nos deparámos com esta biblioteca quando falámos de probabilidade e estatística

Aqui está um exemplo de código que normalmente usaria para importar estas bibliotecas no início do seu programa Python:

```python
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy import stats
``` 

O Pandas está centrado em alguns conceitos básicos.

### Series 

**Series** é uma sequência de valores, semelhante a uma lista ou array numpy. A principal diferença é que a série também tem um **índice**, e quando operamos sobre séries (ex., adicionando-as), o índice é tido em conta. O índice pode ser tão simples quanto um número inteiro de linha (é o índice usado por defeito quando se cria uma série a partir de uma lista ou array), ou pode ter uma estrutura complexa, como intervalo de datas.

> **Nota**: Existe algum código introdutório do Pandas no notebook acompanhante [`notebook.ipynb`](notebook.ipynb). Apenas destacamos aqui alguns exemplos e está definitivamente convidado a ver o notebook completo.

Considere um exemplo: queremos analisar as vendas do nosso quiosque de gelados. Vamos gerar uma série de números de vendas (número de artigos vendidos por dia) durante algum período de tempo:

```python
start_date = "Jan 1, 2020"
end_date = "Mar 31, 2020"
idx = pd.date_range(start_date,end_date)
print(f"Length of index is {len(idx)}")
items_sold = pd.Series(np.random.randint(25,50,size=len(idx)),index=idx)
items_sold.plot()
```

![Gráfico de Série Temporal](../../../../translated_images/pt-PT/timeseries-1.80de678ab1cf727e.webp)

Agora suponha que todas as semanas organizamos uma festa para amigos e levamos 10 pacotes adicionais de gelado para a festa. Podemos criar outra série, indexada por semana, para demonstrar isso:

```python
additional_items = pd.Series(10,index=pd.date_range(start_date,end_date,freq="W"))
```

Quando adicionamos duas séries, obtemos o número total:

```python
total_items = items_sold.add(additional_items,fill_value=0)
total_items.plot()
```

![Gráfico de Série Temporal](../../../../translated_images/pt-PT/timeseries-2.aae51d575c55181c.webp)

> **Nota** que `items_sold + additional_items` produziria `NaN` (*Não é um número*) em datas que não constam de `additional_items`. O pandas alinha as duas Series pelas respetivas etiquetas de data. Aqui `fill_value=0` é apropriado porque a ausência de uma entrada semanal significa zero pacotes extra, não um número desconhecido de vendas.

Com séries temporais, também podemos **reamostrar** a série com diferentes intervalos de tempo. Por exemplo, suponha que queremos calcular o volume médio de vendas mensalmente. Podemos usar o seguinte código:

```python
monthly = total_items.resample("1ME").mean()
ax = monthly.plot(kind='bar')
```

![Médias Mensais da Série Temporal](../../../../translated_images/pt-PT/timeseries-3.f3147cbc8c624881.webp)

### DataFrame

Um DataFrame é essencialmente uma coleção de séries com o mesmo índice. Podemos combinar várias séries num DataFrame:

```python
a = pd.Series(range(1,10))
b = pd.Series(["I","like","to","use","Python","and","Pandas","very","much"],index=range(0,9))
df = pd.DataFrame([a,b])
```

Isto criará uma tabela horizontal assim:

|     | 0   | 1    | 2   | 3   | 4      | 5   | 6      | 7    | 8    |
| --- | --- | ---- | --- | --- | ------ | --- | ------ | ---- | ---- |
| 0   | 1   | 2    | 3   | 4   | 5      | 6   | 7      | 8    | 9    |
| 1   | I   | like | to  | use | Python | and | Pandas | very | much |

Também podemos usar Series como colunas, e especificar nomes de colunas usando um dicionário:

```python
df = pd.DataFrame({ 'A' : a, 'B' : b })
```

Isto dará uma tabela assim:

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

**Nota** que também podemos obter esta disposição da tabela transpondo a tabela anterior, ex., escrevendo 

```python
df = pd.DataFrame([a,b]).T.rename(columns={ 0 : 'A', 1 : 'B' })
```

Aqui `.T` significa a operação de transpor o DataFrame, i.e. trocar linhas e colunas, e a operação `rename` permite renomear colunas para coincidir com o exemplo anterior.

Aqui estão algumas das operações mais importantes que podemos realizar em DataFrames:

**Seleção de colunas**. Podemos selecionar colunas individuais escrevendo `df['A']` - esta operação retorna uma Series. Também podemos selecionar um subconjunto de colunas para outro DataFrame escrevendo `df[['B','A']]` - isto retorna outro DataFrame.

**Filtrar** apenas certas linhas por critério. Por exemplo, para deixar apenas linhas com a coluna `A` maior que 5, podemos escrever `df[df['A']>5]`.

> **Nota**: O modo como o filtro funciona é o seguinte. A expressão `df['A']<5` retorna uma série booleana, que indica se a expressão é `True` ou `False` para cada elemento da série original `df['A']`. Quando a série booleana é usada como índice, retorna um subconjunto de linhas do DataFrame. Assim, não é possível usar uma expressão booleana arbitrária do Python, por exemplo, escrever `df[df['A']>5 and df['A']<7]` está errado. Em vez disso, deve usar a operação especial `&` sobre as séries booleanas, escrevendo `df[(df['A']>5) & (df['A']<7)]` (*os parênteses são importantes aqui*).

**Criar novas colunas calculáveis**. Podemos facilmente criar novas colunas computáveis para o nosso DataFrame usando expressões intuitivas como esta:

```python
df['DivA'] = df['A']-df['A'].mean() 
``` 

Este exemplo calcula a divergência de A em relação ao seu valor médio. O que acontece aqui é que calculamos uma série, e depois atribuímos essa série ao lado esquerdo, criando outra coluna. Assim, não podemos usar quaisquer operações que não sejam compatíveis com séries, por exemplo, o código abaixo está errado:

```python
# Código errado -> df['ADescr'] = "Low" se df['A'] < 5 senão "Hi"
df['LenB'] = len(df['B']) # <- Resultado errado
``` 

O exemplo anterior, apesar de ser sintaticamente correto, fornece um resultado incorreto porque atribui o comprimento da série `B` a todos os valores na coluna, e não o comprimento dos elementos individuais como pretendíamos.

Se precisarmos calcular expressões complexas como esta, podemos usar a função `apply`. O último exemplo pode ser escrito da seguinte maneira:

```python
df['LenB'] = df['B'].apply(lambda x : len(x))
# ou
df['LenB'] = df['B'].apply(len)
```

Após as operações acima, obteremos o seguinte DataFrame:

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

**Agrupamento** é muitas vezes usado para obter um resultado semelhante a *tabelas dinâmicas* no Excel. Suponha que queremos calcular o valor médio da coluna `A` para cada determinado número de `LenB`. Então podemos agrupar o nosso DataFrame por `LenB` e chamar `mean`:

```python
df.groupby(by='LenB')[['A','DivA']].mean()
```

Se precisarmos calcular a média e o número de elementos no grupo, podemos usar uma função `aggregate` mais complexa:

```python
df.groupby(by='LenB') \
 .aggregate({ 'DivA' : len, 'A' : lambda x: x.mean() }) \
 .rename(columns={ 'DivA' : 'Count', 'A' : 'Mean'})
```

Isto dá-nos a seguinte tabela:

| LenB | Count | Mean     |
| ---- | ----- | -------- |
| 1    | 1     | 1.000000 |
| 2    | 1     | 3.000000 |
| 3    | 2     | 5.000000 |
| 4    | 3     | 6.333333 |
| 6    | 2     | 6.000000 |

### Obter Dados

Vimos como construir Series e DataFrames a partir de objetos Python. Os dados também podem ser provenientes de um ficheiro CSV. A partir desta pasta da lição, carregue o conjunto de dados de mel incluído com:

```python
df = pd.read_csv('../../data/honey.csv')
```

Veremos mais exemplos de carregamento de dados, incluindo obtê-los de sites externos, na secção "Desafio"


### Impressão e Gráficos

Um Cientista de Dados frequentemente tem de explorar os dados, por isso é importante ser capaz de os visualizar. Quando o DataFrame é grande, muitas vezes queremos apenas garantir que estamos a fazer tudo corretamente imprimindo as primeiras linhas. Isto pode ser feito chamando `df.head()`. Se estiver a executá-lo no Jupyter Notebook, ele irá imprimir o DataFrame numa forma tabular agradável.

Também vimos o uso da função `plot` para visualizar algumas colunas. Embora `plot` seja muito útil para muitas tarefas, e suporte muitos tipos diferentes de gráficos via o parâmetro `kind=`, pode sempre usar diretamente a biblioteca `matplotlib` para traçar algo mais complexo. Cobriremos visualização de dados em detalhe em aulas separadas do curso.

Esta visão geral cobre os conceitos mais importantes do Pandas, no entanto, a biblioteca é muito rica, e não há limite para o que pode fazer com ela! Vamos agora aplicar este conhecimento para resolver um problema específico.

## 🚀 Desafio 1: Analisando a Propagação da COVID

Primeiro, explore **casos históricos notificados de COVID-19**, utilizando o instantâneo incluído do Johns Hopkins CSSE, que abrange **22 de janeiro–15 de junho de 2020**. O [repositório de origem](https://github.com/CSSEGISandData/COVID-19) deixou de publicar atualizações diárias em 10 de março de 2023. Estas são contagens notificadas, não correspondem a todas as infeções nem à vigilância atual. O notebook apresenta o intervalo de datas e lê a tabela local da população, pelo que a análise predefinida funciona sem ligação à Internet.

Como queremos demonstrar como lidar com dados, convidamo-lo a abrir [`notebook-covidspread.ipynb`](notebook-covidspread.ipynb) e lê-lo de cima a baixo. Também pode executar as células e fazer alguns desafios que deixámos para si no final.

![COVID Spread](../../../../translated_images/pt-PT/covidspread.f3d131c4f1d260ab.webp)

> Se não sabe como executar código no Jupyter Notebook, dê uma vista de olhos a [este artigo](https://soshnikov.com/education/how-to-execute-notebooks-from-github/).

## Trabalhar com Dados Não Estruturados

Embora os dados frequentemente venham em forma tabular, nalguns casos precisamos de lidar com dados menos estruturados, como por exemplo texto ou imagens. Neste caso, para aplicar as técnicas de processamento de dados que vimos acima, precisamos de **extrair** de alguma forma dados estruturados. Aqui ficam alguns exemplos:

* Extrair palavras-chave de texto e verificar com que frequência essas palavras-chave aparecem
* Utilizar redes neuronais para extrair informações sobre os objetos na imagem
* Extrair as dimensões da imagem ou os rótulos dos objetos, verificando simultaneamente as permissões e a incerteza

## 🚀 Desafio 2: Analisando Artigos sobre a COVID

Pratique o processamento de texto utilizando oito **resumos fictícios** incorporados no bloco de notas. Este pequeno conjunto de dados de teste, licenciado ao abrigo da licença do repositório, torna o exercício predefinido reproduzível sem uma transferência de grandes dimensões. Não é um corpus biomédico real e não pode fundamentar recomendações de tratamento.

O percurso opcional com dados reais utiliza o histórico [conjunto de dados CORD-19](https://github.com/allenai/cord19). A versão final foi **2 de junho de 2022**, com mais de um milhão de artigos indexados, segundo os seus responsáveis. Obtenha `metadata.csv` através das instruções oficiais de lançamento ou do Kaggle (poderá ser necessário registar-se), reveja as licenças do conjunto de dados e dos artigos individuais e defina `CORD19_METADATA` como caminho para um ficheiro CSV local. Registe o URL de origem, a data de lançamento, o tamanho em bytes e o resumo SHA-256. O arquivo completo final está indicado como **18,7 GB**; evite transferir textos completos apenas para obter metadados. Não ocorre automaticamente qualquer transferência externa.

Ambos os caminhos requerem `abstract` e `publish_time` colunas. Os resumos em falta passam a texto vazio; as datas não interpretáveis são assinaladas e omitidas das análises com datas, mas não de todas as contagens de termos. O notebook conta menções de palavras completas e produz uma **matriz de coocorrência não negativa de 11 × 7**. A menção conjunta não constitui prova de que um medicamento trate uma doença; a negação, o enviesamento de publicação e a variação dos volumes de publicação são relevantes. As contagens de janeiro não são eliminadas para tornar os gráficos mais suaves.

Abra [`notebook-papers.ipynb`](notebook-papers.ipynb) e leia-o do início ao fim. Também pode executar as células e fazer alguns desafios que deixámos para si no final.

![Covid Medical Treatment](../../../../translated_images/pt-PT/covidtreat.b2ba59f57ca45fbc.webp)

## Processamento de Dados de Imagem

Recentemente, foram desenvolvidos modelos de IA muito poderosos que nos permitem compreender imagens. Há muitas tarefas que podem ser resolvidas usando redes neurais pré-treinadas, ou serviços na nuvem. Alguns exemplos incluem:

* **Classificação de imagens** atribui uma imagem a uma categoria predefinida.
* **Deteção de objetos** localiza objetos e prevê as respetivas categorias.
* **Deteção de rostos** localiza rostos; é diferente de identificar uma pessoa e não determina a sua emoção, identidade de género ou idade.

Estes são conceitos opcionais, não um requisito para aprovisionar um serviço na cloud. Os [aulas de visão por computador de AI for Beginners](https://github.com/microsoft/AI-For-Beginners/tree/main/lessons/4-ComputerVision) oferecem um percurso conceptual complementar. Este curso mantém a ciência de dados clássica e o Azure Machine Learning para os exercícios posteriores na cloud.

**Nota de serviço (revisto em dezembro de 2026):** da Face API [documentação de atributos](https://learn.microsoft.com/en-us/azure/ai-services/face/concept-face-detection) indica que as funcionalidades de emoção e género foram descontinuadas e que as funcionalidades relacionadas com a idade são limitadas. Não siga workshops antigos que prometam inferências sem restrições. Consulte a [visão geral atual](https://learn.microsoft.com/en-us/azure/ai-services/face/overview-identity) e [política de acesso limitado](https://learn.microsoft.com/en-us/legal/cognitive-services/computer-vision/limited-access-identity) antes de ponderar um serviço biométrico. As funcionalidades de reconhecimento estão sujeitas a requisitos de elegibilidade e aprovação. Obtenha o consentimento adequado, minimize a retenção e evite inferir estados internos das pessoas com base na sua aparência.

## Conclusão

Quer tenha dados estruturados ou não estruturados, usando Python pode realizar todos os passos relacionados com o processamento e compreensão de dados. É provavelmente a forma mais flexível de processamento de dados, e é por isso que a maioria dos cientistas de dados usa Python como a sua ferramenta principal. Aprender Python em profundidade é provavelmente uma boa ideia se estiver a levar a sério a sua jornada na ciência de dados!

## [Quiz pós-aula](https://ff-quizzes.netlify.app/en/ds/quiz/13)

## Revisão & Autoestudo

**Livros**

* [Wes McKinney. Python for Data Analysis: Data Wrangling with Pandas, NumPy, and IPython](https://www.amazon.com/gp/product/1491957662)

**Recursos Online**

* Oficial [10 minutos para Pandas](https://pandas.pydata.org/pandas-docs/stable/user_guide/10min.html) tutorial
* [Documentação sobre visualização do Pandas](https://pandas.pydata.org/pandas-docs/stable/user_guide/visualization.html)
* [ML para principiantes: preparação de dados para regressão](https://github.com/microsoft/ML-For-Beginners/tree/main/2-Regression) estabelece a ligação entre estas tabelas e gráficos e a previsão clássica; é material suplementar, não um substituto desta lição.

### Configuração e resultados de referência

Utilize, na raiz, o [guia de instalação](../../INSTALLATION.md) e os requisitos; depois, execute os notebooks Python a partir deste diretório da lição. Nenhum notebook instala pacotes. O exemplo básico de agrupamento seleciona colunas numéricas `A` e `DivA` colunas explicitamente; as contagens dos grupos totalizam nove. `ME` é a frequência de reamostragem de fim de mês. Os caminhos COVID e synthetic-papers não requerem acesso à rede.

Opcionalmente, [o caderno R](R/notebook.ipynb) utiliza um kernel de R e os `dplyr`, `ggplot2`, `lubridate`, `xts`, `stringr`, e `repr` pacotes. Execute-o a partir de `R`; utiliza dados gerados e não é validado por uma execução de Python. Instale as dependências de R fora do notebook, seguindo as instruções do seu ambiente R.

Com `Rscript` e esses seis pacotes já disponíveis, execute a etapa de validação sem instalação a partir da raiz do repositório:

```shell
python 2-Working-With-Data/tests/validate_r.py
```

O executor utiliza apenas a biblioteca padrão do Python para extrair, sem alterações, cada célula de código R e, em seguida, invoca `Rscript --vanilla` com o `R` diretório deste notebook como diretório de trabalho. Verifica datas de anos bissextos, 52 adições de domingos, tratamento de valores em falta, médias mensais, médias de grupos/contagens e cinco gráficos PDF de uma página. As expressões ggplot visíveis são impressas explicitamente, reproduzindo o comportamento de apresentação do notebook. Nunca preenche exercícios, instala pacotes nem edita o notebook.

Os artefactos são armazenados num diretório exclusivo dentro de `2-Working-With-Data/tests/artifacts`; utilize `--output-dir <directory>` para escolher outra raiz para os artefactos. A ausência de R ou de pacotes resulta em **BLOCKED** com um código de saída diferente de zero, e não numa aprovação. A execução tem um limite de tempo de 180 segundos. Os testes estruturais podem ser executados sem R utilizando `python -m unittest discover -s 2-Working-With-Data/tests -p test_r_runner.py -v`, mas não **demonstram** que os exemplos de R são executados.

**Aprender Python**

* [Aprender Python de Forma Divertida com Turtle Graphics e Fractais](https://github.com/shwars/pycourse)
* [Dê os seus Primeiros Passos com Python](https://docs.microsoft.com/learn/paths/python-first-steps/?WT.mc_id=academic-77958-bethanycheum) Roteiro de Aprendizagem na [Microsoft Learn](http://learn.microsoft.com/?WT.mc_id=academic-77958-bethanycheum)

## Trabalho de Casa

[Realize um estudo de dados mais detalhado para os desafios acima](assignment.md)

## Créditos

Esta aula foi escrita com ♥️ por [Dmitry Soshnikov](http://soshnikov.com)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->