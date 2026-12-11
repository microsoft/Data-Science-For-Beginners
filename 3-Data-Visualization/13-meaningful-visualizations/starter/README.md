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

`createLinks()` in `src/components/Nodes.vue` is intentionally unfinished: the starter displays 15 isolated character nodes until you implement it. Follow the [lesson's identity-safe algorithm](../README.md); the reference solution has 176 links. See the [solution validation instructions](../solution/README.md#validate-the-graph) for dataset and browser checks shared by both apps.
