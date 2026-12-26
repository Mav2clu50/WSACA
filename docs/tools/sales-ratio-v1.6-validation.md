# Sales Ratio Analysis v1.6: validation record

December 25, 2026. Built and tested with substantial help from AI. The real sales below come from Skagit County's public data download of December 11, 2026, screened only by deed type and price. The office has not reviewed them, so these figures are tests of the tool and not a study of the county. No parcel data is in this repository.

## Against v1.5

The same file was run through both versions.

- **Run manifests.** Every result, interval, and modifier was identical on eleven files: eight real (35 to 1,693 sales, including vacant land, open space, commercial, and manufactured homes on leased land), one altered, and both built in samples.
- **Excel workbooks.** On three files, 92,937 cells were compared outside the manifest sheet. The only differences were the version number and the time.

## New calculations, checked in separate Python

`sales-ratio/validation/check_screens.py` recomputes these without the tool's code.

| Check | Result |
|---|---|
| Sales of several parcels, combined and left out | Count, median, and COD matched to four decimals or better on two files |
| Unrelated sales that match by chance | 258 matching pairs in two made up files, none picked |
| 60 planted sales of three parcels each | 58 found. Combining them brought COD from 20.96 back to 14.29; it was 14.43 before they were split |
| Real unscreened file | 85 of 96 matching sets picked |
| Share within 2 percent and the pile up figure | Matched on every file |
| Interval on the gap between halves | Checked with a simplified version of the interval on each half. Within 0.3 cents of a 4,000 draw bootstrap on files over 1,300 sales, within about 2 cents on files of 269 to 374, and wider on 77 sales (2 to 19 cents against 3 to 15) |

## The sales chasing screen

Share of studies flagged. "Within 1 percent" means the sold home was set within about 1 percent of one level.

| Homes chased | 150 sales | 400 sales | 1,300 sales |
|---|---|---|---|
| 20 percent, within 1 percent | 23% | 48% | 36% |
| 30 percent, within 1 percent | 84% | 100% | 100% |
| 40 percent, within 2 percent | 8% | 22% | 9% |
| 60 percent, within 2 percent | 45% | 92% | 99% |

False flags: none in 32,000 random draws of 100 to 260 sales from four real files. An honest file with a COD near 2 and 100 sales was flagged 4 percent of the time. An earlier version of the rule flagged about 15 to 20 percent of draws of 100 sales from the vacant land and manufactured home files, which is why a flag now also needs a fifth of all sales in the pile.

## Page checks

- 40,000 sales in 300 neighborhoods: the study ran in 6 seconds and the workbook downloaded in 3.
- The one page summary stayed on one page on six files.
- No script errors on any file. An automated accessibility check (WCAG 2.2 A and AA) found nothing on the tool or its three reports.
- At 390 pixels wide the page did not scroll sideways and the score bar was 44 pixels tall.

## Not tested

- Edge, Firefox, Safari, a real phone, and paper. Print was checked as PDF from Chrome.
- Screen readers with a person listening.
- Files from other counties' own systems. Column names were tested with real sales under renamed headers.
- A file where sales chasing is known to have happened.

## What we learned

- A sentence can be wrong when every number is right. "Effectively the same rate" was printed over a 10 cent gap.
- Two intervals that overlap do not show that two things are equal. The interval has to be on the difference.
- A report must not say a person did something unless a person said so.
- Try a new screen on the messiest honest file first. The chasing screen looked perfect until it met vacant land.
