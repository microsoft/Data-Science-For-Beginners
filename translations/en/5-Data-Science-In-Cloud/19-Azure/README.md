# Data Science in the Cloud: Azure Machine Learning SDK v2

## Introduction

In lesson 18 you used Azure Machine Learning Studio to describe a training
experiment. Here you describe the same classical tabular classification task in
Python. The platform is still **Azure Machine Learning**, not a different AI
service.

Start locally: you can validate data and construct SDK objects without signing
in or spending money. Training and optional deployment are separate, explicitly
authorized steps. **Offline checks do not prove that a cloud job or endpoint
works.**

[Pre-lecture quiz](https://ff-quizzes.netlify.app/en/ds/quiz/36)

## Learning Objectives

You will connect the lifecycle's capture, analysis and maintenance stages to
versioned Azure ML assets. A version is a named snapshot that makes it possible
to identify which inputs produced a result.

By the end, you can prepare a leakage-aware split, describe a bounded AutoML
job, trace data/job/environment/model lineage, and explain how to test and
remove an optional authenticated managed endpoint.

## Concept Foundation

The target `DEATH_EVENT` means **death during follow-up among patients with heart
failure**. It does not mean a heart attack or the onset of heart failure. This
small historical dataset is for education, not diagnosis, triage or treatment.
Its varying follow-up periods and selected population limit generalization.

We omit `time` (follow-up duration) from predictors because it is not known at
the proposed baseline prediction time. Removing it does not turn this exercise
into a validated clinical model. See [lesson 18](../18-Low-Code/README.md) for
feature meanings, source attribution and the matching Studio settings.

```text
source CSV + checksum → fixed train/test split → versioned training data
                                            → AutoML parent/child jobs
                                            → resolved training environment
                                            → versioned MLflow model
                                            → optional HTTPS deployment
```

## 1. Prepare your local environment

Use the course Python environment for notebooks. Install the additional
[cloud profile](../../../../5-Data-Science-In-Cloud/19-Azure/requirements.txt) into an isolated environment, not the
environment that runs a production application. Python 3.10–3.13 meets these
client-package requirements; the remotely managed AutoML training environment
is a different environment.

The stable public releases checked on **11 December 2026** are
`azure-ai-ml==1.35.2` and `azure-identity==1.27.1`. “SDK v2” is the API generation;
the package's `1.x` version does **not** make it SDK v1. The retired
`azureml.core`/`azureml-sdk` path is not used. Do not copy its `AutoMLConfig`,
`AciWebservice` or `Model.deploy` examples into this notebook.

From `5-Data-Science-In-Cloud/19-Azure`:

```console
python -m pip install -r requirements.txt
python -m unittest discover -s . -p test_cloud_workflow.py -v
```

These tests build and serialize actual SDK entities with networking blocked.
They also reject malformed scoring inputs. They do not authenticate, submit
jobs or validate service permissions.

### Acquire and prepare the data

Download the [UCI Heart Failure Clinical Records ZIP](https://archive.ics.uci.edu/static/public/519/heart+failure+clinical+records.zip)
and extract `heart_failure_clinical_records_dataset.csv` into `artifacts/source`.
Alternatively, obtain the same bytes from the [course's Kaggle mirror](https://www.kaggle.com/andrewmvd/heart-failure-clinical-data).
Do not upload personal patient data. Source bytes were checked against this SHA-256:

```text
9c73cea7468ff5d517801ec050fe9993da5912fce4b56f296f8df3b38dd75912
```

The [preparation script](../../../../5-Data-Science-In-Cloud/19-Azure/cloud_workflow.py) checks this checksum, the 13 source
columns, finite numeric values, 299 rows and target counts (203 zeros, 96 ones).
A different download must be investigated, not silently accepted as version 1.

```console
python cloud_workflow.py artifacts/source/heart_failure_clinical_records_dataset.csv --output artifacts
```

It writes 239 training and 60 held-out rows, an `MLTable` file beside each CSV,
`request.json` and `data-manifest.json`. An MLTable describes how to read a table.
Each file explicitly converts `DEATH_EVENT` to an integer: CSV text does not
declare column types, and Studio rejects inferred decimal targets for
classification. This reading instruction does not rewrite the CSV values.
The SDK uploads the folder only when you explicitly register the data.

The split uses seed 42 within each target class, with 19 positive test cases.
Keep that test set out of model selection. Prepared CSVs contain 11 baseline
predictors plus the target; neither includes `time`.

### Open the notebooks

Run [the guided notebook](notebook.ipynb) from this lesson directory. It starts
with synthetic input solely to test the request format, not to simulate clinical
evidence. Run [the reference notebook](solution/notebook.ipynb) from `solution`;
it locates the parent helper and artifacts explicitly.

All reference cloud switches default to `False`. Leave them disabled until the
following gate is met. Do not use “Run all” after enabling cloud operations.

## 2. Authorize a small training run

Use an existing, explicitly approved Azure ML workspace. Agree its subscription,
resource group, region, administrator-approved permissions, CPU quota and
monetary budget before signing in. The notebook never creates a workspace or
assigns roles. Ask the administrator for only the required workspace data/job,
compute and (if needed) endpoint operations, not subscription-wide Owner access.

After authorization, authenticate using Azure CLI on your machine and select
the approved subscription. The reference uses `AzureCliCredential` so that it
uses that deliberate sign-in rather than trying unrelated credentials. Set
`AZURE_SUBSCRIPTION_ID`, `AZURE_RESOURCE_GROUP`, `AZUREML_WORKSPACE_NAME` and
`AZUREML_TRAINING_SKU` in your local shell. These identifiers are configuration,
not secrets; never put tokens or credentials in a notebook.

The SKU is a deliberate choice after checking regional availability, memory,
price and quota. A CPU size such as `Standard_DS3_v2` is an example, not a
promise of capacity or a fixed price.

| Setting | Course default | Why |
| --- | --- | --- |
| Training nodes | Minimum 0, maximum 1 | Scale down idle training compute. |
| Idle scale-down | 120 seconds | Avoid an always-on minimum node. |
| Trial concurrency | 1 | Bound simultaneous training. |
| AutoML timeout / trial timeout | 20 / 5 minutes | Bound the search; a useful model is not guaranteed. |
| Trials / validation folds | 3 / 3 | Small search with cross-validation on training data only. |
| Ensemble / explainability jobs | Disabled initially | Avoid additional work outside the main timeout. |
| Notebook compute instance | Not required | Orchestrate locally rather than rent another VM. |
| Online deployment | Off | Provisioned inference can bill even while idle. |

Timeouts are not a monetary cap: queue/provisioning, storage and cleanup can
extend elapsed time. The reference additionally cancels an unfinished training
job after a 30-minute local monitoring window. Monitor Cost Management and the
job in Studio; disconnecting the notebook does **not** cancel remote work.

## 3. Build, inspect and trace the job

The helper builds a job without sending it to Azure. Begin with a small object:

```python
from cloud_workflow import build_training_job
job = build_training_job("approved-compute", "azureml:heart-failure-baseline-train:1", "ds19-example")
```

The reference registers the prepared folder as an explicitly versioned MLTable,
then supplies the returned asset ID to this function. It uses classification,
`AUC_weighted` and three-fold cross-validation. AUC measures ranking across
thresholds; it is not a calibrated individual probability or clinical approval.
Inspect class-specific recall, confusion matrix and population limitations too.

After a **Completed** parent job, use Studio's **Models + child jobs** to inspect
the selected trial. Record its exact child job name and a finite primary metric
between 0 and 1. Do not select by looking at the held-out test results. The
reference deliberately asks you to review that child rather than introduce a
second local AutoML/MLflow runtime.

In **Outputs + logs**, verify the `outputs/mlflow-model` folder contains
`MLmodel`, the model signature and its `conda.yaml`. The notebook registers
that folder, not a guessed pickle, using an explicit model name and version.
It then downloads the registered model through the model asset API and checks
the feature signature, dependency-file location and file hashes without
unpickling the model. This also avoids `jobs.download()`, which internally calls
the unsupported child-job retrieval for some AutoML runs.
It checks the selected job is a completed child listed under this parent.
Some AutoML children can be listed through the SDK but cannot be retrieved with
`jobs.get(child_name)`. The reference uses the listing, not that unsupported
retrieval. If the listing omits the environment, copy the selected job's resolved
versioned **Environment** reference from Studio into `REVIEWED_ENVIRONMENT_ID`.
Do not substitute a guessed version or a `latest` label.

The reference looks up that exact environment version in its registry or the
current workspace; a well-formed but nonexistent ID is not sufficient.
It records the resolved environment ID and its provenance alongside data,
parent job, child job and model IDs in `lineage.json`. Preserve the environment
definition, generated training code and model dependency files with your run
evidence. The manually reviewed environment reference is not claimed to have
been inferred automatically from the SDK.

The reference refuses to overwrite an existing `lineage.json`. Before starting
another run, finish and verify cleanup, then preserve that receipt under its run
ID in your evidence directory. Never remove an unfinished receipt just to bypass
this check; it is how you find resources after a failed notebook session.

AutoML chooses its managed training environment; a locally pinned SDK does not
pin that remote runtime. Do not override it with an invented “latest” image.
For strict retraining reproducibility, review the exported training code and
resolved environment before building a separate command job.

## 4. Optional managed HTTPS inference and cleanup

The reference pairs a registered MLflow `python_function` model with an
[explicit scoring adapter](../../../../5-Data-Science-In-Cloud/19-Azure/scoring/score.py) and the resolved training
environment. For this AutoML example, use the matching Microsoft-curated
environment and verify that it supports the exported model and inference
server. Do not invent an image tag or install packages into an unreviewed
container build.

This is the documented custom-scoring route, not automatic no-code environment
generation. The adapter loads the verified model once, reads its feature names
from the model signature, validates requests and returns numeric class labels.
It does not install packages. Supplying a training environment alone does not
prove that an automatically generated inference container will start.

Check the [managed-endpoint quota reservation](https://learn.microsoft.com/azure/machine-learning/reference-managed-online-endpoints-vm-sku-list?view=azureml-api-2),
not just the core count of one VM. For SKUs subject to the 20% instance reserve,
one instance requires quota for two after rounding up. A four-core DS3_v2
therefore needed eight available family cores in validation, not six. Choose
an approved SKU that meets both runtime memory needs and the actual quota;
do not bypass this check or assume a smaller instance will always work.

The helper rechecks downloaded artifact hashes before deployment. Check the
model signature before sending the prepared `input_data` JSON. A generated
scoring script's `Inputs` envelope is a **different** contract.

With separately approved serving quota/budget, set `AZUREML_SERVING_SKU` and
enable deployment. The managed endpoint uses Microsoft Entra authentication
(`aad_token`), one instance and HTTPS. The invoking identity also needs the
appropriate endpoint scoring permission. Do not disable TLS verification or
print bearer tokens. The notebook verifies an HTTPS scoring URI, invokes the
specific deployment and checks one 0/1 result per input. It never promises
particular labels. Missing-column requests must fail validation; Azure may
return HTTP 400/422 directly, or HTTP 424 with a model-error header identifying
400/422. Authentication failures are not successful malformed-input tests.
When deployment fails, the helper attempts to save diagnostic logs locally
before cleanup. Keep these private. A container-startup failure needs runtime
diagnosis, not weaker authentication or an assumption that quota is the cause.

Use the held-out labels once to report accuracy and class-specific recall,
including the majority-class baseline and the small test size. Repeatedly
tuning to this test set would make it another validation set. Optional model
explanations incur extra work and explain the fitted model, not causation.

Run the reference's explicitly confirmed cleanup even after failures. It
deletes only the endpoint and training cluster with this run's unique names
and ownership tags. Endpoint deletion removes its deployments. Confirm deletion
and inspect Studio for running jobs, nodes and any separately created compute
instances. Model/data assets, uploaded blobs, registry images and logs may
remain and incur charges. Archiving an asset is not deletion of its stored
bytes. Delete a whole resource group only through a separately approved,
dedicated-resource cleanup process—not this notebook.

Azure ML [workspace soft deletion](https://learn.microsoft.com/azure/machine-learning/concept-soft-delete?view=azureml-api-2)
can retain metadata and reserve a deleted workspace's name for 14 days. Removing
a resource group does not imply immediate name reuse. For a separately
authorized disposable workspace, review permanent deletion **before** removing
its resource group; never purge an existing/shared workspace to bypass a name
conflict.

## Putting It Together

You now have two distinct kinds of evidence: local schema/API checks and,
only after authorized execution, live service results. Record them separately.
Keep the source hash, derived split hashes, exact asset/environment/job IDs,
metric, model signature, response shape and cleanup receipt together.

On 11 December 2026, isolated classic Azure ML checks completed data registration,
all three bounded AutoML trials, model registration and verification of five
downloaded model files. The explicit scoring adapter deployed on a DS2_v2
instance with the resolved Microsoft-curated environment and returned 60
numeric predictions through an authenticated HTTPS endpoint.

The held-out accuracy was **70%**, compared with a **68.3%** majority-class
baseline. Death-class recall was only **36.8%**; non-death-class recall was
**85.4%**. The training cross-validation AUC of **0.7738** is a different metric
on different rows. These small-cohort results are not clinical validation.

The first malformed-request check exposed an SDK error-parsing failure because
the adapter returned an error string instead of an object with a code and
message. After that correction, a bounded live follow-up verified both SDK
invocation and direct authenticated HTTPS. Each returned the same 60 predictions
for valid input. Missing-column and oversized-integer requests each returned
HTTP 424 with model status 400 and a structured `InvalidRequest` error. Here,
424 reports that the model rejected the input; these are expected rejection
checks, not successful predictions or authentication failures.

The follow-up reused the verified model and exact prebuilt environment without
retraining, and its scoring-source hash matched the published adapter. The
endpoint and dedicated workspace were removed, with resource-group absence
independently verified. Earlier container-startup and serving-quota failures
remain genuine historical failures, not expected negative tests.

A separate full-browser walkthrough subsequently created the versioned training
asset, completed a bounded Studio-submitted job and inspected its metrics,
confusion matrix, five MLflow files and runtime metadata. Its winning
VotingEnsemble was registered through Studio. Its cross-validation AUC was
**0.7644**; do not confuse that run with the SDK-trained model evaluated above.
See [lesson 18's walkthrough](../18-Low-Code/README.md#putting-it-together)
for the UI configuration and interpretation.

The advanced endpoint wizard exposed Entra authentication and custom scoring,
but its curated-environment selector did not list the model's resolved version.
The versioned registry page remained accessible. An approved SDK fallback
deployed that exact environment and the unchanged adapter with the
Studio-registered model. SDK invocation and authenticated HTTPS again returned
60 matching predictions, and both malformed-input cases returned HTTP 424 with
model status 400 and `InvalidRequest`.

For this Studio-trained model, held-out accuracy was **71.67%** against the
same **68.33%** baseline. Death-class recall was **26.32%** and non-death-class
recall was **92.68%**. The higher accuracy did not mean better recognition of
the death class. These results belong to the separate VotingEnsemble run,
not the earlier SDK-trained RandomForest. No held-out AUC was calculated from
the collected class labels.

The native Studio **Test** tab appeared once deployment completed. Its
user-triggered one-row request displayed **Failed to test model: Network Error**,
although that same request succeeded through authenticated HTTPS. Browser
inference is therefore not verified; service success does not erase the UI
failure. Do not silently switch runtimes, disable authentication or weaken
browser protections. Preserve scoped cleanup receipts for every run; final
cloud billing is not yet verified.

## Practice Time

Complete the [assignment](assignment.md). Without Azure access, submit the local
checks and a reviewed job specification, explicitly marking live steps blocked.
That is useful evidence, not a deployed-model claim.

Compare your explanation of classification and evaluation with Microsoft's
[ML for Beginners classification lessons](https://github.com/microsoft/ML-For-Beginners/tree/main/4-Classification).
This supplemental classical-ML material does not replace the Azure ML platform.

If you later want to build generative-AI applications, Microsoft's
[Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners)
is an optional, separate learning path. Its models and application workflows are
not substitutions for this lesson's classical Azure ML SDK v2 experiment.

## Solution Walkthrough

The [reference notebook](solution/notebook.ipynb) separates preparation, training,
selection/registration, deployment and cleanup. Read the explanatory cell
before enabling each stage. The helper is shared with the guided notebook, so
their payload schema and safe job settings cannot drift independently.

Expected local results are 239/60 train/test rows, no target/follow-up columns
in requests, and passing offline tests. Live winners, metrics and prediction
labels depend on the run; failures and unavailable quota must be reported.

## Knowledge Check

1. Why does excluding `time` reduce prediction-time leakage without proving clinical validity?
2. Which costs can remain after a zero-minimum training cluster becomes idle?

## Chapter Recap

You connected a data contract to a bounded, versioned AutoML workflow and learned
where local evidence stops. Next, lesson 20 explores how to question evidence
in real-world applications.

[Post-lecture quiz](https://ff-quizzes.netlify.app/en/ds/quiz/37)

## Sources and version review

Reviewed 11 December 2026:

- [Azure ML release history](https://github.com/Azure/azure-sdk-for-python/blob/main/sdk/ml/azure-ai-ml/CHANGELOG.md) and [Azure Identity release history](https://github.com/Azure/azure-sdk-for-python/blob/main/sdk/identity/azure-identity/CHANGELOG.md): current stable client pins above; unreleased entries are not install targets.
- [PyYAML releases](https://github.com/yaml/pyyaml/releases): the pinned parser reads exported model metadata with `safe_load`; the profile is not a full transitive lockfile.
- [Configure AutoML with SDK v2](https://learn.microsoft.com/azure/machine-learning/how-to-configure-auto-train?view=azureml-api-2): MLTable, classification and limits.
- [Official tabular AutoML example](https://github.com/Azure/azureml-examples/tree/main/sdk/python/jobs/automl-standalone-jobs/automl-classification-task-bankmarketing): child jobs and generated artifacts; its dataset differs from ours.
- [MLflow managed endpoint guide](https://learn.microsoft.com/azure/machine-learning/how-to-deploy-mlflow-models-online-endpoints?view=azureml-api-2): registered models, no-code and explicit custom scoring, and `input_data`.
- [Endpoint authentication](https://learn.microsoft.com/azure/machine-learning/how-to-authenticate-online-endpoint?view=azureml-api-2) and [workspace permissions](https://learn.microsoft.com/azure/machine-learning/how-to-assign-roles?view=azureml-api-2).
- [SDK v1 support notice](https://learn.microsoft.com/previous-versions/azure/machine-learning/how-to-deploy-azure-container-instance?view=azureml-api-1): support ended 30 June 2026; this does not assert that every existing v1 job stopped running.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->