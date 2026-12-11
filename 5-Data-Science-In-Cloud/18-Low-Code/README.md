# Data Science in the Cloud: Low-Code Training with Azure Machine Learning

You have explored data locally. Now let's use a visual interface to compare several classification models without writing cloud-training code. **Classification** means predicting a category; here the categories are `0` and `1`.

This lesson uses **Azure Machine Learning studio**, the browser interface for Azure Machine Learning. It preserves the course's classical machine learning goal: learning a relationship from labeled tabular data. Generative AI produces content and is a different workflow; see [Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners) for those processes, including Microsoft Foundry.

## [Pre-Lecture Quiz](https://ff-quizzes.netlify.app/en/ds/quiz/34)

Use the quiz to recall the cloud concepts from Lesson 17. You do not need to create resources to review the concepts in this lesson.

If you cannot use Azure, complete the planning alternative in the assignment. Clearly distinguish a proposed workflow from one you have actually run.

## Understand the question and data

We will use the public [UCI Heart Failure Clinical Records dataset](https://archive.ics.uci.edu/dataset/519/heart+failure+clinical+records), also available on [Kaggle](https://www.kaggle.com/andrewmvd/heart-failure-clinical-data). Its 299 rows describe patients who **already had heart failure**. The target column, `DEATH_EVENT`, records whether a patient died during follow-up. It does not record a future heart attack or the onset of heart failure.

Our learning goal is to compare candidate classifiers and evaluate their limitations—not to build a medical decision tool. Follow-up periods vary, the sample is small, and a binary classification exercise does not account for time-to-event or differences in patient populations. These limitations remain even if a model achieves a high score.

| Columns | Meaning |
|---|---|
| `age`, `anaemia`, `diabetes`, `high_blood_pressure`, `sex`, `smoking` | Recorded patient characteristics; binary fields use `0` and `1` |
| `creatinine_phosphokinase`, `ejection_fraction`, `platelets`, `serum_creatinine`, `serum_sodium` | Recorded clinical measurements; consult the UCI data dictionary for units |
| `time` | Follow-up duration in days; **exclude this input** |
| `DEATH_EVENT` | Label to predict: `1` indicates death during follow-up, `0` indicates no recorded death during follow-up |

`time` is not known at the first visit. Including it in an initial-visit predictor would introduce **data leakage**: information unavailable when a prediction is made leaks into model development. Exclude it from the actual input file, not just from a chart or explanation.

## Prepare a small, reproducible experiment

A **training set** supplies examples used to build models. A separate **test set** supplies examples reserved for a final check. We will also use **cross-validation**, which repeatedly holds back part of the training set to compare candidate models without using the final test set.

Download and extract `heart_failure_clinical_records_dataset.csv` from the UCI dataset page. With Python, pandas, NumPy, and scikit-learn available, run the shared local preparation helper from this lesson directory:

```powershell
python ..\19-Azure\prepare_data.py --csv "<path-to-downloaded-csv>" --output ..\19-Azure\generated
```

Replace the placeholder with your local CSV path. The helper does not contact Azure. It validates numeric data, removes `time`, keeps the remaining 11 input features, and makes a reproducible stratified 80/20 split. **Stratified** means that both parts retain approximately the original class proportions.

You will use these generated files:

• **`generated\train\heart.csv`**: 239 training rows with the label column.

• **`generated\test\heart.csv`**: 60 held-out rows with the same columns.

• **`generated\sample-request.json`**: The held-out inputs without labels, ready for an optional endpoint test.

The helper also creates MLTable definitions for Lesson 19. An **MLTable** describes how Azure Machine Learning should read a table. Do not mix the held-out rows back into training or choose the winning model by repeatedly inspecting their results.

## Check access and costs before using Azure

The following steps use the current [studio AutoML training workflow](https://learn.microsoft.com/azure/machine-learning/how-to-use-automated-ml-for-ml-models?view=azureml-api-2). **Automated machine learning (AutoML)** tries algorithms and settings, then ranks candidates using a metric you choose. It does not make data suitable automatically or prove that a model is safe to deploy.

You need an Azure subscription, an existing Azure Machine Learning workspace or permission to create one, access to workspace storage, and available CPU compute quota in the workspace's region. Ask your course administrator for an approved learning workspace. Follow the [current resource setup guide](https://learn.microsoft.com/azure/machine-learning/quickstart-create-resources?view=azureml-api-2) only if you are authorized to create resources.

• **Training compute**: Use an approved CPU compute cluster. Start small; this dataset does not require a GPU. A cluster with minimum nodes `0` can scale down when idle, while its maximum node count limits its size.

• **Budget**: Review VM pricing and regional availability. Training, explanation jobs, storage, and deployed endpoints can incur charges. More nodes can run more trials concurrently but do not guarantee greater accuracy.

• **Identity**: Use your organization's Microsoft Entra identity and appropriate workspace permissions. Do not copy credentials, keys, account identifiers, or authentication output into this repository.

• **Cleanup**: Plan how you will remove your own learning deployment and stop unused compute before you start. Do not delete shared resources.

## Create and submit the training job

Open [Azure Machine Learning studio](https://ml.azure.com) and select the intended workspace. The steps below describe the current workflow without relying on the older screenshots retained in this folder. If labels move, consult the linked studio guide rather than selecting a different service.

First configure the data and target. Then review limits and validation before submitting; the final submission starts paid cloud work.

1. Select **Authoring > Automated ML > New automated ML job**. Choose **Train automatically** if prompted.
2. Under **Basic settings**, choose an experiment name such as `heart-failure-education`. An experiment groups related jobs; a job is one submitted training workflow.
3. Under **Task type & data**, select **Classification** and **Create** a data asset. A data asset is a named reference to data in the workspace.
4. Choose **Tabular**, **From local files**, and an approved datastore. Upload only `generated\train\heart.csv`, not the original CSV or the entire generated folder.
5. Review the comma delimiter, UTF-8 encoding, headers, column names, and numeric types. Confirm that `time` is absent and `DEATH_EVENT` contains `0` and `1`. Finish creating the asset and select it for training.
6. Under **Task settings**, choose `DEATH_EVENT` as the target column. Keep deep learning off for this small tabular exercise.
7. In additional settings, choose **AUCWeighted** as the primary metric. It summarizes how well a model ranks the classes over possible decision thresholds. It is not the percentage of predictions that are correct.
8. Under **Limits**, start with **3 trials**, **1 concurrent trial**, an experiment timeout of **30 minutes**, and a trial timeout of **10 minutes**. Disable optional ensembles where offered for this short exercise. These limits reduce work; they are not a spending cap or a guaranteed completion time.
9. Under **Validate and test**, select **k-fold cross-validation** with **5 folds**. Do not provide the held-out test data as validation data.
10. If the **Test data** feature is available, create/select a separate tabular asset from `generated\test\heart.csv`. This automatic test feature is documented as **preview**; it is optional. If it is unavailable, keep the test file for the endpoint evaluation in Lesson 19 rather than substituting training rows.
11. Select the approved CPU compute cluster. Review data, target, limits, validation, compute, and expected charges, then select **Submit training job** only when ready.

If a job fails, read its error details before resubmitting. A permission, quota, or data-format error is a setup issue to investigate—not evidence that you need more expensive hardware. Avoid leaving several accidental training jobs running.

## Compare results before considering deployment

Wait for the parent job to finish, then open **Models + child jobs**. A **trial**, also called a child job, trains one candidate. Compare the recorded validation metric, not just the algorithm's name.

Review the confusion matrix and class-specific results as well. A **confusion matrix** counts correct and incorrect predictions for each class; it can reveal missed positive cases that an overall accuracy score hides. If you request explanations, remember they can require additional paid compute and do not establish cause and effect.

Record your selected model and explain why it was chosen. If automatic testing was available, review the final held-out results once. If not, report only validation results at this stage. Neither a high validation score nor an explanation makes this dataset clinically representative.

## Optional: deploy and test an MLflow model

Deployment is optional and paid. An **endpoint** is an address that receives input and returns predictions; a **deployment** is the model and compute serving behind it. You can learn about training without keeping an online endpoint running.

Use the current [MLflow managed-online-endpoint guide](https://learn.microsoft.com/azure/machine-learning/how-to-deploy-mlflow-models-online-endpoints?view=azureml-api-2), not an Azure Container Instances web-service tutorial. **MLflow** packages the model, its input description, and its dependencies so that the service can load it consistently.

1. Open the selected child job's **Outputs + logs** and locate `outputs/mlflow-model`. Confirm that it contains `MLmodel` and `conda.yaml`. Register that folder as an **MLflow** model. Do not register only `model.pkl`.
2. In **Endpoints > Real-time endpoints > Create**, select the registered model. Use **Managed online** deployment, a unique endpoint name, and a small supported VM size with sufficient memory and quota.
3. Select **Microsoft Entra token (`aad_token`)** authentication in the endpoint options. Your identity needs permission to score the endpoint as well as manage it. Do not disable authentication or substitute a key. See the [authentication guide](https://learn.microsoft.com/azure/machine-learning/how-to-authenticate-online-endpoint?view=azureml-api-2) if these permissions are missing.
4. For this MLflow model, let the service infer the scoring script and environment from the package. Review `conda.yaml`; required AutoML inference dependencies must remain available. Do not replace them with a generic scikit-learn environment.
5. Review costs and create the deployment only when approved. Wait for successful provisioning. In **Test**, submit the contents of `generated\sample-request.json`. If studio testing is blocked by your identity permissions, use the keyless SDK invocation in Lesson 19 after the permissions are corrected.
6. Compare predictions with the labels in the held-out CSV in the same row order. A predicted `0` means the model predicts the dataset's no-recorded-death class, not that a patient is healthy. Predictions may differ between training runs.

If the model folder or dependencies differ, stop and inspect the job artifacts. Do not invent a scoring path or replace a missing package with a different version until you understand the model's requirements.

## Clean up your learning resources

Stopping requests does not stop endpoint charges. Delete your learning endpoint after testing; deleting the endpoint also removes its deployments. Verify in **Endpoints** that deletion completed, including after a failed deployment.

Cancel any jobs you no longer need. Let an approved zero-minimum training cluster scale down, and stop any notebook compute instance you started. Review stored data and model artifacts with the workspace owner: archiving an asset does not necessarily remove the underlying files or their storage charges. Delete a whole resource group only if you own it and nothing else in it is needed.

## [Post-Lecture Quiz](https://ff-quizzes.netlify.app/en/ds/quiz/35)

You have connected data preparation, model selection, validation, and optional deployment. Use the quiz to check which responsibilities remain yours even when AutoML handles the search.

For another way to repeat these steps, continue to the SDK v2 workflow in Lesson 19. Both approaches use the same classical machine learning service.

## Review and assignment

Explain why the follow-up duration was excluded and how the test rows were protected from model selection. Then describe one limitation that cannot be fixed merely by trying more algorithms.

Complete the [low-code project assignment](assignment.md). Without Azure access, prepare the same experiment plan and identify which cloud steps remain untested.
