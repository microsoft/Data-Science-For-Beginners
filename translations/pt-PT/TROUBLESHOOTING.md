# Guia de resolução de problemas

Este guia apresenta soluções para problemas comuns que poderá encontrar ao trabalhar com o currículo Data Science for Beginners.

## Índice

- [Problemas com Python e Jupyter](#python-and-jupyter-issues)
- [Problemas com pacotes e dependências](#package-and-dependency-issues)
- [Problemas com os notebooks Jupyter](#jupyter-notebook-issues)
- [Problemas com a aplicação de questionários](#quiz-application-issues)
- [Problemas com Git e GitHub](#git-and-github-issues)
- [Problemas com a documentação do Docsify](#docsify-documentation-issues)
- [Problemas com dados e ficheiros](#data-and-file-issues)
- [Problemas de desempenho](#performance-issues)
- [Obter ajuda adicional](#getting-additional-help)

## Problemas com Python e Jupyter

### Python não encontrado ou versão incorreta

**Problema:** `python: command not found` ou versão incorreta do Python

**Solução:**

```bash
# Check Python version
python --version
python3 --version

# If Python 3 is installed as 'python3', create an alias
# On macOS/Linux, add to ~/.bashrc or ~/.zshrc:
alias python=python3
alias pip=pip3

# Or use python3 explicitly
python3 -m pip install jupyter
```

**Solução para Windows:**

1. Reinstale o Python a partir de [python.org](https://www.python.org/)
2. Durante a instalação, selecione «Add Python to PATH»
3. Reinicie o terminal/linha de comandos

### Problemas ao ativar o ambiente virtual

**Problema:** Não é possível ativar o ambiente virtual

**Solução:**

**Windows:**

```powershell
# Activate if your organization's policy permits it
.\venv\Scripts\Activate.ps1

# Otherwise invoke the environment directly; no policy change is needed
.\venv\Scripts\python.exe -m pip check
```

**macOS/Linux:**

```bash
# Source the activation file; it does not need executable permission
source venv/bin/activate
```

**Verificar a ativação:**

```bash
# Your prompt should show (venv)
# Check Python location
python -c "import sys; print(sys.executable)"  # Should point to venv
```

### Problemas com o kernel do Jupyter

**Problema:** «Kernel não encontrado» ou «O kernel está sempre a falhar»

**Solução:**

```bash
# Reinstall kernel
python -m ipykernel install --user --name=datascience --display-name="Python (Data Science)"

# Or use the default kernel
python -m ipykernel install --user

# Restart Jupyter
jupyter lab
```

**Problema:** Versão incorreta do Python no Jupyter

**Solução:**

```bash
# Install Jupyter in your virtual environment
source venv/bin/activate  # Activate first
python -m pip install -r requirements.txt

# Register the kernel
python -m ipykernel install --user --name=venv --display-name="Python (venv)"

# In Jupyter, select Kernel -> Change kernel -> Python (venv)
```

## Problemas com pacotes e dependências

### Erros de importação

**Problema:** `ModuleNotFoundError: No module named 'pandas'` (ou outros pacotes)

**Solução:**

```bash
# Ensure virtual environment is activated
source venv/bin/activate  # macOS/Linux
venv\Scripts\activate     # Windows

# Install missing package
pip install pandas

# Install all common packages
python -m pip install -r requirements.txt

# Verify installation
python -c "import pandas; print(pandas.__version__)"
```

### Falhas na instalação com Pip

**Problema:** `pip install` falha devido a erros de permissões

**Solução:**

```bash
# Use --user flag
pip install --user package-name

# Or use virtual environment (recommended)
python -m venv venv
source venv/bin/activate
pip install package-name
```

**Problema:** `pip install` falha devido a erros de certificado SSL

**Solução:**

Verifique o relógio do sistema, as definições do proxy e a cadeia de certificados. Numa rede gerida, peça ao administrador a configuração de pacotes aprovada e o certificado CA. Mantenha a verificação de certificados ativada; não use `--trusted-host` para contornar uma falha na verificação de confiança. Não copie endereços de feeds privados nem credenciais para os ficheiros do curso.

### Conflitos entre versões de pacotes

**Problema:** Versões de pacotes incompatíveis

**Solução:**

```bash
# Create fresh virtual environment
python -m venv venv-new
source venv-new/bin/activate  # or venv-new\Scripts\activate on Windows

# Install the course's resolved profile from the repository root
python -m pip install -r requirements.txt
python -m pip check
```

## Problemas com os notebooks Jupyter

### O Jupyter não inicia

**Problema:** `jupyter lab` comando não encontrado

**Solução:**

```bash
# Install the course environment
python -m pip install -r requirements.txt

# Or use python -m
python -m jupyter lab
```

### O notebook não carrega ou não é guardado

**Problema:** «Falha ao carregar o notebook» ou erros ao guardar

**Solução:**

1. Verifique as permissões do ficheiro

```bash
# Make sure you have write permissions
ls -l notebook.ipynb
chmod 644 notebook.ipynb  # If needed
```

2. Verifique se o ficheiro está danificado

```bash
# Try opening in text editor to check JSON structure
# Copy content to new notebook if corrupted
```

3. Feche e volte a abrir o JupyterLab depois de guardar uma cópia do seu trabalho. Se o próprio ficheiro não for JSON válido, limpar a cache do navegador não o irá reparar; compare-o com a versão original do repositório sem substituir o seu trabalho por guardar.

### A célula não é executada

**Problema:** Célula bloqueada em «In [*]» ou demora imenso

**Solução:**

1. **Interrompa o kernel**: Clique no botão «Interrupt» ou prima `I, I`
2. **Reinicie o kernel**: Menu Kernel → Restart
3. **Verifique se há ciclos infinitos** no seu código
4. **Limpe o resultado**: Cell → All Output → Clear

### Os gráficos não são apresentados

**Problema:** `matplotlib` os gráficos não aparecem no notebook

**Solução:**

```python
# Add magic command at the top of notebook
%matplotlib inline

import matplotlib.pyplot as plt

# Create plot
plt.plot([1, 2, 3, 4])
plt.show()  # Make sure to call show()
```

**Gráficos interativos opcionais:** instale o `ipympl` backend compatível no seu ambiente antes de utilizar a seguinte magic exclusiva de notebooks. As verificações padrão do curso utilizam gráficos estáticos e não precisam dele.

```python
%matplotlib widget
```

## Problemas com a aplicação de questionários

### O npm ci falha

**Problema:** Erros durante `npm ci`

**Solução:**

```bash
# Check the supported Node/npm versions first
node --version
npm --version
cd quiz-app
npm ci
```

Mantenha o ficheiro de bloqueio incluído no repositório. Não o elimine nem use `--legacy-peer-deps` para ocultar um conflito entre dependências. Se o erro estiver relacionado com autenticação ou rede, utilize a configuração de pacotes aprovada pela sua organização. Inclua o erro exato e as versões do ambiente de execução num pedido de suporte, mas remova os tokens e os detalhes de anfitriões privados.

### A aplicação de questionários não inicia

**Problema:** `npm run serve` falha

**Solução:**

```bash
# Check Node.js version
node --version  # Check quiz-app/package.json engines; Node 22.24 is a course baseline

# Reinstall dependencies
cd quiz-app
npm ci

# Try different port
npm run serve -- --port 5174
```

### A porta já está a ser utilizada

**Problema:** A porta predefinida da aplicação de questionários, 5173, já está a ser utilizada.

**Solução:** Utilize o endereço apresentado pelo Vite, que poderá escolher outra porta, ou selecione explicitamente uma porta não utilizada. Não termine uma aplicação não relacionada apenas para libertar uma porta.

```bash
# From quiz-app
npm run serve -- --port 5174
```

### O questionário não carrega ou apresenta uma página em branco

**Problema:** A aplicação de questionários carrega, mas apresenta uma página em branco

**Solução:**

1. Verifique se há erros na consola do navegador (F12)
2. Limpe a cache e os cookies do navegador
3. Experimente outro navegador
4. Certifique-se de que o JavaScript está ativado
5. Verifique se há bloqueadores de anúncios a interferir

```bash
# Rebuild the app
npm run build
npm run serve
```

## Problemas com Git e GitHub

### O Git não é reconhecido

**Problema:** `git: command not found`

**Solução:**

**Windows:**

- Instale o Git a partir de [git-scm.com](https://git-scm.com/)
- Reinicie o terminal após a instalação

**macOS:**

> **Nota:** Se não tiver o Homebrew instalado, siga as instruções em [https://brew.sh/](https://brew.sh/) para o instalar primeiro.

```bash
# Install via Homebrew
brew install git

# Or install Xcode Command Line Tools
xcode-select --install
```

**Linux:**

```bash
sudo apt-get install git  # Debian/Ubuntu
sudo dnf install git      # Fedora
```

### A clonagem falha

**Problema:** `git clone` falha devido a erros de autenticação

**Solução:**

```bash
# Use HTTPS URL
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# If you have 2FA enabled on GitHub, use Personal Access Token
# Create token at: https://github.com/settings/tokens
# Use token as password when prompted
```

### A permissão foi negada (publickey)

**Problema:** A autenticação com chave SSH falha

**Solução:**

```bash
# Generate SSH key
ssh-keygen -t ed25519 -C "your_email@example.com"

# Add key to ssh-agent
eval "$(ssh-agent -s)"
ssh-add ~/.ssh/id_ed25519

# Add public key to GitHub
# Copy key: cat ~/.ssh/id_ed25519.pub
# Add at: https://github.com/settings/keys
```

## Problemas com a documentação do Docsify

### Comando Docsify não encontrado

**Problema:** `docsify: command not found`

**Solução:**

```bash
# Install globally
npm install -g docsify-cli

# If permission error on macOS/Linux
sudo npm install -g docsify-cli

# Verify installation
docsify --version

# If still not found, add npm global path
# Find npm global path
npm config get prefix

# Add to PATH (add to ~/.bashrc or ~/.zshrc)
export PATH="$PATH:/usr/local/bin"
```

### A documentação não carrega

**Problema:** O Docsify é executado, mas o conteúdo não carrega

**Solução:**

```bash
# Ensure you're in the repository root
cd Data-Science-For-Beginners

# Check for index.html
ls index.html

# Serve with specific port
docsify serve --port 3000

# Check browser console for errors (F12)
```

### As imagens não são apresentadas

**Problema:** As imagens apresentam o ícone de ligação quebrada

**Solução:**

1. Verifique se os caminhos das imagens são relativos
2. Certifique-se de que os ficheiros de imagem existem no repositório
3. Limpe a cache do navegador
4. Verifique se as extensões dos ficheiros correspondem (distinguem maiúsculas de minúsculas em alguns sistemas)

## Problemas com dados e ficheiros

### Erros de ficheiro não encontrado

**Problema:** `FileNotFoundError` ao carregar dados

**Solução:**

```python
import os

# Check current working directory
print(os.getcwd())

# Use absolute path
data_path = os.path.join(os.getcwd(), 'data', 'filename.csv')
df = pd.read_csv(data_path)

# Or use relative path from notebook location
df = pd.read_csv('../data/filename.csv')

# Verify file exists
print(os.path.exists('data/filename.csv'))
```

### Erros na leitura de CSV

**Problema:** Erros ao ler ficheiros CSV

**Solução:**

```python
import pandas as pd

# Try different encodings
df = pd.read_csv('file.csv', encoding='utf-8')
# or
df = pd.read_csv('file.csv', encoding='latin-1')
# or
df = pd.read_csv('file.csv', encoding='ISO-8859-1')

# Handle missing values
df = pd.read_csv('file.csv', na_values=['NA', 'N/A', ''])

# Specify delimiter if not comma
df = pd.read_csv('file.csv', delimiter=';')
```

### Erros de memória com grandes conjuntos de dados

**Problema:** `MemoryError` ao carregar ficheiros grandes

**Solução:**

```python
# Aggregate each chunk without keeping the whole file in memory
chunk_size = 10000
row_count = 0
value_total = 0.0
for chunk in pd.read_csv('large_file.csv', usecols=['value'], chunksize=chunk_size):
    row_count += len(chunk)
    value_total += chunk['value'].sum()
print(f"Rows: {row_count}; total value: {value_total}")

# Or read specific columns only
df = pd.read_csv('file.csv', usecols=['col1', 'col2'])

# Use more efficient data types
df = pd.read_csv('file.csv', dtype={'column_name': 'int32'})
```

## Problemas de desempenho

### Desempenho lento do notebook

**Problema:** Os notebooks são executados muito lentamente

**Solução:**

1. **Reinicie o kernel e limpe os resultados**
   - Kernel → Restart & Clear Output

2. **Feche os notebooks que não está a utilizar**

3. **Otimize o código:**

```python
# Use vectorized operations instead of loops
# Bad:
result = []
for x in data:
    result.append(x * 2)

# Good:
result = data * 2  # NumPy/Pandas vectorization
```

4. **Utilize amostras de grandes conjuntos de dados:**

```python
# Work with sample during development
df_sample = df.sample(n=min(1000, len(df)), random_state=42)
```

### O navegador bloqueia

**Problema:** O navegador bloqueia ou deixa de responder

**Solução:**

1. Feche os separadores que não está a utilizar
2. Limpe a cache do navegador
3. Aumente a memória do navegador (Chrome: `chrome://settings/system`)
4. Utilize o JupyterLab:

```bash
pip install jupyterlab
jupyter lab
```

## Obter ajuda adicional

### Antes de pedir ajuda

1. Consulte este guia de resolução de problemas
2. Pesquise em [Problemas no GitHub](https://github.com/microsoft/Data-Science-For-Beginners/issues)
3. Consulte [INSTALLATION.md](INSTALLATION.md) e [USAGE.md](USAGE.md)
4. Pesquise a mensagem de erro na Internet

### Como pedir ajuda

Ao criar um issue ou pedir ajuda, inclua:

1. **Sistema operativo**: Windows, macOS ou Linux (qual a distribuição)
2. **Versão do Python**: Execute `python --version`
3. **Mensagem de erro**: Copie a mensagem de erro completa
4. **Passos para reproduzir**: O que fez antes de ocorrer o erro
5. **O que já tentou**: Soluções que já experimentou

**Exemplo:**

```markdown
**Operating System:** Paste your operating system name and version
**Python Version:** Paste the output of `python --version`
**Error Message:** ModuleNotFoundError: No module named 'pandas'
**Steps to Reproduce:**
1. Activated virtual environment
2. Started Jupyter notebook
3. Tried to import pandas

**What I've Tried:**
- Installed the course requirements in the active environment
- Restarted Jupyter
```

### Recursos da comunidade

- **Problemas no GitHub**: [Comunique um problema reproduzível numa lição ou num exemplo](https://github.com/microsoft/Data-Science-For-Beginners/issues/new)
- **Discord**: [Coloque perguntas sobre o curso ou a configuração no canal dedicado](https://aka.ms/foundry/discord)
- **Microsoft Learn**: [Fóruns de perguntas e respostas](https://docs.microsoft.com/answers/)

### Documentação relacionada

- [INSTALLATION.md](INSTALLATION.md) - Instruções de configuração
- [USAGE.md](USAGE.md) - Como utilizar o currículo
- [CONTRIBUTING.md](CONTRIBUTING.md) - Como contribuir
- [README.md](README.md) - Descrição geral do projeto

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->