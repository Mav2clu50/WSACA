# Test files with known answers

`generate_test_files.py` builds fictional sales files in which a known problem is planted, so the tool's answer can be checked against the truth. No real parcel, sale, or owner appears in any of them.

```python
from generate_test_files import make

# 2,000 sales, 25 neighborhoods, 8 land tables, about 145 plats, nothing wrong
df, truth = make(seed=1)

# one land table set 15 percent low, making up 30 percent of its neighborhoods' sales
df, truth = make(seed=2, lt_eff=0.85, lt_share=0.3)

# plats of 5, 8, and 12 sales set 20 percent low
df, truth = make(seed=3, plat_eff=0.80, plat_sizes=[5, 8, 12])

df.to_csv("test.csv", index=False)
```

`truth` records what was planted and where. Useful arguments: `s` (ratio dispersion; 0.15 gives a COD near 12, 0.25 near 20), `trend` (annual market rate), `days` (length of the sales window), `split_lt` (a land table that is off in only one of its neighborhoods), `overlap` (planted plats placed inside the planted land table).

The results of running these against v1.3 and v1.4 are in [../../docs/tools/sales-ratio-v1.4-validation.md](../../docs/tools/sales-ratio-v1.4-validation.md). Any change to the lever engine, the intervals, or the reports should be rerun against them before release.
