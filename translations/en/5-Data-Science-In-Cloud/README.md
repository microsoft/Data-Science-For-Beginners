# Data Science in the Cloud

![cloud-picture](../../../translated_images/en/cloud-picture.f5526de3c6c6387b.webp)

> Photo by [Jelleke Vanooteghem](https://unsplash.com/@ilumire) from [Unsplash](https://unsplash.com/s/photos/cloud?orientation=landscape)

When data or training workloads outgrow a laptop, cloud resources can help.
These three lessons introduce the cloud, then explore classical tabular
classification with Azure Machine Learning Studio and the supported Python SDK
v2 (`azure-ai-ml`). The historical heart-failure dataset records **death during
follow-up among patients with heart failure**, not heart attacks or the onset of
heart failure. This is an educational example, not a clinical decision tool.

Both paths share a data/schema contract and optional managed HTTPS deployment.
Local preparation and SDK-object checks require no Azure account. Live training
and deployment require explicit workspace, permissions, quota and budget
approval; they have **not** been validated by the offline checks.

![project-schema](../../../translated_images/en/project-schema.420e56d495624541.webp)

## Topics

1. [Why use Cloud for Data Science?](17-Introduction/README.md)
2. [Data Science in the Cloud: The "Low code/No code" way ](18-Low-Code/README.md)
3. [Data Science in the Cloud: The "Azure ML SDK" way ](19-Azure/README.md)

## Optional further learning

Microsoft's [Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners)
explores building generative-AI applications. It is a separate, optional learning
path—not a prerequisite or replacement for this module's classical tabular ML
with Azure Machine Learning Studio and SDK v2.

## Credits

These lessons were written with ☁️ and 💕 by [Maud Levy](https://twitter.com/maudstweets) and [Tiffany Souterre](https://twitter.com/TiffanySouterre)

The cloud examples use the [UCI Heart failure clinical records dataset](https://archive.ics.uci.edu/dataset/519/heart+failure+clinical+records),
licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
Lesson 19 identifies the exact source file and checksum used by both cloud
lessons. The dataset also has a [Kaggle mirror shared by Larxel](https://www.kaggle.com/andrewmvd/heart-failure-clinical-data);
do not silently substitute a mirror's bytes for the checked source.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->