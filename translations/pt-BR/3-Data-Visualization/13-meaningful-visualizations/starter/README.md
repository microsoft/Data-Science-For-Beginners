# Projeto de visualização de dados de Ligações Perigosas

Use uma versão compatível do Node.js do perfil de todo o repositório em [INSTALLATION.md](../../../INSTALLATION.md), que também atende ao requisito de engine deste aplicativo. O npm está incluído no Node.js. Execute os comandos a seguir neste `starter` diretório.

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

### Personalizar configuração

Consulte a [referência de configuração do Vite](https://vite.dev/config/).
O servidor de desenvolvimento escuta apenas em localhost. Os arquivos de produção são gravados em `dist`.
A compilação de compatibilidade do Vue mantém o componente `vue-d3-network` da lição funcionando
sem manter a cadeia de dependências obsoleta do Vue CLI.

`createLinks()` in `src/components/Nodes.vue` está intencionalmente inacabado: o projeto inicial exibe 15 nós de caracteres isolados até que você o implemente. Siga o [algoritmo da lição que preserva a identidade](../README.md); a solução de referência tem 176 links. Consulte as [instruções de validação da solução](../solution/README.md#validate-the-graph) para verificações do conjunto de dados e do navegador compartilhadas pelos dois aplicativos.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->