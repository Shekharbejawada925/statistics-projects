# Applied statistics in education

**Bejawada Shekhar** · M.Tech in Educational Technology, IIT Bombay

I use Python to study how sampling, data cleaning and school context affect conclusions about education. Each case study links its findings to the evidence behind them.

## Featured study · What can five schools tell us?

[**Explore the case study**](week-05-sampling-variability/) · [Three-page PDF](week-05-sampling-variability/report.pdf) · [Python analysis](week-05-sampling-variability/summarize.py) · [Tests](week-05-sampling-variability/test_summarize.py)

In Maharashtra, the observed correlation between enrollment and staffing ranged from **0.332 to 0.999** across ten samples of just five schools. I compared 30 sample estimates and checked how much the range changed when I removed one sample at a time. The study also examines why grant access and average grant amounts tell different stories.

[![Enrollment and teacher count across 30 samples of Maharashtra schools](week-05-sampling-variability/correlation-ranges.svg)](week-05-sampling-variability/)

## Teacher staffing and computer training

[**Explore the case study**](teacher-training/) · [Original report](teacher-training/report.pdf) · [Python analysis](teacher-training/analysis.py) · [Tests](teacher-training/test_analysis.py)

How much does the relationship between staffing and computer training depend on which schools are included? Across **108,130 staffed schools** in Maharashtra, Pearson’s r was **0.9112**. Applying upper limits to both counts reduced it to **0.7784** across **102,797 schools**. The study also examines how reliably smaller samples capture that relationship.

[![Correlation before and after trimming and the spread of sample correlations by sample size](teacher-training/findings.png)](teacher-training/)

## Week 11 · Female Teacher Share Across Maharashtra Districts

**Question:** Does the average proportion of female teachers per school differ between Pune, Kolhapur and Nandurbar?

**Author listed on revised report:** Bejawada Shekhar  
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

- **[Read the full 15-page PDF](Week_11_ANOVA_Bejawada_Shekhar_Final.pdf)**
- [Full project overview and methodology](week-11-female-teacher-anova/README.md)
- [Results in CSV format](week-11-female-teacher-anova/results/district_summary.csv)
- [Reported statistical test results](week-11-female-teacher-anova/results/statistical_tests.csv)

> **Source and reproducibility:** The full PDF report is available above. Summaries are transcribed from the supplied report; the underlying CSV datasets and original notebook were not supplied, so calculations have not been independently reproduced.

## Week 10 · School Staffing and Grants

A UDISE+ case study comparing teacher headcounts and government-school grant amounts in Uttar Pradesh and Maharashtra. [View the project, reported results and Python workflow](week-10-school-staffing-and-grants/README.md).

## Tools and concepts

Python 3, pandas, SciPy, Matplotlib, Jupyter Notebook / Colab, hypothesis testing, statistical assumptions, effect sizes, pairwise comparisons and simulated Type I error rates.

## Week 11 AI assistance disclosure

The original report states that its notebook was drafted with Claude assistance and revised, and its written insights were refined using AI. This repository summary was prepared with ChatGPT assistance from the supplied report.

## Week 11 attribution

**Bejawada Shekhar** · Week 11 Statistics Assignment

**Note:** Names and contribution wording in this portfolio reflect the subsequently revised report. The original uploaded document listed multiple team contributors; authorship of the original analysis has not been independently verified.
