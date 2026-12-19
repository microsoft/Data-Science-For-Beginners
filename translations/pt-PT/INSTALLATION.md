# Guia de instalação

Este guia irá ajudá-lo a configurar o seu ambiente para trabalhar com o currículo de Ciência de Dados para Principiantes.

## Índice

- [Pré-requisitos](#prerequisites)
- [Opções de início rápido](#quick-start-options)
- [Instalação local](#local-installation)
- [Verificar a instalação](#verify-your-installation)

## Pré-requisitos

Antes de começar, deverá ter:

- Familiaridade básica com a linha de comandos/terminal
- Uma conta GitHub (gratuita)
- Uma ligação à Internet estável para a configuração inicial

## Opções de início rápido

### Opção 1: GitHub Codespaces

O GitHub Codespaces disponibiliza uma máquina de desenvolvimento no seu browser. Este repositório não fornece uma configuração personalizada de Dev Container, pelo que abrir um Codespace não **instala** as dependências do curso.

1. Aceda ao [repositório](https://github.com/microsoft/Data-Science-For-Beginners)
2. Clique no menu pendente **Código** menu
3. Selecione o separador **Codespaces** separador
4. Clique em **Criar Codespace em main**
5. Aguarde que o ambiente seja inicializado e, em seguida, siga os passos 3 a 5 abaixo no respetivo terminal.

Verifique o limite de utilização do Codespaces da sua conta e pare o Codespace quando terminar. O desenvolvimento no browser é prático, mas a utilização de recursos de computação além do limite pode implicar custos.

### Opção 2: Desenvolvimento local

Para trabalhar no seu próprio computador, siga as instruções detalhadas abaixo.

## Instalação local

### Passo 1: Instalar o Git

O Git é necessário para clonar o repositório e acompanhar as alterações.

**Windows:**

- Transfira a partir de [git-scm.com](https://git-scm.com/download/win)
- Execute o instalador com as predefinições

**macOS:**

- Instale através do Homebrew: `brew install git`
- Ou transfira a partir de [git-scm.com](https://git-scm.com/download/mac)

**Linux:**

```bash
# Debian/Ubuntu
sudo apt-get update
sudo apt-get install git

# Fedora
sudo dnf install git

# Arch
sudo pacman -S git
```

### Passo 2: Clonar o repositório

```bash
# Clone the repository
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# Navigate to the directory
cd Data-Science-For-Beginners
```

### Passo 3: Instalar o Python e o Jupyter

A base de referência reproduzível para o ensino é **CPython 3.13.5**. O perfil de dependências do curso
também é compatível com Python 3.12 e com as versões de manutenção atuais do Python 3.13;
a CI verifica estas versões, além da versão de referência exata, em Linux e Windows.

**Nota de segurança:** A versão 3.13.5 é uma versão de correção mais antiga, não a versão de segurança
mais recente. Não reverta uma instalação existente e mantida apenas para seguir as
lições. Para um novo ambiente de utilização diária, prefira uma versão de correção atual e suportada do 3.13; utilize um
ambiente isolado com a versão 3.13.5 para reproduzir exatamente esta base de referência para o ensino.
A [página da versão 3.13.5](https://www.python.org/downloads/release/python-3135/)
disponibiliza os instaladores oficiais.

Não combine as dependências do curso com um ambiente global antigo do Python.
As lições do Azure Machine Learning têm um ambiente separado e uma lista de
verificação de permissões em [lição 19](5-Data-Science-In-Cloud/19-Azure/README.md).

**Windows:**

1. Transfira um instalador suportado do Python 3.13 a partir de [python.org](https://www.python.org/downloads/), ou utilize a versão de referência exata indicada acima.
2. Durante a instalação, selecione «Add Python to PATH»
3. Verifique a instalação:

```bash
python --version
```

**macOS:**

```bash
# Homebrew installs a maintained 3.13 patch, not necessarily 3.13.5
brew install python@3.13

# Verify installation
python3.13 --version
```

**Linux:**

```bash
# Check your distribution's existing Python version
python3 --version
```

Se estiver fora do intervalo suportado de/3.13, instale um interpretador suportado
seguindo as instruções da sua distribuição ou utilizando um gestor de versões aprovado.
Não substitua o Python do próprio sistema operativo. No macOS/e Linux, utilize o
comando do interpretador verificado (por exemplo `python3.13`) em vez de `python`
para criar o ambiente virtual abaixo.

### Passo 4: Configurar o ambiente Python

Recomenda-se a utilização de um ambiente virtual para manter as dependências isoladas.

```bash
# From the repository root, create a virtual environment
python -m venv venv
```

**PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

**Linha de comandos:**

```cmd
venv\Scripts\activate.bat
```

**macOS/Linux:**

```bash
source venv/bin/activate
```

Se a ativação do PowerShell estiver restringida pela sua organização, não altere a política: utilize `.\venv\Scripts\python.exe` em vez de `python` nos comandos seguintes.

### Passo 5: Instalar os pacotes Python

Instale o perfil de dependências incluído no repositório no seu ambiente virtual:

```bash
python -m pip install -r requirements.txt
python -m pip check
```

`requirements.in` lista as dependências diretas; `requirements.txt` regista as versões resolvidas. Mantenha a configuração de pacotes da sua organização fora deste repositório. Não copie tokens nem endereços de registos privados para ficheiros do projeto. As lições de R requerem uma instalação separada do R e os pacotes indicados no respetivo [guia de configuração](3-Data-Visualization/R/README.md); a instalação dos pacotes Python não instala o R.

### Passo 6: Instalar o Node.js e o npm (para a aplicação de questionários)

Utilize **Node.js 22.24 ou uma versão LTS mais recente suportada que cumpra o requisito de cada aplicação `engines` requisito**, com npm. O Node é necessário para o questionário, o projeto Web de visualização e a exportação para PDF, mas não para os scripts introdutórios de Python.

**Windows/macOS:**

- Transfira a partir de [nodejs.org](https://nodejs.org/) (recomenda-se a versão LTS)
- Execute o instalador

**Linux:**
Siga as [instruções oficiais de instalação do Node.js](https://nodejs.org/en/download)
para a sua distribuição ou utilize um gestor de versões aprovado. Confirme que a
versão selecionada cumpre o `engines` requisito do projeto; o pacote predefinido da distribuição
pode ser mais antigo. Não encaminhe um download não verificado para uma shell com privilégios elevados.

```bash
# Verify installation
node --version
npm --version
```

### Passo 7: Instalar as dependências da aplicação de questionários

```bash
# Navigate to quiz app directory
cd quiz-app

# Install the exact locked dependencies
npm ci

# Return to root directory
cd ..
```

### Passo 8: Instalar o Docsify (Opcional)

Para disponibilizar a documentação localmente:

```bash
npm install -g docsify-cli
```

Alojamento local não é o mesmo que funcionamento offline: os recursos CDN do Docsify, os vídeos, as ligações externas e os serviços na nuvem continuam a necessitar de acesso à rede.

## Verificar a instalação

### Testar o Python e o Jupyter

```bash
# Activate your virtual environment if not already activated
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Start JupyterLab
jupyter lab
```

O browser deverá abrir com a interface do Jupyter. Abra o ficheiro de uma lição e selecione o kernel Python do ambiente virtual. Reinicie o kernel antes de `.ipynb` executar o ficheiro **Executar Tudo**. Siga as instruções da lição relativas ao diretório de trabalho: muitos notebooks carregam dados relativamente ao respetivo diretório.

Na raiz do repositório, verifique os exemplos introdutórios:

```bash
python examples/01_hello_world_data_science.py
python examples/02_loading_data.py
python -m unittest discover -s scripts -p "test_*.py"
```

Consulte [VALIDATION.md](VALIDATION.md) para conhecer os limites de validação dos notebooks em inglês, do R, da Web e da nuvem. Uma verificação local bem-sucedida não valida operações pagas do Azure.

### Testar a aplicação de questionários

```bash
# Navigate to quiz app
cd quiz-app

# Start development server
npm run serve
```

Abra o endereço apresentado pelo Vite, normalmente `http://localhost:5173`. Se essa porta estiver ocupada, o Vite poderá selecionar outra.

### Testar o servidor de documentação

```bash
# From the root directory of the repository
docsify serve
```

A documentação deverá estar disponível em `http://localhost:3000`.

## Utilizar o VS Code

Instale as extensões Python e Jupyter do VS Code, abra o repositório e selecione o interpretador dentro de `venv`. Pode utilizar os mesmos comandos da instalação local acima.

Não existe uma configuração `.devcontainer` incluída no repositório. Se optar por criar uma, instale o mesmo perfil de dependências e verifique-a antes de a partilhar com uma turma; «Reabrir no contentor», por si só, não é uma configuração completa do curso.

## Próximos passos

- Explore o [README.md](README.md) para obter uma visão geral do currículo
- Leia o [USAGE.md](USAGE.md) para conhecer fluxos de trabalho e exemplos comuns
- Consulte o [TROUBLESHOOTING.md](TROUBLESHOOTING.md) se tiver problemas
- Consulte o [CONTRIBUTING.md](CONTRIBUTING.md) se quiser contribuir

## Obter ajuda

Se tiver problemas:

1. Consulte o guia [TROUBLESHOOTING.md](TROUBLESHOOTING.md) de resolução de problemas
2. Pesquise nos [GitHub Issues](https://github.com/microsoft/Data-Science-For-Beginners/issues)
3. Junte-se à nossa comunidade no [Discord](https://aka.ms/ds4beginners/discord)
4. Crie uma nova issue com informações detalhadas sobre o seu problema

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->