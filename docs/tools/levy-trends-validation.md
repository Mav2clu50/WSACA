# Tax District Levy Trends: validation record and lessons

December 1, 2026. This is the record of how the tool was reviewed, what was found, what changed, how the changes were tested, and what the process taught us. It is written so that a county adopting the tool, or a reader who doubts a number, can see what the tool was checked against and what it was not.

The review and the code changes were done with an AI assistant (Claude) working under the direction of the Skagit County Assessor. Every claim below comes from a test that was run or a source that was read, not from reading the code alone.

The item by item list, with what is still open, is [levy-trends-review.md](levy-trends-review.md).

## How the review was done

1. **Read the code.** All of it, before changing anything.
2. **Run the real page.** A headless Chrome browser drove the actual file at desktop width (1280 px) and phone width (390 px), and at 320 px for overflow.
3. **Check the data against the source.** The 17 certified rate sheets were downloaded from the addresses the tool links to. Every embedded rate, levy, and value was looked up on its own year's sheet. The 2023 sheet is a scan, so it was read with text recognition and the doubtful figures were checked by eye.
4. **Recompute every derived figure independently**, in Python, from the embedded data: county totals, shares, per resident, 2026 dollars, the countywide average rate, the IPD index.
5. **Check the outside series at the source.** OFM population files, the WAC 458-30-590 inflation table, BLS releases.
6. **Read the law.** The current RCW text for every citation, and the bill pages for every bill.
7. **Audit accessibility** with axe (WCAG 2.0, 2.1, 2.2 A and AA) and a keyboard walk.
8. **Walk the annual update** by simulating tax year 2027 at four stages of the runbook.

## What held up

- 2,851 of 2,893 district figures appear on their sheet exactly as printed. The other 42 are sums of printed lines, one documented sheet correction (Fidalgo 2010), and one keying error.
- All 1,727 levy code rates agree with the sheets, except two on scanned sheets that could not be read cleanly (3865 in 2023, 2780 in 2024).
- Every special assessment line for 17 years is on its sheet, and the lines add to each year's total.
- All 714 cells of the Every Year at a Glance table, in dollars, shares, and per resident, matched the independent calculation, as did the headline card for 9 year pairs.
- All 170 population values match OFM. All 16 IPD values match WAC 458-30-590.
- Each year's CPI from 2010 to 2025 equals the simple mean of the published bimonthly Seattle values.
- An assessed value typed into the page never reached the address bar, a copied link, storage, or the page title.
- The page makes no outside request and stores nothing.
- Eight hostile addresses were ignored safely.
- 0 accessibility violations on six views at two sizes. Every keyboard stop has a visible focus ring.
- Every cited RCW exists and is on point. EHB 2242, ESSB 6614, and ESSB 5313 link to the right bills.

## What was wrong

| Finding | Evidence |
| --- | --- |
| 2026 CPI was seven months old | 374.605 was the mean of February and April; five values were published, mean 378.314 |
| One valuation digit | City of Anacortes 2023: sheet $5,758,266,074, tool 5,758,066,074 |
| Three school districts' 2010 lines disagree with the 2010 levy code rates | Constant gap per district on 37 codes: Mount Vernon $0.3608, La Conner $0.4270, Darrington $0.5161. Still open |
| A shared link lost its comparison year | 37 of 536 levy code links |
| The page could not be printed | No print styles; chart cut at 2022, table at 2019 |
| A winter update would break the default view | Simulated 2027 with no CPI or population: 281 broken values |
| "Seven things and nothing else" | After all seven steps, 61 summaries and 11 passages still named 2026 |
| Veterans Relief explained as a budget decision in years it sat at the statutory floor | Rate 1.125 cents in 2011, 2012, 2023; in 2023 the amount rose 19 percent with county value |
| "Veterans" exempt from two lid lifts | RCW 84.36.381 covers disabled veterans |
| A known explanation missing from its district | Upper Skagit Library 2017, explained only on a levy code note |
| An undocumented rule for totals | The tool carries the sum of printed lines; the sheets' printed totals are stale or off in at least three places |
| Four explanations give only the proponents' case for a ballot measure | Anacortes 2024, Mount Vernon 2026, Sedro-Woolley 2020 and 2024. Still open, the Assessor's call |

## What changed, and the test result

Changes that move a number are listed first in [CHANGELOG.md](../../CHANGELOG.md). The full retest was run after group 1 and again after group 2.

| Check | After group 1 | After group 2 |
| --- | --- | --- |
| 3,998 view combinations at each of two widths | Clean | Clean |
| Accessibility scan, 12 runs | 0 violations | 0 violations |
| Typed values in address, links, storage | None | None |
| Shared links, 4,305 views | All reproduce (37 failed before) | All reproduce |
| Hostile links | All ignored | All ignored |
| Per resident table against independent calculation | Agrees with the new CPI | Agrees; total unchanged at $323.06M |
| Print to PDF | Chart and tables run 2010 to 2026 | Not rerun (no print change) |
| Tax year 2027 simulation | Not rerun | 0 broken values at all four stages (281 before) |

## What was not tested

- The rate sheet PDFs on the Assessor's computer. The public copies were used.
- A real screen reader. Safari, Firefox, Edge, or a physical phone. A physical printer.
- Whether the levy code district lists match the PACS report. They were confirmed only to add to the certified rates.
- The facts inside ballot measure explanations, and anything marked "Confirmed by Assessor's Office."
- Two outside links on older addresses (the 2019 voters' pamphlet and the Ninth Circuit opinion).
- BLS data by direct download. BLS blocked the test environment, so CPI values came from search extracts of BLS pages. One extract called October 2026 preliminary. BLS annual averages for 2020 and 2022 were not retrieved.
- The 2026 session laws themselves. The runbook note on tax year 2027 is from the current RCW text.
- The borrowed value note with real 2027 data.

## Known limits

- The 2010 starting point is uncertain by about 1 percent until the three school districts are resolved. The headline "Doubled from $161.5 million" sits at +100.1 percent and would read "Up 98 percent" if the gap is confirmed.
- 18 district years are still marked "Not yet explained."
- The full special assessment table runs past the right edge of a printed page.
- District summaries are hand written and must be rewritten each year. `summaryCheck()` lists the stale ones but cannot write them.
- The 2023 public rate sheet is an image with no text. The 2026 public sheet has retired levy codes hidden under its visible table, and its heading says 2025. The tool links to both as the official record.

## What we learned

**About the data**

1. **A certified sheet can disagree with itself.** Printed totals were stale in 2012 and 2013 and off by $144 in 2025. Adding up the lines is the right rule, but a rule nobody wrote down is one a future editor will undo.
2. **A constant gap is a clue.** The 2010 levy code rates missed by the same amount on every code in a school district. That pattern says a whole line is missing, not that a digit was mistyped.
3. **Check the file, not only the page.** The 2026 sheet looks right and reads wrong. Text copied from it pairs codes with the wrong rates.
4. **Two independent checks beat one careful one.** Looking up each figure on its sheet and testing rate times value against the levy caught different things.
5. **The smallest file was not the broken one.** Size said 2014. The evidence said 2023 and 2026.

**About explaining tax to the public**

6. **An explanation can be accurate and still take a side.** Quoting a campaign's case with attribution is true. On an Assessor's page it reads as endorsement to someone who voted no.
7. **"Budget decision" is a claim about motive.** At a statutory floor the amount is arithmetic. Say what the law did before saying what a board chose.
8. **One word can promise an exemption.** "Veterans" for "disabled veterans" would send people to the counter expecting relief that does not exist.
9. **The starting year carries the story.** A 1 percent doubt about 2010 decides whether the headline says "Doubled."

**About building and maintaining a tool like this**

10. **Simulate next year now.** The update had never been run in winter, so nobody had seen what happens before the CPI and population exist.
11. **"Nothing else" is a testable claim.** Count what still says the old year after the steps are done.
12. **An input can go stale without anyone touching the file.** The CPI note was true in May and wrong by December. Partial year figures need a date to revisit.
13. **A tool the counter cannot print is half a tool.** Nobody had printed it.
14. **Defaults and wording carry local knowledge.** Three points were left exactly as written because the Assessor confirmed the original or the rate sheet uses that name. They are listed, not changed.
15. **State what was not tested.** Public copies, one browser, no screen reader, no printer, CPI from extracts.

## For the next release

Rerun the same checks before any release that touches the data or the explanations, and add the results to this file's successor. Record every change that moves a number in `CHANGELOG.md`. Putting the check scripts in the repository is item L2 on the running list.
