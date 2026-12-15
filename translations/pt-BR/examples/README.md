# Exemplos de ciência de dados para iniciantes

Boas-vindas ao diretório de exemplos! Esta coleção de exemplos simples e bem comentados foi criada para ajudar você a começar com ciência de dados, mesmo que seja um completo iniciante.

## 📚 O que você vai encontrar aqui

Cada exemplo é independente e inclui:

- **Comentários claros** que explicam cada etapa
- **Código simples e legível** que demonstra um conceito por vez
- **Contexto do mundo real** para ajudar você a entender quando e por que usar essas técnicas
- **Resultado esperado** para você saber o que procurar

## 🚀 Como começar

### Pré-requisitos

Antes de executar estes exemplos, confira se você tem:

- O ambiente do [Guia de instalação](../INSTALLATION.md): CPython 3.13.5 é a versão de referência reproduzível para o ensino, mas Python 3.12 e as atualizações mantidas da versão 3.13 também são compatíveis. Leia o aviso de segurança do guia antes de escolher uma versão de atualização exata mais antiga.
- Noções básicas de como executar scripts Python

### Instalação das bibliotecas necessárias

```bash
# From the repository root, with the virtual environment active:
python -m pip install -r requirements.txt
```

### Executar os exemplos

Os scripts localizam os conjuntos de dados incluídos em relação aos próprios arquivos, então funcionam tanto a partir da raiz do repositório quanto de `examples`. Por exemplo:

```bash
python examples/01_hello_world_data_science.py
python examples/02_loading_data.py
python examples/03_simple_analysis.py
python examples/04_basic_visualization.py --output-dir example-output
python examples/05_real_world_example.py --output-dir example-output
```

O exemplo 05 faz uma pausa depois de apresentar suas perguntas. Use `--no-pause` para executar sem supervisão. Os exemplos 04 e 05 geram, respectivamente, quatro gráficos de mel e dois gráficos de aves; sem `--output-dir`, as imagens são salvas no diretório atual. Não faça commit dos gráficos gerados. Em uma máquina sem interface gráfica, defina `MPLBACKEND=Agg` no shell antes de executar.

Resultados esperados: o exemplo 01 exibe uma média de **87.60** e a maior pontuação de Diana, **95**; ; o exemplo 02 carrega **443 linhas e 13 colunas**; ; o exemplo 03 identifica **ND** com **33.120.000 libras** em 2012. O exemplo 05 identifica o cisne-branco como a ave mais pesada e a águia-careca como a ave com a maior envergadura nos dados incluídos. Esses são resultados de um conjunto de dados histórico, não estimativas atuais de população ou produção.

Execute `python -m unittest discover -s scripts -p "test_examples.py"` a partir da raiz do repositório para verificar os scripts, os diretórios de trabalho, a saída redirecionada e os arquivos PNG gerados.

## 📖 Visão geral dos exemplos

### 1. Olá, Mundo — estilo ciência de dados

**Arquivo:** `01_hello_world_data_science.py`

Seu primeiro programa de ciência de dados! Aprenda a:

- Carregar um conjunto de dados simples
- Exibir informações básicas sobre seus dados
- Exibir seu primeiro resultado de ciência de dados

Perfeito para iniciantes absolutos que querem ver seu primeiro programa de ciência de dados em ação.

---

### 2. Carregamento e exploração de dados

**Arquivo:** `02_loading_data.py`

Aprenda os fundamentos do trabalho com dados:

- Ler dados de arquivos CSV
- Visualizar as primeiras linhas do conjunto de dados
- Obter estatísticas básicas sobre seus dados
- Entender os tipos de dados

Este costuma ser o primeiro passo em qualquer projeto de ciência de dados!

---

### 3. Análise simples de dados

**Arquivo:** `03_simple_analysis.py`

Faça sua primeira análise de dados:

- Calcular estatísticas básicas (média, mediana, moda)
- Encontrar valores máximos e mínimos
- Contar ocorrências de valores
- Filtrar dados com base em condições

Veja como responder a perguntas simples sobre seus dados.

---

### 4. Noções básicas de visualização de dados

**Arquivo:** `04_basic_visualization.py`

Crie suas primeiras visualizações:

- Criar um gráfico de barras simples
- Criar um gráfico de linhas
- Gerar um gráfico de pizza
- Salvar suas visualizações como imagens

Aprenda a comunicar suas descobertas visualmente!

---

### 5. Trabalhando com dados reais

**Arquivo:** `05_real_world_example.py`

Junte tudo em um exemplo completo:

- Carregar dados reais do repositório
- Inspecionar dados ausentes e explicar escolhas adequadas de limpeza
- Realizar uma análise
- Criar visualizações significativas
- Tirar conclusões

Este exemplo mostra um fluxo de trabalho completo, do início ao fim.

---

## 🎯 Como usar estes exemplos

1. **Comece pelo início**: Os exemplos estão numerados em ordem crescente de dificuldade. Comece com `01_hello_world_data_science.py` e avance na sequência.

2. **Leia os comentários**: Cada arquivo contém comentários detalhados que explicam o que o código faz e por quê. Leia-os com atenção!

3. **Experimente**: Tente modificar o código. O que acontece se você alterar um valor? Faça algo parar de funcionar e conserte — é assim que se aprende!

4. **Execute o código**: Execute cada exemplo e observe o resultado. Compare-o com o que você esperava.

5. **Amplie o exemplo**: Depois de entender um exemplo, tente expandi-lo com suas próprias ideias.

## 💡 Dicas para iniciantes

- **Não tenha pressa**: Dedique um tempo para entender cada exemplo antes de passar para o próximo
- **Digite o código você mesmo**: Não se limite a copiar e colar. Digitar ajuda você a aprender e memorizar
- **Pesquise os conceitos que não conhece**: Se encontrar algo que não entende, pesquise na internet ou nas lições principais
- **Faça perguntas**: Entre no [canal dedicado no Discord](https://aka.ms/foundry/discord) se precisar de ajuda
- **Pratique regularmente**: Tente programar um pouco todos os dias, em vez de fazer sessões longas uma vez por semana

## 🔗 Próximos passos

Depois de concluir estes exemplos, você estará pronto para:

- Estudar as lições do currículo principal
- Fazer as atividades de cada pasta de lições
- Explorar os notebooks do Jupyter para aprender mais a fundo
- Criar seus próprios projetos de ciência de dados

## 📚 Recursos adicionais

- [Currículo principal](../README.md) - O curso completo de 20 lições
- [Para professores](../for-teachers.md) - Como usar este currículo em sala de aula
- [Microsoft Learn](https://docs.microsoft.com/learn/) - Recursos gratuitos de aprendizagem on-line
- [Documentação do Python](https://docs.python.org/3/) - Referência oficial do Python

## 🤝 Como contribuir

Encontrou um erro ou teve uma ideia para um novo exemplo? Contribuições são bem-vindas! Consulte nosso [Guia de contribuição](../CONTRIBUTING.md).

---

**Bons estudos! 🎉**

Lembre-se: todo especialista já foi iniciante um dia. Avance um passo de cada vez e não tenha medo de errar — os erros fazem parte do processo de aprendizagem!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->