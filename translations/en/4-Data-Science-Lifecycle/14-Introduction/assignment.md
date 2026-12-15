# Assessing a Dataset

A client has approached your team for help in investigating a taxi customer's seasonal spending habits in New York City.

They want to know: **Do yellow taxi passengers in New York City tip drivers more in the winter or summer?**

Your team is in the [Capturing](README.md#capturing) stage of the Data Science Lifecycle and you are in charge of handling the dataset. You have been provided a notebook and [data](../../../../data/taxi.csv) to explore.

In this directory is a [notebook](notebook.ipynb) that uses Python to load yellow taxi trip data from the [NYC Taxi & Limousine Commission](https://learn.microsoft.com/azure/open-datasets/dataset-taxi-yellow).
You can also open the taxi data file in a text editor or spreadsheet software like Excel.

## Instructions

- Assess whether or not the data in this dataset can help answer the question.
- Explore the [NYC Open Data catalog](https://data.cityofnewyork.us/browse). Identify an additional dataset that could potentially help answer the client's question.
- Write three questions that you would ask the client to clarify the problem.

Refer to the [data dictionary](https://www.nyc.gov/assets/tlc/downloads/pdf/data_dictionary_trip_records_yellow.pdf) and [user guide](https://www.nyc.gov/assets/tlc/downloads/pdf/trip_record_user_guide.pdf) for more information.

## Rubric

| Criterion | Exemplary | Adequate | Needs Improvement |
| --- | --- | --- | --- |
| Data suitability | Checks dates, units, missing values and the 200-row sample; distinguishes this sample from all NYC trips. Explains that recorded tips exclude cash tips. | Checks dates and relevant columns; identifies at least one limitation. | Assumes the sample represents all trips without checking. |
| Additional evidence | Cites an additional dataset and explains its join keys, coverage and how it would help answer the question. | Identifies a relevant dataset and its purpose. | Provides no source or no connection to the question. |
| Stakeholder questions | Asks three distinct questions covering the meaning of “more” (amount or percentage), population/time period and intended decision. | Asks three relevant questions with some overlap. | Asks fewer than three relevant questions. |
| Conclusion | Justifies whether more evidence is needed without claiming a causal seasonal effect. | Gives a conclusion with a limitation. | Gives an unsupported seasonal winner. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->