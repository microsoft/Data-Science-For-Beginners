# A Brief Introduction to Statisticscs and Probability

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/en/04-Statistics-Probability.cfc569d84a9f1867.webp)|
|:---:|
| Statistics and Probability - _Sketchnote by [@nitya](https://twitter.com/nitya)_ |

Statistics and Probability Theory are two highly related areas of Mathematics that are highly relevant to Data Science. It is possible to work with data without deep knowledge of mathematics, but it is still better to know at least some basic concepts. Here we will present a short introduction that will help you get started.

[![Intro Video](../../../../translated_images/en/video-prob-and-stats.e4282e5efa2f2543.webp)](https://youtu.be/Z5Zy85g4Yjw)


## Learning objectives and prerequisites

Use averages and plots to summarize data, interpret confidence intervals and p-values carefully, and distinguish linear correlation from causation. Familiarity with lesson 03 and basic arithmetic is enough for the reading. For Python practice, follow the root [installation guide](../../INSTALLATION.md) and run the main notebook from this directory (the reference assignment from `solution`).

## [Pre-lecture quiz](https://ff-quizzes.netlify.app/en/ds/quiz/6)

## Probability and Random Variables

**Probability** is a number between 0 and 1 that expresses how probable an **event** is. It is defined as the number of positive outcomes (that lead to the event), divided by the total number of outcomes, given that all outcomes are equally probable. For example, when we roll a die, the probability of getting an even number is 3/6 = 0.5.

When we talk about events, we use **random variables**. For example, the random variable that represents the number obtained when rolling a die would take values from 1 to 6. The set of numbers from 1 to 6 is called **sample space**. We can talk about the probability of a random variable taking a certain value, for example P(X=3)=1/6.

The random variable in the previous example is called **discrete**, because it has a countable sample space, i.e. there are separate values that can be enumerated. There are cases when the sample space is a range of real numbers, or the whole set of real numbers. Such variables are called **continuous**. A good example is the time when the bus arrives.

## Probability Distribution

In the case of discrete random variables, it is easy to describe the probability of each event by a function P(X). For each value *s* from the sample space *S* it will give a number from 0 to 1, such that the sum of all values of P(X=s) for all events would be 1.

The best-known discrete distribution is the **uniform distribution**, in which there is a sample space of N elements, with equal probability of 1/N for each of them. 

It is more difficult to describe the probability distribution of a continuous variable, with values drawn from some interval [a,b], or the whole set of real numbers &Ropf;. Consider the case of bus arrival time. In fact, for each exact arrival time *t*, the probability of a bus arriving at exactly that time is 0!

> Now you know that events with probability 0 happen, and very often! At least every time the bus arrives!

We can only talk about the probability of a variable falling in a given interval of values, e.g. P(t<sub>1</sub>&le;X&lt;t<sub>2</sub>). In this case, the probability distribution is described by a **probability density function** p(x), such that

![P(t_1\le X<t_2)=\int_{t_1}^{t_2}p(x)dx](../../../../translated_images/en/probability-density.a8aad29f17a14afb.webp)
  
A continuous analogue of the uniform distribution is called **continuous uniform**, which is defined on a finite interval. The probability that the value X falls into an interval of length l is proportional to l, and rises up to 1.

Another important distribution is the **normal distribution**, which we will discuss in more detail below.

## Mean, Variance and Standard Deviation

Suppose we observe n values of a random variable X: x<sub>1</sub>, x<sub>2</sub>, ..., x<sub>n</sub>. Their **mean** (or **arithmetic average**) is (x<sub>1</sub>+x<sub>2</sub>+...+x<sub>n</sub>)/n. The population mean is also called the **expectation**, denoted **E**(X). Under suitable sampling assumptions, the sample mean approaches this expectation as the sample grows; we return to those assumptions in the law of large numbers.

> It can be shown that for any discrete distribution with values {x<sub>1</sub>, x<sub>2</sub>, ..., x<sub>N</sub>} and corresponding probabilities p<sub>1</sub>, p<sub>2</sub>, ..., p<sub>N</sub>, the expectation is equal to E(X)=x<sub>1</sub>p<sub>1</sub>+x<sub>2</sub>p<sub>2</sub>+...+x<sub>N</sub>p<sub>N</sub>.

To identify how spread out the values are, we can compute the variance &sigma;<sup>2</sup> = &sum;(x<sub>i</sub> - &mu;)<sup>2</sup>/n, where &mu; is the mean of the sequence. The value &sigma; is called **standard deviation**, and &sigma;<sup>2</sup> is called the **variance**.

That formula describes the variance of the observed values (NumPy's default). When estimating population variance from a sample, use the sample variance with denominator `n - 1`; pandas `var()` and `std()` use this convention by default. Variance has squared units; standard deviation has the original units.

## Mode, Median and Quartiles

Sometimes the mean does not adequately represent a "typical" value: a few extreme observations can move it substantially. The **median** is the middle value after sorting; for an even number of observations, we usually average the two middle values. At least half the observations are at or below it and at least half are at or above it, including ties.

To help us understand the distribution of data, it is helpful to talk about **quartiles**:

* The first quartile, or Q1, is a value such that 25% of the data fall below it
* The third quartile, or Q3, is a value such that 75% of the data fall below it

Graphically, we can represent the relationship between the median and quartiles in a diagram called the **box plot**:

<img src="../../../../translated_images/en/boxplot_explanation.4039b7de08780fd4.webp" alt="Box Plot Explanation" width="50%">

Here we also compute the **interquartile range** IQR=Q3-Q1, and so-called **outliers** - values that lie outside the boundaries [Q1-1.5*IQR,Q3+1.5*IQR].

The **mode** is the most frequently observed value and is useful for categorical data such as favorite colors. If red is coded as 1 and blue as 2, the mean of those codes does not describe a meaningful favorite color; the codes are arbitrary labels. The mode is the most popular color. If two or more colors tie for the highest count, there are multiple modes.

## Real-world Data

When we analyze data from real life, they often are not random variables as such, in the sense that we do not perform experiments with unknown results. For example, consider a team of baseball players and their body data, such as height, weight and age. Those numbers are not exactly random, but we can still apply the same mathematical concepts. For example, a sequence of people's weights can be considered a sequence of values drawn from some random variable. Below is the sequence of weights of actual baseball players from [Major League Baseball](http://mlb.mlb.com/index.jsp), taken from [this dataset](http://wiki.stat.ucla.edu/socr/index.php/SOCR_Data_MLB_HeightsWeights) (for your convenience, only the first 20 values are shown):

```text
[180.0, 215.0, 210.0, 210.0, 188.0, 176.0, 209.0, 200.0, 231.0, 180.0, 188.0, 180.0, 185.0, 160.0, 180.0, 185.0, 197.0, 189.0, 185.0, 219.0]
```

> **Note**: To see an example of working with this dataset, have a look at the [accompanying notebook](notebook.ipynb). There are also a number of challenges throughout this lesson, and you may complete them by adding some code to that notebook. If you are not sure how to work with data, do not worry - we will return to working with data using Python later. If you do not know how to run code in Jupyter Notebook, have a look at [this article](https://soshnikov.com/education/how-to-execute-notebooks-from-github/).

Here is the box plot showing the mean, median and quartiles for our data:

![Weight Box Plot](../../../../translated_images/en/weight-boxplot.1dbab1c03af26f8a.webp)

Since our data contains information about different player **roles**, we can also create a box plot by role - it will give us an idea of how parameter values differ across roles. This time we will consider height:

![Box plot by role](../../../../translated_images/en/boxplot_byrole.036b27a1c3f52d42.webp)

This diagram suggests that first basemen in this sample are taller on average than second basemen. Later we will test the difference more formally, while stating the assumptions and limits of that comparison.

> A probability model can help us reason about observations, but we must consider how the data was collected. Records may be dependent or unrepresentative. Applying a statistical method does not, by itself, make a prediction reliable.

To see what the distribution of our data looks like, we can plot a graph called a **histogram**. The X-axis would contain a number of different weight intervals (so-called **bins**), and the vertical axis would show the number of times our random-variable sample fell inside a given interval. 

![Histogram of real-world data](../../../../translated_images/en/weight-histogram.bfd00caf7fc30b14.webp)

From this histogram you can see that all values are centered around a certain mean weight, and the further we move from that weight, the fewer weights of that value are encountered. I.e., it is very improbable that the weight of a baseball player would be very different from the mean weight. The variance of weights shows the extent to which weights are likely to differ from the mean.

> A different population, such as university students, can have a different mean, variance **and shape**. A model trained on baseball players is not automatically suitable for that population. This is one reason to examine who is represented in a dataset.
>
## Normal Distribution

The distribution of weights that we have seen above is very typical, and many real-world measurements follow the same type of distribution, but with different means and variances. This distribution is called the **normal distribution**, and it plays a very important role in statistics.

The normal distribution is a useful approximation for some measurements, not a rule that all measurements follow. After checking that approximation, we can simulate weights using the observed mean and standard deviation:

```python
samples = np.random.normal(mean,std,1000)
``` 

If we plot the histogram of the generated samples, we will see a picture very similar to the one shown above. And if we increase the number of samples and the number of bins, we can generate a picture of a normal distribution that is closer to ideal:

![Normal Distribution with mean=0 and std.dev=1](../../../../translated_images/en/normal-histogram.dfae0d67c202137d.webp)

*Normal Distribution with mean=0 and std.dev=1*

## Confidence Intervals

When we talk about the weights of baseball players, we assume that there is a certain **random variable W** that corresponds to the ideal probability distribution of the weights of all baseball players (so-called **population**). Our sequence of weights corresponds to a subset of all baseball players that we call a **sample**. An interesting question is: can we know the parameters of the distribution of W, i.e. the mean and variance of the population?

The easiest answer would be to calculate the mean and variance of our sample. However, it could happen that our random sample does not accurately represent the complete population. Thus, it makes sense to talk about a **confidence interval**.

> A **95% confidence interval** is produced by a procedure that would include the fixed population mean in about 95% of repeated independent samples, under its assumptions. It is not a statement that 95% of players fall inside the interval or that an already computed interval has a 95% probability of containing the mean.

Across repeated samples, the sample mean and interval endpoints vary; the population mean &mu; does not. We need a representative sampling process and appropriate independence assumptions. A narrow interval cannot correct biased sampling.

The notebook uses a **Student's t interval**. For independent normally distributed observations, the standardized sample mean using the estimated standard deviation follows Student's t distribution. For other populations this can be an approximation; inspect sample size, skew and dependence.

> **Interesting fact**: Student's distribution is named after the mathematician William Sealy Gosset, who published his paper under the pseudonym "Student". He worked in the Guinness brewery, and, according to one version, his employer did not want the general public to know that they were using statistical tests to determine the quality of raw materials.

For confidence p, take the positive `(1+p)/2` quantile A of Student's t distribution with `n-1` degrees of freedom. The interval is X&pm;A*D/&radic;n, where X is the sample mean and D is the sample standard deviation.

> **Note**: We also omit the discussion of an important concept of [degrees of freedom](https://en.wikipedia.org/wiki/Degrees_of_freedom_(statistics)), which is important in relation to Student distribution. You can refer to more complete books on statistics to understand this concept deeper.

An example of calculating confidence interval for weights and heights is given in the [accompanying notebooks](notebook.ipynb).

| p | Weight mean |
|-----|-----------|
| 0.85 | 201.69±0.94 |
| 0.90 | 201.69±1.08 |
| 0.95 | 201.69±1.28 |

Weights are in pounds and heights in inches. The bundled TSV stores **height before weight**. We omit the one missing weight rather than inventing a value from the preceding player; 1,033 observed weights contribute to these intervals.

Notice that the higher is the confidence probability, the wider is the confidence interval. 

## Hypothesis Testing 

In our baseball players dataset, there are different player roles, that can be summarized below (look at the [accompanying notebook](notebook.ipynb) to see how this table can be calculated):

| Role | Height | Weight | Count |
|------|--------|--------|-------|
| Catcher | 72.723684 | 204.328947 | 76 |
| Designated_Hitter | 74.222222 | 220.888889 | 18 |
| First_Baseman | 74.000000 | 213.109091 | 55 |
| Outfielder | 73.010309 | 199.113402 | 194 |
| Relief_Pitcher | 74.374603 | 203.517460 | 315 |
| Second_Baseman | 71.362069 | 184.344828 | 58 |
| Shortstop | 71.903846 | 182.923077 | 52 |
| Starting_Pitcher | 74.719457 | 205.163636 | 221 |
| Third_Baseman | 73.044444 | 200.955556 | 45 |

We can notice that the mean heights of first basemen is higher than that of second basemen. Thus, we may be tempted to conclude that **first basemen are higher than second basemen**.

> This statement is called **a hypothesis**, because we do not know whether the fact is actually true or not.

However, it is not always obvious whether we can make this conclusion. From the discussion above we know that each mean has an associated confidence interval, and thus this difference can just be a statistical error. We need some more formal way to test our hypothesis.

Let's compute confidence intervals separately for heights of first and second basemen:

| Confidence | First Basemen | Second Basemen |
|------------|---------------|----------------|
| 0.85 | 73.62..74.38 | 71.04..71.69 |
| 0.90 | 73.56..74.44 | 70.99..71.73 |
| 0.95 | 73.47..74.53 | 70.92..71.81 |

The displayed intervals do not overlap, suggesting a difference. Comparing separate intervals is not the same as testing a difference, and neither approach proves a claim about every player or every population.

More formally, the problem we are solving is to see if **two probability distributions are the same**, or at least have the same parameters. Depending on the distribution, we need to use different tests for that. If we know that our distributions are normal, we can apply **[Student t-test](https://en.wikipedia.org/wiki/Student%27s_t-test)**. 

Here we use **Welch's two-sample t-test**, which does not assume equal population variances. Its null hypothesis is that the two population mean heights are equal. The t-statistic expresses the observed mean difference relative to its estimated standard error.

SciPy's `ttest_ind(..., equal_var=False)` returns a t-statistic and a two-sided p-value. The p-value is the probability, **assuming the null hypothesis and test assumptions**, of a result at least as extreme as observed. It is not the probability that the null hypothesis is true. Choose a significance level before testing and report the difference in inches as well as the p-value.

For example, our comparison between heights of first and second basemen give us the following results: 

```python
from scipy.stats import ttest_ind

tval, pval = ttest_ind(df.loc[df['Role']=='First_Baseman',['Height']], df.loc[df['Role']=='Second_Baseman',['Height']],equal_var=False)
print(f"T-value = {tval[0]:.2f}\nP-value: {pval[0]}")
```

```text
T-value = 7.65
P-value: 9.137321189738925e-12
```

The small p-value is evidence against equal mean heights under the test assumptions. First basemen in this sample average about 2.64 inches taller. This observational comparison does not establish that playing a position causes a height difference.

There are also different other types of hypothesis that we might want to test, for example:

* To assess whether observed data are compatible with a specified distribution; failing to reject does not prove that distribution.
* To test a population mean against a specified value
* To compare means of a number of samples (eg. what is the difference in happiness levels among different age groups)

## Law of Large Numbers and Central Limit Theorem

The **central limit theorem** explains why normal approximations arise for averages. For independent, identically distributed observations with finite mean &mu; and finite positive variance &sigma;<sup>2</sup>, the standardized sample mean approaches a normal distribution as N grows. For sufficiently large N, the sample mean `(X₁ + ... + Xₙ)/N` is approximately normal with mean &mu; and variance &sigma;<sup>2</sup>/N.

> This concerns the distribution of repeated sample means, not the distribution of the original observations. It does not apply to arbitrary dependent observations or infinite-variance distributions without additional conditions.

The **law of large numbers** is a distinct result: under suitable assumptions, the sample mean gets arbitrarily close to &mu; as sample size increases. It does not promise exact equality in a finite sample.

## Covariance and Correlation

One of the things Data Science does is finding relations between data. We say that two sequences **correlate** when they exhibit the similar behavior at the same time, i.e. they either rise/fall simultaneously, or one sequence rises when another one falls and vice versa. In other words, there seems to be some relation between two sequences.

> Correlation alone does not establish a causal relationship. Confounding variables, selection effects and chance can produce an association. Plot the data and examine how it was collected before interpreting a correlation.

 Mathematically, the main concept that shows the relation between two random variables is **covariance**, that is computed like this: Cov(X,Y) = **E**\[(X-**E**(X))(Y-**E**(Y))\]. We compute the deviation of both variables from their mean values, and then product of those deviations. If both variables deviate together, the product would always be a positive value, that would add up to positive covariance. If both variables deviate out-of-sync (i.e. one falls below average when another one rises above average), we will always get negative numbers, that will add up to negative covariance. If the deviations are not dependent, they will add up to roughly zero.

Covariance depends on measurement units. Dividing by both standard deviations gives **Pearson correlation**, between -1 and 1 when both variables have nonzero variance. Values 1 and -1 indicate perfect positive and negative linear relationships; 0 means no linear relationship, **not independence**. For example, X and X² can have zero correlation for a symmetric distribution of X while being dependent.

**Example**: We can compute correlation between weights and heights of baseball players from the dataset mentioned above:

```python
complete = df[['Weight', 'Height']].dropna()
print(complete.corr().to_numpy())
```

As a result, we get **correlation matrix** like this one:

```text
[[1.         0.53188586]
 [0.53188586 1.        ]]
```

> In a correlation matrix C, C<sub>ij</sub> is the correlation between variables S<sub>i</sub> and S<sub>j</sub>. Diagonal entries are 1 when the variable has nonzero variance and enough valid observations. Constant or insufficiently observed columns can produce undefined (`NaN`) entries instead.

In our case, the value 0.53 indicates that there is some correlation between weight and height of a person. We can also make the scatter plot of one value against the other to see the relationship visually:

![Relationship between weight and height](../../../../translated_images/en/weight-height-relationship.3f06bde4ca2aba99.webp)

> More examples of correlation and covariance can be found in [accompanying notebook](notebook.ipynb).

## Conclusion

In this section, we have learnt:

* basic statistical properties of data, such as mean, variance, mode and quartiles
* different distributions of random variables, including normal distribution
* how to find correlation between different properties
* how to use statistical tests to assess evidence for hypotheses, without claiming proof,
* how to compute confidence intervals for random variable given data sample

While this is definitely not exhaustive list of topics that exist within probability and statistics, it should be enough to give you a good start into this course.

## 🚀 Challenge

Use the sample code in the notebook to test other hypothesis that: 

1. First basemen are older than second basemen
2. First basemen are taller than third basemen
3. Shortstops are taller than second basemen

## [Post-lecture quiz](https://ff-quizzes.netlify.app/en/ds/quiz/7)

## Review & Self Study

Probability and statistics is such a broad topic that it deserves its own course. If you are interested to go deeper into theory, you may want to continue reading some of the following books:

1. [Carlos Fernandez-Granda](https://cims.nyu.edu/~cfgranda/) from New York University has great lecture notes [Probability and Statistics for Data Science](https://cims.nyu.edu/~cfgranda/pages/stuff/probability_stats_for_DS.pdf) (available online)
1. [Peter and Andrew Bruce. Practical Statistics for Data Scientists.](https://www.oreilly.com/library/view/practical-statistics-for/9781491952955/) [[sample code in R](https://github.com/andrewgbruce/statistics-for-data-scientists)]. 
1. [James D. Miller. Statistics for Data Science](https://www.packtpub.com/product/statistics-for-data-science/9781788290678) [[sample code in R](https://github.com/PacktPublishing/Statistics-for-Data-Science)]

## Assignment

[Small Diabetes Study](assignment.md)

## Credits

This lesson has been authored with ♥️ by [Dmitry Soshnikov](http://soshnikov.com)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->