# Dangerous Liaisons data visualization project

To get started, install npm and Node.js **20.19+ or 22.12+**. Install the dependencies (`npm ci`) and then run the project locally (`npm run serve`).

## Project setup
```
npm ci
```

### Compiles and hot-reloads for development
```
npm run serve
```

### Compiles and minifies for production
```
npm run build
```

### Checks code with ESLint
```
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
