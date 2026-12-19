# Quizzes

These quizzes are the pre- and post-lecture quizzes for the data science curriculum at https://aka.ms/datascience-beginners
## Adding a translated quiz set

Add a quiz translation by creating matching quiz structures in the `src/assets/translations` folders. The canonical quizzes are in `src/assets/translations/en`. The quizzes are broken into several groupings. Make sure to align the numbering with the proper quiz section. There are 40 quizzes total in this curriculum, with the count starting at 0.

After editing the translations, edit the index.js file in the translation folder to import all the files following the conventions in `en`.

Edit the `index.js` file in `src/assets/translations` to import the new translated files.

Then, edit the dropdown in `App.vue` in this app to add your language. Match the localized abbreviation to the folder name for your language.

Finally, edit all the quiz links in the translated lessons, if they exist, to include this localization as a query parameter: `?loc=fr` for example.



## Project setup

Use Node.js 22.22.2+ (22.x), 24.15.0+ (24.x), or 26+ and npm.
The shared delivery checks were run with Node.js 22.24.0.
Run these commands from `quiz-app`:

```sh
npm ci
```

### Compiles and hot-reloads for development

```sh
npm run serve
```

Open the address printed by Vite, normally `http://localhost:5173`.

### Compiles and minifies for production

```sh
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

Tests validate all 40 English quiz IDs and answer keys, every question's
wrong-answer/retry/completion behavior, invalid-ID recovery, locale selection,
route reuse and deployment bases. Questions advance according to each quiz's
data, not a hard-coded question count. Completion hides the answer buttons.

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
`public/staticwebapp.config.json` supplies the root deployment's Azure Static
Web Apps history fallback; assets are excluded so missing files return 404.
For a subpath deployment, change the host fallback to `/quizzes/index.html`.
The deprecated `routes.json` configuration is not used.
Deploy `dist`, not the source folder. The tracked `dist` files are regenerated
with `npm run build`; rebuild after dependency or source changes.

`?loc=en`, `?loc=es`, and the existing partial `?loc=fr` translation remain
supported. Unknown or repeated locale parameters fall back to English.
Home and quiz links preserve the selected locale.
Invalid quiz IDs show a recovery link instead of an empty quiz card.

From the repository root, `npm run test:browser` builds isolated production
copies for `/` and `/quizzes/`, tests direct loads and reloads in Chromium, then
checks the Docsify sidebar and local images. It removes its build copies and
stops its local server even on failure; it never replaces tracked `dist` files.
The Docsify part requires access to the pinned CDN assets in `index.html`.

Credits: Thanks to the original version of this quiz app: https://github.com/arpan45/simple-quiz-vue

## Deploying to Azure

Azure deployment is optional; the curriculum and local quizzes do not require a
paid cloud resource. Review the selected plan, permissions and costs first.

Follow the current [Azure Static Web Apps quickstart](https://learn.microsoft.com/azure/static-web-apps/getting-started)
to connect a repository you control. Use these build settings for this app:

| Setting | Value |
| --- | --- |
| App location | `quiz-app` |
| API location | Leave empty; this quiz app has no API |
| Output location | `dist` |
| Build command | `npm run build` |

Review the workflow generated for your deployment rather than copying an old
workflow template. Keep deployment credentials in GitHub Actions secrets, never
in source files or notebook outputs. Use the supported Node.js version described
above and install dependencies with `npm ci`.

The build copies `public/staticwebapp.config.json` into `dist`. See the current
[configuration reference](https://learn.microsoft.com/azure/static-web-apps/configuration)
for navigation fallback and subpath deployments. After deployment, open and
reload a direct quiz URL such as `/quiz/0?loc=en`; confirm that missing asset URLs
return 404 rather than the HTML entry point.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->