# Changelog

Changes to the tools in this repository, newest first. Each entry says what changed, whether results change, and where the evidence is.

## Tax District Levy Trends, December 2026 review release (December 1, 2026)

**Results change.** One input was updated and one keyed digit was corrected. Certified rates, levies, shares, and levy code rates are unchanged.

Full test record and what we learned: [docs/tools/levy-trends-validation.md](docs/tools/levy-trends-validation.md). Running list, including what is still open: [docs/tools/levy-trends-review.md](docs/tools/levy-trends-review.md).

### Changes that move a number

- **Seattle CPI for 2026.** Now 378.314, the average of the five values published through October 2026 (was 374.605, February and April only). Every figure in 2026 dollars or "after inflation" that ends in 2026 is lower by about 1.0 percent of the amount. Whole county since 2010: up 20 percent after inflation (was 21), up 3.6 percent per resident after inflation (was 4.6).
- **City of Anacortes 2023 assessed value.** $5,758,266,074 as printed on the sheet (was keyed 5,758,066,074). No change at the precision the page shows.

### Fixes

- A shared My property link keeps the comparison year. It was dropped for 37 levy codes when the reader chose 2010.
- The page prints: current view, full chart, all seventeen year columns, source notes, date and address of the view. It had no print styles.
- Veterans Relief 2011, 2012, and 2023 are explained as the statutory minimum rate following assessed value (RCW 73.08.080), not a budget decision.
- Lid lift exemptions name disabled veterans, not veterans (RCW 84.36.381).
- Fire District 3 2024 title no longer contradicts its text.
- Upper Skagit Library 2017 is explained (the Town of Concrete joined the district).
- A tax year whose CPI or population is not yet published borrows the last published value and says so, where it used to show broken values.
- School event titles say EP&O after 2018. ESSB 5313 explanation includes the per student limit. Landowner contingency cites RCW 76.04.630. Conservation Futures cites RCW 84.34.230.
- The levy limit bills are described as not passing in 2025 or 2026.
- Whole County lines stack cleanly on a phone.

### Additions

- Fixed year text (intro, question buttons, glossary) follows the data.
- `summaryCheck()` in the browser console lists district summaries that do not yet name the newest tax year.
- Runbook: the rule for district totals with the sheets' own stale totals listed, when each input becomes available, a written text check, and a note on 2026 legislation affecting tax year 2027.
- Footer says how the tool's CPI average differs from the BLS annual average.
- Adoption notes list what is tied to Skagit County.

### Not done

2010 rates for three school districts (needs the 2010 levy certifications), neutral rewording of four ballot measure explanations, three naming points, 18 years still marked "Not yet explained," and the larger additions. See the running list.

## Sales Ratio Analysis Tool v1.4 (November 30, 2026)

**Results change.** A v1.4 run will not match a v1.3 run in the places listed under "Changes that move a number". The default decision rules, the target ratio curve, and the 90 to 100 cent public standard are unchanged, and default modifier results were verified identical to v1.3 on the sample file.

Full test record and what we learned: [docs/tools/sales-ratio-v1.4-validation.md](docs/tools/sales-ratio-v1.4-validation.md).

**Released December 5, 2026.** Before release, v1.4 was run side by side with v1.3 on a fictional file shaped like a Skagit residential study. The User and Methodology Guide was updated the same day with a "Known limits of version 1.4" section and reading notes on the neighborhood trend check and the "both" lever projection. No tool code changed.

### Changes that move a number

- **Secondary levers rebuilt.** A land table or plat is compared with the other sales in the same neighborhoods, never with a median that contains its own sales. Flags must pass a rank sum test (Mann Whitney in one neighborhood, van Elteren across several) under a 5 percent false discovery rate and be at least 5 percent off. Land tables are settled before plats. A code needs 5 sales to be tested (was 2). The flag gap default is 5 percent (was 10 percent, scaled by sale count).
- **Review list.** Codes that miss the flag but sit at least 10 percent off their neighbors with a p value under 0.05 are listed as leads. No factor from the list enters any figure.
- **COD interval.** Basic bootstrap on the log scale replaces the percentile interval. PRD keeps the percentile interval.
- **PRB.** Student t p value with n minus 2 degrees of freedom and a 90 percent interval (was normal and 95 percent).
- **Duplicate rows.** A row repeating an earlier row's parcel, sale date, and sale price is dropped and counted.
- **Land and improvement split.** Fit on the ratio scale so each sale counts once (was in dollars).
- **Scoreboard sample tile.** Passes on the measured width of the median interval, not on a count of 30 sales.

### Fixes

- Dates in the BOE packet, presentation view, synopsis, and deep dive no longer show one day early in Pacific time.
- One VEI verdict drives the scoreboard, the diagnostics table, and the synopsis. The synopsis no longer says "deciles" when the sample uses quartiles or halves.
- BOE compliance table: intervals added, VEI added, "not conclusive" finding when an interval reaches back into the range, Spearman shown without a pass or fail because the standard sets no range for it.
- Presentation view ranks homes by the IAAO value proxy and will not report a fairness gap that PRB and VEI call acceptable.
- Advisories compare a land table with its own neighbors in each neighborhood, so differences in level between neighborhoods no longer read as a problem with the table.
- A returning visitor no longer finds Run analysis hidden inside a collapsed step.
- Printed study fits a letter page. Run manifest prints small p values correctly.
- CSV exports neutralize cells that a spreadsheet would run as a formula.

### Additions

- Valuation date: both candidate January 1 dates are one click, with a notice citing RCW 84.40.020 when sales run into the last quarter.
- Built in preset "Full market value (100% target)".
- Time step checks whether neighborhoods moved at different rates.
- Outlier fences can be set inside each neighborhood with 20 or more sales.
- Lever factors carry a 90 percent interval and, for a land table, the factor on land alone.
- Thin plat note recommending a longer sales window.
- BOE packet: optional neighborhood detail with that neighborhood's sales, and a caution box.
- Printed study cover: jurisdiction, preparer, valuation date, sales window.
- Excel: Sales sheet and Time Trend sheet. Workbook is compressed.
- Every report says so when a significant market trend was left unapplied.
- Mapping step: checkbox for whether a slash in a code marks a multi parcel sale.
- Fonts embedded; the page makes no outside request and works offline.
- Accessibility: named controls, keyboard sorting with announced sort state, glossary definitions read aloud, WCAG AA text contrast. Automated audit went from seven kinds of violation to none.

### Not done

Sold versus unsold comparison, sale validity filter, before and after mode, downloadable template, and tagged releases. See [docs/roadmap.md](docs/roadmap.md).

## Sales Ratio Analysis Tool v1.3 (November 2026)

Bootstrap intervals on COD and PRD, slope test and confidence band on the time trend, up to three custom stratifiers, run manifest. See the guide's "What is new in v1.3".
