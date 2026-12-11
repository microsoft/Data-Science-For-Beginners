# Validating the English course

The course includes runnable reference examples, deliberately incomplete student
exercises, and activities requiring a browser, spreadsheet, R, or Azure account.
These need different checks. A successful Python import or JavaScript build does
not prove that every lesson works.

Follow [INSTALLATION.md](INSTALLATION.md) first. Use an isolated Python environment
and the checked-in dependency profile. The local profile is separate from the
[Azure Machine Learning SDK profile](5-Data-Science-In-Cloud/19-Azure/requirements.txt).
The cloud track remains classical tabular machine learning in Azure ML Studio
and SDK v2, not a migration to another AI platform.

## English-only scope

`scripts/english-manifest.json` identifies the English lesson and delivery
sources. `scripts/python-assets.json` classifies notebooks by role and execution
requirements. Include the authored English quiz catalog beneath
`quiz-app/src/assets/translations/en`; exclude every non-English catalog,
root/nested translation tree, and `translated_images`.
Generated `artifacts` directories are excluded so local validation output is
not counted as curriculum source.

Do not fill student TODOs just to obtain a passing run. Do not repair the
deliberately flawed HTML form in the preparation assignment as if it were the
reference solution. Do not modify generated translation sections in root files.
When adding an English asset, update its inventory and acceptance checks.

## Local Python samples

From the repository root:

```console
python -m pip install -r requirements.txt
python -m pip check
python -m unittest discover -s scripts -p "test_*.py" -v
```

The example tests launch scripts from the repository root, their own directory,
and an unrelated directory; they check meaningful results and six actual PNG
files. They also cover redirected Windows output and the bird workflow's
interactive/noninteractive modes. Generated files stay in a temporary directory.

The pinned profile was resolved on Windows/Python 3.13; Windows-only dependencies
are marked accordingly. CI installs it into fresh Linux and Windows environments
for the exact CPython 3.13.5 teaching baseline and the current 3.12/3.13 maintenance
releases. The older baseline is not a security-update recommendation; see
[INSTALLATION.md](INSTALLATION.md). Record the actual interpreter version and
result of each job instead of inferring compatibility from a different local run.
`requirements.in` documents direct dependency ranges; maintainers should resolve
and test changes deliberately rather than unpinning the whole environment to fix
one package. This teaching profile pins pandas 2.3. A separate Linux/CPython 3.13.5
compatibility job upgrades only pandas to the current 3.x release and runs the
same checks without changing the teaching lockfile. Report that job's actual
pandas version and result separately.

## Fresh-kernel notebooks

First validate structure and report each asset's role:

```console
python scripts/validate_notebooks.py
```

Execute the reviewed local Python reference notebooks:

```console
python scripts/validate_notebooks.py --execute --output-dir <absolute-directory-outside-the-repository>
```

Use `--only <path-fragment>` for a focused rerun. The runner uses this interpreter's
kernel, not an arbitrary user-installed Jupyter kernel. It copies supporting
assets to a temporary directory, runs from each notebook's declared location,
limits cell runtime, and writes executed notebooks plus `notebook-results.json`
outside the checkout. It never writes execution outputs into lesson sources.

Unexpected errors fail the run. The data-preparation lesson's deliberate
teaching exception is identified by cell and exception type; it is not permission
to allow all errors. Installation/shell cells are rejected in the local execution
path. Install dependencies before running analysis.

Report **passed**, **failed**, **blocked**, **intentional exercise**, or
**structural pass** accurately. A structural pass is not execution evidence.
Cloud and R notebook entries remain blocked in the Python runner until their
separate gates are performed. `--require-all` returns failure if a reference
entry is still blocked; the usual local command deliberately tests only its
declared local scope.

## Charts, R, databases and assignments

After running a plotting notebook, inspect its charts as well as its exit status:
units, labels, aggregation, legends, sparse-group warnings and conclusions must
match the data. A nonempty image alone cannot establish that a chart is correct.

Follow the [English R guide](3-Data-Visualization/R/README.md) in a real R
environment. Python results and historical images do not validate R code. Run
install-free examples with `Rscript --vanilla`, then inspect generated plots.

Validate SQL examples against fresh local fixtures and the supplied airport
database, including expected join counts. Spreadsheet exercises require a real
spreadsheet application or compatible calculation engine; ZIP integrity does
not establish correct formulas or charts. Do not enable workbook macros merely
to inspect a formula lesson. Follow each assignment's rubric for open-ended
analysis rather than requiring identical learner conclusions.

## English quizzes, website and PDF

Install root and quiz dependencies from their respective lockfiles:

```console
npm ci
npm --prefix quiz-app ci
npm --prefix quiz-app test
npm --prefix quiz-app run build
npm run test:pdf
npm run convert
```

Use the English validation commands listed in the root `package.json` for
catalog, local-link, and browser checks. Run lesson 13's lint/build and graph
behavior checks in its starter/solution directories. A starter with no edges
before its exercise is completed is intentional; a reference solution assigning
an edge to the wrong character is not.

Browser acceptance includes the first and last English quizzes, invalid IDs,
scoring/completion, direct reload, and the documented deployment base. Website
checks include navigation and representative local images. Preserve non-English
behavior without editing its generated content.

PDF acceptance must check the full set of 20 chapters, representative text and
images, and link destinations, not only a `%PDF-` signature. Links in a distributed
PDF must not expose a developer's local checkout path. Generated PDFs and isolated
test builds are not source changes; do not commit them. The existing tracked
`quiz-app/dist` is a deliberate exception: regenerate it from the final source
with `npm --prefix quiz-app run build`, never copy a bundle from another branch.

## Azure Machine Learning live gate

Run the [lesson 19 offline tests](5-Data-Science-In-Cloud/19-Azure/README.md)
before requesting a cloud job. They construct real SDK entities without network
access and validate the source schema, deterministic split and scoring payload.
They do **not** prove Azure permissions, training, model registration or inference.

For live acceptance, explicitly choose the subscription, workspace/resource
group and region, then verify permissions, quota, SKU availability and a budget.
Use a unique, tagged test run; minimum training nodes zero, maximum one; bounded
AutoML trials and runtime; optional short-lived authenticated HTTPS inference.
Never reuse someone else's endpoint or weaken organization policies to make a
test pass.

Record source and derived hashes, data/model/environment versions, parent/child
job IDs, finite evaluation metrics, scoring response shape and expected malformed
input behavior. Predictions are not guaranteed labels or clinical advice. Test
the current Studio flow separately from SDK orchestration.

Cancel unfinished jobs, remove only the test resources that were authorized,
and verify cleanup. Storage, images and logs may continue billing after compute
stops. Delete a whole resource group only if it was explicitly dedicated to this
run and its deletion was approved. A spending target is not an enforced Azure
billing cap.

## Completion evidence

Record interpreter/Node/R/browser/SDK versions, exact commands, results, meaningful
assertions and remaining blockers in the pull request or validation report.
Do not commit credentials, private package URLs, subscription-specific setup,
executed notebook noise, or generated datasets/models.

All 20 lessons must have a reviewed practice outcome and explicit validation
status. Unavailable R, spreadsheet, Studio or live-cloud checks remain visible
blockers to a course-wide “fully working” claim, even when local CI passes.
