# How to Make Visualizations Wey Get Meaning

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/pcm/13-MeaningfulViz.4db6f1997e519908.webp)|
|:---:|
| Visualizations Wey Get Meaning - _Sketchnote by [@nitya](https://twitter.com/nitya)_ |

> "If you torture data well well, e go confess anything" -- [Ronald Coase](https://en.wikiquote.org/wiki/Ronald_Coase)

One skill wey data scientist suppose sabi na how to make visualizations wey go help answer questions wey dey your mind. Before you go fit show your data, you go first clean am and prepare am, like you don do for the lessons wey you don learn before. After that, you fit begin decide how you go take show the data.

For this lesson, you go learn:

1. How you go choose the correct kind of chart
2. How you go avoid chart wey fit deceive person
3. How you go work with color
4. How you go style your charts make dem easy to read
5. When animation or 3D dey help, and when e dey hide the data
6. How you go build creative visualization

## [Pre-Lecture Quiz](https://ff-quizzes.netlify.app/en/ds/quiz/24)

## Choose the correct chart type

For the lessons wey you don do before, you don try different types of data visualizations using Matplotlib and Seaborn. Normally, you fit use this table to choose the [correct chart type](https://chartio.com/learn/charts/how-to-select-a-data-vizualization/) for the question wey you dey ask:

| You suppose to:               | You suppose use:                 |
| -------------------------- | ------------------------------- |
| Show how data dey change as time dey go | Line                            |
| Compare categories         | Bar wey get zero baseline        |
| Compare totals and parts   | Bar, Stacked Bar                |
| Show how things relate         | Scatter; use facets to compare groups |
| Show how values spread         | Histogram, Box, Violin          |
| Show proportions           | Bar; Pie, Donut, or Waffle for small number of parts of one whole |

> ✅ Change numeric text to numbers before you plot am, and check the units and missing values. Use lines only when e make sense to connect the observations, like for time sequence; category names no automatically mean say the scale dey continuous.

## Avoid charts wey dey deceive

Even if data scientist choose the correct chart for the correct data, e still get plenty ways wey person fit show data wey go make e look like e dey prove one point, but e go dey spoil the data truth. E get many examples of charts and infographics wey dey deceive!

[![How Charts Lie by Alberto Cairo](../../../../translated_images/pcm/tornado.9f42168791208f97.webp)](https://www.youtube.com/watch?v=oX74Nge8Wkw "How charts lie")

> 🎥 Click the image above to watch conference talk about charts wey dey deceive

This chart turn the X axis upside down to show opposite of wetin really happen, based on date:

![bad chart 1](../../../../translated_images/pcm/bad-chart-1.93130f495b748bed.webp)

[This chart](https://media.firstcoastnews.com/assets/WTLV/images/170ae16f-4643-438f-b689-50d66ca6a8d8/170ae16f-4643-438f-b689-50d66ca6a8d8_1140x641.jpg) dey even more deceptive, because e go make your eye think say COVID cases don reduce for different counties. But if you look the dates well, you go see say dem don rearrange am to make e look like e dey go down.

![bad chart 2](../../../../translated_images/pcm/bad-chart-2.c20e36dd4e6f617c.webp)

Dis example dey use color and vertical axis wey turn upside down: bigger death count dey show lower for page. This fit make increase look like decrease. The time wey dem make law show for chart no mean by itself say na the law cause change:

![bad chart 3](../../../../translated_images/pcm/bad-chart-3.6865d0afac4108d7.webp)

This funny chart show how proportion fit dey manipulated, e go even make you laugh:

![bad chart 4](../../../../translated_images/pcm/bad-chart-4.68cfdf4011b45447.webp)

One **correlation wey no get real connection** na statistical connection wey just dey appear, but e no prove say one thing cause another in any meaningful way. [Correlations Wey No Get Real Connection](https://tylervigen.com/spurious-correlations) dey show this with unrelated time series, like divorce rates and margarine consumption. One Reddit group too dey collect [charts wey dey mislead or confuse](https://www.reddit.com/r/dataisugly/top/?t=all).

E dey important to understand how charts fit deceive person eye. Even if data scientist no mean bad, if dem choose bad chart type, like pie chart wey get too many categories, e fit still deceive.

## Color

For the 'Florida gun violence' chart wey we see before, e show how color fit add extra meaning to charts, especially ones wey no use libraries like Matplotlib and Seaborn wey get tested color palettes. If you dey make chart by yourself, try study [color theory](https://colormatters.com/color-and-design/basic-color-theory).

> ✅ No rely on color alone. Add direct labels, marker shapes wey dey different or line styles, enough contrast, and text summary or data table. Tooltips suppose add to the information, no replace information wey dey available without hovering.

Wetin colors mean dey vary across cultures and contexts; red no always mean danger, and green no always mean success. Explain the mapping with labels instead of expecting readers to guess am.

Pik palet wey go suit kain variable wey you get:

| Variable | Colour palette | Example |
| --- | --- | --- |
| Categories wey no get order | Different colours wey no show say one rank pass another | Different kinds of bird |
| Number values wey get order | Sequential: clear change from light reach dark | Production from low reach high |
| Values around one important middle point | Diverging: two directions wey dey move away from one neutral center | Change below or above zero |

## Style your charts make e dey easy to read

Charts no get meaning if person no fit read am. Choose size wey go make labels clear. If categorical variable get plenty long labels, like state names, use horizontal bars or divide the chart into smaller panels.

Label your axes, add legend if e dey necessary, and give tooltips to help people understand the data better.

If labels long, try wrap dem before you rotate dem. [Matplotlib's 3D toolkit](https://matplotlib.org/stable/tutorials/toolkits/mplot3d.html) fit plot data wey get three dimensions, but perspective fit hide points and make comparisons no accurate. E better make you use two-dimensional view or small panels unless the third dimension dey answer your question.

![3d plots](../../../../translated_images/pcm/3d.0cec12bcc60f0ce7.webp)

## Animation and 3D chart display

Animation fit help readers follow transition, but e fit also distract dem or make am harder to remember comparisons. Give people controls to pause am, respect the preferences of people wey choose reduced motion, and provide summary wey no dey move when you dey design animated chart.

One example from history na The Guardian own *Bussed Out*, wey join interactive maps and charts with one article wey you dey scroll to investigate programmes wey dey move people wey no get home across United States. Treat am as example of storytelling, no be guide to set up the current library.

![busing](../../../../translated_images/pcm/busing.7b9e3b41cd4b981c.webp)

> "Bussed Out: How America Moves its Homeless" from [the Guardian](https://www.theguardian.com/us-news/ng-interactive/2017/dec/20/bussed-out-america-moves-homeless-people-country-study). Visualizations by Nadieh Bremer & Shirley Wu

Even though this lesson no go fit teach you everything about these powerful visualization libraries, you fit try D3 for Vue.js app to show visualization of the book "Dangerous Liaisons" as animated social network.

> *Les Liaisons Dangereuses* (1782), wey Choderlos de Laclos write, na one **novel wey dem tell through letters**: na story wey dem tell through letters. The people for inside am include the Vicomte de Valmont and the Marquise de Merteuil. If you map who send letters and who receive them, you fit explore who dey communicate with who without treating the graph like say e show the whole story.

You go complete one web app wey dey use [vue-d3-network](https://github.com/emiliorizzo/vue-d3-network), D3, plus Vue compatibility build. One **node** dey represent one character; one **link**, or edge, dey represent one letter. Force simulation dey move nodes make dem form layout wey person fit read. When person drag nodes, e dey change their positions, no be the correspondence data underneath. Distance na choice for layout, no be measurement of friendship or importance.

Dem older graph component dey here for this exercise, no be say dem present am as native Vue 3 implementation. Use the project dependencies wey dey checked in, no go replace dem with versions from external tutorial. The animated view no provide complete accessible alternative: include sender–recipient table and text summary when you dey adapt am for other people.

![liaisons](../../../../translated_images/pcm/liaisons.7b440b28f6d07ea4.webp)

## Project: Make chart to show network using D3.js

> This lesson folder get `solution` folder wey you fit check for the completed project.

1. Follow wetin dey inside README.md file for root of the starter folder. Make sure say NPM and Node.js dey run for your machine before you install the dependencies for your project.

2. Open the `starter/src` folder. You go find one `assets` folder wey get one .json file with all the letters from the novel, numbered, and get 'to' and 'from' annotations.

3. Complete the code inside `components/Nodes.vue` to make the visualization work. Find the method wey dem call `createLinks()` and add the code wey follow.

Make lookup wey go connect each character name to im node ID, then create one link for each letter. Names gatz match exactly: the dataset dey use `Cécile Volanges`, wey include letter 1 (wey im original spelling na `Cécile de Volanges`). Check both endpoints before you create an edge; no ever use node zero instead or reuse the endpoints of the letter wey come before am when a name no dey.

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

`Map.has` dey distinguish name wey no known from the correct ID `0`. If you replace `this.links` e still dey stop duplicate edges if you build the graph again. The reference solution carry this algorithm put inside `src/graph.mjs` so dem fit test am without browser. From this lesson directory, run `node --test tests/graph.test.mjs`: both datasets suppose produce 176 links wey dem identify correctly across 15 characters. Letters wey repeat between the same characters still remain separate edges.

If you wan learn small extra about JavaScript arrays and browser events, check Microsoft’s [Web Development for Beginners](https://github.com/microsoft/Web-Dev-For-Beginners). E dey support the visualization exercise, e no dey replace am.

Run `npm run serve` from di starter directory and check di graph. Compare some links wit di letter records before you interpret di network.

## 🚀 Challenge

Go online to find examples of charts wey dey deceive. How the person take fool the user, and e dey intentional? Try fix the charts to show how dem suppose look.

## [Post-lecture quiz](https://ff-quizzes.netlify.app/en/ds/quiz/25)

## Review & Self Study

Check these articles about charts wey dey deceive:

https://gizmodo.com/how-to-lie-with-data-visualization-1563576606

http://ixd.prattsi.org/2017/12/visual-lies-usability-in-deceptive-data-visualizations/

Make una check these visualizations of historical assets and artifacts:

https://handbook.pubpub.org/

Read this article about how animation fit make your visualizations better:

https://medium.com/@EvanSinar/use-animation-to-supercharge-data-visualization-cd905a882ad4

## Assignment

[Make your own custom visualization](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->