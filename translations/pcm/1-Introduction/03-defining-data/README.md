# Defining Data

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/pcm/03-DefiningData.f800817186949e07.webp)|
|:---:|
|Defining Data - _Sketchnote by [@nitya](https://twitter.com/nitya)_ |

Data na facts, observations and measurements wey dem dey use to explore questions and support informed decisions. One **data point** na one observation or value wey dey inside one **dataset**, , wey be collection of related data. Datasets get different formats and structures depending on where dem come from and wetin dem dey used for. For example, monthly earnings fit dey inside spreadsheet, while smartwatch fit record heart-rate measurements for JavaScript Object Notation (**JSON**), wey be text format for named values and nested objects. One dataset fit contain different types of data.

Dis lesson go focus on how to sabi and classify data based on how e be and where e come from.

## Wetin you go learn and wetin you need know first

After di introductory lessons, you go classify representations, separate quantities from category codes, and explain primary versus secondary data from di investigator point of view. You no need do any programming. Practice to explain why you classify am one way, instead of memorizing extensions.

## [Pre-Lecture Quiz](https://ff-quizzes.netlify.app/en/ds/quiz/4)

## How Data is Described

### Raw Data

Raw data na data wey dem keep for the same form wey dem collect am, before dem do the changes wey dem use for analysis. E fit don already get structure: the original CSV export from sensor still be raw data. Check the source format, units and missing values before you change am, and keep one original copy. Structured, semi-structured and unstructured describe how dem arrange data, no be whether dem don analyze am.

### Quantitative Data

Quantitative data na numbers wey dey show inside dataset and people fit analyze am, measure am and use am for maths. Example be population for country, person height or company money for quarter. With small extra analysis, quantitative data fit help know seasonal pattern for Air Quality Index (AQI) or estimate how e go be for rush hour traffic for normal work day.

### Qualitative Data

Qualitative data dey describe categories or qualities, instead of amounts. Person fit record categories objectively (model of one car) or e fit dey subjective (wetin one person think). Phone number na identifier, e no be quantity: averaging phone numbers no get any useful meaning. Store identifiers as strings make dem fit preserve zeros for beginning and international prefixes. Timestamps na temporal data: differences between timestamps fit measure durations. Free-text comments na qualitative content, but e no necessarily be one fixed set of categories.

### Structured Data

Structured data dey follow one schema wey dem don define, usually rows and columns. Each column get one name wey show wetin e mean and the type of value wey dem expect. Validation rules dey help make sure say values dey useful: phone-number field fit need international prefix and correct number of digits, while you store the value as text make e preserve `+` and leading zeroes. Rule suppose match the purpose and the people wey e represent, instead of assuming say every country get the same format.

Good side of structured data be say you fit relate am to other structured data. But because e get special way wey you suppose arrange am, to change am fit hard. For example, if you wan add email column for customer spreadsheet wey no fit dey empty, you need plan how to put email address for rows wey already get customer data. 

Examples of data wey get structure na spreadsheet wey arrange things for table form consistently, relational table, or bank transactions wey export with fixed schema. Phone number na value for one field, no be structure of dataset; scanned bank statement na image, no be table until dem extract wetin dey inside.

### Unstructured Data

Kontent wey no get set arrangement no dey fit direct inside table wey get fixed fields. Examples na the write-up for customer comment, audio recording or photograph. These files still get technical formats and encoding rules; “no get set arrangement” no mean “no get any arrangement.”

To analyze dis content as table, you fit first extract features like word count or image dimensions. Keep the original content and document how you derive those features. Sensor record wey get named temperature and pressure fields dey usually structured or semi-structured, even if some values dey missing or no valid.

Example of unstructured data: text files, text messages, video files

### Semi-structured

Semi-structured data get characteristics wey combine structured and unstructured data. E no dey arrange in rows and columns like structured but e get way wey people consider organized and e fit follow fixed format or rule. Structure go different base on source, from well arranged hierarchy to flexible way wey fit easily add new info. Metadata na signs wey help decide how data take arrange and store and get different names based on data type. Some metadata names na tags, elements, entities and attributes. For example, normal email get subject, body and recipients, and you fit arrange am based on who send am or when e send. 

Examples of semi-structured data na: HTML and nested JavaScript Object Notation (JSON). A CSV wey get consistent columns dey normally be structured tabular data; a JSON document fit still follow strict schema. Classify the actual representation and fields, no be only the filename extension. One dataset fit contain quantitative amounts, categorical identifiers, and unstructured comments together.

## Sources of Data 

Data source na place wey dem generate data or get am from. **Primary data** na data wey dem collect direct for the investigator study wey e dey do now; **secondary data** na data wey dem don collect before or wey another person collect, and dem dey use am again. The difference depend on who dey ask the question and why dem collect the data, no be whether e come through API or file. Observations from rainforest fit be primary data for the field research team and secondary data for another team wey dey use dem again.

Databases popular source, dem use database management system host and manage data, users use commands called queries explore data. Files fit be audio, image, video and spreadsheets like Excel. Internet also be big place for data, where you go find databases and files. Application programming interfaces (APIs) help programmers create way to share data with outside users via internet. Web scraping na process to collect data from web page. [lessons in Working with Data](../../../../../../../../../2-Working-With-Data) dey show how to use different data sources. 

## Conclusion

For dis lesson we don learn:

- Wetin data be
- How people dey describe data
- How dem dey classify and categorize data
- Where you fit find data

## 🚀 Challenge

Use Kaggle own [tool wey dey search datasets](https://www.kaggle.com/datasets) to find 3–5 datasets. Check each dataset license and wetin you need to access am, then classify wetin dey inside am:

- Which fields be quantitative, qualitative or temporal? One dataset fit get all three.
- Data na structured, unstructured, or semi-structured?

## [Post-lecture quiz](https://ff-quizzes.netlify.app/en/ds/quiz/5)



## Review & Self Study

- Dis Microsoft Learn unit, wey dem title am [Identify data formats](https://learn.microsoft.com/en-us/training/modules/explore-core-data-concepts/2-data-formats?pivots=text), get detailed explanation of structured, semi-structured and unstructured data.

## Assignment

[Classifying Datasets](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->