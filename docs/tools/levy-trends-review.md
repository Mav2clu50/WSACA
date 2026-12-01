# Tax District Levy Trends: review findings and improvement list

Started December 1, 2026. This is the single running list for the review of `skagit/levytrends/index.html`. It follows the process used for the Sales Ratio Analysis Tool v1.4. Group 1 was fixed on December 1, 2026, except the two items the Assessor held (A3 and B7). Group 2 was fixed the same day, except the points listed as held under Group 2 results. Group 3 is untouched. Each item says what was found, the evidence, and whether fixing it moves a number.

The review was done with an AI assistant (Claude) under the direction of the Skagit County Assessor. Every claim below comes from a test that was run or a source that was read, not from reading the code alone.

Status key: OPEN, DECISION (needs the Assessor's call), NEEDS RECORDS (needs the levy officer), DONE.

## What was checked, and the result

| Check | Result |
| --- | --- |
| Live site against the repository | Identical file |
| Page renders | 3,998 view combinations at 1280 px and again at 390 px: every district, measure, starting year, inflation measure, county year and unit, and all 107 levy codes. No script errors, no broken output (NaN, undefined), no sideways page scroll. Also no overflow at 320 px |
| Outside requests, cookies, storage | None. The page loads nothing from another site and stores nothing |
| Privacy of typed values | Assessed values typed in never appeared in the address bar, a copied link, browser storage, or the page title. A link that tries to pass a value (`&av=500000`) is ignored. Values are gone after a reload |
| Hostile links | 8 crafted addresses (script tags, `__proto__`, bad years). All ignored safely |
| Shared links | 4,305 views saved to a link and reopened. All reproduce except one defect (item B1) |
| Accessibility scan (axe, WCAG 2.0, 2.1, 2.2 A and AA, plus best practice) | 0 violations on 6 views at desktop and phone size |
| Keyboard | Every stop has a visible focus ring. Chart arrow keys, Enter on a diamond, and the screen reader announcement all work |
| District figures against the certified sheets | 2,851 of 2,893 rate, levy, and value figures found on that year's sheet as printed. The other 42 are explained below (sums of printed lines, one known sheet correction, one new error) |
| Levy code rates against the sheets | All 1,727 code and year rates agree with the sheets, apart from two I could not read clearly on a scan (see "Not tested") |
| Special assessment lines | Every line value for all 17 years found on its sheet. Lines add to each year's total |
| County totals, shares, per resident, 2026 dollars | Recomputed independently in Python. All 714 cells of the Every Year at a Glance table agree in all three units, plus the headline card for 9 year pairs |
| Population | All 170 values match the OFM April 1 files exactly (intercensal 2010 to 2020, postcensal 2020 to 2026) |
| IPD | All 16 values match the table in WAC 458-30-590 |
| CPI | Each year 2010 to 2025 equals the simple mean of the published bimonthly Seattle values. 2026 is out of date (item A2). Checked through search extracts of BLS pages, not a direct download |
| Statutes and bills | Every RCW cited exists and is on point. EHB 2242 (c 13, Laws of 2017 3rd sp. sess.), ESSB 6614 (c 295, Laws of 2018), ESSB 5313 (c 410, Laws of 2019) all link to the right bill |

## Is any rate sheet incomplete?

No year is missing a page. Three things you should know about the public copies:

- **2014 is complete.** It is small because it was made with Acrobat Distiller and compresses well. Two pages, same content as its neighbors, and 175 of 178 figures matched (the other three are rounding and a sum).
- **2023 is a scanned image with no text in it.** It cannot be searched, copied from, or read by a screen reader. I read it with text recognition and checked the doubtful figures by eye.
- **2026 has stale text hidden under the visible levy code table.** What you see is correct. But the file's text layer still carries nine retired codes (1130, 1810, 1815, 2170 and others) under the new ones, so searching or copying from the PDF pairs codes with the wrong rates. Example: the hidden text reads "1130 7.6818" where the page shows 1135. The same sheet's heading reads "2025 CONSOLIDATED LEVY RATES" where every other year uses the tax year.

I read the public copies the tool links to. I could not reach the folder on your computer, so I have not compared your local copies with the public ones.

## Where you are wrong, or the notes are

1. **"An update touches seven things and nothing else."** Not so. After all seven steps, 61 district summaries still say "Across 2010-2026" with 2026 dollar figures written into the sentence, and 11 fixed passages (question buttons, glossary, how to, footer) still name 2026 or 2010 (item S2).
2. **"Every figure comes from the certified rate sheet."** Nearly. Where a district has several lines, the tool carries the sum of the printed lines, and in at least five places the sheet's own printed TOTAL disagrees with its lines (item B8). That is a sound rule, but it is not written down anywhere, and it is not applied to 2010.
3. **"Fork it, replace the data, structure carries over unchanged."** This undersells the work for another county (see the adoption section).
4. **The 2014 sheet is not the problem file.** 2023 and 2026 are.

## Group 1: fix before the next push

### Changes that move a number

**A1. City of Anacortes 2023 assessed value is off by one digit.** DONE.
Sheet: $5,758,**2**66,074. Tool: 5,758,**0**66,074. Read by eye on the scan. Effect on the page: none visible at the precision shown ($5.76B). Fix anyway.

**A2. The 2026 CPI figure is seven months out of date.** DONE. Now 378.314, five values through October. Revisit when December posts.
The tool carries 374.605, the mean of February and April 2026. BLS has since published June, August, and October (380.849, 381.123, 380.386). The mean of the five is 378.314. Every "2026 dollars" and "after inflation" figure that ends in 2026 is understated by about 1.0 percent. Example: the county total reads "up 21 percent after inflation" since 2010 and would read about 20 percent. The footer sentence "2026 uses values through April 2026" changes too. Your call: update now, or wait for December and update once. I recommend now, with a second touch when December posts.

**A3. Three school districts' 2010 figures do not agree with the 2010 levy code rates.** NEEDS RECORDS. Held. The open question is now written into the runbook.
For every 2010 levy code in these districts, the certified code rate is higher than the district lines by the same amount: Mount Vernon SD 320 by $0.3608, La Conner SD 311 by $0.4270, Darrington SD 330 by $0.5161 (37 codes, exactly the list `tcaCheck()` reports). A constant gap per district points to a levy line missing from the 2010 sheet's school block, not a typing error. La Conner's printed 2010 TOTAL ($3.8913, $2,310,433) also disagrees with its own two printed lines ($3.0829, $2,641,766).
Why it matters: 2010 is the default starting year. If those rates are short, the 2010 county total is short by about $1.55 million (1.0 percent), the growth of those three districts since 2010 is overstated, and the headline "Doubled from $161.5 million" (it is +100.1 percent) would become "Up 98 percent." This needs the 2010 levy certifications. Until then the tool should say so on those three districts, as it already does on the levy code view.

### Fixes

**B1. A shared My property link drops a 2010 comparison year.** DONE.
For the 37 codes above, the view opens on 2011 by default. If a reader picks 2010 and copies the link, `base=2010` is left out and the person who opens it sees 2011. 37 of 536 levy code links tested.

**B2. Printing is broken.** DONE, with one limit noted under Group 1 results.
The page has no print rules at all. Printed to Letter: the chart is cut off at 2022, the year table at 2019, selected buttons print as if disabled, and the question buttons, message, and copy link buttons all print. Front counter staff cannot hand anyone a clean page.

**B3. Veterans Relief: three explanations give the wrong reason.** DONE.
2011, 2012, and 2023 say the change "reflects a county budget decision." In those years the rate sat at the statutory floor of 1.125 cents per $1,000 (RCW 73.08.080(1)(a); sheet rates .0112 to .0113). At the floor the dollars follow assessed value. In 2023 the amount rose 19 percent because county value rose 19 percent, with the rate unchanged.

**B4. "Veterans" are not exempt from the lid lifts; disabled veterans are.** DONE. That one sentence only; the rest of those explanations is held under B7.
Mount Vernon 2026 and Sedro-Woolley 2024 say "Qualifying seniors, veterans, and people with disabilities are exempt." RCW 84.36.381 covers seniors, people retired because of disability, and veterans with a qualifying service connected disability. A healthy 40 year old veteran reading this would expect an exemption that does not exist.

**B5. Fire District 3, 2024: the title and the text disagree.** DONE. The title now reads "annual escalator step."
Title: "4.5% CPI step." Text: "about 3.6%." The rate moved 3.6 percent ($0.79 to $0.8187).

**B6. Upper Skagit Library 2017 is listed as "Not yet explained" (+44.2 percent), and the tool already knows why.** DONE.
The note on levy code 0910 says the Town of Concrete joined the library district for 2017 taxes. The district's own timeline does not carry it.

**B7. Wording that reads as taking a side.** DECISION. Held.
Your message says the tool is "not a report card." Four explanations give the proponents' argument for a ballot measure and nothing else:
- Anacortes 2024: "The city's case to voters: fire call volume had grown 60%..., no rescue could begin..., the city had never asked voters for a lid lift."
- Mount Vernon 2026: "the department's first expansion in over 30 years... By spring 2026 the city had hired six firefighters and sworn in its 47th officer."
- Sedro-Woolley 2020 and 2024: "The campaign's case..." and "a rescue could wait 7 to 12 minutes."

These are attributed, which helps, but a reader who voted no will see advocacy on an Assessor's page. One other line leans the opposite way: Fire District 8, "has since attempted two successive lid lift renewals; both failed." Suggested rule: say what the measure did, the vote, the rate, the dollars, and what it funds. Leave the argument to the voters' pamphlet and link it. Your wording stays one click away in the change history, and I will not touch these without your say.
Also: Mount Vernon 2026 says code 0930 "carries the highest combined rate in the county." It is tied with 0934, as the My property view itself says.

**B8. Write down the rule for totals, and list the sheet's own errors.** DONE, in the runbook in the tool file and in `levy-trends.md`.
The tool carries the sum of printed lines. These printed TOTALS on the sheets are wrong or stale, and the tool is right to differ: Hospital 2, 2012 (prints $3,100,526.49; lines add to $3,127,025). Darrington SD, 2013 (prints the 2012 total, $142,483.96; lines add to $167,153.20). Port of Skagit, 2025 (prints $4,995,788; lines add to $4,995,932). About ten more differ in the fourth decimal of the rate (Fire 9 2018, Port 2 2019, 2023, 2025, 2026, Hospital 2 2020, 2024). The 2010 La Conner line is the one place the tool carries the printed total instead (see A3). Only the Fidalgo 2010 correction is documented today.
Also correct the runbook sentence in item 1 above.

## Group 1 results (December 1, 2026)

### Changes that move a number

| Change | Before | After |
| --- | --- | --- |
| CPI for 2026 | 374.605 (February and April) | 378.314 (February through October) |
| County total since 2010, after inflation | up 21% | up 20% |
| County total since 2010, per resident after inflation | up 4.6% | up 3.6% |
| Current Expense since 2010, after inflation | down 13.9% | down 14.8% |
| Seattle prices 2010 to 2026 | up 65.2% | up 66.8% |
| City of Anacortes 2023 assessed value | $5,758,066,074 | $5,758,266,074 (no change at the precision shown) |

Every other figure in 2026 dollars or "after inflation" that ends in 2026 is lower by about 1.0 percent of the amount. Nothing else moved. Certified rates, levies, shares, and levy code rates are unchanged.

### Fixes

- Shared My property links keep the comparison year whenever it differs from the one the view would pick by itself. Retest: 0 of 536 levy code links fail (was 37).
- Print styles added. A printout carries the heading, the current view, its chart and tables, the source notes, and a line with the date and the address of the view. Controls, question buttons, and help panels are left off. The page prints wide (landscape) so seventeen year columns fit. Checked by rendering to PDF: the chart and year tables now run 2010 through 2026.
- Veterans Relief 2011, 2012, and 2023 now say the levy was at the statutory minimum rate and followed assessed value. Summary updated to match.
- "Disabled veterans," with the RCW 84.36.381 citation, in the Mount Vernon 2026 and Sedro-Woolley 2024 explanations.
- Fire District 3, 2024 title corrected.
- Upper Skagit Library 2017 explanation added from the certified sheets (district value rose from $341.9 million to $510.4 million when the Town of Concrete joined). "Not yet explained" years: 18, was 19.
- Runbook corrected: the "seven things and nothing else" claim, a new note on district totals listing the sheet's stale totals, and the open 2010 question. Footer reads "Last updated December 2026."

### Retest after the changes

| Check | Result |
| --- | --- |
| 3,998 view combinations at desktop and phone width | No errors, no broken output, no sideways scroll |
| Accessibility scan, 6 views at 2 sizes | 0 violations |
| Typed values in the address bar, links, or storage | None |
| Shared links, 4,305 views | All reproduce |
| Hostile links | All ignored |
| Per resident table against an independent calculation with the new CPI | Agrees in every year |
| Keyboard walk | Unchanged; every stop has a focus ring |

The privacy, shared link, and keyboard runs were made before two last print only style adjustments. The render sweep and the accessibility scan were repeated after them.

### Known limits of these fixes

- The full special assessment table (43 lines by 17 years, inside a closed panel) still runs about a quarter past the right edge of a printed page.
- Explanations print as they are on screen. Open the ones you want before printing.
- The 2026 CPI values came from search extracts of BLS releases, and one extract called October 2026 preliminary.
- Print was checked as PDF from Chrome only.
- `CHANGELOG.md` lives on the unmerged sales ratio v1.4 branch, so the levy trends entry will be written when the pull request is opened.

## Group 2: fix soon

**S1. A January update would break the default view.** DONE.
Simulated: add tax year 2027 from the new sheet before the 2027 CPI and OFM population exist. The Whole County view shows 281 "NaN" values. The first 2027 CPI value posts in March and OFM's April 1 figure posts at the end of June, but the sheet is certified in winter. The tool needs a stated rule (carry the last published CPI and population forward, and say so on the page), and the runbook needs to say when each input becomes available.

**S2. Year text that the update does not reach.** DONE in part. Fixed passages now follow the data; the 61 summaries are still hand written and now have a check.
61 summaries with written figures ("rose from $21.3 million to $30.3 million"), 11 fixed passages, the footer's "Last updated" and CPI sentences, the page description, and question buttons that name 2010 and 2026. Either compute them from the data or add them to the runbook as a checklist.

**S3. Legal currency for the next tax year.** DONE for 2026 wording; the 2027 items are now a runbook note. No change to 2026 figures.
- The levy limit bills: "Bills in the 2025 Legislature... did not pass" is still true. HB 1334 and SB 5798 were carried into 2026 and did not pass there either. Say "2025 and 2026."
- 2026 c 163 rewrote RCW 84.52.065: the state school levy rate is fixed at $2.075355 for taxes collected in 2027, with chapter 84.55 limits from 2028. It also amended RCW 84.36.381 for 2027. This will be a marked event on next year's State School line and needs a new bill entry.
- 2026 c 221 (taxes collected in 2027 and after) amended RCW 84.55.005, 84.52.043, and the veterans and mental health levy statutes. RCW 73.08.080 now lets the county impose the veterans levy as a separate levy with its own limit factor. The Veterans Relief and Mental Health summaries will need a second look.
- 2026 c 260 amends RCW 84.55.010 for taxes collected in 2028 and after.
I read the current RCW text for these, not the bills themselves.

**S4. Smaller wording and citation points.** DONE for four of seven; three held for your call (see results).
- School events from 2023 on are titled "M&O" but describe EP&O levies. M&O ended with EHB 2242.
- ESSB 5313 is described as raising the cap "from $1.50 to $2.50 per $1,000." It also kept a per student limit; the cap is the lesser of the two.
- Concrete 2012 says the 1 percent limit "compounded from the reduced amount." RCW 84.55.092 protects that capacity, and the tool's own 2014 and 2016 entries show Concrete using it.
- Landowner Contingency Forest Fire is under RCW 76.04.630, not 76.04.610.
- Conservation Futures cites chapter 84.34; the levy is RCW 84.34.230.
- The hospital is "Island Hospital" in one place and "Island Health" in another.
- Concrete and Hamilton are towns (OFM and the tool's own summaries say so) but appear as "City of." The ids must not change; the display names could.

**S5. Phone layout of the Whole County bars.** DONE.
At 390 px the name column is so narrow that "County government" and its description wrap to twelve lines.

**S6. Nineteen years still read "Not yet explained."** NEEDS RECORDS.
Largest: Port of Skagit 2012 (+46.7%), Fire 10 2023 (+18.0%), Fire 12 2020 (+14.1%), Port of Skagit 2020 (+13.8%), Hospital 1 2021 (+13.2%) and 2013 (−12.5%), Fire 4 2017 (+12.2%). The tool is honest about these. The list is here so it can shrink.

**S7. Things to pass to whoever posts the rate sheets.** OPEN.
The 2023 image only PDF, and the 2026 hidden text and heading (see above). Neither is a tool defect, but the tool sends the public to both files as "the official record."

**S8. CPI method note.** DONE. Your method kept, one clause added to the footer.
The tool averages the published bimonthly values. BLS publishes its own annual average, which runs lower (by 0.05 to 1.3 index points, at most 0.4 percent, in 2021). The footer discloses your method. I would keep yours and add one clause saying it differs slightly from the BLS annual average.

## Group 2 results (December 1, 2026)

No change in this group moves a number.

### Fixes

- **Winter update.** A tax year with no CPI or population yet now borrows the last published value, and the page says so under the Whole County bars and in the footer. "YYYY dollars" stays on the last year that has a published CPI. Simulated 2027 update with the sheet only: 0 broken values (was 281).
- **Year text.** The intro, three question buttons, and seven glossary and how to passages now take their years from the data. A new console check, `summaryCheck()`, lists every district summary that does not yet name the new tax year (61 in the simulation, as expected).
- **Runbook.** New sections: when each input becomes available, the written text check, and a note for the tax year 2027 update covering 2026 c 163, c 221, and c 260.
- **Levy limit bills.** Glossary and chart caption now say "2025 and 2026 Legislatures." HB 1334 and SB 5798 did not pass in either session.
- **Wording.** Six school event titles say EP&O where they said M&O. The ESSB 5313 explanation adds "or $2,500 per student if that is less" (8 places). Landowner contingency now cites RCW 76.04.630. Conservation Futures cites RCW 84.34.230.
- **Phone layout.** Under 640 px each Whole County line stacks: name, bar, figures. No more twelve line wraps.
- **CPI footnote.** Adds that the simple average of bimonthly values differs slightly from the annual average BLS publishes.
- **Adoption notes** in `levy-trends.md` now list what is tied to Skagit County.

### Held for your call (your wording, left as it was)

- **Concrete 2012**, sourced to you: "The 1% growth limit then compounded from the reduced amount." RCW 84.55.092 protects unused capacity, and the 2014 and 2016 entries show Concrete using banked capacity. I think the sentence needs a clause, but you confirmed the original and may know something the sheets do not show.
- **"Island Hospital" and "Island Health"** both appear.
- **"City of Concrete" and "City of Hamilton"** follow the rate sheet. Both are towns.

### Retest after the changes

| Check | Result |
| --- | --- |
| 3,998 view combinations at desktop and phone width | No errors, no broken output, no sideways scroll |
| Accessibility scan, 6 views at 2 sizes | 0 violations |
| Typed values in the address bar, links, or storage | None |
| Shared links, 4,305 views | All reproduce |
| Hostile links | All ignored |
| Per resident table against an independent calculation | Agrees in every year; county total unchanged at $323.06M |
| Keyboard walk, 320 px width | Unchanged |
| Tax year 2027 simulation, four stages | No broken values at any stage |

### Not tested in this group

- The carry forward note with real 2027 data. It was tested with 2026 figures copied forward.
- Print after the phone layout change. The change applies only under 640 px on screen.
- The 2026 session laws themselves. The runbook note is from the current RCW text.

## Group 3: larger additions

- **L1. Separate the data from the page.** One county config block (name, seal, contact, colors, groups, questions) and data loaded from a plain table, with a small script that builds it from a spreadsheet. This is what makes adoption by another county realistic.
- **L2. Keep the checks.** Put the checks run in this review into a `validation` folder, as with the sales ratio tool, so each annual update is tested the same way.
- **L3. A print view** and a one page handout per levy code for the front counter.
- **L4. Download the data** behind any view as a CSV.
- **L5. A visible corrections log and a version number**, with entries in `CHANGELOG.md`.
- **L6. Show a district's separate lines** (enrichment, bond, capital, EMS) where the sheet prints them.

## Walking the runbook for tax year 2027

Simulated in the browser with 2027 data copied forward.

| Stage | Result |
| --- | --- |
| Sheet only (YEARS and DISTRICTS) | Whole County view: 281 NaN. Other views render |
| Plus levy codes, SA lines, IPD | Same 281 NaN |
| All seven steps | Renders clean. 61 summaries and 11 fixed passages still say 2026 |

Other places it would catch a person: 107 levy code lists and 43 special assessment rows each need one value added by hand in the right position, with nothing to tell you if you slip a column except `tcaCheck()`; the 155,000 character data line is hard to edit safely; the legal changes in S3 arrive with this update.

## Another county adopting it

What the notes say to change: seal, colors, contact, Property Search link. What I found tied to Skagit: 63 district ids used by name in colors, defaults, question buttons, county groups, population keys, joint district notes, and plain names; the Assessor's photo and message; group descriptions ("Port of Anacortes and Port of Skagit," "Medic One"); the Seattle CPI (no local CPI exists for most of the state); four digit levy codes; the special assessment groups; sharing tags with fixed addresses; and source lines naming Skagit staff. A county would need a developer for several days. L1 is the fix.

## Not tested

- The PDFs on your computer. I used the public copies. Connect the folder and I will compare them.
- A real screen reader (NVDA, VoiceOver, JAWS). The scan and keyboard tests are not a substitute.
- Safari, Firefox, Edge, or a real phone. Everything ran in Chrome, including the phone sizes.
- A physical printer.
- Whether the levy code district lists match the PACS report. I confirmed only that they add to the certified rates.
- The facts inside the ballot measure explanations (vote shares, dollar amounts, staffing counts) and anything marked "Confirmed by Assessor's Office."
- The two outside links on older addresses: the 2019 voters' pamphlet on skagitcounty.net and the Ninth Circuit opinion.
- Two levy code rates I could not read cleanly: code 3865 for 2023 and code 2780 for 2024. Both sheets are scans.
- BLS data by direct download. BLS blocks this environment, so the CPI check used search extracts. The BLS annual averages for 2020 and 2022 were not retrieved.
- The `TCA_TOP` value shares.
