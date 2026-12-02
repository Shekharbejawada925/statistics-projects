# School Staffing and Grants in Uttar Pradesh and Maharashtra

**Portfolio contact:** Bejawada Shekhar · **Coursework:** Week 10 Statistics

This case study compares school-level staffing and government-school grants in UDISE+ records for Uttar Pradesh and Maharashtra. It also examines how statistical conclusions change when the analysis uses 10 schools per group instead of the full set of eligible records.

[Download the project brief (PDF)](School_Staffing_and_Grants.pdf)

## Reported findings

| Comparison (A vs B) | Mean A / B | Median A / B | Welch p, sample | Welch p, full data | Cohen’s d |
|:--|--:|--:|--:|--:|--:|
| Maharashtra rural vs urban teachers per school | 4.94 / 12.64 | 3 / 8 | 0.0401 | < 1e-300 | −0.766 |
| Uttar Pradesh vs Maharashtra teachers per school | 6.19 / 6.94 | 5 / 4 | 0.7536 | 1.05e-98 | −0.088 |
| Uttar Pradesh vs Maharashtra government-school grants received (₹ thousands) | 74.5 / 21.7 | 41.1 / 10.0 | 0.0036 | 5.74e-10 | 0.020 |
| Uttar Pradesh vs Maharashtra government-school grants spent (₹ thousands) | 47.6 / 20.3 | 38.4 / 10.0 | 0.0032 | 1.96e-107 | 0.077 |

- Maharashtra’s urban schools averaged **7.70 more teachers per school** than its rural schools. The between-state gap was much smaller, with a standardized difference of −0.088.
- Median grant receipts and spending were higher in Uttar Pradesh. The historically reported grant amounts were right-skewed, so medians and effect sizes add context to the means.
- The full-data Welch tests were significant at the unadjusted 5% threshold for all four comparisons. The 10-school sample missed the small between-state staffing difference.

## Data and methods

The source report lists 265,278 Uttar Pradesh and 108,139 Maharashtra school records for staffing. Grant comparisons cover 136,324 Uttar Pradesh and 64,346 Maharashtra government schools. The workflow joins school profile, teacher and grant tables on `pseudocode`. It retains management codes 1–3 for grant analysis and excludes rows with missing grant values or expenditure above receipt.

For each comparison, the analysis reports descriptive statistics, two-sided Welch tests, two-sided Mann–Whitney U tests and pooled-standard-deviation Cohen’s d. The sample uses 10 schools per group and seed 42. Mann–Whitney is a rank-based comparison. The p-values summarized here are per comparison and unadjusted.

Teacher headcounts describe staffing levels. Assessing staffing adequacy would require enrolment and school-level information. The comparisons are observational and describe the included records.

## Run the analysis

With Python 3.10+ and the six source CSVs in one directory:

```bash
python -m pip install -r requirements.txt
python analysis.py --data-dir /path/to/udise-csvs --output results.csv
```

Use the files `09_prof1.csv`, `09_tch.csv`, `09_prof2.csv`, `27_prof1.csv`, `27_tch.csv` and `27_prof2.csv`. The script reproduces the four core comparisons and writes separate sample and full-data rows. It was reconstructed from the report’s appendix and tested on synthetic inputs. The six raw CSVs and original notebook were unavailable for this upload, so the reported figures above have yet to be independently reproduced.

## Project record

This portfolio case study is adapted from a collaborative Week 10 coursework report. Bejawada Shekhar reviewed the report. The portfolio summary and standalone script were prepared with ChatGPT assistance.
