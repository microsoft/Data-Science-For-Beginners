# Check for ansa

Dis one na continuation of di [assignment](../14-Introduction/assignment.md) wey dey di previous lesson, wey we small small check di data set. Now we go look di data well well.

Di question wey di client wan make we ansa na: **Yellow taxi passengers for New York City dey tip drivers pass for winter or summer?**

Una team dey di [Analyzing](README.md) stage for di Data Science Lifecycle, wey una go do exploratory data analysis for di dataset. Dem don give una one notebook and dataset wey get 200 taxi transactions from January and July 2019.

## Wetin to do

For dis folder, you go see one [notebook](assignment.ipynb) and data from di [Taxi & Limousine Commission](https://docs.microsoft.com/en-us/azure/open-datasets/dataset-taxi-yellow?tabs=azureml-opendatasets). Check di [dataset's dictionary](https://www1.nyc.gov/assets/tlc/downloads/pdf/data_dictionary_trip_records_yellow.pdf) and [user guide](https://www1.nyc.gov/assets/tlc/downloads/pdf/trip_record_user_guide.pdf) to sabi more about di data.


Use di techniques wey dey dis lesson to do your own EDA for di notebook (you fit add cells if you wan) and ansa di questions wey dey below:

- Wetin else for di data fit affect di tip amount?
- Which columns no go dey useful to ansa di client question?
- From wetin dem don give so far, di data dey show any evidence say people dey tip different for winter and summer?


## Marking Guide

| Criterion | Excellent | E pass well | E need improvement |
| --- | --- | --- | --- |
| Exploration wey anybody fit repeat | Notebook dey run from dis folder; e check the 200 rows, dates, missing values and units, and e explain any filtering. | Code dey run and e include basic summaries. | Person no fit repeat di results or dem no explain di filters. |
| Comparisons | E compare January and July wit summaries and one chart wey get label; e separate tip amount from tip percentage and clearly explain how e handle fares wey be zero. | E make comparison wey get label, using one suitable summary. | E compare quantities wey no match or e no make di units clear. |
| Bias and confounding | E discuss payment type (dem no dey record cash tips), fares/trip lengths and di small sample wey no represent everybody. | E explain at least one confounder wey matter or one limit of di sample. | E treat correlation as proof say season dey cause tipping. |
| Answer | E answer all three questions wit evidence and uncertainty; “evidence no dey enough” dey acceptable. | E answer di questions wit some evidence. | E force conclusion say na winter/or summer, witout evidence. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->