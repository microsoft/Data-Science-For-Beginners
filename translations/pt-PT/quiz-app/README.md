# Questionários

Estes questionários são os questionários anteriores e posteriores às aulas do currículo de ciência de dados em https://aka.ms/datascience-beginners

## Adicionar um conjunto de questionários traduzido

Adicione uma tradução do questionário criando estruturas de questionário correspondentes nas `src/assets/translations` pastas. Os questionários canónicos encontram-se em `src/assets/translations/en`. Os questionários estão divididos em vários grupos. Certifique-se de que a numeração corresponde à secção correta do questionário. Este currículo contém 40 questionários no total, e a contagem começa em 0.

Depois de editar as traduções, edite o ficheiro index.js na pasta da tradução para importar todos os ficheiros, seguindo as convenções em `en`.

Edite o `index.js` ficheiro em `src/assets/translations` para importar os novos ficheiros traduzidos.

Em seguida, edite a lista pendente em `App.vue` nesta aplicação para adicionar o seu idioma. Faça corresponder a abreviatura localizada ao nome da pasta do seu idioma.

Por fim, edite todas as ligações para os questionários nas aulas traduzidas, se existirem, para incluir esta localização como parâmetro de consulta: por exemplo, `?loc=fr`.



## Configuração do projeto

Utilize Node.js 22.22.2+ (22.x), 24.15.0+ (24.x), ou 26+ e npm.
As verificações de entrega partilhadas foram executadas com Node.js 22.24.0.
Execute estes comandos a partir de `quiz-app`:

```sh
npm ci
```

### Compila e recarrega automaticamente durante o desenvolvimento

```sh
npm run serve
```

Abra o endereço indicado pelo Vite, normalmente `http://localhost:5173`.

### Compila e minimiza para produção

```sh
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

Os testes validam todos os 40 IDs de questionário em inglês e as respetivas chaves de resposta, o comportamento de cada pergunta em caso de
resposta incorreta/nova tentativa/conclusão, recuperação de IDs inválidos, seleção de idioma,
As perguntas avançam de acordo com os dados de cada questionário, e não com um número de perguntas predefinido.
A conclusão oculta os botões de resposta.

### Personalizar a configuração

A aplicação utiliza Vue 3, Vue Router 4, vue-i18n 11 e Vite. Consulte a
[referência da configuração do Vite](https://vite.dev/config/). O Vue CLI e o Babel já não
são necessários. Os dados dos questionários continuam em `src/assets/translations`; são apresentados
como texto simples e não são compilados como modelos de mensagens vue-i18n.

A base pública predefinida é `/`. Para uma implementação num subcaminho, execute
`npm run build -- --base=/quizzes/` (ou `npm run serve -- --base=/quizzes/`
para desenvolvimento local). O histórico do router e os URLs dos recursos usam essa mesma base.
Configure o alojamento para servir `index.html` em rotas do histórico, como `/quiz/0`;
numa implementação num subcaminho, restrinja também essa alternativa ao subcaminho.
`public/staticwebapp.config.json` fornece a configuração de fallback do Azure Static
Web Apps para o histórico da implementação na raiz; os recursos são excluídos, pelo que os ficheiros em falta devolvem 404.
Numa implementação num subcaminho, altere a configuração de fallback do alojamento para `/quizzes/index.html`.
A obsoleta `routes.json` configuração não é utilizada.
Implemente `dist`, não a pasta de origem. Os ficheiros sob controlo de versões `dist` são regenerados
com `npm run build`; volte a compilar após alterações às dependências ou ao código-fonte.

`?loc=en`, `?loc=es`, e a tradução parcial existente `?loc=fr` continua
suportada. Os parâmetros de localidade desconhecidos ou repetidos recorrem ao inglês.
As ligações para a página inicial e para os questionários preservam a localidade selecionada.
IDs de questionário inválidos apresentam uma ligação de recuperação em vez de um cartão de questionário vazio.

A partir da raiz do repositório, `npm run test:browser` compila cópias de produção isoladas
para `/` e `/quizzes/`, testa carregamentos diretos e recarregamentos no Chromium, e depois
verifica a barra lateral do Docsify e as imagens locais. Remove as suas cópias de compilação e
encerra o servidor local mesmo em caso de falha; nunca substitui ficheiros rastreados `dist` ficheiros.
A parte do Docsify requer acesso aos recursos CDN fixados em `index.html`.

Créditos: agradecimentos à versão original desta aplicação de questionários: https://github.com/arpan45/simple-quiz-vue

## Implementação no Azure

A implementação no Azure é opcional; o currículo e os questionários locais não exigem um
recurso pago na cloud. Reveja primeiro o plano selecionado, as permissões e os custos.

Siga o mais recente [guia de início rápido do Azure Static Web Apps](https://learn.microsoft.com/azure/static-web-apps/getting-started)
para ligar um repositório que controla. Utilize estas definições de compilação para esta aplicação:

| Definição | Valor |
| --- | --- |
| Localização da aplicação | `quiz-app` |
| Localização da API | Deixe vazio; esta aplicação de questionários não tem API |
| Localização de saída | `dist` |
| Comando de compilação | `npm run build` |

Reveja o fluxo de trabalho gerado para a sua implementação, em vez de copiar um antigo
modelo de fluxo de trabalho. Mantenha as credenciais de implementação nos segredos do GitHub Actions, nunca
nos ficheiros de origem ou nos resultados dos notebooks. Utilize a versão suportada do Node.js descrita
acima e instale as dependências com `npm ci`.

A compilação copia `public/staticwebapp.config.json` para `dist`. Consulte a atual
[referência de configuração](https://learn.microsoft.com/azure/static-web-apps/configuration)
para o fallback de navegação e implementações em subcaminhos. Após a implementação, abra e
volte a carregar um URL direto de questionário, como `/quiz/0?loc=en`; confirme que os URLs dos recursos em falta
devolvem 404 em vez do ponto de entrada HTML.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->