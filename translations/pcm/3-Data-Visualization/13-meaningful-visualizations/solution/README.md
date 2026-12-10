# Dangerous Liaisons project wey dey show data

To start, install npm and Node.js **20.19+ or 22.12+**. Install the packages (`npm ci`), then run the project for your local use (`npm run serve`).

## Set up project
```
npm ci
```

### Compile and reload by itself for development
```
npm run serve
```

### Compile and make file size smaller for production
```
npm run build
```

### Use ESLint check the code
```
npm run lint
```

### Change configuration as you like
See the [Vite configuration reference](https://vite.dev/config/).
The development server dey listen for localhost only. E dey write production files to `dist`.
Vue compatibility build dey make the lesson's `vue-d3-network` component work
without keeping the old Vue CLI dependency chain.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->