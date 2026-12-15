# Classifying Datasets

## Instructions

Follow the prompts in this assignment to identify and classify the data with one of each of the following data types:

**Structure Types**: Structured, Semi-Structured, or Unstructured

**Value Types**: Qualitative or Quantitative 

**Source Types**: Primary or Secondary

State whose perspective you are using and which fields you classify. Give a one-sentence reason for each choice; mixed fields and defensible alternatives are welcome. A file extension alone does not determine the answer.

1. A company has been acquired and now has a parent company. The data scientists have received a spreadsheet of customer phone numbers from the parent company. 

Structure Type:

Value Type: 

Source Type: 

---

2. A smart watch has been collecting heart rate data from its wearer, and the raw data is in JSON format.

Structure Type:

Value Type: 

Source Type: 

---

3. A workplace survey of employee morale that is stored in a CSV file. 

Structure Type:

Value Type: 

Source Type: 

---

4. Astrophysicists are accessing a database of galaxies that has been collected by a space probe. The data contains the number of planets within in each galaxy.

Structure Type:

Value Type: 

Source Type: 

---

5. A personal finance app uses APIs to connect to a user's financial accounts in order to calculate their net worth. They can see all of their transactions in a format of rows and columns and looks similar to a spreadsheet.

Structure Type:

Value Type: 

Source Type: 

## Rubric

Exemplary | Adequate | Needs Improvement
--- | --- | -- |
Classifies all five scenarios, explains field types and investigator perspective, and justifies ambiguity | Gives defensible classifications and reasons for at least three scenarios | Gives unsupported labels or addresses fewer than three scenarios |

## Reference reasoning

1. **Customer phones**: structured spreadsheet; qualitative identifiers; secondary for the receiving analysts. Arithmetic on phone numbers is not meaningful.
2. **Watch readings**: semi-structured JSON (or structured if a fixed schema is enforced); quantitative heart rate plus temporal timestamps; primary for a wearer collecting readings for this study, secondary for a researcher reusing them.
3. **Morale survey**: structured CSV; ordinal categories for rating scales and qualitative free text. Scores require a justified analysis rather than assuming equal distances between categories. Primary for the team running the survey; secondary when reused.
4. **Galaxy database**: structured table; quantitative counts plus categorical galaxy identifiers; primary for the collecting mission's study, secondary for other analysts. Whether the measurements actually support the stated planet counts is a separate data-quality question.
5. **Finance app**: structured transaction table containing quantitative amounts, qualitative account identifiers and temporal dates. Usually secondary for the app's analysis because the bank collected the transactions.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->