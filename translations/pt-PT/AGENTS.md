# AGENTS.md

## Descrição geral do projeto

Data Science for Beginners é um currículo abrangente de 10 semanas e 20 aulas, criado pelos Microsoft Azure Cloud Advocates. O repositório é um recurso de aprendizagem que ensina conceitos fundamentais de ciência de dados através de aulas baseadas em projetos, incluindo blocos de notas Jupyter, questionários interativos e trabalhos práticos.

Consulte [study_guide.md](study_guide.md) para conhecer o percurso de aprendizagem,
[INSTALLATION.md](INSTALLATION.md) para ver os ambientes suportados,
[VALIDATION.md](VALIDATION.md) para consultar os critérios de aceitação e
[CHANGELOG.md](CHANGELOG.md) para ver o histórico de atualizações da versão inglesa.

**Tecnologias principais:**

- **Blocos de notas Jupyter**: Principal meio de aprendizagem, com Python 3
- **Bibliotecas Python**: pandas, numpy, matplotlib para análise e visualização de dados
- **Vue.js 3 e Vite**: Aplicação de questionários (pasta quiz-app)
- **Docsify**: Alojamento local da documentação; os recursos CDN continuam a necessitar de acesso à rede
- **Node.js/npm**: Gestão de pacotes para componentes JavaScript
- **Markdown**: Todo o conteúdo das aulas e a documentação
- **R e SQL**: Exemplos separados em R e exercícios locais com dados relacionais
- **Azure Machine Learning SDK v2**: Aprendizagem automática clássica com dados tabulares; são necessários um ambiente Python separado e validação com o serviço ativo

**Arquitetura:**

- Repositório educativo multilingue com traduções extensas
- Estruturado em módulos de aulas (1-Introduction até 6-Data-Science-In-Wild)
- Cada aula inclui um README, blocos de notas, trabalhos e questionários
- Aplicação de questionários independente em Vue.js para avaliações antes e/depois das aulas
- O GitHub Codespaces pode ser utilizado após a configuração documentada; não existe uma configuração de Dev Container incluída no repositório

## Âmbito e segurança

Para trabalhar no currículo inglês, altere as fontes originais, não as traduções
geradas. `scripts/english-manifest.json` define o inventário das fontes.
Inclui `quiz-app/src/assets/translations/en` como exceção explícita à
exclusão dos diretórios de tradução.

- Preserve todas as outras árvores de tradução, os blocos de notas localizados e os blocos
  CO-OP TRANSLATOR em documentos na raiz.
- Mantenha a ordem das 20 aulas, os identificadores dos questionários e as tarefas TODO intencionais para os alunos.
  Não transforme um exercício numa solução concluída para obter um teste aprovado.
- Mantenha o Azure Machine Learning clássico nas aulas 18-19. Os currículos relacionados com Foundry ou
  IA generativa são extensões opcionais, não plataformas de substituição.
- Não inclua credenciais, configurações específicas de contas, conjuntos de dados gerados por um teste,
  transferências de modelos nem resultados de blocos de notas executados nos commits.
- Utilize apenas recursos do Azure explicitamente autorizados. Escolha a conta,
  a subscrição, a região e a propriedade dos recursos antes de um teste ativo; não
  enfraqueça a autenticação, as políticas nem as definições de recursos partilhados para que o teste seja aprovado.

## Comandos de configuração

### Configuração do repositório

```bash
# Clone the repository (if not already cloned)
git clone https://github.com/microsoft/Data-Science-For-Beginners.git
cd Data-Science-For-Beginners
```

### Configuração do ambiente Python

O perfil local de ensino suporta Python 3.12 e 3.13. A CI também verifica a
versão de referência exata CPython 3.13.5; trata-se de um alvo de reprodutibilidade mais antigo, não de uma
recomendação para evitar atualizações de segurança posteriores. Não misture os perfis de dependências local e do Azure
ML.

No PowerShell, pode utilizar um ambiente sem alterar a política de ativação:

```powershell
python -m venv venv
.\venv\Scripts\python.exe -m pip install -r requirements.txt
.\venv\Scripts\python.exe -m pip check
```

Para outras shells, siga as instruções de ativação em `INSTALLATION.md`.
Os comandos abaixo pressupõem que o ambiente pretendido está ativo; caso contrário, utilize o respetivo
caminho completo do interpretador. Considere `requirements.in` como a especificação das dependências diretas e
como o perfil resolvido. Teste as alterações às dependências `requirements.txt` em vez de substituir versões fixadas por instalações
sem restrições. `latest` instalações.

### Configuração da aplicação de questionários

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

Utilize uma versão do Node.js que satisfaça o `engines` campo do projeto. O URL de desenvolvimento do Vite
é normalmente `http://localhost:5173`; se a porta estiver ocupada, utilize o endereço apresentado
pelo servidor.

### Servidor de documentação Docsify

```bash
# Install Docsify globally
npm install -g docsify-cli

# Serve documentation locally
docsify serve

# Documentation will be available at localhost:3000
```

### Configuração dos projetos de visualização

Para projetos de visualização como meaningful-visualizations (aula 13):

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

A aula 13 utiliza deliberadamente a versão de compatibilidade do Vue para o componente de grafos existente. Mantenha
e `vue` as versões compatíveis entre si e execute testes de comportamento dos grafos `@vue/compat` após alterações a dependências ou componentes.
os testes depois de alterar dependências ou componentes.

## Fluxo de trabalho de desenvolvimento

### Trabalhar com blocos de notas Jupyter

1. Inicie o Jupyter na raiz do repositório: `jupyter notebook`
2. Navegue até à pasta da aula pretendida
3. Abra os ficheiros `.ipynb` para realizar os exercícios
4. Siga o diretório de trabalho declarado no bloco de notas e os caminhos para os dados de apoio
5. A maioria dos blocos de notas utiliza pandas, numpy e matplotlib — certifique-se de que estão instalados

### Estrutura das aulas

Cada aula contém normalmente:

- `README.md` - Conteúdo principal da aula, com teoria e exemplos
- `notebook.ipynb` - Exercícios práticos em blocos de notas Jupyter
- `assignment.ipynb` ou `assignment.md` - Trabalhos práticos
- `solution/` pasta - Blocos de notas com soluções e código
- `images/` pasta - Materiais visuais de apoio

### Desenvolvimento da aplicação de questionários

- Aplicação Vue.js 3 com recarregamento a quente do Vite durante o desenvolvimento
- Questionários armazenados em `quiz-app/src/assets/translations/`
- Cada idioma tem a sua própria pasta de tradução (en, fr, es, etc.)
- A numeração dos questionários começa em 0 e vai até 39 (40 questionários no total)

### Adicionar traduções

- As traduções devem ser colocadas na `translations/` pasta na raiz do repositório
- A estrutura completa das aulas em cada idioma espelha a inglesa
- A configuração do Co-op Translator incluída no repositório encontra-se em
  `.github/PULL_REQUEST_TEMPLATE/co-op-translator.yml`, não se trata de um fluxo de trabalho ativo.
  Confirme o processo de tradução dos responsáveis pela manutenção antes de voltar a gerar conteúdo.
- As alterações de tradução são uma tarefa separada: leia o `AGENTS.md`
  desse idioma e preserve a estrutura gerada. Não as inclua numa atualização exclusiva da versão inglesa.
  atualização.

## Instruções de teste

### Testes da aplicação de questionários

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

### Testes dos blocos de notas

- Execute `python scripts\validate_notebooks.py --execute --output-dir <absolute-artifact-directory>` a partir da raiz do repositório; o diretório de saída tem de ficar fora da cópia de trabalho
- Mantenha atualizado o inventário de recursos da versão inglesa em `scripts/python-assets.json` atual.
- Preserve as tarefas TODO intencionais para os alunos e as exceções de ensino estritamente declaradas
- Verifique se os ficheiros de dados estão acessíveis e se os resultados são gerados corretamente
- Verifique se as visualizações são apresentadas corretamente
- Execute `python -m unittest discover -s scripts -p "test_*.py"` para os exemplos introdutórios e as salvaguardas do executor
- Valide separadamente os percursos de R, folhas de cálculo, navegador e Azure ativo; consulte `VALIDATION.md`
- O executor local de blocos de notas assinala os recursos de perfis separados como bloqueados, em vez de
  executar serviços pagos. A aprovação no âmbito local normal não significa que o curso inteiro tenha sido aprovado. Utilize
  apenas quando todos os perfis necessários estiverem `--require-all` disponíveis.
  disponíveis.

### Testes de folhas de cálculo e bases de dados

Execute os testes de regressão locais dos auxiliares de bases de dados e folhas de cálculo a partir da raiz do repositório
:

```console
python -m unittest discover -s 2-Working-With-Data/tests -v
python 2-Working-With-Data/tests/validate_spreadsheets.py
```

O segundo comando requer o LibreOffice Calc e o Poppler. Recalcula
cópias descartáveis de livros de cálculo e gera imagens dos gráficos; se os motores não estiverem disponíveis, o teste fica bloqueado,
não aprovado. O fluxo de trabalho inglês executa esta verificação num único perfil Linux e
guarda os respetivos comprovativos. A utilização da interface do Excel é uma verificação separada.

A validação do Cosmos é opcional e separada do perfil Python local. O respetivo
auxiliar não aprovisiona uma conta Azure. Verifique primeiro a identidade selecionada e o
alvo de teste dedicado, utilize permissões de âmbito mínimo e atribua explicitamente
a responsabilidade pela limpeza. Não execute testes de cloud pagos nem fluxos de início de sessão no portal em
tarefas normais de pull request.

A tarefa offline do SDK instala e verifica os perfis de ML e Cosmos e, em seguida,
executa os respetivos testes de contratos e isolamento sem autenticação. A disponibilização ativa de ML
utiliza o adaptador de pontuação da aula num ambiente remoto revisto e com versões controladas;
o perfil local do SDK não é esse ambiente de execução. Registe respostas HTTP válidas e
malformadas efetivamente recebidas antes da limpeza, e não apenas exceções do lado do cliente.

### Testes da documentação

Na raiz do repositório:

```console
npm ci
npm run test:english
npm run validate:english
npm run test:markdown
npm run validate:markdown
npm run test:pdf
```

Estas verificações utilizam o inventário inglês, preservam os blocos de tradução gerados
e verificam os destinos e as âncoras locais. As verificações de Markdown também abrangem a raiz
`AGENTS.md`. Não comprovam que todos os URLs externos ou serviços alojados
estejam disponíveis. Inspecione o documento apresentado aos alunos após alterações substanciais
ao esquema ou ao conteúdo.

Utilize `npm run test:browser` para o site propriamente dito/e não apenas uma página do
navegador em branco. A aula 13 tem testes de navegador separados para os grafos. Quando adequado,
utilize `PUPPETEER_EXECUTABLE_PATH` ou
`PLAYWRIGHT_CHROMIUM_EXECUTABLE_PATH` para selecionar um navegador suportado que esteja instalado.
Mantenha a sandbox ativada e pare apenas os processos criados pelo teste.

### Automatização de pull requests

`.github/workflows/english-curriculum-validation.yml` é o fluxo de trabalho principal de
aceitação entre ambientes de execução. `.github/workflows/curriculum-build-validation.yml`
e `.github/workflows/codeql.yml` complementam as verificações de compilação e/segurança.
Sempre que possível, amplie as tarefas existentes em vez de duplicar verificações dispendiosas.

- Mantenha as verificações normais de pull request reproduzíveis, sem privilégios e sem
  credenciais Azure ou aprovisionamento pago.
- Fixe as versões das ações de terceiros seguindo a prática existente no repositório.
  Não execute código de pull requests com um token `pull_request_target`
  privilegiado.
- Carregue diagnósticos úteis das falhas sem credenciais nem detalhes de configuração privados
  . Um ambiente de execução ignorado ou bloqueado não conta como aprovado.
- Ao corrigir um comportamento, adicione testes de regressão diretamente relacionados. Indique
  a revisão efetivamente testada, o ambiente e o resultado do comando.

### Verificações da qualidade do código

```bash
# Vue.js projects (quiz-app and visualization projects)
cd quiz-app  # or visualization project folder
npm run lint

# Python notebooks use the fresh-kernel runner and targeted assertions above.
# Imports or syntax checks alone are not execution evidence.
```

## Orientações de estilo do código

### Python (Blocos de notas Jupyter)

- Siga as convenções de estilo PEP 8 para código Python
- Utilize nomes de variáveis claros que expliquem os dados analisados
- Inclua células Markdown com explicações antes das células de código
- Mantenha as células de código centradas num único conceito ou operação
- Utilize pandas para manipulação de dados e matplotlib para visualização
- Padrão de importação habitual:
  ```python
  import pandas as pd
  import numpy as np
  import matplotlib.pyplot as plt
  ```

### JavaScript/Vue.js

- Siga os padrões e as boas práticas existentes para componentes Vue.js 3
- Configuração do ESLint em `quiz-app/eslint.config.js`
- Utilize componentes de ficheiro único do Vue (.vue files)
- Mantenha uma arquitetura baseada em componentes
- Execute `npm run lint` antes de submeter alterações

### Documentação Markdown

- Utilize uma hierarquia clara de títulos (# ## ### etc.)
- Inclua blocos de código com identificadores de linguagem
- Adicione texto alternativo às imagens
- Inclua ligações para aulas e recursos relacionados
- Mantenha os comprimentos das linhas razoáveis para facilitar a leitura
- Defina os novos termos técnicos, explique por que razão um exemplo é relevante e relacione-o
  com o conceito anterior. Prefira uma linguagem clara e encorajadora a promessas
  de exatidão ou resultados garantidos.
- Nos novos guias de aprendizagem, introduza as secções antes das listas ou do código. Desenvolva os exemplos de código
  a partir de uma base simples, acrescentando uma ideia de cada vez até chegar a uma
  operação reutilizável; explique o resultado e os erros prováveis.
- Preserve as âncoras úteis dos títulos. Identifique claramente o pseudocódigo e o material histórico
  e mantenha as linhas das tabelas alinhadas com as definições das respetivas colunas.
- Atualize `study_guide.md` e `CHANGELOG.md` quando uma alteração afetar o percurso de aprendizagem ou a experiência suportada
  pelos alunos.

### Organização dos ficheiros

- Conteúdo das aulas em pastas numeradas (01-defining-data-science, etc.)
- Soluções em `solution/` subpastas próprias
- As traduções reproduzem a estrutura inglesa na `translations/` pasta
- Mantenha os ficheiros de dados em `data/` ou em pastas específicas da aula

## Compilação e implementação

### Implementação da aplicação de questionários

```bash
cd quiz-app

# Build production version
npm run build

# Output is in dist/ folder
# Deploy dist/ folder to static hosting (Azure Static Web Apps, Netlify, etc.)
```

### Implementação no Azure Static Web Apps

A aplicação quiz-app pode ser implementada no Azure Static Web Apps:

1. Crie um recurso do Azure Static Web App
2. Ligue-o ao repositório GitHub
3. Configure as definições de compilação:
   - Localização da aplicação: `quiz-app`
   - Localização de saída: `dist`
4. Configure separadamente o fluxo de trabalho de alojamento e verifique uma ligação direta para uma página implementada

Os fluxos de trabalho de validação não configuram, por si só, o alojamento de produção.
Utilize `public/staticwebapp.config.json`; `routes.json` obsoleto
não é a configuração suportada. O ficheiro `quiz-app/dist` existente e controlado pelo repositório é uma exceção deliberada à regra relativa a resultados gerados:
reconstrua-o a partir das alterações finais às fontes;
nunca copie um pacote com hash de outro ramo.

### Site de documentação

```bash
# Build PDF from Docsify (optional)
npm run convert

# Docsify documentation is served directly from markdown files
# No build step required for deployment
# Deploy repository to static hosting with Docsify
```

### GitHub Codespaces

- Este repositório não inclui uma configuração de contentor de desenvolvimento
- Siga `INSTALLATION.md` no ambiente Codespaces disponível
- Abra o repositório num Codespace através da interface do GitHub
- Instale explicitamente as dependências Python e JavaScript fixadas

## Orientações para pull requests

### Antes de submeter

```bash
# For Vue.js changes in quiz-app
cd quiz-app
npm run lint
npm run build

# Test changes locally
npm run serve
```

### Formato do título do PR

- Utilize títulos claros e descritivos
- Formato: `[Component] Brief description`
- Exemplos:
  - `[Lesson 7] Fix Python notebook import error`
  - `[Quiz App] Add German translation`
  - `[Docs] Update README with new prerequisites`

### Verificações obrigatórias

- Certifique-se de que todo o código é executado sem erros
- Verifique se os blocos de notas de referência e as células de configuração declaradas dos exercícios são executados;
  preserve os exercícios intencionais e as exceções de ensino estritamente declaradas
- Confirme que as aplicações Vue.js são compiladas com êxito
- Verifique se as ligações da documentação funcionam
- Teste a aplicação de questionários se tiver sido modificada
- Verifique se as traduções geradas não relacionadas/permanecem inalteradas
- Verifique separadamente as verificações relevantes de R, bases de dados, folhas de cálculo, navegador e cloud;
  documente as verificações indisponíveis em vez de afirmar que uma execução local aprovada
  comprova que o curso inteiro funciona

### Orientações para contribuir

- Siga o estilo e os padrões de código existentes
- Adicione comentários explicativos para lógica complexa
- Atualize a documentação relevante
- Teste as alterações em diferentes módulos de aulas, se aplicável
- Consulte o ficheiro CONTRIBUTING.md

## Notas adicionais

### Bibliotecas comuns utilizadas

- **pandas**: Manipulação e análise de dados
- **numpy**: Computação numérica
- **matplotlib**: Visualização e representação gráfica de dados
- **seaborn**: Visualização estatística de dados (algumas lições)
- **scikit-learn**: Aprendizagem automática (lições avançadas)

### Trabalhar com ficheiros de dados

- Ficheiros de dados localizados na `data/` pasta ou em diretórios específicos da lição
- A maioria dos notebooks espera encontrar ficheiros de dados em caminhos relativos
- Os ficheiros CSV são o formato de dados principal
- Algumas lições usam JSON em exemplos de dados não relacionais

### Suporte multilingue

- Mais de 40 traduções de idiomas, com orientações do Co-op Translator no repositório
- O YAML do Co-op Translator é um modelo de referência em/referência em
  `.github/PULL_REQUEST_TEMPLATE/`; não é executado a partir desse diretório
- Traduções na `translations/` pasta com códigos de idioma
- Traduções dos questionários na `quiz-app/src/assets/translations/`

### Opções de ambiente de desenvolvimento

1. **Desenvolvimento local**: Instale localmente Python, Jupyter e Node.js
2. **GitHub Codespaces**: Desenvolvimento alojado no browser com a configuração explícita do curso
3. **Contentores personalizados**: Ambientes geridos pelos contribuidores; não é fornecida nenhuma configuração de Dev Container
4. **Outros serviços de alojamento de notebooks**: Ambientes opcionais que requerem as suas próprias verificações de dependências e execução

### Orientações para o conteúdo das lições

- Cada lição é autónoma, mas baseia-se em conceitos anteriores
- Os questionários anteriores à lição testam os conhecimentos prévios
- Os questionários posteriores à lição reforçam a aprendizagem
- Os trabalhos proporcionam prática hands-on
- As notas visuais apresentam resumos ilustrados

### Resolução de problemas comuns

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

**Erros de importação nos notebooks:**

- Verifique se todas as bibliotecas necessárias estão instaladas
- Use Python 3.12 ou 3.13 no perfil local do curso; o Azure ML tem um perfil de dependências separado
- Certifique-se de que o ambiente virtual está ativado

**O Docsify não carrega:**

- Verifique se está a servir a partir da raiz do repositório
- Verifique se `index.html` existe
- Certifique-se de que tem acesso à rede adequado (porta 3000)

### Considerações sobre o desempenho

- O carregamento de conjuntos de dados grandes nos notebooks pode demorar
- A apresentação de visualizações pode ser lenta para gráficos complexos
- O servidor de desenvolvimento Vue.js permite o recarregamento a quente para iterações rápidas
- As compilações de produção são otimizadas e minimizadas

### Notas de segurança

- Não devem ser submetidos dados sensíveis nem credenciais
- Prefira o método de autenticação do Azure sem chaves documentado. Não inclua
  identidades de conta, credenciais, fontes de pacotes privadas ou cadeias de
  ligação em exemplos, capturas de ecrã, resultados de notebooks ou relatórios públicos.
- As lições relacionadas com o Azure podem exigir credenciais de conta do Azure
- Mantenha as dependências atualizadas para receber correções de segurança

## Contribuir para as traduções

- Siga o processo de tradução dos responsáveis pela manutenção; não ative nem altere
  a automatização da tradução durante uma atualização apenas em inglês
- São bem-vindas correções manuais para melhorar a precisão das traduções
- Siga a estrutura de pastas de tradução existente
- Atualize as ligações dos questionários para incluir o parâmetro de idioma: `?loc=fr`
- Teste as lições traduzidas para garantir que são apresentadas corretamente

## Recursos relacionados

- Currículo principal: https://aka.ms/datascience-beginners
- Microsoft Learn: https://learn.microsoft.com/training/
- Centro dos estudantes: https://learn.microsoft.com/training/student-hub/
- Canal dedicado no Discord: https://aka.ms/foundry/discord
- Outros currículos da Microsoft: ML for Beginners, AI for Beginners, Web Dev for Beginners

## Manutenção do projeto

- Atualizações regulares para manter o conteúdo atual
- São bem-vindas contribuições da comunidade
- Os problemas são acompanhados no GitHub
- Os PRs são revistos pelos responsáveis pela manutenção do currículo
- Revisões e atualizações mensais do conteúdo

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->