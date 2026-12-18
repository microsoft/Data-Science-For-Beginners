# Study guide: build confidence with data

Welcome! You no need understand the whole field of data science before
you start. Begin with one question wey you care about, work through one small example,
and use wetin you learn to ask better question.

This guide go help you waka through the [20-lesson curriculum](README.md#lessons).
E dey support the lessons, e no replace their explanations,
datasets, quizzes or assignments. Make you dey write your own notes as you go.

## Introduction

Data science dey use observations to investigate questions. For example, list
of daily temperatures fit help you describe one week, but e no fit explain every
reason wey make the weather change. Learning to separate wetin data dey show from wetin
e no fit prove na as important as learning to write code.

You go move from questions and responsible use of data to preparation, charts
and communication. Later lessons go introduce cloud services and machine
learning, where program dey learn patterns from examples. Start with local
activities first; you no need Azure account to begin.

## Learning objectives

The aim na to explain the choices wey you make, no be just reproduce result. Useful
result include the question, the data wey you use, the steps wey you take and the limits
of your conclusion.

Use these goals to check how far you don go. If one still dey feel strange,
go back to the lesson and try smaller example before you continue.

- **Ask useful question**: Identify wetin you wan learn and whether the
  observations wey dey available fit help answer am.
- **Use data responsibly**: Check permission, privacy and possible bias,
  meaning systematic distortion for the data or the way wey you interpret am.
- **Prepare and explore observations**: Find missing values, compare groups and
  choose calculations wey fit the question.
- **Explain result clearly**: Choose suitable chart, describe the units
  and no claim say relationship prove cause and effect.
- **Make your work easy to repeat**: Record enough information make another person
  fit repeat your steps with the same data and software.

## Important background

Start with the [installation guide](INSTALLATION.md), then run one of the
[introductory examples](examples/README.md). These small programs give you
chance to check your setup before you open longer notebook.

Notebook combine explanations with code cells wey you fit run. E get *kernel* wey be
the process wey dey run the code and remember values between cells. Restarting
the kernel and running cells in order dey help show steps wey accidentally
depend on earlier experiment.

- **Python basics**: Practise how to store values, use list of items and call
  function, wey be named operation wey fit accept inputs and return
  result. Lesson 07 dey build on these ideas instead of teaching all of Python.
- **Separate environment**: Use the Python environment wey the course document,
  a collection of packages wey you keep separate from your other projects. Follow the
  versions wey dem support and the security note for the installation guide instead of
  installing any versions wey happen to dey available.
- **Place for your work**: Keep your notes and copies of exercises separate from
  reference solutions. No commit login details, private records or generated
  outputs when you share fork.

## Plan your route

The course suggest ten weeks, with two lessons every week. Use am as
planning help, no be deadline: statistics or new programming tool fit
need one extra study session.

The table give you one small result to aim for at each stage. Do the
activities wey the lesson get too; these short checkpoints no replace its
assignment or grading guidance.

| Week | Lessons | Useful checkpoint |
| --- | --- | --- |
| 1 | [01: Defining data science](1-Introduction/01-defining-data-science/README.md) and [02: Ethics](1-Introduction/02-ethics/README.md) | Write question and identify who fit dey affected if dem use the data. |
| 2 | [03: Defining data](1-Introduction/03-defining-data/README.md) and [04: Statistics and probability](1-Introduction/04-stats-and-probability/README.md) | Describe the kinds of values for dataset and explain one summary without claiming cause. |
| 3 | [05: Relational data](2-Working-With-Data/05-relational-databases/README.md) and [06: Non-relational data](2-Working-With-Data/06-non-relational/README.md) | Explain when connected tables or records wey get document shape fit answer question. |
| 4 | [07: Python](2-Working-With-Data/07-python/README.md) and [08: Preparation](2-Working-With-Data/08-data-preparation/README.md) | Load table, check missing values and explain one decision about cleaning the data. |
| 5 | [09: Quantities](3-Data-Visualization/09-visualization-quantities/README.md) and [10: Distributions](3-Data-Visualization/10-visualization-distributions/README.md) | Compare groups and show how measurements spread out. |
| 6 | [11: Proportions](3-Data-Visualization/11-visualization-proportions/README.md) and [12: Relationships](3-Data-Visualization/12-visualization-relationships/README.md) | Label comparison of parts to the whole and explain why correlation no prove causation. |
| 7 | [13: Meaningful visualizations](3-Data-Visualization/13-meaningful-visualizations/README.md) and [14: The data science lifecycle](4-Data-Science-Lifecycle/14-Introduction/README.md) | Choose chart for an audience and record where the data come from. |
| 8 | [15: Analysis](4-Data-Science-Lifecycle/15-analyzing/README.md) and [16: Communication](4-Data-Science-Lifecycle/16-communication/README.md) | Present one finding with the evidence wey support am and the limitations. |
| 9 | [17: Cloud concepts](5-Data-Science-In-Cloud/17-Introduction/README.md) and [18: Low-code machine learning](5-Data-Science-In-Cloud/18-Low-Code/README.md) | Explain when cloud resources dey help and identify their permissions, costs and cleanup needs. |
| 10 | [19: Azure Machine Learning](5-Data-Science-In-Cloud/19-Azure/README.md) and [20: Real-world examples](6-Data-Science-In-Wild/20-Real-World-Examples/README.md) | Separate training (learning patterns) from inference (using trained model to make predictions), and evaluate claim about the real world. |

For another plotting language, the
[R visualization track](3-Data-Visualization/R/README.md) cover lessons 09-12.
Use its own setup instructions; working Python environment no install R.

## Create routine for each lesson

You don get route through the course now. Routine wey you fit repeat go make am easier
to know whether wahala come from new idea, the data or your setup.

Try the same steps for every lesson. Quizzes na chance to notice
wetin you need to check again, no be reason to rush or compare how fast you dey go with
another person.

1. **Try the quiz before the lesson** and note any words wey you no know.
2. **Read the lesson small section by small section**, and explain every new idea with your own
   words before you copy its code.
3. **Run the example for its documented environment and working directory**.
   The working directory na the folder wey the system dey use to find relative file paths.
4. **Change one input and predict the result**. Compare your prediction with
   wetin really happen, then try the assignment before you open the solution.
5. **Take the quiz after the lesson and write short reflection about**: wetin work,
   wetin surprise you and wetin you wan check again.

Sometimes, exercise cell wey no dey finished na intentional. Use the lesson's
instructions and [validation guide](VALIDATION.md) to know whether na learner's
TODO or reference example wey suppose run without changes.

## Practise one small calculation

Before you work with bigger dataset, try calculation wey you fit check by hand.
The three bird masses below na **made-up practice values in grams,**, no be
observations from the course bird dataset or sample from real population.

Run each example for its own Python cell. Each block include the inputs wey e
need, so you fit run am by itself too. First, we go count observations,
then calculate their mean, and finally make the calculation reusable.

### Step 1: count the observations

```python
bird_masses = [20, 35, 45]
bird_count = len(bird_masses)
print(bird_count)
```

The square brackets dey create *list*, an ordered collection of values.
`len` dey count the items inside am, and `print` dey show the result: `3`. Think of this as
checking how many measurements dey for recording sheet before summarizing am.

### Step 2: calculate the mean

```python
bird_masses = [20, 35, 45]
total_mass = sum(bird_masses)
bird_count = len(bird_masses)
average_mass = total_mass / bird_count
print(f"Mean mass: {average_mass:.1f} g")
```

The *mean* na the sum of the measurements divided by how many dem be.
For here, `20 + 35 + 45` na `100`, and `100 / 3` na about `33.3` grams.
You fit also picture say you dey share the total mass equally among three observations.

The program print `Mean mass: 33.3 g`. The `f` before the quotation marks
make value inside braces show for the text; `:.1f` dey show one decimal
place. Rounding wey you see no change the calculation wey dem store.

### Step 3: use the calculation again

```python
def mean_mass(masses):
    if not masses:
        raise ValueError("Provide at least one mass in grams.")
    return sum(masses) / len(masses)

bird_masses = [20, 35, 45]
average_mass = mean_mass(bird_masses)
print(f"Mean mass: {average_mass:.1f} g")
```

`def` dey define function, and `masses` na the name of the list wey dem give am when dem
call am. `return` dey send the calculated mean back to the person wey call am. The result
still dey be `Mean mass: 33.3 g`, but now you fit use the same operation again with another
list of number measurements in grams.

`if not masses` dey check whether the list empty. If e be like that,
`raise ValueError(...)` dey stop with clear message instead of dividing by zero.
Empty list no mean say the mean na zero; e mean say no mean fit dey calculated
from the observations wey dem supply.

## Put everything together

The small example follow the same pattern as bigger analysis: ask
question, check the observations, do suitable calculation and explain
wetin the result mean. Chart or trained model add tools to this process;
e no remove the need to use good judgement.

Use this loop to connect the sections of the course. Permission, privacy and possible
bias matter throughout, and result wey you no expect fit send you back to your
first question.

```mermaid
flowchart LR
    Q["Ask a question"] --> D["Find appropriate data"]
    D --> P["Prepare and check"]
    P --> A["Analyze and visualize"]
    A --> C["Communicate evidence and limits"]
    C --> Q
```

The diagram use Mermaid, text-based diagram format wey GitHub support.
If your reader show the source instead of drawing, read the steps like this:
question, data, preparation, analysis, communication, then another question.

## Practice with guidance

You don count observations and calculate mean. Now change the inputs
to see which parts of the result depend on the data and which ones depend on its
order.

Predict wetin go happen before each change, then run the third example again.
Keep the original values for your notes so you fit compare results instead
of trying to remember them.

1. Add `100` to the practice list. Predict whether the mean go increase or decrease.
2. Put back the original values and arrange them as `[45, 20, 35]`. Predict
   whether changing their order go change the mean.
3. Try `mean_mass([])` after you don define the function. Read the error message
   and explain why returning zero go mislead person.
4. Write two sentences: one wey describe the calculated mean and another
   wey explain why these made-up observations no fit describe all birds.

For next step with real course data, try the
[loading and analysis examples](examples/README.md). Check where their data come from,
column descriptions and units before you interpret any value.

## Walkthrough of the solution

After you don try the practice, compare your reasoning with these explanations.
Result wey you no expect na useful evidence: check the input values and the
operation before you assume say you need more complicated method.

The same function handle the first two changes because e accept list as
input. The third change dey test the check for empty input on purpose; that
error suppose happen, e no mean say your installation don spoil.

- **Adding bigger observation**: The total go become `200` and the count
  go become `4`, so the mean na `50.0 g`. Bigger value fit move the mean
  well well, na one reason to check the distribution too.
- **Changing the order**: The total and count go remain `100` and `3`, so the
  mean wey dey show go remain `33.3 g`.
- **Removing all observations**: The function go raise `ValueError` with
  `Provide at least one mass in grams.` Collect or provide valid observations
  before you calculate mean.
- **Explain the limit**: You fit write, "The mean of these three practice
  values na about 33.3 g. Dem make am for this exercise, so dem no
  prove the mean mass of any bird population."

## Check wetin you know

Pause and explain these ideas without looking at the code. If you fit explain am
with plain language, na useful way to check whether the calculation make
sense to you.

If answer no clear, go back to the small example instead of adding more
tools. You fit compare your reasoning with the suggested answers below.

1. Why make empty list no produce mean of zero?
2. If two measurements dey increase together, e prove say one dey cause the
   other to change?

<details>
<summary>Compare your reasoning</summary>

Empty list no get any observations. Zero na possible measured result,
no be replacement for evidence wey dey miss.

No. Relationship fit reflect other things wey affect am, how dem
choose observations, or chance. To prove say one thing cause another, you need more evidence and
the right kind of study design.

</details>

## Celebrate wetin you don achieve and choose your next step

You get study path, lesson routine wey you fit repeat, and small calculation
wey you fit explain and adapt. Continue to use those habits when the datasets grow bigger:
check the input, check the operation, and talk about the limits of the result.

Continue with the next lesson for the curriculum before you add another platform.
Cloud activities need their own permissions and cleanup, and one successful
local or automated check no mean say every hosted service dey
available for your account.

- **Learn classical machine learning more deeply**: Continue with
  [Machine Learning for Beginners](https://github.com/microsoft/ML-For-Beginners)
  when you want more practice for choosing and evaluating models.
- **Explore wider AI concepts**: Use
  [AI for Beginners](https://github.com/microsoft/AI-For-Beginners) to study
  other approaches wey this data-science course no cover.
- **Explore generative AI separately**: Use
  [Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners)
  for systems wey dey generate content. This optional extension no replace
  the course's classical Azure Machine Learning track.

If one step no work, check [troubleshooting](TROUBLESHOOTING.md) and
[support](SUPPORT.md), or ask for the
[dedicated Discord channel](https://aka.ms/foundry/discord).
When you dey ask for help, include the lesson, command,
software versions and error message, but remove login details and personal information.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->