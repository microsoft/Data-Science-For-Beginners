# AGENTS.md

## Project Overview

Data Science for Beginners na one complete 10-week, 20-lesson curriculum wey Microsoft Azure Cloud Advocates create. Dis repository na learning resource wey dey teach basic data science concepts through project-based lessons, including Jupyter notebooks, interactive quizzes, and hands-on assignments.

Use [study_guide.md](study_guide.md) for di learner journey,
[INSTALLATION.md](INSTALLATION.md) for environments wey dem support,
[VALIDATION.md](VALIDATION.md) for checks to confirm say e meet requirements, and
[CHANGELOG.md](CHANGELOG.md) for di history of di English refresh.

**Key Technologies:**

- **Jupyter Notebooks**: Na di main way to learn wey dey use Python 3
- **Python libraries**: pandas, numpy, matplotlib for data analysis and visualization
- **Vue.js 3 and Vite**: Quiz app (quiz-app folder)
- **Docsify**: To host documentation locally; CDN assets still need network access
- **Node.js/npm**: To manage packages for JavaScript components
- **Markdown**: All lesson content and documentation
- **R and SQL**: Separate R examples and exercises with relational data wey dey local
- **Azure Machine Learning SDK v2**: Classical tabular machine learning; e need separate Python environment and validation with live service

**Architecture:**

- Repo wey get plenty language translations for learning
- Dem arrange am into lesson modules (1-Introduction through 6-Data-Science-In-Wild)
- Each lesson get README, notebooks, assignments, and quizzes
- Vue.js quiz app wey stand by itself for before-lesson/after-lesson assessments
- You fit use GitHub Codespaces after you follow the setup wey dem document; no Dev Container configuration dey checked in

## Wetin E Cover and Safety

For work on English curriculum, change the sources wey people write, no be the ones wey system generate
translations. `scripts/english-manifest.json` e define the list of source files.
E include `quiz-app/src/assets/translations/en` as clear exception to
the rule wey exclude translation directory.

- Keep all oda translation trees, localized notebooks and generated
  CO-OP TRANSLATOR blocks for root documents.
- Keep the order of the 20 lessons, quiz identifiers and learner TODOs we put there on purpose.
  No change exercise to completed solution just to make test pass green.
- Keep classical Azure Machine Learning for lessons 18-19. Related Foundry or
  generative-AI curricula na optional extra, no be replacement platforms.
- Keep credentials, account-specific setup, datasets wey test generate,
  model downloads and notebook outputs wey don run out of commits.
- Use only Azure resources wey dem authorize clear-clear. Choose the account,
  subscription, region and who own the resource before any live test; no
  make authentication, policies or shared resource settings weaker just to make am pass.

## Setup Commands

### Repository Setup

```bash
# Clone the repository (if not already cloned)
git clone https://github.com/microsoft/Data-Science-For-Beginners.git
cd Data-Science-For-Beginners
```

### Python Environment Setup

Di local teaching profile dey support Python 3.12 and 3.13. CI sef dey check di
exact CPython 3.13.5 baseline; na old target for reproducibility, e no be
recommendation make una avoid later security patches. No mix di local and Azure
ML dependency profiles.

For PowerShell, you fit use environment without changing activation policy:

```powershell
python -m venv venv
.\venv\Scripts\python.exe -m pip install -r requirements.txt
.\venv\Scripts\python.exe -m pip check
```

For oda shells, follow di activation instructions wey dey for `INSTALLATION.md`.
Commands wey dey below dey assume say di environment wey you intend don activate; if no be so, use am
full interpreter path. Take `requirements.in` as di direct-dependency
specification and `requirements.txt` as di resolved profile. Test dependency
changes instead of replacing pinned versions wit unbounded `latest` installs.

### Quiz Application Setup

```bash
# Navigate to quiz app
cd quiz-app

# Restore the checked-in dependency versions
npm ci

# Start development server
npm run serve

# Build for production
npm run build

# Run automated quiz checks
npm test

# Run lint checks
npm run lint
```

Use Node.js release wey meet di project's `engines` field. Di Vite
development URL dey usually `http://localhost:5173`; use di address wey server print
by di server if di port dey occupied.

### Docsify Documentation Server

```bash
# Install Docsify globally
npm install -g docsify-cli

# Serve documentation locally
docsify serve

# Documentation will be available at localhost:3000
```

### Visualization Projects Setup

For visualization projects like meaningful-visualizations (lesson 13):

```powershell
# Navigate to starter or solution folder
cd 3-Data-Visualization\13-meaningful-visualizations\starter

# Restore dependencies
npm ci

# Start development server
npm run serve

# Build for production
npm run build

# Lint files
npm run lint
```

Lesson 13 dey use Vue compatibility build on purpose for im current graph
component. Make you keep `vue` and `@vue/compat` versions wey match, then run graph behavior
tests after you change dependency or component.

## Development Workflow

### Working with Jupyter Notebooks

1. Start Jupyter for inside the repository root folder: `jupyter notebook`
2. Go the lesson folder wey you want
3. Open `.ipynb` files wey you go use work through the exercises
4. Follow the working directory and supporting-data paths wey the notebook specify
5. Plenty notebooks dey use pandas, numpy, and matplotlib - make sure say you don install dem

### Lesson Structure

Each lesson dey usually contain:

- `README.md` - Main lesson content with theory and examples
- `notebook.ipynb` - Hands-on Jupyter notebook exercises
- `assignment.ipynb` or `assignment.md` - Practice assignments
- `solution/` folder - Solution notebooks and code
- `images/` folder - Supporting visual materials

### Quiz Application Development

- Vue.js 3 application wey get Vite hot-reload during development
- Quizzes dey store for `quiz-app/src/assets/translations/`
- Each language get im own translation folder (en, fr, es, etc.)
- Quiz numbering dey start from 0 and go reach 39 (40 quizzes altogether)

### Adding Translations

- Translations dey go inside `translations/` folder wey dey root of repository
- Each language get complete lesson structure wey follow the English one
- The Co-op Translator configuration wey dem check in dey under
  `.github/PULL_REQUEST_TEMPLATE/co-op-translator.yml`, no be workflow wey dey active
  Make sure say you confirm the maintainers’ translation process before you generate content again
- Changes to translation na separate task: read dat language own `AGENTS.md`
  and keep the generated structure as e be. No include dem for an English-only
  update.

## Testing Instructions

### Quiz Application Testing

```bash
cd quiz-app

# Run lint checks
npm run lint

# Check quiz catalog, scoring and routing behavior
npm test

# Test build process
npm run build

# Manual testing: Start dev server and verify quiz functionality
npm run serve
```

### Notebook Testing

- Run `python scripts\validate_notebooks.py --execute --output-dir <absolute-artifact-directory>` from the repository root; make sure say di output directory dey outside di checkout
- Keep di English asset inventory inside `scripts/python-assets.json` wey dey now
- Preserve learner TODOs wey dem put there intentionally and teaching exceptions wey dem declare narrowly
- Check say data files dey accessible and dem generate outputs correctly
- Check say visualizations dey render well
- Run `python -m unittest discover -s scripts -p "test_*.py"` for introductory examples and runner safeguards
- Check R, spreadsheet, browser and live Azure paths one by one; see `VALIDATION.md`
- Di local notebook runner report say assets for separate profiles dey blocked instead
  of running paid services. When e succeed for ordinary local scope, e no mean say
  Use `--require-all` only when all required profiles dey
  available.

### Spreadsheet and Database Testing

Run di local database and spreadsheet helper regressions from di repository
root:

```console
python -m unittest discover -s 2-Working-With-Data/tests -v
python 2-Working-With-Data/tests/validate_spreadsheets.py
```

Di second command need LibreOffice Calc and Poppler. E dey recalculate
temporary workbook copies and render di charts; if engines no dey, dem go block am,
no be say e pass. Di English workflow dey run this gate for one Linux profile and keep
im evidence. Excel UI walkthrough na separate check.

Cosmos validation na only when person choose am, and e separate from the local Python profile. Im
helper no dey provision an Azure account. Check the identity wey dem select and
the dedicated test target first, use access wey get the smallest necessary scope, and assign clear
ownership for cleanup. No run paid cloud tests or portal sign-in flows from
ordinary pull-request jobs.

Offline SDK job dey install and check both ML and Cosmos profiles, and den
e run dia contract and isolation tests without authentication. Live ML serving
dey use the lesson scoring adapter for one reviewed, versioned remote environment;
the local SDK profile no be that serving runtime. Record the actual valid and
malformed HTTP responses before cleanup, no be only client-side exceptions.

### Documentation Testing

Lati root folder wey dey repository:

```console
npm ci
npm run test:english
npm run validate:english
npm run test:markdown
npm run validate:markdown
npm run test:pdf
```

Dis checks dey use the English inventory, dey preserve generated translation blocks
and dey check local targets and anchors. Markdown checks still cover the root
`AGENTS.md`.
Dem no dey prove say every external URL or hosted service dey
available. Check the rendered learner-facing document after major layout or content changes.

Use `npm run test:browser` for di real website/quiz flow, no be just one blank
browser page. Lesson 13 get separate graph browser tests. Where e make sense,
use `PUPPETEER_EXECUTABLE_PATH` or
`PLAYWRIGHT_CHROMIUM_EXECUTABLE_PATH` to select one supported browser wey don install.
Make e sandbox stay enabled, and stop only processes wey di test create.

### Automation wey dey handle Pull Request

`.github/workflows/english-curriculum-validation.yml` na di main
workflow for acceptance across different runtimes. `.github/workflows/curriculum-build-validation.yml`
and `.github/workflows/codeql.yml` dey provide extra build/security checks.
Expand existing jobs where e practical instead of repeating checks wey cost plenty.

- Make normal pull-request checks easy to reproduce, without privileged access and without
  Azure credentials or paid provisioning.
- Lock third-party action versions the way the repository already dey do am.
  No run pull-request code with privileged `pull_request_target`
  token.
- Upload useful failure diagnostics without credentials or private setup
  details. If dem skip or block a runtime, e no mean say the runtime pass.
- Add regression tests wey directly relate to the change when you dey fix behavior. Report the
  actual revision wey dem test, environment and command result.

### Code Quality Checks

```bash
# Vue.js projects (quiz-app and visualization projects)
cd quiz-app  # or visualization project folder
npm run lint

# Python notebooks use the fresh-kernel runner and targeted assertions above.
# Imports or syntax checks alone are not execution evidence.
```

## Code Style Guidelines

### Python (Jupyter Notebooks)

- Follow PEP 8 style guidelines for Python code
- Use clear variable names wey explain di data wey you dey analyze
- Add markdown cells with explanations before code cells
- Make code cells dey focus on one concept or operation
- Use pandas for data manipulation, matplotlib for visualization
- Common import pattern:
  ```python
  import pandas as pd
  import numpy as np
  import matplotlib.pyplot as plt
  ```

### JavaScript/Vue.js

- Follow di existing Vue.js 3 component patterns and best practices
- ESLint configuration wey dey inside `quiz-app/eslint.config.js`
- Use Vue single-file components (.vue files)
- Maintain di component-based architecture
- Run `npm run lint` before you commit changes

### Markdown Documentation

- Use clear hierarchy for headings (# ## ### and so on)
- Add code blocks wey get language labels
- Add alt text for images
- Link to related lessons and resources
- Keep line lengths reasonable so e easy to read
- Define new technical terms, explain why an example matter, and connect am
  to the concept wey come before. Use clear, encouraging language instead of promises
  say accuracy or results go sure.
- For new learning guides, introduce sections before lists or code. Build code
  examples from small foundation, add one idea at a time, then show one reusable
  operation; explain the output and mistakes wey people fit make.
- Keep useful heading anchors. Label pseudocode and historical material
  clearly, and align table rows with their column definitions.
- Update `study_guide.md` and `CHANGELOG.md` when change affect the learner
  route or learning experience wey dem support.

### File Organization

- Lesson content dey inside numbered folders (01-defining-data-science, etc.)
- Solutions dey for dedicated `solution/` subfolders
- Translations dey mirror English structure for `translations/` folder
- Keep data files for `data/` or lesson-specific folders

## Build and Deployment

### Quiz Application Deployment

```bash
cd quiz-app

# Build production version
npm run build

# Output is in dist/ folder
# Deploy dist/ folder to static hosting (Azure Static Web Apps, Netlify, etc.)
```

### Azure Static Web Apps Deployment

Di quiz-app fit deploy to Azure Static Web Apps:

1. Make Azure Static Web App resource
2. Connect am to GitHub repository
3. Set build settings:
   - App location: `quiz-app`
   - Output location: `dist`
4. Set up the hosting workflow separately and verify say deployed deep link dey work

Di validation workflows no dey configure production hosting by demself.
Use `public/staticwebapp.config.json`; wey dem don deprecate `routes.json` no be di
konfigureshon wey dem support. Di existing wey dem dey track `quiz-app/dist` na intentional
exception to di rule for generated output: rebuild am from final source changes,
no ever copy one hashed bundle from another branch.

### Documentation Site

```bash
# Build PDF from Docsify (optional)
npm run convert

# Docsify documentation is served directly from markdown files
# No build step required for deployment
# Deploy repository to static hosting with Docsify
```

### GitHub Codespaces

- Dis repository no get dev container configuration
- Follow `INSTALLATION.md` for di Codespaces environment wey dey available
- Open repository for Codespace through GitHub UI
- Install di Python and JavaScript dependencies wey dem pin explicitly

## Pull Request Guidelines

### Before Submitting

```bash
# For Vue.js changes in quiz-app
cd quiz-app
npm run lint
npm run build

# Test changes locally
npm run serve
```

### PR Title Format

- Use clear, descriptive titles
- Format: `[Component] Brief description`
- Examples:
  - `[Lesson 7] Fix Python notebook import error`
  - `[Quiz App] Add German translation`
  - `[Docs] Update README with new prerequisites`

### Required Checks

- Make sure all code dey run without errors
- Check say reference notebooks and declared exercise setup cells dey execute;
  keep intentional exercises and narrowly declared teaching exceptions
- Confirm Vue.js apps build successfully
- Check say documentation links dey work
- Test quiz application if dem modify am
- Verify unrelated/generated translations remain unchanged
- Check relevant R, database, spreadsheet, browser and cloud gates separately;
  document unavailable checks instead of claiming say one green local run
  prove say the entire course dey work

### Contribution Guidelines

- Follow di existing code style and patterns
- Add explanatory comments for complex logic
- Update relevant documentation
- Test changes across different lesson modules if e apply
- Review di CONTRIBUTING.md file

## Additional Notes

### Common Libraries Used

- **pandas**: Data manipulation and analysis
- **numpy**: Numerical computing
- **matplotlib**: Data visualization and plotting
- **seaborn**: Statistical data visualization (some lessons)
- **scikit-learn**: Machine learning (advanced lessons)

### Working with Data Files

- Data files dey for `data/` folder or lesson-specific directories
- Most notebooks dey expect data files for relative paths
- CSV files na di main data format
- Some lessons dey use JSON for non-relational data examples

### Multilingual Support

- 40+ language translations wey follow Co-op Translator guidance for repository
- Co-op Translator YAML na template/reference wey dey for
  `.github/PULL_REQUEST_TEMPLATE/`; e no dey run from dat directory
- Translations dey inside `translations/` folder wey get language codes
- Quiz translations wey dey inside `quiz-app/src/assets/translations/`

### Development Environment Options

1. **Development for your local machine**: Install Python, Jupyter, and Node.js for your local machine
2. **GitHub Codespaces**: Development wey dey run for browser, with the course setup wey dem specify
3. **Custom containers**: Environments wey contributors manage; no Dev Container configuration dey provided
4. **Other notebook hosts**: Optional environments wey need their own dependency and execution checks

### Lesson Content Guidelines

- Each lesson dey standalone but e dey build on previous concepts
- Pre-lesson quizzes dey test prior knowledge
- Post-lesson quizzes dey reinforce wetin you don learn
- Assignments dey provide hands-on practice
- Sketchnotes dey provide visual summaries

### Troubleshooting Common Issues

**Jupyter Kernel Issues:**

```bash
# Ensure correct kernel is installed
python -m ipykernel install --user --name=datascience
```

**npm Install Failures:**

```bash
# Verify the cache and restore the checked-in dependency versions
npm cache verify
npm ci
```

**Import Errors in Notebooks:**

- Check say dem don install all the libraries wey dem need
- Use Python 3.12 or 3.13 for the local course profile; Azure ML get separate dependency profile
- Make sure say virtual environment dey active

**Docsify Not Loading:**

- Confirm say you dey serve from repository root
- Check say `index.html` dey
- Make sure say network access dey okay (port 3000)

### Performance Considerations

- Large datasets fit take time to load for notebooks
- Visualization rendering fit slow for complex plots
- Vue.js dev server dey enable hot-reload for quick iteration
- Production builds dey optimized and minified

### Security Notes

- No sensitive data or credentials suppose enter commit
- Make una prefer the documented keyless Azure authentication path. No put
  account identities, credentials, private package sources or connection
  strings inside examples, screenshots, notebook outputs or public reports.
- Lessons wey concern Azure fit need Azure account credentials
- Make dependencies dey updated for security patches

## Contributing to Translations

- Follow the translation process wey maintainers dey use; no start or change
  automatic translation as part of refresh wey concern English only
- We welcome manual corrections to make translation accurate
- Follow the folder arrangement wey translation don already dey use
- Change quiz links make dem include language parameter: `?loc=fr`
- Test translated lessons to make sure say dem display well

## Related Resources

- Main curriculum: https://aka.ms/datascience-beginners
- Microsoft Learn: https://learn.microsoft.com/training/
- Student Hub: https://learn.microsoft.com/training/student-hub/
- Special Discord channel: https://aka.ms/foundry/discord
- Other Microsoft curricula: ML for Beginners, AI for Beginners, Web Dev for Beginners

## Project Maintenance

- Regular updates dey to keep content current
- Community contributions dey welcome
- Issues dey tracked for GitHub
- PRs dey reviewed by curriculum maintainers
- Monthly content reviews and updates

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->