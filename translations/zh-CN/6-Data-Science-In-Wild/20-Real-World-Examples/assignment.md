# 探索一个 Planetary Computer 数据集

## 说明

使用公开的 [目录](https://planetarycomputer.microsoft.com/catalog) 和
[Explorer](https://planetarycomputer.microsoft.com/explore) 来研究一个
小型、可复现的可持续发展示例。完成此核心活动无需 Azure 订阅、帐户、
应用程序或托管 Hub。

1. 阅读 [Explorer 指南](https://planetarycomputer.microsoft.com/docs/overview/explorer/)
   以及一个数据集的说明、许可证、提供方、单位和分辨率。
2. 选择 [Landsat Collection 2 Level-2](https://planetarycomputer.microsoft.com/catalog/landsat-c2-l2)
   或其他有文档说明的数据集。为构建范围有限的示例，请使用西雅图
   区域 (经度 -122.4 至 -122.2；纬度 47.5 至 47.7) 以及 2023 年 7 月。
3. 在扩大查询范围之前，先渲染单个场景。记录数据集/项目 ID、
   边界框、日期、所选波段/色标和访问日期。不要
   下载整个数据集。
4. 附上截图，并用文字描述其中相同的可见证据。
   区分你的观察结果与需要更多数据验证的假设。

### 公开元数据替代方案

以下标准库 Python 示例最多读取一页，其中包含一个
项目。它需要互联网连接，但无需登录或付费计算资源。它不会下载
卫星栅格数据，也不能证明 Explorer 已渲染这些数据。

```python
import json
from urllib.parse import urlencode
from urllib.request import urlopen

parameters = urlencode({
    "collections": "landsat-c2-l2",
    "bbox": "-122.4,47.5,-122.2,47.7",
    "datetime": "2023-07-01T00:00:00Z/2023-07-31T23:59:59Z",
    "limit": 1,
})
url = "https://planetarycomputer.microsoft.com/api/stac/v1/search?" + parameters
with urlopen(url, timeout=30) as response:
    items = json.load(response)["features"]
for item in items:
    print(item["id"], item["properties"]["datetime"], item["bbox"])
    preview = item["assets"].get("rendered_preview")
    if preview:
        print(preview["href"])
```

此查询返回了 `LC08_L2SP_046027_20230731_02_T1` 在 2026 年 12 月 11 日审核期间
。目录排序或内容可能会发生变化；请记录实际返回的项目，
而不要强行使用该 ID。场景的覆盖范围可能超出
请求的边界框。元数据描述的是一次观测，而不是环境
结论。

打开返回的 HTTPS 预览链接，即可查看该场景，无需下载
其全分辨率栅格波段。审核期间已获取并
目视检查了该示例的 1.24 MB PNG：其中可见水域、建成区、植被、
山脉和零散的明亮云层/与积雪。这些观察并不能证明
土地利用变化或气候趋势。记录返回链接中所选的红色/绿色/蓝色波段以及
颜色设置；交互式 Explorer 验收仍需
单独检查。

### 离线备用方案

如果服务、浏览器或网络不可用，请使用此处附带的历史版
Explorer 插图。请标注为 **历史插图，而非新查询**.
只描述可见内容；将未知的数据集/日期/波段详情标记为
未知，并说明你需要验证哪些信息。你可以回答相同的五个
问题，但不得声称获得了新的环境测量结果或验证了当前 UI。
。

![用于离线评议的历史版 Planetary Computer Explorer 界面](../../../../translated_images/zh-CN/planetary-computer-explorer.c1e95a9b053167d6.webp)

## 你的任务

回答以下全部五个问题：

1. 该数据集具有哪些要素、单位以及空间和/时间覆盖范围？
2. 可视化支持得出哪些观察结果？哪些仍然只是假设？
3. 这些观察结果如何为可持续发展问题提供参考？
4. 分辨率、云层、采样、日期范围或渲染会带来哪些局限？
5. 哪种替代可视化会有所帮助？它还需要哪些额外数据？

## 可选扩展

使用该数据集有文档说明的示例笔记本，在 <strong>你的本地计算机上</strong> 进行
小范围探索并创建替代可视化。请先阅读其
依赖项、下载大小和许可要求。已签名的资产 URL
可能会过期；请使用有文档说明的 Planetary Computer 签名工作流，而不要
发布令牌。本作业不要求，也未授权使用云端处理。
。

## 评分标准

| 优秀 | 合格 | 有待改进 |
| --- | --- | --- |
| 回答全部五个问题；记录可复现的查询/与渲染选项，或清楚标明使用了离线备用方案；注明许可证/和提供方；区分观察结果、不确定性与可持续发展假设；提供文字替代说明。 | 回答全部五个问题，注明来源并说明部分局限，但可复现性或解读仍需补充细节。 | 遗漏问题或来源标注；将历史图像说成新证据；或得出可视化内容无法支持的结论。 |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->