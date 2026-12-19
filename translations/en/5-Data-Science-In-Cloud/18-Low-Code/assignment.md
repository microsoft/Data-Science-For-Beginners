# Plan and evaluate a low-code classification experiment

## Instructions

Use the lesson dataset or propose a licensed, nonprivate tabular dataset.
Describe the target, prediction time, source/license, column types and leakage
risks. Prepare separate training and final-test data and justify an evaluation
metric and simple baseline.

Configure (or, without access, document) a bounded Azure ML Studio AutoML job:
versioned data, zero-minimum/one-maximum training node, one concurrent trial and
explicit time/trial limits. Live execution requires approved workspace, roles,
quota and budget. Record actual data/model/environment/job IDs and metrics only
if you ran it; otherwise mark those steps **blocked**.

Managed HTTPS deployment is optional and separately budgeted. If performed,
check authenticated request/response shape and malformed-input handling, evaluate
the final holdout without retuning, and verify scoped cleanup. Explain why the
model is not a clinical tool. Do not claim a particular algorithm or label is
guaranteed.

## Rubric

| Criterion | Exemplary | Adequate | Needs Improvement |
| --- | --- | --- | --- |
| Data contract | Cites license/source, checks schema and versions, explains prediction time and excluded leakage. | Defines target and checks most columns. | Lacks provenance or includes future/target leakage. |
| Experiment | Reproducible bounded settings, justified validation/holdout and baseline; records live evidence or explicit blockers. | Describes core settings but misses some limits or evidence. | Uses uncontrolled defaults or invents successful execution. |
| Interpretation | Explains metric, imbalance, uncertainty and noncausal explanations. | Reports results with one limitation. | Treats a leaderboard winner as proof of real-world safety. |
| Operations | Optional serving is authorized; scoped cleanup and residual costs are recorded, or honestly planned but not executed. | Includes cleanup but overlooks some resources. | Leaves running resources unaccounted for or proposes broad deletion. |

## Optional further learning

Read Microsoft's [Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners)
to compare generating content with predicting a tabular classification target.
This separate topic is not graded here and requires no additional deployment;
keep this assignment on classical Azure ML Studio.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->