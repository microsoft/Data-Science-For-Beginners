# How to validate the English course

The course get reference examples wey fit run, student
exercises wey dem leave incomplete on purpose, and activities wey need browser, spreadsheet, R, or Azure account.
Dem need different checks. If Python import or JavaScript build work
e no prove say every lesson dey work.

Follow [INSTALLATION.md](INSTALLATION.md) first. Use one separate Python environment
and the dependency profile wey dey inside the repo. The local profile different from the
[Azure Machine Learning SDK profile](../../5-Data-Science-In-Cloud/19-Azure/requirements.txt).
The cloud track still focus on classical tabular machine learning for Azure ML Studio
and SDK v2; e no be migration go another AI platform.

## English-only scope

`scripts/english-manifest.json` identify the English lesson and delivery
sources. `scripts/python-assets.json` classify notebooks by role and wetin dem need to run. Put the English quiz catalog wey dem write under
; leave out every non-English catalog,
`quiz-app/src/assets/translations/en`root
and/nested translation tree, and `translated_images`.
Generated `artifacts` directories no dey included, so local validation output no go count as curriculum source.
No be curriculum source.

No fill student TODOs just to make one run pass. No fix the
HTML form wey dem break on purpose for the preparation assignment as if e be the
reference solution. No change generated translation sections for root files.
When you add English asset, update its inventory and acceptance checks.

## Local Python samples

From the repository root:

```console
python -m pip install -r requirements.txt
python -m pip check
python -m unittest discover -s scripts -p "test_*.py" -v
```

The example tests run scripts from repository root, their own directory,
and one unrelated directory; dem check meaningful results and six actual PNG
files. Dem also check redirected Windows output and the bird workflow's
interactive/and noninteractive modes. Generated files dey inside temporary directory.

Dem resolve the pinned profile on Windows/Python 3.13; dependencies wey only work for Windows
get marked as such. CI install am for fresh Linux and Windows environments
for the exact CPython 3.13.5 teaching baseline and the current 3.12/to 3.13 maintenance
releases. The older baseline no be advice to use for security updates; see
[INSTALLATION.md](INSTALLATION.md). Write down the actual interpreter version and
result for every job instead of guessing compatibility from another local run.
`requirements.in` document direct dependency ranges; maintainers suppose resolve
and test changes carefully instead of removing all version pins to fix
one package. This teaching profile pin pandas 2.3. One separate Linux/CPython 3.13.5
compatibility job upgrade only pandas to the current 3.x release and run the
same checks without changing the teaching lockfile. Report that job's actual
pandas version and result separately.

## Fresh-kernel notebooks

First check the structure and report the role of each asset:

```console
python scripts/validate_notebooks.py
```

Run the reviewed local Python reference notebooks:

```console
python scripts/validate_notebooks.py --execute --output-dir <absolute-directory-outside-the-repository>
```

Use `--only <path-fragment>` for one focused rerun. The runner use this interpreter's
kernel, no be any Jupyter kernel wey user install anyhow. E copy supporting
assets go temporary directory, run from the location wey each notebook declare,
limit cell runtime, and write executed notebooks plus `notebook-results.json`
outside the checkout. E no ever write execution outputs inside lesson sources.

Unexpected errors go make the run fail. The deliberate teaching exception for the
data-preparation lesson dey identify by cell and exception type; e no mean say
all errors fit pass. Installation/shell cells no dey allowed for the local execution
path. Install dependencies before you run analysis.

Report **passed**, **failed**, **blocked**, **intentional exercise**, or
**structural pass** correctly. Structural pass no be proof say execution happen.
Cloud and R notebook entries go remain blocked inside the Python runner until dem pass their
separate gates. `--require-all` return failure if any reference
entry still dey blocked; the normal local command deliberately test only the
local scope wey dem declare.

## Charts, R, databases and assignments

After you run plotting notebook, check the charts and the exit status:
units, labels, aggregation, legends, sparse-group warnings and conclusions must
match the data. Image wey no empty by itself no prove say chart correct.

Follow the [English R guide](3-Data-Visualization/R/README.md) inside real R
environment. Python results and old images no validate R code. Run
examples wey no need installation with `Rscript --vanilla`, then check the plots wey dem generate.

Check SQL examples against fresh local fixtures and the supplied airport
database, including the join counts wey you expect. Spreadsheet exercises need real
spreadsheet application or compatible calculation engine; ZIP integrity no
prove say formulas or charts correct. No enable workbook macros just
to check a formula lesson. Follow each assignment rubric for open-ended
analysis instead of demanding say every learner reach the same conclusion.

### Spreadsheet recalculation and rendering

This repeatable spreadsheet gate need installed LibreOffice Calc and
Poppler tools (`pdftotext` and `pdftoppm`). E use throwaway copies of the
lesson 6 financial workbook and lesson 16 communication workbook:

```console
python -m unittest discover -s 2-Working-With-Data/tests -p "test_spreadsheets.py" -v
python 2-Working-With-Data/tests/validate_spreadsheets.py
```

The runner remove cached formula answers, ask Calc to calculate again, and check
gross-profit and average calculations. E change input values inside separate
copies to confirm say formulas and chart series update. E also render the
communication charts to PDF and PNG and check the chart labels wey we expect.
Reports and throwaway workbooks go inside
`2-Working-With-Data/tests/artifacts/spreadsheets-<run-id>`; source workbook
hashes must remain the same.

If engine no dey, e return exit code 2 and e dey **blocked**, no be passed. Headless
Calc pass prove compatible calculation and rendering, no be Microsoft
Excel UI behavior. Record separate Excel walkthrough for entering formulas,
changing chart data and seeing the values and labels wey result.

### Cosmos DB for NoSQL

The optional Cosmos profile dey separate from the local Python environment:

```console
python -m pip install -r 2-Working-With-Data/tests/requirements-cosmos.txt
python -m unittest discover -s 2-Working-With-Data/tests -p "test_cosmos.py" -v
```

Those unit tests check fixtures, endpoint restrictions, who own cleanup and
error handling without connecting to service. Dem no prove say
Emulator or Azure account dey work.

For existing local Emulator, set `COSMOS_KEY` privately and trust its
certificate through `COSMOS_CA_BUNDLE` when e necessary. No disable TLS
verification. The default endpoint na `https://localhost:8081/`:

```console
python 2-Working-With-Data/tests/validate_cosmos.py --run --report <artifact-directory>/cosmos.json
```

Live Azure testing also need one dedicated account wey dem authorize clearly, one
`dsbeg-validate-*` account, one `dsbeg-validation-*` database, and `Persons` and
`Tweets` containers with partition key `/id`. Set those up through management
APIs, use data-plane permissions wey get minimum scope, and set `COSMOS_ENDPOINT`
privately to that account HTTPS endpoint. Replace the placeholders below
with the testing subscription and database wey dem verify:

```console
python 2-Working-With-Data/tests/validate_cosmos.py --run --allow-cloud --entra --subscription <subscription-id> --database <database-id> --report <artifact-directory>/cosmos.json
```

The runner check six people, four people wey be under 40, ten tweets and six
Microsoft matches wey case-sensitive. E need HTTP 409 for duplicate item
and HTTP 400 for malformed query, and e confirm say fixture files no
change. Reports no include credentials or raw provider error text.

The cloud helper no provision or delete the prepared account/database:
the resource-group owner wey get authorization must remove those test resources and confirm
cleanup, even if run fail. The local Emulator path remove only its own
temporary database. Missing dependencies or opt-in flags dey **blocked**, no be
passed. Live NoSQL SDK evidence no be Emulator UI evidence.

## English quizzes, website and PDF

Install root and quiz dependencies from their own lockfiles:

```console
npm ci
npm --prefix quiz-app ci
npm --prefix quiz-app test
npm --prefix quiz-app run build
npm run test:pdf
npm run convert
```

Use the English validation commands wey list for root `package.json` for
catalog, local-link, and browser checks. Run lesson 13 lint/build and graph
behavior checks inside its starter/solution directories. Starter wey no get edges
before dem finish the exercise na intentional; reference solution wey assign
edge to the wrong character no be intentional.

For Markdown changes, run:

```console
npm run test:markdown
npm run validate:markdown
```

The quality check use the English inventory and e also include root
`AGENTS.md`. E check heading structure, labelled and closed code fences,
table columns, spacing wey readable blocks need, empty links and local
targets/anchors. Generated translation blocks no dey included, and the reported source
line numbers no shift. Human review still need check the
meaning of explanation, accessible chart description or scientific
claim; linter no fit confirm say facts correct.

The introductory Python test suite also run the three reviewed examples
inside `study_guide.md` one by one and check their calculations and how dem behave with empty input
. E no run any shell commands wey person copy from Markdown anyhow.

Browser acceptance include the first and last English quizzes, invalid IDs,
scoring/completion, direct reload, and the deployment base wey documentation describe. Website
checks include navigation and some representative local images. Preserve non-English
behavior without changing its generated content.

PDF acceptance must check all 20 chapters, some representative text and
images, and link destinations, no be only `%PDF-` signature. Links inside distributed
PDF no suppose show developer local checkout path. Generated PDFs and separate
test builds no be source changes; no commit dem. The existing tracked
`quiz-app/dist` na deliberate exception: regenerate am from the final source
with `npm --prefix quiz-app run build`, no ever copy bundle from another branch.

## Azure Machine Learning live gate

Run the [lesson 19 offline tests](5-Data-Science-In-Cloud/19-Azure/README.md)
before you request cloud job. Dem create real SDK entities without network
access and validate the source schema, deterministic split and scoring payload.
Dem **no** prove Azure permissions, training, model registration or inference.

For live acceptance, choose subscription, workspace/resource
group and region clearly, then check permissions, quota, SKU availability and budget.
Use one unique test run wey get tag; minimum training nodes na zero, maximum na one; limit
AutoML trials and runtime; optional authenticated HTTPS inference wey no last long.
No ever reuse another person endpoint or weaken organization policies just to make
test pass.

Record source and derived hashes, data/model/environment versions, parent/child
job IDs, finite evaluation metrics, scoring response shape and expected malformed
input behavior. Predictions no be guaranteed labels or clinical advice. Test
the current Studio flow separately from SDK orchestration.

The lesson scoring adapter run inside reviewed, versioned remote environment,
no be the local SDK environment. Check both valid predictions and malformed
request against the adapter wey really dey deployed. Expected rejection na HTTP 400/422,
or HTTP 424 with model-error header wey identify 400/422. Authentication
failure, SDK parsing exception or HTTP 404 after teardown no be proof say
the input contract dey work. Capture the response before cleanup, and record the
exact scoring-source hash so later local fix no go look like live pass by mistake.

Cancel unfinished jobs, remove only test resources wey get authorization,
and confirm cleanup. Storage, images and logs fit still dey cost money after compute
stop. Delete whole resource group only if dem dedicate am clearly to this
run and approve the deletion. Spending target no be enforced Azure
billing cap.

## Pull request automation

The English curriculum workflow run for changes to English lessons, supporting
data, examples, delivery code and its own checks. Translation-only paths dey
excluded, but the English quiz catalog wey dem write dey included clearly.

The workflow check Markdown and local links, quizzes, browser behavior, graph
interactions, PDF delivery, Python samples and fresh-kernel notebooks. Separate
jobs test R and offline Azure SDK contracts. The SDK job install and
check the separate ML and Cosmos profiles and run Cosmos fixture and
isolation tests without authentication. One locked Linux/Python 3.13
job install the real spreadsheet engine and keep its recalculation and
rendering evidence, including reports from failed runs.

Workflow contract tests and actionlint wey checksum pin check the automation
itself. Actions use immutable revisions, checkout no save credentials,
and PR permissions dey read-only. Normal PR runs no get Azure
credentials and no create cloud resources wey cost money. Live Azure and authenticated
portal walkthroughs still dey as acceptance gates wey need separate authorization.

## Completion evidence

Record interpreter/Node/R/browser/SDK versions, exact commands, results, meaningful
assertions and blockers wey remain inside pull request or validation report.
No commit credentials, private package URLs, subscription-specific setup,
executed notebook noise, or generated datasets/models.

All 20 lessons must get reviewed practice outcome and clear validation
status. R, spreadsheet, Studio or live-cloud checks wey no dey available still remain visible
blockers to claim say the whole course dey “fully working”, even if local CI pass.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->