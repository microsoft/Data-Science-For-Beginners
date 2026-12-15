# Exemplos de ciência de dados para principiantes

Bem-vindo ao diretório de exemplos! Esta coleção de exemplos simples e bem comentados foi concebida para ajudar a começar a trabalhar com ciência de dados, mesmo que seja um principiante absoluto.

## 📚 O que vai encontrar aqui

Cada exemplo é autónomo e inclui:

- **Comentários claros** que explicam cada passo
- **Código simples e legível** que demonstra um conceito de cada vez
- **Contexto do mundo real** para ajudar a perceber quando e por que motivo deve utilizar estas técnicas
- **Resultado esperado** para saber o que deve procurar

## 🚀 Como começar

### Pré-requisitos

Antes de executar estes exemplos, certifique-se de que tem:

- O ambiente indicado no [Guia de instalação](../INSTALLATION.md): CPython 3.13.5 é a versão de referência reproduzível para fins didáticos, sendo também suportadas as versões Python 3.12 e as atualizações mantidas da série 3.13. Leia a nota de segurança do guia antes de escolher a versão de correção mais antiga e específica.
- Conhecimentos básicos sobre como executar scripts Python

### Instalar as bibliotecas necessárias

```bash
# From the repository root, with the virtual environment active:
python -m pip install -r requirements.txt
```

### Executar os exemplos

Os scripts localizam os conjuntos de dados incluídos relativamente aos seus próprios ficheiros, pelo que funcionam a partir da raiz do repositório, bem como a partir de `examples`. Por exemplo:

```bash
python examples/01_hello_world_data_science.py
python examples/02_loading_data.py
python examples/03_simple_analysis.py
python examples/04_basic_visualization.py --output-dir example-output
python examples/05_real_world_example.py --output-dir example-output
```

O exemplo 05 faz uma pausa depois de apresentar as perguntas. Utilize `--no-pause` para uma execução sem supervisão. Os exemplos 04 e 05 criam quatro gráficos de mel e dois gráficos de aves, respetivamente; sem `--output-dir`, as imagens são guardadas no diretório atual. Não submeta os gráficos gerados. Numa máquina sem interface gráfica, defina `MPLBACKEND=Agg` na sua shell antes de executar.

Pontos de verificação esperados: o exemplo 01 apresenta uma média de **87.60** e a pontuação mais alta de Diana é **95**; o exemplo 02 carrega **443 linhas e 13 colunas**; o exemplo 03 identifica **ND** com **33 120 000 libras** em 2012. O exemplo 05 identifica o cisne-mudo como a ave mais pesada e a águia-careca como a ave com a maior envergadura nos dados incluídos. Estes são resultados históricos do conjunto de dados, não estimativas atuais da população ou da produção.

Execute `python -m unittest discover -s scripts -p "test_examples.py"` a partir da raiz do repositório para verificar os scripts, os diretórios de trabalho, o redireccionamento da saída e os ficheiros PNG gerados.

## 📖 Visão geral dos exemplos

### 1. Olá, mundo — ao estilo da ciência de dados

**Ficheiro:** `01_hello_world_data_science.py`

O seu primeiro programa de ciência de dados! Aprenda a:

- Carregar um conjunto de dados simples
- Apresentar informações básicas sobre os seus dados
- Imprimir o seu primeiro resultado de ciência de dados

Perfeito para principiantes absolutos que queiram ver o seu primeiro programa de ciência de dados em ação.

---

### 2. Carregar e explorar dados

**Ficheiro:** `02_loading_data.py`

Aprenda os princípios básicos do trabalho com dados:

- Ler dados de ficheiros CSV
- Ver as primeiras linhas do seu conjunto de dados
- Obter estatísticas básicas sobre os seus dados
- Compreender os tipos de dados

Este é frequentemente o primeiro passo de qualquer projeto de ciência de dados!

---

### 3. Análise de dados simples

**Ficheiro:** `03_simple_analysis.py`

Faça a sua primeira análise de dados:

- Calcular estatísticas básicas (média, mediana, moda)
- Encontrar os valores máximos e mínimos
- Contar as ocorrências dos valores
- Filtrar dados com base em condições

Veja como responder a perguntas simples sobre os seus dados.

---

### 4. Noções básicas de visualização de dados

**Ficheiro:** `04_basic_visualization.py`

Crie as suas primeiras visualizações:

- Criar um gráfico de barras simples
- Criar um gráfico de linhas
- Gerar um gráfico circular
- Guardar as visualizações como imagens

Aprenda a comunicar visualmente as suas conclusões!

---

### 5. Trabalhar com dados reais

**Ficheiro:** `05_real_world_example.py`

Junte tudo num exemplo completo:

- Carregar dados reais do repositório
- Inspecionar os dados em falta e explicar as opções de limpeza adequadas
- Efetuar uma análise
- Criar visualizações úteis
- Tirar conclusões

Este exemplo mostra-lhe um fluxo de trabalho completo, do princípio ao fim.

---

## 🎯 Como utilizar estes exemplos

1. **Comece pelo princípio**: Os exemplos estão numerados por ordem de dificuldade. Comece pelo `01_hello_world_data_science.py` e avance pela sequência.

2. **Leia os comentários**: Cada ficheiro inclui comentários detalhados que explicam o que o código faz e porquê. Leia-os com atenção!

3. **Experimente**: Tente modificar o código. O que acontece se alterar um valor? Faça asneiras e corrija-as — é assim que se aprende!

4. **Execute o código**: Execute cada exemplo e observe o resultado. Compare-o com aquilo que esperava.

5. **Desenvolva a partir daí**: Depois de compreender um exemplo, tente ampliá-lo com as suas próprias ideias.

## 💡 Sugestões para principiantes

- **Não tenha pressa**: Dedique algum tempo a compreender cada exemplo antes de passar ao seguinte
- **Escreva o código por si**: Não se limite a copiar e colar. Escrever ajuda a aprender e a memorizar
- **Pesquise os conceitos que não conhece**: Se encontrar algo que não compreende, pesquise na Internet ou nas lições principais
- **Faça perguntas**: Junte-se ao [canal dedicado no Discord](https://aka.ms/foundry/discord) se precisar de ajuda
- **Pratique regularmente**: Tente programar um pouco todos os dias, em vez de fazer sessões longas uma vez por semana

## 🔗 Próximos passos

Depois de concluir estes exemplos, estará pronto para:

- Avançar pelas lições do currículo principal
- Experimentar os exercícios na pasta de cada lição
- Explorar os notebooks Jupyter para aprender com mais profundidade
- Criar os seus próprios projetos de ciência de dados

## 📚 Recursos adicionais

- [Currículo principal](../README.md) - O curso completo de 20 lições
- [Para professores](../for-teachers.md) - Como utilizar este currículo na sua sala de aula
- [Microsoft Learn](https://docs.microsoft.com/learn/) - Recursos de aprendizagem online gratuitos
- [Documentação do Python](https://docs.python.org/3/) - Referência oficial do Python

## 🤝 Contribuir

Encontrou um erro ou tem uma ideia para um novo exemplo? A sua contribuição é bem-vinda! Consulte o nosso [Guia de contribuição](../CONTRIBUTING.md).

---

**Boa aprendizagem! 🎉**

Lembre-se: todos os especialistas já foram principiantes. Avance passo a passo e não tenha medo de cometer erros — fazem parte do processo de aprendizagem!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->