# Questionários

Estes questionários são os questionários pré e pós-aula do currículo de ciência de dados em https://aka.ms/datascience-beginners

## Adicionar um conjunto de questionários traduzido

Adicione uma tradução do questionário criando estruturas de questionário correspondentes nas `src/assets/translations` pastas. Os questionários canônicos estão em `src/assets/translations/en`. Os questionários estão divididos em vários grupos. Certifique-se de alinhar a numeração com a seção correta do questionário. Há 40 questionários no total neste currículo, e a contagem começa em 0.

Depois de editar as traduções, edite o arquivo index.js na pasta da tradução para importar todos os arquivos seguindo as convenções em `en`.

Edite o `index.js` arquivo em `src/assets/translations` para importar os novos arquivos traduzidos.

Em seguida, edite o menu suspenso em `App.vue` neste app para adicionar seu idioma. Use a abreviação localizada correspondente ao nome da pasta do seu idioma.

Por fim, edite todos os links dos questionários nas aulas traduzidas, se existirem, para incluir essa localização como um parâmetro de consulta: por exemplo, `?loc=fr`.



## Configuração do projeto

Use Node.js 22.22.2 ou superior (22.x), 24.15.0+ (24.x), ou 26+ e npm.
As verificações compartilhadas de entrega foram executadas com Node.js 22.24.0.
Execute estes comandos em `quiz-app`:

```sh
npm ci
```

### Compila e recarrega automaticamente para desenvolvimento

```sh
npm run serve
```

Abra o endereço exibido pelo Vite, normalmente `http://localhost:5173`.

### Compila e minifica para produção

```sh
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

Os testes validam todos os 40 IDs de quiz em inglês e os gabaritos, além do comportamento de cada pergunta em caso de
resposta incorreta/nova tentativa/conclusão, recuperação de ID inválido, seleção de localidade,
reutilização de rotas e bases de implantação. As perguntas avançam de acordo com os dados de cada quiz,
não com uma quantidade de perguntas definida no código. A conclusão oculta os botões de resposta.

### Personalizar a configuração

O app usa Vue 3, Vue Router 4, vue-i18n 11 e Vite. Consulte a
[referência de configuração do Vite](https://vite.dev/config/). Vue CLI e Babel
não são mais necessários. Os dados dos questionários permanecem em `src/assets/translations`; eles são renderizados
como texto simples, e não compilados como modelos de mensagem do vue-i18n.

A base pública padrão é `/`. Para uma implantação em subcaminho, execute
`npm run build -- --base=/quizzes/` (ou `npm run serve -- --base=/quizzes/`
para desenvolvimento local). O histórico do roteador e os URLs dos recursos usam essa mesma base.
Configure o host para servir `index.html` para rotas de histórico, como `/quiz/0`;
Em uma implantação em subcaminho, aplique esse fallback também ao subcaminho.
`public/staticwebapp.config.json` fornece o fallback de histórico do Azure Static
Web Apps; os recursos são excluídos para que arquivos ausentes retornem 404.
Em uma implantação em subcaminho, altere o fallback do host para `/quizzes/index.html`.
A configuração obsoleta `routes.json` não é usada.
Implante `dist`, não a pasta de origem. Os arquivos rastreados `dist` são regenerados
com `npm run build`; reconstrua após alterações nas dependências ou no código-fonte.

`?loc=en`, `?loc=es`, e a tradução parcial existente `?loc=fr` continua
com suporte. Parâmetros de localidade desconhecidos ou repetidos voltam ao inglês.
Os links para a página inicial e para os quizzes preservam a localidade selecionada.
IDs de quiz inválidos exibem um link de recuperação em vez de um cartão de quiz vazio.

A partir da raiz do repositório, `npm run test:browser` gera cópias isoladas de produção
para `/` e `/quizzes/`, testa carregamentos diretos e recarregamentos no Chromium e, em seguida,
verifica a barra lateral do Docsify e as imagens locais. Remove suas cópias de compilação e
interrompe seu servidor local mesmo em caso de falha; nunca substitui arquivos rastreados `dist` arquivos.
A parte do Docsify requer acesso aos recursos da CDN fixados em `index.html`.

Créditos: agradecemos à versão original deste app de questionários: https://github.com/arpan45/simple-quiz-vue

## Implantar no Azure

A implantação no Azure é opcional; o currículo e os questionários locais não exigem um
recurso de nuvem pago. Revise primeiro o plano selecionado, as permissões e os custos.

Siga o atual [guia de início rápido do Azure Static Web Apps](https://learn.microsoft.com/azure/static-web-apps/getting-started)
para conectar um repositório que você controla. Use estas configurações de build para este app:

| Configuração | Valor |
| --- | --- |
| Localização do aplicativo | `quiz-app` |
| Localização da API | Deixe vazio; este aplicativo de quiz não tem API |
| Local de saída | `dist` |
| Comando de compilação | `npm run build` |

Revise o fluxo de trabalho gerado para sua implantação em vez de copiar um antigo
modelo de fluxo de trabalho. Mantenha as credenciais de implantação nos secrets do GitHub Actions, nunca
em arquivos de origem ou nas saídas de notebooks. Use a versão compatível do Node.js descrita
acima e instale as dependências com `npm ci`.

O processo de compilação copia `public/staticwebapp.config.json` para `dist`. Consulte a atual
[referência de configuração](https://learn.microsoft.com/azure/static-web-apps/configuration)
para o fallback de navegação e implantações em subcaminhos. Após a implantação, abra e
recarregue uma URL direta de questionário, como `/quiz/0?loc=en`; confirme se URLs de ativos ausentes
retornam 404 em vez da página HTML de entrada.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->