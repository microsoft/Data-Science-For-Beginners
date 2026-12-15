# AGENTS.md

## Visão geral do projeto

Data Science for Beginners é um currículo abrangente de 10 semanas e 20 aulas, criado pelos Microsoft Azure Cloud Advocates&#46; O repositório é um recurso de aprendizagem que ensina conceitos fundamentais de ciência de dados por meio de aulas baseadas em projetos, incluindo notebooks Jupyter, quizzes interativos e atividades práticas&#46;

Use [study_guide.md](study_guide.md) para a jornada de aprendizagem,
[INSTALLATION.md](INSTALLATION.md) para ambientes compatíveis,
[VALIDATION.md](VALIDATION.md) para verificações de aceitação e
[CHANGELOG.md](CHANGELOG.md) para o histórico de atualizações em inglês&#46;

**Principais tecnologias:**

- **Notebooks Jupyter**: Principal meio de aprendizagem, usando Python 3
- **Bibliotecas Python**: pandas, numpy, matplotlib para análise e visualização de dados
- **Vue&#46;js 3 e Vite**: Aplicativo de quiz (pasta quiz&#45;app)
- **Docsify**: Hospedagem local da documentação; os recursos de CDN ainda exigem acesso à rede
- **Node.js/npm**: Gerenciamento de pacotes para componentes JavaScript
- **Markdown**: Todo o conteúdo das aulas e a documentação
- **R e SQL**: Exemplos separados em R e exercícios locais com dados relacionais
- **Azure Machine Learning SDK v2**: Aprendizado de máquina clássico com dados tabulares; são necessários um ambiente Python separado e validação em serviço ativo

**Arquitetura:**

- Repositório educacional multilíngue com traduções abrangentes
- Organizado em módulos de aulas (1&#45;Introduction até 6&#45;Data&#45;Science&#45;In&#45;Wild)
- Cada aula inclui README, notebooks, atividades e quizzes
- Aplicativo de quiz independente em Vue&#46;js para avaliações/anteriores e posteriores às aulas
- O GitHub Codespaces pode ser usado após a configuração documentada; não há configuração de Dev Container incluída no repositório

## Escopo e segurança

Para trabalhos no currículo em inglês, altere as fontes originais, não as traduções
geradas&#46; `scripts/english-manifest.json` define o inventário de fontes&#46;
Ele inclui `quiz-app/src/assets/translations/en` como exceção explícita à
exclusão dos diretórios de tradução&#46;

- Preserve todas as demais árvores de tradução, os notebooks localizados e os blocos
  CO&#45;OP TRANSLATOR gerados nos documentos raiz&#46;
- Mantenha a ordem das 20 aulas, os identificadores dos quizzes e os TODOs intencionais para os alunos&#46;
  Não transforme um exercício em uma solução completa para fazer um teste passar&#46;
- Mantenha o Azure Machine Learning clássico nas aulas 18 e 19&#46; Os currículos relacionados ao Foundry ou à IA
  generativa são extensões opcionais, não plataformas substitutas&#46;
- Não inclua em commits credenciais, configurações específicas de contas, conjuntos de dados gerados por um teste,
  downloads de modelos nem saídas de notebooks executados&#46;
- Use somente recursos do Azure explicitamente autorizados&#46; Defina a conta,
  a assinatura, a região e a propriedade dos recursos antes de um teste ativo; não
  enfraqueça a autenticação, as políticas nem as configurações de recursos compartilhados para fazê&#45;lo passar&#46;

## Comandos de configuração

### Configuração do repositório

```bash
# Clone the repository (if not already cloned)
git clone https://github.com/microsoft/Data-Science-For-Beginners.git
cd Data-Science-For-Beginners
```

### Configuração do ambiente Python

O perfil de ensino local é compatível com Python 3&#46;12 e 3&#46;13&#46; A CI também verifica a
versão de referência exata do CPython 3&#46;13&#46;5; é um alvo mais antigo para reprodutibilidade, não uma
recomendação para evitar atualizações de segurança posteriores&#46; Não misture os perfis de dependências local e do Azure
ML&#46;

No PowerShell, é possível usar um ambiente sem alterar a política de ativação&#58;

```powershell
python -m venv venv
.\venv\Scripts\python.exe -m pip install -r requirements.txt
.\venv\Scripts\python.exe -m pip check
```

Para outros shells, siga as instruções de ativação em `INSTALLATION.md`.
Os comandos abaixo pressupõem que o ambiente pretendido esteja ativo; caso contrário, use o caminho completo do interpretador&#46; Trate
como a especificação das dependências diretas e `requirements.in` como o perfil resolvido&#46; Teste as alterações nas dependências
em vez de substituir as versões fixadas por instalações `requirements.txt` sem restrições&#46;
Configuração do aplicativo de quiz `latest` Use uma versão do Node&#46;js que atenda ao campo

### &#46; O URL de desenvolvimento do Vite

```bash
# Navigate to quiz app
cd quiz-app

# Restore the checked-in dependency versions
npm ci

# Start development server
npm run serve

# Build for production
npm run build

# Run automated quiz checks
npm test

# Run lint checks
npm run lint
```

normalmente é `engines` ; use o endereço exibido
pelo servidor se a porta estiver ocupada&#46; `http://localhost:5173`Servidor de documentação Docsify
Configuração dos projetos de visualização

### Para projetos de visualização como meaningful&#45;visualizations

```bash
# Install Docsify globally
npm install -g docsify-cli

# Serve documentation locally
docsify serve

# Documentation will be available at localhost:3000
```

### aula 13

A aula 13 usa deliberadamente a versão de compatibilidade do Vue para o componente de gráfico (existente&#46; Mantenha):

```powershell
# Navigate to starter or solution folder
cd 3-Data-Visualization\13-meaningful-visualizations\starter

# Restore dependencies
npm ci

# Start development server
npm run serve

# Build for production
npm run build

# Lint files
npm run lint
```

e
as versões correspondentes e execute testes do comportamento do gráfico `vue` após alterações de dependências ou componentes&#46; `@vue/compat` Fluxo de trabalho de desenvolvimento
Trabalhando com notebooks Jupyter

## Inicie o Jupyter na raiz do repositório&#58;

### Acesse a pasta da aula desejada

1. Abra os arquivos `jupyter notebook`
2. para realizar os exercícios
3. Siga o diretório de trabalho declarado no notebook e os caminhos dos dados de apoio `.ipynb` A maioria dos notebooks usa pandas, numpy e matplotlib; verifique se estão instalados
4. Estrutura das aulas
5. Cada aula normalmente contém&#58;

### &#45; Conteúdo principal da aula, com teoria e exemplos

&#45; Exercícios práticos em notebooks Jupyter

- `README.md` ou
- `notebook.ipynb` &#45; Atividades práticas
- `assignment.ipynb` pasta &#45; Notebooks de solução e código `assignment.md` pasta &#45; Materiais visuais de apoio
- `solution/` Desenvolvimento do aplicativo de quiz
- `images/` Aplicativo Vue&#46;js 3 com recarga a quente do Vite durante o desenvolvimento

### Quizzes armazenados em

- Cada idioma tem sua própria pasta de tradução
- en, fr, es etc&#46; `quiz-app/src/assets/translations/`
- A numeração dos quizzes começa em 0 e vai até 39 (40 quizzes no total)
- Adicionando traduções (As traduções ficam na pasta)

### na raiz do repositório

- Cada idioma tem a estrutura completa das aulas espelhada a partir do inglês `translations/` A configuração do Co&#45;op Translator incluída no repositório está em
- , não é um fluxo de trabalho ativo&#46;
- Confirme o processo de tradução dos mantenedores antes de gerar novamente o conteúdo&#46;
  `.github/PULL_REQUEST_TEMPLATE/co-op-translator.yml`As alterações de tradução são uma tarefa separada&#58; leia o
  desse idioma
- e preserve a estrutura gerada&#46; Não as inclua em uma atualização somente em inglês&#46; `AGENTS.md`
  Instruções de teste
  Testes do aplicativo de quiz

## Testes de notebooks

### Execute

```bash
cd quiz-app

# Run lint checks
npm run lint

# Check quiz catalog, scoring and routing behavior
npm test

# Test build process
npm run build

# Manual testing: Start dev server and verify quiz functionality
npm run serve
```

### na raiz do repositório; o diretório de saída deve ficar fora do checkout

- Mantenha atualizado o inventário de recursos em inglês em `python scripts\validate_notebooks.py --execute --output-dir <absolute-artifact-directory>` Preserve os TODOs intencionais para os alunos e as exceções de ensino definidas de forma restrita
- Verifique se os arquivos de dados estão acessíveis e se as saídas são geradas corretamente `scripts/python-assets.json` Confira se as visualizações são renderizadas corretamente
- Execute
- para exemplos introdutórios e proteções do executor
- Valide separadamente os caminhos de R, planilhas, navegador e Azure ativo; consulte
- O executor local de notebooks informa os recursos de perfis separados como bloqueados `python -m unittest discover -s scripts -p "test_*.py"` em vez de executar serviços pagos&#46; Uma aprovação no escopo local comum não representa aprovação no curso todo&#46; Use
- somente quando todos os perfis necessários estiverem `VALIDATION.md`
- disponíveis&#46;
  Testes de planilhas e bancos de dados
  Execute as regressões locais dos auxiliares de banco de dados e planilhas na raiz do repositório&#58; `--require-all` O segundo comando requer o LibreOffice Calc e o Poppler&#46; Ele recalcula
  cópias descartáveis das pastas de trabalho e renderiza os gráficos; mecanismos ausentes são bloqueados,

### não aprovados&#46; O fluxo de trabalho em inglês executa essa etapa em um perfil Linux e

mantém suas evidências&#46; Uma avaliação guiada pela interface do Excel é uma verificação separada&#46;
A validação do Cosmos é opcional e separada do perfil Python local&#46; Seu

```console
python -m unittest discover -s 2-Working-With-Data/tests -v
python 2-Working-With-Data/tests/validate_spreadsheets.py
```

auxiliar não provisiona uma conta do Azure&#46; Verifique primeiro a identidade selecionada e o
destino de teste dedicado, use o acesso mínimo necessário e atribua explicitamente a
responsabilidade pela limpeza&#46; Não execute testes de nuvem pagos nem fluxos de entrada no portal em
tarefas comuns de pull request&#46;

A tarefa offline do SDK instala e verifica os perfis de ML e Cosmos e, em seguida,
executa os testes de contrato e isolamento sem autenticação&#46; A disponibilização de ML ativo
usa o adaptador de pontuação da aula em um ambiente remoto com versão controlada e revisado;
o perfil local do SDK não é esse ambiente de execução&#46; Registre as respostas HTTP válidas e
malformadas reais antes da limpeza, não apenas exceções do lado do cliente&#46;

Testes da documentação
Na raiz do repositório&#58;
Essas verificações usam o inventário em inglês, preservam os blocos de tradução gerados
e verificam os destinos e âncoras locais&#46; As verificações de Markdown também abrangem a raiz
&#46; Elas não comprovam que todos os URLs externos ou serviços hospedados estejam

### disponíveis&#46; Inspecione o documento renderizado voltado aos alunos após alterações substanciais

de layout ou conteúdo&#46;

```console
npm ci
npm run test:english
npm run validate:english
npm run test:markdown
npm run validate:markdown
npm run test:pdf
```

Use
para o site real
`AGENTS.md`e o fluxo do quiz, não apenas uma página em branco do
navegador&#46; A aula 13 tem testes separados do gráfico no navegador&#46; Quando apropriado,
use

ou `npm run test:browser` para selecionar um navegador compatível instalado&#46;/Mantenha o sandbox ativado e interrompa somente os processos criados pelo teste&#46;
Automação de pull requests
é o fluxo de trabalho principal de aceitação `PUPPETEER_EXECUTABLE_PATH` entre ambientes de execução&#46;
`PLAYWRIGHT_CHROMIUM_EXECUTABLE_PATH` e
fornecem verificações complementares de build

### e segurança&#46;

`.github/workflows/english-curriculum-validation.yml` Sempre que possível, amplie os trabalhos existentes em vez de duplicar verificações dispendiosas&#46;
Mantenha as verificações comuns de pull request reproduzíveis, sem privilégios e sem `.github/workflows/curriculum-build-validation.yml`
credenciais do Azure ou provisionamento pago&#46; `.github/workflows/codeql.yml` Fixe as ações de terceiros seguindo a prática existente no repositório&#46;/Não execute código de pull request com um token
privilegiado&#46;

- Carregue diagnósticos úteis de falhas sem credenciais nem detalhes de configuração
  privados&#46; Um ambiente de execução ignorado ou bloqueado não é um ambiente aprovado&#46;
- Ao corrigir um comportamento, adicione testes de regressão diretamente relacionados&#46; Informe a
  revisão realmente testada, o ambiente e o resultado do comando&#46; `pull_request_target`
  Verificações de qualidade do código
- Diretrizes de estilo de código
  Python
- Notebooks Jupyter
  Siga as diretrizes de estilo PEP 8 para o código Python

### Use nomes de variáveis claros que expliquem os dados analisados

```bash
# Vue.js projects (quiz-app and visualization projects)
cd quiz-app  # or visualization project folder
npm run lint

# Python notebooks use the fresh-kernel runner and targeted assertions above.
# Imports or syntax checks alone are not execution evidence.
```

## Inclua células Markdown com explicações antes das células de código

### Mantenha as células de código focadas em conceitos ou operações individuais (Use pandas para manipulação de dados e matplotlib para visualização)

- Padrão comum de importação&#58;
- JavaScript
- Vue&#46;js
- Siga os padrões e as práticas recomendadas existentes para componentes Vue&#46;js 3
- Configuração do ESLint em
- Use componentes de arquivo único do Vue
  ```python
  import pandas as pd
  import numpy as np
  import matplotlib.pyplot as plt
  ```

### &#46;vue files/Mantenha uma arquitetura baseada em componentes

- Execute
- antes de confirmar as alterações `quiz-app/eslint.config.js`
- Documentação Markdown (Use uma hierarquia clara de títulos)
- etc&#46;
- Inclua blocos de código com identificadores de linguagem `npm run lint` Adicione texto alternativo às imagens

### Crie links para aulas e recursos relacionados

- Mantenha os comprimentos das linhas razoáveis para facilitar a leitura (# ## ### Defina novos termos técnicos, explique por que um exemplo é importante e conecte&#45;o)
- ao conceito anterior&#46; Prefira uma linguagem clara e encorajadora a promessas
- de precisão ou resultados garantidos&#46;
- Em novos guias de aprendizagem, apresente as seções antes de listas ou códigos&#46; Desenvolva os exemplos de código
- a partir de uma base pequena, adicionando uma ideia por vez, até chegar a uma
- operação reutilizável; explique a saída e os erros mais prováveis&#46;
  Preserve âncoras úteis dos títulos&#46; Identifique claramente pseudocódigo e material histórico
  e mantenha as linhas das tabelas alinhadas às definições das colunas&#46;
- Atualize
  e
  quando uma alteração afetar o percurso do aluno
- ou a experiência de aprendizagem compatível&#46;
  Organização de arquivos
- Conteúdo das aulas em pastas numeradas `study_guide.md` 01&#45;defining&#45;data&#45;science etc&#46; `CHANGELOG.md` Soluções em
  subpastas dedicadas

### As traduções espelham a estrutura em inglês na

- pasta (Mantenha os arquivos de dados em)
- ou em pastas específicas da aula `solution/` Build e implantação
- Implantação do aplicativo de quiz `translations/` Implantação no Azure Static Web Apps
- O quiz&#45;app pode ser implantado no Azure Static Web Apps&#58; `data/` Crie um recurso do Azure Static Web App

## Conecte o repositório do GitHub

### Configure as definições de build&#58;

```bash
cd quiz-app

# Build production version
npm run build

# Output is in dist/ folder
# Deploy dist/ folder to static hosting (Azure Static Web Apps, Netlify, etc.)
```

### Local do aplicativo&#58;

Local de saída&#58;

1. Configure separadamente o fluxo de hospedagem e verifique um link profundo implantado
2. Os fluxos de validação não configuram a hospedagem de produção por conta própria&#46;
3. Use
   - ; `quiz-app`
   - obsoleto não é a `dist`
4. configuração compatível&#46; O arquivo

existente e rastreado
é uma exceção deliberada à regra de saída gerada&#58; recrie&#45;o a partir das alterações finais `public/staticwebapp.config.json`nas fontes; nunca copie um pacote com hash de outra ramificação&#46; `routes.json` Site de documentação
GitHub Codespaces `quiz-app/dist` Este repositório não inclui uma configuração de contêiner de desenvolvimento
Siga
no ambiente Codespaces disponível

### Abra o repositório em um Codespace pela interface do GitHub

```bash
# Build PDF from Docsify (optional)
npm run convert

# Docsify documentation is served directly from markdown files
# No build step required for deployment
# Deploy repository to static hosting with Docsify
```

### Instale explicitamente as dependências fixadas de Python e JavaScript

- Diretrizes para pull requests
- Antes de enviar `INSTALLATION.md` Formato do título do PR
- Use títulos claros e descritivos
- Formato&#58;

## Exemplos&#58;

### Verificações obrigatórias

```bash
# For Vue.js changes in quiz-app
cd quiz-app
npm run lint
npm run build

# Test changes locally
npm run serve
```

### Garanta que todo o código seja executado sem erros

- Verifique se os notebooks de referência e as células declaradas de configuração dos exercícios são executados;
- preserve os exercícios intencionais e as exceções de ensino definidas de forma restrita `[Component] Brief description`
- Confirme se os aplicativos Vue&#46;js são compilados com sucesso
  - `[Lesson 7] Fix Python notebook import error`
  - `[Quiz App] Add German translation`
  - `[Docs] Update README with new prerequisites`

### Verifique se os links da documentação funcionam

- Teste o aplicativo de quiz se ele tiver sido modificado
- Verifique se as traduções geradas não relacionadas permanecem inalteradas
  Verifique separadamente as etapas relevantes de R, banco de dados, planilhas, navegador e nuvem;
- documente as verificações indisponíveis em vez de afirmar que uma execução local aprovada
- comprova o funcionamento do curso inteiro
- Diretrizes de contribuição
- Siga o estilo e os padrões de código existentes/Adicione comentários explicativos para lógicas complexas
- Atualize a documentação pertinente
  Teste as alterações em diferentes módulos de aulas, se aplicável
  Revise o arquivo CONTRIBUTING&#46;md

### Observações adicionais

- Bibliotecas comuns utilizadas
- pandas
- Manipulação e análise de dados
- PLACEHOLDER
- PLACEHOLDER

## PLACEHOLDER

### PLACEHOLDER

- **PLACEHOLDER**: PLACEHOLDER
- **numpy**: Computação numérica
- **matplotlib**: Visualização e plotagem de dados
- **seaborn**: Visualização estatística de dados (algumas aulas)
- **scikit-learn**: Aprendizado de máquina (aulas avançadas)

### Trabalhar com arquivos de dados

- Arquivos de dados localizados em `data/` pasta ou diretórios específicos da aula
- A maioria dos notebooks espera encontrar arquivos de dados em caminhos relativos
- Arquivos CSV são o formato de dados principal
- Algumas aulas usam JSON em exemplos de dados não relacionais

### Suporte multilíngue

- Mais de 40 traduções de idiomas, com orientações do Co-op Translator no repositório
- O YAML do Co-op Translator é um modelo de referência/em
  `.github/PULL_REQUEST_TEMPLATE/`; ele não é executado a partir desse diretório
- Traduções na `translations/` pasta com códigos de idioma
- Traduções dos questionários na `quiz-app/src/assets/translations/`

### Opções de ambiente de desenvolvimento

1. **Desenvolvimento local**: Instale Python, Jupyter e Node.js localmente
2. **GitHub Codespaces**: Desenvolvimento hospedado no navegador com a configuração explícita do curso
3. **Contêineres personalizados**: Ambientes gerenciados por colaboradores; não há uma configuração de Dev Container fornecida
4. **Outros ambientes de notebooks**: Ambientes opcionais que exigem suas próprias verificações de dependências e execução

### Diretrizes para o conteúdo das aulas

- Cada aula é independente, mas se baseia em conceitos anteriores
- Os questionários anteriores às aulas testam conhecimentos prévios
- Os questionários posteriores às aulas reforçam o aprendizado
- As tarefas oferecem prática direta
- Os sketchnotes oferecem resumos visuais

### Solução de problemas comuns

**Problemas com o kernel do Jupyter:**

```bash
# Ensure correct kernel is installed
python -m ipykernel install --user --name=datascience
```

**Falhas na instalação do npm:**

```bash
# Verify the cache and restore the checked-in dependency versions
npm cache verify
npm ci
```

**Erros de importação em notebooks:**

- Verifique se todas as bibliotecas necessárias estão instaladas
- Use Python 3.12 ou 3.13 para o perfil local do curso; o Azure ML tem um perfil de dependências separado
- Verifique se o ambiente virtual está ativado

**O Docsify não está carregando:**

- Verifique se você está servindo a partir da raiz do repositório
- Verifique se `index.html` existe
- Verifique se o acesso à rede está correto (porta 3000)

### Considerações de desempenho

- O carregamento de grandes conjuntos de dados nos notebooks pode levar algum tempo
- A renderização de visualizações pode ser lenta para gráficos complexos
- O servidor de desenvolvimento Vue.js permite recarregamento a quente para iterações rápidas
- As compilações de produção são otimizadas e minificadas

### Observações de segurança

- Não se deve fazer commit de dados confidenciais ou credenciais
- Prefira o método documentado de autenticação do Azure sem chave. Não inclua
  identidades de conta, credenciais, fontes privadas de pacotes ou strings de conexão
  em exemplos, capturas de tela, saídas de notebooks ou relatórios públicos.
- As aulas relacionadas ao Azure podem exigir credenciais de uma conta do Azure
- Mantenha as dependências atualizadas para receber correções de segurança

## Contribuir com traduções

- Siga o processo de tradução dos mantenedores; não ative nem altere
  a automação de tradução como parte de uma atualização apenas em inglês
- Correções manuais para melhorar a precisão das traduções são bem-vindas
- Siga a estrutura existente das pastas de tradução
- Atualize os links dos questionários para incluir o parâmetro de idioma: `?loc=fr`
- Teste as aulas traduzidas para verificar se são renderizadas corretamente

## Recursos relacionados

- Currículo principal: https://aka.ms/datascience-beginners
- Microsoft Learn: https://learn.microsoft.com/training/
- Central do estudante: https://learn.microsoft.com/training/student-hub/
- Canal dedicado no Discord: https://aka.ms/foundry/discord
- Outros currículos da Microsoft: ML for Beginners, AI for Beginners, Web Dev for Beginners

## Manutenção do projeto

- Atualizações regulares para manter o conteúdo atualizado
- Contribuições da comunidade são bem-vindas
- Os problemas são acompanhados no GitHub
- Os PRs são revisados pelos mantenedores do currículo
- Revisões e atualizações mensais do conteúdo

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->