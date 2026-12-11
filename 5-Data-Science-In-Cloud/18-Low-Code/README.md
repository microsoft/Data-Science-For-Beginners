# Data Science in the Cloud: the Low-Code/No-Code way

## Introduction

You have practiced capturing, analyzing and communicating data. Now use those
same decisions in **Azure Machine Learning Studio** to configure a classical
tabular AutoML experiment. AutoML tries algorithms and settings; you still
decide whether the data, target and evaluation are appropriate.

The local preparation can be completed without an Azure account. Training and
optional deployment use paid resources and require explicit authorization.
The workspace home, AutoML entry point and new-job wizard have been checked
live; this is **not a completed UI-only training and deployment test**. UI labels
may vary; use the linked official guides and record differences rather than
guessing through a paid operation.

[Pre-lecture quiz](https://ff-quizzes.netlify.app/en/ds/quiz/34)

## Learning Objectives

You will describe a classification problem, inspect a versioned data asset,
configure a small AutoML search and interpret its validation results. These
skills transfer to lesson 19's Python SDK v2 workflow on the same platform.

You will also learn to separate training from optional inference and to keep a
cleanup record. A successful interface action is not evidence that a model is
safe or useful for its proposed population.

## Concept Foundation

An **experiment** groups related training jobs. A **job** is a particular run,
and its **child jobs** are the trials that test different models. A **data
asset** names a dataset and version so you can trace the inputs later.

Our example uses the historical Heart Failure Clinical Records dataset.
`DEATH_EVENT` is death during follow-up among patients who already had heart
failure—not a heart attack and not onset of heart failure. This is a learning
exercise only, not a medical prediction service. Follow-up periods vary, the
cohort is small, and a binary classification exercise does not replace survival
analysis or clinical validation.

```text
Define prediction time → validate data → separate final test rows
→ configure AutoML → inspect validation results → record lineage
→ optionally test HTTPS inference → verify cleanup
```

## 1. Understand and prepare the data

Begin by deciding what would be available when a prediction is made. For this
exercise we use baseline measurements and exclude follow-up duration `time`.
Including a measurement that becomes known only later is **prediction-time
leakage**: it can make validation look better without helping a real prediction.

The original CSV has these 13 columns. Keep numeric binary columns as 0/1;
do not arbitrarily convert them to strings or Boolean JSON values between
training and inference.

| Column | Meaning / units |
| --- | --- |
| `age` | Age in years |
| `anaemia` | Decrease in red blood cells or hemoglobin, coded 0/1 |
| `creatinine_phosphokinase` | CPK enzyme level, mcg/L in the source description |
| `diabetes` | Diabetes indicator, 0/1 |
| `ejection_fraction` | Percentage of blood leaving the heart at each contraction |
| `high_blood_pressure` | Hypertension indicator, 0/1 |
| `platelets` | Platelets, kiloplatelets/mL in the source description |
| `serum_creatinine` | Serum creatinine, mg/dL |
| `serum_sodium` | Serum sodium, mEq/L |
| `sex` | Source's binary sex coding; do not infer a comprehensive gender definition |
| `smoking` | Smoking indicator, 0/1 |
| `time` | Follow-up period in days; exclude from baseline predictors |
| `DEATH_EVENT` | Death during follow-up, 0/1; target, never an input feature |

Use the [UCI dataset](https://archive.ics.uci.edu/dataset/519/heart+failure+clinical+records)
([download ZIP](https://archive.ics.uci.edu/static/public/519/heart+failure+clinical+records.zip)).
The [Kaggle mirror](https://www.kaggle.com/andrewmvd/heart-failure-clinical-data)
is an alternative source only if the CSV matches the checksum below.
Preserve the [CC BY 4.0 attribution](https://creativecommons.org/licenses/by/4.0/)
and cite the source: Chicco and Jurman (2020), *Machine learning can predict
survival of patients with heart failure from serum creatinine and ejection
fraction alone*. The original clinical cohort is described in the linked
dataset documentation. The paper title is not a clinical endorsement.

The checked source contains **299 rows, 203 target zeros and 96 ones**. Its CSV
SHA-256 is:

```text
9c73cea7468ff5d517801ec050fe9993da5912fce4b56f296f8df3b38dd75912
```

Use [lesson 19's local preparation instructions](../19-Azure/README.md#acquire-and-prepare-the-data)
to obtain the exact 239-row training/60-row test split. Running that small local
helper is optional preparation for this low-code lesson, not Azure SDK training.
An instructor can supply the prepared CSVs and manifest to learners who prefer
the entirely UI-based path. Do not silently substitute an unverified dataset.

Upload only `artifacts/train/records.csv`. It has 11 baseline predictors and
`DEATH_EVENT`; `time` has been removed. Keep `artifacts/test/records.csv` and
`request.json` local for final evaluation. There are 19 positive test cases.
Do not upload the entire artifacts folder, which would mix train and test rows.

## 2. Configure a small Studio experiment

Before entering Studio, agree an existing workspace, subscription/resource
group, region, administrator-approved permissions, CPU quota, monetary budget
and cleanup owner. Do not create a workspace or request a broad Owner role
just to bypass a permission failure. A subscription offer or credit does not
guarantee that this experiment is free.

Sign in to [Azure Machine Learning Studio](https://ml.azure.com) only after
approval. The [official no-code tutorial](https://learn.microsoft.com/azure/machine-learning/tutorial-first-experiment-automated-ml?view=azureml-api-2)
documents the job creation screens but uses a **different dataset**. Some of
that page's deployment examples still describe ACI/authentication-disabled
serving; **do not use those settings here**. Our optional deployment follows the
current managed MLflow endpoint guide instead.

1. Select the approved workspace. Go to **Authoring → Automated ML → New
   Automated ML job**. The checked wizard groups its settings under **Training
   method**, **Basic settings**, **Task type & data**, **Task settings**,
   **Compute** and **Review**. Choose automated training if prompted for a method.
2. In **Basic settings**, name an experiment such as `heart-failure-education`
   and give the job a unique name that you record.
3. Under **Task type & data**, choose **Classification** and **Create** a data
   asset from local files. Studio's **Data assets** list displays the SDK-created
   MLTable as **Table**; creation-screen labels may vary. Record the actual asset
   type and inspect its contents rather than inferring compatibility from a
   display label alone.
4. Upload **only the prepared training CSV** to the approved datastore.
   Use a comma delimiter, UTF-8 encoding, first-row headers and no skipped data
   rows. Preview all 239 rows and 12 columns. Confirm `time` is absent, values
   are numeric and the target has both classes.
5. Name the Studio data asset `heart-failure-baseline-studio`, version `1`.
   Record its actual type, ID and version. The distinct name avoids confusing
   it with lesson 19's `heart-failure-baseline-train:1` MLTable.
6. Select `DEATH_EVENT` as the target and **AUCWeighted** as the primary metric
   (SDK spelling: `AUC_weighted`). Select three-fold cross-validation. Do not
   configure the held-out test file for model selection.
7. In additional settings/limits, set at most **3 trials**, **1 concurrent
   trial**, **20 minutes total**, and **5 minutes per trial**. Disable voting/
   stacking ensembles and automatic explanations for the first budgeted run.
   Restrict algorithms to logistic regression and random forest if the UI
   offers an allowlist; record any equivalent blocklist used.
8. Select an approved CPU **compute cluster**, minimum **0**, maximum **1** node,
   with **120 seconds** before idle scale-down. Do not use a permanently running
   compute instance or unreviewed serverless defaults. Choose the actual SKU
   only after checking memory, price, regional capacity and quota.
9. Review all settings before **Submit training job**. If the current UI cannot
   express the limits, stop before submission and use the explicit SDK v2
   configuration in lesson 19 rather than accepting unrestricted defaults.

Monitor the job and cost. At a 30-minute wall-clock limit, cancel an unfinished
run in Studio, verify cancellation, then clean up. Search timeouts are not a
hard spending cap: provisioning, explanations and other operations may add time
and cost. A small budget can legitimately end without a successful model.

## 3. Inspect the result, not just the leaderboard

After the parent reaches **Completed**, open **Models + child jobs** and inspect
the chosen trial's **Metrics**. Record the parent and child job IDs, training
data version, resolved environment version, metric and validation method.
Review the confusion matrix and class-specific recall as well as AUC.

“Best” means best among the attempted trials under this metric—not best possible,
unbiased or clinically valid. Feature explanations describe the fitted model's
behavior, not causal relationships. Generating explanations is an optional,
separately budgeted job.

In the selected child's **Outputs + logs**, find the MLflow model folder
containing `MLmodel`, its signature and `conda.yaml`. Register that folder as an
**MLflow** model with a recorded name/version. If these artifacts are missing,
investigate the job rather than selecting a random pickle. Compare with
[the official registration guide](https://learn.microsoft.com/azure/machine-learning/how-to-deploy-mlflow-models-online-endpoints?view=azureml-api-2).

## 4. Optional HTTPS deployment and cleanup

You can finish the training lesson without leaving a web service running.
Deployment is optional and has a separate quota/permissions/budget gate.
Managed online instances can bill when no requests are arriving.

To try inference, use **Endpoints → Real-time endpoints → Create** and select
the registered MLflow model. Create a uniquely named **managed online endpoint**
with one approved serving instance and **Microsoft Entra token (`aad_token`)**
authentication. Verify the signed-in identity has scoring permission. If the
wizard does not expose the required authentication/settings, use lesson 19's
explicit endpoint configuration; do not disable authentication.

MLflow no-code deployment can generate a scoring environment from the model.
Review its dependencies and your organization's approved package sources before
allowing a build. Lesson 19 instead supplies a resolved Microsoft-curated
environment with an explicit scoring adapter and verifies the downloaded model
artifacts. Record the actual
serving environment and check the model signature against the 11-feature request.
In **Test**, paste the prepared `request.json`:

```json
{
  "input_data": {
    "columns": ["age", "anaemia", "creatinine_phosphokinase", "diabetes", "ejection_fraction", "high_blood_pressure", "platelets", "serum_creatinine", "serum_sodium", "sex", "smoking"],
    "index": [0],
    "data": [[60, 0, 582, 0, 35, 1, 265000, 1.2, 137, 1, 0]]
  }
}
```

The row above is synthetic and demonstrates shape only. Never include the target
or follow-up duration in the request. This `input_data` envelope is for MLflow
no-code serving; custom scoring scripts can require a different format. Verify
the endpoint URI starts with **HTTPS**, keep TLS verification on, and never
paste credentials into a saved notebook.

Expect one class label per row, not a guaranteed `[true, false]` sequence. A zero
means the fitted model selected the “no recorded death during follow-up” class;
it does not certify that a person is safe or will not have a heart attack. Use
the actual held-out labels once to report accuracy, recall and a majority-class
baseline. Document uncertainty rather than tuning to the final test set.

After testing—or after a failed deployment—delete **only this exercise's**
endpoint and deployments. Cancel unfinished jobs, delete the dedicated training
cluster, and stop/delete any separately created compute instance. Verify those
names are absent and no nodes are running. Record a cleanup receipt. Uploaded
data, model assets, storage, registry images and logs may remain billable;
archiving assets is not deleting their bytes. Whole resource-group deletion
requires separate confirmation that all resources belong to this exercise.
Azure ML's soft-delete retention can reserve a removed workspace name; use a
fresh name for a new disposable exercise rather than recovering or purging a
workspace whose ownership you have not verified.

## Putting It Together

Studio and SDK v2 express the same ML decisions, even when their data-asset
wizards differ. Keep the original data hash, prepared split manifest, exact
asset IDs/versions, job/environment/model IDs, evaluation and cleanup together.

The live navigation check confirmed the classic workspace home, **Authoring →
Automated ML**, the new-job wizard and a completed SDK-created training job.
It also checked the versioned training asset under **Data assets**, the curated
and custom **Environments** views, and the experiment under **Jobs**.
The empty wizard was inspected without submitting a second job. A header may
include both “Microsoft Foundry” and “Azure Machine Learning”; these steps still
use the classic Azure Machine Learning workspace and AutoML service.

The navigation check does not validate every wizard setting or an entirely
UI-created run. See lesson 19 for the separate SDK validation scope. Your own
quota, permissions, environment compatibility, deployment, cost and cleanup
still need to be verified; do not treat an earlier check as a guarantee.

## Practice Time

Complete the [assignment](assignment.md). If cloud access is unavailable, submit
a data contract and annotated configuration plan with the live steps explicitly
marked blocked; do not invent screenshots or metrics.

For more classical-ML background, see Microsoft's
[ML for Beginners classification curriculum](https://github.com/microsoft/ML-For-Beginners/tree/main/4-Classification).
It supplements evaluation concepts without changing this lesson's platform.

For a separate optional topic, explore Microsoft's
[Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners).
Its generative-AI application lessons do not replace this classical Azure ML
Studio experiment or add requirements to the assignment.

## Solution Walkthrough

Compare your configuration with the table and bounded job settings in
[lesson 19](../19-Azure/README.md). Its reference includes local request checks
and an optional guarded Azure workflow. A different winning algorithm or
prediction is not an error by itself.

Check instead that the target/features are correct, the test set was held out,
metrics are finite, lineage is recorded and cleanup is verified. Missing quota
or an unsuccessful training run should be documented honestly.

## Knowledge Check

1. Why should a follow-up measurement be excluded from a baseline prediction?
2. Why does a high validation AUC not demonstrate clinical usefulness?

## Chapter Recap

You connected dataset decisions to Studio's AutoML workflow and learned to
distinguish a small educational experiment from an operational system. In the
next lesson you will express those same decisions using the supported SDK v2.

[Post-lecture quiz](https://ff-quizzes.netlify.app/en/ds/quiz/35)

## Review & Self Study

Sources reviewed 11 December 2026:

- [Configure AutoML](https://learn.microsoft.com/azure/machine-learning/how-to-configure-auto-train?view=azureml-api-2).
- [Managed MLflow endpoints and input format](https://learn.microsoft.com/azure/machine-learning/how-to-deploy-mlflow-models-online-endpoints?view=azureml-api-2).
- [Authenticate online endpoints](https://learn.microsoft.com/azure/machine-learning/how-to-authenticate-online-endpoint?view=azureml-api-2).
- [UCI dataset and attribution](https://archive.ics.uci.edu/dataset/519/heart+failure+clinical+records).

The repository's older screenshots are historical illustrations, not evidence
of current UI behavior. No retirement of Azure Container Instances is implied;
this course now chooses authenticated managed endpoints.
