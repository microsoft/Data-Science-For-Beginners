# Study guide: build confidence with data

Welcome! You do not need to understand the whole field of data science before
you begin. Start with a question you care about, work through one small example,
and use what you learn to ask a better question.

This guide helps you navigate the [20-lesson curriculum](README.md#lessons).
It is a companion to the lessons, not a replacement for their explanations,
datasets, quizzes or assignments. Keep your own notes as you go.

## Introduction

Data science uses observations to investigate questions. For example, a list
of daily temperatures can help you describe a week, but it cannot explain every
reason the weather changed. Learning to distinguish what data shows from what
it cannot establish is as important as learning to write code.

You will move from questions and responsible data use to preparation, charts
and communication. Later lessons introduce cloud services and machine
learning, where a program learns patterns from examples. Take the local
activities first; you do not need an Azure account to begin.

## Learning objectives

The aim is to explain your choices, not just reproduce an output. A useful
result includes the question, the data used, the steps you took and the limits
of your conclusion.

Use the following goals to check your progress. If one still feels unfamiliar,
return to its lesson and try a smaller example before moving on.

- **Ask a useful question**: Identify what you want to learn and whether the
  available observations can help answer it.
- **Work responsibly with data**: Check permission, privacy and possible bias,
  meaning a systematic distortion in the data or how you interpret it.
- **Prepare and explore observations**: Find missing values, compare groups and
  choose calculations that fit the question.
- **Explain a result clearly**: Choose an appropriate chart, describe its units
  and avoid claiming that a relationship proves cause and effect.
- **Make your work reproducible**: Record enough information for another person
  to repeat your steps with the same data and software.

## Essential background

Start with the [installation guide](INSTALLATION.md), then run one of the
[introductory examples](examples/README.md). These small programs give you a
chance to check your setup before opening a longer notebook.

A notebook combines explanations with executable code cells. Its *kernel* is
the process that runs the code and remembers values between cells. Restarting
the kernel and running cells in order helps reveal steps that accidentally
depend on an earlier experiment.

- **Python basics**: Practise storing values, using a list of items and calling
  a function, which is a named operation that can accept inputs and return a
  result. Lesson 07 builds on these ideas rather than teaching all of Python.
- **A separate environment**: Use the course's documented Python environment,
  a collection of packages kept apart from your other projects. Follow the
  supported versions and security note in the installation guide rather than
  installing whichever versions happen to be available.
- **A place for your work**: Keep your notes and exercise copies separate from
  reference solutions. Do not commit credentials, private records or generated
  outputs when sharing a fork.

## Plan your route

The course suggests ten weeks, with two lessons each week. Treat this as a
planning aid rather than a deadline: statistics or a new programming tool may
deserve an extra study session.

The table gives you a small outcome to aim for at each stage. Complete the
lesson's own activities too; these short checkpoints do not replace its
assignment or grading guidance.

| Week | Lessons | A useful checkpoint |
| --- | --- | --- |
| 1 | [01: Defining data science](1-Introduction/01-defining-data-science/README.md) and [02: Ethics](1-Introduction/02-ethics/README.md) | Write a question and identify who could be affected by using the data. |
| 2 | [03: Defining data](1-Introduction/03-defining-data/README.md) and [04: Statistics and probability](1-Introduction/04-stats-and-probability/README.md) | Describe the kinds of values in a dataset and explain one summary without making a causal claim. |
| 3 | [05: Relational data](2-Working-With-Data/05-relational-databases/README.md) and [06: Non-relational data](2-Working-With-Data/06-non-relational/README.md) | Explain when related tables or document-shaped records fit a question. |
| 4 | [07: Python](2-Working-With-Data/07-python/README.md) and [08: Preparation](2-Working-With-Data/08-data-preparation/README.md) | Load a table, inspect missing values and explain a cleaning decision. |
| 5 | [09: Quantities](3-Data-Visualization/09-visualization-quantities/README.md) and [10: Distributions](3-Data-Visualization/10-visualization-distributions/README.md) | Compare groups and show how measurements are spread out. |
| 6 | [11: Proportions](3-Data-Visualization/11-visualization-proportions/README.md) and [12: Relationships](3-Data-Visualization/12-visualization-relationships/README.md) | Label a part-to-whole comparison and explain why correlation is not proof of causation. |
| 7 | [13: Meaningful visualizations](3-Data-Visualization/13-meaningful-visualizations/README.md) and [14: The data science lifecycle](4-Data-Science-Lifecycle/14-Introduction/README.md) | Choose a chart for an audience and record where the data came from. |
| 8 | [15: Analysis](4-Data-Science-Lifecycle/15-analyzing/README.md) and [16: Communication](4-Data-Science-Lifecycle/16-communication/README.md) | Present one finding with its supporting evidence and limitations. |
| 9 | [17: Cloud concepts](5-Data-Science-In-Cloud/17-Introduction/README.md) and [18: Low-code machine learning](5-Data-Science-In-Cloud/18-Low-Code/README.md) | Explain when cloud resources help and identify their permissions, costs and cleanup needs. |
| 10 | [19: Azure Machine Learning](5-Data-Science-In-Cloud/19-Azure/README.md) and [20: Real-world examples](6-Data-Science-In-Wild/20-Real-World-Examples/README.md) | Distinguish training (learning patterns) from inference (using a trained model to make predictions), and evaluate a real-world claim. |

For an alternative plotting language, the
[R visualization track](3-Data-Visualization/R/README.md) covers lessons 09-12.
Use its own setup instructions; a working Python environment does not install R.

## Build a lesson routine

You now have a route through the course. A repeatable routine makes it easier
to tell whether a difficulty comes from a new idea, the data or your setup.

Try the same sequence for each lesson. Quizzes are opportunities to notice
what needs another look, not a reason to rush or compare your pace with
someone else's.

1. **Try the pre-lesson quiz** and note any unfamiliar terms.
2. **Read the lesson in small sections**, explaining each new idea in your own
   words before copying its code.
3. **Run the example in its documented environment and working directory**.
   The working directory is the folder used to resolve relative file paths.
4. **Change one input and predict the result**. Compare your prediction with
   what actually happens, then try the assignment before opening its solution.
5. **Take the post-lesson quiz and record a short reflection**: what worked,
   what surprised you and what you want to revisit.

An unfinished exercise cell is sometimes intentional. Use the lesson's
instructions and [validation guide](VALIDATION.md) to distinguish a learner
TODO from a reference example that should run without changes.

## Practise a small calculation

Before working with a larger dataset, try a calculation you can check by hand.
The three bird masses below are **invented practice values in grams**, not
observations from the course's bird dataset or a sample of a real population.

Run each example in its own Python cell. Each block includes the inputs it
needs, so you can also run it independently. We will first count observations,
then calculate their mean, and finally make the calculation reusable.

### Step 1: count the observations

```python
bird_masses = [20, 35, 45]
bird_count = len(bird_masses)
print(bird_count)
```

The square brackets create a *list*, an ordered collection of values.
`len` counts its items, and `print` displays the result: `3`. Think of this as
checking how many measurements are on a recording sheet before summarizing it.

### Step 2: calculate the mean

```python
bird_masses = [20, 35, 45]
total_mass = sum(bird_masses)
bird_count = len(bird_masses)
average_mass = total_mass / bird_count
print(f"Mean mass: {average_mass:.1f} g")
```

The *mean* is the sum of the measurements divided by their count.
Here, `20 + 35 + 45` is `100`, and `100 / 3` is about `33.3` grams.
You can also picture sharing the total mass equally among three observations.

The program prints `Mean mass: 33.3 g`. The `f` before the quotation marks
allows a value inside braces to appear in the text; `:.1f` displays one decimal
place. Display rounding does not change the stored calculation.

### Step 3: reuse the calculation

```python
def mean_mass(masses):
    if not masses:
        raise ValueError("Provide at least one mass in grams.")
    return sum(masses) / len(masses)

bird_masses = [20, 35, 45]
average_mass = mean_mass(bird_masses)
print(f"Mean mass: {average_mass:.1f} g")
```

`def` defines a function, and `masses` names the list supplied when it is
called. `return` sends the calculated mean back to the caller. The result is
still `Mean mass: 33.3 g`, but you can now reuse the same operation with another
list of numeric measurements in grams.

`if not masses` checks whether the list is empty. In that case,
`raise ValueError(...)` stops with a clear message instead of dividing by zero.
An empty list does not mean a mean of zero; it means no mean can be calculated
from the supplied observations.

## Bringing it all together

The small example follows the same pattern as a larger analysis: ask a
question, examine the observations, perform a suitable calculation and explain
what the result means. A chart or a trained model adds tools to this process;
it does not remove the need for judgement.

Use this loop to connect the course sections. Permission, privacy and possible
bias matter throughout it, and an unexpected result may send you back to your
original question.

```mermaid
flowchart LR
    Q["Ask a question"] --> D["Find appropriate data"]
    D --> P["Prepare and check"]
    P --> A["Analyze and visualize"]
    A --> C["Communicate evidence and limits"]
    C --> Q
```

The diagram uses Mermaid, a text-based diagram format supported by GitHub.
If your reader shows its source instead of a drawing, read the steps as:
question, data, preparation, analysis, communication, then another question.

## Guided practice

You have counted observations and calculated a mean. Now change the inputs
to see which parts of the result depend on the data and which depend on its
order.

Make a prediction before each change, then run the third example again.
Keep the original values in your notes so that you can compare results rather
than trying to remember them.

1. Add `100` to the practice list. Predict whether the mean will rise or fall.
2. Restore the original values and rearrange them as `[45, 20, 35]`. Predict
   whether reordering changes the mean.
3. Try `mean_mass([])` after defining the function. Read the error message
   and explain why returning zero would be misleading.
4. Write two sentences: one describing the calculated mean and another
   explaining why these invented observations cannot describe all birds.

For a next step with actual course data, try the
[loading and analysis examples](examples/README.md). Check their data source,
column descriptions and units before interpreting a value.

## Solution walkthrough

Compare your reasoning with these explanations after trying the practice.
An unexpected result is useful evidence: check the input values and the
operation before assuming that you need a more complicated method.

The same function handles the first two changes because it accepts a list as
input. The third change deliberately exercises its empty-input check; that
error is expected, not a sign that your installation is broken.

- **Adding a larger observation**: The total becomes `200` and the count
  becomes `4`, so the mean is `50.0 g`. A larger value can move a mean
  substantially, which is one reason to inspect the distribution too.
- **Changing the order**: The total and count remain `100` and `3`, so the
  displayed mean remains `33.3 g`.
- **Removing all observations**: The function raises `ValueError` with
  `Provide at least one mass in grams.` Collect or supply valid observations
  before calculating a mean.
- **Explaining the limit**: You could write, "The mean of these three practice
  values is about 33.3 g. They were invented for this exercise, so they do not
  establish the mean mass of any bird population."

## Knowledge check

Pause to explain these ideas without looking at the code. Being able to give
a plain-language explanation is a useful check that the calculation makes
sense to you.

If an answer is unclear, return to the small example rather than adding more
tools. You can compare your reasoning with the suggested answers below.

1. Why should an empty list not produce a mean of zero?
2. If two measurements tend to rise together, does that prove one causes the
   other to change?

<details>
<summary>Compare your reasoning</summary>

An empty list contains no observations. Zero is a possible measured result,
not a substitute for missing evidence.

No. A relationship may reflect other influences, how observations were
selected or chance. Establishing causation requires additional evidence and
an appropriate study design.

</details>

## Celebrate your progress and choose a next step

You have a study route, a repeatable lesson routine and a small calculation
you can explain and adapt. Keep those habits when the datasets become larger:
inspect the input, check the operation and state the limits of the result.

Continue with the next curriculum lesson before adding another platform.
Cloud activities require their own permissions and cleanup, and a successful
local or automated check does not establish that every hosted service is
available to your account.

- **Deepen classical machine learning**: Continue with
  [Machine Learning for Beginners](https://github.com/microsoft/ML-For-Beginners)
  when you want more practice choosing and evaluating models.
- **Explore broader AI concepts**: Use
  [AI for Beginners](https://github.com/microsoft/AI-For-Beginners) to study
  approaches beyond this data-science course.
- **Explore generative AI separately**: Use
  [Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners)
  for systems that generate content. This optional extension does not replace
  the course's classical Azure Machine Learning track.

If a step does not work, consult [troubleshooting](TROUBLESHOOTING.md) and
[support](SUPPORT.md), or ask in the
[dedicated Discord channel](https://aka.ms/foundry/discord).
When asking for help, include the lesson, command,
software versions and error message, but remove credentials and personal data.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->