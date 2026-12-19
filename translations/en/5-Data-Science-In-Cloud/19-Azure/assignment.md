# A reproducible Azure ML SDK v2 experiment

## Instructions

Use the lesson's heart-failure data, or propose another licensed tabular
classification dataset with an explicit target and prediction time. Do not use
private patient records. Prepare a data dictionary, source/license/checksum,
train/test split and a rationale for excluding leakage.

Run the local schema/payload tests and construct an SDK v2 AutoML job with
explicit data versions, validation metric and bounded compute/time settings.
Explain how you would compare with a simple baseline. Keep the final test set
out of model selection.

Only with approved workspace, permissions, quota and budget, run training and
register the selected model. Record source/split hashes, data version, parent
and child job IDs, resolved environment version, metric and model version.
Optional managed HTTPS deployment requires separate budget approval, valid
request/response checks and scoped cleanup evidence. Explain model limitations;
do not claim a clinical prediction system or guaranteed labels.

Without access, submit the local evidence and mark each live step **blocked**.
An honest offline submission can meet the learning rubric; it is not cloud
acceptance. Compare your work with [the reference](solution/notebook.ipynb).

## Rubric

| Criterion | Exemplary | Adequate | Needs Improvement |
| --- | --- | --- | --- |
| Data/evaluation design | Cites license and checksum; justifies features, prediction time, split, metric and baseline. | Defines target and split with some limitations. | Leaks target/future information or lacks provenance. |
| SDK/reproducibility | Uses SDK v2, explicit versions and passing offline schema/API checks; records live lineage or clearly blocked steps. | Builds a valid job and records most inputs. | Uses obsolete APIs or claims unexecuted steps passed. |
| Interpretation | Explains uncertainty, class imbalance and holdout use without guaranteed results. | Reports results with a limitation. | Treats ranking metrics as clinical validity or causation. |
| Cost/operations | Uses zero-min training, bounded search, optional serving and scoped cleanup receipt (or an explicit unexecuted cleanup plan). | Describes compute and cleanup but misses residual costs. | Leaves paid resources unaccounted for or proposes broad deletion. |

## Optional further learning

Microsoft's [Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners)
offers a separate application-building path. As an ungraded reading exercise,
compare its evaluation questions with this classification task's metrics and
held-out test set. Do not replace the Azure ML SDK v2 workflow or deploy
additional resources for this comparison.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->