"""Summarize reported coefficients; does not recompute original correlations."""
import csv
from pathlib import Path

def main():
    path = Path(__file__).with_name("reported_results.csv")
    with path.open(newline="", encoding="utf-8") as stream:
        for row in csv.DictReader(stream):
            low = float(row["pearson_r_min"])
            high = float(row["pearson_r_max"])
            print(f'n={row["sample_size"]:>2}: {low:.3f}–{high:.3f}; width={high-low:.3f}')

if __name__ == "__main__":
    main()
