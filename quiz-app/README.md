# Quizzes

These quizzes are the pre- and post-lecture quizzes for the data science curriculum at https://aka.ms/datascience-beginners
## Adding a translated quiz set

Add a quiz translation by creating matching quiz structures in the `src/assets/translations` folders. The canonical quizzes are in `src/assets/translations/en`. The quizzes are broken into several groupings. Make sure to align the numbering with the proper quiz section. There are 40 quizzes total in this curriculum, with the count starting at 0.

After editing the translations, edit the index.js file in the translation folder to import all the files following the conventions in `en`.

Edit the `index.js` file in `src/assets/translations` to import the new translated files.

Then, edit the dropdown in `App.vue` in this app to add your language. Match the localized abbreviation to the folder name for your language.

Finally, edit all the quiz links in the translated lessons, if they exist, to include this localization as a query parameter: `?loc=fr` for example.



## Project setup

Use a supported Node.js version that satisfies `package.json` and the locked
dependencies, such as Node.js 22.24+ (22.x), 24.15+ (24.x), or 26+, and npm.
Run these commands from `quiz-app`:

```sh
npm ci
```

### Compiles and hot-reloads for development

```
npm run serve
```

Open the address printed by Vite, normally `http://localhost:5173`.

### Compiles and minifies for production

```
npm run build
```

### Lints files

```sh
npm run lint
```

For automatic fixes, run `npm run lint -- --fix`.

### Runs regression tests

```sh
npm test
npm audit
```

Tests cover quiz routing, locale selection, answer feedback, and completion.

### Customize configuration

The app uses Vue 3, Vue Router 4, vue-i18n 11, and Vite. See the
[Vite configuration reference](https://vite.dev/config/). Vue CLI and Babel are
no longer required. Quiz data remains in `src/assets/translations`; it is rendered
as plain text, not compiled as vue-i18n message templates.

The default public base is `/`. For a subpath deployment, run
`npm run build -- --base=/quizzes/` (or `npm run serve -- --base=/quizzes/`
for local development). Router history and asset URLs use that same base.
Configure the host to serve `index.html` for history routes such as `/quiz/0`;
for a subpath deployment, scope that fallback to the subpath as well.
Vite copies `public/staticwebapp.config.json` and the favicon to `dist`.
The configuration enables history-route fallback for Azure Static Web Apps;
other hosts need an equivalent fallback rule.
Deploy `dist`, not the source folder. The tracked `dist` files are regenerated
with `npm run build`; rebuild after dependency or source changes.

`?loc=en`, `?loc=es`, and the existing partial `?loc=fr` translation remain
supported. Unknown or repeated locale parameters fall back to English.
Home and quiz links preserve the selected locale.

Credits: Thanks to the original version of this quiz app: https://github.com/arpan45/simple-quiz-vue

## Deploying to Azure

The quiz app is a static site: it builds into HTML, JavaScript, and CSS files in
`dist`. You can practice locally first; creating Azure resources is optional and
requires an Azure subscription. Review the selected plan and any charges before
creating resources.

Follow the [current Vue deployment quickstart](https://learn.microsoft.com/azure/static-web-apps/deploy-vue)
for the portal screens and generated GitHub Actions workflow. Use your own fork
and the settings below rather than copying an old workflow or a deployment token.

1. **Build locally**: From `quiz-app`, run `npm ci`, `npm test`, and `npm run build`.
2. **Choose the repository**: In the Azure portal, create a Static Web App and connect your fork and intended branch.
3. **Set the build paths**: Set the app location to `quiz-app`, leave the API location empty, and set the output location to `dist`.
4. **Check the build runtime**: Ensure the workflow uses a Node.js version supported by this project's dependencies. If the hosted builder does not provide it, follow the [prebuilt-app instructions](https://learn.microsoft.com/azure/static-web-apps/build-configuration#skip-building-front-end-app) to build with `actions/setup-node`, upload `quiz-app/dist`, and set `skip_app_build: true`.
5. **Keep secrets private**: Let the portal create the deployment secret in your fork. Never paste its value into source files, screenshots, or issues.
6. **Check a direct quiz link**: After deployment, open `/quiz/0?loc=en` directly and refresh it, then check an answer and the Home link.

`public/staticwebapp.config.json` provides the fallback that serves `index.html`
when a learner opens a quiz route directly. Azure's older `routes.json` format
is deprecated; see the [current routing configuration](https://learn.microsoft.com/azure/static-web-apps/configuration).
The configuration must be present at the root of the deployed `dist` directory.

### Additional Resources
- [Azure Static Web Apps Documentation](https://learn.microsoft.com/azure/static-web-apps/getting-started)
- [GitHub Actions Documentation](https://docs.github.com/actions/use-cases-and-examples/deploying/deploying-to-azure-static-web-app)