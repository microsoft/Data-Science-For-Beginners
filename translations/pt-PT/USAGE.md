# Guia de utilização

Este guia apresenta exemplos e fluxos de trabalho comuns para utilizar o currículo Ciência de Dados para Principiantes.

## Índice

- [Como utilizar este currículo](#how-to-use-this-curriculum)
- [Trabalhar com as aulas](#working-with-lessons)
- [Trabalhar com os blocos de notas Jupyter](#working-with-jupyter-notebooks)
- [Utilizar a aplicação de questionários](#using-the-quiz-application)
- [Fluxos de trabalho comuns](#common-workflows)
- [Sugestões para quem aprende autonomamente](#tips-for-self-learners)
- [Sugestões para professores](#tips-for-teachers)

## Como utilizar este currículo

Este currículo foi concebido para ser flexível e pode ser utilizado de várias formas:

- **Aprendizagem ao seu ritmo**: Estude as aulas de forma autónoma, ao seu próprio ritmo
- **Ensino em sala de aula**: Utilize-o como um curso estruturado, com orientação do professor
- **Grupos de estudo**: Aprenda em colaboração com outras pessoas
- **Formato de workshop**: Sessões intensivas de aprendizagem de curta duração

## Trabalhar com as aulas

Cada aula segue uma estrutura consistente para maximizar a aprendizagem:

### Estrutura da aula

1. **Questionário pré-aula**: Teste os seus conhecimentos atuais
2. **Esquema visual** (Opcional): resumo visual dos conceitos principais
3. **Vídeo** (Opcional): conteúdo de vídeo complementar
4. **Aula escrita**: Conceitos fundamentais e explicações
5. **Bloco de notas Jupyter**: Exercícios práticos de programação
6. **Trabalho**: Pratique o que aprendeu
7. **Questionário pós-aula**: Consolide a sua compreensão

### Exemplo de fluxo de trabalho para uma aula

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

## Trabalhar com blocos de notas Jupyter

### Iniciar o Jupyter

```bash
# Activate your virtual environment
source venv/bin/activate  # On macOS/Linux
# OR
venv\Scripts\activate  # On Windows

# Start Jupyter from the repository root
jupyter lab
```

### Executar células do bloco de notas

1. **Executar uma célula**: Prima `Shift + Enter` ou clique no botão «Run»
2. **Executar todas as células**: No JupyterLab, selecione «Run» → «Run All Cells»
3. **Reiniciar o kernel**: Selecione «Kernel» → «Restart» se tiver problemas

### Exemplo: trabalhar com dados num bloco de notas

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

### Guardar o seu trabalho

- O Jupyter guarda automaticamente com regularidade
- Guardar manualmente: prima `Ctrl + S` (ou `Cmd + S` no macOS)
- O seu progresso é guardado no `.ipynb` ficheiro

## Utilizar a aplicação de questionários

### Executar a aplicação de questionários localmente

```bash
# Navigate to quiz app directory
cd quiz-app

# Start the development server
npm run serve

# Open the address printed by Vite, normally http://localhost:5173
```

### Realizar questionários

1. As ligações para os questionários pré-aula encontram-se no início de cada aula
2. As ligações para os questionários pós-aula encontram-se no final de cada aula
3. Cada questionário tem 3 perguntas
4. Os questionários destinam-se a consolidar a aprendizagem, não a avaliar exaustivamente

### Numeração dos questionários

- Os questionários estão numerados de 0 a 39 (40 questionários no total)
- Normalmente, cada aula tem um questionário pré-aula e outro pós-aula
- Os URLs dos questionários incluem o respetivo número: `https://ff-quizzes.netlify.app/en/ds/quiz/0`

## Fluxos de trabalho comuns

### Fluxo de trabalho 1: percurso para principiantes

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

### Fluxo de trabalho 2: aprendizagem por tema

Se tiver interesse num tema específico:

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

### Fluxo de trabalho 4: ciência de dados na cloud

```bash
# Learn about cloud data science (Lessons 17-19)
cd 5-Data-Science-In-Cloud

# 17: Introduction to Cloud Data Science
# 18: Low-Code ML Tools
# 19: Azure Machine Learning SDK v2
```

Este percurso utiliza aprendizagem automática clássica no Azure ML Studio e no Azure ML
SDK v2. A IA generativa é um tema separado e opcional: utilize
[IA generativa para principiantes](https://github.com/microsoft/generative-ai-for-beginners)
para uma introdução à IA generativa e ao Microsoft Foundry. Não é um
pré-requisito para concluir estas aulas.

## Sugestões para quem aprende autonomamente

### Mantenha-se organizado

```bash
# Create a learning journal
mkdir my-learning-journal

# For each lesson, create notes
echo "# Lesson 1 Notes" > my-learning-journal/lesson-01-notes.md
```

### Pratique regularmente

- Reserve tempo para estudar todos os dias ou todas as semanas
- Conclua pelo menos uma aula por semana
- Reveja periodicamente as aulas anteriores

### Participe na comunidade

- Junte-se ao [canal dedicado no Discord](https://aka.ms/foundry/discord)
- Partilhe o seu progresso e coloque perguntas

### Crie os seus próprios projetos

Depois de concluir as aulas, aplique os conceitos a projetos pessoais:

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

## Sugestões para professores

### Preparação da sala de aula

1. Consulte [for-teachers.md](for-teachers.md) para obter orientações detalhadas
2. Escolha um ambiente partilhado, como o Codespaces, e uma ferramenta de gestão de trabalhos compatível. O GitHub Classroom foi descontinuado em agosto de 2026; consulte [for-teachers.md](for-teachers.md).
3. Estabeleça um canal de comunicação (Discord, Slack ou Teams)

### Planear as aulas

**Calendário sugerido de 10 semanas:**

- **Semanas 1–2**: Introdução (Aulas 1–4)
- **Semanas 3–4**: Trabalhar com dados (Aulas 5–8)
- **Semanas 5–6**: Visualização de dados (Aulas 9–13)
- **Semanas 7–8**: Ciclo de vida da ciência de dados (Aulas 14–16)
- **Semana 9**: Ciência de dados na cloud (Aulas 17–19)
- **Semana 10**: Aplicações no mundo real e projetos finais (Aula 20)

### Executar o Docsify para acesso offline

```bash
# Serve documentation locally for classroom use
docsify serve

# Students can access at localhost:3000
# CDN assets, videos, external datasets and cloud services still need internet.
```

### Avaliação dos trabalhos

- Reveja os blocos de notas dos alunos para confirmar a conclusão dos exercícios
- Verifique a compreensão através das pontuações dos questionários
- Avalie os projetos finais com base nos princípios do ciclo de vida da ciência de dados

### Criar trabalhos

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

### Descarregar recursos

Os conjuntos de dados locais incluídos e as bibliotecas Python instaladas podem ser utilizados sem ligação à rede. O site da documentação continua a carregar recursos de CDN, e os blocos de notas remotos, vídeos, questionários alojados noutros locais e exercícios do Azure têm requisitos de rede próprios. Teste antecipadamente as atividades que planeia realizar na sala de aula sem ligação à rede, em vez de presumir que uma cópia do repositório contém todos os recursos.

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

### Executar a aplicação de questionários localmente

```bash
cd quiz-app
npm run serve
```

## Aceder a conteúdo traduzido

Estão disponíveis traduções em mais de 40 idiomas:

```bash
# Access translated lessons
cd translations/fr  # French
cd translations/es  # Spanish
cd translations/de  # German
# ... and many more
```

Cada tradução mantém a mesma estrutura da versão inglesa.

## Recursos adicionais

### Continue com os currículos da Microsoft

- [Aprendizagem automática para principiantes](https://github.com/microsoft/ML-For-Beginners): aprofunde os conhecimentos de regressão clássica, classificação, agrupamento e avaliação de modelos depois das aulas sobre preparação de dados.
- [IA para principiantes](https://github.com/microsoft/AI-For-Beginners): explore redes neuronais, visão por computador e processamento de linguagem depois de compreender o fluxo de trabalho fundamental dos dados.
- [Desenvolvimento Web para principiantes](https://github.com/microsoft/Web-Dev-For-Beginners): desenvolva competências de HTML, CSS e JavaScript antes de alargar a visualização interativa da aula 13.

Estes são passos seguintes opcionais, não pré-requisitos para todas as aulas. O percurso na cloud deste curso continua a utilizar **Azure Machine Learning** para aprendizagem automática clássica com dados tabulares, com os fluxos de trabalho atuais do Studio e o SDK v2; não muda para uma plataforma de IA diferente.

### Continue a aprender

- [Microsoft Learn](https://docs.microsoft.com/learn/) - Percursos de aprendizagem adicionais
- [Centro de estudantes](https://docs.microsoft.com/learn/student-hub) - Recursos para estudantes
- [Microsoft Foundry](https://aka.ms/foundry/forum) - Fórum opcional da comunidade de IA, separado do percurso clássico de Azure ML deste curso

### Currículos relacionados

- [IA para principiantes](https://aka.ms/ai-beginners)
- [Aprendizagem automática para principiantes](https://aka.ms/ml-beginners)
- [Desenvolvimento Web para principiantes](https://aka.ms/webdev-beginners)
- [IA generativa para principiantes](https://aka.ms/genai-beginners)

## Obter ajuda

- Consulte [TROUBLESHOOTING.md](TROUBLESHOOTING.md) para problemas comuns
- Pesquise em [GitHub Issues](https://github.com/microsoft/Data-Science-For-Beginners/issues)
- Junte-se à nossa comunidade no [Discord](https://aka.ms/ds4beginners/discord)
- Consulte [CONTRIBUTING.md](CONTRIBUTING.md) para comunicar problemas ou contribuir

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->