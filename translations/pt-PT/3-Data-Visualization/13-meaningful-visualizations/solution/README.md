# Projeto de visualização de dados de Ligações Perigosas

Utilize uma versão suportada do Node.js, de acordo com o perfil aplicável a todo o repositório em [INSTALLATION.md](../../../INSTALLATION.md), que também cumpre o requisito de engine desta aplicação. O npm está incluído no Node.js. Execute os seguintes comandos a partir deste `solution` diretório.

## Configuração do projeto

```shell
npm ci
```

### Compila e recarrega automaticamente durante o desenvolvimento

```shell
npm run serve
```

### Compila e minimiza para produção

```shell
npm run build
```

### Verifica o código com o ESLint

```shell
npm run lint
```

### Personalizar a configuração

Consulte a [referência de configuração do Vite](https://vite.dev/config/).
O servidor de desenvolvimento escuta apenas no localhost. Os ficheiros de produção são escritos em `dist`.
A compilação de compatibilidade do Vue mantém o componente `vue-d3-network` da lição a funcionar
sem manter a cadeia de dependências obsoleta do Vue CLI.

### Validar o grafo

Execute `npm test` aqui para verificações de identidade em ambos os conjuntos de dados (176 letras e 15 caracteres, incluindo a letra 1) e rejeição de nomes desconhecidos. O elemento do código inicial `createLinks()` continua a ser um exercício. O adaptador D3 copia os nós e as ligações para o estado de simulação não reativo, para que as atualizações de coordenadas do D3 não acionem repetidamente os observadores de entrada do Vue; a função de retorno de chamada tick atualiza o grafo renderizado e, ao desmontar, a simulação é interrompida.

Para verificações no navegador, prepare o Chromium do Playwright com o processo de instalação de navegadores aprovado. Pode apontar `PLAYWRIGHT_CHROMIUM_EXECUTABLE_PATH` para um executável Chromium existente, em vez de transferir um. A partir da raiz do repositório, compile ambas as aplicações fora dos diretórios de saída do código-fonte e, em seguida, execute:

```shell
npm --prefix 3-Data-Visualization/13-meaningful-visualizations/starter run build -- --outDir ../../artifacts/starter-dist
npm --prefix 3-Data-Visualization/13-meaningful-visualizations/solution run build -- --outDir ../../artifacts/solution-dist
npm --prefix 3-Data-Visualization/13-meaningful-visualizations/solution run test:browser
```

O teste inicia um servidor apenas de loopback, bloqueia pedidos externos do navegador e verifica nós/ligações, animação, redimensionamento e desmontagem, guarda capturas de ecrã em `3-Data-Visualization/artifacts`, e fecha o navegador e o servidor. Instale as dependências em ambos os diretórios da aplicação antes de compilar; o Playwright é uma dependência de desenvolvimento apenas da solução.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->