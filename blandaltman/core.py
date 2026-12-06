"""Core Bland-Altman calculations (standard library only)."""

from dataclasses import dataclass
from statistics import mean, stdev


@dataclass
class BlandAltmanResult:
    n: int
    bias: float
    sd: float
    lower_loa: float
    upper_loa: float
    outside: list  # indices of pairs outside the limits of agreement


def bland_altman(a, b, z=1.96):
    """Compare two paired measurement lists.

    Difference is defined as a - b. Returns the mean difference (bias),
    the standard deviation of the differences, and the limits of
    agreement (bias +/- z * SD).
    """
    if len(a) != len(b):
        raise ValueError("Both measurement lists must have the same length.")
    if len(a) < 2:
        raise ValueError("At least two paired measurements are needed.")

    diffs = [x - y for x, y in zip(a, b)]
    bias = mean(diffs)
    sd = stdev(diffs)
    lower = bias - z * sd
    upper = bias + z * sd
    outside = [i for i, d in enumerate(diffs) if d < lower or d > upper]
    return BlandAltmanResult(len(a), bias, sd, lower, upper, outside)


def means_and_diffs(a, b):
    """Return the per-pair means and differences (a - b) used for plotting."""
    return [(x + y) / 2 for x, y in zip(a, b)], [x - y for x, y in zip(a, b)]
