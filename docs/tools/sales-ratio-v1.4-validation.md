# Sales Ratio Analysis Tool v1.4: validation record and lessons

November 30, 2026. This is the record of how v1.3 was reviewed, what was found, what changed in v1.4, how the changes were tested, and what the process taught us. It is written so that a county adopting the tool, or a reviewer at DOR, can see what the tool was checked against and what it was not.

The review and the code changes were done with an AI assistant (Claude) working under the direction of the Skagit County Assessor. Every statistical claim below comes from a test that was run, not from reading the code.

## How the review was done

1. **Read the code.** Parsing, statistics, time trend, modifier engine, secondary levers, and every report builder.
2. **Check the statistics independently.** The tool's own functions were run on a file and compared with a separate Python calculation (NumPy and SciPy).
3. **Plant answers.** Fictional sales files were generated with a known problem built in, such as a land table set 15 percent low, so the tool's answer could be compared with the truth. The generator is in `sales-ratio/validation/`.
4. **Repeat.** Each planted scenario was run on 12 or more independently generated files, because one file proves little.
5. **Run the real page.** Every test drove the actual page in a headless Chrome browser, including the reports, the downloads, and Pacific time.
6. **Audit accessibility** with axe (WCAG 2 A and AA) on desktop and phone sizes.

## What held up in v1.3

- Median, COD, PRD, PRB with HC3 standard errors, and Spearman matched independent Python to 10 or more digits.
- The median confidence interval equaled the tightest exact binomial interval at the sample sizes tested from 6 to 101. Correction, December 2026: this was not true at n = 95, where the v1.4 interval was one rank too narrow on each side. v1.4.1 computes the ranks exactly; see [sales-ratio-v1.4.1-validation.md](sales-ratio-v1.4.1-validation.md).
- Dollar signs, thousands separators, and timestamped dates parsed correctly.
- Hostile neighborhood names (markup, formulas, quotes, leading zeros, accents) were escaped correctly in every HTML report and in Excel.
- 60,000 sales analyzed in about 7 seconds.

## What was wrong in v1.3

| Finding | Evidence |
| --- | --- |
| Secondary levers missed a land table that dominated its neighborhoods | Table 20 percent low making up 60 percent of its neighborhoods' sales: found in 0 of 12 files |
| Lever factors were understated | Table 15 percent low at 30 percent share: recommended +14.1 percent against a true +17.6 percent |
| Levers flagged noise | Clean files: 5.5 false plat flags per file at COD 12, 28.9 at COD 20, 152 on a clean 60,000 sale file |
| The overlap contest between a land table and a plat was decided by rounding error | Contest scores were 0 and −1.8e−15 |
| COD intervals ran low in small samples | True COD 12: the "90 percent" interval covered it 76 percent of the time at 10 sales, 82 at 15, 87 at 30 |
| Duplicate rows were accepted | 300 repeated rows counted as 300 more sales with no warning |
| Report dates were one day early in Pacific time | A January 1, 2024 sale printed as December 31, 2023 |
| The public page could contradict the BOE packet | On a roll assessed at a flat 95 percent with ordinary noise in sale prices, the public page reported lower priced homes over assessed while PRD, PRB and Spearman were in range |
| The BOE packet gave Spearman an IAAO range | The standard sets none |
| Scoreboard and synopsis disagreed on VEI | A VEI of +13.6 percent read "acceptable" in one and "flags an issue" in the other |
| Accessibility | 24 unnamed dropdowns, 60 checkboxes named only by tooltip, 20 mouse only sortable headers, 82 contrast failures |

## What v1.4 does about each, and the test result

### Secondary levers

Same simulated files before and after. Twelve files per row.

| Planted problem | Correct fix | v1.3 | v1.4 |
| --- | --- | --- | --- |
| Nothing, COD 12 | No levers | 5.5 false flags per file | 0 flags in 12 files |
| Nothing, COD 20 | No levers | 28.9 false flags per file | 0 flags in 12 files |
| Nothing, 60,000 sales | No levers | 152 plats flagged | 0 flagged of 2,360 tested |
| Table 10 percent low, 30 percent share | +11.1% | Found 1 of 12 | Found 12 of 12, factor +10.8% |
| Table 15 percent low, 30 percent share | +17.6% | Found 8 of 12, factor +14.1% | Found 12 of 12, factor +17.3% |
| Table 15 percent low, 60 percent share | +17.6% | Found 0 of 12 | Found 11 of 12, factor +16.8% |
| Table 20 percent low, 60 percent share | +25.0% | Found 0 of 12 | Found 12 of 12, factor +24.2% |
| Table 25 percent low, 30 percent share | +33.3% | Factor +24.8% | Factor +32.9% |
| Table off in 1 of its 4 neighborhoods | Advisory, no table factor | Advisory 11 of 12 | Advisory 12 of 12, no table factor |
| Low plat inside a low table | Table factor, then plat | Table took every plat sale | Table found 11 of 12 at +34.5%; plat found 3 of 12 |

Small plats, with the review list counted:

| Plat 20 percent low | Flagged | Flagged or on the review list |
| --- | --- | --- |
| 5 sales | 19 of 64 (29%) | 46 of 64 (71%) |
| 8 sales | 43 of 62 (69%) | 55 of 62 (88%) |
| 12 sales | 45 of 55 (81%) | 52 of 55 (94%) |
| 5 sales, plat more uniform than its neighborhood (COD about 6) | 77 of 83 (93%) | 82 of 83 (98%) |

False alarms on clean files in v1.4: 0 of 30 mid sized files drew a false flag and 2 of 30 a false advisory; 3 of 40 small rural files (140 sales) drew a false flag and 1 of 40 a false advisory. The review list drew about 3 to 4 chance leads per hundred codes tested (4.0 per file at COD 12, 4.8 at COD 20, 68 of 2,330 on the 60,000 sale file).

The 90 percent interval on a lever's factor contained the true fix in 18 of 20 planted files.

### Intervals and tests

| Check | Result |
| --- | --- |
| COD interval coverage, target 90 percent, tool's own function | 89% at 10 sales, 88% at 15, 90% at 30, 90% at 60 |
| Core statistics against independent Python, 3 files | Agree to 13 decimal places, including the new PRB t p value and 90 percent interval |
| Default modifier results against v1.3 | Identical on the sample file |

### Other checks

| Check | Result |
| --- | --- |
| Saved configuration reloaded on the same file | Identical results |
| Land and improvement split, land planted 20 percent low, improvements correct | Recovered +24.3% on land and −0.6% on improvements |
| Duplicates | 287 repeats removed and reported on a 1,254 row file |
| Reports in Pacific time, 5 fictional counties | Dates correct; scoreboard, synopsis, BOE packet and public page agree |
| Accessibility audit | 0 violations on desktop and phone |
| Outside network requests | None |
| 60,000 sales | Analysis 8 seconds, levers 4 seconds, Excel with every sale 4 seconds and 14 MB |

## What was not tested

- Any real county file. Everything above is simulated. Before relying on v1.4, run one real file through v1.3 and v1.4 side by side.
- Edge, Safari, and Firefox. All testing was in Chrome.
- A physical printer. Reports were rendered to PDF by Chrome.
- The VEI grouping rules against the text of the IAAO 2025 standard.
- The target calibration tool and rail releases.

## Known limits of v1.4

- A plat on neither the flagged list nor the review list has not been cleared. With few sales the tool cannot tell.
- When a land table is off in one neighborhood, other tables in that neighborhood can draw an extra advisory.
- The neighborhood trend check is a warning. The time adjustment still applies one countywide rate.
- A flagged small plat's factor tends to run high, because the plats that clear the bar are the ones whose sales happened to land far out.

## What we learned

**About the statistics**

1. **Never benchmark a group against a figure that contains it.** The single biggest defect was comparing a land table with a neighborhood median that included the table's own sales. The more of the neighborhood the table covered, the more the problem hid itself. Compare with the rest.
2. **A fixed gap is not a test.** A 10 percent difference on five sales is unusual at a COD of 8 and routine at a COD of 20. Any threshold on a difference has to account for dispersion and sample size, which is what a significance test does.
3. **Many tests need a budget.** A county has thousands of plats. Testing each at 5 percent guarantees dozens of false flags. Controlling the false discovery rate fixed that, at a cost in sensitivity that had to be measured and then given back through a clearly labeled review list.
4. **Check a measure against what it can respond to.** COD does not change when every ratio in a group is multiplied by one number. The v1.3 contest between overlapping levers scored each by its COD improvement, which was always zero.
5. **Small samples understate their own dispersion.** The percentile bootstrap inherits that bias. Simulating coverage is the only way to know whether a "90 percent" interval is one.
6. **Sorting by sale price manufactures regressivity.** Sale price is the ratio's denominator. The IAAO value proxy exists for this reason, and the public page has to use the same basis as PRB and VEI or it will contradict them.
7. **Neighbors contaminate each other.** Next to a land table running 20 percent low, every other table in that neighborhood looks high. Take the strongest finding first, account for it, and measure the rest again.

**About building and reviewing a tool like this**

8. **Plant the answer.** Reading code found some defects. Files with a known problem built in found the ones that mattered, and gave numbers instead of opinions. This is the practice most worth keeping.
9. **One file proves nothing.** Several results looked fine or looked broken on a single file and reversed over twelve.
10. **Test where your users are.** The date bug only appears in a time zone west of Greenwich. Every Washington user was affected and a test run in UTC would never have shown it.
11. **Run the clean case.** A tool that finds problems has to be shown files with no problems. That is where the false flags and the false public fairness finding surfaced.
12. **Reports must agree with each other.** Three places stated a vertical equity verdict with three different rules. One function should own each verdict.
13. **Measure the cost of a fix.** Tightening the lever test removed the false flags and also dropped small plat detection from about 69 percent to about 30. That trade was only visible because both sides were measured, and it led directly to the review list.
14. **Defaults carry local knowledge.** The review proposed neutral 100 percent defaults. The 90 to 100 percent working goal among Washington assessors is real practice that is not written in a standard, and the defaults were restored with the alternative one click away. A reviewer, human or AI, will not know what is unwritten. Write it down, in the manual and in the code comments, so the next reviewer does.
15. **State what was not tested.** Simulated data, one browser, no printer. A validation record is only useful if it says where it stops.

## For the next release

Rerun the planted answer files in `sales-ratio/validation/` before any release that touches the lever engine, the intervals, or the reports, and add the results to this file's successor. Record every change that moves a number in `CHANGELOG.md`.
