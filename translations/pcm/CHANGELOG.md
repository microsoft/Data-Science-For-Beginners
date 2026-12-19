# Changelog

Dis changelog dey record changes wey learners go see for English curriculum and
checks wey dem dey use maintain am. If you dey come back to di course, start from di
newest entry.

If you want route wey go pass through di lessons, use di [study guide](study_guide.md).
For commands wey people fit repeat and di limits of each check, use
[VALIDATION.md](VALIDATION.md). Entry wey never release no mean say di
changes don already merge or deploy.

## Never release

Questions about di course and setup now dey use di
[special Discord channel](https://aka.ms/foundry/discord).
Report bugs wey people fit repeat and feature requests for GitHub Issues still, while security
reports still dey private as dem describe for `SECURITY.md`.

Dem no include these Studio follow-up corrections and validation notes inside
di merged refresh wey dey below.

### Studio follow-up

- **PDF layout**: Dem add side margins and make headings stay together wit di content wey follow dem
  to make di exported course easier to read.
- **Studio sign-in guidance**: Dem add full-browser sign-in guidance and checks
  wey confirm say Studio dey use di approved account, instead of assuming say e share CLI
  identity.
- **Serving validation evidence**: Correct live follow-up confirm valid
  and malformed requests through both SDK and authenticated HTTPS, and dem verify scoped cleanup. Studio UI evidence dey separate from these
  live-serving checks and offline error-handling regression tests.
  Studio UI evidence dey separate from these live-serving checks and offline error-handling regression tests.
- **Studio data upload**: Dem correct di CSV-only instructions for di current
  Table (mltable) wizard. Upload only di prepared training folder wey get
  di CSV and im `MLTable` reading instructions; leave holdout data for local machine.
- **Classification target schema**: Di preparation helper now clearly
  convert am `DEATH_EVENT` to integer for di MLTable instructions. Studio
  reject decimal labels wey e infer, even though di values na 0 and 1.
  Di correction keep di CSV bytes and held-out split as dem be; existing assets
  need new version instead of overwriting di backing files. Studio confirm
  di corrected Integer target. Di walkthrough also select updated assets again
  and check validation folds again after changing di data selection.
- **Studio job limits**: Dem document di interface 15-minute minimum trial
  timeout and separate stacking control. SDK five-minute trials and
  clear disabling of both ensemble methods na different profile;
  search timeouts or cluster wey get zero minimum no guarantee spending cap.
- **Studio result inspection**: Dem replace navigation-only evidence wit
  experiment wey browser submit don complete, confusion-matrix interpretation,
  MLflow runtime inspection and model registration. Di advanced deployment
  instructions now separate Entra/custom-scoring support from whether
  exact curated environment version dey available; if version no dey listed, e need di
  clear SDK fallback, no be newer runtime wey nobody review.
- **Studio serving evidence**: Dem verify di Studio-trained model through SDK
  and authenticated HTTPS wit valid and malformed requests. Di browser
  Test panel show network error instead; di walkthrough record dis UI path wey never resolve
  without claiming say service checks prove browser
  inference or recommending weaker authentication.

## 2026-12-11

Dem merge di English refresh for
[#877](https://github.com/microsoft/Data-Science-For-Beginners/pull/877).
E keep di existing 20-lesson structure and classical Azure Machine Learning
track, while e update examples, explanations and validation.

Translations and generated translation sections no dey part of dis refresh.
Existing learner exercises still be exercises: dem no fill intentional TODOs
just to make automated checks pass.

### Dem add

- **Beginner study guide**: Ten-week route, lesson checkpoints, progressive
  Python examples, practice explanations and optional follow-up Microsoft
  beginner courses.
- **Clear validation coverage**: Inventories distinguish references wey fit run,
  exercise setups, empty starters and separate R/cloud paths.
  Notebook execution dey use fresh kernels and write results outside di
  checkout.
- **Regression checks**: Tests cover introductory scripts, local SQL fixtures,
  statistics, pandas preparation, R calculations, charts, quizzes, browser
  routes, graph behavior, PDF delivery and offline Azure SDK contracts.
- **Markdown and workflow quality gates**: English-only checks cover document
  structure and local references. PR checks also verify workflow contracts,
  workflow syntax and browser cleanup if failure happen.
- **Real spreadsheet-engine checks**: Dem recalculate disposable workbook copies and
  render their charts for Linux CI profile; cases wey change input detect stale formula results and chart series.
  Opt-in NoSQL validation
- **Separate Cosmos SDK profile and runner check**: di lesson imports, queries and rejection cases. PRs run only offline
  fixture
  isolation checks; live testing need authorized dedicated/target and clear person wey dey responsible for cleanup.
  Profiles wey people fit repeat
- **Linux and Windows checks cover Python 3.12, 3.13**: and di exact 3.13.5 teaching baseline, plus separate pandas 3
  compatibility check. Di older exact baseline no be recommendation to
  avoid current security patches.
  Changed

### Classical Azure ML lessons

- **Dem replace di outdated SDK v1 workflow wit**: SDK v2 clients, versioned data inputs, AutoML jobs wey get limits, and authenticated
  endpoint contracts. Dem make cloud permissions, quota, runtime limits and
  cleanup clear.
  Learning guidance
- **Dem update setup, troubleshooting and teacher**: instructions, including say Dev Container no dey checked in,
  how current quiz development work and di network needs of Docsify.
  Tool and service context
- **Dem separate historical resources and**: retired services from learning paths wey still dey supported. Related generative-AI
  material na optional continuation, no be replacement for classical ML.
  Maintainer guidance
- **Dem update**: to describe di real `AGENTS.md` environments, English-only boundaries, source inventories and validation
  responsibilities.
  Dem fix

### Analysis and preparation

- **Dem correct statistical explanations, SQL**: examples, pandas aggregation
  imputation behavior, calendar handling and/paths wey depend on where terminal start from. Mean imputation
  now explain correctly say e use mean for each column and wetin happen to columns wey empty completely.
  Interpretation of data
- **Dem separate species counts from population**: density, Near Threatened from threatened categories, association from
  causation, and text sentiment from evidence about person mental state.
  Visualization and quizzes
- **Dem correct reference graph connections,**: chart interpretation and English answer keys wey get ambiguity or mistake, while
  dem preserve quiz identifiers and di intentional starter state.
  Delivery
- **Dem replace deprecated Static Web Apps routing configuration,**: rebuild di quiz output wey dem track and strengthen PDF
  link checks./Source inventory
- **Dem exclude generated**: directories so local `artifacts` validation output no go look like curriculum source by mistake.
  Serving contracts
- **Dem add scoring adapter wey understand model signature,**: structured responses for invalid requests, verified model-artifact metadata
  and Azure operation waits wey get limits. Live evidence still dey separate from
  offline error-handling regression tests.
  Security baseline and consolidation

### Security prerequisite

- **Dis work include di earlier security update**: inside
  including di [#876](https://github.com/microsoft/Data-Science-For-Beginners/pull/876),
  override. Dat update na prerequisite, no be new `css-what` security fix wey dis changelog introduce.
  Markdown dependency safety
- **Dem limit validator math dependency to**: patched KaTeX 0.18.2 and add regression checks for inherited trust
  settings, without changing di existing frontend compatibility profile.
  One refresh PR
- **Dem select improvements wey complement each other from**: dem include am inside
  [#878](https://github.com/microsoft/Data-Science-For-Beginners/pull/878)
  877. Dem close di duplicate and preserve im branch and #history.
  Contributor fixes wey dem keep
- **Di useful idea behind**: by @kmsudhir and
  [#840](https://github.com/microsoft/Data-Science-For-Beginners/pull/840)
  by @aman7052 dey covered by di combined refresh, including di
  [#842](https://github.com/microsoft/Data-Science-For-Beginners/pull/842) /
  [#843](https://github.com/microsoft/Data-Science-For-Beginners/pull/843)
  explanation of mean for each column. Dem close these PRs as superseded after
  review and confirmation, and preserve their branches.
  Validation boundaries

### Local checks and live services no be di same

- **Build wey pass or**: offline SDK test no prove Azure permissions, model registration,
  deployed inference or di current Studio interface.
  Spreadsheet and browser behavior need execution
- **Workbook structure**: no prove say recalculation happen, and successful blank browser page no
  prove say course routes and interactions dey work.
  Evidence belong to one revision
- **Record exact commands, software**: versions, results and checks wey never resolve for di commit wey dem test. Use di
  PR current evidence instead of treating old green run as proof
  for later edits.
  For

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->