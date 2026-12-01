# Statistics Projects

A portfolio of applied statistical analysis projects using Python, focusing on reproducible methods, clear interpretation and responsible reporting.

## Featured project

### Week 11 · Female Teacher Share Across Maharashtra Districts

**Question:** Does the average proportion of female teachers per school differ between Pune, Kolhapur and Nandurbar?

**Author listed on revised report:** Bejawada Shekhar · Student ID 26M1032  
**Data:** UDISE+ 2025–26, Maharashtra · **13,173 schools across 3 districts**  
**Methods:** One-way ANOVA · Welch's ANOVA · Levene's test · Tukey HSD · Monte Carlo simulation

| District | Schools | Mean female teacher share |
|:--|--:|--:|
| Pune | 7,399 | 58.8% |
| Kolhapur | 3,675 | 41.8% |
| Nandurbar | 2,099 | 27.1% |

**Key finding:** Full-data ANOVA **F(2, 13,170) = 853.78, p < 0.001**; effect size **η² = 0.115**, equivalent to 11.5% of observed school-level variance associated with district differences. Every pairwise Tukey comparison is significant.

**Interpretation:** Districts differ in their recorded school-level female teacher shares. This is an observational comparison, not evidence that district itself causes the differences.

### Documentation

- [Full project overview and methodology](week-11-female-teacher-anova/README.md)
- [Results in CSV format](week-11-female-teacher-anova/results/district_summary.csv)
- [Reported statistical test results](week-11-female-teacher-anova/results/statistical_tests.csv)

> **Source and reproducibility:** The summaries here are transcribed from the provided 15-page assignment report. The underlying CSV datasets and original notebook were not supplied, so this repository does not claim to independently reproduce the reported calculations. The PDF report has not been transferred into GitHub yet.

## Tools and concepts

Python 3, pandas, SciPy, Matplotlib, Jupyter Notebook / Colab, hypothesis testing, statistical assumptions, effect sizes, pairwise comparisons and simulated Type I error rates.

## AI assistance disclosure

The original report states that its notebook was drafted with Claude assistance and revised, and its written insights were refined using AI. This repository summary was prepared with ChatGPT assistance from the supplied report.

## Attribution

**Bejawada Shekhar** · Week 11 Statistics Assignment

**Note:** Names and contribution wording in this portfolio reflect the subsequently revised report. The original uploaded document listed multiple team contributors; authorship of the original analysis has not been independently verified.
