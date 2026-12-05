# Sales Ratio Analysis

**Live:** [/sales-ratio/](https://mav2clu50.github.io/WSACA/sales-ratio/)
**Full documentation:** [User and Methodology Guide](https://mav2clu50.github.io/WSACA/sales-ratio/manual.html) (guide v1.4, matches tool v1.4, updated December 2026)
**Audience:** county analysts, appraisal managers, assessors

The User and Methodology Guide is the authoritative documentation for this tool. It walks every step, statistic, setting, and decision rule, with "For managers" boxes for the person who has to defend the output. This page is a short catalog entry and a record of how the tool was validated.

## What it does

Runs a complete ratio study from one validated sales file, in the browser, during the assessment cycle and before values are certified:

- **Level:** median ratio with a rank based confidence interval.
- **Uniformity:** COD with a bootstrap 90 percent interval, against the IAAO range for the selected property class.
- **Vertical equity:** PRD, PRB with HC3 heteroscedasticity consistent standard errors (Gloudemans 2011), Spearman rho, and VEI on the full sample. A 15 sale floor applies before PRB or rho is reported for a stratum.
- **Time adjustment:** log linear trend with a significance test on the slope and a confidence band.
- **Stratification:** by neighborhood, characteristic, or up to three custom columns.
- **Modifier engine:** bounded, editable neighborhood recommendations with a COD aware target curve, caps and floors, and exact calibration to a target overall ratio.
- **Outputs:** printed study, Excel workbook, Board of Equalization evidence packet, a plain language presentation view, and a run manifest (input file hash, every setting, bootstrap seed, headline results) so a study can be reproduced.

Pass or fail results are marked **not conclusive** when the 90 percent interval crosses the IAAO boundary.

## What it is not

It supports the assessor's own analysis and modifier decisions. It does not replace the Department of Revenue's ratio study, which remains the official county ratio for equalization, and it does not change the roll.

## Defaults

The shipped defaults are Skagit County's working theory, not an IAAO or DOR rule (Guide, Section 8). They aim between 90 and 100 percent of market value, the working goal among Washington assessors. Examples: low COD target 0.97 at COD 5 or below, high COD target 0.90 at COD 20 or above, target final overall ratio 0.93. A built-in preset, "Full market value (100% target)", aims every neighborhood at 100 percent in one click. Each county should review the rules and save its own configuration.

## Validation history

**v1.4:** reviewed against simulated files with planted answers, cross checked against independent Python, and audited for accessibility. The full record, including what was not tested and what we learned, is in [sales-ratio-v1.4-validation.md](sales-ratio-v1.4-validation.md). The generator for the test files is in `sales-ratio/validation/`. Every change is listed in the repository [CHANGELOG](../../CHANGELOG.md).

**v1.4 pre-release check (December 5, 2026):** run side by side with v1.3 on a fictional 2,300 sale file shaped like a Skagit residential study, with a land table and a plat planted low and ordinary export errors. v1.4 removed all 35 duplicate rows, found the land table (+14.5 percent against a true +13.6 percent, inside its 90 percent interval), drew no false lever flags where v1.3 drew seven, and matched v1.3's default neighborhood modifiers exactly on the clean file. Core statistics agreed with independent Python to 14 digits. Known limits found in that run are listed in the guide under "Known limits of version 1.4".


- Modifier suggestions compared against Skagit County appraisal staff's independent proposals on real Skagit data.
- Reviewed by Yakima, Clark, and Whatcom counties.
- Introduced to Washington counties in a 30 minute remote demonstration on real Skagit data at the quarterly revaluation meeting, October 6, 2026.
- Shown at the IAAO Annual Conference in Calgary, October 2026.

## Release notes

**v1.4 (November 2026).** Changes some results; the default rules and the 90 to 100 cent public standard are unchanged. Secondary levers rebuilt: each code is compared with the other sales in its neighborhoods, tested with a rank-sum test under false discovery control, land tables are settled before plats, and each factor carries a 90 percent interval and, for a land table, its meaning on land alone. Codes that miss the flag but sit at least 10 percent off their neighbors are listed as leads to review, which roughly doubles the share of small plats caught without adding any factor to the study figures. COD interval changed to a log-scale basic bootstrap that holds its coverage in small samples. PRB uses a Student t p-value and a 90 percent interval. The land and improvement split is fit on the ratio scale. Duplicate rows are dropped and reported. Both January 1 valuation dates are one click, and the time step checks whether neighborhoods moved at different rates. Outlier fences can be set within each neighborhood. Reports: Pacific time dates fixed, BOE compliance table with intervals and VEI, optional neighborhood detail in the BOE packet, a printed study that fits the page with a full cover, Sales and Time Trend sheets in Excel, and a public page that cannot contradict the technical findings. Fonts embedded and WCAG AA accessibility fixes. A built-in 100 percent target preset. Tested against simulated files with planted answers; see the guide's "What is new in v1.4".

**v1.3 (November 2026).** Bootstrap intervals on COD and PRD, slope test and confidence band on the time trend, up to three custom stratifiers, run manifest, filter bars and a COD by stratum chart, and support for files above roughly 65,000 sales. Additive; no change to the earlier workflow.

Earlier release notes are in the guide's "What is new" section.
