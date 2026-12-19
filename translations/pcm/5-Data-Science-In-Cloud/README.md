# Data Science for Cloud

![cloud-picture](../../../translated_images/pcm/cloud-picture.f5526de3c6c6387b.webp)

> Foto by [Jelleke Vanooteghem](https://unsplash.com/@ilumire) from [Unsplash](https://unsplash.com/s/photos/cloud?orientation=landscape)

When data or training work don pass wetin laptop fit handle, cloud resources fit help.
These three lessons go introduce cloud, then explore traditional table-based
classification with Azure Machine Learning Studio and the Python SDK wey dem support
v2 (`azure-ai-ml`). The historical heart-failure dataset dey record **death wey happen during
follow-up among patients wey get heart failure**, no be heart attacks or the start of
heart failure. This na example for learning, e no be tool for making clinical decisions.

Di two paths share one data/schema contract and optional managed HTTPS deployment.
Local preparation and SDK-object checks no need Azure account. Live training
and deployment need explicit workspace, permissions, quota and budget
approval; dem get **never** receive validation from di offline checks.

![project-schema](../../../translated_images/pcm/project-schema.420e56d495624541.webp)

## Tópík dem

1. [Why use Cloud for Data Science?](17-Introduction/README.md)  
2. [Data Science for Cloud: Di "Low code/No code" way](18-Low-Code/README.md)  
3. [Data Science for Cloud: Di "Azure ML SDK" way](19-Azure/README.md)  

## Nɔ lanin we yu fit do

Microsoft own [Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners)
dey explore how to build generative-AI applications. E be separate, optional learning
path—not prerequisite or replacement for the classical tabular ML wey dey this module
wit Azure Machine Learning Studio and SDK v2.

## Krediti

Dis lessons na dem write am wit ☁️ and 💕 by [Maud Levy](https://twitter.com/maudstweets) and [Tiffany Souterre](https://twitter.com/TiffanySouterre)  

Di cloud examples dey use di [UCI Heart failure clinical records dataset](https://archive.ics.uci.edu/dataset/519/heart+failure+clinical+records),
wey get license under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
Lesson 19 dey identify di exact source file and checksum wey both cloud
lessons use. Di dataset get one [Kaggle mirror wey Larxel share](https://www.kaggle.com/andrewmvd/heart-failure-clinical-data);
make una no silently use di mirror bytes instead of di checked source.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->