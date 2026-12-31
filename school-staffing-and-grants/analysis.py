"""Run the four school staffing and grant comparisons on UDISE+ CSVs."""

import argparse
from math import sqrt
from pathlib import Path

import pandas as pd
from scipy import stats


def load_state(directory, code, state):
    columns = {
        "prof1": ["rural_urban", "managment"],
        "tch": ["total_tch"],
        "prof2": ["grants_receipt", "grants_expenditure"],
    }
    tables = {}
    for suffix, fields in columns.items():
        table = pd.read_csv(
            directory / f"{code}_{suffix}.csv",
            usecols=["pseudocode", *fields],
            dtype={"pseudocode": "string"},
            on_bad_lines="skip",
            engine="python",
        ).dropna(subset=["pseudocode"])
        for field in fields:
            table[field] = pd.to_numeric(table[field], errors="raise")
        tables[suffix] = table
    return (
        tables["prof1"]
        .merge(tables["tch"], on="pseudocode", validate="one_to_one")
        .merge(tables["prof2"], on="pseudocode", validate="one_to_one")
        .assign(state=state)
    )


def summarize(name, scope, a, b):
    welch = stats.ttest_ind(a, b, equal_var=False)
    rank_test = stats.mannwhitneyu(a, b, alternative="two-sided")
    degrees = len(a) + len(b) - 2
    pooled_sd = sqrt(((len(a) - 1) * a.var() + (len(b) - 1) * b.var()) / degrees)
    return {
        "comparison": name,
        "scope": scope,
        "n_a": len(a),
        "n_b": len(b),
        "mean_a": a.mean(),
        "mean_b": b.mean(),
        "median_a": a.median(),
        "median_b": b.median(),
        "sd_a": a.std(),
        "sd_b": b.std(),
        "welch_t": welch.statistic,
        "welch_df": welch.df,
        "welch_p": welch.pvalue,
        "mann_whitney_p": rank_test.pvalue,
        "cohen_d": (a.mean() - b.mean()) / pooled_sd if pooled_sd else None,
    }


def run(directory):
    schools = pd.concat(
        [load_state(directory, "09", "UP"), load_state(directory, "27", "MH")],
        ignore_index=True,
    )
    amount_fields = ["grants_receipt", "grants_expenditure"]
    grants = schools.loc[schools["managment"].isin([1, 2, 3])].dropna(subset=amount_fields)
    grants = grants.loc[grants["grants_expenditure"] <= grants["grants_receipt"]]
    mh = schools.loc[schools["state"].eq("MH")]

    comparisons = [
        ("MH rural vs urban teachers", mh, "rural_urban", 1, 2, "total_tch"),
        ("UP vs MH teachers", schools, "state", "UP", "MH", "total_tch"),
        ("UP vs MH grant receipts", grants, "state", "UP", "MH", "grants_receipt"),
        ("UP vs MH grant spending", grants, "state", "UP", "MH", "grants_expenditure"),
    ]
    rows = []
    for name, frame, group, a_label, b_label, outcome in comparisons:
        a = frame.loc[frame[group].eq(a_label), outcome].dropna()
        b = frame.loc[frame[group].eq(b_label), outcome].dropna()
        if min(len(a), len(b)) < 10:
            raise ValueError(f"{name} requires at least 10 eligible schools per group.")
        rows.append(summarize(name, "sample", a.sample(10, random_state=42), b.sample(10, random_state=42)))
        rows.append(summarize(name, "full", a, b))
    return pd.DataFrame(rows)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data-dir", type=Path, required=True)
    parser.add_argument("--output", type=Path, default=Path("results.csv"))
    args = parser.parse_args()
    try:
        run(args.data_dir).to_csv(args.output, index=False)
    except (OSError, ValueError) as error:
        parser.exit(1, f"Analysis failed: {error}\n")
    print(f"Results written to {args.output}")


if __name__ == "__main__":
    main()
