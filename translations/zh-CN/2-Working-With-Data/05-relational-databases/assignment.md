# 显示机场数据

你已获得一个 [数据库](https://raw.githubusercontent.com/Microsoft/Data-Science-For-Beginners/main/2-Working-With-Data/05-relational-databases/airports.db) 基于 [SQLite](https://sqlite.org/index.html) 其中包含有关机场的信息。其架构如下所示。你将使用 [SQLite 扩展](https://marketplace.visualstudio.com/items?itemName=alexcvzz.vscode-sqlite&WT.mc_id=academic-77958-bethanycheum) 在 [Visual Studio Code](https://code.visualstudio.com?WT.mc_id=academic-77958-bethanycheum) 中显示不同城市的机场信息。

## 说明

开始完成此作业前，你需要完成几个步骤：安装一些工具并下载示例数据库。

### 设置系统

你可以使用 Visual Studio Code 和 SQLite 扩展与数据库进行交互。

1. 访问 [code.visualstudio.com](https://code.visualstudio.com?WT.mc_id=academic-77958-bethanycheum) 并按照说明安装 Visual Studio Code
1. 安装 [SQLite 扩展](https://marketplace.visualstudio.com/items?itemName=alexcvzz.vscode-sqlite&WT.mc_id=academic-77958-bethanycheum) 按照 Marketplace 页面上的说明安装扩展

### 下载并打开数据库

接下来，你将下载并打开数据库。

1. 下载 [GitHub 上的数据库文件](https://raw.githubusercontent.com/Microsoft/Data-Science-For-Beginners/main/2-Working-With-Data/05-relational-databases/airports.db) 并将其保存到某个目录
1. 打开 Visual Studio Code
1. 在 SQLite 扩展中打开数据库，方法是选择 **Ctl-Shift-P** (或 **Cmd-Shift-P** （在 Mac 上）) 然后输入 `SQLite: Open database`
1. 选择 <strong>从文件中选择数据库</strong> 并打开你之前下载的 **airports.db** 文件
1. 打开数据库后 (屏幕上不会出现任何更新)，请通过选择 **Ctl-Shift-P** (或 **Cmd-Shift-P** （在 Mac 上）) 并输入来创建一个新的查询窗口 `SQLite: New query`

打开后，可以使用新的查询窗口对数据库运行 SQL 语句。你可以使用命令 **Ctl-Shift-Q** (或 **Cmd-Shift-Q** （在 Mac 上）) 对数据库运行查询。

> [!NOTE] 
> 有关 SQLite 扩展的更多信息，请参阅其 [文档](https://marketplace.visualstudio.com/items?itemName=alexcvzz.vscode-sqlite&WT.mc_id=academic-77958-bethanycheum)

## 数据库架构

数据库架构是指表的设计和结构。 **airports** 数据库包含两张表， `cities`其中一张表包含英国和爱尔兰的城市列表，另一张表 `airports`则包含所有机场的列表。由于一些城市可能有多个机场，因此创建了两张表来存储这些信息。在本练习中，你将使用联接来显示不同城市的信息。

| 城市           |
| ---------------- |
| id (主键，整数) |
| city (文本)      |
| country (文本)   |

| 机场                         |
| -------------------------------- |
| id (主键，整数)                 |
| name (文本)                      |
| code (文本)                      |
| city_id (外键，指向 **Cities**) |

## 作业

创建查询以返回以下信息：

1. 所有城市名称（位于 `Cities` 表中）
1. 所有爱尔兰城市（位于 `Cities` 表中）
1. 所有机场名称及其所在城市和国家/地区
1. 伦敦（英国）的所有机场

## 评分标准

| 优秀 | 合格 | 有待改进 |
| --------- | -------- | ----------------- |
| 四条可执行的只读查询返回了所需列和正确行；并解释了未匹配的机场 | 至少三条查询可正常运行，但联接或结果解读需要进一步说明 | 正确的查询少于三条，或联接时未使用匹配键 |

## 参考查询与检查

仓库中已包含 `airports.db`；克隆后无需下载。你可以使用支持 SQLite 的编辑器或 Python 标准库 `sqlite3` 在本地进行查询。不要为了匹配计数而编辑数据库。

```sql
SELECT city FROM cities ORDER BY city;
SELECT city FROM cities WHERE country = 'Ireland' ORDER BY city;
SELECT airports.name, cities.city, cities.country
FROM airports INNER JOIN cities ON airports.city_id = cities.id
ORDER BY airports.name;
SELECT airports.name, airports.code
FROM airports INNER JOIN cities ON airports.city_id = cities.id
WHERE cities.city = 'London' AND cities.country = 'United Kingdom'
ORDER BY airports.name;
```

对于随附的版本，预期有 **170**, **16**, **180** 和 **6** 行。共有 181 个机场，但其中一个没有匹配的城市；内联接会将其排除。使用 `LEFT JOIN` 和 `WHERE cities.id IS NULL`可以找到它。若键不唯一，联接也可能增加行数，因此务必检查键，不要假定各表的行数相同。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->