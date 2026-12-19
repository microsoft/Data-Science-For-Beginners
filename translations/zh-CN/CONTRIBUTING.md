# 为初学者编写数据科学课程贡献内容

感谢您有兴趣为《面向初学者的数据科学》课程贡献内容! 我们欢迎社区成员参与贡献。

## 目录

- [行为准则](#code-of-conduct)
- [我可以如何贡献？](#how-can-i-contribute)
- [开始使用](#getting-started)
- [贡献指南](#contribution-guidelines)
- [拉取请求流程](#pull-request-process)
- [风格指南](#style-guidelines)
- [贡献者许可协议](#contributor-license-agreement)

## 行为准则

本项目采用了 [Microsoft 开源行为准则](https://opensource.microsoft.com/codeofconduct/).
更多信息请参阅 [行为准则常见问题](https://opensource.microsoft.com/codeofconduct/faq/)
或联系 [opencode@microsoft.com](mailto:opencode@microsoft.com) 如有其他问题或意见，请与我们联系。

## 我可以如何贡献？

### 报告错误

有关课程或设置的问题，请在
[专用 Discord 频道](https://aka.ms/foundry/discord).
对于可复现的课程或示例错误，请先查看现有的
[问题](https://github.com/microsoft/Data-Science-For-Beginners/issues) 以避免重复。
如果不确定这是否属于错误，请在 Discord 上提问，并分享您尝试过的方法。
创建错误报告时，请尽可能提供详细信息：

- <strong>使用清晰且具有描述性的标题</strong>
- <strong>准确描述复现问题的步骤</strong>
- <strong>提供具体示例</strong> (代码片段、屏幕截图)
- <strong>描述您观察到的行为以及您预期的行为</strong>
- <strong>提供您的环境详细信息</strong> (操作系统、Python 版本、浏览器)

请勿在报告或屏幕截图中包含凭据或私人数据。请按照以下说明私下报告疑似
安全漏洞：详见 [SECURITY.md](SECURITY.md).

### 提出改进建议

欢迎提出改进建议! 提出改进建议时：

- <strong>使用清晰且具有描述性的标题</strong>
- <strong>详细描述建议的改进内容</strong>
- <strong>说明这项改进为何有用</strong>
- **如适用，请列出其他项目中的类似功能**

### 为文档做贡献

我们始终欢迎改进文档：

- <strong>修正拼写和语法错误</strong>
- <strong>让说明更加清晰</strong>
- <strong>补充缺失的文档</strong>
- <strong>更新过时的信息</strong>
- <strong>添加示例或用例</strong>

### 贡献代码

我们欢迎以下代码贡献：

- <strong>新课程或练习</strong>
- <strong>错误修复</strong>
- <strong>改进现有笔记本</strong>
- <strong>新数据集或示例</strong>
- <strong>测验应用改进</strong>

## 开始使用

### 前提条件

开始贡献之前，请确保您已具备：

1. GitHub 帐户
2. 已在您的系统上安装 Git
3. Python 3.12 或 3.13，以及根目录中的 `requirements.txt` 用于本地 Python 课程的环境
4. Node.js 和 npm (用于测验应用相关贡献)
5. 熟悉课程结构

请参阅 [INSTALLATION.md](INSTALLATION.md) 了解详细的设置说明。

### 复刻并克隆

1. <strong>复刻此代码库</strong> 到 GitHub 上
2. <strong>在本地</strong> 克隆您的复刻：
   ```bash
   git clone https://github.com/YOUR-USERNAME/Data-Science-For-Beginners.git
   cd Data-Science-For-Beginners
   ```
3. <strong>添加上游远程仓库</strong>:
   ```bash
   git remote add upstream https://github.com/microsoft/Data-Science-For-Beginners.git
   ```

### 创建分支

为您的工作创建一个新分支：

```bash
git checkout -b feature/your-feature-name
# or
git checkout -b fix/your-bug-fix
```

分支命名约定：

- `feature/` - 新功能或课程
- `fix/` - 错误修复
- `docs/` - 文档更改
- `refactor/` - 代码重构

## 贡献指南

### 课程内容

贡献课程或修改现有课程时：

1. <strong>遵循现有结构</strong>:
   - 包含课程内容的 README.md
   - 包含练习的 Jupyter 笔记本
   - 作业 (如适用)
   - 链接到课前和课后测验

2. <strong>包含以下内容</strong>:
   - 明确的学习目标
   - 循序渐进的说明
   - 带注释的代码示例
   - 供练习的题目
   - 其他资源的链接

3. <strong>确保内容无障碍</strong>:
   - 使用清晰、简单的语言
   - 为图片提供替代文本
   - 添加代码注释
   - 考虑不同的学习方式

### Jupyter 笔记本

1. <strong>清除所有输出</strong> 然后再提交：
   ```bash
   jupyter nbconvert --clear-output --inplace notebook.ipynb
   ```

2. **包含 Markdown 单元格** 并附上说明

3. <strong>使用一致的格式</strong>:
   ```python
   # Import libraries at the top
   import pandas as pd
   import numpy as np
   import matplotlib.pyplot as plt
   
   # Use meaningful variable names
   # Add comments for complex operations
   # Follow PEP 8 style guidelines
   ```

4. <strong>彻底测试您的笔记本</strong> 然后再提交

### Python 代码

遵循 [PEP 8](https://www.python.org/dev/peps/pep-0008/) 风格指南：

```python
# Good practices
import pandas as pd

def calculate_mean(data):
    """Calculate the mean of a dataset.
    
    Args:
        data (list): List of numerical values
        
    Returns:
        float: Mean of the dataset
    """
    return sum(data) / len(data)
```

### 为测验应用做贡献

修改测验应用时：

1. <strong>在本地测试</strong>:
   ```bash
   cd quiz-app
   npm ci
   npm run serve
   ```

2. <strong>运行代码检查工具</strong>:
   ```bash
   npm run lint
   ```

3. <strong>确保成功构建</strong>:
   ```bash
   npm run build
   ```

4. **遵循 Vue.js 风格指南** 以及现有模式

### 翻译

添加或更新翻译时：

1. 遵循以下目录中的结构： `translations/` 文件夹
2. 使用语言代码作为文件夹名称 (例如， `fr` 法语)
3. 保持与英文版本相同的文件结构
4. 更新测验链接，使其包含语言参数： `?loc=fr`
5. 测试所有链接和格式

## 拉取请求流程

### 提交之前

1. <strong>更新您的分支</strong> 以包含最新更改：
   ```bash
   git fetch upstream
   git rebase upstream/main
   ```

2. <strong>测试您的更改</strong>:
   - 运行所有已修改的笔记本
   - 如修改了测验应用，请进行测试
   - 确认所有链接均可正常使用
   - 检查拼写和语法错误

3. <strong>提交您的更改</strong>:
   ```bash
   git add .
   git commit -m "Brief description of changes"
   ```
   
   编写清晰的提交消息：
   - 使用现在时 (“Add feature”，而非“Added feature”)
   - 使用祈使语气 (“Move cursor to...”，而非“Moves cursor to...”)
   - 首行限制为 72 个字符
   - 适用时引用相关问题和拉取请求

4. <strong>推送到您的复刻仓库</strong>:
   ```bash
   git push origin feature/your-feature-name
   ```

### 创建拉取请求

1. 前往 [代码库](https://github.com/microsoft/Data-Science-For-Beginners)
2. 点击“Pull requests”→“New pull request”
3. 点击“compare across forks”
4. 选择您的复刻仓库和分支
5. 点击“Create pull request”

### 拉取请求标题格式

使用清晰且具有描述性的标题，并遵循以下格式：

```text
[Component] Brief description
```

示例：

- `[Lesson 7] Fix Python notebook import error`
- `[Quiz App] Add German translation`
- `[Docs] Update README with new prerequisites`
- `[Fix] Correct data path in visualization lesson`

### 拉取请求描述

在拉取请求描述中包含：

- <strong>内容</strong>: 您做了哪些更改？
- <strong>原因</strong>: 为什么需要这些更改？
- <strong>方式</strong>: 您是如何实现这些更改的？
- <strong>测试</strong>: 您是如何测试这些更改的？
- <strong>屏幕截图</strong>: 对于视觉更改，请附上屏幕截图
- <strong>相关问题</strong>: 链接到相关问题 (例如：“修复 #123")

### 审核流程

1. <strong>自动检查</strong> 将在您的拉取请求上运行
2. <strong>维护者将审核</strong> 您的贡献
3. <strong>根据反馈进行调整</strong> 并通过额外的提交完成修改
4. 批准后， <strong>维护者将合并</strong> 您的拉取请求

### 拉取请求合并后

1. 删除您的分支：
   ```bash
   git branch -d feature/your-feature-name
   git push origin --delete feature/your-feature-name
   ```

2. 更新您的复刻仓库：
   ```bash
   git checkout main
   git pull upstream main
   git push origin main
   ```

## 风格指南

### Markdown

- 统一使用标题级别
- 在各个部分之间留空行
- 使用带有语言标识符的代码块：
  ````markdown
  ```python
  import pandas as pd
  ```
  ````
- 为图片添加替代文本： `![Alt text](image.png)`
- 合理控制行长度 (大约为 80–100 个字符)

### Python

- 遵循 PEP 8 风格指南
- 使用有意义的变量名
- 为函数添加文档字符串
- 适当时添加类型提示：
  ```python
  def process_data(df: pd.DataFrame) -> pd.DataFrame:
      """Process the input dataframe."""
      return df
  ```

### JavaScript/Vue.js

- 遵循现有的 Vue.js 3 组件模式
- 使用提供的 ESLint 配置
- 编写模块化、可复用的组件
- 为复杂逻辑添加注释

### 文件组织

- 将相关文件放在一起
- 使用具有描述性的文件名
- 遵循现有目录结构
- 不要提交不必要的文件 (.DS_Store、.pyc、 node_modules、等等。)

## 贡献者许可协议

本项目欢迎各种贡献和建议。大多数贡献都需要您
同意贡献者许可协议 (CLA) 声明您有权，
并且确实授予我们使用您所贡献内容的权利。详情请访问
https://cla.microsoft.com.

提交拉取请求时，CLA-bot 会自动判断您是否需要
提供 CLA，并为拉取请求添加相应标记 (例如，标签、评论)。只需按照
机器人提供的说明操作即可。对于使用我们 CLA 的所有代码库，您只需完成一次此流程。

## 有疑问？

有关课程或设置方面的帮助，请在
[专用 Discord 频道](https://aka.ms/foundry/discord).
请参阅 [SUPPORT.md](SUPPORT.md) 以获取设置指南以及
报告可复现错误或请求新功能的说明。

## 感谢!

您的贡献让这门课程变得更好，惠及每一个人。感谢您抽出时间参与贡献!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->