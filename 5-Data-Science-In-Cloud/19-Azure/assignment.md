# Data Science project using Azure ML SDK

## Instructions

Work through the [SDK v2 notebook](notebook.ipynb), beginning with its local-only defaults. Explain why `time` is excluded, how the held-out rows are protected, and why the majority-class baseline is a useful comparison. Describe the AutoML task, MLTable input, target, validation metric, and search limits.

If you have approval for paid training, enable only the training stage first. Record its validation results and explain how the recommended child job's MLflow artifact is identified. Deployment remains optional. If you also enable it, compare class predictions on held-out data using accuracy, balanced accuracy, and the confusion matrix, then delete your unique learning endpoint. Do not report AUC calculated from class labels.

Without an approved Azure workspace, identity permissions, quota, or budget, keep the cloud switches off and submit the local baseline plus a plan for the cloud stages. Use the [solution](solution/notebook.ipynb) to review your reasoning. State the package versions and stages you actually tested, the blockers, the cleanup required, and the dataset's limitations. Never submit real process configuration, keys, authentication output, or account-specific endpoints in notebook source or saved outputs.

## Rubric

| Exemplary | Adequate | Needs Improvement |
|-----------|----------|-------------------|
| Explains the SDK v2 job configuration, validation strategy, model limitations, deployment prerequisites, costs, and cleanup, with evidence for executed steps or a clearly labeled plan. | Presents a coherent SDK v2 workflow but gives limited reasoning about evaluation or resource management. | Omits key configuration choices or claims execution without supporting results. |
