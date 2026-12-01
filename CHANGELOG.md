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
