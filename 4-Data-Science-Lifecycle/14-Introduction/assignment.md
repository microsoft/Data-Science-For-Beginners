# Assessing a Dataset

A client has approached your team for help in investigating a taxi customer's seasonal spending habits in New York City.

They want to know: **Do yellow taxi passengers in New York City tip drivers more in the winter or summer?**

Your team is in the [Capturing](README.md#capturing) stage of the Data Science Lifecycle and you are in charge of handling the dataset. You have been provided a notebook and [data](../../data/taxi.csv) to explore.

In this directory is a [notebook](notebook.ipynb) that uses Python to load yellow taxi trip data from the [NYC Taxi & Limousine Commission](https://docs.microsoft.com/en-us/azure/open-datasets/dataset-taxi-yellow?tabs=azureml-opendatasets).
You can also open the taxi data file in text editor or spreadsheet software like Excel.

## Instructions

- Assess whether or not the data in this dataset can help answer the question.
- **Check what tips are recorded**: The TLC data dictionary notes that `tip_amount` records credit-card tips, not cash tips. Consider how this limits a claim about all passengers, and whether to compare tip amounts or tip percentages.
- Explore the [NYC Open Data catalog](https://data.cityofnewyork.us/browse?sortBy=most_accessed&utf8=%E2%9C%93). Identify an additional dataset that could potentially be helpful in answering the client's question.
- Write 3 questions that you would ask the client for more clarification and better understanding of the problem.

Refer to the [dataset's dictionary](https://www1.nyc.gov/assets/tlc/downloads/pdf/data_dictionary_trip_records_yellow.pdf) and [user guide](https://www1.nyc.gov/assets/tlc/downloads/pdf/trip_record_user_guide.pdf) for more information about the data.

## Rubric

Exemplary | Adequate | Needs Improvement
--- | --- | -- |
Assesses data coverage and tipping limitations, proposes a relevant additional dataset, and asks three clear client questions. | Addresses all three tasks but gives limited reasoning about data limitations. | Leaves a task unanswered or draws conclusions without checking what the data records.
