"""Command-line interface: python -m blandaltman data.csv COL_A COL_B"""

import argparse
import csv
import sys

from .core import bland_altman, means_and_diffs


def read_columns(path, col_a, col_b):
    a, b = [], []
    with open(path, newline="") as f:
        reader = csv.DictReader(f)
        for missing in (col_a, col_b):
            if missing not in (reader.fieldnames or []):
                raise SystemExit(f"Column '{missing}' not found in {path}.")
        for row in reader:
            if row[col_a].strip() == "" or row[col_b].strip() == "":
                continue  # skip incomplete pairs
            a.append(float(row[col_a]))
            b.append(float(row[col_b]))
    return a, b


def plot(a, b, result, col_a, col_b, out, percent=False):
    try:
        import matplotlib.pyplot as plt
    except ImportError:
        raise SystemExit("Plotting needs matplotlib: pip install matplotlib")
    means, diffs = means_and_diffs(a, b, percent)
    fig, ax = plt.subplots()
    ax.scatter(means, diffs)
    for y, label in ((result.bias, "Mean"),
                     (result.upper_loa, "+1.96 SD"),
                     (result.lower_loa, "-1.96 SD")):
        ax.axhline(y, linestyle="--")
        ax.annotate(f"{label}: {y:.2f}", xy=(1, y), xycoords=("axes fraction", "data"),
                    ha="right", va="bottom")
    ax.set_xlabel(f"Mean of {col_a} and {col_b}")
    ax.set_ylabel(f"({col_a} - {col_b}) as % of mean" if percent else f"{col_a} - {col_b}")
    ax.set_title("Bland-Altman plot")
    fig.savefig(out, dpi=150, bbox_inches="tight")
    print(f"Plot saved to {out}")


def main(argv=None):
    p = argparse.ArgumentParser(description="Bland-Altman agreement analysis for two methods.")
    p.add_argument("csv", help="CSV file with one row per paired measurement")
    p.add_argument("col_a", help="Column for method A")
    p.add_argument("col_b", help="Column for method B")
    p.add_argument("--plot", metavar="FILE", help="Save a plot (requires matplotlib)")
    p.add_argument("--percent", action="store_true",
                   help="Express differences as a percentage of each pair's mean")
    args = p.parse_args(argv)

    a, b = read_columns(args.csv, args.col_a, args.col_b)
    try:
        r = bland_altman(a, b, percent=args.percent)
    except ValueError as e:
        raise SystemExit(str(e))
    unit = " %" if args.percent else ""
    print(f"Pairs:            {r.n}")
    print(f"Bias (A - B):     {r.bias:.4f}{unit}")
    print(f"SD of difference: {r.sd:.4f}{unit}")
    print(f"Limits of agreement: {r.lower_loa:.4f}{unit} to {r.upper_loa:.4f}{unit}")
    print(f"Pairs outside limits: {len(r.outside)}"
          + (f" (rows {', '.join(str(i + 1) for i in r.outside)})" if r.outside else ""))
    if args.plot:
        plot(a, b, r, args.col_a, args.col_b, args.plot, args.percent)
    return 0


if __name__ == "__main__":
    sys.exit(main())
