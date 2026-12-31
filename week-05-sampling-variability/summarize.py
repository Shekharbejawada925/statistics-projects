"""Reanalyse published summaries of Maharashtra schools using only the standard library."""

import csv
from dataclasses import dataclass
from decimal import Decimal as D
from pathlib import Path
from statistics import median

HERE = Path(__file__).resolve().parent
SIZES = (5, 10, 20)


@dataclass(frozen=True)
class Sample:
    number: int
    pearson: D
    spearman: D


@dataclass(frozen=True)
class Group:
    size: int
    low: D
    high: D
    samples: tuple[Sample, ...]

    @property
    def width(self):
        """Range from Table 5, which retains three decimal places."""
        return self.high - self.low

    @property
    def pearson(self):
        return [sample.pearson for sample in self.samples]

    @property
    def spearman(self):
        return [sample.spearman for sample in self.samples]

    def validate(self):
        if sorted(s.number for s in self.samples) != list(range(1, 11)):
            raise ValueError(f"n={self.size}: expected sample IDs 1 through 10 once each")
        values = self.pearson + self.spearman + [self.low, self.high]
        if any(not x.is_finite() or not -1 <= x <= 1 for x in values):
            raise ValueError("Correlation outside [-1, 1]")
        # Each endpoint may have been rounded independently to 2 and 3 places.
        for a, b in [(min(self.pearson), self.low), (max(self.pearson), self.high)]:
            if abs(a - b) > D("0.0055"):
                raise ValueError(f"n={self.size}: figure and table disagree")

    def omit_one(self):
        """Omit each entire sample in turn. No school-level records are available."""
        for i, sample in enumerate(self.samples):
            others = self.pearson[:i] + self.pearson[i + 1:]
            yield sample.number, max(others) - min(others)


@dataclass(frozen=True)
class Grant:
    group: str
    label: str
    received_pct: int
    spent_pct: int
    mean_received: int
    mean_spent: int


def records(path):
    with path.open(newline="", encoding="utf-8") as stream:
        return list(csv.DictReader(stream))


def load_groups(folder=HERE):
    samples = {n: [] for n in SIZES}
    for row in records(folder / "sample_correlations.csv"):
        n = int(row["sample_size"])
        if n not in samples:
            raise ValueError(f"Unexpected school sample size {n}")
        samples[n].append(Sample(int(row["sample_id"]), D(row["pearson_r"]),
                                 D(row["spearman_rho"])))
    rows = records(folder / "reported_results.csv")
    if sorted(int(row["sample_size"]) for row in rows) != list(SIZES):
        raise ValueError("Expected one row per size in Table 5")
    groups = []
    for row in rows:
        n = int(row["sample_size"])
        group = Group(n, D(row["pearson_r_min"]), D(row["pearson_r_max"]),
                      tuple(sorted(samples[n], key=lambda sample: sample.number)))
        group.validate()
        groups.append(group)
    return sorted(groups, key=lambda group: group.size)


def load_grants(folder=HERE):
    grants = [
        Grant(row["size_group"], row["enrollment_label"], int(row["received_pct"]),
              int(row["spent_pct"]), int(row["mean_received_inr_among_users"]),
              int(row["mean_spent_inr_among_users"]))
        for row in records(folder / "grants.csv")
    ]
    if [g.group for g in grants] != ["Small", "Medium", "Large", "Very large"]:
        raise ValueError("Expected the four size bands from Figure 3 in ascending order")
    for g in grants:
        if not (0 <= g.spent_pct <= g.received_pct <= 100):
            raise ValueError(f"{g.group}: inconsistent participation rates")
        if not 0 <= g.mean_spent <= g.mean_received:
            raise ValueError(f"{g.group}: inconsistent grant amounts")
    return grants


def main():
    groups, grants = load_groups(), load_grants()
    print("Schools   Table 5 range   Width   Median r   Median rho   r below 0.80")
    for g in groups:
        print(f"{g.size:>7}   {g.low:.3f} - {g.high:.3f}   {g.width:.3f}"
              f"   {median(g.pearson):>8.2f}   {median(g.spearman):>10.2f}"
              f"   {sum(r < D('0.80') for r in g.pearson):>12}/10")
    reduction = 100 * (1 - groups[-1].width / groups[0].width)
    print(f"Observed width reduction from 5 to 20 schools: {reduction:.1f}%")
    print("\nSensitivity using two-decimal figure labels")
    for g in groups:
        widths = list(g.omit_one())
        low, high = min(w for _, w in widths), max(w for _, w in widths)
        ids = [str(i) for i, w in widths if w == low]
        print(f"n={g.size:2}: full width {max(g.pearson) - min(g.pearson):.2f}, "
              f"omit-one widths {low:.2f} to {high:.2f}"
              + (" (unchanged)" if low == high else
                 f", minimum when omitting sample {', '.join(ids)}"))
    print("\nSize band     Received   Spent    Mean received    Mean spent (INR, users)")
    for g in grants:
        print(f"{g.group:<12} {g.received_pct:>8}% {g.spent_pct:>6}%"
              f" {g.mean_received:>16,} {g.mean_spent:>13,}")
    print("Small minus very large, grant receipt:",
          grants[0].received_pct - grants[-1].received_pct, "percentage points")


if __name__ == "__main__":
    main()
