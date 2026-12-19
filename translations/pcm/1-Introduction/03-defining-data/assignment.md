# Classifying Datasets

## Instructions

Follow the prompts for this assignment to identify and classify the data, using one example of each of these data types:

**Structure Types**: Structured, Semi-Structured, or Unstructured

**Value Types**: Qualitative or Quantitative 

**Source Types**: Primary or Secondary

State whose point of view you dey use and which fields you dey classify. Give one-sentence reason for each choice; fields wey mix types and other reasonable answers dey welcome. File extension alone no dey determine the answer.

1. One company don acquire another company and now get a parent company. The data scientists don receive spreadsheet of customer phone numbers from the parent company. 

Structure Type:

Value Type: 

Source Type: 

---

2. One smart watch don dey collect heart rate data from the person wey wear am, and the raw data dey for JSON format.

Structure Type:

Value Type: 

Source Type: 

---

3. One workplace survey about employee morale wey dey stored for CSV file. 

Structure Type:

Value Type: 

Source Type: 

---

4. Astrophysicists dey access database of galaxies wey one space probe don collect. The data get the number of planets inside each galaxy.

Structure Type:

Value Type: 

Source Type: 

---

5. One personal finance app dey use APIs to connect to person financial accounts so e fit calculate their net worth. Dem fit see all their transactions as rows and columns, and e look like spreadsheet.

Structure Type:

Value Type: 

Source Type: 

## Rubric

Excellent | Okay | Needs Improvement
--- | --- | -- |
Classify all five scenarios, explain field types and the investigator point of view, and give reasons for any ambiguity | Give reasonable classifications and reasons for at least three scenarios | Give labels wey no get support, or discuss fewer than three scenarios |

## Reasoning reference

1. **Customer phone numbers**: structured spreadsheet; qualitative identifiers; secondary for the analysts wey receive am. E no make sense to do arithmetic with phone numbers.
2. **Watch readings**: semi-structured JSON (or structured if dem enforce one fixed schema); quantitative heart rate plus timestamps; primary for the person wey dey wear am and dey collect readings for this study, secondary for researcher wey reuse am.
3. **Morale survey**: structured CSV; ordinal categories for rating scales and qualitative free text. Scores need justified analysis, no be to assume say the distance between categories dey equal. Primary for the team wey run the survey; secondary when dem reuse am.
4. **Galaxy database**: structured table; quantitative counts plus categorical galaxy identifiers; primary for the study wey the mission wey collect am dey do, secondary for other analysts. Whether the measurements really support the planet counts wey dem state na separate data-quality question.
5. **Finance app**: structured transaction table wey get quantitative amounts, qualitative account identifiers and dates. Usually secondary for the app analysis because na the bank collect the transactions.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->