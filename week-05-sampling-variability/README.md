# What can five schools tell us?

**Bejawada Shekhar** · Applied statistics · UDISE Maharashtra

[Read the three-page case study](report.pdf) · [Python analysis](summarize.py) · [Sample data](sample_correlations.csv) · [Tests](test_summarize.py)

In one sample of five schools, the correlation between enrollment and teacher count was **0.999**. In another, it was **0.332**. A district planner looking at either result alone would miss how much the choice of schools matters.

I compared 30 reported samples, checked how sensitive each range was to a single draw, and examined whether larger schools were more likely to receive grants.

![Pearson correlations in 30 samples. The five-school samples have the highest median and widest range.](correlation-ranges.svg)

## How much did the estimate change?

| Schools per sample | Samples | Pearson r, min to max | Range width | Median r | Median Spearman ρ |
|---:|---:|---:|---:|---:|---:|
| 5 | 10 | 0.332 to 0.999 | 0.667 | 0.98 | 0.88 |
| 10 | 10 | 0.780 to 0.995 | 0.215 | 0.95 | 0.88 |
| 20 | 10 | 0.703 to 0.982 | 0.279 | 0.93 | 0.88 |

The observed range was **58.2% narrower** for samples of 20 schools than for samples of five. The ten-school samples had the narrowest range. Ten draws at each size give too little evidence to pick an optimal sample size.

**Sensitivity check.** I removed one entire sample at a time and recomputed the range using the rounded chart labels. Leaving out the fourth five-school draw reduced the width from 0.67 to 0.23. That single draw explains much of the spread. The table above retains every draw.

**Implication for staffing.** All 30 estimates were positive. Enrollment is a useful starting point for comparing schools. A staffing decision also needs information about grade levels, location and policy. The correlation alone cannot determine how many teachers a school needs.

## Are larger schools more likely to receive grants?

![Grant receipt falls from 67% to 10% across school size groups, while mean amounts among grant users increase.](grant-receipt.svg)

Schools with fewer than 100 students had a grant receipt rate of **67%**, compared with **10%** in the 500+ group. Among schools using grants, mean receipts rose from **₹18,490** to **₹13,56,835** across those same groups. These figures answer different questions. An equity comparison would also need eligibility rules and spending per student.

## Run the analysis

Use Python 3.10 or newer. The scripts use only the standard library.

```bash
git clone https://github.com/Shekharbejawada925/statistics-projects.git
cd statistics-projects/week-05-sampling-variability
python3 summarize.py
python3 figures.py
python3 -m unittest -v
```

The first command after setup prints the summaries and sensitivity checks. The [figure script](figures.py) rebuilds both SVGs. The [eight tests](test_summarize.py) check the reported values, input validation and chart output.

## Data and methods

The original Week 5 team report (3 September 2026) describes matching enrollment and teacher records by school ID and excluding missing or nonpositive counts. This analysis starts with its published summaries. All three CSVs contain aggregate values.

| Input | Original source | What the code uses |
|---|---|---|
| [Sample correlations](sample_correlations.csv) | Figure 1, pp. 7–8 | Ten pairs of Pearson and Spearman coefficients per sample size, rounded to two decimals |
| [Range endpoints](reported_results.csv) | Table 5, p. 12 | Three-decimal Pearson endpoints for maximum minus minimum |
| [Grant summaries](grants.csv) | Figure 3, p. 11 | Percentages for all schools in each band and mean amounts in rupees among grant users |

Pearson’s r describes the linear relationship. Spearman’s ρ compares ranks. The source method section names Spearman, the table reports Pearson, and the plots supply both. The range widths use the more precise table values. The medians and sensitivity check use the plot labels.

The code reproduces the summaries, comparisons and charts from those inputs. The underlying school records and original notebook are outside this repository. The observed ranges are descriptive, and the study cannot establish causation. Grant bands follow the figure labels because the exact treatment of boundary values is unclear.

## Portfolio contribution

**Bejawada Shekhar** · I was responsible for results, analysis, discussion and conclusions in the original team assignment. This portfolio version adds the comparison of all 30 estimates, the sensitivity check, reproducible graphics and automated tests. I used ChatGPT to help prepare the code, figures and writing.

[Back to the statistics portfolio](../README.md) · [GitHub profile](https://github.com/Shekharbejawada925)
