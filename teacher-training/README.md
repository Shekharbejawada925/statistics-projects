# Teacher staffing and computer training in Maharashtra

**Bejawada Shekhar** · 26M1032 · M.Tech in Educational Technology, IIT Bombay  
ET-612 · UDISE Maharashtra 2025–26 · Python, pandas, NumPy, SciPy, Matplotlib

[Original 24-page report](report.pdf) · [Analysis code](analysis.py) · [Results](results/) · [Tests](test_analysis.py)

**Do schools with more teachers also have more teachers trained in computer use?** Yes, on average. The strength of that relationship depends on which schools are included. Removing 5,333 schools above either count threshold reduced Pearson’s correlation by **0.1328**.

![Pearson correlation fell from 0.9112 to 0.7784 after trimming. The standard deviation of sample correlations fell from 0.3825 to 0.0245 as sample size increased from 5 to 1,000.](findings.png)

## What the counts tell us

| School population | Schools | Pearson r | Spearman ρ |
|---|---:|---:|---:|
| All staffed schools | 108,130 | 0.9112 | — |
| After trimming | 102,797 | 0.7784 | 0.7529 |

A school with 8 trained teachers out of 20 has more trained staff than a school with 4 out of 5. Yet its training coverage is **40% versus 80%**. Because trained teachers are part of the total, a positive count correlation alone cannot tell us whether larger schools have better coverage or whether staffing causes training.

For a training programme, I would compare the **share trained** across school sizes to identify gaps in coverage and the **number still untrained** to estimate how many training places each school needs.

## Analytical decisions

- **Validate school records.** Each row represents one school. Of 108,139 valid records, 108,130 had staff. I retained schools reporting zero trained teachers and required the trained count to fall between zero and total staff.
- **Check sensitivity to large schools.** I calculated each upper fence once as Q3 + 3 × IQR on staffed schools. I retained schools with at most 26 teachers and at most 18 computer-trained teachers. Large schools can be valid, so both populations are shown.
- **Preserve school-level pairs.** I sampled schools with replacement 100,000 times at each of six sample sizes, from 5 to 1,000. When either count was constant within a sample, I recorded its correlation as undefined. This happened in 0.386% of samples of five schools.

## How much does sample size matter?

At five schools, sample correlations spanned **−1 to +1**. At 1,000 schools, the average correlation was **0.7782**, close to the trimmed population value of **0.7784**. The standard error of the mean trained count also fell from 1.4906 to 0.1055, close to the theoretical 0.1053 at 1,000 schools.

Increasing the number of schools improves the precision of a single estimate. Increasing the number of simulation runs helps measure that precision more reliably.

## Run locally

From the `teacher-training` directory, use Python 3.11 or later.

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m unittest -v
python plot.py
```

The tests use synthetic records. [plot.py](plot.py) rebuilds the figure from the [population](results/populations.csv) and [sampling](results/sampling.csv) tables transcribed from the report. A blank Spearman value means the report did not provide that statistic.

With a local CSV or single-CSV ZIP containing integer columns `total_tch` and `trained_comp`, run the following commands for a quick check and the full simulation.

```bash
python analysis.py schools.csv --repetitions 1000
python analysis.py schools.csv
```

**Reproducibility.** The school-level dataset is excluded. The published estimates come from the original report and have not been independently recalculated. Appendix A contains the original code. The GitHub version uses batches of 512 and a shared stream of paired draws for means and correlations, so simulation results may differ slightly even with seed 20260922.

**Project credits.** Bejawada Shekhar prepared the original ET-612 report. The portfolio summary, chart, adapted Python workflow and tests were prepared with ChatGPT assistance.
