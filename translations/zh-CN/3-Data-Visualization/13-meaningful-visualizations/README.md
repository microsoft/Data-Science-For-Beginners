# 制作有意义的数据可视化

|![ 图解笔记绘制者： [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/zh-CN/13-MeaningfulViz.4db6f1997e519908.webp)|
|:---:|
| 有意义的数据可视化 - _图解笔记绘制者： [@nitya](https://twitter.com/nitya)_ |

> “只要对数据拷问得够久，它就会招供任何事情。”—— [罗纳德·科斯](https://en.wikiquote.org/wiki/Ronald_Coase)

数据科学家的基本技能之一，是能够创建有意义的数据可视化，帮助回答你可能提出的问题。在对数据进行可视化之前，你需要确保数据已清理并做好准备，就像之前的课程中所做的那样。之后，你就可以开始决定如何最好地呈现数据。

在本课中，你将回顾：

1. 如何选择合适的图表类型
2. 如何避免误导性的图表
3. 如何使用颜色
4. 如何设置图表样式以提高可读性
5. 何时动画或 3D 有帮助，何时会掩盖数据
6. 如何构建富有创意的可视化

## [课前测验](https://ff-quizzes.netlify.app/en/ds/quiz/24)

## 选择合适的图表类型

在之前的课程中，你尝试使用 Matplotlib 和 Seaborn 创建各种有趣的数据可视化。一般来说，你可以根据这个表格，为你提出的问题选择 [合适的图表类型](https://chartio.com/learn/charts/how-to-select-a-data-vizualization/) ：

| 你需要：               | 应使用：                 |
| -------------------------- | ------------------------------- |
| 展示随时间变化的数据趋势 | 折线图                            |
| 比较类别         | 以零为基线的条形图        |
| 比较总量与部分   | 条形图、堆叠条形图                |
| 展示关系         | 散点图；使用分面比较各组 |
| 展示分布         | 直方图、箱线图、小提琴图          |
| 展示比例           | 条形图；整体中只有少数几个部分时，可用饼图、圆环图或华夫饼图 |

> ✅ 绘图前先将数字文本转换为数值，并检查单位和缺失值。只有在连接观测值确有意义时才使用折线，例如表示时间序列；类别名称并不自动构成连续刻度。

## 避免误导

即使数据科学家谨慎地为数据选择了合适的图表，也有很多方法可以通过呈现数据来证明某个观点，而这往往会损害数据本身。误导性图表和信息图的例子数不胜数!

[![阿尔贝托·开罗所著《图表如何说谎》](../../../../translated_images/zh-CN/tornado.9f42168791208f97.webp)](https://www.youtube.com/watch?v=oX74Nge8Wkw "How charts lie")

> 🎥 点击上方图片，观看一场关于误导性图表的会议演讲

这张图根据日期反转了 X 轴，展示了与事实相反的趋势：

![错误图表 1](../../../../translated_images/zh-CN/bad-chart-1.93130f495b748bed.webp)

[这张图](https://media.firstcoastnews.com/assets/WTLV/images/170ae16f-4643-438f-b689-50d66ca6a8d8/170ae16f-4643-438f-b689-50d66ca6a8d8_1140x641.jpg) 甚至更具误导性，因为读者会被引导着向右看，并得出结论：随着时间推移，各县的 COVID 病例有所减少。事实上，仔细查看日期就会发现，日期经过了重新排列，从而造成了这种具有误导性的下降趋势。

![错误图表 2](../../../../translated_images/zh-CN/bad-chart-2.c20e36dd4e6f617c.webp)

这个例子使用了颜色和反转的垂直轴：死亡人数越多，在页面上的位置反而越低。这会让增长看起来像是在下降。图表中法律出台的时间本身，并不能证明该法律导致了变化：

![错误图表 3](../../../../translated_images/zh-CN/bad-chart-3.6865d0afac4108d7.webp)

这张奇怪的图展示了比例如何被操纵，效果十分滑稽：

![错误图表 4](../../../../translated_images/zh-CN/bad-chart-4.68cfdf4011b45447.webp)

虚假 <strong>相关性</strong> 是表面上的统计关联，并不能证明存在有意义的因果关系。 [《虚假相关》](https://tylervigen.com/spurious-correlations) 通过彼此无关的时间序列展示了这一点，例如离婚率与人造黄油消费量。还有一个 Reddit 小组专门收集 [误导性或令人困惑的图表](https://www.reddit.com/r/dataisugly/top/?t=all).

理解读者的视觉很容易被误导性图表欺骗，这一点很重要。即使数据科学家的本意是好的，选择不恰当的图表类型（例如类别过多的饼图）也可能造成误导。

## 颜色

你在上面的“佛罗里达枪支暴力”图表中看到，颜色可以为图表增添一层含义，尤其是那些并非使用 Matplotlib 和 Seaborn 等自带经过审查的颜色库和调色板的库制作的图表。如果你要手工制作图表，不妨了解一些 [色彩理论](https://colormatters.com/color-and-design/basic-color-theory)

> ✅ 不要只依赖颜色。添加直接标签、易于区分的标记形状或线条样式、足够的对比度，以及文字摘要或数据表。工具提示应作为补充，而不是替代无需悬停即可获取的信息。

颜色的含义因文化和语境而异；红色并不总是代表危险，绿色也不总是代表成功。请用标签说明颜色映射，而不要指望读者自行推断。

根据变量类型选择调色板：

| 变量 | 调色板 | 示例 |
| --- | --- | --- |
| 无序类别 | 使用彼此不同、但不暗示等级顺序的颜色 | 鸟类物种 |
| 有序数值 | 连续型：清晰地由浅到深渐变 | 从低到高的产量 |
| 围绕有意义中点的数值 | 发散型：从中性中心向两个方向延伸 | 低于或高于零的变化 |

## 设置图表样式以提高可读性

如果图表不可读，就没有意义。选择合适的尺寸，确保标签清晰易读。如果某个分类变量包含许多较长的标签（例如州名），请使用横向条形图，或将图表拆分成较小的面板。

为坐标轴添加标签，必要时提供图例，并使用工具提示帮助读者更好地理解数据。

如果标签较长，试着在旋转标签之前先换行。 [Matplotlib 的 3D 工具包](https://matplotlib.org/stable/tutorials/toolkits/mplot3d.html) 可以绘制三维数据，但透视效果可能会隐藏数据点并扭曲比较结果。除非第三个维度能回答你的问题，否则优先使用二维视图或小面板。

![3D 图](../../../../translated_images/zh-CN/3d.0cec12bcc60f0ce7.webp)

## 动画与 3D 图表展示

动画可以帮助读者理解变化过程，但也可能分散注意力，或让比较结果更难记住。设计动画图表时，请提供暂停控件、尊重减少动态效果的偏好，并提供静态摘要。

一个历史案例是《卫报》的 *《被送往别处》*, 该项目将交互式地图和图表与滚动文章结合起来，探讨将无家可归者迁往美国各地的项目。请将它视为讲故事的示例，而不是当前的库配置指南。

![运送安置](../../../../translated_images/zh-CN/busing.7b9e3b41cd4b981c.webp)

> 《被送往别处：美国如何迁移无家可归者》，来自 [《卫报》](https://www.theguardian.com/us-news/ng-interactive/2017/dec/20/bussed-out-america-moves-homeless-people-country-study)。可视化由 Nadieh Bremer 和 Shirley Wu 制作

本课不足以深入讲解这些强大的可视化库。你可以尝试在 Vue.js 应用中使用一个库来运行 D3，将《危险关系》这本书制作成动画社交网络可视化。

> *《危险关系》* (1782)（Les Liaisons Dangereuses）由 Choderlos de Laclos 创作，是一部 <strong>书信体小说</strong>: 即通过书信讲述的故事。书中人物包括瓦尔蒙子爵和梅尔特伊侯爵夫人。将寄件人和收件人映射出来，可以让你探索人物之间的通信关系，但不要把图表视为对整个故事的完整呈现。

你将使用以下工具完成一个 Web 应用： [vue-d3-network](https://github.com/emiliorizzo/vue-d3-network)、D3 和 Vue 的兼容性构建版本。一个 <strong>节点</strong> 代表一名人物；一条 <strong>链接</strong>, 或边，代表一封信。力导向模拟会移动节点，以生成清晰易读的布局。拖动节点会改变其位置，而不会改变底层的通信数据。距离是布局选择，并非友谊或重要性的度量。

本练习保留了较旧的图形组件，并非将其作为 Vue 3 的原生实现来介绍。请使用项目中已提交的依赖项，不要用外部教程中的版本替代。动画视图并未提供完整的无障碍替代方案：将其改编供他人使用时，请加入寄件人—收件人表格和文字摘要。

![《危险关系》](../../../../translated_images/zh-CN/liaisons.7b440b28f6d07ea4.webp)

## 项目：使用 D3.js 构建网络图

> 本课程文件夹中包含一个 `solution` 文件夹，其中有已完成的项目可供参考。

1. 按照起始文件夹根目录中 README.md 文件的说明操作。在安装项目依赖项之前，请确保你的计算机上已安装并运行 NPM 和 Node.js。

2. 打开 `starter/src` 文件夹。你会看到一个 `assets` 文件夹，里面有一个 .json 文件，其中包含小说中的所有信件，已编号并标注了“收件人”和“寄件人”。

3. 完成 `components/Nodes.vue` 中的代码以启用可视化。找到名为 `createLinks()` 的方法，并添加以下代码。

建立一个从每个人物姓名到其节点 ID 的查找表，然后为每封信创建一条链接。姓名必须完全匹配：数据集始终使用 `Cécile Volanges`，包括第 1 封信中的拼写 (，其原文拼写为 `Cécile de Volanges`)。创建边之前请检查两个端点；如果姓名未知，切勿用节点 0 替代，也不要重复使用前一封信的端点。

```javascript
const ids = new Map(characters.map((name, id) => [name, id]));
if (ids.size !== characters.length) {
  throw new Error("Character names must be unique");
}
this.links = letters.map((letter) => {
  if (!ids.has(letter.from) || !ids.has(letter.to)) {
    throw new Error(`Unknown character in letter ${letter.letter_num}`);
  }
  return { sid: ids.get(letter.from), tid: ids.get(letter.to) };
});
```

`Map.has` 可将未知姓名与有效 ID 区分开来 `0`。替换 `this.links` 还可以在重新构建图时避免重复边。参考解决方案将此算法提取到了 `src/graph.mjs` 中，因此无需浏览器也可以测试。从本课程目录运行 `node --test tests/graph.test.mjs`：两个数据集都必须生成 176 条正确识别的链接，涉及 15 个人物。同一人物之间的多封信仍应分别作为独立边处理。

关于 JavaScript 数组和浏览器事件的可选背景资料，请参阅 Microsoft 的 [面向初学者的 Web 开发](https://github.com/microsoft/Web-Dev-For-Beginners)。这只是对可视化练习的补充，不能替代练习本身。

在起始目录中运行 `npm run serve` 并检查图表。在解读网络图之前，先将若干条链接与信件记录进行比较。

## 🚀 挑战

上网浏览，寻找具有误导性的可视化。作者是如何欺骗用户的？这是有意为之的吗？试着修正这些可视化，展示它们应有的样子。

## [课后测验](https://ff-quizzes.netlify.app/en/ds/quiz/25)

## 复习与自学

以下是一些关于误导性数据可视化的阅读材料：

https://gizmodo.com/how-to-lie-with-data-visualization-1563576606

http://ixd.prattsi.org/2017/12/visual-lies-usability-in-deceptive-data-visualizations/

探索这些历史资产和文物的可视化：

https://handbook.pubpub.org/

阅读这篇文章，了解动画如何增强可视化效果：

https://medium.com/@EvanSinar/use-animation-to-supercharge-data-visualization-cd905a882ad4

## 作业

[构建你自己的定制可视化](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->