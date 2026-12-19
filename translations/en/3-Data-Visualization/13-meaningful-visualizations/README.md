# Making Meaningful Visualizations

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/en/13-MeaningfulViz.4db6f1997e519908.webp)|
|:---:|
| Meaningful Visualizations - _Sketchnote by [@nitya](https://twitter.com/nitya)_ |

> "If you torture the data long enough, it will confess to anything" -- [Ronald Coase](https://en.wikiquote.org/wiki/Ronald_Coase)

One of the basic skills of a data scientist is the ability to create a meaningful data visualization that helps answer questions you might have. Prior to visualizing your data, you need to ensure that it has been cleaned and prepared, as you did in prior lessons. After that, you can start deciding how best to present the data.

In this lesson, you will review:

1. How to choose the right chart type
2. How to avoid deceptive charting
3. How to work with color
4. How to style your charts for readability
5. When animation or 3D helps, and when it obscures the data
6. How to build a creative visualization

## [Pre-Lecture Quiz](https://ff-quizzes.netlify.app/en/ds/quiz/24)

## Choose the right chart type

In previous lessons, you experimented with building all kinds of interesting data visualizations using Matplotlib and Seaborn for charting. In general, you can select the [right kind of chart](https://chartio.com/learn/charts/how-to-select-a-data-vizualization/) for the question you are asking using this table:

| You need to:               | You should use:                 |
| -------------------------- | ------------------------------- |
| Show data trends over time | Line                            |
| Compare categories         | Bar with a zero baseline        |
| Compare totals and parts   | Bar, Stacked Bar                |
| Show relationships         | Scatter; use facets to compare groups |
| Show distributions         | Histogram, Box, Violin          |
| Show proportions           | Bar; Pie, Donut, or Waffle for a few parts of one whole |

> ✅ Convert numeric text to numbers before plotting, and check units and missing values. Use lines only when connecting observations has meaning, such as a time sequence; category names are not automatically a continuous scale.

## Avoid deception

Even if a data scientist is careful to choose the right chart for the right data, there are plenty of ways that data can be displayed in a way to prove a point, often at the cost of undermining the data itself. There are many examples of deceptive charts and infographics!

[![How Charts Lie by Alberto Cairo](../../../../translated_images/en/tornado.9f42168791208f97.webp)](https://www.youtube.com/watch?v=oX74Nge8Wkw "How charts lie")

> 🎥 Click the image above for a conference talk about deceptive charts

This chart reverses the X axis to show the opposite of the truth, based on date:

![bad chart 1](../../../../translated_images/en/bad-chart-1.93130f495b748bed.webp)

[This chart](https://media.firstcoastnews.com/assets/WTLV/images/170ae16f-4643-438f-b689-50d66ca6a8d8/170ae16f-4643-438f-b689-50d66ca6a8d8_1140x641.jpg) is even more deceptive, as the eye is drawn to the right to conclude that, over time, COVID cases have declined in the various counties. In fact, if you look closely at the dates, you find that they have been rearranged to give that deceptive downward trend.

![bad chart 2](../../../../translated_images/en/bad-chart-2.c20e36dd4e6f617c.webp)

This example uses color and an inverted vertical axis: larger death counts appear lower on the page. That can make an increase look like a decrease. The timing of a law on the chart does not, by itself, establish that the law caused a change:

![bad chart 3](../../../../translated_images/en/bad-chart-3.6865d0afac4108d7.webp)

This strange chart shows how proportion can be manipulated, to hilarious effect:

![bad chart 4](../../../../translated_images/en/bad-chart-4.68cfdf4011b45447.webp)

A **spurious correlation** is an apparent statistical association that does not establish a meaningful causal relationship. [Spurious Correlations](https://tylervigen.com/spurious-correlations) illustrates this with unrelated time series, such as divorce rates and margarine consumption. A Reddit group also collects [misleading or confusing charts](https://www.reddit.com/r/dataisugly/top/?t=all).

It's important to understand how easily the eye can be fooled by deceptive charts. Even if the data scientist's intention is good, the choice of a bad type of chart, such as a pie chart showing too many categories, can be deceptive.

## Color

You saw in the 'Florida gun violence' chart above how color can provide an additional layer of meaning to charts, especially ones not designed using libraries such as Matplotlib and Seaborn which come with various vetted color libraries and palettes. If you are making a chart by hand, do a little study of [color theory](https://colormatters.com/color-and-design/basic-color-theory)

> ✅ Do not rely on color alone. Add direct labels, distinguishable marker shapes or line styles, adequate contrast, and a text summary or data table. Tooltips should supplement, not replace, information available without hovering.

Color meanings vary across cultures and contexts; red does not always mean danger, nor green success. Explain the mapping with labels rather than expecting readers to infer it.

Choose a palette for the kind of variable you have:

| Variable | Palette | Example |
| --- | --- | --- |
| Unordered categories | Distinct colors without an implied ranking | Bird species |
| Ordered numeric values | Sequential: a clear light-to-dark progression | Production from low to high |
| Values around a meaningful midpoint | Diverging: two directions away from a neutral center | Change below or above zero |

## Styling your charts for readability

Charts are not meaningful if they are not readable. Choose a size that keeps labels legible. If a categorical variable has many long labels, such as state names, use horizontal bars or split the chart into smaller panels.

Label your axes, provide a legend if necessary, and offer tooltips for better comprehension of data.

If labels are long, try wrapping them before rotating them. [Matplotlib's 3D toolkit](https://matplotlib.org/stable/tutorials/toolkits/mplot3d.html) can plot three-dimensional data, but perspective can hide points and distort comparisons. Prefer a two-dimensional view or small panels unless the third dimension answers your question.

![3d plots](../../../../translated_images/en/3d.0cec12bcc60f0ce7.webp)

## Animation and 3D chart display

Animation can help readers follow a transition, but it can also distract or make comparisons harder to remember. Offer pause controls, respect reduced-motion preferences, and provide a static summary when designing an animated chart.

A historical example is the Guardian's *Bussed Out*, which combines interactive maps and charts with a scrolling article to investigate programs that relocate people experiencing homelessness across the United States. Treat this as a storytelling example, not a current library setup guide.

![busing](../../../../translated_images/en/busing.7b9e3b41cd4b981c.webp)

> "Bussed Out: How America Moves its Homeless" from [the Guardian](https://www.theguardian.com/us-news/ng-interactive/2017/dec/20/bussed-out-america-moves-homeless-people-country-study). Visualizations by Nadieh Bremer & Shirley Wu

While this lesson is insufficient to go into depth to teach these powerful visualization libraries, try your hand at D3 in a Vue.js app using a library to display a visualization of the book "Dangerous Liaisons" as an animated social network.

> *Les Liaisons Dangereuses* (1782), by Choderlos de Laclos, is an **epistolary novel**: a story told through letters. Its characters include the Vicomte de Valmont and the Marquise de Merteuil. Mapping senders and recipients lets you explore who communicates with whom without treating the graph as a complete account of the story.

You will complete a web app using [vue-d3-network](https://github.com/emiliorizzo/vue-d3-network), D3, and Vue's compatibility build. A **node** represents a character; a **link**, or edge, represents a letter. A force simulation moves nodes to produce a readable layout. Dragging nodes changes their positions, not the underlying correspondence data. Distances are layout choices, not measurements of friendship or importance.

The older graph component is retained for this exercise, not presented as a native Vue 3 implementation. Use the checked-in project dependencies rather than substituting versions from an external tutorial. The animated view does not provide a complete accessible alternative: include a sender–recipient table and text summary when adapting it for others.

![liaisons](../../../../translated_images/en/liaisons.7b440b28f6d07ea4.webp)

## Project: Build a chart to show a network using D3.js

> This lesson folder includes a `solution` folder where you can find the completed project, for your reference.

1. Follow the instructions in the README.md file in the starter folder's root. Make sure you have NPM and Node.js running on your machine before installing your project's dependencies.

2. Open the `starter/src` folder. You'll discover an `assets` folder where you can find a .json file with all the letters from the novel, numbered, with a 'to' and 'from' annotation.

3. Complete the code in `components/Nodes.vue` to enable the visualization. Look for the method called `createLinks()` and add the following code.

Build a lookup from each character's name to its node ID, then create one link per letter. Names must match exactly: the dataset consistently uses `Cécile Volanges`, including letter 1 (whose source spelling was `Cécile de Volanges`). Check both endpoints before creating an edge; never substitute node zero or reuse the preceding letter's endpoints when a name is unknown.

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

`Map.has` distinguishes an unknown name from the valid ID `0`. Replacing `this.links` also prevents duplicate edges if you rebuild the graph. The reference solution extracts this algorithm into `src/graph.mjs` so it can be tested without a browser. From this lesson directory, run `node --test tests/graph.test.mjs`: both datasets must yield 176 correctly identified links across 15 characters. Repeated letters between the same characters remain separate edges.

For optional background on JavaScript arrays and browser events, see Microsoft's [Web Development for Beginners](https://github.com/microsoft/Web-Dev-For-Beginners). This supplements, rather than replaces, the visualization exercise.

Run `npm run serve` from the starter directory and inspect the graph. Compare several links with the letter records before interpreting the network.

## 🚀 Challenge

Take a tour of the internet to discover deceptive visualizations. How does the author fool the user, and is it intentional? Try correcting the visualizations to show how they should look.

## [Post-lecture quiz](https://ff-quizzes.netlify.app/en/ds/quiz/25)

## Review & Self Study

Here are some articles to read about deceptive data visualization:

https://gizmodo.com/how-to-lie-with-data-visualization-1563576606

http://ixd.prattsi.org/2017/12/visual-lies-usability-in-deceptive-data-visualizations/

Explore these visualizations of historical assets and artifacts:

https://handbook.pubpub.org/

Look through this article on how animation can enhance your visualizations:

https://medium.com/@EvanSinar/use-animation-to-supercharge-data-visualization-cd905a882ad4

## Assignment

[Build your own custom visualization](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->