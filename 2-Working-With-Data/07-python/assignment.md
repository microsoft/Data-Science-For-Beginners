# Assignment for Data Processing in Python

In this assignment, we will ask you to elaborate on the code we have started developing in our challenges. The assignment consists of two parts:

## COVID-19 Spread Modelling

 - [ ] Plot *R<sub>t</sub>* graphs for 5-6 different countries on one plot for comparison, or using several plots side-by-side
 - [ ] See how the number of deaths and recoveries correlate with number of infected cases.
 - [ ] Explore time lags between reported cases and deaths in different countries. Explain why aggregate data and reporting delays do not reveal a typical individual's illness duration.
 - [ ] Calculate the reported case-fatality ratio (reported deaths divided by confirmed cases) over time. Discuss how reporting delays and incomplete case detection affect it; it is not the risk of death among all infected people.

## COVID-19 Papers Analysis

- [ ] Build co-occurrence matrix of different medications, and see which medications often occur together (i.e. mentioned in one abstract). You can modify the code for building co-occurrence matrix for medications and diagnoses.
- [ ] Visualize this matrix using heatmap.
- [ ] As a stretch goal, visualize the co-occurrence of medications using [chord diagram](https://en.wikipedia.org/wiki/Chord_diagram). [This library](https://pypi.org/project/chord/) may help you draw a chord diagram.
- [ ] As another stretch goal, extract dosages of different medications (such as **400mg** in *take 400mg of chloroquine daily*) using regular expressions, and build dataframe that shows different dosages for different medications. **Note**: consider numeric values that are in close textual vicinity of the medicine name.

## Rubric

Exemplary | Adequate | Needs Improvement
--- | --- | -- |
All tasks are complete, graphically illustrated and explained, including at least one of two stretch goals | More than 5 tasks are complete, no stretch goals are attempted, or the results are not clear | Less than 5 (but more than 3) tasks are complete, visualizations do not help to demonstrate the point
