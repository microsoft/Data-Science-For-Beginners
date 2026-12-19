# 适合初学者的数据科学示例

欢迎来到示例目录! 此示例集简单易懂、注释详尽，旨在帮助你开始学习数据科学，即使你是完全的新手也能上手。

## 📚 这里有什么

每个示例都是独立的，并且包含：

- <strong>清晰的注释</strong> 解释每个步骤
- <strong>简单易读的代码</strong> 一次演示一个概念
- <strong>真实场景背景</strong> 帮助你了解何时以及为何使用这些技术
- <strong>预期输出</strong> 让你知道应该看到什么

## 🚀 开始使用

### 先决条件

运行这些示例之前，请确保你具备：

- 来自 [安装指南](../INSTALLATION.md)的环境：CPython 3.13.5 是可复现教学的基准版本，同时也支持 Python 3.12 和仍在维护的 3.13 补丁版本。选择较旧的确切补丁版本前，请阅读指南中的安全注意事项。
- 了解如何运行 Python 脚本

### 安装所需的库

```bash
# From the repository root, with the virtual environment active:
python -m pip install -r requirements.txt
```

### 运行这些示例

这些脚本会根据自身文件的位置查找随附的数据集，因此无论从代码库根目录还是从 `examples`运行都可以。例如：

```bash
python examples/01_hello_world_data_science.py
python examples/02_loading_data.py
python examples/03_simple_analysis.py
python examples/04_basic_visualization.py --output-dir example-output
python examples/05_real_world_example.py --output-dir example-output
```

示例 05 在介绍问题后会暂停。若要无人值守运行，请使用 `--no-pause` 。示例 04 和 05 分别会生成四张蜂蜜图表和两张鸟类图表；如果没有 `--output-dir`，图像会保存到当前目录。请勿提交生成的图表。在无头环境中，请在运行前于 shell 中设置 `MPLBACKEND=Agg` 。

预期检查点：示例 01 会报告平均值为 **87.60** ，Diana 的最高分为 **95**; ；示例 02 会加载 **443 行 13 列**; ；示例 03 会识别出 **ND** 产量为 **33,120,000 磅** （2012 年）。在随附的数据中，示例 05 会识别出疣鼻天鹅是最重的鸟类，白头海雕的翼展最大。这些是历史数据集的结果，并非当前种群或产量估算。

从 `python -m unittest discover -s scripts -p "test_examples.py"` 代码库根目录运行，以检查脚本、工作目录、重定向输出和生成的 PNG 文件。

## 📖 示例概览

### 1. Hello World——数据科学风格

**文件:** `01_hello_world_data_science.py`

你的第一个数据科学程序! 学习如何：

- 加载简单的数据集
- 显示数据的基本信息
- 打印你的第一条数据科学输出

非常适合想要亲眼看看第一个数据科学程序如何运行的初学者。

---

### 2. 加载和探索数据

**文件:** `02_loading_data.py`

学习处理数据的基础知识：

- 从 CSV 文件读取数据
- 查看数据集的前几行
- 获取数据的基本统计信息
- 了解数据类型

这通常是任何数据科学项目的第一步!

---

### 3. 简单的数据分析

**文件:** `03_simple_analysis.py`

进行你的第一次数据分析：

- 计算基本统计量 (均值、中位数、众数)
- 查找最大值和最小值
- 统计各个值出现的次数
- 根据条件筛选数据

了解如何回答有关数据的简单问题。

---

### 4. 数据可视化基础

**文件:** `04_basic_visualization.py`

创建你的第一个可视化图表：

- 绘制简单的条形图
- 创建折线图
- 生成饼图
- 将可视化图表保存为图像

学习如何通过可视化传达你的发现!

---

### 5. 使用真实数据

**文件:** `05_real_world_example.py`

通过一个完整示例综合运用所学知识：

- 从代码库加载真实数据
- 检查缺失数据，并说明适当的清理方式
- 进行分析
- 创建有意义的可视化图表
- 得出结论

此示例将展示从头到尾的完整工作流程。

---

## 🎯 如何使用这些示例

1. <strong>从头开始</strong>: 示例按难度顺序编号。先从 `01_hello_world_data_science.py` 开始，然后依次学习。

2. <strong>阅读注释</strong>: 每个文件都包含详细注释，解释代码的作用及其原因。请仔细阅读!

3. <strong>动手尝试</strong>: 试着修改代码。改变一个值会发生什么？把代码弄出问题，再试着修复——这就是学习的方式!

4. <strong>运行代码</strong>: 运行每个示例并观察输出。将它与预期结果进行比较。

5. <strong>在此基础上拓展</strong>: 理解某个示例后，试着用自己的想法对它进行扩展。

## 💡 给初学者的建议

- <strong>不要操之过急</strong>: 进入下一个示例之前，先花时间理解当前示例
- <strong>亲手输入代码</strong>: 不要只复制粘贴。亲自输入有助于学习和记忆
- <strong>查找不熟悉的概念</strong>: 如果遇到不理解的内容，可以在线搜索，或在主课程中查找
- <strong>提出问题</strong>: 加入 [专属 Discord 频道](https://aka.ms/foundry/discord) 寻求帮助
- <strong>定期练习</strong>: 尽量每天写一点代码，而不是每周只进行一次长时间练习

## 🔗 后续步骤

完成这些示例后，你就可以：

- 学习主课程中的课程内容
- 尝试每个课程文件夹中的作业
- 探索 Jupyter 笔记本，进行更深入的学习
- 创建自己的数据科学项目

## 📚 其他资源

- [主课程](../README.md) - 完整的 20 课课程
- [面向教师](../for-teachers.md) - 在课堂中使用本课程
- [Microsoft Learn](https://docs.microsoft.com/learn/) - 免费的在线学习资源
- [Python 文档](https://docs.python.org/3/) - Python 官方参考文档

## 🤝 参与贡献

发现了错误，或对新示例有想法？欢迎贡献! 请参阅我们的 [贡献指南](../CONTRIBUTING.md).

---

**祝你学习愉快! 🎉**

请记住：每位专家都曾经是初学者。一步一步来，不要害怕犯错——错误是学习过程的一部分!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->