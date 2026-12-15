# Introduction to Data Science in the Cloud

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/en/17-DataScience-Cloud.0df76ac874805c14.webp)|
|:---:|
| Data Science in the Cloud: Introduction - _Sketchnote by [@nitya](https://twitter.com/nitya)_ |


In this lesson, you will learn the fundamental principles of the cloud. Then you will see why it can be useful to run your data science projects using cloud services, and we’ll look at some examples of data science projects run in the cloud. 


## [Pre-Lecture Quiz](https://ff-quizzes.netlify.app/en/ds/quiz/32)


## What Is the Cloud?

The cloud, or cloud computing, is the delivery of a wide range of pay-as-you-go computing services hosted on infrastructure over the internet. These services include storage, databases, networking, software, analytics, and intelligent services. 

We usually distinguish between public, private, and hybrid clouds as follows: 

* Public cloud: A public cloud is owned and operated by a third-party cloud service provider that delivers computing resources to the public over the internet. 
* Private cloud: Cloud computing resources used exclusively by a single business or organization, with services and infrastructure maintained on a private network. 
* Hybrid cloud: Connects private-cloud or on-premises infrastructure with public-cloud services, allowing organizations to choose where different workloads and data belong.

Most cloud computing services fall into three categories: Infrastructure as a Service (IaaS), Platform as a Service (PaaS) and Software as a Service (SaaS).

* Infrastructure as a Service (IaaS): users rent IT infrastructure such as servers and virtual machines (VMs), storage, networks, and operating systems 
* Platform as a Service (PaaS): users rent an environment for developing, testing, delivering, and managing software applications. They don’t need to worry about setting up or managing the underlying infrastructure of servers, storage, networks, and databases needed for development. 
* Software as a Service (SaaS): users get access to software applications over the internet, on demand and typically on a subscription basis. They don’t need to worry about hosting and managing the software application, the underlying infrastructure, or maintenance such as software upgrades and security patching. 

Some of the largest cloud providers are Amazon Web Services, Google Cloud Platform, and Microsoft Azure.

Responsibility is shared: even when a provider manages servers and software
updates, you still need to make appropriate decisions about data permissions, access controls,
configuration, and retention. Pay-as-you-go is not a spending cap.
Storage and a provisioned inference endpoint can continue to incur charges even when no training
job is running.

## Why Choose the Cloud for Data Science? 

Developers and IT professionals choose to work with the cloud for many reasons, including the following:

* Innovation: You can power your applications by integrating innovative services created by cloud providers directly into your apps.
* Flexibility: You only pay for the services you need and can choose from a wide range of services. You typically pay as you go and adapt your services to your changing needs. 
* Budget: You don’t need to make initial investments to purchase hardware and software or set up and run on-site data centers; you can simply pay for what you use. 
* Scalability: Your resources can scale to meet your project’s needs. This means your apps can use more or less computing power, storage, and bandwidth, adapting to external factors at any given time. 
* Productivity: You can focus on your business rather than spending time on tasks that someone else can manage, such as managing data centers. 
* Reliability: Cloud computing offers several ways to continuously back up your data, and you can set up disaster recovery plans to keep your business and services running, even in times of crisis.
* Security: You can benefit from policies, technologies, and controls that strengthen the security of your project. 

 These are some of the most common reasons people choose to use cloud services. Now that we have a better understanding of what the cloud is and its main benefits, let’s look more specifically at the work of data scientists and developers who work with data, and how the cloud can help them address some of the challenges they might face: 

* Storing large amounts of data: Instead of buying, managing, and protecting large servers, you can store your data directly in the cloud using solutions such as Azure Cosmos DB, Azure SQL Database, and Azure Data Lake Storage.
* Performing data integration: Data integration is an essential part of data science that lets you move from collecting data to taking action. With cloud data integration services, you can collect, transform, and integrate data from various sources into a single data warehouse using Data Factory. 
* Processing data: Processing vast amounts of data requires a lot of computing power, and not everyone has access to sufficiently powerful machines. That’s why many people choose to harness the cloud’s immense computing power directly to run and deploy their solutions. 
* Using data analytics services: Cloud services such as Azure Synapse Analytics, Azure Stream Analytics, and Azure Databricks can help you turn your data into actionable insights. 
* Using machine learning and data intelligence services: Instead of starting from scratch, you can use machine learning algorithms offered by the cloud provider through services such as AzureML. You can also use cognitive services such as speech-to-text, text-to-speech, computer vision, and more.

## Learning Objectives and Prerequisites

Build on the data lifecycle to explain when remote compute/and storage are useful,
compare cloud service responsibilities and costs, and identify when local
analysis is sufficient. This is a reading- and/research-based lesson: no account, deployment,
or paid resources are required. The next two lessons focus on Azure Machine
Learning for classical tabular ML.

## Examples of Data Science in the Cloud 

Let’s make this more tangible by looking at a couple of scenarios. 
 
### Real-Time Social Media Sentiment Analysis

This is a historical architecture illustration, not a runnable exercise. As of
this course review on (December 11, 2026), live X/(formerly Twitter) data requires separately
verified API access, decisions about terms, privacy,/consent, and pricing. Azure streaming
resources can also incur costs. Do not provision them for this lesson’s research
assignment; use an appropriately licensed static sample to discuss the design.

We’ll start with a scenario commonly studied by people getting started with machine learning: real-time social media sentiment analysis. 

Let’s say you run a news media website and want to use live data to understand what content might interest your readers. To find out, you can build a program that performs real-time sentiment analysis on Twitter posts about topics relevant to your readers. 

The key indicators you’ll look at are the volume of tweets on specific topics ((hashtags)) and sentiment, determined using analytics tools that perform sentiment analysis on the specified topics. 

The steps needed to create this project are as follows: 

* Create an event hub for streaming input to collect data from Twitter 
* Configure and start a Twitter client application that calls the Twitter Streaming APIs 
* Create a Stream Analytics job 
* Specify the job input and query 
* Create an output sink and specify the job output 
* Start the job 

To see the full process, check out the [documentation](https://docs.microsoft.com/azure/stream-analytics/stream-analytics-twitter-sentiment-analysis-trends?WT.mc_id=academic-77958-bethanycheum&ocid=AID30411099).

### Scientific Paper Analysis

Let’s look at another example of a project created by [Dmitry Soshnikov](http://soshnikov.com), one of the authors of this curriculum. 

Dmitry created a tool that analyzes COVID papers. By reviewing this project, you’ll see how to create a tool that extracts knowledge from scientific papers, derives insights, and helps researchers navigate large collections of papers efficiently.

Let’s look at the steps involved: 

* Extracting and preprocessing information with [Text Analytics for Health](https://docs.microsoft.com/azure/cognitive-services/text-analytics/how-tos/text-analytics-for-health?WT.mc_id=academic-77958-bethanycheum&ocid=AID3041109)
* Using [Azure ML](https://azure.microsoft.com/services/machine-learning?WT.mc_id=academic-77958-bethanycheum&ocid=AID3041109) to parallelize processing
* Storing and querying information with [Cosmos DB](https://azure.microsoft.com/services/cosmos-db?WT.mc_id=academic-77958-bethanycheum&ocid=AID3041109)
* Create an interactive dashboard for data exploration and visualization using Power BI

To see the full process, visit [Dmitry’s blog](https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/). 
 
As you can see, we can leverage cloud services in many ways to perform data science. 

## Footnote

Sources:

* https://azure.microsoft.com/overview/what-is-cloud-computing?ocid=AID3041109  
* https://docs.microsoft.com/azure/stream-analytics/stream-analytics-twitter-sentiment-analysis-trends?ocid=AID3041109  
* https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/  

## Post-Lecture Quiz

## [Post-Lecture Quiz](https://ff-quizzes.netlify.app/en/ds/quiz/33)

## Assignment

[Market Research](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->