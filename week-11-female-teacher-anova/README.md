# Week 11: One-Way ANOVA of Female Teacher Share

**Does the average share of female teachers differ across Pune, Kolhapur and Nandurbar?**

| Field | Details |
|---|---|
| Report author (revised PDF) | Bejawada Shekhar |
| Student ID | 26M1032 |
| Report scope | Statistical analysis, report preparation, visualizations and interpretation |
| Source | Maharashtra UDISE+ 2025–26 school profile and teacher data |
| Software | Python 3, pandas, SciPy, Matplotlib, Jupyter |
| Statistical design | One-way ANOVA of school-level female teacher proportions |

## Research objective

The analysis asks whether mean school-level female teacher share differs across three Maharashtra districts. Female teacher share is calculated as the number of female teachers divided by total teachers in each school.

- **H₀:** μ(Pune) = μ(Kolhapur) = μ(Nandurbar)
- **H₁:** At least one district mean differs
- **Significance threshold:** α = 0.05

## Data preparation

The report describes joining the Maharashtra UDISE+ school profile (`27_prof1.csv`) and teacher (`27_tch.csv`) data by school pseudocode.

- 108,139 merged school records statewide
- 9 records excluded for zero total teachers or female teacher count exceeding total
- 13,173 schools included across Pune, Kolhapur and Nandurbar
- School-level outcome bounded between 0 and 1

## Descriptive statistics

| District | Schools | Mean | SD | Median |
|---|---:|---:|---:|---:|
| Pune | 7,399 | 0.588 | 0.346 | 0.600 |
| Kolhapur | 3,675 | 0.418 | 0.334 | 0.400 |
| Nandurbar | 2,099 | 0.271 | 0.289 | 0.222 |

Pune has the largest mean female teacher share; Nandurbar has the smallest.

## Analytical procedure

1. Compare distribution shape and variance patterns of female teacher proportion versus raw teacher counts.
2. Illustrate manual ANOVA on 10 randomly sampled schools per district (N = 30).
3. Verify the manual statistic using SciPy.
4. Analyze all 13,173 schools using classical one-way ANOVA.
5. Test variance homogeneity with Levene's test.
6. Run Welch's ANOVA as a variance-robust alternative.
7. Run Tukey HSD for pairwise differences.
8. Simulate null-hypothesis data and measure false positives.

## Reported findings

| Method | Statistic | Significance / effect |
|---|---|---|
| Sample ANOVA (N = 30) | F(2,27) = 7.253 | p = 0.003; η² = 0.350 |
| Full ANOVA (N = 13,173) | F(2,13170) = 853.78 | p < 0.001; η² = 0.115 |
| Welch's ANOVA | F(2,5644.6) = 971.63 | p < 0.001 |
| Levene's test | W = 69.82 | p = 6.87 × 10⁻³¹ |
| Null simulation | 2,000 repetitions | False-positive rate = 4.3% |

The larger full-data test statistic should not be confused with a larger effect size. The estimated **η² of 0.115** means that approximately **11.5% of school-level outcome variance** is associated with differences among the three district means.

### Tukey HSD

| Difference | Estimated mean difference | 95% confidence interval | p |
|---|---:|---|---|
| Pune – Kolhapur | 0.1700 | 0.1542–0.1858 | < 0.001 |
| Pune – Nandurbar | 0.3169 | 0.2976–0.3363 | < 0.001 |
| Kolhapur – Nandurbar | 0.1470 | 0.1255–0.1684 | < 0.001 |

All three pairwise confidence intervals exclude zero.

## Assumptions and cautions

- A full-data SD ratio of 1.20 suggests moderate comparability of spread, but Levene's test rejects exact variance equality.
- Welch's ANOVA supports the same direction of conclusion without assuming equal variances.
- The report's 30-school example had η² = 0.35, notably larger than η² = 0.115 in the complete dataset; its effect-size estimate is sensitive to sampling.
- Differences may reflect rural/urban composition or other school characteristics. No causal claim follows from these statistics.

## Files in this project

- [District summary data](results/district_summary.csv)
- [Statistical test summary](results/statistical_tests.csv)
- [Pairwise Tukey HSD results](results/tukey_hsd.csv)
- [Full revised 15-page PDF report](../Week_11_ANOVA_Bejawada_Shekhar_Final.pdf) — uploaded and available in this repository.
- Source CSV files and Jupyter notebook: not provided.

## Provenance and disclosure

These results come from the supplied 15-page assignment PDF and have **not been recalculated against source records** in this repository. The originally submitted PDF included multiple team members; the subsequently revised PDF lists Bejawada Shekhar. This repository does not independently validate exclusive authorship.

The source report describes Claude assistance in drafting the analysis notebook and AI assistance in refining the narrative. This GitHub documentation has been prepared with ChatGPT assistance.

## Conclusion

The mean share of female teachers per school differs significantly across Pune, Kolhapur and Nandurbar in the supplied data. Differences are measurable and sizeable in aggregate but do not establish causes.
