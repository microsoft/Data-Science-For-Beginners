# Small Introduction to Statistics and Probability

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/pcm/04-Statistics-Probability.cfc569d84a9f1867.webp)|
|:---:|
| Statistics and Probability - _Sketchnote by [@nitya](https://twitter.com/nitya)_ |

Statistics and Probability na two areas for Mathematics wey dey connect well well, and dem dey important for Data Science. You fit dey work with data even if you no sabi mathematics deep, but e still good make you sabi small small things. For here, we go give you small introduction wey go help you start.

[![Intro Video](../../../../translated_images/pcm/video-prob-and-stats.e4282e5efa2f2543.webp)](https://youtu.be/Z5Zy85g4Yjw)


## Wetin you go learn and wetin you need to know first

Use averages and plots take summarize data, interpret confidence intervals and p-values with care, and know the difference between linear correlation and causation. To read am, you only need sabi lesson 03 and basic arithmetic. For Python practice, follow the root [installation guide](../../INSTALLATION.md) and run the main notebook from this directory (the reference assignment wey come from `solution`).

## [Pre-lecture quiz](https://ff-quizzes.netlify.app/en/ds/quiz/6)

## Probability and Random Variables

**Probability** na number wey dey between 0 and 1 wey dey show how likely one **event** go happen. E dey defined as number of positive outcomes (wey go lead to the event), divided by total number of outcomes, as long as all outcomes get equal chance. For example, if we roll dice, the probability say we go get even number na 3/6 = 0.5.

When we dey talk about events, we dey use **random variables**. For example, the random variable wey represent number wey we get when we roll dice go get values from 1 to 6. The set of numbers from 1 to 6 na **sample space**. We fit talk about the probability of random variable wey dey take one particular value, like P(X=3)=1/6.

The random variable for the example wey we talk before na **discrete**, because e get countable sample space, wey mean say e get separate values wey we fit count. Sometimes, sample space fit be range of real numbers, or the whole set of real numbers. This kind variable na **continuous**. Example na the time wey bus go arrive.

## Probability Distribution

For discrete random variables, e easy to describe the probability of each event with function P(X). For each value *s* from sample space *S*, e go give number from 0 to 1, wey the sum of all values of P(X=s) for all events go equal 1.

The most popular discrete distribution na **uniform distribution**, wey sample space get N elements, with equal probability of 1/N for each one.

E dey harder to describe the probability distribution of continuous variable, wey values dey come from interval [a,b], or the whole set of real numbers &Ropf;. Think about bus arrival time. For exact arrival time *t*, the probability say bus go arrive at that exact time na 0!

> Now you sabi say events wey get 0 probability dey happen, and e dey happen plenty times! At least anytime bus dey arrive!

We fit only talk about the probability say variable go fall inside one interval of values, like P(t<sub>1</sub>&le;X&lt;t<sub>2</sub>). For this case, probability distribution dey described by **probability density function** p(x), wey be like this:

![P(t_1\le X<t_2)=\int_{t_1}^{t_2}p(x)dx](../../../../translated_images/pcm/probability-density.a8aad29f17a14afb.webp)
  
Continuous version of uniform distribution na **continuous uniform**, wey dey defined for one finite interval. Probability say value X go fall inside interval wey get length l na proportional to l, and e go reach 1.

Another important distribution na **normal distribution**, we go talk about am more later.

## Mean, Variance and Standard Deviation

Make we suppose say we observe n values of random variable X: x<sub>1</sub>, x<sub>2</sub>, ..., x<sub>n</sub>. Dem **average** (or **arithmetic average**) na (x<sub>1</sub>+x<sub>2</sub>+...+x<sub>n</sub>)/n. Dem dey also call di mean for di population di **expectation**, wey dem dey write as **E**(X). If sampling assumptions dey suitable, di sample mean dey approach this expectation as di sample dey grow; we go return to those assumptions for di law of large numbers.

> E fit show say for any discrete distribution wey get values {x<sub>1</sub>, x<sub>2</sub>, ..., x<sub>N</sub>} and probabilities p<sub>1</sub>, p<sub>2</sub>, ..., p<sub>N</sub>, the expectation go equal E(X)=x<sub>1</sub>p<sub>1</sub>+x<sub>2</sub>p<sub>2</sub>+...+x<sub>N</sub>p<sub>N</sub>.

To know how far the values dey spread, we fit calculate variance &sigma;<sup>2</sup> = &sum;(x<sub>i</sub> - &mu;)<sup>2</sup>/n, where &mu; na the mean of the sequence. The value &sigma; na **standard deviation**, and &sigma;<sup>2</sup> na **variance**.

Dat formula dey describe variance for di values wey dem observe (wetin NumPy dey use by default). Wen you dey estimate population variance from sample, use sample variance wey get denominator `n - 1`; pandas `var()` and `std()` dey use dis convention by default. Variance get squared units; standard deviation get di original units.

## Mode, Median and Quartiles

Sometimes, mean no dey represent one “typical” value well: small number of extreme observations fit shift am plenty. Di **median** na di value wey dey middle after you arrange dem; if di number of observations na even number, we dey usually find di average of di two middle values. At least half of di observations dey at or below am, and at least half dey at or above am, including ties.

To help us understand how data dey spread, e good to talk about **quartiles**:

* First quartile, or Q1, na value wey 25% of the data dey below am
* Third quartile, or Q3, na value wey 75% of the data dey below am

We fit show the relationship between median and quartiles with diagram wey dem dey call **box plot**:

<img src="../../../../translated_images/pcm/boxplot_explanation.4039b7de08780fd4.webp" alt="Box Plot Explanation" width="50%">

For here, we fit calculate **inter-quartile range** IQR=Q3-Q1, and **outliers** - values wey dey outside the boundaries [Q1-1.5*IQR,Q3+1.5*IQR].

Di **mode** na di value wey dem dey observe pass, and e dey useful for categorical data like colours wey people like pass. If dem code red as 1 and blue as 2, di mean of those codes no describe any favourite colour wey get meaning; di codes na just labels wey dem choose anyhow. Di mode na di colour wey people choose pass. If two or more colours tie for di highest count, dem get more than one mode.

## Real-world Data

When we dey analyze real-life data, dem no dey random variables like that, because we no dey do experiments wey result dey unknown. For example, think about baseball team players, and their body data like height, weight and age. Those numbers no dey random exactly, but we fit still use the same mathematical ideas. For example, sequence of people's weights fit be sequence of values wey dey come from one random variable. Below na sequence of weights of real baseball players from [Major League Baseball](http://mlb.mlb.com/index.jsp), wey dem take from [this dataset](http://wiki.stat.ucla.edu/socr/index.php/SOCR_Data_MLB_HeightsWeights) (we show only first 20 values for your convenience):

```text
[180.0, 215.0, 210.0, 210.0, 188.0, 176.0, 209.0, 200.0, 231.0, 180.0, 188.0, 180.0, 185.0, 160.0, 180.0, 185.0, 197.0, 189.0, 185.0, 219.0]
```

> **Note**: To see example of how to work with this dataset, check the [accompanying notebook](notebook.ipynb). E get challenges for this lesson, and you fit complete dem by adding code to the notebook. If you no sabi how to work with data, no worry - we go come back to working with data using Python later. If you no sabi how to run code for Jupyter Notebook, check [this article](https://soshnikov.com/education/how-to-execute-notebooks-from-github/).

Here na box plot wey dey show mean, median and quartiles for our data:

![Weight Box Plot](../../../../translated_images/pcm/weight-boxplot.1dbab1c03af26f8a.webp)

Since our data get information about different player **roles**, we fit also do box plot by role - e go help us see how parameter values dey different for roles. This time we go look height:

![Box plot by role](../../../../translated_images/pcm/boxplot_byrole.036b27a1c3f52d42.webp)

Dis diagram dey suggest say first basemen for dis sample dey taller on average pass second basemen. Later, we go test di difference more formally, as we dey state di assumptions and limits of dat comparison.

> Probability model fit help us think through wetin we observe, but we gats consider how dem collect the data. The records fit depend on one another or no represent the whole group. To use statistical method no mean say the prediction go reliable by itself.

To see how our data dey spread, we fit draw graph wey dem dey call **histogram**. X-axis go get number of different weight intervals (bins), and vertical axis go show how many times our random variable sample dey inside one interval.

![Histogram of real world data](../../../../translated_images/pcm/weight-histogram.bfd00caf7fc30b14.webp)

From this histogram, you fit see say all values dey gather around one mean weight, and as we dey go far from that weight, the fewer weights we go see. E mean say e no likely say baseball player weight go dey very different from the mean weight. Variance of weights dey show how much weights fit dey different from the mean.

> Another population, like university students, fit get different mean, variance **and shape**. Model wey dem train with baseball players no automatically suit that population. Na one reason to check who dataset represent.
>
## Normal Distribution

The distribution of weights wey we see before na very common, and many measurements for real world dey follow the same type of distribution, but with different mean and variance. This distribution na **normal distribution**, and e dey very important for statistics.

Normal distribution na useful way to estimate some measurements, e no be rule say all measurements dey follow am. After we don check say the estimate dey okay, we fit simulate weights using the observed mean and standard deviation:

```python
samples = np.random.normal(mean,std,1000)
``` 

If we draw histogram of the samples we generate, e go look like the one wey we show before. And if we increase the number of samples and bins, we fit generate picture of normal distribution wey dey closer to perfect:

![Normal Distribution with mean=0 and std.dev=1](../../../../translated_images/pcm/normal-histogram.dfae0d67c202137d.webp)

*Normal Distribution with mean=0 and std.dev=1*

## Confidence Intervals

When we dey talk about weights of baseball players, we dey assume say e get one **random variable W** wey represent the ideal probability distribution of weights of all baseball players (we dey call am **population**). Our sequence of weights na subset of all baseball players wey we dey call **sample**. One interesting question na, we fit know the parameters of distribution of W, like mean and variance of the population?

The easiest answer na to calculate mean and variance of our sample. But e fit happen say our random sample no represent the whole population well. So e make sense to talk about **confidence interval**.

> One **95% confidence interval** na result from procedure wey go include the fixed population mean for about 95% of repeated independent samples, if e follow the assumptions. E no mean say 95% of players dey inside the interval or say interval wey dem don calculate already get 95% chance to contain the mean.

For repeated samples, the sample mean and interval endpoints dey change; the population mean &mu; no dey change. We need a representative sampling process and correct independence assumptions. A narrow interval no fit correct biased sampling.

Dis notebook dey use one **Student's t interval**. For observations wey dey independent and follow normal distribution, di standardized sample mean wey use di estimated standard deviation dey follow Student's t distribution. For other populations, dis fit just be approximation; check sample size, skew and dependence.

> **Interestin fact**: Dem name Student distribution afta one mathematician wey im name na William Sealy Gosset. E publish im paper wit di pseudonym "Student". E dey work for Guinness brewery, and one of di tori be say im oga no wan make public sabi say dem dey use statistical test to check di quality of raw materials.

For confidence p, take di positive `(1+p)/2` quantile A for Student's t distribution wey get `n-1` degrees of freedom. Di interval na X&pm;A*D/&radic;n, where X na di sample mean and D na di sample standard deviation.

> **Note**: We no go discuss di important concept of [degrees of freedom](https://en.wikipedia.org/wiki/Degrees_of_freedom_(statistics)) for here, but e dey very important for Student distribution. If you wan sabi am well, check better books on statistics.

Example of how to calculate confidence interval for weights and heights dey for di [accompanying notebooks](notebook.ipynb).

| p | Average weight |
|-----|-----------|
| 0.85 | 201.69±0.94 |
| 0.90 | 201.69±1.08 |
| 0.95 | 201.69±1.28 |

Weight dey pounds and height dey inches. The bundled TSV dey store **height before weight**. We leave out the one missing weight instead of making up a value from the player before am; 1,033 weights wey dem observe contribute to these intervals.

Notice say as di confidence probability dey increase, di confidence interval dey wide pass.

## Hypothesis Testing 

For our baseball players dataset, we get different player roles, and we fit summarize dem like dis (check di [accompanying notebook](notebook.ipynb) to see how we calculate dis table):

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

We fit notice say di mean height of first basemen high pass di one of second basemen. So, we fit wan conclude say **first basemen tall pass second basemen**.

> Dis kain statement na wetin dem dey call **hypothesis**, because we no sabi for sure whether e true or not.

But e no dey always clear whether we fit make dis kain conclusion. From wetin we don discuss, we sabi say each mean get im own confidence interval, so di difference fit just be statistical error. We need one more formal way to test di hypothesis.

Make we calculate di confidence intervals for di heights of first and second basemen separately:

| Confidence | First Basemen | Second Basemen |
|------------|---------------|----------------|
| 0.85 | 73.62..74.38 | 71.04..71.69 |
| 0.90 | 73.56..74.44 | 70.99..71.73 |
| 0.95 | 73.47..74.53 | 70.92..71.81 |

Di intervals wey dem show no overlap, e suggest say difference dey. To compare separate intervals no be the same as testing for difference, and none of the two ways prove say di claim apply to every player or every population.

More formally, di problem we dey solve na to check if **two probability distributions dey di same**, or at least get di same parameters. Depending on di distribution, we go use different tests. If we sabi say di distributions dey normal, we fit use **[Student t-test](https://en.wikipedia.org/wiki/Student%27s_t-test)**.

For here, we use **Welch's two-sample t-test**, wey no dey assume say population variances equal. E null hypothesis na say the average heights for the two populations equal. The t-statistic show the observed difference between the averages compared with the estimated standard error.

SciPy wey `ttest_ind(..., equal_var=False)` e dey return t-statistic and two-sided p-value. P-value na probability say, **when we assume say null hypothesis and test assumptions dey correct**, result wey dey at least as extreme as wetin we observe fit happen. E no mean say null hypothesis get probability say e true. Choose significance level before testing, and report the difference for inches plus the p-value.

For example, di comparison between di heights of first and second basemen give us dis result: 

```python
from scipy.stats import ttest_ind

tval, pval = ttest_ind(df.loc[df['Role']=='First_Baseman',['Height']], df.loc[df['Role']=='Second_Baseman',['Height']],equal_var=False)
print(f"T-value = {tval[0]:.2f}\nP-value: {pval[0]}")
```

```text
T-value = 7.65
P-value: 9.137321189738925e-12
```

Di p-value wey small na evidence say di mean height no equal, if we follow di test assumptions. For dis sample, first basemen average about 2.64 inches taller. Dis comparison wey no involve experiment no prove say playing one position dey cause height difference.

We get other types of hypothesis wey we fit test, like:

* To check whether the data we observe fit a particular distribution; if we no reject am, e no prove say that distribution dey correct.
* To test population mean against one particular value
* To compare the means of several samples (for example, wetin be the difference for happiness levels among different age groups)

## Law of Large Numbers and Central Limit Theorem

Di **central limit theorem** dey explain why normal approximations dey show up for averages. For independent observations wey get the same distribution and finite mean &mu; and finite positive variance &sigma;<sup>2</sup>, the standardized sample mean dey approach one normal distribution as N dey grow. For N wey big enough, the sample mean `(X₁ + ... + Xₙ)/N` dey approximately follow normal distribution wit mean &mu; and variance &sigma;<sup>2</sup>/N.

> Dis one concern how repeated sample means dey distribute, no be how di original observations dey distribute. E no apply to any kind dependent observations or distributions wey get infinite variance unless extra conditions dey.

Di **law of plenty numbers** na result wey different: when di right assumptions hold, average for di sample fit come as close as you like to &mu; as di sample size dey increase. E no promise say dem go exactly equal for any finite sample.

## Covariance and Correlation

One thing wey Data Science dey do na to find di relationship between data. We go talk say two sequences **correlate** if dem dey behave di same way at di same time, like if dem dey rise/fall together, or if one dey rise when di other one dey fall. In short, e go be like say di two sequences get some kind connection.

> Correlation alone no dey prove say one thing cause another. Confounding variables, selection effects, and chance fit create an association. Plot the data and check how dem collect am before you interpret the correlation.

Mathematically, di main concept wey dey show di relationship between two random variables na **covariance**, wey we dey calculate like dis: Cov(X,Y) = **E**\[(X-**E**(X))(Y-**E**(Y))\]. We dey calculate di deviation of di two variables from their mean values, then multiply di deviations. If di two variables dey deviate together, di product go dey positive, and di covariance go dey positive. If di two variables dey deviate opposite (one go down when di other go up), di product go dey negative, and di covariance go dey negative. If di deviations no dey related, di covariance go dey near zero.

Covariance dey depend on measurement units. If you divide am by both standard deviations, you get **Pearson correlation**, wey dey between -1 and 1 when both variables get nonzero variance. Values 1 and -1 mean say dem get perfect positive and negative linear relationships; 0 mean say no linear relationship, **e no mean say dem independent**. For example, X and X² fit get zero correlation for a symmetric distribution of X, even though dem depend on each other.

**Example**: We fit calculate di correlation between di weights and heights of baseball players from di dataset wey we mention:

```python
complete = df[['Weight', 'Height']].dropna()
print(complete.corr().to_numpy())
```

Di result go give us **correlation matrix** like dis:

```text
[[1.         0.53188586]
 [0.53188586 1.        ]]
```

> For correlation matrix C, C<sub>ij</sub> na di correlation wey dey between variables S<sub>i</sub> and S<sub>j</sub>. Diagonal entries dey 1 when di variable get nonzero variance and enough valid observations. Columns wey constant or no get enough observations fit produce undefined (`NaN`) values instead.

For our case, di value 0.53 show say weight and height of person get some correlation. We fit also draw scatter plot of one value against di other to see di relationship:

![Relationship between weight and height](../../../../translated_images/pcm/weight-height-relationship.3f06bde4ca2aba99.webp)

> More examples of correlation and covariance dey for di [accompanying notebook](notebook.ipynb).

## Conclusion

For dis section, we don learn:

* basic statistical properties wey data get, like mean, variance, mode and quartiles
* different distributions of random variables, including normal distribution
* how to find correlation between different properties
* how to use statistical tests to check evidence for hypotheses, without claiming say na proof,
* how to calculate confidence intervals for random variable based on data sample

Even though dis no be everything wey dey for probability and statistics, e suppose give you better foundation to start dis course.

## 🚀 Challenge

Use di sample code for di notebook to test other hypothesis like: 

1. First basemen old pass second basemen
2. First basemen tall pass third basemen
3. Shortstops tall pass second basemen

## [Post-lecture quiz](https://ff-quizzes.netlify.app/en/ds/quiz/7)

## Review & Self Study

Probability and statistics na very broad topic wey fit even get im own course. If you wan sabi di theory well, you fit read some of dis books:

1. [Carlos Fernandez-Granda](https://cims.nyu.edu/~cfgranda/) from New York University get better lecture notes [Probability and Statistics for Data Science](https://cims.nyu.edu/~cfgranda/pages/stuff/probability_stats_for_DS.pdf) (available online)
1. [Peter and Andrew Bruce. Practical Statistics for Data Scientists.](https://www.oreilly.com/library/view/practical-statistics-for/9781491952955/) [[sample code in R](https://github.com/andrewgbruce/statistics-for-data-scientists)]. 
1. [James D. Miller. Statistics for Data Science](https://www.packtpub.com/product/statistics-for-data-science/9781788290678) [[sample code in R](https://github.com/PacktPublishing/Statistics-for-Data-Science)]

## Assignment

[Small Diabetes Study](assignment.md)

## Credits

Dis lesson na work of ♥️ by [Dmitry Soshnikov](http://soshnikov.com)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->