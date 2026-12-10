# Projeto de visualização de dados de Ligações Perigosas

Para começar, instale o npm e o Node.js **20.19+ or 22.12+**. Instale as dependências (`npm ci`) e, em seguida, execute o projeto localmente (`npm run serve`).

## Configuração do projeto
```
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

### Verifica o código com o ESLint
```
npm run lint
```

### Personalizar a configuração
Consulte a [referência de configuração do Vite](https://vite.dev/config/).
O servidor de desenvolvimento escuta apenas no localhost. Os ficheiros de produção são escritos em `dist`.
A compilação de compatibilidade do Vue mantém o componente `vue-d3-network` da lição a funcionar
sem manter a cadeia de dependências obsoleta do Vue CLI.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->