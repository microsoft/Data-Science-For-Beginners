# Data Science in the Cloud: Azure Machine Learning SDK v2

In Lesson 18, you used a visual workflow to prepare a classification experiment. Now let's express that workflow in Python so that the choices can be reviewed and repeated. A **software development kit (SDK)** is a library that lets your code work with a service.

We use the current Azure Machine Learning **v2 interfaces** through `azure-ai-ml`. The package's release number can still begin with `1`; “SDK v2” describes its interfaces, not the package's major version. This is classical machine learning on labeled tabular data, not a generative AI or Microsoft Foundry tutorial. For those workflows, visit [Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners).

## [Pre-Lecture Quiz](https://ff-quizzes.netlify.app/en/ds/quiz/36)

Recall the role of a target column, a validation metric, and a compute limit. These choices remain important when you switch from studio controls to Python.

The [notebook](notebook.ipynb) contains the complete workflow. The [solution notebook](solution/notebook.ipynb) includes the same runnable stages with additional reasoning and an evaluation exercise. Both default to local preparation only; paid training and deployment each require an explicit switch.

## Define a careful learning experiment

Use the [UCI Heart Failure Clinical Records dataset](https://archive.ics.uci.edu/dataset/519/heart+failure+clinical+records). Its `DEATH_EVENT` label records death during follow-up among patients who already had heart failure. We are not predicting a heart attack or diagnosing heart failure.

As in [Lesson 18](../18-Low-Code/README.md), exclude `time`, the follow-up duration, because it is unavailable at an initial visit. The provided helper makes a reproducible stratified 80/20 split, leaving 239 rows for training and 60 for a held-out test. Cross-validation uses only the training rows to compare candidates. This small, educational classifier is not a clinically validated tool and does not model varying follow-up durations.

## Prepare your environment and configuration

Download and extract `heart_failure_clinical_records_dataset.csv` into this lesson directory. Open either notebook using this directory or its `solution` subdirectory as the working directory. The downloaded data and generated files are ignored by Git; do not commit them.

The local data-preparation stages were checked with the course's
[Python 3.13.5 baseline](../../INSTALLATION.md#python-3135-validation-scope).
This does not certify Azure SDK installation or cloud execution. The current
endpoint documentation requires Python 3.10 or later; check the supported versions
of all cloud packages when preparing a separate learning environment. Install
the current stable client packages through your approved package source:

```powershell
python -m pip install --upgrade azure-ai-ml azure-identity mlflow azureml-mlflow pandas numpy scikit-learn
```

This command excludes preview releases by default. The `azureml-mlflow` package is the current Azure integration for MLflow; it is not the old workspace-management SDK. Do not install legacy workspace-management packages to make v2 imports work. The workflow below follows the stable SDK v2 APIs documented in Microsoft's [AutoML guide](https://learn.microsoft.com/azure/machine-learning/how-to-configure-auto-train?view=azureml-api-2) and [MLflow endpoint guide](https://learn.microsoft.com/azure/machine-learning/how-to-deploy-mlflow-models-online-endpoints?view=azureml-api-2).

Before cloud work, obtain an approved existing regular Azure Machine Learning workspace (not a Foundry hub or project), an existing CPU training cluster, the necessary workspace/storage permissions, and available regional quota. This sample does not create a workspace, compute cluster, account, or role assignment. Configure only the current shell session, using your own values in place of these placeholders:

```powershell
$env:AZURE_SUBSCRIPTION_ID = "<subscription-id>"
$env:AZURE_RESOURCE_GROUP = "<resource-group>"
$env:AZURE_ML_WORKSPACE = "<workspace-name>"
$env:AZURE_ML_COMPUTE_NAME = "<existing-cpu-cluster-name>"
```

For the optional endpoint, also set `$env:AZURE_ML_DEPLOYMENT_VM_SIZE` to an approved supported VM size with sufficient quota and memory. VM availability varies by region. Start Jupyter from that shell so that its kernel inherits the process variables. Do not create a `.env` file or put real identifiers in notebook source or saved outputs.

Authentication uses `DefaultAzureCredential` with an existing Microsoft Entra developer sign-in. Follow your organization's [local development authentication guidance](https://learn.microsoft.com/azure/developer/python/sdk/authentication/local-development-environment) if needed. The sample never requests, prints, or stores API keys. For a production Azure-hosted application, use an explicitly configured managed identity rather than relying on a developer credential chain.

## Start with local data preparation

The helper in [`prepare_data.py`](prepare_data.py) validates numeric measurements, drops the unavailable follow-up input, and keeps labels separate from scoring inputs. You can inspect the data before any Azure package is imported or any paid work starts.

The notebooks begin with local preparation and a majority-class baseline. A **baseline** is a simple reference result: here it always predicts the most common training class. It helps you judge whether a more elaborate model adds useful performance.

```python
from prepare_data import prepare_data
train, test = prepare_data("heart_failure_clinical_records_dataset.csv", "generated")
```

This produces separate `train` and `test` folders, each with a CSV and an `MLTable` file. An **MLTable** is a short description of the data's path and reading rules. The SDK uploads only the training folder as the training input; the test data stays local until the optional scoring request.

You can check the local helper without Azure credentials or SDK packages. From this lesson directory, choose an output folder and run the focused tests:

```powershell
$env:CURRICULUM_TEST_OUTPUT = ".\generated\test-fixtures"
python -m unittest -v test_prepare_data
```

These tests check reproducible separation, feature-only scoring requests, invalid measurements, and prediction alignment. They do not train a model in Azure or verify endpoint provisioning.

## Configure and submit an AutoML job

Set `RUN_TRAINING = True` in your own notebook session only after reviewing permissions, compute, and costs. The notebook reads process variables, creates an `MLClient`, and checks the existing compute. An **MLClient** is your Python connection to the selected workspace.

The central job definition is:

```python
training_input = Input(type=AssetTypes.MLTABLE, path=str(output_dir / "train"))
job = automl.classification(
    compute=compute_name,
    experiment_name="heart-failure-education",
    training_data=training_input,
    target_column_name="DEATH_EVENT",
    primary_metric="AUC_weighted",
    n_cross_validations=5,
)
job.set_training(enable_model_explainability=False)
```

The complete imports and connection code are in the notebooks. `Input` identifies the training MLTable, `target_column_name` names the label, and `n_cross_validations=5` requests five-fold validation within the training set. `AUC_weighted` is a ranking metric, not an accuracy percentage.

The notebook then sets 3 trials, 1 concurrent trial, a 30-minute job timeout, and a 10-minute trial timeout. Ensembles and automatic explanations are disabled for this small exercise. These settings limit work, not total spending or guaranteed wall-clock time. Submission uploads data and starts paid cloud training; reviewing configuration alone does neither.

## Retrieve the selected model and its dependencies

After the job completes, MLflow's tracking client reads the parent job's `automl_best_child_run_id` tag to find the recommended trial. **Artifacts** are files saved by that trial. The notebook downloads its `outputs/mlflow-model` artifact and checks for `MLmodel`, `conda.yaml`, and the `python_function` flavor required for no-code MLflow serving.

This follows the [official AutoML SDK v2 example](https://github.com/Azure/azureml-examples/blob/main/sdk/python/jobs/automl-standalone-jobs/automl-classification-task-bankmarketing/automl-classification-task-bankmarketing.ipynb). The model is registered as `AssetTypes.MLFLOW_MODEL` from that exact child-job folder, not from an assumed parent output or a lone pickle file. If the tag or files are absent, stop and inspect the job rather than selecting an arbitrary child.

Review the generated `conda.yaml` before deployment. AutoML models can require inference libraries beyond pandas and scikit-learn. The managed MLflow deployment uses the model's recorded dependencies; do not load the fitted model in your SDK environment or replace its dependencies with guessed versions. Package availability and environment building still need to succeed in Azure.

## Optional: deploy, invoke, and evaluate

Keep `RUN_DEPLOYMENT = False` unless you have approval for a paid, continuously running endpoint. The notebook creates a unique **managed online endpoint**, deploys the registered MLflow model, and waits for provisioning to finish. There is no custom scoring script or manually fabricated inference environment.

The endpoint uses Microsoft Entra token authentication, `auth_mode="aad_token"`. Your identity needs scoring permission in addition to the permissions required to manage endpoints. See [endpoint authentication and authorization](https://learn.microsoft.com/azure/machine-learning/how-to-authenticate-online-endpoint?view=azureml-api-2); do not work around a permission error by disabling authentication.

The request uses the service's documented MLflow `input_data` format:

```python
request = make_request(test)
request_path.write_text(json.dumps(request), encoding="utf-8")
response = ml_client.online_endpoints.invoke(
    endpoint_name=endpoint_name,
    deployment_name="blue",
    request_file=str(request_path),
)
```

`make_request` supplies only the 11 input features in the training column order, with numeric values. It omits `time` and `DEATH_EVENT`. This `input_data` contract differs from a custom scoring script's request format; do not substitute another tutorial's payload.

The notebooks compare returned classes with the held-out labels, reporting accuracy, balanced accuracy, and a confusion matrix alongside the baseline. **Balanced accuracy** averages recall across classes so that a frequent class does not dominate the summary. We do not calculate test AUC from class labels: AUC requires ranking scores or probabilities.

## Clean up, including after an error

Set `DELETE_ENDPOINT = True` and run the cleanup cell as soon as testing is finished. It deletes only the unique endpoint created by this notebook and waits for deletion to complete; the endpoint's deployments are removed with it. You can run cleanup after a failed deployment because the endpoint name is assigned before creation starts. If your kernel state is lost, find your learning endpoint in studio and delete it there—do not delete a shared endpoint.

This sample reuses existing training compute and never deletes it automatically. Cancel unwanted jobs, let an approved zero-minimum cluster scale down, and stop notebook compute you started. Review uploaded data and model artifacts with the workspace owner for storage costs. Archiving an asset is not the same as deleting its stored files. Remove process variables or close the learning shell when finished; never save tokens, environment values, or cloud responses containing identifiers in the repository.

## [Post-Lecture Quiz](https://ff-quizzes.netlify.app/en/ds/quiz/37)

You have expressed the same classical learning workflow through current SDK interfaces. Use the quiz to check the distinction between configuration, paid execution, and evidence that a model generalizes.

Syntax checks and schema checks do not prove that training, model environment construction, or deployment will succeed in a particular subscription. Record the package versions and stages you actually tested when reporting results.

## Assignment and self-study

Complete the [SDK project assignment](assignment.md). Explain why the test data was not used for model selection and why a successful endpoint response does not establish clinical usefulness.

For further classical ML automation, explore the [SDK v2 pipeline tutorial](https://learn.microsoft.com/azure/machine-learning/tutorial-pipeline-python-sdk?view=azureml-api-2). For generative models and Microsoft Foundry workflows, use [Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners) rather than treating a language-model response as a statistical prediction.
