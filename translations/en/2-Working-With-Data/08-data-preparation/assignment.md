# Evaluating Data from a Form

A client has been testing a [small form](../../../../2-Working-With-Data/08-data-preparation/index.html) to gather some basic data about their client base. They have brought their findings to you to validate the data they have gathered. You can open the `index.html` page in the browser to take a look at the form.

You have been provided a [dataset of CSV records](../../../../data/form.csv) that contain entries from the form as well as some basic visualizations. The client pointed out that some of the visualizations look incorrect, but they're unsure how to resolve them. You can explore it in the [assignment notebook](assignment.ipynb).

## Instructions

Use the techniques in this lesson to make recommendations about the form so it captures accurate and consistent information. 

## Rubric

Exemplary | Adequate | Needs Improvement
--- | --- | -- |
Identifies inconsistent states/months and form validation issues, proposes accessible fixes, preserves raw values, and explains missing/ambiguous entries | Finds at least two issues and suggests plausible fixes, but lacks evidence or ambiguity handling | Treats every distinct spelling as a new category or silently deletes/guessed values |

## Reference approach

The HTML is an **intentionally flawed specimen**, not a production form to deploy. Run the assignment notebook from this directory using the root Python environment; it loads 10 rows and 3 columns from `data/form.csv`.

Inspect unique `state` and `birth_month` values before cleaning. Map verified abbreviations and full state names to one canonical value, normalize whitespace/case, and validate months against a known list. Preserve the raw columns, flag unresolved values, and compare before/after counts; category totals plus missing entries must still account for all ten rows. Do not invent a person's state or birth month.

Recommend explicit field labels, clear formats, suitable select controls, keyboard access, and useful error messages. Browser validation improves feedback but must be repeated on the server in a real application. Collect only information needed for a stated purpose. Submit your mapping, revised charts, and three justified form recommendations; do not submit real customer data.

## Main-notebook challenge reference

For the separate final TODO in `notebook.ipynb`, row 13 should retain `customer_id=13` and `purchase_amount=150.00`, normalize the name to `Diana Prince`, map `U.S.A.` to `USA`, and mark age 250 as missing pending clarification. Append it with `pd.concat` and flag both normalized-name matches for review; do not discard the new purchase or assume the two records identify one person. A complete answer explains each transformation and retains all 13 IDs.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->