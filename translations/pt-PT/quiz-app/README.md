# Questionários

Estes questionários são os questionários anteriores e posteriores às aulas do currículo de ciência de dados em https://aka.ms/datascience-beginners
## Adicionar um conjunto de questionários traduzido

Adicione uma tradução dos questionários criando estruturas de questionários correspondentes nas pastas `assets/translations`. Os questionários canónicos estão em `assets/translations/en`. Os questionários estão divididos em vários grupos. Certifique-se de que a numeração corresponde à secção correta dos questionários. Este currículo tem 40 questionários no total, começando a contagem em 0.

Depois de editar as traduções, edite o ficheiro index.js na pasta da tradução para importar todos os ficheiros, seguindo as convenções em `en`.

Edite o ficheiro `index.js` em `assets/translations` para importar os novos ficheiros traduzidos.

Em seguida, edite a lista pendente em `App.vue` nesta aplicação para adicionar o seu idioma. Faça corresponder a abreviatura localizada ao nome da pasta do seu idioma.

Por fim, edite todas as ligações para os questionários nas aulas traduzidas, se existirem, para incluir esta localização como parâmetro de consulta: por exemplo, `?loc=fr`.



## Configuração do projeto

Utilize Node.js 22.13.0+ (22.x), 24+ (24.x) ou 26+ e npm.
Execute estes comandos a partir de `quiz-app`:

```sh
npm ci
```

### Compila e recarrega automaticamente durante o desenvolvimento

```
npm run serve
```

### Compila e minimiza para produção

```
npm run build
```

### Analisa os ficheiros

```sh
npm run lint
```

Para correções automáticas, execute `npm run lint -- --fix`.

### Executa testes de regressão

```sh
npm test
npm audit
```

Os testes abrangem o encaminhamento dos questionários, a seleção da localização, o feedback das respostas e a conclusão.

### Personalizar a configuração

A aplicação utiliza Vue 3, Vue Router 4, vue-i18n 11 e Vite. Consulte a
[referência da configuração do Vite](https://vite.dev/config/). O Vue CLI e o Babel já não
são necessários. Os dados dos questionários continuam em `src/assets/translations`; são apresentados
como texto simples e não são compilados como modelos de mensagens vue-i18n.

A base pública predefinida é `/`. Para uma implementação num subcaminho, execute
`npm run build -- --base=/quizzes/` (ou `npm run serve -- --base=/quizzes/`
para desenvolvimento local). O histórico do router e os URLs dos recursos utilizam essa mesma base.
Configure o anfitrião para servir `index.html` para rotas do histórico, como `/quiz/0`;
para uma implementação num subcaminho, aplique também esta alternativa a esse subcaminho.
O ficheiro `public/routes.json` existente e o favicon são copiados sem alterações para `dist`.
Implemente `dist`, não a pasta de origem. Os ficheiros `dist` controlados por versões são regenerados
com `npm run build`; volte a compilar após alterações às dependências ou ao código-fonte.

`?loc=en`, `?loc=es` e a tradução parcial existente de `?loc=fr` continuam
a ser suportados. Os parâmetros de localização desconhecidos ou repetidos recorrem ao inglês.
As ligações para a página inicial e para os questionários preservam a localização selecionada.

Créditos: agradecimentos à versão original desta aplicação de questionários: https://github.com/arpan45/simple-quiz-vue

## Implementação no Azure

Segue-se um guia passo a passo para começar:

1. Faça uma bifurcação de um repositório do GitHub
Certifique-se de que o código da sua aplicação Web estática se encontra no seu repositório do GitHub. Faça uma bifurcação deste repositório.

2. Crie uma aplicação Web estática do Azure
- Crie uma [conta Azure](http://azure.microsoft.com)
- Aceda ao [portal do Azure](https://portal.azure.com) 
- Clique em “Criar um recurso” e procure “Static Web App”.
- Clique em “Criar”.

3. Configure a aplicação Web estática
- Noções básicas: Subscrição: selecione a sua subscrição do Azure.
- Grupo de recursos: crie um novo grupo de recursos ou utilize um existente.
- Nome: indique um nome para a sua aplicação Web estática.
- Região: escolha a região mais próxima dos seus utilizadores.

- #### Detalhes da implementação:
- Origem: selecione “GitHub”.
- Conta do GitHub: autorize o Azure a aceder à sua conta do GitHub.
- Organização: selecione a sua organização do GitHub.
- Repositório: escolha o repositório que contém a sua aplicação Web estática.
- Ramo: selecione o ramo a partir do qual pretende implementar.

- #### Detalhes da compilação:
- Predefinições de compilação: escolha a framework com que a sua aplicação foi criada (por exemplo, React, Angular, Vue, etc.).
- Localização da aplicação: especifique a pasta que contém o código da sua aplicação (por exemplo, / se estiver na raiz).
- Localização da API: se tiver uma API, especifique a respetiva localização (opcional).
- Localização de saída: especifique a pasta onde é gerado o resultado da compilação (por exemplo, build ou dist).

4. Reveja e crie
Reveja as suas definições e clique em “Criar”. O Azure configurará os recursos necessários e criará um fluxo de trabalho do GitHub Actions no seu repositório.

5. Fluxo de trabalho do GitHub Actions
O Azure criará automaticamente um ficheiro de fluxo de trabalho do GitHub Actions no seu repositório (.github/workflows/azure-static-web-apps-<name>.yml). Este fluxo de trabalho tratará do processo de compilação e implementação.

6. Monitorize a implementação
Aceda ao separador “Actions” no seu repositório do GitHub.
Deverá ver um fluxo de trabalho em execução. Este fluxo de trabalho compilará e implementará a sua aplicação Web estática no Azure.
Quando o fluxo de trabalho estiver concluído, a sua aplicação estará disponível no URL do Azure fornecido.

### Exemplo de ficheiro de fluxo de trabalho

Segue-se um exemplo do aspeto que poderá ter o ficheiro de fluxo de trabalho do GitHub Actions:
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
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->