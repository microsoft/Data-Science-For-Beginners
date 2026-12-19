# Data Science in the Cloud: the Low-Code/No-Code way

## Introduction

You have practiced capturing, analyzing and communicating data. Now use those
same decisions in **Azure Machine Learning Studio** to configure a classical
tabular AutoML experiment. AutoML tries algorithms and settings; you still
decide whether the data, target and evaluation are appropriate.

The local preparation can be completed without an Azure account. Training and
optional deployment use paid resources and require explicit authorization.
Data creation, bounded training, result inspection and model registration have
been checked in a full browser. Optional serving passed SDK and HTTPS checks,
but the browser's Test panel reported a network error. The deployment and
validation record below explains that boundary. UI labels may vary; use the
linked official guides and record differences rather than guessing through a
paid operation.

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
An instructor can supply the prepared folders and manifest to learners who
prefer the entirely UI-based path. Do not silently substitute an unverified
dataset.

Upload only the `artifacts/train` folder. It contains `records.csv`, with 11
baseline predictors and `DEATH_EVENT`, and an `MLTable` file. `MLTable` is a small
text file of reading instructions: it names the CSV and specifies its delimiter,
encoding, headers and the integer type of `DEATH_EVENT`. CSV text does not carry
column types. Without an explicit integer conversion, Studio can infer decimal
labels and reject them for classification, even when every value is 0 or 1.
Studio's **Table (mltable)** workflow requires this file alongside the data;
uploading the CSV alone is not sufficient.

Check that this folder contains only those two files and that `time` has been
removed from the CSV. Keep `artifacts/test/records.csv` and `request.json` local
for final evaluation. There are 19 positive test cases. Do not upload the whole
artifacts folder, which would mix train and test rows.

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

Use a full browser for interactive sign-in and complete any Windows Hello,
security-key or multifactor prompt there. Check **Profile** and **Switch
Directory** so the browser uses the approved account, directory and subscription.
Azure CLI authentication is separate: a working CLI session does not confirm
which account Studio is using.

1. Select the approved workspace. Go to **Authoring → Automated ML → New
   Automated ML job**. The checked wizard groups its settings under **Training
   method**, **Basic settings**, **Task type & data**, **Task settings**,
   **Compute** and **Review**. Choose automated training if prompted for a method.
2. In **Basic settings**, name an experiment such as `heart-failure-education`
   and give the job a unique name that you record.
3. Under **Task type & data**, choose **Classification**. For a new asset,
   choose **Create** and name it `heart-failure-baseline-studio`. If that name
   already exists, keep the job wizard open and open the workspace's **Data**
   list in another browser tab. Select the existing asset and choose
   **New version** instead of creating a duplicate name. In either flow, keep
   **Table (mltable)** as its type, then choose **From local files**.
4. Select the approved datastore, then **Upload folder** and choose only
   `artifacts/train`. Its `MLTable` must reference `./records.csv` with a comma
   delimiter, UTF-8 encoding, first-row headers and an integer conversion for
   `DEATH_EVENT`; the preparation helper writes these settings. Confirm both
   files finish uploading, with
   **Overwrite if already exists** left off. This flow uses the `MLTable`
   reading instructions rather than a separate CSV-format screen.
5. Review and create the asset. A new asset starts at version `1`; a correction
   creates a new version. Record its type, ID and version. Return to the job
   wizard, **Refresh** the data list and explicitly select the asset again:
   refreshing alone can retain the earlier selection. Do not overwrite files
   backing an earlier version. The distinct name avoids confusing it with lesson 19's
   `heart-failure-baseline-train:1` MLTable. Check the source file has 239 rows
   and 12 numeric columns, with both target classes and no `time`, and inspect
   the columns Studio reads before training.
6. Select `DEATH_EVENT` as the target and check that Studio reports an integer
   type, not **Decimal**. Choose **AUCWeighted** as the primary metric
   (SDK spelling: `AUC_weighted`). Select **k-fold cross validation** and set
   **Number of cross validations** to **3**. Changing the data selection can
   reset this field, so recheck it before submission. Leave **Test data** as
   **None**; do not use the held-out test file for model selection.
7. Open **View additional configuration settings**. Clear **Explain best
   model** and **Enable ensemble stacking**. Turn off **Use all supported
   models**, then select **LogisticRegression** and **RandomForest** under
   **Allowed models**. Leave the optional **Positive class label** blank for
   automatic selection. It is a model setting, not a sign-in field: dismiss
   password-manager suggestions and remove any autofilled account details.
   Save these settings. Record an equivalent blocklist if your interface
   offers that instead.
8. Expand **Limits**. Set **Max trials** to **3**, **Max concurrent trials**
   to **1**, **Max nodes** to **1**, **Experiment timeout (minutes)** to **20**
   and **Iteration timeout (minutes)** to **15**. The checked Studio interface
   rejects iteration timeouts below 15 minutes; do not copy the SDK example's
   five-minute limit into this field. Check for inline validation messages
   before continuing.
9. Select an approved CPU **compute cluster**, minimum **0**, maximum **1** node,
   with **120 seconds** before idle scale-down. Do not use a permanently running
   compute instance or unreviewed serverless defaults. Choose the actual SKU
   only after checking memory, price, regional capacity and quota.
10. Review all settings before **Submit training job**. If the current UI cannot
    express the limits, stop before submission and use the explicit SDK v2
    configuration in lesson 19 rather than accepting unrestricted defaults.

The checked Studio interface exposes a stacking switch, but no separate voting
switch. Both methods combine trained models; disabling stacking alone does not
prove that voting is disabled. A voting-ensemble job may add work after the
search trials. Lesson 19's SDK profile explicitly disables both methods and
uses five-minute trial timeouts. Choose the profile that fits your approved
budget rather than treating the two configurations as identical.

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
containing `MLmodel`, its signature, `conda.yaml`, `python_env.yaml`,
`requirements.txt` and the saved model. Read the runtime metadata as well as
the feature names; the training runtime is separate from your local Python
environment.

Open the child's toolbar **More commands → Register model**. Select the named
output containing that folder, confirm the **MLflow** type, and enter a model
name and version. Review before **Register**. Follow the success link and check
the model's type, version and **Created by job** link against the selected child.
If the artifacts are missing, investigate the job rather than selecting a
random pickle. Compare with
[the official registration guide](https://learn.microsoft.com/azure/machine-learning/how-to-deploy-mlflow-models-online-endpoints?view=azureml-api-2).

## 4. Optional HTTPS deployment and cleanup

You can finish the training lesson without leaving a web service running.
Deployment is optional and has a separate quota/permissions/budget gate.
Managed online instances can bill when no requests are arriving.

To try inference, use **Endpoints → Real-time endpoints → Create** and select
the registered MLflow model. Choose **More options** rather than immediately
submitting the quick-deployment panel: its checked default was three instances.
In **Endpoint**, choose a unique name, **Managed** compute and **Microsoft Entra
token-based (Azure AD)** authentication (`aad_token`). Verify the signed-in
identity has scoring permission. Review the deployment and compute settings,
including exactly one approved serving instance, before any submission.

MLflow no-code deployment can generate a scoring environment from the model.
Review its dependencies and your organization's approved package sources before
allowing a build. Lesson 19 instead supplies a resolved Microsoft-curated
environment with an explicit scoring adapter and verifies the downloaded model
artifacts.

The advanced wizard's **Code + environment** step has a **Customize environment
and scoring script** switch. For that explicit path, select
[lesson 19's scoring adapter](../../../../5-Data-Science-In-Cloud/19-Azure/scoring/score.py) and the exact curated
environment version recorded for the model. Do not substitute the picker's
newest version. In the checked interface, `ai-ml-automl:65` was listed, but
filtering for the model's resolved version `41` returned no results. The
versioned registry page and SDK reference remained available. When the required
version or authentication settings are unavailable in the wizard, stop before
**Deploy** and use lesson 19's explicit SDK configuration with approval; do not
disable authentication or build an unreviewed replacement environment.

Record whether deployment was created through Studio or the SDK. Then check
the actual serving environment and the model signature against the 11-feature
request. Wait for the deployment to reach **Succeeded**; the checked interface
did not show **Test** while it was still creating the deployment. Open **Test**,
select the intended deployment explicitly, and paste the prepared `request.json`.
This shorter example shows the same structure with one row:

```json
{
  "input_data": {
    "columns": [
      "age", "anaemia", "creatinine_phosphokinase",
      "diabetes", "ejection_fraction", "high_blood_pressure",
      "platelets", "serum_creatinine", "serum_sodium", "sex", "smoking"
    ],
    "index": [0],
    "data": [[60, 0, 582, 0, 35, 1, 265000, 1.2, 137, 1, 0]]
  }
}
```

The row above is synthetic and demonstrates shape only. Never include the target
or follow-up duration in the request. This `input_data` envelope matches MLflow
no-code serving and lesson 19's adapter; other custom scripts can require a
different format. Verify
the endpoint URI starts with **HTTPS**, keep TLS verification on, and never
paste credentials into a saved notebook.

Select **Test** and inspect the actual response. If the panel reports
**Network Error**, do not count that message as a prediction or change
authentication, TLS or browser protections to make it disappear. Record the
browser failure separately from any authorized SDK/HTTPS checks. During
validation, a one-row request from the reserved test set succeeded through
authenticated HTTPS, but the same request in Studio displayed
**Failed to test model: Network Error**.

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

On 11 December 2026, the full-browser walkthrough uploaded the prepared training
data, created a corrected integer-target asset version and submitted one bounded
Studio job. It completed in about 12 minutes. Its leaderboard contained two
RandomForest trials and one winning VotingEnsemble, with cross-validation
weighted AUC **0.7644**. The winner's metrics, MLflow files and runtime metadata
were inspected before registering it through Studio.

The raw confusion matrix pooled the three validation folds. Rows are true
labels and columns are predicted labels:

| True class | Predicted 0 | Predicted 1 |
| --- | --- | --- |
| 0 | 143 | 19 |
| 1 | 39 | 38 |

For class 1, **recall** is the fraction of actual positives found:
`38 / (39 + 38)`, or **49.35%**. That is a useful warning against judging the
model by AUC alone. These counts describe the training cross-validation rows,
not the held-out 60-row test set. Ratios calculated from pooled counts can also
differ from Studio's averages of per-fold metrics.

The endpoint wizard was inspected separately: Entra authentication and a custom
scoring script were available, but the exact curated runtime was not listed.
The approved SDK fallback deployed the Studio-registered model with the course
adapter and exact runtime. Both SDK invocation and authenticated HTTPS returned
the same 60 held-out predictions. Missing-column and oversized-integer requests
were rejected with HTTP 424 and model status 400, not counted as predictions.

On that untouched holdout, accuracy was **71.67%**, compared with a **68.33%**
majority-class baseline. Death-class recall was **26.32%** (5 of 19 cases);
non-death-class recall was **92.68%** (38 of 41). These are different rows and
metrics from the cross-validation results above. Only class labels were
collected, so no held-out AUC was calculated.

The native Test tab was inspected after deployment. A user-triggered request
displayed **Failed to test model: Network Error**, so browser inference remains
unverified despite the successful service checks. This is not a claim of
UI-only deployment or end-to-end UI success. See lesson 19 for the distinct
SDK-trained model's results. Your own quota, permissions, environment
compatibility, deployment, cost and cleanup still need to be verified; an
earlier check is not a guarantee or clinical validation.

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

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->