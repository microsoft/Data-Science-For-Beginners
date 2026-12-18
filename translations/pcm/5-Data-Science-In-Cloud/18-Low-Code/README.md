# Data Science for Cloud: di Low-Code/No-Code way

## Introduction

You don practice how to collect, analyze and communicate data. Now use those
same decisions inside **Azure Machine Learning Studio** to set up classical
tabular AutoML experiment. AutoML dey try algorithms and settings; na you still
go decide whether di data, target and evaluation dey appropriate.

You fit finish di local preparation without Azure account. Training and
optional deployment dey use paid resources and need clear authorization.
Dem don check data creation, bounded training, result inspection and model registration
for full browser. Optional serving pass SDK and HTTPS checks,
but Test panel for browser report network error. Di deployment and
validation record below explain dat boundary. UI labels fit change; use di
official guides wey dem link and record di differences instead of guessing
through paid operation.

[Pre-lecture quiz](https://ff-quizzes.netlify.app/en/ds/quiz/34)

## Learning Objectives

You go describe classification problem, inspect versioned data asset,
set up small AutoML search and interpret di validation results. These
skills fit carry go lesson 19 Python SDK v2 workflow for di same platform.

You go still learn how to separate training from optional inference and keep
cleanup record. Successful action for interface no mean say model
safe or useful for di people dem propose to use am.

## Concept Foundation

An **experiment** dey group related training jobs. One **job** na one particular run,
and di **child jobs** na di trials wey dey test different models. One data **data
asset** dey name dataset and version so you fit trace di inputs later.

Our example dey use di historical Heart Failure Clinical Records dataset.
`DEATH_EVENT` na death during follow-up among patients wey already get heart
failure—not heart attack and not when heart failure start. Na learning
exercise only, no be medical prediction service. Follow-up periods dey vary, di
group small, and binary classification exercise no replace survival
analysis or clinical validation.

```text
Define prediction time → validate data → separate final test rows
→ configure AutoML → inspect validation results → record lineage
→ optionally test HTTPS inference → verify cleanup
```

## 1. Understand and prepare di data

Start by deciding wetin go dey available when person make prediction. For dis
exercise we use baseline measurements and leave out follow-up duration `time`.
If you include measurement wey person go know only later, na **prediction-time
leakage**: e fit make validation look better without helping real prediction.

Di original CSV get these 13 columns. Keep numeric binary columns as 0/1;
no convert dem anyhow to strings or Boolean JSON values between
training and inference.

| Column | Meaning / units |
| --- | --- |
| `age` | Age in years |
| `anaemia` | Decrease in red blood cells or hemoglobin, coded 0/1 |
| `creatinine_phosphokinase` | CPK enzyme level, mcg/L for di source description |
| `diabetes` | Diabetes indicator, 0/1 |
| `ejection_fraction` | Percentage of blood wey dey leave heart for each contraction |
| `high_blood_pressure` | Hypertension indicator, 0/1 |
| `platelets` | Platelets, kiloplatelets/mL for di source description |
| `serum_creatinine` | Serum creatinine, mg/dL |
| `serum_sodium` | Serum sodium, mEq/L |
| `sex` | Binary sex coding from source; no assume say e define gender fully |
| `smoking` | Smoking indicator, 0/1 |
| `time` | Follow-up period for days; leave am out of baseline predictors |
| `DEATH_EVENT` | Death during follow-up, 0/1; target, no be input feature |

Use di [UCI dataset](https://archive.ics.uci.edu/dataset/519/heart+failure+clinical+records)
([download ZIP](https://archive.ics.uci.edu/static/public/519/heart+failure+clinical+records.zip)).
Di [Kaggle mirror](https://www.kaggle.com/andrewmvd/heart-failure-clinical-data)
na another source only if di CSV checksum match di one below.
Keep di [CC BY 4.0 attribution](https://creativecommons.org/licenses/by/4.0/)
and cite di source: Chicco and Jurman (2020), *Machine learning fit predict
survival of patients wey get heart failure using serum creatinine and ejection
fraction alone*. Di linked
dataset documentation describe di original clinical group. Di paper title no mean say e get clinical approval.

Di source wey dem check get **299 rows, 203 target zeros and 96 ones**. E CSV
SHA-256 na:

```text
9c73cea7468ff5d517801ec050fe9993da5912fce4b56f296f8df3b38dd75912
```

Use [lesson 19 local preparation instructions](../19-Azure/README.md#acquire-and-prepare-the-data)
to get di exact 239-row training/and 60-row test split. Running dat small local
helper na optional preparation for dis low-code lesson, no be Azure SDK training.
Instructor fit give learners wey prefer UI-only path di prepared folders and manifest.
No silently use another unverified
dataset.

Upload only di `artifacts/train` folder. E get `records.csv`, with 11
baseline predictors and `DEATH_EVENT`, and one `MLTable` file. `MLTable` na small
text file wey get reading instructions: e name di CSV and specify di delimiter,
encoding, headers and integer type for `DEATH_EVENT`. CSV text no carry
column types. If you no convert am clearly to integer, Studio fit read
labels as decimal and reject dem for classification, even if every value na 0 or 1.
Studio **Table (mltable)** workflow need dis file together with di data;
uploading di CSV alone no dey enough.

Check say na only those two files dey inside dis folder and say `time` don dey
removed from di CSV. Keep `artifacts/test/records.csv` and `request.json` local
for final evaluation. Test get 19 positive cases. No upload di whole
artifacts folder, because e go mix train and test rows.

## 2. Set up small Studio experiment

Before you enter Studio, agree on existing workspace, subscription/resource
group, region, permissions wey administrator approve, CPU quota, money budget
and person wey go handle cleanup. No create workspace or ask for broad Owner role
just to bypass permission wahala. Subscription offer or credit no
guarantee say this experiment go free.

Sign in to [Azure Machine Learning Studio](https://ml.azure.com) only after
approval. Di [official no-code tutorial](https://learn.microsoft.com/azure/machine-learning/tutorial-first-experiment-automated-ml?view=azureml-api-2)
dey show di job creation screens but e dey use **different dataset**. Some of
deployment examples for dat page still describe ACI/authentication-disabled
serving; **no use those settings for here**. Our optional deployment dey follow di
current managed MLflow endpoint guide instead.

Use full browser to sign in and finish any Windows Hello,
security-key or multifactor prompt there. Check **Profile** and **Switch
Directory** so browser go use di account, directory and subscription wey dem approve.
Azure CLI authentication na separate matter: working CLI session no confirm
which account Studio dey use.

1. Choose di workspace wey dem approve. Go to **Authoring → Automated ML → New
   Automated ML job**. Di wizard wey dem check arrange settings under **Training
   method**, **Basic settings**, **Task type & data**, **Task settings**,
   **Compute** and **Review**. If dem ask you for method, choose automated training.
2. For **Basic settings**, name experiment something like `heart-failure-education`
   and give di job unique name wey you go record.
3. Under **Task type & data**, choose **Classification**. For new asset,
   choose **Create** and name am `heart-failure-baseline-studio`. If dat name
   don already dey, leave di job wizard open and open di workspace **Data**
   list for another browser tab. Choose di existing asset and choose
   **New version** instead of creating duplicate name. For either way, keep
   **Table (mltable)** as di type, then choose **From local files**.
4. Choose datastore wey dem approve, then **Upload folder** and choose only
   `artifacts/train`. E `MLTable` must refer to `./records.csv` with comma
   delimiter, UTF-8 encoding, first-row headers and integer conversion for
   `DEATH_EVENT`; di preparation helper dey write these settings. Confirm say both
   files finish uploading, and make sure
   **Overwrite if already exists** no dey selected. Dis flow dey use di `MLTable`
   reading instructions instead of separate CSV-format screen.
5. Check and create di asset. New asset start for version `1`; correction
   go create new version. Record di type, ID and version. Go back to di job
   wizard, **Refresh** di data list and choose di asset again yourself:
   refreshing alone fit still keep di earlier selection. No overwrite files
   wey back earlier version. Di different name go stop am from confusing dis with lesson 19
   `heart-failure-baseline-train:1` MLTable. Check say source file get 239 rows
   and 12 numeric columns, both target classes and no `time`, then inspect
   di columns wey Studio read before training.
6. Choose `DEATH_EVENT` as target and check say Studio show integer
   type, no be **Decimal**. Choose **AUCWeighted** as primary metric
   (SDK spelling: `AUC_weighted`). Choose **k-fold cross validation** and set
   **Number of cross validations** to **3**. Changing di data selection fit
   reset dis field, so check am again before you submit. Leave **Test data** as
   **None**; no use di held-out test file to choose model.
7. Open **View additional configuration settings**. Clear **Explain best
   model** and **Enable ensemble stacking**. Turn off **Use all supported
   models**, then choose **LogisticRegression** and **RandomForest** under
   **Allowed models**. Leave optional **Positive class label** empty for
   automatic selection. Na model setting, no be sign-in field: close
   password-manager suggestions and remove any account details wey autofill enter.
   Save these settings. Record equivalent blocklist if your interface
   get dat option instead.
8. Expand **Limits**. Set **Max trials** to **3**, **Max concurrent trials**
   to **1**, **Max nodes** to **1**, **Experiment timeout (minutes)** to **20**
   and **Iteration timeout (minutes)** to **15**. Di Studio interface wey dem check
   no accept iteration timeouts wey pass below 15 minutes; no copy di SDK example
   five-minute limit enter dis field. Check whether inline validation messages dey
   before you continue.
9. Choose approved CPU **compute cluster**, minimum **0**, maximum **1** node,
   with **120 seconds** before scale-down when idle. No use compute instance wey dey run permanently
   or serverless defaults wey dem never review. Choose actual SKU
   only after you check memory, price, regional capacity and quota.
10. Review all settings before **Submit training job**. If di current UI no fit
    set these limits, stop before submission and use di clear SDK v2
    configuration for lesson 19 instead of accepting unrestricted defaults.

Di Studio interface wey dem check get stacking switch, but no separate voting
switch. Both methods dey combine trained models; turning stacking off alone no
prove say voting dey off. Voting-ensemble job fit add work after di
search trials. Lesson 19 SDK profile dey turn off both methods and
use five-minute trial timeouts. Choose di profile wey fit your approved
budget instead of treating both configurations as di same thing.

Monitor di job and cost. If 30 minutes pass and di run never finish,
cancel am for Studio, confirm cancellation, then clean up. Search timeouts no be
hard spending limit: provisioning, explanations and other operations fit add time
and cost. Small budget fit end without any successful model, and dat one okay.

## 3. Inspect di result, no be leaderboard alone

After di parent reach **Completed**, open **Models + child jobs** and inspect
di trial wey dem choose **Metrics**. Record di parent and child job IDs, training
data version, resolved environment version, metric and validation method.
Check confusion matrix and recall for each class as well as AUC.

“Best” mean say na di best among trials dem try under dis metric—not best possible,
unbiased or clinically valid. Feature explanations describe how di fitted model
dey behave, no be cause-and-effect relationships. Generating explanations na optional
job wey get separate budget.

For di selected child **Outputs + logs**, find di MLflow model folder
wey contain `MLmodel`, its signature, `conda.yaml`, `python_env.yaml`,
`requirements.txt` and di saved model. Read runtime metadata too, as well as
di feature names; training runtime dey separate from your local Python
environment.

Open di child's toolbar **More commands → Register model**. Choose di named
output wey contain dat folder, confirm di **MLflow** type, and enter model
name and version. Review am before **Register**. Follow di success link and check
di model type, version and **Created by job** link against di child wey dem select.
If di artifacts no dey, investigate di job instead of selecting one
random pickle. Compare am wit
[di official registration guide](https://learn.microsoft.com/azure/machine-learning/how-to-deploy-mlflow-models-online-endpoints?view=azureml-api-2).

## 4. Optional HTTPS deployment and cleanup

You fit finish di training lesson without leaving any web service dey run.
Deployment dey optional and e get separate quota/permissions/budget gate.
Managed online instances fit dey charge money even wen no request dey come in.

To try inference, use **Endpoints → Real-time endpoints → Create** and select
di registered MLflow model. Choose **More options** instead of straightaway
submit di quick-deployment panel: di default wey dey checked na three instances.
For **Endpoint**, choose one unique name, **Managed** compute and **Microsoft Entra
token-based (Azure AD)** authentication (`aad_token`). Check say di identity wey don sign in
get scoring permission. Check di deployment and compute settings,
including exactly one approved serving instance, before you submit anything.

MLflow no-code deployment fit create scoring environment from di model.
Check di dependencies and di package sources wey your organization approve before
you allow build. Lesson 19 instead provide Microsoft-curated environment wey dem don resolve
with explicit scoring adapter, and e check di model
artifacts wey dem download.

Di advanced wizard **Code + environment** step get **Customize environment
and scoring script** switch. For dat explicit path, choose
[lesson 19's scoring adapter](../../../../5-Data-Science-In-Cloud/19-Azure/scoring/score.py) and di exact curated
environment version wey dem record for di model. No replace am wit di picker
newest version. For di interface wey dem check, `ai-ml-automl:65` dey listed, but
when dem filter for di model's resolved version `41` no result come out. Di
versioned registry page and SDK reference still dey available. Wen di required
version or authentication settings no dey available for di wizard, stop before
**Deploy** and use lesson 19's explicit SDK configuration wit approval; no
disable authentication or build replacement environment wey nobody check.

Record whether dem create deployment through Studio or SDK. Then check
di actual serving environment and di model signature against di 11-feature
request. Wait make deployment reach **Succeeded**; di interface wey dem check
no show **Test** while e still dey create di deployment. Open **Test**,
choose di deployment wey you intend make you use, then paste di prepared `request.json`.
Dis shorter example show di same structure wit one row:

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

Di row wey dey above na synthetic and e only show di shape. No ever include di target
or follow-up duration for di request. Dis `input_data` envelope match MLflow
no-code serving and lesson 19's adapter; other custom scripts fit need
different format. Check say
di endpoint URI start wit **HTTPS**, leave TLS verification on, and no ever
paste credentials inside notebook wey you save.

Choose **Test** and check di actual response. If di panel report
**Network Error**, no count dat message as prediction and no change
authentication, TLS or browser protections just to make am disappear. Record di
browser failure separately from any authorized SDK/HTTPS checks. During
validation, one-row request from di reserved test set work through
authenticated HTTPS, but di same request for Studio show
**Failed to test model: Network Error**.

Expect one class label for each row, no be guaranteed `[true, false]` sequence. Zero
mean say di fitted model choose di “no recorded death during follow-up” class;
e no certify say person dey safe or say dem no go get heart attack. Use
di actual held-out labels once to report accuracy, recall and majority-class
baseline. Document uncertainty instead of tuning to di final test set.

After testing—or after deployment fail—delete **only di endpoint for dis exercise**
and deployments. Cancel jobs wey no finish, delete di training cluster wey dem dedicate
to am, and stop/delete any compute instance wey dem create separately. Check say those
names no dey again and no node dey run. Record cleanup receipt. Uploaded
data, model assets, storage, registry images and logs fit still dey charge money;
archiving assets no mean say dem delete di bytes. To delete di whole resource group
you need separate confirmation say all resources belong to dis exercise.
Azure ML soft-delete retention fit reserve workspace name wey dem remove; use
new name for another disposable exercise instead of recovering or purging
workspace wey you never verify who own am.

## Putting It Together

Studio and SDK v2 show di same ML decisions, even wen dia data-asset
wizards different. Keep di original data hash, prepared split manifest, exact
asset IDs/versions, job/environment/model IDs, evaluation and cleanup together.

On 11 December 2026, di full-browser walkthrough upload di prepared training
data, create corrected integer-target asset version and submit one bounded
Studio job. E finish in about 12 minutes. Di leaderboard get two
RandomForest trials and one winning VotingEnsemble, wit cross-validation
weighted AUC **0.7644**. Dem check di winner metrics, MLflow files and runtime metadata
before dem register am through Studio.

Di raw confusion matrix join di three validation folds together. Rows na true
labels and columns na predicted labels:

| True class | Predicted 0 | Predicted 1 |
| --- | --- | --- |
| 0 | 143 | 19 |
| 1 | 39 | 38 |

For class 1, **recall** na di fraction of actual positive cases wey dem find:
`38 / (39 + 38)`, or **49.35%**. Dat na useful warning make you no judge di
model with AUC alone. Dis counts describe di training cross-validation rows,
no be di held-out 60-row test set. Ratios wey dem calculate from pooled counts fit also
different from Studio averages of per-fold metrics.

Dem check di endpoint wizard separately: Entra authentication and custom
scoring script dey available, but dem no list di exact curated runtime.
Di approved SDK fallback deploy di Studio-registered model wit di course
adapter and exact runtime. SDK invocation and authenticated HTTPS both return
di same 60 held-out predictions. Dem reject requests wey get missing columns and oversized integers
wit HTTP 424 and model status 400; dem no count dem as predictions.

For dat untouched holdout, accuracy na **71.67%**, compared wit **68.33%**
majority-class baseline. Death-class recall na **26.32%** (5 out of 19 cases);
non-death-class recall na **92.68%** (38 out of 41). Dem come from different rows and
metrics from di cross-validation results wey dey above. Dem collect only class labels,
so dem no calculate held-out AUC.

Dem check di native Test tab after deployment. Request wey user start
show **Failed to test model: Network Error**, so browser inference still never
verified even though di service checks succeed. Dis no mean say dem deploy through
UI only or say UI work from beginning to end. See lesson 19 for di different
SDK-trained model results. You still need to check your quota, permissions, environment
compatibility, deployment, cost and cleanup; check wey dem do earlier no be guarantee or clinical validation.
An earlier check no be guarantee or clinical validation.

## Practice Time

Complete di [assignment](assignment.md). If cloud access no dey available, submit
data contract and annotated configuration plan, and clearly mark live steps as blocked;
no invent screenshots or metrics.

For more background on classical ML, see Microsoft's
[ML for Beginners classification curriculum](https://github.com/microsoft/ML-For-Beginners/tree/main/4-Classification).
E add to evaluation concepts, but e no change di platform for dis lesson.

For another optional topic, explore Microsoft's
[Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners).
Di generative-AI application lessons no replace dis classical Azure ML
Studio experiment or add requirements to di assignment.

## Solution Walkthrough

Compare your configuration wit di table and bounded job settings for
[lesson 19](../19-Azure/README.md). E reference include local request checks
and optional guarded Azure workflow. Different winning algorithm or
prediction no be error by itself.

Instead, check say di target/features dey correct, dem hold out di test set,
metrics dey finite, lineage dey recorded and cleanup don verify. Document missing quota
or training run wey no succeed honestly.

## Knowledge Check

1. Why you suppose leave follow-up measurement out of baseline prediction?
2. Why high validation AUC no show say e useful for clinical work?

## Chapter Recap

You connect dataset decisions to Studio AutoML workflow and learn to
separate small educational experiment from operational system. For di
next lesson, you go express those same decisions with di supported SDK v2.

[Post-lecture quiz](https://ff-quizzes.netlify.app/en/ds/quiz/35)

## Review & Self Study

Sources wey dem review on 11 December 2026:

- [Configure AutoML](https://learn.microsoft.com/azure/machine-learning/how-to-configure-auto-train?view=azureml-api-2).
- [Managed MLflow endpoints and input format](https://learn.microsoft.com/azure/machine-learning/how-to-deploy-mlflow-models-online-endpoints?view=azureml-api-2).
- [Authenticate online endpoints](https://learn.microsoft.com/azure/machine-learning/how-to-authenticate-online-endpoint?view=azureml-api-2).
- [UCI dataset and attribution](https://archive.ics.uci.edu/dataset/519/heart+failure+clinical+records).

Di repository old screenshots na historical illustrations, no be proof
of how di current UI dey behave. Dis no mean say Azure Container Instances don retire;
dis course now choose authenticated managed endpoints.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->