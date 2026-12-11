# Low code/No code Data Science project on Azure ML

## Instructions

Follow the [lesson's current studio training workflow](README.md) with the prepared heart-failure data. Explain the target, why `time` was removed, and how the training, validation, and held-out test data differ. Record the compute and search limits you selected, and compare at least two completed candidates if the job produced them. Do not invent results when a job did not finish.

If you choose optional paid deployment, use the lesson's managed MLflow endpoint steps with Microsoft Entra authentication. Compare predictions with held-out labels and delete your learning endpoint after testing. Otherwise, describe the deployment and cleanup plan without creating an endpoint.

Before cloud work, check your Azure subscription, permissions, regional quota, and budget. Without cloud access, run the local preparation helper if possible and submit a workflow plan naming the data, target, validation approach, compute limits, optional deployment, and cleanup. Clearly label completed, planned, and blocked steps; a plan is not evidence that a model was trained or deployed. Discuss why this small educational dataset is not suitable for medical decisions.

## Rubric

| Exemplary | Adequate | Needs Improvement |
|-----------|----------|-------------------|
| Explains data preparation, validation results or planned checks, model limitations, resource costs, and cleanup. Clearly distinguishes executed work from a workflow plan. | Presents a coherent workflow or completed experiment, but gives limited reasoning about evaluation or resource management. | Leaves key workflow stages unexplained or claims training/deployment without evidence. |
