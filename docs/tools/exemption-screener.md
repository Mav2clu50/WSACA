# Property Tax Exemption Screening Tool

**Live:** [/v3/](https://mav2clu50.github.io/WSACA/v3/) (current, version 3.1). The older addresses [/v2/](https://mav2clu50.github.io/WSACA/v2/) and [/v1/](https://mav2clu50.github.io/WSACA/v1/) still resolve, but each now shows a short "this version is out of date" notice with a link to the current tool.
**Status:** in use, version 3.1 (December 2026)
**Audience:** homeowners, and the front counter staff who help them
**Program:** Senior Citizens and People with Disabilities Property Tax Exemption, tax year 2027 and later

## What it does

Walks a homeowner through five questions (county, age or disability status, ownership and occupancy, household, income) and returns a county specific answer: whether they may qualify, at which level, which taxes they would be exempt from at that level, and the documents to bring to the assessor's office. It produces a printable summary and links to the homeowner's county assessor.

It does not estimate a dollar amount of savings. It has no assessed value or levy rate input, so it cannot. The only tax rate on the page is the 2027 state school levy rate, shown as text.

It is a screening tool, not an official determination. Only the county assessor determines eligibility after reviewing a completed application. Nothing the user enters is collected, stored, or transmitted. The page and its printed result make no outside network requests; the fonts are embedded in the file.

This tool was built with substantial help from AI. Its results are not an official determination; the county assessor makes the official determination. The same sentence appears in the tool's footer and on the printed result.

## Using it in your county

The tool already covers all 39 Washington counties: the income limits, the assessor's page, and the phone number for each. Most counties only need to [link to it or embed it](../adopting.md), and corrections then reach your visitors with no work from you.

- **Check your county first.** Pick it from the list, and confirm the limits, the link, and the phone number.
- **Level names.** Results show levels as A, B, and C. A county that uses 1, 2, and 3 can ask for that.
- **Something wrong or out of date?** Open an [issue on GitHub](https://github.com/Mav2clu50/WSACA/issues) or contact the Skagit County Assessor's Office.
- **Outside Washington** the rules do not apply. The page would need your state's law, limits, and forms.

## Legal basis

| Provision | Source |
|---|---|
| Expanded income thresholds, standard deduction, rental income deduction, state school levy consolidation | ESSB 6162 (chapter 163, Laws of 2026), effective for taxes levied for collection in 2027 and after |
| Income thresholds 1, 2, and 3 set at 60, 70, and 80 percent of county median household income for 2027 and later | RCW 84.36.383(8) to (10) |
| Department of Revenue publishes updated thresholds every third year | RCW 84.36.385(8) |
| Combined disposable income: the applicant subtracts the standard deduction or the total of the itemized deductions, whichever they choose (the tool applies the larger) | RCW 84.36.383(2) |
| Standard deduction of $7,500, plus $7,500 for a spouse or domestic partner | RCW 84.36.383(14) |
| Rental income deduction, up to $6,000 a year from renting living space in the principal residence, short term rentals excluded. It is one of the itemized deductions, so it is available only when itemizing | RCW 84.36.383(2)(n); Department of Revenue special notice "Changes to property tax relief programs and state school levy" (June 10, 2026) |
| Losses cannot offset income (amounts deducted for loss are added back) | RCW 84.36.383(7)(b) |
| Gain on the sale of a principal residence is excluded when reinvested in a new principal residence before the sale or in the same calendar year | RCW 84.36.383(7)(a); WAC 458-16A-100(13)(a) |
| Age, disability, disabled veteran, and surviving spouse qualifications | RCW 84.36.381(3) |
| What each level exempts, and the value freeze | RCW 84.36.381(5) and (6) |
| Disabled veteran service connected evaluation lowered from 80 percent to 40 percent | EHB 1106 (chapter 200, Laws of 2025), effective for taxes levied for collection in 2027 and after |
| State school levy rate of $2.075355 per $1,000 for 2027 | RCW 84.52.065(2)(a) |

These citations were last checked against app.leg.wa.gov and dor.wa.gov on December 18, 2026.

Key Skagit County figures, for reference: the top income limit rises from $48,000 to $78,000 in 2027, and the new standard deduction is $7,500 per person, up to $15,000 for a couple. Other counties' thresholds differ and are built into the tool by county.

## How the rental income deduction works in the tool

The tool follows the Department of Revenue's reading. The rental income deduction is item (n) in the list of itemized deductions in RCW 84.36.383(2). An applicant takes either the standard deduction or the itemized total, not both, so rental income cannot be stacked on top of the standard deduction.

- Quick estimate: medical and care costs plus rental income (capped at $6,000) form the itemized total. The tool subtracts the larger of that total or the standard deduction.
- Guided calculator: the rental field appears only when "Itemize my deductions" is chosen. Even then, the tool applies the standard deduction if it is larger.
- The tool always says which deduction it used and why, on screen and in the printed result.

Example: Skagit County, one person, $65,500 of income, $6,000 of rental income, no medical costs. The $7,500 standard deduction is larger than the $6,000 itemized total, so combined disposable income is $58,000, not $52,000.

## Version history

**v3.1 (December 2026, current).** Same address as v3. No change to any calculation: 429 boundary households (every county, at and one dollar either side of each threshold and the 5 percent buffer) and 31 hand built households give identical results before and after.
- Fonts are embedded in the file. The page and the printed result now make no outside requests (they loaded Google Fonts before).
- Keyboard: the county list keeps focus when a county is chosen, so arrow keys and typing a county name work. Screen reader users hear a short summary of the county's limits instead. Arrowing through a group of answers no longer scrolls the page away from the answer in focus. "Start over" returns focus to the county list.
- A typed minus sign is accepted and the amount counts as $0, with a note under the field. Before, the minus was silently dropped, so a loss typed as "-5000" was counted as $5,000 of income.
- When every question is answered but income adds up to $0, the tool says so instead of showing nothing.
- A "may not qualify" result stays on screen when the county is changed.
- Printed result: has the AI and "not an official determination" sentence and the version number; a screening that ended at the age or residence question prints only what was answered.
- Citations corrected: threshold percentages to RCW 84.36.383(8) to (10), qualifications to RCW 84.36.381(3), the rental deduction to RCW 84.36.383(2)(n). The capital gains hint now matches WAC 458-16A-100(13)(a).
- County links: Columbia and Jefferson now go to the assessor's pages rather than the county home page, Ferry goes to the county's Tax Relief page rather than a form PDF, and two "applications open November 2026" lines were removed because the month has passed.
- The forms note now reflects DOR's December 2026 revisions of Forms 64 0002 and 63 0036.
- Contrast and screen reader labels tightened; the income marker no longer runs off a 360 px screen.

**v3.** Incorporates San Juan County feedback on top of all earlier rounds.
- Rental income deduction treated as one of the itemized deductions under RCW 84.36.383(2)(n), following the Department of Revenue. It competes with the standard deduction and is capped at $6,000. Versions 1 and 2 did not cap it and did not fall back to the standard deduction when the standard deduction was larger.
- Documents list grouped by category in the printed result, with empty categories filtered out.
- Citations refined: the 40 percent veteran threshold attributed to EHB 1106 (2025).
- Accessibility: semantic headings, focus management, debounced screen reader announcements, WCAG AA contrast.
- Disability language matched to DOR policy; capital gains loss add back called out; new construction caveat on the value freeze; trust documents as their own line.
- Running total panel drops to static positioning at narrow widths and high zoom so it does not cover inputs (San Juan feedback).
- After Grays Harbor feedback (November 2026), the result states which deduction was applied and why.
- After Grant County feedback (November 2026), a county can show its levels as 1, 2, 3 instead of A, B, C.
- County link table added: each county's exemption or assessor page, phone, and application opening note.

**v2 (retired December 2026).** First full guided release: 2026 versus 2027 comparison, A/B/C levels paired with DOR Threshold 1/2/3 terms, income spectrum, a 5 percent buffer "please call" branch just over Level C, tailored documents list, click to reveal RCW citations, printable result. Its address now shows an out of date notice.

**v1 (retired December 2026).** Original release with simpler presentation. Its eligibility logic was not the same as v3: it had no 5 percent buffer, no cap on the rental deduction, and a deferral message that did not check deferral eligibility. Its address now shows an out of date notice.

Why v1 and v2 were retired rather than left running: for the same household they could return a different level than v3. The pages stay at their addresses because counties may link to them or show them in a frame. They do not redirect on their own; the visitor sees the notice and a link that opens the current tool in the full window.

## Annual maintenance

Everything is in one file, `v3/index.html`. Search for the names in `code font` below; line numbers move, names do not.

### What changes when

- **Thresholds are set for three years.** The current table is for tax years 2027 to 2029. Under RCW 84.36.385(8) the Department of Revenue publishes updated thresholds by March 1 every third year, so the next publication is due by March 1, 2029, and DOR's June 10, 2026 notice says the next adjustment is for tax year 2030. For the 2028 and 2029 tax years the threshold table should not change. Still do step 1 each year in case of a correction.
- **Everything tied to the calendar changes every year:** the year wording, the county links and opening notes, the state levy sentence, and the forms note.

### Steps

1. **Check thresholds against DOR.** Source: [DOR income thresholds](https://dor.wa.gov/taxes-rates/property-tax/senior-citizens-and-people-disabilities-exemption-and-deferred-income-thresholds). The 2027 to 2029 figures are on a web page linked from there, not a PDF; older sets are PDFs. Compare all 39 counties, four numbers each (thresholds 1, 2, 3 and the deferral threshold), against `THRESHOLDS`. The prior period is in `THRESHOLDS_2026` and feeds the "2026 limit" column. When DOR publishes a new three year set, the old `THRESHOLDS` becomes the comparison table and both names and labels need to change. The `def` (deferral) values are stored but the tool does not use them.
2. **Update the year wording.** The years are typed into the text, not driven by one setting. About 100 lines mention 2026 or 2027. Search for each of these and read every hit: `December 31, 2026`, `2026 income`, `calendar year 2026`, `2027 taxes`, `tax year 2027`, `for 2027`, `in 2027`, `2026 limit`, `2027 limit`, `2026 vs. 2027`, `2026 (current`, `2027 (new`, `New for 2027`, `Key 2027 change`, `2027 Update`, `2027 thresholds`, `2027 to 2029`. They appear in the page text, the result text, the print builder (`buildPrintView`), and the page description at the top of the file.
3. **Decide what to do with the 2026 versus 2027 comparison.** The threshold panel, the comparison table (`buildComparisonTable`), and the "new for 2027" callouts explain a law change. After the first year they are history, not news. This is a judgment for the maintainer: keep, shorten, or remove.
4. **Fix the state school levy sentence.** The page says the State School Levy is $2.075355 per $1,000 for 2027. That rate is fixed for 2027 only (RCW 84.52.065(2)(a)). For 2028 and after the limits of chapter 84.55 RCW apply (RCW 84.52.065(2)(b)), so the rate will differ. Replace the figure with the certified rate for the year or remove it. Search for `2.075355`.
5. **Recheck the fixed dollar figures in statute:** $7,500 standard deduction (RCW 84.36.383(14)), $6,000 rental cap (RCW 84.36.383(2)(n)), $80,000 or 80 percent and $70,000 or 45 percent up to $200,000 (RCW 84.36.381(5)), the 40 percent veteran evaluation and age 61 and 57 (RCW 84.36.381(3)), and the 5 percent "close, please call" buffer (a tool choice, not law). In code: `computeCDI`, `getBenefits`, `buildComparisonTable`, `showResult`.
6. **Recheck every citation** in the "View statutory authority" panels and in the table above for amendments in the last session.
7. **Refresh county links.** `COUNTY_LINKS` holds each county's page, phone, and opening note. Open all 39 links. Prefer the county's exemption page over its home page. Confirm each phone number on the county's own page. Remove any opening note whose month has passed, and ask counties for new ones. A county with no link falls back to the DOR county contacts page.
8. **Check the DOR forms.** Open Form 64 0002 and Form 63 0036 from the [DOR property tax forms page](https://dor.wa.gov/forms-publications/forms-subject/property-tax-forms), read the revision date in the corner, and update the forms note (search for `dor-panel-note`). Check that the guided calculator lines (`INCOME_LINES`, `DEDUCTION_LINES`) still match the worksheet.
9. **County level names.** `COUNTY_LEVEL_STYLE` lists counties that show levels as 1, 2, 3. Add or remove counties on request.
10. **Run the tests below**, on the live version and on the change, and explain every difference.
11. **Release.** Bump the version text in the footer and the print footer (search for `Version 3.1` and `version 3.1`). Update this page, `README.md`, `docs/README.md`, `skagit/index.html`, and `CHANGELOG.md`. A change that alters the questions or the logic gets a new folder (`v4/`) and the old one stays up with a notice; a data or wording refresh is done in place.

### Tests, with expected results

Run each in a browser. Figures are for the 2027 to 2029 thresholds (Skagit $58,000 / $68,000 / $78,000; Grant $46,000 / $53,000 / $61,000). "Income" is the quick estimate income field unless stated.

| # | Entries | Expected |
|---|---|---|
| 1 | Skagit, age 61, owner, just me, income 65,500 | Disposable income $58,000, Level A |
| 2 | Same, income 65,501 | $58,001, Level B |
| 3 | Same as 1, plus rental 6,000 | $58,000, Level A; note says the $7,500 standard deduction was used |
| 4 | Skagit, just me, income 70,000, medical 6,001, rental 6,000 | $57,999, Level A; itemized $12,001 used |
| 5 | Skagit, me and a spouse, income 93,000, medical 8,000, rental 6,000 | $78,000, Level C; standard $15,000 used |
| 6 | Skagit, just me, guided, itemize: Social Security 80,001, nursing home 4,001, rental 12,000 | $70,000, Level C (rental capped at $6,000) |
| 7 | Grant, just me, income 71,550 | $64,050, "You're close", levels shown as 1, 2, 3 |
| 8 | Grant, just me, income 71,551 | $64,051, "You may not qualify" |
| 9 | Skagit, disabled veteran, just me, income 75,500 | $68,000, Level B |
| 10 | Skagit, disability, me and a spouse, income 93,000 | $78,000, Level C |
| 11 | Skagit, "No, none of the above" | "You may not qualify based on age or disability status"; stays on screen when the county is changed |
| 12 | Skagit, age 57 surviving spouse, residence "No" | "The residence must be your principal place of residence" |
| 13 | All questions answered, income 0 | No result; a note says income adds up to $0 |
| 14 | Income typed as -5000 | Field keeps -5000, counted as $0, note under the field |

Also check each year:
- Open the browser's network panel, load the page, and open the result document. There should be no request to any other site.
- Keyboard only: Tab to the county list, press the down arrow four times (it should reach Chelan and stay in the list), finish a screening, press "Start over" (focus returns to the county list).
- At 360 px wide the page does not scroll sideways in any result state.
- The printed result shows the version number and the AI sentence, and has no dashes used as placeholders.

A fuller automated sweep (all 39 counties at every threshold edge, 429 households, plus a threshold table comparison against DOR) was run for the December 2026 audit with an independent calculator written from the statute. It is not in the repository; the method is described in `CHANGELOG.md`.

### Known limits

- Income with cents can display a rounded figure that looks equal to a threshold while the level is decided on the unrounded figure (for example $58,000.49 shows as $58,000 but is Level B).
- The quick estimate does not ask about every itemized deduction; the guided calculator covers more.
- The county pages the tool links to are the counties' own, and some still show prior year figures.

## Acknowledgments

Feedback from Whatcom (most consistently, Falon Hoven), Thurston (Steven Drew, JJ), Spokane (Tom, Jess), Pierce, Skamania (Gabe), Yakima, San Juan (Melanie Correll, Annie Minich, Megen), Grays Harbor (Dan Lindgren), and Grant. Initial inspiration from a draft DOR flyer prepared by Thurston County.
