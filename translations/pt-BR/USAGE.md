# Guia de uso

Este guia apresenta exemplos e fluxos de trabalho comuns para usar o currículo Ciência de Dados para Iniciantes.

## Sumário

- [Como usar este currículo](#how-to-use-this-curriculum)
- [Como trabalhar com as lições](#working-with-lessons)
- [Como trabalhar com notebooks Jupyter](#working-with-jupyter-notebooks)
- [Como usar o aplicativo de questionários](#using-the-quiz-application)
- [Fluxos de trabalho comuns](#common-workflows)
- [Dicas para quem estuda por conta própria](#tips-for-self-learners)
- [Dicas para professores](#tips-for-teachers)

## Como usar este currículo

Este currículo foi desenvolvido para ser flexível e pode ser usado de várias maneiras:

- **Aprendizagem no próprio ritmo**: Estude as lições por conta própria, no seu ritmo
- **Ensino em sala de aula**: Use como um curso estruturado, com orientação do professor
- **Grupos de estudo**: Aprenda em colaboração com colegas
- **Formato de oficina**: Sessões intensivas de aprendizagem de curta duração

## Como trabalhar com as lições

Cada lição segue uma estrutura consistente para maximizar o aprendizado:

### Estrutura da lição

1. **Questionário pré-aula**: Teste seus conhecimentos atuais
2. **Esboço visual** (Opcional): resumo visual dos principais conceitos
3. **Vídeo** (Opcional): conteúdo complementar em vídeo
4. **Lição escrita**: Conceitos e explicações fundamentais
5. **Notebook Jupyter**: Exercícios práticos de programação
6. **Atividade**: Pratique o que você aprendeu
7. **Questionário pós-aula**: Reforce sua compreensão

### Exemplo de fluxo de trabalho para uma lição

```bash
# 1. Navigate to the lesson directory
cd 1-Introduction/01-defining-data-science

# 2. Read the README.md
# Open README.md in your browser or editor

# 3. Take the pre-lesson quiz
# Click the quiz link in the README

# 4. Open the Jupyter notebook (if available)
jupyter lab

# 5. Complete the exercises in the notebook

# 6. Work on the assignment

# 7. Take the post-lesson quiz
```

## Como trabalhar com notebooks Jupyter

### Iniciar o Jupyter

```bash
# Activate your virtual environment
source venv/bin/activate  # On macOS/Linux
# OR
venv\Scripts\activate  # On Windows

# Start Jupyter from the repository root
jupyter lab
```

### Executar células do notebook

1. **Executar uma célula**: Pressione `Shift + Enter` ou clique no botão "Run"
2. **Executar todas as células**: No JupyterLab, selecione "Run" → "Run All Cells"
3. **Reiniciar o kernel**: Selecione "Kernel" → "Restart" se encontrar problemas

### Exemplo: trabalhando com dados em um notebook

```python
# Import required libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Run this example from the repository root.
df = pd.read_csv('data/birds.csv')

# Explore the data
df.head()
df.info()
df.describe()

# Create a visualization
plt.figure(figsize=(10, 6))
df['Category'].value_counts().head(10).sort_values().plot.barh()
plt.title('Ten Most Common Bird Categories in the Dataset')
plt.xlabel('Number of species')
plt.ylabel('Category')
plt.tight_layout()
plt.show()
```

### Salvar seu trabalho

- O Jupyter salva automaticamente periodicamente
- Salve manualmente: pressione `Ctrl + S` (ou `Cmd + S` no macOS)
- Seu progresso é salvo no arquivo `.ipynb` arquivo

## Como usar o aplicativo de questionários

### Executar o aplicativo de questionários localmente

```bash
# Navigate to quiz app directory
cd quiz-app

# Start the development server
npm run serve

# Open the address printed by Vite, normally http://localhost:5173
```

### Responder aos questionários

1. Os questionários pré-aula estão vinculados no início de cada lição
2. Os questionários pós-aula estão vinculados no final de cada lição
3. Cada questionário tem 3 perguntas
4. Os questionários foram elaborados para reforçar o aprendizado, não para testar todo o conteúdo de forma exaustiva

### Numeração dos questionários

- Os questionários são numerados de 0 a 39 (40 questionários no total)
- Cada lição normalmente tem um questionário pré-aula e um pós-aula
- Os URLs dos questionários incluem o número do questionário: `https://ff-quizzes.netlify.app/en/ds/quiz/0`

## Fluxos de trabalho comuns

### Fluxo de trabalho 1: jornada para iniciantes

```bash
# 1. Set up your environment (see INSTALLATION.md)

# 2. Start with Lesson 1
cd 1-Introduction/01-defining-data-science

# 3. For each lesson:
#    - Take pre-lesson quiz
#    - Read the lesson content
#    - Work through the notebook
#    - Complete the assignment
#    - Take post-lesson quiz

# 4. Progress through all 20 lessons sequentially
```

### Fluxo de trabalho 2: aprendizagem por tópicos

Se você tiver interesse em um tópico específico:

```bash
# Example: Focus on Data Visualization
cd 3-Data-Visualization

# Explore lessons 9-13:
# - Lesson 9: Visualizing Quantities
# - Lesson 10: Visualizing Distributions
# - Lesson 11: Visualizing Proportions
# - Lesson 12: Visualizing Relationships
# - Lesson 13: Meaningful Visualizations
```

### Fluxo de trabalho 3: aprendizagem baseada em projetos

```bash
# 1. Review the Data Science Lifecycle lessons (14-16)
cd 4-Data-Science-Lifecycle

# 2. Work through a real-world example (Lesson 20)
cd ../6-Data-Science-In-Wild/20-Real-World-Examples

# 3. Apply concepts to your own project
```

### Fluxo de trabalho 4: ciência de dados na nuvem

```bash
# Learn about cloud data science (Lessons 17-19)
cd 5-Data-Science-In-Cloud

# 17: Introduction to Cloud Data Science
# 18: Low-Code ML Tools
# 19: Azure Machine Learning SDK v2
```

Esta trilha usa aprendizado de máquina clássico no Azure ML Studio e o Azure ML
SDK v2. IA generativa é um tópico separado e opcional: use
[IA generativa para iniciantes](https://github.com/microsoft/generative-ai-for-beginners)
para uma introdução à IA generativa e ao Microsoft Foundry. Isso não é um
pré-requisito para concluir estas lições.

## Dicas para quem estuda por conta própria

### Mantenha-se organizado

```bash
# Create a learning journal
mkdir my-learning-journal

# For each lesson, create notes
echo "# Lesson 1 Notes" > my-learning-journal/lesson-01-notes.md
```

### Pratique regularmente

- Reserve um horário específico todos os dias ou todas as semanas
- Conclua pelo menos uma lição por semana
- Revise as lições anteriores periodicamente

### Participe da comunidade

- Entre no [canal dedicado no Discord](https://aka.ms/foundry/discord)
- Compartilhe seu progresso e tire dúvidas

### Crie seus próprios projetos

Depois de concluir as lições, aplique os conceitos em projetos pessoais:

```python
# Example: Analyze your own dataset
import pandas as pd

# Load your own data
my_data = pd.read_csv('my-project/data.csv')

# Apply techniques learned
# - Data cleaning (Lesson 8)
# - Exploratory data analysis (Lesson 7)
# - Visualization (Lessons 9-13)
# - Analysis (Lesson 15)
```

## Dicas para professores

### Preparação da sala de aula

1. Consulte [for-teachers.md](for-teachers.md) para obter orientações detalhadas
2. Escolha um ambiente compartilhado, como o Codespaces, e uma ferramenta de gerenciamento de atividades compatível. O GitHub Classroom foi descontinuado em agosto de 2026; consulte [for-teachers.md](for-teachers.md).
3. Estabeleça um canal de comunicação (Discord, Slack ou Teams)

### Planejamento das lições

**Cronograma sugerido de 10 semanas:**

- **Semanas 1–2**: Introdução (Lições 1–4)
- **Semanas 3–4**: Trabalho com dados (Lições 5–8)
- **Semanas 5–6**: Visualização de dados (Lições 9–13)
- **Semanas 7–8**: Ciclo de vida da ciência de dados (Lições 14–16)
- **Semana 9**: Ciência de dados na nuvem (Lições 17–19)
- **Semana 10**: Aplicações do mundo real e projetos finais (Lição 20)

### Executar o Docsify para acesso offline

```bash
# Serve documentation locally for classroom use
docsify serve

# Students can access at localhost:3000
# CDN assets, videos, external datasets and cloud services still need internet.
```

### Avaliação das atividades

- Revise os notebooks dos alunos para verificar se os exercícios foram concluídos
- Verifique a compreensão por meio das pontuações dos questionários
- Avalie os projetos finais usando os princípios do ciclo de vida da ciência de dados

### Criar atividades

```python
# Example custom assignment template
"""
Assignment: [Topic]

Objective: [Learning goal]

Dataset: [Provide or have students find one]

Tasks:
1. Load and explore the dataset
2. Clean and prepare the data
3. Create at least 3 visualizations
4. Perform analysis
5. Communicate findings

Deliverables:
- Jupyter notebook with code and explanations
- Written summary of findings
"""
```

## Trabalhar offline

### Baixar recursos

Os conjuntos de dados locais incluídos e as bibliotecas Python instaladas podem ser usados sem conexão com a internet. O site da documentação ainda carrega recursos de CDN, e notebooks remotos, vídeos, questionários hospedados em outros lugares e exercícios do Azure têm requisitos de rede próprios. Teste suas atividades planejadas em sala de aula offline com antecedência, em vez de presumir que um clone contém todos os recursos.

```bash
# Clone the entire repository
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# Download datasets in advance
# Most datasets are included in the repository
```

### Executar a documentação localmente

```bash
# Serve with Docsify
docsify serve

# Access at localhost:3000
```

### Executar o aplicativo de questionários localmente

```bash
cd quiz-app
npm run serve
```

## Acessar o conteúdo traduzido

Há traduções disponíveis em mais de 40 idiomas:

```bash
# Access translated lessons
cd translations/fr  # French
cd translations/es  # Spanish
cd translations/de  # German
# ... and many more
```

Cada tradução mantém a mesma estrutura da versão em inglês.

## Recursos adicionais

### Continue com os currículos da Microsoft

- [Aprendizado de Máquina para Iniciantes](https://github.com/microsoft/ML-For-Beginners): aprofunde-se em regressão clássica, classificação, agrupamento e avaliação de modelos após as lições sobre preparação de dados.
- [IA para Iniciantes](https://github.com/microsoft/AI-For-Beginners): explore redes neurais, visão computacional e processamento de linguagem depois de entender o fluxo de trabalho fundamental de dados.
- [Desenvolvimento Web para Iniciantes](https://github.com/microsoft/Web-Dev-For-Beginners): desenvolva habilidades em HTML, CSS e JavaScript antes de ampliar a visualização interativa da lição 13.

Estas são próximas etapas opcionais, não pré-requisitos para todas as lições. A trilha de nuvem deste curso continua usando **Azure Machine Learning** para ML clássico com dados tabulares, com fluxos de trabalho atuais do Studio e o SDK v2; ela não muda para outra plataforma de IA.

### Continue aprendendo

- [Microsoft Learn](https://docs.microsoft.com/learn/) - Trilhas de aprendizagem adicionais
- [Central do aluno](https://docs.microsoft.com/learn/student-hub) - Recursos para estudantes
- [Microsoft Foundry](https://aka.ms/foundry/forum) - Fórum opcional da comunidade de IA, separado da trilha clássica de Azure ML deste curso

### Currículos relacionados

- [IA para Iniciantes](https://aka.ms/ai-beginners)
- [ML para Iniciantes](https://aka.ms/ml-beginners)
- [Desenvolvimento Web para Iniciantes](https://aka.ms/webdev-beginners)
- [IA generativa para Iniciantes](https://aka.ms/genai-beginners)

## Como obter ajuda

- Consulte [TROUBLESHOOTING.md](TROUBLESHOOTING.md) para ver problemas comuns
- Pesquise em [GitHub Issues](https://github.com/microsoft/Data-Science-For-Beginners/issues)
- Participe do nosso [Discord](https://aka.ms/ds4beginners/discord)
- Consulte [CONTRIBUTING.md](CONTRIBUTING.md) para relatar problemas ou contribuir

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->