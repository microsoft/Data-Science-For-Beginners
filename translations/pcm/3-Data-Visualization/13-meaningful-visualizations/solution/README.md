# Dangerous Liaisons project wey dey show data

Use Node.js version wey dey supported for the repo-wide profile inside [INSTALLATION.md](../../../INSTALLATION.md), wey still meet this app engine requirement. npm dey come with Node.js. Run these commands from this `solution` directory.

## Set up project

```shell
npm ci
```

### Compile and reload by itself for development

```shell
npm run serve
```

### Compile and make file size smaller for production

```shell
npm run build
```

### Use ESLint check the code

```shell
npm run lint
```

### Change configuration as you like

See the [Vite configuration reference](https://vite.dev/config/).
The development server dey listen for localhost only. E dey write production files to `dist`.
Vue compatibility build dey make the lesson's `vue-d3-network` component work
without keeping the old Vue CLI dependency chain.

### Make sure say graph dey correct

Run `npm test` here to check identity for both datasets (176 letters and 15 characters, letter 1 join inside) and to reject names wey no sabi. The starter own `createLinks()` still be exercise. The D3 adapter dey copy nodes and links go inside nonreactive simulation state so D3 own coordinate updates no go repeatedly trigger Vue input watchers; im tick callback dey refresh the rendered graph and unmount dey stop the simulation.

For browser checks, use your approved browser installation process to prepare Playwright Chromium. You fit point `PLAYWRIGHT_CHROMIUM_EXECUTABLE_PATH` to one existing Chromium executable instead of downloading one. From the repository root, build both apps outside the source output directories, then run:

```shell
npm --prefix 3-Data-Visualization/13-meaningful-visualizations/starter run build -- --outDir ../../artifacts/starter-dist
npm --prefix 3-Data-Visualization/13-meaningful-visualizations/solution run build -- --outDir ../../artifacts/solution-dist
npm --prefix 3-Data-Visualization/13-meaningful-visualizations/solution run test:browser
```

Di test dey start server wey dey listen only for loopback, dey block external browser requests, dey check nodes/links, animation, resizing and teardown, dey save screenshots for `3-Data-Visualization/artifacts`, and e dey close di browser and server. Install dependencies for both app directories before you build; Playwright na development dependency for di solution only.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->