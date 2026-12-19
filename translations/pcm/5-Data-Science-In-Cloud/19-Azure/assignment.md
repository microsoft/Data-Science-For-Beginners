# An Azure ML SDK v2 experiment wey person fit reproduce

## Instructions

Use the lesson heart-failure data, or suggest another licensed tabular
classification dataset wey get clear target and time for prediction. No use
private patient records. Prepare one data dictionary, source/license/checksum,
train/test split and reason why you leave out data leakage.

Run di local schema/payload tests and build one SDK v2 AutoML job wey get
clear data versions, validation metric and limited compute/time settings.
Explain how you go compare am wit one simple baseline. Keep di final test set
make e stay outside model selection.

Na only when dem don approve workspace, permissions, quota and budget, run training and
register the model wey dem select. Record source/split hashes, data version, parent
and child job IDs, resolved environment version, metric and model version.
If you choose am, managed HTTPS deployment need separate budget approval, valid
request/response checks and evidence of scoped cleanup. Explain wetin model no fit do;
no claim say na clinical prediction system or guaranteed labels.

If you no get access, submit the local evidence and mark each live step as **blocked**.
If you submit honestly offline, e fit meet the learning rubric; e no be cloud
acceptance. Compare your work with [the reference](solution/notebook.ipynb).

## Rubric

| Kriterion | Excellent | E dey okay | E need improvement |
| --- | --- | --- | --- |
| Data/design wey dem use take evaluate | E cite license and checksum; e explain why e choose features, prediction time, split, metric and baseline. | E define target and split, but get some limitations. | E leak target/information wey go come later or e no show where e come from. |
| SDK/wey go make am possible to repeat | E use SDK v2, clear versions and offline schema wey pass/API checks; e record live lineage or steps wey dem clearly block. | E build valid job and record most of the inputs. | E use obsolete APIs or claim say steps wey dem never run don pass. |
| How to understand am | E explain uncertainty, class imbalance and how dem use holdout, without promising say results go happen. | E report results and mention one limitation. | E treat ranking metrics like dem prove say something valid for clinic or cause something. |
| Money/work | E use zero-min training, bounded search, optional serving and scoped cleanup receipt (or clear cleanup plan wey dem never run). | E describe compute and cleanup but miss the costs wey still remain. | E no account for resources wey cost money or suggest say dem delete plenty things. |

## Léarning wey you fit do later, if you wan

Microsoft own [Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners)
dey offer another path to build application. As exercise wey no get grade,
compare the evaluation questions with the metrics for this classification task and
the test set wey dem keep aside. No use am replace the Azure ML SDK v2 workflow or deploy
extra resources for this comparison.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->