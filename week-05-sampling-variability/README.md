# Sampling Variability in School Resource Analysis

**Portfolio case study | Bejawada Shekhar | Week 05**

![Python](https://img.shields.io/badge/Python-Statistics-blue) ![Data](https://img.shields.io/badge/Data-UDISE%2B-teal) ![Status](https://img.shields.io/badge/Results-Report%20derived-lightgrey)

## Executive summary

How sensitive are school-resource statistics to sample size? This case study examines enrollment, teacher headcount and grant expenditure in Maharashtra using samples of 5, 10 and 20 schools. It highlights the risk of making resource-allocation decisions from small samples.

## Reported results

| Sample size | Minimum Pearson r | Maximum Pearson r | Range width |
|---:|---:|---:|---:|
| 5 | 0.332 | 0.999 | 0.667 |
| 10 | 0.780 | 0.995 | 0.215 |
| 20 | 0.703 | 0.982 | 0.279 |

All reported enrollment–teacher correlations are positive. Samples of 10 and 20 had narrower observed ranges than samples of 5, but the improvement was not monotonic.

![Reported correlation ranges](correlation-ranges.svg)

## Grant analysis

The source report describes lower grant participation among larger schools but higher average amounts among recipients. It reports a Pearson correlation of approximately 0.8–0.9 for samples of 20; the exact grant variable and calculation are not sufficiently documented to independently interpret that coefficient. Grant participation and conditional grant amounts should be analyzed separately.

## Analytical approach

- School-level UDISE Maharashtra records; enrollment and teacher data joined using a school pseudocode.
- Source report describes filtering missing records and non-positive enrollment and teacher counts.
- Compare correlations across repeated random samples of 5, 10 and 20.
- Interpret grant participation separately from grant amounts and communicate uncertainty.

## Decision relevance

Staffing planners can use enrollment as an initial demand indicator, but should also consider school type, geography and administrative policy. Grant decisions should distinguish access to funding from the amount allocated. Correlation is not evidence of causation.

## Reproduce the portfolio figure

Run `python summarize.py` using Python 3 from this directory. It reads the transcribed results CSV and prints correlation range widths. No external libraries are required.

## Evidence and limitations

Source: Week 5 academic team report, submitted September 3, 2026, sections 5–6 (pp. 6–16). The methods section names Spearman rho, while the results table labels coefficients Pearson r; this case study preserves the results-table label rather than claiming the discrepancy is resolved. The source marks the grant hypothesis unsupported, although its reported positive coefficient makes that conclusion ambiguous. No raw dataset or original executable notebook was supplied, so original estimates and statistical significance have not been independently verified.

## Portfolio attribution

**Bejawada Shekhar** — documented responsibility for results, analysis, discussion and conclusions in the original collaborative assignment. Data preparation and original plots were collaborative work, not claimed as individual work. This portfolio summary and chart were prepared with AI assistance from the supplied report. No student IDs or contribution table are reproduced.
