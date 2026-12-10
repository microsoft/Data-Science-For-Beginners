# Questionários

Estes questionários são os questionários pré e pós-aula do currículo de ciência de dados em https://aka.ms/datascience-beginners
## Adicionar um conjunto de questionários traduzido

Adicione uma tradução dos questionários criando estruturas correspondentes nas pastas `assets/translations`. Os questionários canônicos estão em `assets/translations/en`. Os questionários estão divididos em vários grupos. Certifique-se de alinhar a numeração com a seção correta do questionário. Há 40 questionários no total neste currículo, com a contagem começando em 0.

Depois de editar as traduções, edite o arquivo index.js na pasta da tradução para importar todos os arquivos seguindo as convenções em `en`.

Edite o arquivo `index.js` em `assets/translations` para importar os novos arquivos traduzidos.

Em seguida, edite o menu suspenso em `App.vue` neste app para adicionar seu idioma. Use a abreviação localizada correspondente ao nome da pasta do seu idioma.

Por fim, edite todos os links dos questionários nas aulas traduzidas, se existirem, para incluir essa localização como um parâmetro de consulta: por exemplo, `?loc=fr`.



## Configuração do projeto

Use Node.js 22.13.0+ (22.x), 24+ (24.x) ou 26+ e npm.
Execute estes comandos a partir de `quiz-app`:

```sh
npm ci
```

### Compila e recarrega automaticamente para desenvolvimento

```
npm run serve
```

### Compila e minifica para produção

```
npm run build
```

### Verifica arquivos com lint

```sh
npm run lint
```

Para correções automáticas, execute `npm run lint -- --fix`.

### Executa testes de regressão

```sh
npm test
npm audit
```

Os testes abrangem o roteamento dos questionários, a seleção de localidade, o feedback das respostas e a conclusão.

### Personalizar a configuração

O app usa Vue 3, Vue Router 4, vue-i18n 11 e Vite. Consulte a
[referência de configuração do Vite](https://vite.dev/config/). Vue CLI e Babel
não são mais necessários. Os dados dos questionários permanecem em `src/assets/translations`; eles são renderizados
como texto simples, e não compilados como modelos de mensagem do vue-i18n.

A base pública padrão é `/`. Para uma implantação em um subcaminho, execute
`npm run build -- --base=/quizzes/` (ou `npm run serve -- --base=/quizzes/`
para desenvolvimento local). O histórico do roteador e as URLs dos recursos usam essa mesma base.
Configure o host para servir `index.html` para rotas do histórico, como `/quiz/0`;
em uma implantação em subcaminho, aplique essa alternativa também ao subcaminho.
O `public/routes.json` existente e o favicon são copiados para `dist` sem alterações.
Implante `dist`, não a pasta de origem. Os arquivos `dist` versionados são gerados novamente
com `npm run build`; faça uma nova compilação após alterações nas dependências ou no código-fonte.

`?loc=en`, `?loc=es` e a tradução parcial existente de `?loc=fr` continuam
sendo compatíveis. Parâmetros de localidade desconhecidos ou repetidos usam o inglês como padrão.
Os links da página inicial e dos questionários preservam a localidade selecionada.

Créditos: agradecemos à versão original deste app de questionários: https://github.com/arpan45/simple-quiz-vue

## Implantar no Azure

Aqui está um guia passo a passo para ajudar você a começar:

1. Faça um fork de um repositório do GitHub
Certifique-se de que o código do seu app Web estático esteja no seu repositório do GitHub. Faça um fork deste repositório.

2. Crie um Azure Static Web App
- Crie uma [conta do Azure](http://azure.microsoft.com)
- Acesse o [portal do Azure](https://portal.azure.com) 
- Clique em “Criar um recurso” e pesquise por “Static Web App”.
- Clique em “Criar”.

3. Configure o Static Web App
- Noções básicas: Assinatura: selecione sua assinatura do Azure.
- Grupo de recursos: crie um novo grupo de recursos ou use um existente.
- Nome: informe um nome para seu app Web estático.
- Região: escolha a região mais próxima dos seus usuários.

- #### Detalhes da implantação:
- Origem: selecione “GitHub”.
- Conta do GitHub: autorize o Azure a acessar sua conta do GitHub.
- Organização: selecione sua organização do GitHub.
- Repositório: escolha o repositório que contém seu app Web estático.
- Branch: selecione a branch da qual deseja implantar.

- #### Detalhes da compilação:
- Predefinições de compilação: escolha a estrutura com que seu app foi criado (por exemplo, React, Angular, Vue etc.).
- Local do app: especifique a pasta que contém o código do app (por exemplo, / se estiver na raiz).
- Local da API: se você tiver uma API, especifique o local dela (opcional).
- Local de saída: especifique a pasta onde a saída da compilação é gerada (por exemplo, build ou dist).

4. Revise e crie
Revise suas configurações e clique em “Criar”. O Azure configurará os recursos necessários e criará um fluxo de trabalho do GitHub Actions no seu repositório.

5. Fluxo de trabalho do GitHub Actions
O Azure criará automaticamente um arquivo de fluxo de trabalho do GitHub Actions no seu repositório (.github/workflows/azure-static-web-apps-<name>.yml). Esse fluxo de trabalho cuidará do processo de compilação e implantação.

6. Monitore a implantação
Acesse a aba “Actions” no seu repositório do GitHub.
Você deverá ver um fluxo de trabalho em execução. Esse fluxo de trabalho compilará e implantará seu app Web estático no Azure.
Quando o fluxo de trabalho for concluído, seu app estará disponível na URL do Azure fornecida.

### Exemplo de arquivo de fluxo de trabalho

Veja um exemplo de como o arquivo de fluxo de trabalho do GitHub Actions pode ser:
name: Azure Static Web Apps CI/CD
```
on:
  push:
    branches:
      - main
  pull_request:
    types: [opened, synchronize, reopened, closed]
    branches:
      - main

jobs:
  build_and_deploy_job:
    runs-on: ubuntu-latest
    name: Build and Deploy Job
    steps:
      - uses: actions/checkout@v2
      - name: Build And Deploy
        id: builddeploy
        uses: Azure/static-web-apps-deploy@v1
        with:
          azure_static_web_apps_api_token: ${{ secrets.AZURE_STATIC_WEB_APPS_API_TOKEN }}
          repo_token: ${{ secrets.GITHUB_TOKEN }}
          action: "upload"
          app_location: "quiz-app" # App source code path
          api_location: ""API source code path optional
          output_location: "dist" #Built app content directory - optional
```

### Recursos adicionais
- [Documentação do Azure Static Web Apps](https://learn.microsoft.com/azure/static-web-apps/getting-started)
- [Documentação do GitHub Actions](https://docs.github.com/actions/use-cases-and-examples/deploying/deploying-to-azure-static-web-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->