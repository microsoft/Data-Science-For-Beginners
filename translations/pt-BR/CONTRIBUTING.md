# Como contribuir com Data Science for Beginners

Agradecemos seu interesse em contribuir com o currículo Data Science for Beginners! Contribuições da comunidade são bem-vindas.

## Índice

- [Código de Conduta](#code-of-conduct)
- [Como posso contribuir?](#how-can-i-contribute)
- [Primeiros passos](#getting-started)
- [Diretrizes de contribuição](#contribution-guidelines)
- [Processo de pull request](#pull-request-process)
- [Diretrizes de estilo](#style-guidelines)
- [Contrato de Licença do Colaborador](#contributor-license-agreement)

## Código de Conduta

Este projeto adotou o [Código de Conduta de Código Aberto da Microsoft](https://opensource.microsoft.com/codeofconduct/).
Para obter mais informações, consulte as [Perguntas frequentes sobre o Código de Conduta](https://opensource.microsoft.com/codeofconduct/faq/)
ou entre em contato com [opencode@microsoft.com](mailto:opencode@microsoft.com) se tiver outras dúvidas ou comentários.

## Como posso contribuir?

### Como relatar bugs

Para dúvidas sobre o curso ou a configuração, pergunte no
[canal dedicado do Discord](https://aka.ms/foundry/discord).
Para relatar um bug reproduzível em uma lição ou exemplo, consulte os
[problemas](https://github.com/microsoft/Data-Science-For-Beginners/issues) existentes para evitar duplicatas.
Se não tiver certeza se o problema é um bug, pergunte no Discord e compartilhe o que você tentou.
Ao criar um relatório de bug, inclua o máximo de detalhes possível:

- **Use um título claro e descritivo**
- **Descreva as etapas exatas para reproduzir o problema**
- **Forneça exemplos específicos** (trechos de código, capturas de tela)
- **Descreva o comportamento observado e o que você esperava**
- **Inclua os detalhes do seu ambiente** (sistema operacional, versão do Python, navegador)

Não inclua credenciais nem dados privados nos relatórios ou nas capturas de tela. Relate suspeitas de
vulnerabilidades de segurança em particular, conforme descrito em [SECURITY.md](SECURITY.md).

### Sugestões de melhorias

Sugestões de melhorias são bem-vindas! Ao sugerir melhorias:

- **Use um título claro e descritivo**
- **Forneça uma descrição detalhada da melhoria sugerida**
- **Explique por que essa melhoria seria útil**
- **Se aplicável, liste recursos semelhantes em outros projetos**

### Contribuição com a documentação

Melhorias na documentação são sempre bem-vindas:

- **Corrija erros de digitação e gramática**
- **Torne as explicações mais claras**
- **Adicione a documentação que estiver faltando**
- **Atualize informações desatualizadas**
- **Adicione exemplos ou casos de uso**

### Contribuição com o código

Contribuições de código são bem-vindas, incluindo:

- **Novas lições ou exercícios**
- **Correções de bugs**
- **Melhorias nos notebooks existentes**
- **Novos conjuntos de dados ou exemplos**
- **Melhorias no aplicativo de questionários**

## Primeiros passos

### Pré-requisitos

Antes de contribuir, certifique-se de ter:

1. Uma conta do GitHub
2. O Git instalado no seu sistema
3. Python 3.12 ou 3.13 e o ambiente `requirements.txt` na raiz para as lições locais de Python
4. Node.js e npm (para contribuir com o aplicativo de questionários)
5. Familiaridade com a estrutura do currículo

Consulte [INSTALLATION.md](INSTALLATION.md) para ver instruções detalhadas de configuração.

### Faça um fork e clone

1. **Faça um fork do repositório** no GitHub
2. **Clone seu fork** localmente:
   ```bash
   git clone https://github.com/YOUR-USERNAME/Data-Science-For-Beginners.git
   cd Data-Science-For-Beginners
   ```
3. **Adicione o repositório remoto upstream**:
   ```bash
   git remote add upstream https://github.com/microsoft/Data-Science-For-Beginners.git
   ```

### Crie uma branch

Crie uma nova branch para seu trabalho:

```bash
git checkout -b feature/your-feature-name
# or
git checkout -b fix/your-bug-fix
```

Convenções para nomear branches:

- `feature/` - Novos recursos ou lições
- `fix/` - Correções de bugs
- `docs/` - Alterações na documentação
- `refactor/` - Refatoração de código

## Diretrizes de contribuição

### Para o conteúdo das lições

Ao contribuir com lições ou modificar as existentes:

1. **Siga a estrutura existente**:
   - README.md com o conteúdo da lição
   - Notebook Jupyter com exercícios
   - Atividade (se aplicável)
   - Link para os questionários pré e pós-aula

2. **Inclua estes elementos**:
   - Objetivos de aprendizagem claros
   - Explicações passo a passo
   - Exemplos de código com comentários
   - Exercícios para praticar
   - Links para recursos adicionais

3. **Garanta a acessibilidade**:
   - Use linguagem clara e simples
   - Forneça texto alternativo para imagens
   - Inclua comentários no código
   - Considere diferentes estilos de aprendizagem

### Para notebooks Jupyter

1. **Limpe todas as saídas** antes de confirmar as alterações:
   ```bash
   jupyter nbconvert --clear-output --inplace notebook.ipynb
   ```

2. **Inclua células Markdown** com explicações

3. **Use formatação consistente**:
   ```python
   # Import libraries at the top
   import pandas as pd
   import numpy as np
   import matplotlib.pyplot as plt
   
   # Use meaningful variable names
   # Add comments for complex operations
   # Follow PEP 8 style guidelines
   ```

4. **Teste seu notebook** completamente antes de enviá-lo

### Para código Python

Siga as diretrizes de estilo da [PEP 8](https://www.python.org/dev/peps/pep-0008/) :

```python
# Good practices
import pandas as pd

def calculate_mean(data):
    """Calculate the mean of a dataset.
    
    Args:
        data (list): List of numerical values
        
    Returns:
        float: Mean of the dataset
    """
    return sum(data) / len(data)
```

### Para contribuições ao aplicativo de questionários

Ao modificar o aplicativo de questionários:

1. **Teste localmente**:
   ```bash
   cd quiz-app
   npm ci
   npm run serve
   ```

2. **Execute o linter**:
   ```bash
   npm run lint
   ```

3. **Faça uma compilação bem-sucedida**:
   ```bash
   npm run build
   ```

4. **Siga o guia de estilo do Vue.js** e os padrões existentes

### Para traduções

Ao adicionar ou atualizar traduções:

1. Siga a estrutura da pasta `translations/` de
2. Use o código do idioma como nome da pasta (por exemplo, `fr` para francês)
3. Mantenha a mesma estrutura de arquivos da versão em inglês
4. Atualize os links dos questionários para incluir o parâmetro de idioma: `?loc=fr`
5. Teste todos os links e a formatação

## Processo de pull request

### Antes de enviar

1. **Atualize sua branch** com as alterações mais recentes:
   ```bash
   git fetch upstream
   git rebase upstream/main
   ```

2. **Teste suas alterações**:
   - Execute todos os notebooks modificados
   - Teste o aplicativo de questionários, se tiver sido modificado
   - Verifique se todos os links funcionam
   - Verifique se há erros ortográficos e gramaticais

3. **Faça commit das suas alterações**:
   ```bash
   git add .
   git commit -m "Brief description of changes"
   ```
   
   Escreva mensagens de commit claras:
   - Use o tempo presente ("Add feature" em vez de "Added feature")
   - Use o modo imperativo ("Move cursor to..." em vez de "Moves cursor to...")
   - Limite a primeira linha a 72 caracteres
   - Faça referência a problemas e pull requests quando pertinente

4. **Envie as alterações para seu fork**:
   ```bash
   git push origin feature/your-feature-name
   ```

### Criar o pull request

1. Acesse o [repositório](https://github.com/microsoft/Data-Science-For-Beginners)
2. Clique em "Pull requests" → "New pull request"
3. Clique em "compare across forks"
4. Selecione seu fork e sua branch
5. Clique em "Create pull request"

### Formato do título do PR

Use títulos claros e descritivos seguindo este formato:

```text
[Component] Brief description
```

Exemplos:

- `[Lesson 7] Fix Python notebook import error`
- `[Quiz App] Add German translation`
- `[Docs] Update README with new prerequisites`
- `[Fix] Correct data path in visualization lesson`

### Descrição do PR

Inclua na descrição do PR:

- **O quê**: Que alterações você fez?
- **Por quê**: Por que essas alterações são necessárias?
- **Como**: Como você implementou as alterações?
- **Testes**: Como você testou as alterações?
- **Capturas de tela**: Inclua capturas de tela para alterações visuais
- **Problemas relacionados**: Link para os problemas relacionados (por exemplo, "Corrige #123")

### Processo de revisão

1. **As verificações automatizadas** serão executadas no seu PR
2. **Os mantenedores revisarão** sua contribuição
3. **Resolva os comentários** fazendo commits adicionais
4. Após a aprovação, um **mantenedor fará o merge** do seu PR

### Depois que seu PR for integrado

1. Exclua sua branch:
   ```bash
   git branch -d feature/your-feature-name
   git push origin --delete feature/your-feature-name
   ```

2. Atualize seu fork:
   ```bash
   git checkout main
   git pull upstream main
   git push origin main
   ```

## Diretrizes de estilo

### Markdown

- Use níveis de título consistentes
- Inclua linhas em branco entre as seções
- Use blocos de código com especificadores de linguagem:
  ````markdown
  ```python
  import pandas as pd
  ```
  ````
- Adicione texto alternativo às imagens: `![Alt text](image.png)`
- Mantenha um tamanho razoável para as linhas (cerca de 80 a 100 caracteres)

### Python

- Siga o guia de estilo PEP 8
- Use nomes de variáveis significativos
- Adicione docstrings às funções
- Inclua dicas de tipo quando apropriado:
  ```python
  def process_data(df: pd.DataFrame) -> pd.DataFrame:
      """Process the input dataframe."""
      return df
  ```

### JavaScript/Vue.js

- Siga os padrões existentes de componentes do Vue.js 3
- Use a configuração do ESLint fornecida
- Escreva componentes modulares e reutilizáveis
- Adicione comentários para lógicas complexas

### Organização de arquivos

- Mantenha juntos os arquivos relacionados
- Use nomes de arquivo descritivos
- Siga a estrutura de diretórios existente
- Não faça commit de arquivos desnecessários (.DS_Store, .pyc, node_modules, etc.)

## Contrato de Licença do Colaborador

Este projeto aceita contribuições e sugestões. A maioria das contribuições exige que você
concorde com um Contrato de Licença do Colaborador (CLA) declarando que você tem o direito de
e que de fato concede a nós os direitos de usar sua contribuição. Para obter detalhes, visite
https://cla.microsoft.com.

Ao enviar um pull request, um bot do CLA determinará automaticamente se você precisa
fornecer um CLA e identificará o PR adequadamente (por exemplo, com um rótulo ou comentário). Basta seguir as
instruções fornecidas pelo bot. Você só precisará fazer isso uma vez em todos os repositórios que usam nosso CLA.

## Dúvidas?

Para obter ajuda com o curso ou a configuração, pergunte no
[canal dedicado do Discord](https://aka.ms/foundry/discord).
Consulte [SUPPORT.md](SUPPORT.md) para ver guias de configuração e
instruções para relatar bugs reproduzíveis ou solicitar recursos.

## Obrigado!!

Suas contribuições tornam este currículo melhor para todos. Agradecemos por dedicar seu tempo a contribuir!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->