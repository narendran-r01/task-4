# Statistical Analysis: Alcohol in Wine Class 0 and Wine Class 1

## 1. Summary
Wines in Class 0 have more alcohol on average than wines in Class 1: **13.74 compared with 12.28**. The difference is **1.47 units** (95% CI: 1.29 to 1.64). It is statistically significant (Welch's t = 16.71, p < 0.001) and very large (Cohen's d = 2.90).

## 2. Research question
Is the average alcohol measurement significantly different between Wine Class 0 and Wine Class 1?

## 3. Hypotheses
Let μ0 and μ1 be the population mean alcohol of Class 0 and Class 1.

- **Null hypothesis (H0):** μ0 = μ1. There is no difference in mean alcohol.
- **Alternative hypothesis (H1):** μ0 ≠ μ1. There is a difference in mean alcohol.

The test is two-sided with significance level **α = 0.05**.

## 4. Dataset
The UCI Wine Recognition Dataset contains chemical analyses of 178 wines from three cultivars (grape varieties) grown in the same region of Italy. The copy used here is the one bundled with scikit-learn, saved as `wine_dataset.csv`.

- 178 rows, 13 chemical measurements and 1 class column
- No missing values and no duplicate rows
- scikit-learn labels the classes 0, 1, 2. These correspond to UCI classes 1, 2, 3
- This study uses Class 0 (n = 59) and Class 1 (n = 71), 130 wines in total

The variables are **wine class** (categorical, two groups) and **alcohol** (continuous). The dataset does not state the unit of alcohol. It is probably percent by volume, but this report calls it "units".

Source: Aeberhard, S. and Forina, M. (1992). *Wine* [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C5PC7J

## 5. Choice of test
We compare the **means** of one continuous variable between **two independent groups**, so an independent-samples t-test fits. **Welch's version** was chosen because it does not assume equal variances or equal group sizes. It was chosen for this reason, not because of the result of a variance test.

- A chi-square test is for two categorical variables.
- ANOVA is normally used for three or more groups.
- Correlation is for the relationship between two continuous variables.

## 6. Descriptive statistics

| Statistic | Class 0 | Class 1 |
|---|---|---|
| Sample size | 59 | 71 |
| Mean | 13.745 | 12.279 |
| Standard deviation | 0.462 | 0.538 |
| Variance | 0.214 | 0.289 |
| Minimum | 12.85 | 11.03 |
| First quartile | 13.400 | 11.915 |
| Median | 13.750 | 12.290 |
| Third quartile | 14.100 | 12.515 |
| Maximum | 14.83 | 13.86 |
| Skewness | 0.071 | 0.580 |
| Excess kurtosis | -0.542 | 0.749 |

![Histogram](visualizations/histogram.png)

![Box plot](visualizations/boxplot.png)

## 7. Assumption checks

**Independence.** Each row is a separate wine and no wine is in both classes. The documentation does not describe how the wines were sampled, so independence is assumed.

**Normality** (Shapiro-Wilk, H0: the data come from a normal distribution):

| Group | W | p-value | Conclusion |
|---|---|---|---|
| Class 0 | 0.981 | 0.479 | No evidence against normality |
| Class 1 | 0.972 | 0.114 | No evidence against normality |

![Q-Q plots](visualizations/qq_plots.png)

The Q-Q points lie close to the line. Class 1 has a mild right tail. With 59 and 71 observations, the t-test is also fairly robust to small departures from normality.

**Variance** (Levene's test, median-centred): F = 0.312, p = 0.577. There is no evidence that the variances differ. Welch's test is still valid.

**Outliers.** Using the 1.5 × IQR rule, Class 0 has none and Class 1 has three high values (13.49, 13.67, 13.86). They were kept because there is no evidence that they are errors. Without them the difference is 1.53 and the conclusion is the same (p < 0.001).

## 8. Results

| Measure | Value |
|---|---|
| Mean difference (Class 0 − Class 1) | 1.466 |
| Standard error | 0.0877 |
| Welch's t statistic | 16.71 |
| Degrees of freedom | 127.85 |
| p-value (two-sided) | 5.93 × 10⁻³⁴ |
| 95% confidence interval | 1.292 to 1.640 |
| Cohen's d | 2.90 (bootstrap 95% CI: 2.43 to 3.55) |
| Hedges' g | 2.89 |

![Confidence interval](visualizations/mean_difference_ci.png)

A Mann-Whitney U test, which does not assume normality, also found a clear difference (U = 4079.5, p = 1.67 × 10⁻²⁰).

## 9. Interpretation

### Statistical significance
Because p < 0.05, **we reject the null hypothesis**. There is strong evidence that mean alcohol differs between the two classes.

The p-value means: *if the two population means were really equal (and the test assumptions held), the chance of getting a t statistic at least this far from zero would be about 5.9 × 10⁻³⁴.*

The p-value is **not** the probability that H0 is true, and it does not measure the size of the difference.

**Confidence interval:** the data are consistent with a true difference of about 1.29 to 1.64 units. "95%" means that this method captures the true difference in 95% of repeated samples. The interval does not include zero.

### Practical significance
- Class 0 is higher by 1.47 units, about 11.9% of the Class 1 mean. If the unit is percent by volume, this is about 1.5 percentage points.
- Cohen's d = 2.90 means the means are almost three pooled standard deviations apart. The usual guide calls 0.8 "large".
- If one wine is picked at random from each class in this sample, the Class 0 wine has more alcohol about 97% of the time.

This is a meaningful difference for describing these two cultivars. However, the distributions overlap a little, so alcohol alone cannot identify every wine's class. Whether 1.5 points matters for taste, price or labelling depends on information that this dataset does not contain.

## 10. Limitations
- This is observational data. It shows a difference between classes, not why the difference exists.
- The wines come from one region, so the results may not apply to other regions or years.
- The sampling method is not documented.
- Only alcohol was studied.

## 11. Conclusion in plain English
We compared the alcohol in two types of wine. On average, the first type (Class 0) had clearly more alcohol than the second (Class 1): about 13.7 against 12.3. A gap this large would be extremely surprising if the two types really had the same average. The gap is also big enough to notice in practice, although a few wines from the two types have similar levels.

## 12. Reproducibility
Run `python analysis.py` to reproduce all numbers and graphs. The random seed is 42.
