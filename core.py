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


def differences(a, b, percent=False):
    """Return per-pair differences (a - b).

    With percent=True, each difference is expressed as a percentage of
    the pair's mean: 100 * (a - b) / ((a + b) / 2). This is useful when
    the size of the disagreement grows with the size of the measurement.
    """
    if not percent:
        return [x - y for x, y in zip(a, b)]
    out = []
    for x, y in zip(a, b):
        m = (x + y) / 2
        if m == 0:
            raise ValueError("Percentage mode cannot use a pair whose mean is 0.")
        out.append(100 * (x - y) / m)
    return out


def bland_altman(a, b, z=1.96, percent=False):
    """Compare two paired measurement lists.

    Difference is defined as a - b (or as a percentage of the pair's
    mean when percent=True). Returns the mean difference (bias), the
    standard deviation of the differences, and the limits of agreement
    (bias +/- z * SD).
    """
    if len(a) != len(b):
        raise ValueError("Both measurement lists must have the same length.")
    if len(a) < 2:
        raise ValueError("At least two paired measurements are needed.")

    diffs = differences(a, b, percent)
    bias = mean(diffs)
    sd = stdev(diffs)
    lower = bias - z * sd
    upper = bias + z * sd
    outside = [i for i, d in enumerate(diffs) if d < lower or d > upper]
    return BlandAltmanResult(len(a), bias, sd, lower, upper, outside)


def means_and_diffs(a, b, percent=False):
    """Return the per-pair means and differences used for plotting."""
    return [(x + y) / 2 for x, y in zip(a, b)], differences(a, b, percent)
