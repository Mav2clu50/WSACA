"""Recomputes, without any of the tool's code, what v1.6 added:

  * rows that look like one sale of several parcels, and the study with them combined or left out
  * the share of ratios within 2 percent of the median, and the pile up screen for sales chasing
  * the gap between the lower and higher value halves with its 90 percent interval (public summary)

    python check_screens.py my_sales.csv --parcel "Parcel" --price "Sale Price" --date "Sale Date" --value "Total AV"

Compare with the run manifest (input.excluded.sharedSales, results.ratioPileUp) and the public summary.
The gap interval is also computed a second way, with a bootstrap, as a check on the method.
"""
import argparse
import numpy as np
import pandas as pd
from scipy.stats import binom

a = argparse.ArgumentParser()
a.add_argument('file')
for k, v in dict(parcel='Parcel', price='Sale Price', date='Sale Date', value='Total AV').items():
    a.add_argument('--' + k, default=v)
o = a.parse_args()
d = pd.read_csv(o.file)[[o.parcel, o.price, o.date, o.value]]
d.columns = ['id', 'price', 'date', 'av']
d = d[(d.price > 0) & (d.av > 0)].drop_duplicates(['id', 'date', 'price'])
d['r'] = d.av / d.price


def study(price, av):
    r = av / price
    m = np.median(r)
    return f'{len(r):,} sales, median {m:.6f}, COD {100 * np.mean(np.abs(r - m)) / m:.4f}'


print('As listed:   ', study(d.price.to_numpy(float), d.av.to_numpy(float)))
m0, hit, one = np.median(d.r), [], []
for (_, p), g in d.groupby(['date', 'price']):
    if len(g) > 1 and abs(np.log(g.r.sum() / m0)) < np.abs(np.log(g.r / m0)).mean():
        hit += list(g.index)
        one.append((p, g.av.sum()))
print(f'Several parcels: {len(hit):,} rows look like {len(one):,} sales')
if one:
    rest = d.drop(hit)
    p, v = np.array(one, float).T
    print('  combined:  ', study(np.r_[rest.price, p], np.r_[rest.av, v]))
    print('  left out:  ', study(rest.price.to_numpy(float), rest.av.to_numpy(float)))

x = np.sort(d.r.to_numpy() / m0)
n = len(x)
print(f'Within 2 percent of the median: {np.mean(np.abs(x - 1) <= .02 + 1e-12):.4f}')
if n >= 100:
    c = .85 + np.arange(121) * .0025
    k = np.array([np.sum((x >= t - .01) & (x < t + .01)) for t in c])
    t = c[np.argmax(k)]
    side = (np.sum((x >= t - .07) & (x < t - .02)) + np.sum((x >= t + .02) & (x < t + .07))) / 5
    s = k.max() / side if side else 99
    need = 4.5 if n < 300 else 3.5
    print(f"Pile up: {s:.3f} with {k.max() / n:.3f} of sales, flagged at {need} and 0.200: {s >= need and k.max() / n >= .2}")

r = d.r.to_numpy()
r = r[np.argsort((.5 * d.price + .5 * d.av / m0).to_numpy(), kind='stable')]
h = n // 2
lo, hi = r[:h], r[n - h:]
if h > 30:
    def ci(y):
        y = np.sort(y)
        j = len(y) / 2 - 1.645 * np.sqrt(len(y)) / 2          # near enough to compare; the tool uses Appendix D
        return np.median(y), y[max(int(np.floor(j)) - 1, 0)], y[min(int(np.ceil(len(y) - j)), len(y) - 1)]
    (a0, a1, a2), (b0, b1, b2) = ci(lo), ci(hi)
    g = b0 - a0
    print(f'Halves: {a0:.3f} and {b0:.3f}, gap {g:.3f}, 90% interval {g - np.hypot(b0 - b1, a2 - a0):.3f} to {g + np.hypot(b2 - b0, a0 - a1):.3f}')
    q = np.random.default_rng(1)
    z = [np.median(q.choice(hi, h)) - np.median(q.choice(lo, h)) for _ in range(4000)]
    print('        bootstrap interval {:.3f} to {:.3f}'.format(*np.percentile(z, [5, 95])))
