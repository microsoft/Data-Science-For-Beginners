# Data Science in the Cloud

![cloud-picture](images/cloud-picture.jpg)

> Photo by [Jelleke Vanooteghem](https://unsplash.com/@ilumire) from [Unsplash](https://unsplash.com/s/photos/cloud?orientation=landscape)

When a dataset or training job outgrows your computer, cloud services can provide additional storage and computing resources. These three lessons introduce those services and compare a visual workflow with a Python software development kit (SDK), a library for working with a service through code.

Lessons 18 and 19 teach the same classical classification experiment in two ways: current Azure Machine Learning studio AutoML controls, then the Azure Machine Learning Python SDK v2. Both exclude follow-up duration from the input features, protect a held-out test set, and make paid online deployment optional. Review permissions, regional quota, costs, and cleanup before starting cloud work; use an approved regular Azure Machine Learning workspace, not a Foundry hub or project.

The project uses records of 299 patients who already had heart failure. Its target, `DEATH_EVENT`, indicates death during follow-up—not a future heart attack or the onset of heart failure. This small educational dataset is not a clinically validated prediction tool.

These lessons do not use a language model to calculate statistics or replace a tabular predictor. For generative AI processes and Microsoft Foundry workflows, continue with [Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners).

### Topics

1. [Why use Cloud for Data Science?](17-Introduction/README.md)
2. [Low-code classification with Azure Machine Learning studio](18-Low-Code/README.md)
3. [A repeatable classification workflow with Azure Machine Learning SDK v2](19-Azure/README.md)

### Credits
These lessons were written with ☁️ and 💕 by [Maud Levy](https://twitter.com/maudstweets) and [Tiffany Souterre](https://twitter.com/TiffanySouterre)

Data for the Heart Failure Prediction project is sourced from [
Larxel](https://www.kaggle.com/andrewmvd) on [Kaggle](https://www.kaggle.com/andrewmvd/heart-failure-clinical-data). It is licensed under the [Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/)
