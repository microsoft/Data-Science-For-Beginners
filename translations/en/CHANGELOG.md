# Changelog

This changelog records learner-facing changes to the English curriculum and
the checks used to maintain it. Start with the newest entry if you are
returning to the course.

For a route through the lessons, use the [study guide](study_guide.md).
For reproducible commands and the limits of each check, use
[VALIDATION.md](VALIDATION.md). An unreleased entry is not a claim that the
changes have already been merged or deployed.

## Unreleased

Course and setup questions now use the
[dedicated Discord channel](https://aka.ms/foundry/discord).
Reproducible bugs and feature requests remain in GitHub Issues, and security
reports remain private as described in `SECURITY.md`.

These Studio follow-up corrections and validation notes were not included in
the merged refresh below.

### Studio follow-up

- **PDF layout**: Added side margins and kept headings with their following
  content to improve readability in the exported course.
- **Studio sign-in guidance**: Added full-browser sign-in guidance and checks
  that Studio uses the approved account rather than assuming it shares CLI
  identity.
- **Serving validation evidence**: A corrected live follow-up confirmed valid
  and malformed requests through both the SDK and authenticated HTTPS, with
  scoped cleanup verified. Studio UI evidence remains separate from these
  live-serving checks and the offline error-handling regressions.
- **Studio data upload**: Corrected the CSV-only instructions for the current
  Table (mltable) wizard. Upload only the prepared training folder containing
  the CSV and its `MLTable` reading instructions; keep holdout data local.
- **Classification target schema**: The preparation helper now explicitly
  converts `DEATH_EVENT` to an integer in the MLTable instructions. Studio
  rejected inferred decimal labels even though their values were 0 and 1.
  The correction preserves the CSV bytes and held-out split; existing assets
  need a new version rather than overwritten backing files. Studio confirmed
  the corrected Integer target. The walkthrough also reselects updated assets
  and rechecks validation folds after changing the data selection.
- **Studio job limits**: Documented the interface's 15-minute minimum trial
  timeout and its separate stacking control. The SDK's five-minute trials and
  explicit disabling of both ensemble methods are a different profile;
  neither search timeouts nor a zero-minimum cluster guarantee a spending cap.
- **Studio result inspection**: Replaced navigation-only evidence with a
  completed browser-submitted experiment, confusion-matrix interpretation,
  MLflow runtime inspection and model registration. The advanced deployment
  instructions now distinguish Entra/custom-scoring support from availability
  of an exact curated environment version; an unlisted version requires the
  explicit SDK fallback, not an unreviewed newer runtime.
- **Studio serving evidence**: Verified the Studio-trained model through SDK
  and authenticated HTTPS with valid and malformed requests. The browser's
  Test panel instead displayed a network error; the walkthrough records this
  unresolved UI path without claiming that service checks prove browser
  inference or suggesting weaker authentication.

## 2026-12-11

The English refresh was merged in
[#877](https://github.com/microsoft/Data-Science-For-Beginners/pull/877).
It keeps the existing 20-lesson structure and classical Azure Machine Learning
track while updating examples, explanations and validation.

Translations and generated translation sections are outside this refresh.
Existing learner exercises remain exercises: intentional TODOs are not filled
in merely to make automated checks pass.

### Added

- **A beginner study guide**: A ten-week route, lesson checkpoints, progressive
  Python examples, practice explanations and optional follow-on Microsoft
  beginner courses.
- **Explicit validation coverage**: Inventories distinguish runnable
  references, exercise setups, empty starters and separate R/cloud paths.
  Notebook execution uses fresh kernels and writes results outside the
  checkout.
- **Regression checks**: Tests cover introductory scripts, local SQL fixtures,
  statistics, pandas preparation, R calculations, charts, quizzes, browser
  routes, graph behavior, PDF delivery and offline Azure SDK contracts.
- **Markdown and workflow quality gates**: English-only checks cover document
  structure and local references. PR checks also verify workflow contracts,
  workflow syntax and browser cleanup on failure.
- **Real spreadsheet-engine checks**: Disposable workbook copies are
  recalculated and their charts rendered in a Linux CI profile; changed-input
  cases detect stale formula results and chart series.
- **Opt-in NoSQL validation**: A separate Cosmos SDK profile and runner check
  the lesson's imports, queries and rejection cases. PRs run only the offline
  fixture/isolation checks; live testing requires an authorized dedicated
  target and explicit cleanup ownership.
- **Reproducible profiles**: Linux and Windows checks cover Python 3.12, 3.13
  and the exact 3.13.5 teaching baseline, with a separate pandas 3
  compatibility check. The older exact baseline is not a recommendation to
  avoid current security patches.

### Changed

- **Classical Azure ML lessons**: Replaced the obsolete SDK v1 workflow with
  SDK v2 clients, versioned data inputs, bounded AutoML jobs and authenticated
  endpoint contracts. Kept cloud permissions, quota, runtime limits and
  cleanup explicit.
- **Learning guidance**: Updated setup, troubleshooting and teacher
  instructions, including the absence of a checked-in Dev Container,
  current quiz development behavior and the network needs of Docsify.
- **Tool and service context**: Distinguished historical resources and
  retired services from supported learning paths. Related generative-AI
  material is an optional continuation, not a replacement for classical ML.
- **Maintainer guidance**: Updated `AGENTS.md` to describe the actual
  environments, English-only boundaries, source inventories and validation
  responsibilities.

### Fixed

- **Analysis and preparation**: Corrected statistical explanations, SQL
  examples, pandas aggregation/imputation behavior, calendar handling and
  paths that depended on the terminal's starting directory. Mean imputation
  now correctly explains per-column means and entirely missing columns.
- **Interpretation of data**: Distinguished species counts from population
  density, Near Threatened from threatened categories, association from
  causation and text sentiment from evidence about a person's mental state.
- **Visualization and quizzes**: Corrected reference graph connections,
  chart interpretation and ambiguous or incorrect English answer keys while
  preserving quiz identifiers and the intentional starter state.
- **Delivery**: Replaced deprecated Static Web Apps routing configuration,
  rebuilt the tracked quiz output and strengthened PDF/link checks.
- **Source inventory**: Excluded generated `artifacts` directories so local
  validation output is not mistaken for curriculum source.
- **Serving contracts**: Added a model-signature-aware scoring adapter,
  structured invalid-request responses, verified model-artifact metadata
  and bounded Azure operation waits. Live evidence remains separate from
  the offline error-handling regressions.

### Security baseline and consolidation

- **Security prerequisite**: This work includes the earlier security update
  in [#876](https://github.com/microsoft/Data-Science-For-Beginners/pull/876),
  including the `css-what` override. That update is a prerequisite, not a new
  security fix introduced by this changelog.
- **Markdown dependency safety**: Scoped the validator's math dependency to
  patched KaTeX 0.18.2 and added regression checks for inherited trust
  settings, without changing the existing frontend compatibility profile.
- **One refresh PR**: Selected complementary improvements from
  [#878](https://github.com/microsoft/Data-Science-For-Beginners/pull/878)
  were incorporated into #877. The duplicate was closed with its branch and
  history preserved.
- **Contributor fixes retained**: The useful intent of
  [#840](https://github.com/microsoft/Data-Science-For-Beginners/pull/840)
  by @kmsudhir and
  [#842](https://github.com/microsoft/Data-Science-For-Beginners/pull/842) /
  [#843](https://github.com/microsoft/Data-Science-For-Beginners/pull/843)
  by @aman7052 is covered by the consolidated refresh, including the
  column-wise mean explanation. These PRs were closed as superseded after
  review and confirmation, with their branches preserved.

### Validation boundaries

- **Local checks and live services are different**: A passing build or
  offline SDK test does not establish Azure permissions, model registration,
  deployed inference or the current Studio interface.
- **Spreadsheet and browser behavior need execution**: Workbook structure is
  not proof of recalculation, and a successful blank browser page is not
  proof that the course routes and interactions work.
- **Evidence belongs to a revision**: Record exact commands, software
  versions, results and unresolved checks for the tested commit. Use the
  PR's current evidence rather than treating an older green run as proof
  for later edits.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->