"""Independent check of the statistics v1.5 took from the 2026 IAAO standard.

Uses none of the tool's code. Prints the median and its 90 percent interval
(Appendix D), the COD, and the VEI with its 90 percent interval (Appendix E)
for a CSV of sales. No time adjustment and no outlier trimming, so compare it
with a run of the tool that has both turned off.
"""
import argparse
import math

import numpy as np
import pandas as pd

# Table D.4.1: lower limit = w * R(k) + (1 - w) * R(k + 1), mirrored at the top.
SMALL = {5: (.88, 1), 6: (.6333, 1), 7: (.2286, 1), 8: (.8643, 2), 9: (.5667, 2), 10: (.1067, 2), 11: (.7855, 3),
         12: (.4282, 3), 13: (.9558, 4), 14: (.6511, 4), 15: (.2217, 4), 16: (.8261, 5), 17: (.4603, 5), 18: (.9735, 6),
         19: (.6480, 6), 20: (.2072, 6), 21: (.8048, 7), 22: (.4156, 7), 23: (.9413, 8), 24: (.5884, 8), 25: (.1203, 8),
         26: (.7371, 9), 27: (.3161, 9), 28: (.8687, 10), 29: (.4831, 10), 30: (.9876, 11)}


def median_interval(ratios):
    s = np.sort(np.asarray(ratios, float))
    n = len(s)
    if n < 5:
        return None
    if n <= 30:
        w, k = SMALL[n]
        return w * s[k - 1] + (1 - w) * s[k], w * s[n - k] + (1 - w) * s[n - k - 1]
    j = 1.645 * math.sqrt(n) / 2
    k = (n + 1) // 2 - math.ceil(j) if n % 2 else n // 2 + 1 - math.ceil(j + 0.5)
    return s[k - 1], s[n - k]


def vei(price, value):
    ratio = value / price
    med = ratio.median()
    n = len(ratio)
    groups = 10 if n >= 501 else 4 if n >= 51 else 2 if n >= 20 else 0
    if not groups:
        return None
    order = (0.5 * price + 0.5 * value / med).sort_values(kind="stable").index
    # R7: numpy's "linear" quantile of the ranks 1..n, rounded down.
    ranks = np.arange(1, n + 1)
    cuts = np.floor(np.quantile(ranks, [i / groups for i in range(1, groups)], method="linear") + 1e-9)
    which = np.searchsorted(cuts, ranks)
    first, last = ratio[order[which == 0]], ratio[order[which == groups - 1]]

    def se(x):
        return x.median() * math.sqrt(math.pi / 2) * np.log(x).std(ddof=1) / math.sqrt(len(x))

    diff = last.median() - first.median()
    margin = 1.645 * math.hypot(se(first), se(last))
    return tuple(100 * v / med for v in (diff, diff - margin, diff + margin))


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("csv")
    ap.add_argument("--price", default="Sale Price")
    ap.add_argument("--value", default="Total AV")
    a = ap.parse_args()
    d = pd.read_csv(a.csv)
    r = d[a.value] / d[a.price]
    print(f"sales {len(r)}  median {r.median():.6f}  COD {100 * (r - r.median()).abs().mean() / r.median():.4f}")
    ci = median_interval(r)
    print("median 90% interval", "none" if ci is None else f"{ci[0]:.6f} to {ci[1]:.6f}")
    v = vei(d[a.price], d[a.value])
    print("VEI", "none" if v is None else f"{v[0]:.4f}, 90% interval {v[1]:.4f} to {v[2]:.4f}")
