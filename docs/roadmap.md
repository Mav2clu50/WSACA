# Roadmap

Working list of planned and possible work. Dates are targets, not commitments.

## Near term

- **Sales ratio tool v1.5: move to the approved IAAO standard.** IAAO approved its updated Standard on Ratio Studies in September 2026. Tool v1.4.1 still follows the September 2025 exposure draft and labels its citations that way. v1.5 will move the COD lower bounds and the VEI significance step to the approved standard, and update the section numbers the tool cites, after the maintainer checks the approved text by eye. Until then the tool does not claim to meet the approved standard. No date set.
- **Sales ratio tool: fixes from the December 2026 pre-release check.** These were first planned under the name v1.4.1. That number went to the December 2026 audit fixes, so these wait for a later release. Size neighborhood modifiers after land table factors in the "both" projection; test neighborhood trends after land tables are settled and name a change in sales mix as a possible cause; report one countywide annual rate or label both; require more than a single row before the day first date notice; add `initial_imp_av` to the column aliases; add a study stage setting (initial or final values) to the printed study. Each is described in the guide under "Known limits".
- **Sales ratio tool: carried over from the v1.4 review.** Sold versus unsold comparison to detect sales chasing; filter on a sale validity column; before and after mode for prior and proposed values; downloadable template file; tagged releases; time adjustment by market area where neighborhoods move at different rates.
- **Sales ratio tool: four hour hands on CE training.** Late 2026 or early 2027. Built around IAAO 330 and 333 statistical material. Needs DOR approval for continuing education credit.
- **Exemption screener: next threshold refresh.** The Department of Revenue publishes county thresholds every third year (RCW 84.36.385(8)). The thresholds in the tool are the ones DOR has posted for tax years 2027 to 2029, and DOR's special notice of June 10, 2026 says the next adjustment is for tax year 2030. Recheck dor.wa.gov each summer in case the Legislature changes the program sooner (see the maintenance steps in [exemption-screener.md](tools/exemption-screener.md)).
- **Levy Trends: tax year 2027.** Add after certification, following the runbook.
- **Remodel and Addition Worksheet: finish calibration.** The December 2026 audit left calibration questions open for the maintainer (how a very small job is scored, how kitchen and bath weights combine with the area term, and the source of the weights). No date set.
- **Vibrant Cities Act calculator: Mount Vernon class figures.** The December 2026 audit found that the Mount Vernon figures by property class do not net to zero. Reconcile them against the roll. No date set.

## Carried over

The target date for these has passed. New dates are for the maintainer to set.

- **Sales ratio tool: "wildcard" data analysis.** Was planned as the next feature update for late 2026.

## Done

Finished items are recorded in [CHANGELOG.md](../CHANGELOG.md). Recent ones that used to sit on this list:

- LICENSE added (MIT).
- Sales ratio tool citations labeled as the September 2025 exposure draft (v1.4.1).
- Exemption screener v1 and v2 replaced by out of date notices that link to v3.
- Fonts and libraries embedded in every page, with a list of their licenses in [THIRD-PARTY-NOTICES.md](../THIRD-PARTY-NOTICES.md).

## Teaching and outreach

- **GIS/ValTech 2027, Louisville, February 22 to 25.** Session on how to build your own tools, drawing on [building-tools.md](building-tools.md).
- Adoption tracking: at least 20 Washington counties use the sales ratio tool as of fall 2026.

## Under consideration

- **Analytical layer on top of CAMA systems with API write back.** Ratio workflows, modifier calibration, and cost table management built for Skagit first, then offered free to other counties on the same platform.
- **Senior exemption intake support.** Document extraction and form population for exemption packets. Feasible, but the sensitivity of the data and an active vendor pilot involving several Washington counties argue for waiting.
- **Guided and advanced modes** in the sales ratio tool for offices without an analyst, inside one codebase.
- **Skagit residential cost table documentation.** The locally derived, sales backed cost table rebuild, written up as a method other counties can follow.
