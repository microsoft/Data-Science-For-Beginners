# Defining Data

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/en/03-DefiningData.f800817186949e07.webp)|
|:---:|
|Defining Data - _Sketchnote by [@nitya](https://twitter.com/nitya)_ |

Data consists of facts, observations and measurements used to explore questions and support informed decisions. A **data point** is a single observation or value within a **dataset**, a collection of related data. Datasets have different formats and structures depending on their source and purpose. For example, monthly earnings might be in a spreadsheet, while a smartwatch might record heart-rate measurements in JavaScript Object Notation (**JSON**), a text format for named values and nested objects. One dataset can contain several types of data.

This lesson focuses on identifying and classifying data by its characteristics and its sources.

## Learning objectives and prerequisites

After the introductory lessons, you will classify representations, distinguish quantities from category codes, and explain primary versus secondary data from an investigator's perspective. No programming is required. Practice justifying a classification rather than memorizing extensions.

## [Pre-Lecture Quiz](https://ff-quizzes.netlify.app/en/ds/quiz/4)
## How Data is Described

### Raw Data
Raw data is data retained in the form in which it was collected, before the transformations used for an analysis. It can already have a structure: a sensor's original CSV export is still raw data. Inspect the source format, units and missing values before changing it, and preserve an original copy. Structured, semi-structured and unstructured describe organization, not whether data has been analyzed.

### Quantitative Data
Quantitative data is numerical observations within a dataset and can typically be analyzed, measured and used mathematically. Some examples of quantitative data are: a country's population, a person's height or a company's quarterly earnings. With some additional analysis, quantitative data could be used to discover seasonal trends of the Air Quality Index (AQI) or estimate the probability of rush hour traffic on a typical work day.

### Qualitative Data
Qualitative data describes categories or qualities, rather than amounts. Categories can be objectively recorded (a car's model) or subjective (a person's opinion). A phone number is an identifier, not a quantity: averaging phone numbers has no useful meaning. Store identifiers as strings to preserve leading zeroes and international prefixes. Timestamps are temporal data: differences between timestamps can measure durations. Free-text comments are qualitative content, but not necessarily a fixed set of categories.

### Structured Data
Structured data follows a defined schema, commonly rows and columns. Each column has a named meaning and expected type. Validation rules help ensure useful values: a phone-number field might require an international prefix and appropriate digit count, while storing the value as text to preserve `+` and leading zeroes. A rule should fit the purpose and the people represented, rather than assuming every country's format is the same.

A benefit of structured data is that it can be organized in such a way that it can be related to other structured data. However, because the data is designed to be organized in a specific way, making changes to its overall structure can take a lot of effort to do. For example, adding an email column to the customer spreadsheet that cannot be empty means you'll need to figure out how you'll add these values to the existing rows of customers in the dataset. 

Examples of structured data: a consistently tabular spreadsheet, a relational table, or exported bank transactions with a fixed schema. A phone number is a field value, not a dataset structure; a scanned bank statement is an image rather than a table until its content is extracted.

### Unstructured Data
Unstructured content does not directly fit a fixed table of fields. Examples include the prose in a customer comment, an audio recording, or a photograph. These files still have technical formats and encoding rules; “unstructured” does not mean “without any structure.”

To analyze this content as a table, you may first extract features such as word counts or image dimensions. Keep the original content and document how those features were derived. A sensor record with named temperature and pressure fields is usually structured or semi-structured, even if some values are missing or invalid.

Examples of unstructured data: text files, text messages, video files

### Semi-structured
Semi-structured data has features that make it a combination of structured and unstructured data. It doesn't typically conform to a format of rows and columns but is organized in a way that is considered structured and may follow a fixed format or set of rules. The structure will vary between sources, such as a well-defined hierarchy to something more flexible that allows for easy integration of new information. Metadata are indicators that help decide how the data is organized and stored and will have various names, based on the type of data. Some common names for metadata are tags, elements, entities and attributes. For example, a typical email message will have a subject, body and a set of recipients and can be organized by whom or when it was sent. 

Examples of semi-structured data: HTML and nested JavaScript Object Notation (JSON). A CSV with consistent columns is normally structured tabular data; a JSON document may also conform to a strict schema. Classify the actual representation and fields, not just the filename extension. One dataset can contain quantitative amounts, categorical identifiers, and unstructured comments together.

## Sources of Data 

A data source is where data was generated or obtained. **Primary data** is collected directly for the investigator's current study; **secondary data** was collected previously or by someone else and is reused. The distinction depends on who is asking the question and why the data was collected, not whether it arrived through an API or a file. Rainforest observations can be primary for the field research team and secondary for another team reusing them.

Databases are a common source and rely on a database management system to host and maintain the data where users use commands called queries to explore the data. Files as data sources can be audio, image, and video files as well as spreadsheets like Excel. Internet sources are a common location for hosting data, where databases as well as files can be found. Application programming interfaces, also known as APIs allow programmers to create ways to share data with external users through the internet, while the process of web scraping extracts data from a web page. The [lessons in Working with Data](../../../../../../../../../2-Working-With-Data) focus on how to use various data sources. 

## Conclusion

In this lesson we have learned:

- What data is
- How data is described
- How data is classified and categorized
- Where data can be found

## 🚀 Challenge

Use Kaggle's [dataset search tool](https://www.kaggle.com/datasets) to find 3–5 datasets. Check each dataset's license and access requirements, then classify its actual contents:

- Which fields are quantitative, qualitative or temporal? A dataset can include all three.
- Is the data structured, unstructured, or semi-structured?

## [Post-lecture quiz](https://ff-quizzes.netlify.app/en/ds/quiz/5)



## Review & Self Study

- This Microsoft Learn unit, titled [Identify data formats](https://learn.microsoft.com/en-us/training/modules/explore-core-data-concepts/2-data-formats?pivots=text) has a detailed breakdown of structured, semi-structured, and unstructured data.

## Assignment

[Classifying Datasets](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->