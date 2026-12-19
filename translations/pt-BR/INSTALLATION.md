# Guia de instalação

Este guia ajudará você a configurar seu ambiente para trabalhar com o currículo Data Science for Beginners.

## Sumário

- [Pré-requisitos](#prerequisites)
- [Opções de início rápido](#quick-start-options)
- [Instalação local](#local-installation)
- [Verificar a instalação](#verify-your-installation)

## Pré-requisitos

Antes de começar, você deve ter:

- Familiaridade básica com a linha de comando/terminal
- Uma conta no GitHub (gratuita)
- Conexão estável com a internet para a configuração inicial

## Opções de início rápido

### Opção 1: GitHub Codespaces

O GitHub Codespaces fornece uma máquina de desenvolvimento no seu navegador. Este repositório não inclui uma configuração personalizada de Dev Container, portanto, abrir um Codespace **não** instala as dependências do curso.

1. Acesse o [repositório](https://github.com/microsoft/Data-Science-For-Beginners)
2. Clique no menu suspenso **Code** menu
3. Selecione a guia **Codespaces** guia
4. Clique em **Create codespace on main**
5. Aguarde a inicialização do ambiente e, em seguida, siga as etapas 3 a 5 abaixo no terminal dele.

Verifique a franquia de Codespaces da sua conta e interrompa o Codespace quando terminar. O desenvolvimento no navegador é conveniente, mas o uso de computação acima da sua franquia pode gerar cobranças.

### Opção 2: Desenvolvimento local

Para trabalhar no seu próprio computador, siga as instruções detalhadas abaixo.

## Instalação local

### Etapa 1: Instalar o Git

O Git é necessário para clonar o repositório e acompanhar suas alterações.

**Windows:**

- Baixe em [git-scm.com](https://git-scm.com/download/win)
- Execute o instalador com as configurações padrão

**macOS:**

- Instale pelo Homebrew: `brew install git`
- Ou baixe em [git-scm.com](https://git-scm.com/download/mac)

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

### Etapa 2: Clonar o repositório

```bash
# Clone the repository
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# Navigate to the directory
cd Data-Science-For-Beginners
```

### Etapa 3: Instalar o Python e o Jupyter

A configuração de referência reproduzível para o ensino é o **CPython 3.13.5**. O perfil de dependências do curso
também oferece suporte ao Python 3.12 e às versões de manutenção atuais do Python 3.13;
a CI verifica essas versões juntamente com a configuração de referência exata no Linux e no Windows.

**Nota de segurança:** A versão 3.13.5 é uma versão de correção mais antiga, não a versão de segurança mais recente
Não faça downgrade de um ambiente existente que ainda receba manutenção apenas para seguir as
aulas. Para novos trabalhos do dia a dia, prefira uma versão de correção atual e compatível do 3.13; use um ambiente
isolado com a versão 3.13.5 ao reproduzir exatamente essa configuração de referência para o ensino.
A [página da versão 3.13.5](https://www.python.org/downloads/release/python-3135/)
disponibiliza os instaladores oficiais.

Não combine as dependências do curso com um ambiente Python global antigo.
As aulas do Azure Machine Learning têm um ambiente separado e uma lista de verificação de permissões
em [lesson 19](5-Data-Science-In-Cloud/19-Azure/README.md).

**Windows:**

1. Baixe um instalador compatível do Python 3.13 em [python.org](https://www.python.org/downloads/), ou use a versão de referência exata indicada no link acima.
2. Durante a instalação, marque "Add Python to PATH"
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

Se estiver fora do intervalo compatível de 3.12 a/3.13, instale um interpretador compatível
seguindo as instruções da sua distribuição ou usando um gerenciador de versões aprovado.
Não substitua o Python do próprio sistema operacional. No macOS e/Linux, use o comando do interpretador
verificado (por exemplo `python3.13`) em vez de `python`
para criar o ambiente virtual abaixo.

### Etapa 4: Configurar o ambiente Python

Recomenda-se usar um ambiente virtual para manter as dependências isoladas.

```bash
# From the repository root, create a virtual environment
python -m venv venv
```

**PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

**Prompt de Comando:**

```cmd
venv\Scripts\activate.bat
```

**macOS/Linux:**

```bash
source venv/bin/activate
```

Se a ativação do PowerShell for restrita pela sua organização, não altere a política: use `.\venv\Scripts\python.exe` em vez de `python` nos comandos subsequentes.

### Etapa 5: Instalar os pacotes Python

Instale o perfil de dependências incluído no repositório no seu ambiente virtual:

```bash
python -m pip install -r requirements.txt
python -m pip check
```

`requirements.in` lista as dependências diretas; `requirements.txt` registra as versões resolvidas. Mantenha a configuração de pacotes da sua organização fora deste repositório. Não copie tokens nem endereços de registros privados para os arquivos do projeto. As aulas de R exigem uma instalação separada do R e os pacotes listados no [guia de configuração](3-Data-Visualization/R/README.md); instalar pacotes Python não instala o R.

### Etapa 6: Instalar o Node.js e o npm (Para o Quiz App)

Use o **Node.js 22.24 ou uma versão LTS mais recente compatível que atenda aos requisitos de cada app `engines` requisito**, com npm. O Node é necessário para o quiz, o projeto web de visualização e a exportação para PDF, mas não para os scripts introdutórios de Python.

**Windows/macOS:**

- Baixe em [nodejs.org](https://nodejs.org/) (versão LTS recomendada)
- Execute o instalador

**Linux:**
Siga as [instruções oficiais de instalação do Node.js](https://nodejs.org/en/download)
para sua distribuição ou use um gerenciador de versões aprovado. Verifique se a versão selecionada atende ao
requisito do projeto; o pacote padrão de uma distribuição `engines` pode ser mais antigo. Não encaminhe um download não verificado para um shell com privilégios elevados.
pacote

```bash
# Verify installation
node --version
npm --version
```

### Etapa 7: Instalar as dependências do Quiz App

```bash
# Navigate to quiz app directory
cd quiz-app

# Install the exact locked dependencies
npm ci

# Return to root directory
cd ..
```

### Etapa 8: Instalar o Docsify (Opcional)

Para disponibilizar a documentação localmente:

```bash
npm install -g docsify-cli
```

Hospedagem local não é o mesmo que funcionamento offline: os recursos do CDN do Docsify, vídeos, links externos e serviços em nuvem ainda precisam de acesso à rede.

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

Seu navegador deverá abrir com a interface do Jupyter. Abra o arquivo de uma aula e selecione o `.ipynb` kernel Python do ambiente virtual. Reinicie o kernel antes de **Executar tudo**. Siga as instruções da aula sobre o diretório de trabalho: muitos notebooks carregam dados relativos ao próprio diretório.

Na raiz do repositório, verifique os exemplos introdutórios:

```bash
python examples/01_hello_world_data_science.py
python examples/02_loading_data.py
python -m unittest discover -s scripts -p "test_*.py"
```

Consulte [VALIDATION.md](VALIDATION.md) para conhecer os limites de validação dos notebooks em inglês, de R, da web e da nuvem. Uma verificação local bem-sucedida não valida operações pagas do Azure.

### Testar o aplicativo de quiz

```bash
# Navigate to quiz app
cd quiz-app

# Start development server
npm run serve
```

Abra o endereço exibido pelo Vite, normalmente `http://localhost:5173`. Se essa porta estiver ocupada, o Vite poderá selecionar outra.

### Testar o servidor de documentação

```bash
# From the root directory of the repository
docsify serve
```

A documentação deverá estar disponível em `http://localhost:3000`.

## Usando o VS Code

Instale as extensões Python e Jupyter do VS Code, abra o repositório e selecione o interpretador dentro de `venv`. Você pode usar os mesmos comandos da instalação local acima.

Não há nenhuma configuração de `.devcontainer` incluída no repositório. Se optar por criar uma, instale o mesmo perfil de dependências e verifique-o antes de compartilhá-lo com uma turma; “Reabrir no contêiner” por si só não é uma configuração completa para o curso.

## Próximas etapas

- Explore o [README.md](README.md) para ter uma visão geral do currículo
- Leia [USAGE.md](USAGE.md) para conhecer fluxos de trabalho e exemplos comuns
- Consulte [TROUBLESHOOTING.md](TROUBLESHOOTING.md) se encontrar problemas
- Consulte [CONTRIBUTING.md](CONTRIBUTING.md) se quiser contribuir

## Como obter ajuda

Se encontrar problemas:

1. Consulte o [TROUBLESHOOTING.md](TROUBLESHOOTING.md) guia
2. Pesquise nos [GitHub Issues](https://github.com/microsoft/Data-Science-For-Beginners/issues)
3. Participe da nossa [comunidade no Discord](https://aka.ms/ds4beginners/discord)
4. Abra uma nova issue com informações detalhadas sobre o seu problema

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->