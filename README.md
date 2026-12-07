# bland-altman-cli

A small command-line tool for **Bland-Altman agreement analysis**: compare two
measurement methods (for example, two thermometers or two lab assays) from a CSV
file and get the bias, the 95% limits of agreement, and which pairs fall outside them.

The core calculation uses only the Python standard library. Plotting is optional
and uses matplotlib.

## Usage

```bash
python -m blandaltman examples/sample.csv method_a method_b
```

Example output:

```
Pairs:            10
Bias (A - B):     0.1200
SD of difference: 0.4756
Limits of agreement: -0.8122 to 1.0522
Pairs outside limits: 1 (rows 10)
```

Save a plot (needs `pip install matplotlib`):

```bash
python -m blandaltman examples/sample.csv method_a method_b --plot plot.png
```

Express differences as a percentage of each pair's mean (useful when the
disagreement grows with the size of the measurement):

```bash
python -m blandaltman examples/sample.csv method_a method_b --percent
```

## How it works

- Difference = method A − method B, for each pair
- Bias = mean of the differences
- Limits of agreement = bias ± 1.96 × SD of the differences
- With `--percent`, each difference is 100 × (A − B) / mean(A, B)
- Rows with a missing value in either column are skipped

## Tests

```bash
python -m unittest discover tests
```

## Status

Early-stage personal project. Issues and suggestions are welcome.

## License

MIT
