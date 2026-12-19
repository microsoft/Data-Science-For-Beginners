# How to Make Visualizations Wey Get Meaning

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../../translated_images/pcm/13-MeaningfulViz.4db6f1997e519908.webp)|
|:---:|
| Visualizations Wey Get Meaning - _Sketchnote by [@nitya](https://twitter.com/nitya)_ |

> "If you torture data well well, e go confess anything" -- [Ronald Coase](https://en.wikiquote.org/wiki/Ronald_Coase)

One skill wey data scientist suppose sabi na how to make visualizations wey go help answer di questions wey dem get. Before you go start to dey show your data, you go first clean am and prepare am, like how you don do for di lessons wey you don learn before. After dat, you fit begin decide di best way to show di data.

For dis lesson, you go learn:

1. How you go choose the correct kind of chart
2. How to avoid charts wey dey mislead people
3. How to work with colour
4. How to style your charts so people fit read dem well
5. When animation or 3D dey help, and when e dey hide the data
6. How to build creative data visualisation

## [Quiz wey dem do before lecture](https://ff-quizzes.netlify.app/en/ds/quiz/24)

## Choose di correct chart type

For lessons wey don pass, you don use ggplot2 and base R make charts. Choose the [correct kind of chart](https://chartio.com/learn/charts/how-to-select-a-data-vizualization/) for the question wey you dey ask with this table:

| Wetin you need do:               | You suppose use:                 |
| -------------------------- | ------------------------------- |
| Show how data dey change as time dey pass | Line                            |
| Compare different categories         | Bar wey get zero baseline        |
| Compare total and di parts   | Bar, Stacked Bar                |
| Show how things relate         | Scatter; use facets to compare groups |
| Show how data dey spread         | Histogram, Box, Violin          |
| Show proportions           | Bar; Pie, Donut, or Waffle for small number of parts of one whole |

> ✅ Change text wey represent numbers to numbers before you plot, and check units and missing values. Use lines only when e make sense to connect observations, like for time sequence; category names no automatically form continuous scale.

## Avoid deception

Even if di data scientist choose di correct chart for di data, e still get plenty ways wey person fit show data wey go make e look like e dey prove one point, but e go dey deceive. E get many examples of charts and infographics wey dey deceive!

[![How Charts Lie by Alberto Cairo](../../../../../translated_images/pcm/tornado.2880ffc7f135f82b.webp)](https://www.youtube.com/watch?v=oX74Nge8Wkw "How charts lie")

> 🎥 Click di image above to watch one conference talk about charts wey dey deceive

Dis chart turn di X axis upside down to show di opposite of wetin really happen, based on date:

![bad chart 1](../../../../../translated_images/pcm/bad-chart-1.596bc93425a8ac30.webp)

[Dis chart](https://media.firstcoastnews.com/assets/WTLV/images/170ae16f-4643-438f-b689-50d66ca6a8d8/170ae16f-4643-438f-b689-50d66ca6a8d8_1140x641.jpg) dey even more deceptive, because di eye go dey look di right side and think say COVID cases don reduce for di counties. But if you check di dates well, you go see say dem don rearrange am to make e look like di cases dey go down.

![bad chart 2](../../../../../translated_images/pcm/bad-chart-2.62edf4d2f30f4e51.webp)

Dis example use colour and vertical axis wey dem turn upside down: bigger numbers of deaths dey show lower for page. This fit make increase look like decrease. The time wey law show for chart no prove by itself say na the law cause change:

![bad chart 3](../../../../../translated_images/pcm/bad-chart-3.e201e2e915a230bc.webp)

Dis funny chart show how proportion fit dey manipulate, e even funny:

![bad chart 4](../../../../../translated_images/pcm/bad-chart-4.8872b2b881ffa96c.webp)

One **fake correlation** na statistical link wey dey look real but no prove say any meaningful cause-and-effect relationship dey. [Fake Correlations](https://tylervigen.com/spurious-correlations) dey show this with time series wey no get connection, like divorce rates and how much margarine people dey use. One Reddit group too dey gather [charts wey dey mislead or confuse people](https://www.reddit.com/r/dataisugly/top/?t=all).

E dey important to sabi how di eye fit dey deceive by bad charts. Even if di data scientist mean well, if dem choose bad chart type, like pie chart wey get too many categories, e fit dey deceive.

## Color

You don see for di 'Florida gun violence' chart above how color fit add extra meaning to charts, especially ones wey no use libraries like ggplot2 and RColorBrewer wey get color palettes wey dem don test. If you dey make chart by hand, try learn small about [color theory](https://colormatters.com/color-and-design/basic-color-theory)

> ✅ No depend on color alone. Add labels wey dey direct, marker shapes or line styles wey person fit tell apart, enough contrast, and text summary or data table. Tooltips suppose add to the information, no be replace the one wey person fit see without hovering.

Meaning wey colors get dey change across different cultures and situations; red no mean danger every time, and green no always mean success. Explain wetin each color stand for with labels instead of expecting readers to guess am.

Chuz palette wey match di kain variable wey you get:

| Variable | Palet | Eksampul |
| --- | --- | --- |
| Kategori wey no dey follow order | Diffren kolọ wey no show say one rank pass anoda | Bird species |
| Nọmba wey dey follow order | One-way: clear change from light reach dark | Production from low reach high |
| Valyu wey dey around one important midpoint | Two-way: two directions wey dey move away from neutral center | Change wey dey below or above zero |

## Style your charts make e dey easy to read

Chaat no go get any meaning if dem no fit read am. Choose size wey go make labels clear. If categorical variable get plenty long labels, like state names, use horizontal bars or divide the chart into smaller panels.

Label your axes, add legend if e dey necessary, and put tooltips to help people understand di data better.

If labels long, try put dem for different lines before you rotate dem. The optional [plot3D package](https://cran.r-project.org/web/packages/plot3D/index.html) fit plot data wey get three dimensions, but perspective fit hide points and distort comparisons. E better make you use a two-dimensional view or small panels, unless the third dimension dey answer your question. Dis lesson no require make you install plot3D.

![3d plots](../../../../../translated_images/pcm/3d.db1734c151eee87d.webp)

## Animation and 3D chart display

Animation fit help readers follow how things dey change, but e fit distract them or make comparisons hard to remember. Give them controls to pause am, respect their preferences for less motion, and provide a summary wey no dey move when you dey design an animated chart.

One historical example na Guardian's *Bussed Out*, wey dey combine interactive maps and charts wit one article wey you dey scroll through to investigate programs wey dey relocate people wey dey face homelessness across the United States. Take am as storytelling example, no be current guide for setting up library.

![busing](../../../../../translated_images/pcm/busing.8157cf1bc89a3f65.webp)

> "Bussed Out: How America Moves its Homeless" from [di Guardian](https://www.theguardian.com/us-news/ng-interactive/2017/dec/20/bussed-out-america-moves-homeless-people-country-study). Visualizations by Nadieh Bremer & Shirley Wu

Even though dis lesson no go teach you di full details of how to use dis powerful visualization libraries, you fit try D3 for Vue.js app to show one visualization of di book "Dangerous Liaisons" as animated social network.

> *Les Liaisons Dangereuses* (1782), wey Choderlos de Laclos write, na one **novel wey dem tell through letters**: na story wey dem tell through letters. The characters wey dey inside am include the Vicomte de Valmont and the Marquise de Merteuil. If you map who send letters and who receive dem, you fit explore who dey communicate with who without treating the graph as a complete account of the story.

You go complete one web app wey dey use [vue-d3-network](https://github.com/emiliorizzo/vue-d3-network), D3, and Vue compatibility build. One **node** dey represent one character; one **link**, or edge, dey represent one letter. Force simulation dey move nodes make dem produce layout wey easy to read. Dragging nodes dey change their positions, no be the underlying correspondence data. Distances na layout choices, no be measurements of friendship or importance.

Dem older graph component dey here for dis exercise, dem no dey present am as native Vue 3 implementation. Use di project dependencies wey dey inside repository, no replace dem wit versions from external tutorial. Di animated view no provide complete accessible alternative: add sender–recipient table and text summary when you dey adapt am for other people.

![liaisons](../../../../../translated_images/pcm/liaisons.90ce7360bcf84765.webp)

## Project: Make one chart to show network using D3.js

> Dis R track dey share di JavaScript [starter](../../13-meaningful-visualizations/starter/README.md) and [solution](../../13-meaningful-visualizations/solution/README.md) wit di Python track; no separate local web apps dey.

1. Follow wetin dey for di shared starter README wey dem link for up. Make sure say you get npm and one supported Node.js version before you install di project dependencies.

2. Open `3-Data-Visualization/13-meaningful-visualizations/starter/src`. E `assets` folder get di letters, numbered, with one 'to' and 'from' annotation.

3. Complete `createLinks()` for `components/Nodes.vue` wey dey use di lookup wey dey below. Names must match exactly; both datasets dey consistently use `Cécile Volanges` (including letter 1, as dem spell am originally `Cécile de Volanges`).

Make lookup from character names go node IDs, then create one entry inside the `links` array for each letter. Reject names wey you no recognize instead of quietly connecting a letter to the wrong character:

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

Check say e dey inside with `Map.has`: node ID `0` e dey valid, but any name wey no sabi suppose fail instead of reusing the endpoints of the letter wey come before am. Rebuilding go replace the array instead of duplicating edges. See the [lesson wey dem share](../../13-meaningful-visualizations/README.md) for the graph regression command and the 176 links wey dem expect across 15 nodes.

Run `npm run serve` from di shared starter directory and inspect di graph. Compare some links with di letter records before you interpret di network.

## 🚀 Challenge

Go online and find examples of visualizations wey dey deceive. How di author dey deceive di user, and e dey intentional? Try fix di visualizations to show how dem suppose look.

## [Quiz afta lecture](https://ff-quizzes.netlify.app/en/ds/quiz/25)

## Review & Self Study

Check dis articles about deceptive data visualization:

https://gizmodo.com/how-to-lie-with-data-visualization-1563576606

http://ixd.prattsi.org/2017/12/visual-lies-usability-in-deceptive-data-visualizations/

Make you check out these visualizations of historical assets and artifacts:

https://handbook.pubpub.org/

Read dis article about how animation fit make your visualizations better:

https://medium.com/@EvanSinar/use-animation-to-supercharge-data-visualization-cd905a882ad4

## Assignment

[Tọ build your own custom visualization](../../13-meaningful-visualizations/assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->