# Week 11 — Female Teacher Share Across Three Maharashtra Districts

**Statistical analysis using one-way ANOVA and UDISE+ 2025–26 school-level data**

**Report author:** Bejawada Shekhar (Student ID: 26M1032)  
**Work described in revised report:** Report preparation, statistical analysis, visualizations and interpretation  
**Assignment:** Weekly Statistics Assignment, Week 11

## Research question

Does the **average share of female teachers per school** differ among Pune, Kolhapur and Nandurbar districts in Maharashtra?

The outcome for each school is `female teachers / total teachers` (a proportion between 0 and 1). The source report uses the Maharashtra UDISE+ 2025–26 school-profile and teacher tables, matched on school pseudocode.

## Data and cleaning

- Source files referenced in the report: `27_prof1.csv` and `27_tch.csv`.
- Merged records across 36 districts: **108,139 schools**.
- Nine invalid records were excluded where the total teacher count was zero or the female teacher count exceeded the total.
- Working analysis: **13,173 schools** in three districts.
- Tools referenced in the report: **Python, pandas, SciPy, Matplotlib and Jupyter Notebook / Colab**.

| District | Schools | Mean female teacher share | SD | Median |
|---|---:|---:|---:|---:|
| Pune | 7,399 | 0.588 | 0.346 | 0.600 |
| Kolhapur | 3,675 | 0.418 | 0.334 | 0.400 |
| Nandurbar | 2,099 | 0.271 | 0.289 | 0.222 |

## Statistical approach

1. Descriptive analysis and visualization of school-level female teacher share.
2. **Manual one-way ANOVA** on a random sample of 10 schools per district (30 total), verified with `scipy.stats.f_oneway`.
3. **One-way ANOVA on all 13,173 schools**.
4. Variance diagnostics, including **Levene's test**.
5. **Welch's ANOVA** as a robustness check for unequal variances.
6. **Tukey HSD** pairwise comparisons.
7. Null-hypothesis simulations illustrating Type I errors.

**Null hypothesis:** The three district mean female teacher shares are equal.  
**Alternative hypothesis:** At least one district mean differs.

## Main results

| Analysis | Reported result |
|---|---|
| 30-school ANOVA | F(2, 27) = 7.253, p = 0.003; eta-squared = 0.35 |
| Full-data ANOVA | F(2, 13,170) = 853.78, p < 0.001 |
| Full-data effect size | eta-squared = 0.115 |
| Welch's ANOVA | F(2, 5,644.6) = 971.63, p < 0.001 |
| Levene's test | W = 69.82, p = 6.87 × 10^-31 |
| Type I error simulation | 4.3% false positives in 2,000 trials |

### Pairwise comparisons (Tukey HSD)

| Comparison | Mean difference | 95% confidence interval | p-value |
|---|---:|---|---|
| Pune − Kolhapur | 0.1700 | [0.1542, 0.1858] | < 0.001 |
| Pune − Nandurbar | 0.3169 | [0.2976, 0.3363] | < 0.001 |
| Kolhapur − Nandurbar | 0.1470 | [0.1255, 0.1684] | < 0.001 |

The report concludes that **all three district pairs differ significantly**. In the full data, district explains approximately **11.5% of the observed variation** in female teacher share; much of the variation remains between schools within each district.

## Interpretation and limitations

Pune has the highest school-level average female teacher share, followed by Kolhapur and Nandurbar. The comparison is **observational**, not causal. Rural–urban composition, school level, enrollment and other characteristics may contribute to the differences, and were not controlled for in the reported ANOVA.

The 30-school sample produces a larger effect-size estimate than the full data, reinforcing the importance of sampling variability and effect size rather than significance alone.

## Repository materials

This repository contains a documented summary of the Week 11 statistics report. **The revised 15-page PDF is not yet uploaded to GitHub**; it is available from the associated ChatGPT conversation. Raw UDISE+ CSV data and the original Jupyter notebook were not provided for publication, so the reported statistics have not been rerun independently.

## Attribution and AI disclosure

The revised report names **Bejawada Shekhar** as report author and describes report preparation, statistical analysis, visualizations and interpretation. The submitted report states that its analysis notebook was drafted with Claude AI assistance and later reviewed and revised; report insights were also refined using AI. This page retains that disclosure rather than implying the computations were independently reproduced here.

## Source

*Weekly Statistics Assignment — Does the Average Share of Female Teachers Differ Across Pune, Kolhapur and Nandurbar?*, UDISE+ 2025–26, Maharashtra (15-page user-supplied report).
