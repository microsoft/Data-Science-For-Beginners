# Plan and evaluate one low-code classification experiment

## Instructions

Use dataset wey dey for lesson or suggest tabular dataset wey get license and no get private information.
Describe the target, prediction time, source/license, column types and data leakage
risks. Prepare separate training and final-test data, and explain why you choose an evaluation
metric and simple baseline.

Set up (or, if you no get access, write down) one Azure ML Studio AutoML job wey get clear limits:
data wey get version, zero minimum/one maximum training node, one concurrent trial and
clear time/trial limits. To run am live, you need approved workspace, roles,
quota and budget. Record actual data/model/environment/job IDs and metrics only
if you run am; if not, mark those steps **blocked**.

Managed HTTPS deployment na optional, and dem budget am separately. If dem do am,
check request wey dem authenticate/response shape and how e handle bad input, evaluate
the final holdout without tuning am again, and verify say cleanup stay within scope. Explain why the
model no be clinical tool. No claim say any particular algorithm or label na
guaranteed.

## Rubric

| Kriterion | E pass well well | E okay | E need improvement |
| --- | --- | --- | --- |
| Data contract | E cite license/source, check schema and versions, explain prediction time and leakage wey dem exclude. | E define target and check most columns. | E no show provenance or e include future/target leakage. |
| Experiment | Settings wey person fit reproduce and wey get clear limits, validation wey get reason/holdout and baseline; e record live evidence or clear blockers. | E describe main settings but miss some limits or evidence. | E use defaults wey nobody control or make up say execution succeed. |
| Interpretation | E explain metric, imbalance, uncertainty and explanations wey no show cause and effect. | E report results with one limitation. | E treat winner for leaderboard like proof say e safe for real world. |
| Operations | Optional serving get approval; dem record cleanup wey get clear scope and costs wey remain, or dem honestly plan am but no execute am. | E include cleanup but miss some resources. | E leave resources wey still dey run without accounting for dem or suggest say make dem delete plenty things. |

## Somo wey you fit do if you like

Read Microsoft own [Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners)
make you compare how to generate content with how to predict one tabular classification target.
Dem no dey grade this separate topic here, and e no need any extra deployment;
make this assignment stay on classical Azure ML Studio.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->