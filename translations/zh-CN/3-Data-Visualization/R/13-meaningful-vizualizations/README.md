# 制作有意义的数据可视化

|![ 绘图笔记： [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../../translated_images/zh-CN/13-MeaningfulViz.4db6f1997e519908.webp)|
|:---:|
| 有意义的数据可视化 - _绘图笔记： [@nitya](https://twitter.com/nitya)_ |

> “只要对数据拷问得够久，它什么都肯招供”—— [罗纳德·科斯](https://en.wikiquote.org/wiki/Ronald_Coase)

数据科学家的基本技能之一，是能够创建有意义的数据可视化，帮助回答你可能提出的问题。在可视化数据之前，你需要确保数据已清理并做好准备，就像你在之前的课程中所做的那样。之后，你就可以开始决定如何最好地呈现数据。

本课将回顾：

1. 如何选择合适的图表类型
2. 如何避免误导性图表
3. 如何使用颜色
4. 如何设置图表样式以提高可读性
5. 动画或 3D 何时有帮助，何时会掩盖数据
6. 如何构建创意可视化

## [课前测验](https://ff-quizzes.netlify.app/en/ds/quiz/24)

## 选择合适的图表类型

在之前的课程中，你使用 ggplot2 和 base R 创建了图表。请使用此表，选择 [合适的图表类型](https://chartio.com/learn/charts/how-to-select-a-data-vizualization/) 来回答你提出的问题：

| 你需要：               | 应使用：                 |
| -------------------------- | ------------------------------- |
| 展示随时间变化的数据趋势 | 折线图                            |
| 比较类别         | 以零为基线的条形图        |
| 比较总量及其组成部分   | 条形图、堆叠条形图                |
| 展示关系         | 散点图；使用分面比较各组 |
| 展示分布         | 直方图、箱线图、小提琴图          |
| 展示比例           | 条形图；若整体只有少数几个组成部分，可用饼图、圆环图或华夫图 |

> ✅ 绘图前先将数字文本转换为数值，并检查单位和缺失值。只有在连接观测值有意义时才使用折线，例如时间序列；类别名称并非天然构成连续刻度。

## 避免误导

即使数据科学家谨慎地为数据选择了合适的图表，也有许多方法可以把数据呈现成有利于证明某种观点的样子，而代价往往是歪曲数据本身。误导性图表和信息图的例子有很多!

[![《图表如何说谎》，作者：Alberto Cairo](../../../../../translated_images/zh-CN/tornado.2880ffc7f135f82b.webp)](https://www.youtube.com/watch?v=oX74Nge8Wkw "How charts lie")

> 🎥 点击上方图片，观看一场关于误导性图表的会议演讲

这张图根据日期反转了 X 轴，展示出与事实相反的趋势：

![错误图表 1](../../../../../translated_images/zh-CN/bad-chart-1.596bc93425a8ac30.webp)

[这张图](https://media.firstcoastnews.com/assets/WTLV/images/170ae16f-4643-438f-b689-50d66ca6a8d8/170ae16f-4643-438f-b689-50d66ca6a8d8_1140x641.jpg) 甚至更具误导性，因为人们的视线会被引向右侧，从而得出结论：随着时间推移，各县的 COVID 病例数都在下降。事实上，仔细查看日期就会发现，日期经过了重新排列，制造出了这种误导性的下降趋势。

![错误图表 2](../../../../../translated_images/zh-CN/bad-chart-2.62edf4d2f30f4e51.webp)

这个例子使用了颜色和反转的垂直轴：死亡人数越多，显示位置反而越靠下。这会让上升趋势看起来像下降趋势。图表中某项法律实施的时间本身，并不能证明该法律导致了变化：

![错误图表 3](../../../../../translated_images/zh-CN/bad-chart-3.e201e2e915a230bc.webp)

这张奇怪的图展示了比例可以如何被操纵，效果令人捧腹：

![错误图表 4](../../../../../translated_images/zh-CN/bad-chart-4.8872b2b881ffa96c.webp)

一种 <strong>虚假相关</strong> 是指表面上的统计关联，但这并不能证明存在有意义的因果关系。 [《虚假相关》](https://tylervigen.com/spurious-correlations) 用互不相关的时间序列来说明这一点，例如离婚率和人造黄油消费量。Reddit 上还有一个小组收集 [具有误导性或令人困惑的图表](https://www.reddit.com/r/dataisugly/top/?t=all).

了解人眼多么容易被误导性图表欺骗，这一点很重要。即使数据科学家的本意是好的，选择不恰当的图表类型（例如用饼图展示过多类别）也可能造成误导。

## 颜色

你在上面的“佛罗里达枪支暴力”图表中看到了颜色如何为图表增添一层含义，尤其是那些没有使用 ggplot2 和 RColorBrewer 等库制作的图表；这些库提供了各种经过审慎挑选的颜色库和调色板。如果你要手动绘制图表，可以稍微了解一下 [色彩理论](https://colormatters.com/color-and-design/basic-color-theory)

> ✅ 不要只依赖颜色。添加直接标签、易于区分的标记形状或线条样式、足够的对比度，以及文字摘要或数据表。工具提示应作为补充，而不能取代无需悬停即可获取的信息。

颜色的含义因文化和情境而异；红色并不总是代表危险，绿色也不总是代表成功。应通过标签说明颜色所代表的含义，而不是指望读者自行推断。

根据变量类型选择调色板：

| 变量 | 调色板 | 示例 |
| --- | --- | --- |
| 无序类别 | 使用不同颜色，但不暗示等级顺序 | 鸟类物种 |
| 有序数值 | 顺序渐变：从浅到深的清晰变化 | 从低到高的产量 |
| 围绕有意义的中点分布的数值 | 发散渐变：从中性中心向两个方向变化 | 低于或高于零的变化 |

## 设置图表样式以提高可读性

图表如果无法读懂，就没有意义。选择合适的尺寸，确保标签清晰易读。如果某个分类变量包含许多较长的标签（例如州名），请使用横向条形图，或将图表拆分成较小的面板。

为坐标轴添加标签，必要时提供图例，并提供工具提示以帮助读者理解数据。

如果标签较长，可以先尝试换行，再考虑旋转标签。可选的 [plot3D 软件包](https://cran.r-project.org/web/packages/plot3D/index.html) 可以绘制三维数据，但透视效果可能会遮住数据点并扭曲比较结果。除非第三个维度能回答你的问题，否则请优先使用二维视图或小面板。本课不要求安装 plot3D。

![3D 图](../../../../../translated_images/zh-CN/3d.db1734c151eee87d.webp)

## 动画和 3D 图表展示

动画可以帮助读者了解变化过程，但也可能分散注意力，或让人更难记住并比较数据。设计动画图表时，请提供暂停控件、尊重减少动态效果的偏好，并提供静态摘要。

一个历史案例是《卫报》的 *《迁徙之路》*, 该项目结合交互式地图和图表以及滚动文章，探讨美国各地将无家可归者转移安置的项目。请将其视为讲述故事的案例，而不是当前的库配置指南。

![转运](../../../../../translated_images/zh-CN/busing.8157cf1bc89a3f65.webp)

> 《迁徙之路：美国如何转移无家可归者》，来自 [《卫报》](https://www.theguardian.com/us-news/ng-interactive/2017/dec/20/bussed-out-america-moves-homeless-people-country-study)。可视化由 Nadieh Bremer 和 Shirley Wu 制作

本课无法深入讲解这些强大的可视化库，但你可以尝试在 Vue.js 应用中使用某个库运行 D3，展示《危险关系》一书中的动画社交网络。

> *《危险关系》* (1782)（Les Liaisons Dangereuses），作者 Choderlos de Laclos，是一部 <strong>书信体小说</strong>: 也就是通过信件讲述的故事。书中人物包括瓦尔蒙子爵和梅尔特伊侯爵夫人。绘制寄件人与收件人之间的关系，可以让你探索谁与谁通信，但不要把图表当作对故事的完整描述。

你将使用以下内容完成一个 Web 应用： [vue-d3-network](https://github.com/emiliorizzo/vue-d3-network)、D3 和 Vue 的兼容性构建版本。一个 <strong>节点</strong> 代表一个人物；一条 <strong>连接</strong>, 或边，代表一封信。力导向模拟会移动节点，以生成易读的布局。拖动节点会改变其位置，而不会改变底层通信数据。节点间的距离是布局选择，并非友谊或重要性的度量。

本练习保留了较旧的图形组件，并非将其作为 Vue 3 原生实现来介绍。请使用仓库中已固定的项目依赖，不要用外部教程中的版本替代。动画视图无法提供完整的无障碍替代方案：如要将其改编后供他人使用，请加入寄件人—收件人表格和文字摘要。

![《危险关系》](../../../../../translated_images/zh-CN/liaisons.90ce7360bcf84765.webp)

## 项目：使用 D3.js 构建网络图

> 本 R 学习路线与 JavaScript 学习路线共用 [起始项目](../../13-meaningful-visualizations/starter/README.md) 和 [解决方案](../../13-meaningful-visualizations/solution/README.md) ；没有单独的本地 Web 应用。

1. 按照上方链接的共享起始项目 README 中的说明操作。安装项目依赖之前，请确保已安装 npm 和受支持的 Node.js 版本。

2. 打开 `3-Data-Visualization/13-meaningful-visualizations/starter/src`。其中的 `assets` 文件夹包含信件，文件以数字编号，并标注了“收件人”和“寄件人”。

3. 在 `createLinks()` 中完成 `components/Nodes.vue` ，使用下方的查找表。名称必须完全一致；两个数据集都统一使用 `Cécile Volanges` (包括第 1 封信中原本拼写为 `Cécile de Volanges`).

建立人物名称到节点 ID 的查找表，然后在 `links` 数组中为每封信创建一个条目。遇到无法识别的名称时应拒绝处理，不要悄悄将信件连到错误的人物：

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

使用 `Map.has`检查成员关系：节点 ID `0` 有效，但遇到未知名称时必须报错，不能重复使用上一封信的端点。重建时应替换数组，而不是重复添加边。有关图表回归测试命令以及预期的 15 个节点和 176 条连接，请参阅 [共享课程](../../13-meaningful-visualizations/README.md) 。

运行 `npm run serve` 并检查图表。在解读网络之前，先将几条连接与信件记录进行比对。

## 🚀 挑战

在互联网上浏览，寻找具有误导性的可视化。作者是如何误导用户的？这是有意为之的吗？试着修正这些可视化，让它们呈现出应有的样子。

## [课后测验](https://ff-quizzes.netlify.app/en/ds/quiz/25)

## 复习与自学

以下是一些关于误导性数据可视化的阅读材料：

https://gizmodo.com/how-to-lie-with-data-visualization-1563576606

http://ixd.prattsi.org/2017/12/visual-lies-usability-in-deceptive-data-visualizations/

探索这些关于历史资产和文物的可视化：

https://handbook.pubpub.org/

阅读这篇文章，了解动画如何增强可视化效果：

https://medium.com/@EvanSinar/use-animation-to-supercharge-data-visualization-cd905a882ad4

## 作业

[制作你自己的自定义可视化](../../13-meaningful-visualizations/assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->