# Dangerous Liaisons project to visualize data

Use one Node.js release wey repository-wide profile support dey for [INSTALLATION.md](../../../INSTALLATION.md), wey still meet this app engine requirement. npm dey inside Node.js. Run these commands from this `starter` directory.

## Set up di project

```shell
npm ci
```

### E dey compile and reload quick for development

```shell
npm run serve
```

### E dey compile and make di files smaller for production

```shell
npm run build
```

### E dey check code with ESLint

```shell
npm run lint
```

### Customize di configuration

See di [Vite configuration reference](https://vite.dev/config/).
Di development server dey listen only on localhost. E dey write production files inside `dist`.
Vue compatibility build dey make di lesson's `vue-d3-network` component work
without keeping di old Vue CLI dependency chain.

`createLinks()` in `src/components/Nodes.vue` no finish am on purpose: di starter dey show 15 character nodes wey stand alone until you implement am. Follow di [lesson algorithm wey dey preserve identity](../README.md); di reference solution get 176 links. See di [instructions for validating di solution](../solution/README.md#validate-the-graph) for dataset and browser checks wey both apps dey share.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->