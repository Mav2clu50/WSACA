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

## The sample files in Step 1

`generate_samples.py` builds the two made up counties behind the sample buttons. Its opening note lists what is off in them and why. Run `python generate_samples.py OUTPUT_FOLDER` to get the CSV files. The tool carries the same text, base64 encoded, in `SAMPLES`. The random draw was chosen so the planted story shows clearly at these sample sizes.

## v1.6 checks

`check_screens.py` recomputes, without using any of the tool's code, the rows that look like sales of several parcels, the study with them combined or left out, the pile up screen for sales chasing, and the gap between the lower and higher value halves with its interval.

```
python check_screens.py my_sales.csv --parcel "Parcel" --price "Sale Price" --date "Sale Date" --value "Total AV"
```

`check_scan.py` recomputes the group scan ("What stands out" in Step 7) from the sales file and the run manifest, with SciPy and a different formula for the isotonic fit, and says whether the two match:

```
python check_scan.py my_sales.csv my_run_manifest.json
```

Before any release, also run a file with at least 300 neighborhoods and download the Excel workbook. v1.5 passed every other test and failed that one.

## v1.5 checks

`check_standard.py` recomputes, without using any of the tool's code, the statistics v1.5 took from the IAAO Standard on Ratio Studies approved in September 2026: the median interval (Appendix D) and the VEI with its interval (Appendix E). Run it on any file you also ran through the tool and compare:

```
python check_standard.py my_sales.csv --price "Sale Price" --value "Total AV"
```

To repeat the check against the standard's own example, type its Table 10.1 (54 sales) into a CSV. The standard publishes a median of 0.8678 with a 90 percent interval of 0.7867 to 0.9840, a COD of 24.65, and a VEI of 48.53 percent with an interval of 29.52 to 67.54 percent.

## v1.4.1 note (December 2026)

v1.4.1 changed one calculation: the two ranks behind the 90 percent interval on the median now come straight from the binomial distribution. `check_median_interval.py` in this folder works those ranks out with SciPy, which shares no code with the tool, and lists the 257 sample sizes from 6 to 3,000 where the interval is one rank wider on each side than in v1.4 (the first is 95). It reads no sales data.

For that release the three generator calls above (seeds 1, 2, and 3) and three more fictional files were run through v1.4 and v1.4.1 side by side, and the Excel workbooks were compared cell by cell. The record, including what was not tested, is in [../../docs/tools/sales-ratio-v1.4.1-validation.md](../../docs/tools/sales-ratio-v1.4.1-validation.md).
