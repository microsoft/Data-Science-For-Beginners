# 苏打饮料利润

## 说明

这份 [可口可乐公司电子表格](../../../../2-Working-With-Data/06-non-relational/CocaColaCo.xlsx) 缺少一些计算结果。首先，在 Excel 或 LibreOffice Calc 中打开一个单独的副本。两者都支持基本的减法和 `AVERAGE` ，但格式可能有所不同。请保持宏处于禁用状态；本练习不需要宏。

你的任务是：

1. 计算 FY '15、'16、'17 和 '18 的毛利润
    - 毛利润 = 净营业收入 - 销售成本
1. 计算所有毛利润的平均值。试着使用函数来完成。
    - 平均值 = 毛利润总和除以财政年度数 (10)
    - 有关 [AVERAGE 函数](https://support.microsoft.com/en-us/office/average-function-047bac88-d466-426c-a32b-8f33eb960cf6)

[数据来源鸣谢 Yiyi Wang](https://www.kaggle.com/yiyiwang0826/cocacola-excel)

## 评分标准

优秀 | 合格 | 有待改进
--- | --- | -- |
所有四个缺失的利润值均使用公式计算；十年平均值引用了十个数值型利润；并且有一个结果经过独立核验 | 利润值和平均值正确，但缺少公式或独立核验 | 年份缺失、减法错误，或平均值使用了错误的范围 |

## 参考方法

对于每个财政年度列，在其毛利润行中输入 `=<revenue cell>-<cost cell>` ，然后向右填充四个缺失年份。使用 `=AVERAGE(<ten gross-profit cells>)` 作为汇总值，并检查该范围包含十个数字，而不是标签或空白单元格。选择一个已填充的单元格，验证引用指向 <strong>同一年份</strong>. `SUM` 。这十项利润的总和除以 10，应与 `AVERAGE`.

在随附的工作簿中，输入 `=I4-I5` 单元格 `I6` ，并向下填充至 `L6`。预期利润 (百万美元) 分别为 **26,812**, **25,398**, **22,155**, 以及 **20,086**. 在 `C8`, `=AVERAGE(C6:L6)` 计算结果为 **25,061.2 百万美元**. 请独立核验 `=SUM(C6:L6)/10` 。这些数值对应 FY 2009–2018，并非公司当前的财务状况。

另存一份已完成的工作簿并提交四个利润值、十年平均值、公式引用，以及截图或无障碍文本导出。成功打开 ZIP 容器并不能验证公式是否已重新计算。

如需执行可重复的维护者检查，请运行 `python 2-Working-With-Data/tests/validate_spreadsheets.py` ；在仓库根目录运行，并确保已安装 LibreOffice Calc 和 Poppler (`pdftotext` 和 `pdftoppm`) 。报告和渲染后的文件将存放在 `2-Working-With-Data/tests/artifacts/spreadsheets-*`。此无头 Calc 检查并不声称与 Excel 用户界面兼容，也不会替学习者填写原始工作簿。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->