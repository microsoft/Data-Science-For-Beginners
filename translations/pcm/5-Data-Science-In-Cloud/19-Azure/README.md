# Data Science wey dey for Cloud: Azure Machine Learning SDK v2

## Introdọshọn

For lesson 18, you use Azure Machine Learning Studio to describe one training
experiment. Here, you describe that same traditional tabular classification task for
Python. The platform still na **Azure Machine Learning**, e no be another AI
service.

Start locally: you fit validate data and build SDK objects without signing
in or spending money. Training and optional deployment na separate, clearly
authorized steps. **Offline checks no dey prove say a cloud job or endpoint
dey work.**

[Quiz wey you go do before lecture](https://ff-quizzes.netlify.app/en/ds/quiz/36)

## Wetín You Go Learn

You go connect the capture, analysis and maintenance stages for the lifecycle to
Azure ML assets wey get versions. One version na named snapshot wey make am possible
to know which inputs produce one result.

By di end, you go fit prepare one split wey dey watch out for leakage, describe one limited AutoML
job, trace data/job/environment/model lineage, and explain how to test and
remove one optional managed endpoint wey need authentication.

## Di Foundation of Di Concept

Di target `DEATH_EVENT` mean say **death during follow-up among patients wey get heart
failure**. E no mean heart attack or when heart failure start. Dis
small historical dataset na for learning, no be for diagnosis, triage or treatment.
Di different follow-up periods and selected population limit how far person fit generalize am.

We no include `time` (follow-up duration) from predictors because dem no know am for
the proposed baseline prediction time. To remove am no make this exercise
turn into one clinical model wey dem don validate. See [lesson 18](../18-Low-Code/README.md) for
wetin each feature mean, where di source come from, and the matching Studio settings.

```text
source CSV + checksum → fixed train/test split → versioned training data
                                            → AutoML parent/child jobs
                                            → resolved training environment
                                            → versioned MLflow model
                                            → optional HTTPS deployment
```

## 1. Make your local environment ready

Use di course Python environment for notebooks. Install di extra
[cloud profile](../../../../5-Data-Science-In-Cloud/19-Azure/requirements.txt) inside an isolated environment, no be di
environment wey dey run production application. Python 3.10–3.13 dey meet these
client-package requirements; di remotely managed AutoML training environment
na different environment.

Di stable public releases wey dem check on **11 December 2026** na
`azure-ai-ml==1.35.2` and `azure-identity==1.27.1`. “SDK v2” na di API generation;
di package own `1.x` version **no** make am SDK v1. Di retired
`azureml.core`/`azureml-sdk` path dem no dey use. No copy im `AutoMLConfig`,
`AciWebservice` or `Model.deploy` examples enter dis notebook.

From `5-Data-Science-In-Cloud/19-Azure`:

```console
python -m pip install -r requirements.txt
python -m unittest discover -s . -p test_cloud_workflow.py -v
```

Dis test dem dey build and serialize actual SDK entities while network dey blocked.
Dem still dey reject scoring inputs wey no correct. Dem no dey authenticate, submit
jobs or check service permissions.

### Gẹt data, prepare am

Download di [UCI Heart Failure Clinical Records ZIP](https://archive.ics.uci.edu/static/public/519/heart+failure+clinical+records.zip)
and unpack `heart_failure_clinical_records_dataset.csv` inside `artifacts/source`.
Or, get di same bytes from di [Kaggle mirror wey belong to di course](https://www.kaggle.com/andrewmvd/heart-failure-clinical-data).
No upload personal patient data. Dem check di source bytes against dis SHA-256:

```text
9c73cea7468ff5d517801ec050fe9993da5912fce4b56f296f8df3b38dd75912
```

Di [script wey dey prepare](../../../../5-Data-Science-In-Cloud/19-Azure/cloud_workflow.py) dey check dis checksum, di 13 source
columns, numeric values wey no be infinity, 299 rows and target counts (203 zeros, 96 ones).
If dem download am again and e different, dem suppose investigate am, no just accept am quietly as version 1.

```console
python cloud_workflow.py artifacts/source/heart_failure_clinical_records_dataset.csv --output artifacts
```

E dey write 239 training rows and 60 held-out rows, one `MLTable` file wey dey beside each CSV,
`request.json` plus `data-manifest.json`. One MLTable dey describe how to read one table.
Each file dey explicitly convert `DEATH_EVENT` to one integer: CSV text no
declare column types, and Studio no dey accept inferred decimal targets for
classification. This reading instruction no dey change the CSV values.
The SDK go upload the folder only when you explicitly register the data.

The split dey use seed 42 inside each target class, with 19 positive test cases.
No use that test set to select model. The prepared CSVs get 11 baseline
predictors plus the target; neither one get `time`.

### Open di notebooks

Run [di guided notebook](notebook.ipynb) from dis lesson directory. E start
wit synthetic input just to test di request format, no be to simulate clinical evidence
Run [di reference notebook](solution/notebook.ipynb) from `solution`;
e dey locate di parent helper and artifacts directly

All reference cloud switches dey default to `False`. Leave dem disabled until the
following requirement don happen. No use “Run all” after enabling cloud operations.

## 2. Give permission make dem run small training

Use one Azure ML workspace wey dey already and get clear approval. Agree on im subscription,
resource group, region, permissions wey administrator don approve, CPU quota and
money budget before you sign in. The notebook no dey create workspace or
assign roles. Ask administrator for only the required workspace data/job,
compute and (if e need am) endpoint operations, no be Owner access wey cover the whole subscription.

After dem don authorize am, use Azure CLI authenticate for your machine and select
di subscription wey dem approve. Di reference dey use `AzureCliCredential` so e go
use that intentional sign-in instead of trying credentials wey no relate. Set
`AZURE_SUBSCRIPTION_ID`, `AZURE_RESOURCE_GROUP`, `AZUREML_WORKSPACE_NAME` and
`AZUREML_TRAINING_SKU` for your local shell. These identifiers na configuration,
dem no be secrets; no ever put tokens or credentials inside notebook.

SKU na choice wey dem make deliberately after dem check wetin dey available for each region, memory,
price and quota. CPU size like `Standard_DS3_v2` na example, e no be
promise say capacity go dey or price go fixed.

| Setting | Default wey course set | Why |
| --- | --- | --- |
| Training nodes | Minimum 0, maximum 1 | Reduce training compute wey no dey active. |
| Reduce idle use | 120 seconds | Make sure say minimum node no dey on all the time. |
| Trial concurrency | 1 | Limit training wey dey happen at the same time. |
| AutoML timeout / trial timeout | 20 / 5 minutes | Limit the search; no guarantee say you go get useful model. |
| Trials / validation folds | 3 / 3 | Small search wey use cross-validation for training data only. |
| Ensemble / explainability jobs | Off for start | Avoid extra work wey dey happen outside the main timeout. |
| Notebook compute instance | No need am | Run am locally instead of renting another VM. |
| Online deployment | Off | Provisioned inference fit dey charge you even when e no dey active. |

Timeout no be money limit: queue/provisioning, storage and cleanup fit
make di time wey pass longer. Di reference still dey cancel training wey never finish
job after one 30-minute local monitoring window. Check Cost Management and di
job for Studio; disconnecting di notebook **no** go cancel remote work.

## 3. Build, inspect and trace the job

Di helper dey build one job without sending am go Azure. Make you start with one small object:

```python
from cloud_workflow import build_training_job
job = build_training_job("approved-compute", "azureml:heart-failure-baseline-train:1", "ds19-example")
```

Di reference dey register di prepared folder as MLTable wey get clear versioning,
then e dey give dis function di asset ID wey dem return. E dey use classification,
`AUC_weighted` and cross-validation wey use three folds. AUC dey measure ranking across
thresholds; e no be individual probability wey dem calibrate or clinical approval.
Check recall for each class, confusion matrix, and population limitations too.

Afta wan **wey don finish** parent job, use Studio own **Models + child jobs** to check
di trial wey dem select. Write down im exact child job name and one main metric wey get finite value
wey dey between 0 and 1. No choose am by looking at di held-out test results. Di
reference purposely tell you make you review dat child instead of bring in one
second local AutoML/MLflow runtime.

For **Outputs + logs**, check say di `outputs/mlflow-model` folder get
`MLmodel`, di model signature and im `conda.yaml`. Dis notebook dey register
dat folder, no be pickle we just guess, using clear model name and version.
E come download di registered model through di model asset API and check
di feature signature, where di dependency file dey and file hashes without
unpickling di model. Dis one still avoids `jobs.download()`wey inside dey call
di unsupported child-job retrieval for some AutoML runs.
E check say di selected job don complete and dey listed under dis parent.
Some AutoML children fit show for di SDK but you no fit retrieve dem with
`jobs.get(child_name)`. Di reference dey use di listing, no be dat unsupported
retrieval. If di listing no include di environment, copy wetin di selected job don resolve
wey get version **Environment** reference from Studio enter `REVIEWED_ENVIRONMENT_ID`.
No use version wey you just guess or a `latest` label.

The reference dey look up dat exact environment version for im registry or di
current workspace; ID wey get correct format but e no dey no reach.
E dey record di environment ID wey e resolve and where e come from alongside data,
parent job, child job and model IDs inside `lineage.json`. Keep di environment
definition, generated training code and model dependency files together wit your run
evidence. E no claim say dem infer di environment reference wey person review by hand
automatically from di SDK.

The reference no gree overwrite something wey don dey already `lineage.json`. Before you start
another run, complete am and check say cleanup don finish, then keep that receipt under im run
ID for your evidence directory. No ever remove receipt wey never finish just to bypass
this check; na so you go find resources after notebook session wey fail.

AutoML go choose im managed training environment; SDK wey dem pin for local no dey pin
that remote runtime. No override am with one “latest” image wey person just make up.
For retraining wey must reproduce results exactly, check the exported training code and
the resolved environment before you build separate command job.

## 4. Managed HTTPS inference wey you fit choose, and cleanup

Di reference dey pair one registered MLflow `python_function` model wit one
[scoring adapter wey dem specify clearly](../../../../5-Data-Science-In-Cloud/19-Azure/scoring/score.py) and di settled training
environment. For dis AutoML example, use di matching environment wey Microsoft don curate
and check say e support di exported model and inference
server. No invent image tag or install package inside one unreviewed
container build.

Dis na di custom-scoring route wey dem document, e no be automatic no-code environment
generation. Di adapter load di verified model once, e read im feature names
from di model signature, e validate requests and return numeric class labels.
E no dey install packages. To provide training environment by itself no
prove say inference container wey dem generate automatically go start.

Check di [quota reservation for managed endpoint](https://learn.microsoft.com/azure/machine-learning/reference-managed-online-endpoints-vm-sku-list?view=azureml-api-2),
no be only the core count for one VM. For SKUs wey dey subject to the 20% instance reserve,
one instance need quota for two instances after dem round am up. A four-core DS3_v2
so validation need eight available family cores, no be six. Choose
an approved SKU wey meet both di memory wey e need while e dey run and the actual quota;
no bypass dis check or assume say smaller instance go always work.

Dis helper dey check downloaded artifact hashes again before deployment. Check di
model signature before sending di prepared `input_data` JSON. One generated
scoring script im `Inputs` envelope na **different** contract.

With serving quota wey dem approve separately/budget, set `AZUREML_SERVING_SKU` and
enable deployment. The managed endpoint dey use Microsoft Entra authentication
(`aad_token`), one instance and HTTPS. The identity wey dey call am still need the
correct endpoint scoring permission. No disable TLS verification or
print bearer tokens. The notebook dey verify an HTTPS scoring URI, call the
deployment wey dem specify and check one 0/1 result for each input. E no ever promise
any particular labels. Requests wey miss columns gats fail validation; Azure fit
return HTTP 400/422 directly, or HTTP 424 with a model-error header wey identify
400/422. Authentication failures no be successful tests for malformed input.
When deployment fail, the helper dey try save diagnostic logs locally
before cleanup. Keep dem private. Container-startup failure need runtime
diagnosis, no weaker authentication or assumption say na quota cause am.

Use di held-out labels one time to report accuracy and recall for each class,
wey include di majority-class baseline and di small test size. Repeatedly
tuning dis test set go make am another validation set. Optional model
explanations need extra work and explain di model wey dem fit, no be cause-and-effect.

Run di cleanup wey di reference don explicitly confirm, even after failures. E
go delete only di endpoint and training cluster wey get unique names for dis run
and ownership tags. Deleting di endpoint go remove im deployments. Confirm di deletion
and check Studio for jobs, nodes and any compute instances wey dem create separately
Model/data assets, blobs wey dem upload, registry images and logs fit
remain and make you pay charges. Archiving one asset no be the same as deleting di stored
bytes. Delete one whole resource group only through a separate cleanup process wey dem approve,
for dedicated resources—not dis notebook.

Azure ML [soft deletion for workspace](https://learn.microsoft.com/azure/machine-learning/concept-soft-delete?view=azureml-api-2)
fit still keep metadata and reserve name of deleted workspace for 14 days. To remove
resource group no mean say dem go fit reuse the name immediately. For one separate
workspace we don authorize to throway, check permanent deletion **before** you remove
im resource group; no ever purge one existing/shared workspace just to bypass one name
conflict.

## Putting Am Together

Now, you get two different kinds of evidence: local schema/API checks and,
na only after dem authorize execution you go get live service results. Write dem down separately.
Keep the source hash, derived split hashes, exact asset/environment/job IDs,
metric, model signature, response shape and cleanup receipt all together.

On 11 December 2026, separate classic Azure ML checks don finish data registration,
all the three limited AutoML trials, model registration and checking say five
model files wey dem download. The clear scoring adapter dem deploy for one DS2_v2
instance wey use the resolved Microsoft-curated environment and e return 60
predictions wey be numbers through an authenticated HTTPS endpoint.

Accuracy for the data we keep aside na **70%**, compare wit **68.3%** class wey common pass
baseline. Recall for death class na just **36.8%**; recall for class wey no be death na
**85.4%**. AUC for training cross-validation wey be **0.7738** na different measure
for different rows. Results from this small group no be clinical validation.

The first check for malformed request expose one SDK error-parsing failure because
the adapter return error string instead of object wey get code and
message. After dem correct am, one limited live follow-up confirm both SDK
invocation and direct authenticated HTTPS. Each one return the same 60 predictions
for valid input. Requests wey miss column and get oversized integer each return
HTTP 424 with model status 400 and one structured `InvalidRequest` error. For here,
424 show say the model reject the input; na expected rejection
checks be dis, no be successful predictions or authentication failures.

The follow-up reuse the model wey dem verify and the exact prebuilt environment without
dem retrain am, and e scoring-source hash match the published adapter. Di
endpoint and dedicated workspace dem remove, and dem confirm say resource-group no dey
wey dem verify separately. The earlier container-startup and serving-quota failures still be real historical failures, no be expected negative tests.
remain genuine historical failures, not expected negative tests.

Another full-browser walkthrough later create the versioned training
asset, finish one bounded job wey dem submit through Studio, and inspect im metrics,
confusion matrix, five MLflow files and runtime metadata. The winning
VotingEnsemble register am through Studio. Im cross-validation AUC na
**0.7644**; make you no mix that run up with the model dem train with SDK wey dem evaluate above.
Check [walkthrough for lesson 18](../18-Low-Code/README.md#putting-it-together)
for how to set up the UI and understand wetin e mean.

The advanced endpoint wizard show Entra authentication and custom scoring,
but im curated-environment selector no list the version dem resolve for the model.
The versioned registry page still dey accessible. One approved SDK fallback
deploy that exact environment and the adapter we no change with the
model we register for Studio. SDK invocation and authenticated HTTPS again return
60 predictions wey match, and both malformed-input cases return HTTP 424 with
model status 400 and `InvalidRequest`.

For dis model wey Studio train, accuracy for held-out data na **71.67%** compare to di
same **68.33%** baseline. Recall for death class na **26.32%** and recall for non-death class
na **92.68%**. Di higher accuracy no mean say e recognize
di death class beta. Dis results na from di separate VotingEnsemble run,
no be di earlier SDK-trained RandomForest. Dem no calculate held-out AUC from
di class labels wey dem collect.

Di native Studio **Test** tab show face afta deployment don complete. E
request wey user trigger wey get one row show **E fail to test model: Network Error**,
even though dat same request work through authenticated HTTPS. Browser
inference no confirm, so; success for service no cancel di UI
failure. No switch runtimes without telling anybody, disable authentication or weaken
browser protections. Keep scoped cleanup receipts for every run; final
cloud billing never verify yet.

## Taem Fọ Praqtis

Do di [assignment](assignment.md). If you no get Azure access, submit di local
checks and one job specification wey dem don review, make you clearly mark say live steps dey blocked.
Dat one na useful evidence, no be claim say dem don deploy model.

Compare how you explain classification and evaluation with Microsoft's
[ML for Beginners lessons on classification](https://github.com/microsoft/ML-For-Beginners/tree/main/4-Classification).
This extra classical-ML material no dey replace the Azure ML platform.

If you later wan build generative-AI applications, Microsoft's
[Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners)
na an optional, separate learning path. Its models and application workflows
no be replacements for this lesson's classical Azure ML SDK v2 experiment.

## Wetin Dem Do

Di [reference notebook](solution/notebook.ipynb) dey separate preparation, training,
selection/registration, deployment and cleanup. Make you read di explanatory cell
before you enable each stage. Di helper dey shared with di guided notebook, so
dia payload schema and safe job settings no fit dey different from one another.

Results we expect locally na 239/60 train/test rows, no target/columns wey follow
wey dey inside requests, plus offline tests wey pass. Live winners, metrics and prediction
labels dey depend on the run; dem gats report failures and quota wey no dey available.

## Test Wetin You Know

1. Why e be say if dem comot `time` e go reduce leakage for prediction time without proving say e valid for clinic?
2. Which kain costs fit still dey after training cluster wey get zero minimum don enter idle state?

## Chapter Re-cap

You don connect one data contract to one limited, versioned AutoML workflow and learn
where local evidence stop. Next, lesson 20 go explore how to question evidence
inside real-world applications.

[Quiz ya wey dem do am after lecture](https://ff-quizzes.netlify.app/en/ds/quiz/37)

## Review wey concern sources and version

Don review am 11 December 2026:

- [Azure ML release history](https://github.com/Azure/azure-sdk-for-python/blob/main/sdk/ml/azure-ai-ml/CHANGELOG.md) and [Azure Identity release history](https://github.com/Azure/azure-sdk-for-python/blob/main/sdk/identity/azure-identity/CHANGELOG.md): current stable client pins dey above; entries wey never release no be targets to install.
- [PyYAML releases](https://github.com/yaml/pyyaml/releases): parser wey dem pin dey read exported model metadata using `safe_load`; the profile no be full transitive lockfile.
- [Set up AutoML with SDK v2](https://learn.microsoft.com/azure/machine-learning/how-to-configure-auto-train?view=azureml-api-2): MLTable, classification and limits.
- [Official tabular AutoML example](https://github.com/Azure/azureml-examples/tree/main/sdk/python/jobs/automl-standalone-jobs/automl-classification-task-bankmarketing): child jobs and artifacts wey dem generate; im dataset different from our own.
- [MLflow managed endpoint guide](https://learn.microsoft.com/azure/machine-learning/how-to-deploy-mlflow-models-online-endpoints?view=azureml-api-2): registered models, no-code and explicit custom scoring, and `input_data`.
- [Endpoint authentication](https://learn.microsoft.com/azure/machine-learning/how-to-authenticate-online-endpoint?view=azureml-api-2) and [workspace permissions](https://learn.microsoft.com/azure/machine-learning/how-to-assign-roles?view=azureml-api-2).
- [SDK v1 support notice](https://learn.microsoft.com/previous-versions/azure/machine-learning/how-to-deploy-azure-container-instance?view=azureml-api-1): support end on 30 June 2026; this no mean say every existing v1 job stop to run.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->