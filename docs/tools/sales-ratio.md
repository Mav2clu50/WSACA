# Sales Ratio Analysis

**Live:** [/sales-ratio/](https://mav2clu50.github.io/WSACA/sales-ratio/)
**Full documentation:** [User and Methodology Guide](https://mav2clu50.github.io/WSACA/sales-ratio/manual.html) (guide v1.6, matches tool v1.6, updated December 2026)
**Audience:** county analysts, appraisal managers, assessors

The User and Methodology Guide is the authoritative documentation for this tool. It walks every step, statistic, setting, and decision rule, with "For managers" boxes for the person who has to defend the output. This page is a short catalog entry and a record of how the tool was validated.

## What it does

Runs a complete ratio study from one validated sales file, in the browser, during the assessment cycle and before values are certified:

- **Level:** median ratio with a rank based 90 percent confidence interval. Since v1.5 it follows Appendix D of the 2026 IAAO standard, interpolated for 5 to 30 sales. No interval is given under 5 sales.
- **Uniformity:** COD with a bootstrap 90 percent interval, against the IAAO range for the property class chosen in Step 2.
- **Vertical equity:** PRD, PRB with HC3 heteroscedasticity consistent standard errors (Gloudemans 2011), Spearman rho, and VEI on the full sample.
- **Time adjustment:** log linear trend with a significance test on the slope and a confidence band.
- **Stratification:** by neighborhood, characteristic, or up to three custom columns. Since v1.6 a scan of every grouping lists what stands out, with false discoveries held to 5 percent.
- **Modifier engine:** bounded, editable neighborhood recommendations with a COD aware target curve, caps and floors, and calibration to a target overall ratio, landing within a tenth of a point of the target.
- **Outputs:** printed study, Excel workbook, Board of Equalization evidence packet, a plain language presentation view, and a run manifest (input file hash, every setting, bootstrap seed, headline results) so a study can be reproduced.

Pass or fail results are marked **not conclusive** when the 90 percent interval crosses the IAAO boundary. Groups are never dropped without a word: sales with no neighborhood appear as one flagged row, neighborhoods too small to draw or judge are listed and marked, and a file with fewer than 5 sales gets numbers but no pass or fail.

## Using it in your county

Nothing in the tool is tied to one county, so most offices can use the live page as it is.

1. Open the tool and press one of the two **made up** sales files to see a full study.
2. Export your validated sales as CSV or Excel. Four columns are needed: parcel number, sale price, sale date, and total assessed value. Neighborhood, land and improvement value, year built, size, quality, and condition add more analysis.
3. Load the file and confirm the columns. It is read in your browser and is not uploaded.
4. Review the rules before you use a modifier. The starting rules are Skagit County's (see Defaults below). Save yours with **Save configuration** and load them next time.

To host your own copy, see [Using and adapting a tool](../adopting.md).

## Which IAAO standard it follows

The **IAAO Standard on Ratio Studies approved in September 2026**, since v1.5. The published tables were read by eye before the code changed.

- **COD ranges:** Table 11.1. Residential improved is 5 to 15, the same as before.
- **VEI:** Appendix E. Sales are grouped by the R7 method, and a VEI outside plus or minus 10 percent fails only when its whole 90 percent interval is beyond 10 percent.
- **Median interval:** Appendix D. **COD interval:** the bootstrap, which Appendix D allows.
- **Level among neighborhoods:** within 5 percent of the overall level, judged with intervals (Section 11.2.1).

Not in the tool: the ranges for blighted, distressed, and emerging markets (Table 11.2) and the sales chasing tests (Appendix B). Since v1.6 the tool has a screen of its own for sales chasing, which is not one of those tests.

## What it is not

The ratio study math comes from the IAAO Standard on Ratio Studies, approved in September 2026. The tool that runs it was coded with substantial help from AI.

These results are not an official determination. The Department of Revenue's ratio study remains the official county ratio. Both statements are on the page at all times and in every report the tool produces. The tool supports the assessor's own analysis and modifier decisions. It does not replace the Department of Revenue's ratio study, which remains the official county ratio for equalization, and it does not change the roll.

## Defaults

The shipped defaults are Skagit County's working theory, not an IAAO or DOR rule (Guide, Section 8). They aim between 90 and 100 percent of market value, the working goal among Washington assessors. Examples: low COD target 0.97 at COD 5 or below, high COD target 0.90 at COD 20 or above, target final overall ratio 0.93. Holding small moves to limit change of value notices is off by default and is one switch away. Moves under 1 percent are held, since v1.6, because sales can rarely measure a difference that small. A built-in preset, "Full market value (100% target)", aims every neighborhood at 100 percent in one click. Each county should review the rules and save its own configuration.

## Validation history

**v1.6 (December 25, 2026):** every study statistic matched v1.5 on twelve files, and so did every modifier with the new 1 percent rule turned off. The new calculations were checked in separate Python. First release tested on real public sales. The record, including what was not tested, is in [sales-ratio-v1.6-validation.md](sales-ratio-v1.6-validation.md).

**v1.5 (December 21, 2026):** reproduces the standard's worked example, matches an independent Python calculation on nine fictional files from 3 to 9,001 sales, and was compared with v1.4.1 on the same file. The record, including what was not tested, is in [sales-ratio-v1.5-validation.md](sales-ratio-v1.5-validation.md).

**v1.4.1 (December 18, 2026):** an outside audit recomputed every headline statistic independently and found the arithmetic right; it also found that the median interval was a normal approximation described as exact, that some reports dropped or misjudged small and blank groups, that dates on some outputs were a day ahead in the evening, and that the IAAO edition was not labeled. v1.4.1 fixes those. The release was run side by side with v1.4 on fictional files and the Excel workbooks were compared cell by cell: the only numbers that moved were median intervals at the listed sample sizes. The record, including what was not tested, is in [sales-ratio-v1.4.1-validation.md](sales-ratio-v1.4.1-validation.md).

**v1.4:** reviewed against simulated files with planted answers, cross checked against independent Python, and audited for accessibility. The full record, including what was not tested and what we learned, is in [sales-ratio-v1.4-validation.md](sales-ratio-v1.4-validation.md). The generator for the test files is in `sales-ratio/validation/`. Every change is listed in the repository [CHANGELOG](../../CHANGELOG.md).

**v1.4 pre-release check (December 5, 2026):** run side by side with v1.3 on a fictional 2,300 sale file shaped like a Skagit residential study, with a land table and a plat planted low and ordinary export errors. v1.4 removed all 35 duplicate rows, found the land table (+14.5 percent against a true +13.6 percent, inside its 90 percent interval), drew no false lever flags where v1.3 drew seven, and matched v1.3's default neighborhood modifiers exactly on the clean file. Core statistics agreed with independent Python to 14 digits. Known limits found in that run are listed in the guide under "Known limits of version 1.5".

**Use and outside review:**

- Modifier suggestions compared against Skagit County appraisal staff's independent proposals on real Skagit data.
- Reviewed by Yakima, Clark, and Whatcom counties.
- Introduced to Washington counties in a 30 minute remote demonstration on real Skagit data at the quarterly revaluation meeting, October 6, 2026.
- Shown at the IAAO Annual Conference in Calgary, October 2026.

## Release notes

**v1.6 (December 2026).** Fixes and ideas from an audit by ten fictional users. No study statistic changes on a file v1.5 could read. Default modifiers do: moves under 1 percent are now held, and older configurations keep that off. Step 7 opens with a scan that lists what stands out in every grouping. Adds an optional switch for smaller moves when sales are few, and neighborhood names on the public summary. The public summary no longer says two groups are treated the same when there are too few sales to tell. The Board packet no longer says sales were reviewed unless the office says so, and leaves recommended modifiers out by default. Adds a property class menu, a check for sales of several parcels, and a screen for sales chasing. The Excel workbook works for studies with more than 250 neighborhoods. Reads PACS column names and dates like 20250103.

**v1.5 (December 2026).** Opens on a results panel, adds a one page summary and an appendix to the printed study, and asks once whether values are working or final (wording only). Moves to the IAAO standard approved in September 2026. Some results change: VEI values on files that do not divide evenly into groups, some VEI verdicts, median intervals at 30 or fewer sales, and COD ranges for classes other than residential improved. Holding moves under 3 percent to limit change of value notices is now off by default, so default modifiers include more small moves; older configurations keep it on. Corrects the presentation view's gap chart, the missing line in the printed value group chart, unreadable chart text on phones, and reversed sentences in the Step 5 synopsis and a Step 6 note on PRB. Adds charts of modifiers, every sale, value group spread, and neighborhood level, and carries charts into the printed study and the BOE packet.

**v1.4.1 (December 2026).** A correction release. One number can change: the 90 percent interval on the median is now exact (ranks from the binomial distribution). It is one rank wider on each side at 257 sample sizes between 95 and 3,000, the first being 95, and unchanged at every other size. Everything else the tool computes is identical to v1.4 on the same file. Sales with no neighborhood are shown as a flagged row in every neighborhood table and export. The presentation view lists the neighborhoods it does not draw, and the BOE packet marks a neighborhood with fewer than 6 sales "too few sales to judge" where v1.4 counted it as outside the range. The Prepared date and download file names use the local date. Citations name the 2025 exposure draft, and a note explains what the approved 2026 standard changed. The AI and not official statement is always on the page and in every report. Screen reader announcements, focus after a run, a visible focus ring, and no sideways scroll at 360 pixels. The guide embeds its fonts and makes no outside request. Dashes removed from the page and reports.

**v1.4 (November 2026).** Changes some results; the default rules and the 90 to 100 cent public standard are unchanged. Secondary levers rebuilt: each code is compared with the other sales in its neighborhoods, tested with a rank-sum test under false discovery control, land tables are settled before plats, and each factor carries a 90 percent interval and, for a land table, its meaning on land alone. Codes that miss the flag but sit at least 10 percent off their neighbors are listed as leads to review, which roughly doubles the share of small plats caught without adding any factor to the study figures. COD interval changed to a log-scale basic bootstrap that holds its coverage in small samples. PRB uses a Student t p-value and a 90 percent interval. The land and improvement split is fit on the ratio scale. Duplicate rows are dropped and reported. Both January 1 valuation dates are one click, and the time step checks whether neighborhoods moved at different rates. Outlier fences can be set within each neighborhood. Reports: Pacific time dates fixed, BOE compliance table with intervals and VEI, optional neighborhood detail in the BOE packet, a printed study that fits the page with a full cover, Sales and Time Trend sheets in Excel, and a public page that cannot contradict the technical findings. Fonts embedded and WCAG AA accessibility fixes. A built-in 100 percent target preset. Tested against simulated files with planted answers; see the guide's "What is new in v1.4".

**v1.3 (November 2026).** Bootstrap intervals on COD and PRD, slope test and confidence band on the time trend, up to three custom stratifiers, run manifest, filter bars and a COD by stratum chart, and support for files above roughly 65,000 sales. Additive; no change to the earlier workflow.

Earlier release notes are in the guide's "What is new" section.
