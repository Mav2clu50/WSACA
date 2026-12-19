# Sales Ratio Analysis Tool v1.4.1: validation record and lessons

December 18, 2026. This is the record of what an outside audit of v1.4 found, what changed in v1.4.1, how each change was tested, and what was not tested. It follows the v1.4 record, [sales-ratio-v1.4-validation.md](sales-ratio-v1.4-validation.md), and corrects one statement in it.

The audit, the code changes, and the tests were done with an AI assistant (Claude) working under the direction of the Skagit County Assessor. Every claim below comes from a test that was run. Final responsibility for every published number rests with the assessor who publishes it.

## What the audit found

The audit recomputed every headline statistic in v1.4 with independent Python (NumPy and SciPy) on fictional files. Median, mean, weighted mean, COD, PRD, the bootstrap intervals, PRB with HC3 standard errors, Spearman rho, the VEI point estimate, the time trend, and every default modifier recommendation matched to 12 or more digits. The arithmetic was right. The problems were around it:

| Finding | What was wrong in v1.4 |
| --- | --- |
| Median interval | The two ranks came from a normal approximation formula (1.64 times the square root of n, over 2). The guide called the interval exact. It was one rank too narrow on each side at 257 sample sizes from 95 to 3,000, with true coverage of 89.9 to 90.0 percent. |
| Blank neighborhoods | Sales with no neighborhood counted in the overall statistics and were missing from every neighborhood table, with no message. |
| Small neighborhoods | The presentation view left out neighborhoods under 5 sales without saying so. The BOE packet counted a one sale neighborhood as outside the range. |
| Dates | The BOE packet's Prepared date and every download file name used the Greenwich date, one day ahead from 4 p.m. Pacific standard time. |
| IAAO edition | The tool cited "IAAO 2025" without saying that is an exposure draft. IAAO approved the final standard in September 2026. |
| Disclosures | The AI statement disappeared after the first run and was in no report. No report said the results are not an official determination. |
| Access | No screen reader announcement on load, error, or completion. Focus was lost after Run. Two search boxes had no focus indicator and other controls had a faint one. |

## Correction to the v1.4 record

The v1.4 record says: "The median confidence interval equaled the tightest exact binomial interval at every sample size tested from 6 to 101." That is true from 6 to 94 and from 96 to 101. It is false at 95, where v1.4 used ranks 40 and 56 (coverage 89.98 percent) and the exact ranks are 39 and 57. The lesson is at the end of this record.

## What changed in v1.4.1

**The one change that moves a number.** The ranks for the 90 percent interval on the median are now taken from the binomial distribution: the interval runs from the k-th smallest ratio to the k-th largest, where k is the largest whole number for which the chance of fewer than k heads in n fair coin flips is 5 percent or less. Coverage is at least 90 percent at every sample size. Below 6 sales no interval is given, as before.

**Everything else is reporting.** Flagged rows for sales with no neighborhood and for sales with no usable value in another stratifier column. A list of the neighborhoods the presentation view does not draw. A "too few sales to judge" state in the BOE packet for a neighborhood with fewer than 6 sales. No pass or fail wording when the whole file has fewer than 6 sales. Local dates. Edition labels on IAAO citations and a note on what the approved 2026 standard changed. The AI and not official statement on the page and in every report. Screen reader announcements, focus handling, a visible focus ring. Dashes removed. The unused network fallback for the spreadsheet library removed.

The COD ranges and the VEI method were not changed. They wait for v1.5.

## How it was tested

1. **The ranks, against SciPy.** The tool's rank function was pulled out of the built file and run for every sample size from 6 to 400,000. Each result was compared with `scipy.stats.binom`: the tail probability below the lower rank must be 5 percent or less, and one rank tighter must be more than 5 percent. Result: 0 mismatches. The closest any tail came to the 5 percent line was 3.3 parts in ten billion (at n = 198,047), and that case was settled with exact whole number arithmetic. The script `sales-ratio/validation/check_median_interval.py` repeats the check for 6 to 3,000 and prints the list below.
2. **The intervals in the workbook, against SciPy.** For four fictional files, every median interval in the v1.4.1 Excel workbook (overall and each neighborhood, 55 intervals) was recomputed from the CSV with SciPy ranks. Largest difference: 0.
3. **Before and after.** Six fictional files were run through v1.4 and v1.4.1 in headless Chrome, in the America/Los_Angeles time zone, in twelve runs covering the default rules, time adjustment applied, the 100 percent preset, split land and improvement mode, outlier trimming, the "Require interval to exclude target" rule, and secondary levers. Three of the files came from the repository generator (seeds 1, 2, and 3). The Excel workbook, the run manifest, and every CSV were compared cell by cell at full stored precision: 164,275 cells, of which 95,772 were numbers.
4. **Dates.** The clock was fixed at 5:05 p.m. Pacific daylight time on June 15, 2026, at 8:30 p.m. Pacific standard time on December 18, 2026, and at 10:00 a.m. on June 15, 2026.
5. **Outside requests and errors.** Every request made by the page and by every report window was logged during load, upload, run, and every export, at 1280 and 360 pixels wide.
6. **Accessibility.** axe (WCAG 2 A and AA) on the page before and after a run at both widths and on each report window, a measured contrast pass, a full keyboard walk, and a width check at 360 pixels.
7. **Edge cases.** Files of 1, 2, and 5 sales, an empty file, a header with no rows, a wrong file type, a fake workbook, random bytes, a file missing required columns, a file with no usable rows, Excel input, and a run manifest reload.

## Results

**Before and after.** Across all twelve runs the differences were:

| Difference | Where | Explained by |
| --- | --- | --- |
| Median interval low and high | Overall interval at n = 535 (three runs), neighborhoods at n = 95, 134, and 196, and two generator neighborhoods at changed sizes | The exact ranks. Every one of these sample sizes is on the list below, and no interval moved at any other size. |
| One confidence grade, H to M | A 95 sale neighborhood in the time adjusted run | The grade uses the width of the median interval. The interval went from 0.036 wide to 0.038 on the neighbor at 196 and crossed the tool's 0.04 line on the one at 95. The recommendation itself did not change. |
| Sale count beside "Overall (pre)" and "Overall (simulated)" | Modifier CSV | New label. The count is the number of sales that have a neighborhood. |
| New rows | "(no neighborhood)" rows and their notes, disclosure and standard rows, new manifest fields | New flags and disclosures. |
| "0.0000" or "0.0001" to "< 0.0001" | Two p values in the lever CSV | Formatting of very small p values. |
| Text | Dashes replaced, edition labels, two Excel labels | Wording. |

Nothing else moved. The median, mean, weighted mean, COD, PRD, both bootstrap intervals, PRB and its standard error, t, p, and interval, Spearman rho, the VEI, the time trend rate, interval, and p value, every neighborhood modifier, the simulated and leave one out figures, every lever factor, and every row of every Sales sheet were identical to the last stored digit.

**Where a changed interval can show.** Anything that reads a median interval moves with it at the listed sample sizes: the interval in a table, a "not conclusive" reading, the confidence grade letter, the note "90% interval includes target", the VEI significance step, the fairness sentence on the presentation view, a lever's factor interval, and the optional "Require interval to exclude target" rule. Default recommendations do not read the interval.

**Sample sizes from 6 to 3,000 where the median interval is one rank wider on each side than in v1.4 (257):** 95, 134, 196, 232, 251, 270, 291, 312, 333, 356, 379, 404, 429, 454, 481, 508, 535, 564, 593, 622, 624, 653, 655, 684, 686, 717, 719, 750, 752, 783, 785, 818, 820, 853, 855, 888, 890, 892, 925, 927, 929, 962, 964, 966, 1001, 1003, 1005, 1040, 1042, 1044, 1079, 1081, 1083, 1120, 1122, 1124, 1161, 1163, 1165, 1202, 1204, 1206, 1245, 1247, 1249, 1288, 1290, 1292, 1294, 1331, 1333, 1335, 1337, 1376, 1378, 1380, 1382, 1423, 1425, 1427, 1429, 1468, 1470, 1472, 1474, 1515, 1517, 1519, 1521, 1562, 1564, 1566, 1568, 1570, 1611, 1613, 1615, 1617, 1619, 1660, 1662, 1664, 1666, 1668, 1711, 1713, 1715, 1717, 1719, 1762, 1764, 1766, 1768, 1770, 1813, 1815, 1817, 1819, 1821, 1864, 1866, 1868, 1870, 1872, 1874, 1917, 1919, 1921, 1923, 1925, 1927, 1970, 1972, 1974, 1976, 1978, 1980, 2025, 2027, 2029, 2031, 2033, 2035, 2080, 2082, 2084, 2086, 2088, 2090, 2137, 2139, 2141, 2143, 2145, 2147, 2192, 2194, 2196, 2198, 2200, 2202, 2204, 2251, 2253, 2255, 2257, 2259, 2261, 2308, 2310, 2312, 2314, 2316, 2318, 2320, 2367, 2369, 2371, 2373, 2375, 2377, 2379, 2426, 2428, 2430, 2432, 2434, 2436, 2438, 2487, 2489, 2491, 2493, 2495, 2497, 2499, 2548, 2550, 2552, 2554, 2556, 2558, 2560, 2609, 2611, 2613, 2615, 2617, 2619, 2621, 2623, 2672, 2674, 2676, 2678, 2680, 2682, 2684, 2686, 2735, 2737, 2739, 2741, 2743, 2745, 2747, 2749, 2798, 2800, 2802, 2804, 2806, 2808, 2810, 2812, 2814, 2863, 2865, 2867, 2869, 2871, 2873, 2875, 2877, 2879, 2928, 2930, 2932, 2934, 2936, 2938, 2940, 2942, 2944, 2995, 2997, 2999.

**Against the IAAO formula.** The audit read the approved standard's formula as 1.645 times the square root of n, over 2, rounded up. That formula gives an interval one rank wider than the exact one at 17 sample sizes up to 3,000 (30, 37, 179, 213, 479, 506, 1118, 1159, 1421, 1709, 1760, 1811, 2135, 2249, 2485, 2546, 2670) and is never narrower. The tool uses the exact ranks.

**Blank and small groups.** On a 260 sale file with 10 blank neighborhoods, one neighborhood of 4 sales, and one of 1 sale: Step 3 shows a notice for the 10 sales; the neighborhood table, the modifier table, both CSVs, the workbook, the printed study, and the BOE packet each carry a "(no neighborhood)" row of 10 sales; the modifier summary says its overall figures cover 250 sales; the presentation view reads "5 of 8 neighborhoods" and lists the two it does not draw; the BOE packet reads "0 of 10 neighborhoods outside the IAAO level range, plus 2 not conclusive, plus 2 with too few sales to judge" where v1.4 counted those two as outside.

**Dates.** At 5:05 p.m. on June 15 and at 8:30 p.m. on December 18, v1.4 printed the next day on the BOE packet and in three file names. v1.4.1 printed the local date on the BOE packet, the presentation view, the printed study, the workbook, and all file names. At 10:00 a.m. both versions agreed.

**Outside requests.** Zero, for the tool and for the guide, across load, run, and every export. Console errors: zero. (v1.4 logged one, a missing page icon.)

**Accessibility.** axe: 0 violations on the page and on all four report windows. v1.4 had one in the deep dive window (a header cell at 1.32 to 1), fixed here. The status line reads "File loaded" and "Analysis complete", upload errors are announced, and focus lands on the Step 3 header after a run. The two search boxes now show a solid green outline and every other control a white and green ring (about 7.6 to 1 against white, where v1.4 was about 1.6 to 1). No sideways scroll at 360 pixels.

## What was not tested

- Firefox, Safari, Edge, a physical printer, and a real screen reader. Only headless Chrome was available.
- Real county data. None is allowed in the repository.
- A file where the "Require interval to exclude target" rule changes a decision because of a changed interval. The rule was run and gave the same decisions in both versions on the test file.
- A VEI significance verdict or a presentation view fairness sentence that flips because a group interval widened. The code path is the same function; no test file landed on one.
- The approved 2026 standard itself. The audit read it through a text summary. The COD table and the VEI procedure must be read from the IAAO document by eye before v1.5.
- Bootstrap coverage and lever detection rates, which were established for v1.4 and not rerun.

## What the process taught us

1. **"Tested from 6 to 101" was a claim about a range, and one size in the range was never run.** A check that says "every size" has to loop over every size and print the count. The v1.4.1 check does, and its script is in the repository.
2. **A formula that looks like the exact answer is not the exact answer.** The normal approximation agreed with the binomial ranks 2,738 times out of 2,995. Words like "exact" in a guide need a test that could prove them false.
3. **Rounding error is real at large sizes.** The first exact version summed 99,000 logarithms and was off by one rank at n = 198,047. Only the check against a second library found it. The fix was a compensated sum.
4. **A group that cannot be judged needs its own word.** "Review" for a one sale neighborhood read as a finding. "Too few sales to judge" is a third state, counted on its own.
5. **Every date on a report is a time zone decision.** v1.4 fixed sale dates and missed the Prepared date. The test now fixes the clock in the evening and reads every date on every output.
6. **A draft standard has to be called a draft everywhere it is cited,** and the day the final version is approved the tool has to say which one it follows.
7. **The guide described a control the tool does not have.** There is no on-screen property class selector. Documentation needs the same before and after reading as code.
