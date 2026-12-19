# 使用数据：非关系型数据

|![ 速写笔记： [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/zh-CN/06-NoSQL.42a91ea0cd5769fe.webp)|
|:---:|
|使用 NoSQL 数据 - _速写笔记： [@nitya](https://twitter.com/nitya)_ |

## [课前测验](https://ff-quizzes.netlify.app/en/ds/quiz/10)

数据并非只能存储在关系数据库中。本课聚焦于非关系型数据，介绍电子表格和 NoSQL 的基础知识。

## 学习目标和先修要求

在第 05 课的基础上，比较表格工作簿与 JSON 文档、使用单元格引用计算利润，并筛选文档字段。电子表格练习需要 Excel 或 LibreOffice Calc。可选的本地 Cosmos DB 练习有平台特定的要求，详见下文，且不需要 Azure 订阅。

## 电子表格

电子表格是一种熟悉的数据存储和探索方式，无需事先设置数据库。本课将介绍电子表格的基本组成部分、公式和函数。示例使用 Microsoft Excel；其他电子表格应用通常也提供类似功能，但名称可能不同。

![一个包含两个工作表的空白 Microsoft Excel 工作簿](../../../../translated_images/zh-CN/parts-of-spreadsheet.120711c82aa18a45.webp)

电子表格是一个文件，可以在计算机、设备或云端文件系统中访问。软件本身可以基于浏览器，也可以是必须安装在计算机上或下载为应用的程序。在 Excel 中，这些文件也称为 <strong>工作簿</strong> 本课其余部分将使用这一术语。

一个工作簿包含一个或多个 <strong>工作表</strong>, 每个工作表都由一个选项卡标识。工作表包含 <strong>单元格</strong>, 单元格中存放数值或公式。单元格是行与列的交点：列以字母标记，行以数字标记。例如， `B3` 是第 3 行 B 列的单元格。标题单元格用于说明行或列中的值代表什么。

为了练习这些概念，我们将使用随附的库存示例，该示例最初由 [Microsoft 模板](https://templates.office.com/).

### 管理库存 

名为“InventoryExample”的电子表格文件是一个经过格式设置的库存商品表，包含三个工作表，选项卡分别标记为“Inventory List”“Inventory Pick List”和“Bin Lookup”。Inventory List 工作表的第 4 行是标题行，用于说明标题列中各单元格的值所代表的含义。

在 Excel 中打开一份副本： `InventoryExample.xltm` 使用 <strong>禁用宏</strong>. 公式阅读练习不需要 VBA。在 LibreOffice Calc 中检查公式时，部分格式可能有所不同；加载文件或查看缓存值都不能证明公式已重新计算。

![Microsoft Excel 示例库存清单中的高亮公式](../../../../translated_images/zh-CN/formula-excel.ad1068c220892f5e.webp)

有时，单元格的值取决于其他单元格中的值。Inventory List 电子表格记录了库存中每件商品的成本，但如果我们需要知道库存中所有商品的总价值，该怎么办？ [<strong>公式</strong>](https://support.microsoft.com/en-us/office/overview-of-formulas-34519a4e-1e8d-4f4b-84d4-d642c4f63263) 对单元格数据执行操作；在此示例中，公式用于计算库存价值。此电子表格在 Inventory Value 列中使用公式，通过将 QTY 标题下的数量乘以 COST 标题下单元格中的成本，计算每件商品的价值。双击或选中单元格即可查看公式。你会发现，公式以等号开头，后面跟着计算或运算。 

![Microsoft Excel 示例库存清单中的高亮函数](../../../../translated_images/zh-CN/function-excel.be2ae4feddc10ca0.webp)

若要汇总 Inventory Value 列，请使用 Excel 的 [**SUM 函数**](https://support.microsoft.com/en-us/office/sum-function-043e1c7d-7726-4e80-8f32-07b23e057f89)。函数是一种有名称的计算；其 <strong>参数</strong> 是它使用的值或单元格区域。例如， `=SUM(D5:D10)` 会将 D5 到 D10 单元格中的值相加。在库存示例中，查看 `B3` 中的公式，了解哪些库存价值单元格参与了总计。

## NoSQL

NoSQL 是一个统称，涵盖存储非关系型数据的不同方式，可理解为“非 SQL”“非关系型”或“不仅仅是 SQL”。这类数据库系统可分为 4 种类型。

![键值数据存储的图示，展示了 4 个唯一数字键及其对应的 4 个不同值](../../../../translated_images/zh-CN/kv-db.e8f2b75686bbdfcb.webp)
> 来源： [Michał Białecki 博客](https://www.michalbialecki.com/2018/03/18/azure-cosmos-db-key-value-database-cloud/)

[键值](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data#keyvalue-data-stores) 数据库将唯一键与值配对，键是与值关联的唯一标识符。这些键值对通过 [哈希表](https://www.hackerearth.com/practice/data-structures/hash-tables/basics-of-hash-tables/tutorial/) 以及适当的哈希函数进行存储。


![图数据存储的图示，展示了人与其兴趣和所在地点之间的关系](../../../../translated_images/zh-CN/graph-db.d13629152f79a9da.webp)
> 来源： [Microsoft](https://docs.microsoft.com/en-us/azure/cosmos-db/graph/graph-introduction#graph-database-by-example)

[图](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data#graph-data-stores) 数据库描述数据中的关系，并以节点和边的集合表示。节点代表一个实体，即现实世界中存在的事物，例如学生或银行对账单。边表示两个实体之间的关系。每个节点和边都有属性，用于提供有关节点和边的其他信息。

![列式数据存储的图示，展示了一个包含两个列族（Identity 和 Contact Info）的客户数据库](../../../../translated_images/zh-CN/columnar-db.ffcfe73c3e9063a8.webp)

[列式](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data#columnar-data-stores) 数据存储像关系型数据结构一样，按列和行组织数据，但每列会划分为称为列族的组。同一列下的所有数据都相关联，并可作为一个整体进行检索和更改。 


### 使用 Azure Cosmos DB 的文档数据存储 

[文档](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data#document-data-stores) 数据存储基于键值数据存储的概念构建，由一系列字段和对象组成。本节将使用 Cosmos DB 模拟器探索文档数据库。 

Azure Cosmos DB for NoSQL 存储 JSON 文档，并支持类似 SQL 的查询语言。 `SELECT` 和 `WHERE` 在 [上一课](../05-relational-databases/README.md)中介绍过的内容看起来很熟悉，但这并非同一种 SQL 方言或关系模型。例如，Cosmos DB 的联接在单个项内进行，而不是像关系型联接那样在表之间进行。本课将使用本地 Cosmos DB Emulator 练习导入和查询文档。

文档由字段和对象值构成，字段用于说明对象值代表什么。下面是一个文档示例。

```json
{
    "firstname": "Eva",
    "age": 44,
    "id": "8c74a315-aebf-4a16-bb38-2430a9896ce5",
    "_rid": "bHwDAPQz8s0BAAAAAAAAAA==",
    "_self": "dbs/bHwDAA==/colls/bHwDAPQz8s0=/docs/bHwDAPQz8s0BAAAAAAAAAA==/",
    "_etag": "\"00000000-0000-0000-9f95-010a691e01d7\"",
    "_attachments": "attachments/",
    "_ts": 1630544034
}
```

此文档中值得关注的字段包括： `firstname`, `id`，以及 `age`。其余带下划线的字段由 Cosmos DB 生成。

#### 使用 Cosmos DB Emulator 探索数据

在本地使用 **Azure Cosmos DB for NoSQL** 模拟器，而不是付费的 Azure 帐户。 [官方设置指南](https://learn.microsoft.com/en-us/azure/cosmos-db/how-to-develop-emulator) 提供 Windows 安装程序 (64 位 Windows 10/11 或 Windows Server 2019、需要管理员权限才能安装、至少 2 GB RAM 和 10 GB 磁盘空间)。按照该指南启动模拟器并打开本地 Data Explorer。只有在你有权限更改证书和防火墙规则的计算机上才安装它。

Linux/macOS 用户应查看 [模拟器变体和限制](https://learn.microsoft.com/en-us/azure/cosmos-db/emulator) 以及 [Linux 模拟器文档](https://learn.microsoft.com/en-us/azure/cosmos-db/emulator-linux)，不要假设 Windows 步骤无需修改即可使用。不同变体的平台和功能支持各不相同。请遵循证书导入指南；不要禁用 TLS 验证。本指南中的源说明于 2026 年 12 月审核；本次更新未实际操作模拟器 UI。

模拟器会启动一个浏览器窗口，你可以在 Explorer 视图中浏览文档。

![Cosmos DB Emulator 的 Explorer 视图](../../../../translated_images/zh-CN/cosmosdb-emulator-explorer.a1c80b1347206fe2.webp)

创建名为 `SampleDB` 的本地数据库，以及名为 `Persons` 且分区键为 `/id`的容器。容器用于存放文档。为确保结果可复现，请使用 `PersonsData.json`, <strong>而不是</strong> 依赖版本的“从示例开始”数据集。使用 <strong>新建项</strong>, 一次粘贴一个对象，并添加唯一字符串 `id` (`"person-1"` 到 `"person-6"`)，然后保存。不要将外层 JSON 数组作为单个项复制进去。如果使用批量上传 UI，请确认导入的是六个独立文档，并且已生成或保留唯一字符串 ID。

![在 Cosmos DB Emulator 中浏览示例数据](../../../../translated_images/zh-CN/cosmosdb-emulator-persons.bf640586a7077c89.webp)

#### 使用 Cosmos DB Emulator 查询文档数据

我们也可以通过点击新的 SQL Query 按钮查询示例数据 (从左侧数第二个按钮).

`SELECT * FROM c` 会返回容器中的所有文档。现在添加 where 子句，找出所有年龄小于 40 的人。

`SELECT * FROM c where c.age < 40`

 ![在 Cosmos DB Emulator 中对示例数据运行 SELECT 查询，查找 age 字段值小于 40 的文档](../../../../translated_images/zh-CN/cosmosdb-emulator-persons-query.6905ebb497e3cd04.webp)

使用随附的六个人的数据时，查询会返回 <strong>四个</strong> 文档：Christophe、Prema、Arthur 和 Zoe。较早的屏幕截图使用了不同的示例；你的结果应与随附记录相符。

#### JSON 和文档

JSON 表示对象、数组和原始值。 `PersonsData.json` 文件包含上文使用的六个对象。导入前请确认 ID 是唯一字符串，并检查分区键；JSON 响应不一定自动就是有效的数据库项。

API 的 JSON 响应在成为数据库项之前可能需要处理：检查其结构、标识符、分区键和保留字段。下面的历史示例表示一条从 Microsoft Twitter 帐户获取并存储为文档的推文。

```json
{
    "created_at": "2021-08-31T19:03:01.000Z",
    "id": "1432780985872142341",
    "text": "Blank slate. Like this tweet if you’ve ever painted in Microsoft Paint before. https://t.co/cFeEs8eOPK",
    "_rid": "dhAmAIUsA4oHAAAAAAAAAA==",
    "_self": "dbs/dhAmAA==/colls/dhAmAIUsA4o=/docs/dhAmAIUsA4oHAAAAAAAAAA==/",
    "_etag": "\"00000000-0000-0000-9f84-a0958ad901d7\"",
    "_attachments": "attachments/",
    "_ts": 1630537000
}
```

此文档中值得关注的字段包括： `created_at`, `id`，以及 `text`.

这是一个 **2021 年的历史 Twitter 快照**, 并非要求你调用当前的 X/Twitter API。无需 API 帐户。导入所提供的推文对象时，请保留其字符串 `id`, `text` 和 `created_at`；省略由 Cosmos 生成的 `_rid`, `_self`, `_etag`, `_attachments` 和 `_ts` 字段。模拟器会自行生成元数据。

## 🚀 挑战


在单独的容器中使用 `TwitterData.json` 中的十条历史记录：

1. 创建一份 JSON 文件的独立工作副本。对于每个对象，保留 `id`, `text` 和 `created_at`；删除上文列出的 Cosmos 生成字段。
1. 选择 <strong>新建容器</strong>, 选择现有的 `SampleDB` 数据库，并将容器命名为 `Tweets`.
1. 将分区键设为 `/id`。确认你使用的是 <strong>本地模拟器</strong>, 而不是会产生费用的 Azure 帐户。
1. 打开 `Tweets` 并使用 <strong>上传项</strong> 导入清理后的副本。如果你的模拟器变体没有批量上传功能，请对每个对象使用 <strong>新建项</strong> 。
1. 运行 `SELECT * FROM c` 并确认有 <strong>十个独立项</strong>, 且每个项都保留其原始唯一字符串 `id`。不要将外层数组保存为单个项。

尝试运行几个 select 查询，找出 text 字段中包含 Microsoft 的文档。提示：试着使用 [LIKE 关键字](https://docs.microsoft.com/en-us/azure/cosmos-db/sql/sql-query-keywords#using-like-with-the--wildcard-character)

参考查询： `SELECT c.id, c.text FROM c WHERE c.text LIKE '%Microsoft%'`。匹配此处显示的大小写：所提供的十个推文对象中有六个包含 `Microsoft`。如果模拟器不可用，你仍然可以检查 JSON 并应用等效的 Python 筛选 (`'Microsoft' in item['text']`) 来理解数据，但这 <strong>并不能验证</strong> Cosmos 查询是否成功执行。

### 可选的运行时验证

维护者提供的辅助工具 [`validate_cosmos.py`](../../../../2-Working-With-Data/tests/validate_cosmos.py) 可针对已运行的 **NoSQL** 终结点执行这些导入和查询。在模拟器模式下，它会创建一个名称唯一的验证数据库，检查 `/id` 分区键和文档往返，然后只删除该数据库。它还会检查重复项是否因 HTTP 409 而被拒绝，以及格式错误的查询是否返回 HTTP 400。它不会安装模拟器、配置 Azure 帐户或验证 Data Explorer UI。

在代码库根目录中，将可选依赖项安装到隔离环境：

```shell
python -m pip install -r 2-Working-With-Data/tests/requirements-cosmos.txt
python 2-Working-With-Data/tests/validate_cosmos.py --run
```

运行前，请通过环境变量私下提供 `COSMOS_KEY` 并将 `COSMOS_ENDPOINT` 设为模拟器的 HTTPS 终结点 (默认值为 `https://localhost:8081/`)。请遵循官方证书导入说明； `COSMOS_CA_BUNDLE` 可以指向受信任的 PEM 证书包。切勿禁用 TLS 验证或提交密钥。预期计数为 **6 个人、4 个未满 40 岁的人、10 条推文，以及 6 条大小写敏感的 Microsoft 匹配结果**. 缺少依赖项或配置时会报告检查受阻，而不是通过。

云端测试是一条独立且经过明确授权的维护人员操作路径，使用 **无密钥 Microsoft Entra 身份验证**, 而非 `COSMOS_KEY`经授权的维护人员必须先准备一个专用的 `dsbeg-validate-*` NoSQL 帐户、一个 `dsbeg-validation-*` 数据库以及空的 `Persons`/`Tweets` 具有分区键的容器 `/id` 通过 Azure 的管理 API 创建。Entra 数据平面权限不能替代创建数据库和容器所需的管理权限。请使用 [Cosmos DB 原生数据平面角色指南](https://learn.microsoft.com/en-us/azure/cosmos-db/how-to-connect-role-based-access-control)，并将内置的“数据参与者”角色限制在该专用数据库范围内。

确认已登录的 CLI 身份和订阅后，请私下提供终结点并运行：

```shell
python 2-Working-With-Data/tests/validate_cosmos.py --run --allow-cloud --entra --subscription "<verified-subscription>" --database "<dedicated-database>" --report "<report-path>"
```

在此模式下，辅助工具只会导入和查询数据；既不会创建也不会删除已准备好的数据库。资源所有者必须删除专用帐户/资源组，并通过 `finally` 清理流程独立确认资源不存在，即使验证失败也如此。成功的 API 报告并不能证明清理已完成。绝不要为此检查授予订阅范围的权限。

云端测试可能产生费用，其结果也不能证明本地模拟器或其 UI 正常工作。常规拉取请求不得配置云资源，也不得获取 Azure 凭据。它们可以运行标准库夹具和隔离测试，并使用 `python -m unittest discover -s 2-Working-With-Data/tests -p test_cosmos.py -v`.

## [课后测验](https://ff-quizzes.netlify.app/en/ds/quiz/11)



## 复习与自学

- 这份电子表格还添加了一些本课程未涉及的格式设置和功能。Microsoft 提供了一个 [丰富的文档和视频资源库](https://support.microsoft.com/excel) ，介绍 Excel 的相关内容，感兴趣的话可以进一步了解。

- 本文档详细介绍了不同类型非关系型数据的特征： [非关系型数据与 NoSQL](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data)

- Cosmos DB 是一种基于云的非关系型数据库，也可以存储本课提到的各种 NoSQL 类型。通过此 [Cosmos DB Microsoft Learn 模块](https://docs.microsoft.com/en-us/learn/paths/work-with-nosql-data-in-azure-cosmos-db/)

## 作业

[苏打水利润](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->