# 使用 R 创建可视化

英文版 R 替代内容涵盖第 09–12 课，使用与 Python 课程相同的捆绑数据集。第 13 课使用 [共享的 JavaScript 网络项目](../13-meaningful-visualizations/README.md)，而非单独的 R 应用程序。

开始之前，请准备当前受支持的 R 安装，并确保已安装 **ggplot2 4.0 或更高版本** 以及 **dplyr 1.1 或更高版本** 。请使用组织批准的 CRAN 镜像/包管理流程；分析示例不会安装软件包或下载数据。这些示例不需要 tidyverse、lubridate、colorspace、webr 或 waffle。

## 运行课程

将 R 工作目录设为包含该课程 README 的目录 (例如 `3-Data-Visualization/R/09-visualization-quantities`)。在新的 R 会话中按顺序运行其中的 `r` 代码块。诸如 `../../../data/birds.csv` 这样的数据路径都是相对于该目录的。现有插图是历史遗留内容；代码定义了当前的标签、汇总方式和图表语义。

无需安装任何内容即可检查所需的软件包：

```r
stopifnot(requireNamespace("ggplot2", quietly=TRUE),
          requireNamespace("dplyr", quietly=TRUE))
stopifnot(packageVersion("ggplot2") >= "4.0.0",
          packageVersion("dplyr") >= "1.1.0")
sessionInfo()
```

## 验证英文示例

在仓库根目录下，确保 Python 和 `Rscript` 位于 PATH 中：

```shell
python 3-Data-Visualization/tests/validate_r.py
```

运行器只提取四份英文课程 README 中的 R 代码围栏，在一个 <strong>全新</strong> `Rscript --vanilla` 进程中执行每组代码，将 ggplot 对象打印为 PDF，并检查数据集总数和汇总结果。它不会执行 shell/安装代码围栏或本地化内容。脚本、PDF 和日志写入被忽略的 `3-Data-Visualization/artifacts/r`目录；不会覆盖源笔记本或插图。

缺少 R 运行时或所需软件包属于 <strong>验证未通过</strong>, ，而不是通过。在配备 R 的计算机上运行此命令以检查你的更改；Python 笔记本或 JavaScript 测试无法验证 R。有关本地运行时可用性与已完成的 R CI 运行之间区别，请参阅仓库的 [验证记录](../../VALIDATION.md) 。

## 练习与预期结果

- [09：数量](09-visualization-quantities/README.md)：443 条鸟类物种记录；类别计数总和为 443。保留来源数据中可疑的翼展观测值。
- [10：分布](10-visualization-distributions/README.md)：1–60 g 子集包含 193 条物种记录；使用统一的分箱，并如实标注计数。
- [11：比例](11-visualization-proportions/README.md)：8,124 条蘑菇观测记录；其中 4,208 条可食用，3,916 条有毒。1,000 格华夫饼图使用明确的舍入规则。
- [12：关系](12-visualization-relationships/README.md)：626 条州级/年份蜂蜜观测记录；总量和按蜂群数加权的产量，不同于各州价格的非加权平均值。
- [13：有意义的可视化](13-meaningful-vizualizations/README.md)：共享图表练习与作业。

作业仍由学习者完成。Excel 活动是手动图表审查练习；运行这些检查并不代表完成了该活动。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->