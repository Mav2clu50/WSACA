"""Check the median confidence interval ranks used by the Sales Ratio tool (v1.4.1).

The tool's 90 percent interval on a median runs from the k-th smallest ratio to the
k-th largest. k is the largest whole number for which the chance of fewer than k
heads in n fair coin flips is 5 percent or less, so the interval holds the true
median at least 90 percent of the time. This script works k out with SciPy, which
shares no code with the tool, and compares it with the formula v1.4 used.

Run:  python3 check_median_interval.py          (needs numpy and scipy)
It prints the sample sizes from 6 to 3,000 where v1.4.1 differs from v1.4.
No sales data is read or written.
"""
import math
from scipy.stats import binom


def exact_lower_rank(n):
    """Largest k with P(B <= k - 1) <= 0.05 for B ~ Binomial(n, 1/2)."""
    k = int(binom.ppf(0.05, n, 0.5))
    while k > 1 and binom.cdf(k - 1, n, 0.5) > 0.05:
        k -= 1
    while binom.cdf(k, n, 0.5) <= 0.05:
        k += 1
    return k


def v14_lower_rank(n):
    """The v1.4 arithmetic: 1.64 * sqrt(n) / 2, plus 0.5 when n is even, rounded up."""
    offset = 1.64 * math.sqrt(n) / 2 + (0.5 if n % 2 == 0 else 0)
    offset = math.ceil(offset)
    if n % 2:
        return max(1, (n + 1) // 2 - offset)
    return max(1, n // 2 - offset + 1)


if __name__ == "__main__":
    changed = []
    for n in range(6, 3001):
        k_new, k_old = exact_lower_rank(n), v14_lower_rank(n)
        if k_new != k_old:
            old_cover = 1 - 2 * binom.cdf(k_old - 1, n, 0.5)
            new_cover = 1 - 2 * binom.cdf(k_new - 1, n, 0.5)
            changed.append((n, k_old, n + 1 - k_old, old_cover, k_new, n + 1 - k_new, new_cover))
    print(f"Sample sizes from 6 to 3,000 where the interval changed: {len(changed)}")
    print("n, v1.4 ranks, v1.4 coverage, v1.4.1 ranks, v1.4.1 coverage")
    for n, a, b, c, d, e, f in changed:
        print(f"{n}, {a} and {b}, {c:.5f}, {d} and {e}, {f:.5f}")
