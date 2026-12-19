# Dangerous Liaisons data visualization project

Use a supported Node.js release from the repository-wide profile in [INSTALLATION.md](../../../INSTALLATION.md), which also meets this app's engine requirement. npm is included with Node.js. Run the following commands from this `solution` directory.

## Project setup

```shell
npm ci
```

### Compiles and hot-reloads for development

```shell
npm run serve
```

### Compiles and minifies for production

```shell
npm run build
```

### Checks code with ESLint

```shell
npm run lint
```

### Customize configuration

See the [Vite configuration reference](https://vite.dev/config/).
The development server listens on localhost only. Production files are written to `dist`.
Vue's compatibility build keeps the lesson's `vue-d3-network` component working
without retaining the obsolete Vue CLI dependency chain.

### Validate the graph

Run `npm test` here for identity checks on both datasets (176 letters and 15 characters, including letter 1) and rejection of unknown names. The starter's `createLinks()` remains an exercise. The D3 adapter copies nodes and links into nonreactive simulation state so D3's coordinate updates do not repeatedly trigger Vue's input watchers; its tick callback refreshes the rendered graph and unmount stops the simulation.

For browser checks, prepare Playwright Chromium with your approved browser installation process. You can point `PLAYWRIGHT_CHROMIUM_EXECUTABLE_PATH` at an existing Chromium executable instead of downloading one. From the repository root, build both apps outside source output directories, then run:

```shell
npm --prefix 3-Data-Visualization/13-meaningful-visualizations/starter run build -- --outDir ../../artifacts/starter-dist
npm --prefix 3-Data-Visualization/13-meaningful-visualizations/solution run build -- --outDir ../../artifacts/solution-dist
npm --prefix 3-Data-Visualization/13-meaningful-visualizations/solution run test:browser
```

The test starts a loopback-only server, blocks external browser requests, checks nodes/links, animation, resizing and teardown, saves screenshots under `3-Data-Visualization/artifacts`, and closes the browser and server. Install dependencies in both app directories before building; Playwright is a development dependency of the solution only.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->