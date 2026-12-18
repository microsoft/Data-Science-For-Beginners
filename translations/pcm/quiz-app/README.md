# Kwizi

Na kwizi wey dem dey do before and afta lecture for data science curriculum wey dey https://aka.ms/datascience-beginners

## How to add translated quiz set

Add quiz translation by create matching quiz structures inside di `src/assets/translations` folders. Di original quizzes dey inside `src/assets/translations/en`. Dem divide di quizzes into different groups. Make sure say di numbering match di correct quiz section. Dis curriculum get 40 quizzes altogether, and di count start from 0.

Afta you don edit di translations, edit di index.js file for di translation folder to import all di files according to di conventions for `en`.

Edit di `index.js` file wey dey inside `src/assets/translations` so you fit import di new translated files.

Den, edit di dropdown for `App.vue` for dis app to add your language. Make di localized abbreviation match di folder name for your language.

Finally, edit all di quiz links for di translated lessons, if dem dey, make dem include dis localization as query parameter: for example, `?loc=fr`.



## Project setup

Make una use Node.js 22.22.2+ (22.x), 24.15.0+ (24.x), or 26+ plus npm.
Dem run the shared delivery checks with Node.js 22.24.0.
Run dese commands from `quiz-app`:

```sh
npm ci
```

### Compile and hot-reload am for development

```sh
npm run serve
```

Open di address wey Vite print, normally `http://localhost:5173`.

### Compile and minify am for production

```sh
npm run build
```

### Check files for lint errors

```sh
npm run lint
```

To fix errors automatically, run `npm run lint -- --fix`.

### Run regression tests

```sh
npm test
npm audit
```

Tests dey check all 40 English quiz IDs and answer keys, plus every question get
wrong-answer/try-again/completion behavior, how to recover from invalid IDs, language selection,
Questions dey move forward based on each quiz own
data, no be question count wey dem hard-code. When quiz finish, answer buttons no dey show.

### Customize configuration

Di app dey use Vue 3, Vue Router 4, vue-i18n 11, and Vite. See di
[Vite configuration reference](https://vite.dev/config/). Vue CLI and Babel no
need again. Quiz data still dey for `src/assets/translations`; dem dey show
as plain text, no be say dem compile am as vue-i18n message templates.

Di default public base na `/`. If na subpath deployment, run
`npm run build -- --base=/quizzes/` (or `npm run serve -- --base=/quizzes/`
for local development). Router history and asset URLs dey use dat same base.
Set di host make e serve `index.html` for history routes like `/quiz/0`;
if na subpath deployment, make dat fallback apply to di subpath too.
`public/staticwebapp.config.json` dey provide di root deployment own Azure Static
Web Apps history fallback; dem exclude assets, so missing files go return 404.
If na subpath deployment, change di host fallback make e be `/quizzes/index.html`.
Di old `routes.json` configuration no dey use.
Deploy `dist`, no be di source folder. Di tracked `dist` files dey generate again
with `npm run build`; build am again after dependency or source changes.

`?loc=en`, `?loc=es`, and di partial wey don dey already `?loc=fr` translation still dey
dey supported. Locale parameters wey no sabi or wey repeat go fall back to English.
Home and quiz links go keep di locale wey dem select.
Quiz IDs wey no valid go show recovery link instead of empty quiz card.

From inside the repository root, `npm run test:browser` e dey build isolated production
copies for `/` and `/quizzes/`, e dey test direct loads and reloads for Chromium, then
e check the Docsify sidebar and local images. E dey remove its build copies and
e stop its local server even if e fail; e no dey replace tracked `dist` files.
The Docsify part need access to the pinned CDN assets inside `index.html`.

Credits: Tank you to di original version of dis quiz app: https://github.com/arpan45/simple-quiz-vue

## How to deploy am to Azure

Azure deployment no compulsory; the curriculum and local quizzes no require any
paid cloud resource. First, check the plan wey dem select, permissions and costs.

Follow di current [Azure Static Web Apps quickstart](https://learn.microsoft.com/azure/static-web-apps/getting-started)
to connect repository wey you dey control. Use dis app build settings:

| Wetin to set | Valyu |
| --- | --- |
| Where app dey | `quiz-app` |
| Where API dey | Leave am empty; this quiz app no get API |
| Where output dey | `dist` |
| Command to build am | `npm run build` |

Check the workflow wey dem generate for your deployment, instead of copying one old
workflow template. Keep deployment credentials inside GitHub Actions secrets, no ever put dem
inside source files or notebook outputs. Use the supported Node.js version wey dem describe
for top and install dependencies with `npm ci`.

Di build dey copy `public/staticwebapp.config.json` go inside `dist`. Check di current
[configuration reference](https://learn.microsoft.com/azure/static-web-apps/configuration)
for navigation fallback and subpath deployments. After dem deploy am, open and
reload one direct quiz URL like `/quiz/0?loc=en`; confirm say asset URLs wey no dey
dey return 404 instead of di HTML entry point.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->