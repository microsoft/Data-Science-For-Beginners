# Projeto de visualização de dados Ligações Perigosas

Use uma versão compatível do Node.js conforme o perfil de todo o repositório em [INSTALLATION.md](../../../INSTALLATION.md), que também atende ao requisito de mecanismo deste aplicativo. O npm vem incluído com o Node.js. Execute os seguintes comandos neste `solution` diretório.

## Configuração do projeto

```shell
npm ci
```

### Compila e recarrega automaticamente durante o desenvolvimento

```shell
npm run serve
```

### Compila e minifica para produção

```shell
npm run build
```

### Verifica o código com ESLint

```shell
npm run lint
```

### Personalizar a configuração

Consulte a [referência de configuração do Vite](https://vite.dev/config/).
O servidor de desenvolvimento escuta apenas no localhost. Os arquivos de produção são gravados em `dist`.
A compilação de compatibilidade do Vue mantém o componente `vue-d3-network` da lição funcionando
sem manter a cadeia obsoleta de dependências do Vue CLI.

### Validar o grafo

Execute `npm test` aqui para verificações de identidade em ambos os conjuntos de dados (176 letras e 15 caracteres, incluindo a letra 1) e rejeição de nomes desconhecidos. A função do projeto inicial `createLinks()` continua sendo um exercício. O adaptador D3 copia nós e links para o estado não reativo da simulação, de modo que as atualizações de coordenadas do D3 não acionem repetidamente os observadores de entrada do Vue; seu callback de tick atualiza o grafo renderizado, e a desmontagem interrompe a simulação.

Para verificações no navegador, prepare o Playwright Chromium usando o processo aprovado de instalação do navegador. Você pode apontar `PLAYWRIGHT_CHROMIUM_EXECUTABLE_PATH` para um executável Chromium existente em vez de baixar um. Na raiz do repositório, compile os dois aplicativos fora dos diretórios de saída do código-fonte e, em seguida, execute:

```shell
npm --prefix 3-Data-Visualization/13-meaningful-visualizations/starter run build -- --outDir ../../artifacts/starter-dist
npm --prefix 3-Data-Visualization/13-meaningful-visualizations/solution run build -- --outDir ../../artifacts/solution-dist
npm --prefix 3-Data-Visualization/13-meaningful-visualizations/solution run test:browser
```

O teste inicia um servidor acessível apenas pelo loopback, bloqueia solicitações externas do navegador e verifica nós/links, animação, redimensionamento e desmontagem, salva capturas de tela em `3-Data-Visualization/artifacts`, e fecha o navegador e o servidor. Instale as dependências nos dois diretórios do app antes de compilar; o Playwright é uma dependência de desenvolvimento apenas da solução.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->