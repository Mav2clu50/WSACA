# Sales Ratio Analysis

**Live:** [/sales-ratio/](https://mav2clu50.github.io/WSACA/sales-ratio/)
**Full documentation:** [User and Methodology Guide](https://mav2clu50.github.io/WSACA/sales-ratio/manual.html) (guide v1.3, matches tool v1.3, updated November 2026)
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

The shipped defaults are Skagit County's working theory, not an IAAO or DOR rule (Guide, Section 8). Examples: low COD target 0.97 at COD 5 or below, high COD target 0.90 at COD 20 or above, target final overall ratio 0.93. Each county should review them and save its own configuration.

## Validation history

- Modifier suggestions compared against Skagit County appraisal staff's independent proposals on real Skagit data.
- Reviewed by Yakima, Clark, and Whatcom counties.
- Introduced to Washington counties in a 30 minute remote demonstration on real Skagit data at the quarterly revaluation meeting, October 6, 2026.
- Shown at the IAAO Annual Conference in Calgary, October 2026.

## Release notes

**v1.3 (November 2026).** Bootstrap intervals on COD and PRD, slope test and confidence band on the time trend, up to three custom stratifiers, run manifest, filter bars and a COD by stratum chart, and support for files above roughly 65,000 sales. Additive; no change to the earlier workflow.

Earlier release notes are in the guide's "What is new" section.
