# Sales Ratio Analysis v1.6: validation record

December 25, 2026. Built and tested with substantial help from AI. The real sales below come from Skagit County's public data download of December 11, 2026, screened only by deed type and price. The office has not reviewed them, so these figures are tests of the tool and not a study of the county. No parcel data is in this repository.

## Against v1.5

The same file was run through both versions.

- **Study statistics.** Identical on twelve files: nine real (35 to 2,560 sales, including vacant land, open space, commercial, and manufactured homes on leased land), one altered, and both built in samples.
- **Modifiers.** Identical on all twelve with the new smallest move rule turned off. With it on, which is the default, the only change was moves under 1 percent going to zero: 0 to 11 neighborhoods a file. Simulated COD moved by about 0.01 at most.
- **Excel workbooks.** On one file, 35,363 cells were compared outside the modifier, manifest, and new Group Scan sheets, with the rule off. The only differences were the version number and the time. The modifier sheet gained two rows for the new rules and lost none. Before the four additions, 92,937 cells on three files matched the same way.
- **Old settings.** A configuration saved in v1.5 loads with both new modifier rules off and gives the v1.5 COD.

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

## The group scan

`sales-ratio/validation/check_scan.py` repeats the scan from the sales file. The count of groups compared, every group listed, and every pattern matched the tool on ten real files.

**False alarms.** Ratios were shuffled 500 times on each of five real files, so nothing real was left to find.

| File | A group listed | A pattern listed |
|---|---|---|
| Residential, 1,349 sales | 1.4% | 0.6% |
| One city, two years, 596 sales | 2.4% | 2.6% |
| Commercial, 374 sales | 2.2% | 3.4% |
| Manufactured homes on leased land, 278 sales | 3.2% | 0.0% |
| Vacant land, 269 sales | 3.6% | 5.2% |

When ratios were shuffled only inside neighborhoods, so real neighborhood differences stayed, the scan called a group "still there inside neighborhoods" 1 to 3 times per hundred runs.

**What it finds**, on the 1,349 sale file, 150 runs each:

| Group running low by | 30 sales | 60 sales | 150 sales |
|---|---|---|---|
| 4 percent | 5% | 25% | 61% |
| 6 percent | 33% | 73% | 99% |
| 10 percent | 79% | 98% | 100% |

A climb across living area was found 49 percent of the time at 5 percent, 93 percent at 8, and always at 12. On 596 sales the figures were 27, 76, and 99 percent.

**On made up data with a known answer.** In the mid size sample the scan listed split entry homes, tri level homes, and waterfront land, which are the planted problems. In the small sample it listed nothing, because few groups there reach 30 sales.

## Smaller moves when sales are few

The tool's moves matched n / (n + 5) times the full move to four decimals on every neighborhood, in the normal mode and in land and improvement split mode. The case for the switch comes from setting modifiers on half of the 2025 sales and checking the other half: see Guide, Section 8.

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

- 40,000 sales in 300 neighborhoods: the study ran in 6 to 7 seconds and the workbook downloaded in 3.
- The one page summary stayed on one page on six files.
- No script errors on any file. An automated accessibility check (WCAG 2.2 A and AA) found nothing on the tool or its three reports.
- At 390 pixels wide the page did not scroll sideways and the score bar was 44 pixels tall.

## Not tested

- Edge, Firefox, Safari, a real phone, and paper. Print was checked as PDF from Chrome.
- Screen readers with a person listening.
- Files from other counties' own systems. Column names were tested with real sales under renamed headers.
- The group scan and the new modifier switch on another county's sales.
- A file where sales chasing is known to have happened.

## What we learned

- A sentence can be wrong when every number is right. "Effectively the same rate" was printed over a 10 cent gap.
- Two intervals that overlap do not show that two things are equal. The interval has to be on the difference.
- A report must not say a person did something unless a person said so.
- A rule that looks for a perfect staircase misses real ones, because one thin group is always out of line. The first version of the scan missed the living area pattern in the two year file for that reason. A fitted line that may only climb or only fall handles it.
- Try a new screen on the messiest honest file first. The chasing screen looked perfect until it met vacant land.
