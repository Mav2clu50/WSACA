# Sales Ratio Analysis v1.5: validation record

December 21, 2026. Built and tested with substantial help from AI. All files were fictional except the published example in the IAAO standard.

## Against the standard's own example

The IAAO Standard on Ratio Studies (approved September 2026) prints a 54 sale example, Table 10.1, and its results. The same 54 sales were run through the tool.

| Statistic | Published | v1.5 | v1.4.1 |
|---|---|---|---|
| Median | 0.8678 | 0.8678 | 0.8678 |
| Median 90% interval | 0.7867 to 0.9840 | 0.7867 to 0.9840 | same |
| COD | 24.65 | 24.65 | 24.65 |
| PRD | 0.993 | 0.9928 | 0.9928 |
| PRB (t) | 0.1871 (3.113) | 0.1871 (3.115) | same as v1.5 |
| VEI | 48.53% | 48.53% | 50.18% |
| VEI 90% interval | 29.52% to 67.54% | 29.52% to 67.54% | not computed |
| COD 90% interval | 21.88 to 28.62 | 21.50 to 29.59 | same as v1.5 |

The PRB t value differs slightly because the tool uses HC3 standard errors. The COD interval differs because the tool uses the bootstrap and the example uses the Bonett and Seier formula; the standard allows either.

## Against independent Python

Nine fictional files of 3, 5, 12, 20, 47, 253, 777, 1,234, and 9,001 sales were run through the tool and through separate Python code. Median, COD, the median interval, and the VEI with its interval matched to the precision the run manifest records. `sales-ratio/validation/check_standard.py` is that code in reusable form.

The weights for 5 to 30 sales were copied from Table D.4.1. In 200,000 simulated samples at each of five sizes (lognormal ratios), those intervals held the true median 90 to 93 percent of the time.

## Against v1.4.1

One fictional file, 1,900 sales in 45 neighborhoods.

- Every overall statistic is identical, including the VEI, because 1,900 divides evenly into ten groups.
- Median intervals moved in 2 of 45 neighborhoods, with 29 and 37 sales. Both are expected: 29 uses the interpolated table, and 37 is one of the 16 sizes from 31 to 3,000 where the standard's formula is one rank wider than v1.4.1.
- Six neighborhoods changed from held to adjusted, by 1.2 to 2.6 percent. All six had been held only by the 3 percent notice rule. The simulated overall median went from 94.30 to 94.49 percent. No other modifier moved.
- With the notice switch turned on, the count of adjusted neighborhoods returned to the v1.4.1 figure of 30. Loading a v1.4.1 run manifest turned the switch on and gave the same 30.

In simulated files with a VEI beyond 10 percent, the old and new VEI tests disagreed about 14 percent of the time. That simulation varies the tilt more widely than a real roll would, so treat it as a sign that verdicts can change, not as a rate to expect.

## Page checks

- No script errors and no outside requests on any file. No chart contained a missing or infinite value.
- At 360 pixels wide the page did not scroll sideways. A file with 140 long neighborhood names was included.
- The printed study, BOE packet, presentation view, and Excel workbook opened for every file large enough to allow them. The deep dive was opened on the 1,234 sale file. The packet and presentation view still decline files under 10 sales.

## The results panel and report layout

Added after the checks above and compared with the v1.5 build that passed them.

- Ten fictional files, 3 to 9,001 sales, plus one run with time adjustment on: every result, interval, and exclusion count in the run manifest is identical before and after.
- Choosing working or final values changed no result.
- On every file the summary stayed on one page, no report held a missing value, and the page did not scroll sideways at 360 pixels.
- A fictional small county file, 405 sales in 70 neighborhoods with 1 to 20 sales each, was added. It lists 47 neighborhoods to look at: 1 confirmed, 16 without enough sales to confirm, and 30 with fewer than 5 sales. Its statistics also match the earlier build.
- After vertical equity by group was removed, every result in the manifest still matched on all of these files.
- Both built in samples were run end to end. In the mid size file split entry is 9.8 percent above the overall level and tri level 8.2, both confirmed, ramblers are 1.4 below, the 1970s are the highest decade, and the VEI is 15.3 percent regressive (interval 18.2 to 12.3). The small file shows the same pattern with fewer sales, so most of it is not confirmed.
- A saved configuration restores the working or final choice. A v1.4.1 manifest still loads and keeps its own sort order.

## Not tested

- Real county data. Run a study you know through v1.4.1 and v1.5 and compare before relying on it.
- Safari, Firefox, and Edge; a real phone; paper printing. Print was checked as PDF from Chrome.
- Screen readers. Charts carry text descriptions, and the values are in the tables, but no one has listened to them.
- The new COD ranges for classes other than residential improved, beyond comparing each figure with Table 11.1 by eye. No screen control selects them.

## What we learned

- Run the published example first. Two reviews and an outside audit confirmed the VEI arithmetic against code written from the same reading of the method. The standard's own example showed the grouping was off in one run.
- A chart that rescales to its data can be correct and still mislead. If size carries the message, the scale has to be fixed and shown.
- Test with the sample sizes people have. The first version of the list showed only confirmed misses. It looked right on 42 sales per neighborhood and would have shown 1 of those 47 on the small county file.
- Two paragraphs that explain the same result will drift apart. Step 6 had two, and one had PRB backwards. Each step now has one.
- A chart styled by the page loses its styling in a report window. The charts now carry their own colors.
