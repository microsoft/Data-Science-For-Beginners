# 云端数据科学

![云端图片](../../../translated_images/zh-CN/cloud-picture.f5526de3c6c6387b.webp)

> 照片由 [Jelleke Vanooteghem](https://unsplash.com/@ilumire) 拍摄，来自 [Unsplash](https://unsplash.com/s/photos/cloud?orientation=landscape)

当数据或训练工作负载超出笔记本电脑的处理能力时，云资源可以派上用场。
这三节课将介绍云，然后探索经典的表格
分类，以及 Azure Machine Learning Studio 和受支持的 Python SDK
v2 (`azure-ai-ml`)。这份历史性的心力衰竭数据集记录了 **在
心力衰竭患者随访期间发生的死亡**, ，而非心脏病发作或心力衰竭的发病
。这是一个教育示例，并非临床决策工具。

两条路径共用一份数据/模式契约，并可选择托管式 HTTPS 部署。
本地准备和 SDK 对象检查不需要 Azure 帐户。实时训练
和部署则需要明确的工作区、权限、配额和预算
审批；这些内容 <strong>尚未</strong> 通过离线检查验证。

![项目架构](../../../translated_images/zh-CN/project-schema.420e56d495624541.webp)

## 主题

1. [为什么在云端进行数据科学？](17-Introduction/README.md)
2. [云端数据科学：“低代码/无代码”方式 ](18-Low-Code/README.md)
3. [云端数据科学：“Azure ML SDK”方式 ](19-Azure/README.md)

## 可选的后续学习

微软的 [面向初学者的生成式 AI](https://github.com/microsoft/generative-ai-for-beginners)
将探索如何构建生成式 AI 应用。这是一条独立的可选学习
路径，不是本模块中使用 Azure Machine Learning Studio 和 SDK v2 学习经典表格机器学习的
先修内容或替代方案。

## 致谢

这些课程由以下作者伴着 ☁️ 和 💕 编写： [Maud Levy](https://twitter.com/maudstweets) 和 [Tiffany Souterre](https://twitter.com/TiffanySouterre)

云端示例使用了 [UCI 心力衰竭临床记录数据集](https://archive.ics.uci.edu/dataset/519/heart+failure+clinical+records),
，其许可协议为 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
第 19 课指出了两节云端课程所用数据的确切源文件和校验和。该数据集也有一个
镜像版本，托管于 [由 Larxel 分享的 Kaggle 镜像](https://www.kaggle.com/andrewmvd/heart-failure-clinical-data);
请勿擅自用镜像文件替换经过校验的源文件。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->