# Projeto de visualização de dados Dangerous Liaisons

Utilize uma versão suportada do Node.js do perfil aplicável a todo o repositório em [INSTALLATION.md](../../../INSTALLATION.md), que também cumpre o requisito de versão do Node.js desta aplicação. O npm está incluído no Node.js. Execute os seguintes comandos a partir deste `starter` diretório.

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
O servidor de desenvolvimento escuta apenas em localhost. Os ficheiros de produção são escritos em `dist`.
A compilação de compatibilidade do Vue mantém o componente `vue-d3-network` da lição funcional
sem manter a cadeia obsoleta de dependências do Vue CLI.

`createLinks()` em `src/components/Nodes.vue` está intencionalmente por terminar: o projeto inicial apresenta 15 nós de caracteres isolados até o implementar. Siga o [algoritmo da lição que preserva a identidade](../README.md); a solução de referência tem 176 ligações. Consulte as [instruções de validação da solução](../solution/README.md#validate-the-graph) para as verificações do conjunto de dados e do navegador partilhadas por ambas as aplicações.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->