# Contribuir para a Ciência de Dados para Principiantes

Obrigado pelo seu interesse em contribuir para o currículo Ciência de Dados para Principiantes! Acolhemos com agrado as contribuições da comunidade.

## Índice

- [Código de Conduta](#code-of-conduct)
- [Como posso contribuir?](#how-can-i-contribute)
- [Introdução](#getting-started)
- [Diretrizes para contribuições](#contribution-guidelines)
- [Processo de pedido de pull request](#pull-request-process)
- [Diretrizes de estilo](#style-guidelines)
- [Acordo de Licença de Contribuidor](#contributor-license-agreement)

## Código de Conduta

Este projeto adotou o [Código de Conduta para Código Aberto da Microsoft](https://opensource.microsoft.com/codeofconduct/).
Para mais informações, consulte as [Perguntas frequentes sobre o Código de Conduta](https://opensource.microsoft.com/codeofconduct/faq/)
ou contacte [opencode@microsoft.com](mailto:opencode@microsoft.com) se tiver outras perguntas ou comentários.

## Como posso contribuir?

### Comunicar erros

Para perguntas sobre o curso ou a configuração, coloque-as no
[canal dedicado do Discord](https://aka.ms/foundry/discord).
Para comunicar um erro reproduzível numa lição ou exemplo, consulte os
[problemas](https://github.com/microsoft/Data-Science-For-Beginners/issues) existentes para evitar duplicados.
Se não tiver a certeza de que se trata de um erro, pergunte no Discord e partilhe o que já tentou.
Ao criar um relatório de erro, inclua o máximo de detalhes possível:

- **Use um título claro e descritivo**
- **Descreva os passos exatos para reproduzir o problema**
- **Forneça exemplos específicos** (excertos de código, capturas de ecrã)
- **Descreva o comportamento observado e o que esperava que acontecesse**
- **Inclua os detalhes do seu ambiente** (sistema operativo, versão do Python, navegador)

Não inclua credenciais nem dados privados nos relatórios ou nas capturas de ecrã. Comunique vulnerabilidades de segurança suspeitas
em privado, conforme descrito em [SECURITY.md](SECURITY.md).

### Sugerir melhorias

As sugestões de melhoria são bem-vindas! Ao sugerir melhorias:

- **Use um título claro e descritivo**
- **Descreva detalhadamente a melhoria sugerida**
- **Explique por que motivo essa melhoria seria útil**
- **Se aplicável, indique funcionalidades semelhantes noutros projetos**

### Contribuir para a documentação

As melhorias à documentação são sempre bem-vindas:

- **Corrija erros ortográficos e gramaticais**
- **Torne as explicações mais claras**
- **Acrescente a documentação em falta**
- **Atualize as informações desatualizadas**
- **Acrescente exemplos ou casos de utilização**

### Contribuir com código

Acolhemos com agrado contribuições de código, incluindo:

- **Novas lições ou exercícios**
- **Correções de erros**
- **Melhorias aos notebooks existentes**
- **Novos conjuntos de dados ou exemplos**
- **Melhorias à aplicação de questionários**

## Introdução

### Pré-requisitos

Antes de contribuir, certifique-se de que tem:

1. Uma conta GitHub
2. O Git instalado no seu sistema
3. Python 3.12 ou 3.13 e o ambiente raiz `requirements.txt` para as lições locais de Python
4. Node.js e npm (para contribuições para a aplicação de questionários)
5. Familiaridade com a estrutura do currículo

Consulte [INSTALLATION.md](INSTALLATION.md) para obter instruções detalhadas de configuração.

### Criar um fork e clonar

1. **Crie um fork do repositório** no GitHub
2. **Clone o seu fork** localmente:
   ```bash
   git clone https://github.com/YOUR-USERNAME/Data-Science-For-Beginners.git
   cd Data-Science-For-Beginners
   ```
3. **Adicione o repositório remoto upstream**:
   ```bash
   git remote add upstream https://github.com/microsoft/Data-Science-For-Beginners.git
   ```

### Criar um ramo

Crie um ramo novo para o seu trabalho:

```bash
git checkout -b feature/your-feature-name
# or
git checkout -b fix/your-bug-fix
```

Convenções para os nomes dos ramos:

- `feature/` - Funcionalidades ou lições novas
- `fix/` - Correções de erros
- `docs/` - Alterações à documentação
- `refactor/` - Refatorização de código

## Diretrizes para contribuições

### Conteúdo das lições

Ao contribuir com lições ou modificar as existentes:

1. **Siga a estrutura existente**:
   - README.md com o conteúdo da lição
   - Notebook Jupyter com exercícios
   - Trabalho (se aplicável)
   - Ligação aos questionários inicial e final

2. **Inclua os seguintes elementos**:
   - Objetivos de aprendizagem claros
   - Explicações passo a passo
   - Exemplos de código com comentários
   - Exercícios práticos
   - Ligações a recursos adicionais

3. **Garanta a acessibilidade**:
   - Utilize uma linguagem clara e simples
   - Forneça texto alternativo para as imagens
   - Inclua comentários no código
   - Tenha em conta diferentes estilos de aprendizagem

### Notebooks Jupyter

1. **Limpe todas as saídas** antes de confirmar as alterações:
   ```bash
   jupyter nbconvert --clear-output --inplace notebook.ipynb
   ```

2. **Inclua células Markdown** com explicações

3. **Utilize uma formatação consistente**:
   ```python
   # Import libraries at the top
   import pandas as pd
   import numpy as np
   import matplotlib.pyplot as plt
   
   # Use meaningful variable names
   # Add comments for complex operations
   # Follow PEP 8 style guidelines
   ```

4. **Teste o seu notebook** na íntegra antes de o submeter

### Código Python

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

### Contribuições para a aplicação de questionários

Ao modificar a aplicação de questionários:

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

3. **Certifique-se de que a compilação é concluída com êxito**:
   ```bash
   npm run build
   ```

4. **Siga o guia de estilo do Vue.js** e os padrões existentes

### Traduções

Ao adicionar ou atualizar traduções:

1. Siga a estrutura da pasta `translations/` folder
2. Utilize o código do idioma como nome da pasta (por exemplo, `fr` para francês)
3. Mantenha a mesma estrutura de ficheiros da versão inglesa
4. Atualize as ligações dos questionários para incluir o parâmetro de idioma: `?loc=fr`
5. Teste todas as ligações e a formatação

## Processo de pedido de pull request

### Antes de submeter

1. **Atualize o seu ramo** com as alterações mais recentes:
   ```bash
   git fetch upstream
   git rebase upstream/main
   ```

2. **Teste as suas alterações**:
   - Execute todos os notebooks modificados
   - Teste a aplicação de questionários, se tiver sido modificada
   - Verifique se todas as ligações funcionam
   - Verifique se existem erros ortográficos ou gramaticais

3. **Confirme as suas alterações**:
   ```bash
   git add .
   git commit -m "Brief description of changes"
   ```
   
   Escreva mensagens de confirmação claras:
   - Utilize o presente («Add feature» e não «Added feature»)
   - Utilize o modo imperativo («Move cursor to...» e não «Moves cursor to...»)
   - Limite a primeira linha a 72 caracteres
   - Faça referência a problemas e pedidos de pull request, se for pertinente

4. **Envie as alterações para o seu fork**:
   ```bash
   git push origin feature/your-feature-name
   ```

### Criar o pedido de pull request

1. Aceda ao [repositório](https://github.com/microsoft/Data-Science-For-Beginners)
2. Clique em «Pull requests» → «New pull request»
3. Clique em «compare across forks»
4. Selecione o seu fork e o ramo
5. Clique em «Create pull request»

### Formato do título do pedido de pull request

Utilize títulos claros e descritivos, seguindo este formato:

```text
[Component] Brief description
```

Exemplos:

- `[Lesson 7] Fix Python notebook import error`
- `[Quiz App] Add German translation`
- `[Docs] Update README with new prerequisites`
- `[Fix] Correct data path in visualization lesson`

### Descrição do pedido de pull request

Inclua na descrição do seu pedido de pull request:

- **O quê**: Que alterações fez?
- **Porquê**: Porque são necessárias estas alterações?
- **Como**: Como implementou as alterações?
- **Testes**: Como testou as alterações?
- **Capturas de ecrã**: Inclua capturas de ecrã para alterações visuais
- **Problemas relacionados**: Ligação aos problemas relacionados (por exemplo, «Corrige #123")

### Processo de revisão

1. **As verificações automatizadas** serão executadas no seu pedido de pull request
2. **Os responsáveis pela manutenção irão rever** a sua contribuição
3. **Resolva os comentários** fazendo confirmações adicionais
4. Após a aprovação, um **responsável pela manutenção irá integrar** o seu pedido de pull request

### Após a integração do seu pedido de pull request

1. Elimine o seu ramo:
   ```bash
   git branch -d feature/your-feature-name
   git push origin --delete feature/your-feature-name
   ```

2. Atualize o seu fork:
   ```bash
   git checkout main
   git pull upstream main
   git push origin main
   ```

## Diretrizes de estilo

### Markdown

- Utilize níveis de títulos consistentes
- Deixe linhas em branco entre secções
- Utilize blocos de código com identificadores de linguagem:
  ````markdown
  ```python
  import pandas as pd
  ```
  ````
- Adicione texto alternativo às imagens: `![Alt text](image.png)`
- Mantenha as linhas com um comprimento razoável (cerca de 80 a 100 caracteres)

### Python

- Siga o guia de estilo PEP 8
- Utilize nomes de variáveis significativos
- Adicione docstrings às funções
- Inclua indicações de tipo sempre que apropriado:
  ```python
  def process_data(df: pd.DataFrame) -> pd.DataFrame:
      """Process the input dataframe."""
      return df
  ```

### JavaScript/Vue.js

- Siga os padrões existentes para componentes Vue.js 3
- Utilize a configuração ESLint fornecida
- Escreva componentes modulares e reutilizáveis
- Adicione comentários para a lógica complexa

### Organização de ficheiros

- Mantenha os ficheiros relacionados juntos
- Utilize nomes de ficheiros descritivos
- Siga a estrutura de diretórios existente
- Não confirme ficheiros desnecessários (.DS_Store, .pyc, node_modules, etc.)

## Acordo de Licença de Contribuidor

Este projeto acolhe com agrado contribuições e sugestões. A maioria das contribuições exige que
aceite um Acordo de Licença de Contribuidor ((CLA)) declarando que tem o direito de
e que efetivamente concede, os direitos de utilização da sua contribuição. Para obter mais informações, visite
https://cla.microsoft.com.

Quando submeter um pedido de pull request, um bot do CLA determinará automaticamente se precisa
de fornecer um CLA e identificará devidamente o pedido de pull request (por exemplo, com uma etiqueta ou um comentário). Basta seguir as
instruções fornecidas pelo bot. Só terá de o fazer uma vez em todos os repositórios que utilizem o nosso CLA.

## Dúvidas?

Para obter ajuda sobre o curso ou a configuração, coloque a sua pergunta no
[canal dedicado do Discord](https://aka.ms/foundry/discord).
Consulte [SUPPORT.md](SUPPORT.md) para obter guias de configuração e
instruções para comunicar erros reproduzíveis ou solicitar funcionalidades.

## Obrigado!

As suas contribuições melhoram este currículo para todos. Obrigado por dedicar tempo a contribuir!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->