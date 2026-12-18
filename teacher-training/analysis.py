"""Analyse school counts from a local CSV or single-CSV ZIP archive."""
import argparse

import numpy as np
import pandas as pd
from scipy.stats import skew

COLUMNS = ["total_tch", "trained_comp"]
SIZES = (5, 10, 20, 30, 100, 1000)


def prepare(frame):
    counts = frame[COLUMNS].apply(pd.to_numeric, errors="coerce").dropna()
    x, y = counts.total_tch, counts.trained_comp
    staffed = counts[(x > 0) & (y >= 0) & (y <= x) & (x % 1 == 0) & (y % 1 == 0)]
    if staffed.empty:
        raise ValueError("No valid staffed schools")
    q1, q3 = staffed.quantile(.25), staffed.quantile(.75)
    fences = q3 + 3 * (q3 - q1)
    return staffed, staffed[staffed.le(fences).all(axis=1)], fences


def correlations(x, y):
    """Calculate one Pearson coefficient per row, preserving undefined values."""
    a = x - x.mean(axis=1, keepdims=True)
    b = y - y.mean(axis=1, keepdims=True)
    denom = np.sqrt((a*a).sum(axis=1) * (b*b).sum(axis=1))
    return np.divide((a*b).sum(axis=1), denom,
                     out=np.full(len(a), np.nan), where=denom > 0)


def simulate(frame, repetitions, seed=20260922):
    rng = np.random.default_rng(seed)
    x, y = frame[COLUMNS].to_numpy(dtype=float).T
    rows = []
    for n in SIZES:
        means = np.empty(repetitions)
        rs = np.empty(repetitions)
        for start in range(0, repetitions, 512):
            batch = slice(start, min(start + 512, repetitions))
            idx = rng.integers(len(x), size=(batch.stop - start, n))
            means[batch] = y[idx].mean(axis=1)
            rs[batch] = correlations(x[idx], y[idx])
        valid = rs[np.isfinite(rs)]
        rows.append(dict(
            n=n, mean_trained_mean=means.mean(), observed_se=means.std(ddof=1),
            theoretical_se=y.std()/np.sqrt(n),
            skewness=skew(means) if np.ptp(means) else np.nan,
            mean_r=valid.mean() if valid.size else np.nan,
            sd_r=valid.std(ddof=1) if valid.size > 1 else np.nan,
            min_r=valid.min() if valid.size else np.nan,
            max_r=valid.max() if valid.size else np.nan,
            undefined_pct=100 * (repetitions-valid.size) / repetitions))
    return pd.DataFrame(rows)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file")
    parser.add_argument("--repetitions", type=int, default=100000)
    args = parser.parse_args()
    if args.repetitions < 2:
        parser.error("Use at least two repetitions")
    staffed, trimmed, fences = prepare(pd.read_csv(args.file, usecols=COLUMNS))
    print("Upper fences", fences.to_dict())
    for name, data in [("Staffed", staffed), ("Trimmed", trimmed)]:
        print(name, len(data), "schools")
        for method in ("pearson", "spearman"):
            print(method, data.corr(method=method).iloc[0, 1])
    print(trimmed.describe())
    print(simulate(trimmed, args.repetitions).to_string(index=False))
