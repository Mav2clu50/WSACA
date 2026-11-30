# Property Tax Exemption Screening Tool

**Live:** [/v3/](https://mav2clu50.github.io/WSACA/v3/) (current). Earlier versions at [/v2/](https://mav2clu50.github.io/WSACA/v2/) and [/v1/](https://mav2clu50.github.io/WSACA/v1/).
**Audience:** homeowners, and the front counter staff who help them
**Program:** Senior Citizens and People with Disabilities Property Tax Exemption, tax year 2027 and later

## What it does

Walks a homeowner through five questions (county, age or disability status, ownership and occupancy, household, income) and returns a county specific answer: whether they may qualify, at which level, roughly what they would save, and the documents to bring to the assessor's office. It produces a printable summary and links to the homeowner's county assessor.

It is a screening tool, not an official determination. Only the county assessor determines eligibility after reviewing a completed application. Nothing the user enters is collected, stored, or transmitted.

## Legal basis

| Provision | Source |
|---|---|
| Expanded income thresholds, standard deduction, rental income deduction, state school levy consolidation | ESSB 6162 (2026), effective tax year 2027 |
| Income thresholds as a percentage of county median household income | RCW 84.36.385 |
| Rental income handled separately from the standard or itemized choice | RCW 84.36.383(2)(b)(v) |
| Disabled veteran service connected evaluation lowered from 80 percent to 40 percent | EHB 1106 (2025), effective tax year 2027 |

Key Skagit County figures, for reference: the top income limit rises from $48,000 to $78,000 in 2027, and the new standard deduction is $7,500 per person, up to $15,000 for a couple. Other counties' thresholds differ and are built into the tool by county.

## Version history

**v3 (current).** Incorporates San Juan County feedback on top of all earlier rounds.
- Rental income deduction handled separately from gross income, parallel to the standard or itemized choice. Corrects a v2 calculation that grouped it with itemized medical deductions.
- Documents list grouped by category in the printed result, with empty categories filtered out.
- Citations refined: the 40 percent veteran threshold attributed to EHB 1106 (2025).
- Accessibility: semantic headings, focus management, debounced screen reader announcements, WCAG AA contrast.
- Disability language matched to DOR policy; capital gains loss add back called out; new construction caveat on the value freeze; trust documents as their own line.
- Running total panel drops to static positioning at narrow widths and high zoom so it does not cover inputs (San Juan feedback).
- After Grays Harbor feedback (November 2026), the result states which deduction was applied and why.

**v2.** First full guided release: 2026 versus 2027 comparison, A/B/C levels paired with DOR Threshold 1/2/3 terms, income spectrum, a 5 percent buffer "please call" branch just over Level C, tailored documents list, click to reveal RCW citations, printable result.

**v1.** Original release with the same eligibility logic and simpler presentation.

## Annual maintenance

Thresholds are tied to county median household income and will change. Before each assessment year:

1. Confirm each county's thresholds against the Department of Revenue's published figures.
2. Update the threshold table in the tool and the comparison year labels.
3. Recheck every statutory citation for amendments in the prior legislative session.
4. Run one test case per level (A, B, C, just over C, not eligible) for at least two counties.

## Acknowledgments

Feedback from Whatcom (most consistently, Falon Hoven), Thurston (Steven Drew, JJ), Spokane (Tom, Jess), Pierce, Skamania (Gabe), Yakima, San Juan (Melanie Correll, Annie Minich, Megen), and Grays Harbor (Dan Lindgren). Initial inspiration from a draft DOR flyer prepared by Thurston County.
