# 可视化

![一只蜜蜂停在薰衣草花上](../../../translated_images/zh-CN/bee.0aa1d91132b12e3a.webp)
> 照片由 <a href="https://unsplash.com/@jenna2980?utm_source=unsplash&utm_medium=referral&utm_content=creditCopyText">Jenna Lee 拍摄</a> 发布于 <a href="https://unsplash.com/s/photos/bees-in-a-meadow?utm_source=unsplash&utm_medium=referral&utm_content=creditCopyText">Unsplash</a>


数据可视化是数据科学家最重要的任务之一。图片胜过千言万语，可视化可以帮助你识别数据中的各种有趣特征，例如峰值、异常值、分组、趋势等，从而帮助你理解数据想要讲述的故事。

在这五节课程中，你将探索来自自然的数据，并运用各种技巧创建有趣而精美的可视化。

请先准备 [共享的 Python 环境](../INSTALLATION.md) ，再打开笔记本 (pandas、NumPy、Matplotlib、Seaborn 和 PyWaffle)。运行每个笔记本时，请将其所在目录设为工作目录：课程 README 中的示例使用 `../../data`，而 `solution` 中的参考笔记本使用 `../../../data`。只有标题的起始笔记本会有意将分析工作留给你完成。关于 R 包、工作目录和执行检查，请参阅 [R 设置指南](R/README.md).

在仓库根目录运行针对性的 Python 检查，命令为 `python -m unittest discover -s 3-Data-Visualization/tests -v`。这些检查会运行四个参考笔记本、相关性笔记本以及英文 Python 课程中的代码围栏，将渲染后的图表保存到被忽略的 `artifacts`目录中，并检查数值结果。如需进一步练习经典预测，Microsoft 的 [面向初学者的机器学习](https://github.com/microsoft/ML-For-Beginners) 课程将进一步运用这些数据探索技能。

| 主题编号 | 主题 | 关联课程 | 作者 |
| :-----------: | :--: | :-----------: | :----: |
| 1. | 数量可视化 | <ul> <li> [Python](09-visualization-quantities/README.md)</li>  <li>[R](../../../3-Data-Visualization/R/09-visualization-quantities) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 2. | 分布可视化 | <ul> <li> [Python](10-visualization-distributions/README.md)</li>  <li>[R](../../../3-Data-Visualization/R/10-visualization-distributions) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 3. | 比例可视化 | <ul> <li> [Python](11-visualization-proportions/README.md)</li>  <li>[R](R/11-visualization-proportions/README.md) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 4. | 关系可视化 | <ul> <li> [Python](12-visualization-relationships/README.md)</li>  <li>[R](R/12-visualization-relationships/README.md) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 5. | 制作有意义的可视化 | <ul> <li> [Python](13-meaningful-visualizations/README.md)</li>  <li>[R](R/13-meaningful-vizualizations/README.md) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |

## 致谢

这些可视化课程由以下作者倾力撰写 🌸： [Jen Looper](https://twitter.com/jenlooper), [Jasleen Sondhi](https://github.com/jasleen101010) 和 [Vidushi Gupta](https://github.com/Vidushi-Gupta).

🍯 美国蜂蜜产量数据来源于 Jessica Li 在 [Kaggle](https://www.kaggle.com/jessicali9530/honey-production)上的项目。 [数据](https://usda.library.cornell.edu/concern/publications/rn301137d) 源自 [美国农业部](https://www.nass.usda.gov/About_NASS/index.php).

🍄 Agaricus/和 Lepiota 蘑菇数据来源于 [Kaggle](https://www.kaggle.com/hatterasdunton/mushroom-classification-updated-dataset)，由 Hatteras Dunton 修订。数据描述了对应于 23 种有菌褶蘑菇的假设样本，依据的是 *《奥杜邦学会北美蘑菇野外指南》* (1981)。原始数据集于 1987 年捐赠给 UCI 机器学习知识库。这是一项分析练习，并非识别可食用蘑菇的指南。

🦆 明尼苏达州鸟类数据来自 [Kaggle](https://www.kaggle.com/hannahcollins/minnesota-birds) ，由 Hannah Collins 从 [维基百科](https://en.wikipedia.org/wiki/List_of_birds_of_Minnesota) 抓取。

所有这些数据集均采用以下许可： [CC0：知识共享](https://creativecommons.org/publicdomain/zero/1.0/).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->