# Levy Rate Sheet Builder (Skagit County)

**Live:** [/skagit/LevyRateSheetBuilder/](https://mav2clu50.github.io/WSACA/skagit/LevyRateSheetBuilder/)
**Audience:** the Assessor's levy staff, once a year after certification
**Status:** version 1.6.0, December 2026. Replaces the Microsoft Publisher file the office used to lay out the sheet by hand.

## What it does

Reads four PACS reports, shows the levy data as an editable draft with checks, and creates two PDFs from the same data:

1. **Levy rate sheet, 11x17, three pages.** The public sheet. Page 1 (framed each year) holds the letterhead, total taxable value, county and city levies on the left, and the state, port, hospital, and library levies on the right. Page 2 holds school districts, then fire, cemetery, and parks and recreation. Page 3 holds the consolidated rate for every levy code and the special assessments. Every box is half the page wide, with the same number columns.
2. **Recording copy, letter size.** Page 1 is the delivery of the tax rolls under [RCW 84.52.080](https://app.leg.wa.gov/RCW/default.aspx?cite=84.52.080): values and taxes by class, the timber assessed value (TAV) distribution, the order of levy, and the certification with signature lines for the Assessor, Treasurer, and Auditor. RCW 84.52.080 requires the certificate and the delivery of the rolls to the Treasurer and the abstract to the Auditor by January 15; it does not require recording. Recording the copy with the Auditor is Skagit practice. The pages after it repeat the levy panels (no special assessments, no levy code rates). The layout follows the Skagit County Auditor's [Document Standards Guide](https://www.skagitcountywa.gov/government/auditor-s-office/recording-department/document-standards-guide/): a clear 3 inch top margin on page 1, 1 inch margins elsewhere, no page numbers or logos in a margin, and no type smaller than 8 point.

One data load produces both, so the public sheet and the recorded copy can no longer drift apart. (In 2026 they did: the recorded copy showed Darrington SD 330 taxes as $19,123, the TAV portion only, while the public sheet had $81,893.)

## Workflow

The page walks staff through four steps, one screen at a time.

1. **Add the PACS reports.** Drop each report (below) on its box. Each box then says how many lines it read and the year the report says it is for, or "Year not found in this report". A wrong file dropped on a box that already holds a good one changes nothing, and the box says the earlier file is still in use. The Certification of Levies alone is enough to start the recording copy, which is recorded first; the Total Taxes Levied Report fills in its three taxes. The rate sheet needs the Certification of Levies, the Levy Rates Report, and the Special Assessment report. The Special Assessment report is usually not ready until the Treasurer's Office creates tax statements, so the office can make the recording copy first and come back for the rate sheet. They are read in the browser; nothing is sent anywhere. "Practice with last year's reports" loads the 2026 reports for training.

   **The path.** Once the Certification of Levies is in, a panel under the boxes says what this round makes. Until the Levy Rates and Special Assessment reports are both in, the round makes the recording copy, and the panel says the rate sheet is a later round. With both in, the panel asks what to make: both documents (the default), the rate sheet only (the certificate was already recorded in January), or the recording copy only. The path decides which questions, checks, previews, editor sections, downloads, and next steps appear. It never changes a printed number: both documents are built by the same code on every path.
2. **Answer a few questions.** Levy year (it starts from the calendar: October through December show next year, January through September show this year; it must be four digits from 2000 to 2099, and the years found in the reports are listed under it); real property, personal property, and state assessed values (typed from the tax roll recap); the taxes on each, filled in from the Grand Totals of the Total Taxes Levied Report when it is loaded, or typed; Assessor, Treasurer, and Auditor names; an optional certificate date. On the rate sheet only path the taxes, names, and certificate date belong to the certificate and are not asked for. Under the six boxes, a guide shows the county taxable value and the taxes (all levy lines less timber tax) from the Certification of Levies, and as figures are typed says whether they add up to the same or by how much they differ. The Total Taxes Levied Report is a second PACS report, so filling the taxes from it still leaves two reports to check against each other. The values by type of property are typed because no report the tool reads has shown that split. The letterhead and office contact block sit behind a "change only when something changes" link. Names and contact details are remembered in that browser for next year.
3. **Check the draft.** A plain language list of anything that needs attention (values or taxes that don't match PACS, new levy codes, missing reports), each with a link to the fix, then a preview of the rate sheet, or of the recording copy on the recording copy only path. Checks that belong to a document this round does not make are left out: the levy code checks on the recording copy path, and the tax, order of levy, and signer checks on the rate sheet only path. The Levy code rates and Special assessments sections appear only when the rate sheet is being made. "Make a correction" opens one section at a time: every name, valuation, rate, and amount can be typed over, and any line can be unticked so it does not print. A typed figure must be a number and cannot be below zero (a special assessment may be); anything else is refused and the earlier figure stays. Every typed figure that differs from PACS is listed in the checks. The PACS line names are hidden unless "Show the PACS line names" is ticked.
4. **Download.** Builds only the documents this round makes, shows each page, offers each download, and lists what to do next for those documents (print, sign, collect the Treasurer's and Auditor's signatures, record, deliver by January 15 under RCW 84.52.080(4)). The recording copy is not built while any of the six values and taxes from step 2 is blank, and the rate sheet is not built while any of the three values is blank, because it prints the total taxable value; the page lists which are missing.

Defaults: Treasurer Jackie Brunson, Auditor Jeremy Harrison-Smith, office email assessor@skagitcountywa.gov. A browser that saved the earlier defaults (Auditor Sandra Perkins, assessor@co.skagit.wa.us) picks up the new ones; anything typed in by hand is kept.

## PACS reports used

| Report | What the tool takes from it |
|---|---|
| Certification of Levies Report | Every district levy: fund, taxable value, rate (10 decimals), and taxes. TAV lines (no fund number, same rate as the line above) are added to their levy. County Road and the Road Diversion Fund print as one County Road line. "(Senior)" city lines print as Voted (RCW 84.36.381). Zero rate lines start unticked. The sum of the TAV lines is the TAV distribution on the certificate. |
| Total Taxes Levied Report ("2025 Assessments for 2026 Tax Collection") | The Grand Totals on its last page: real, personal, and state assessed taxes for the certificate. Timber tax is not in it. Each district total is compared with the Certification of Levies. |
| Levy Rates Report (by tax area) | The total rate for each levy code. AG codes, 901, 9901, 9999, R, and retired codes are ignored. Codes printed last year that are missing are reported. |
| Special Assessment Calculation Comparison Report | The current year total for each assessment. These print on the rate sheet only. |

## Formatting rules matched to past sheets

These were worked out by comparing PACS to the certified 2026 sheet; they are not choices to "fix".

- **Rates print to four decimals, cut off rather than rounded.** The PACS rate is first rounded to 8 decimals (so 2.4999999993 prints 2.5000), then truncated. Every 2026 district rate and all 107 levy code rates on the 2026 sheet match this rule; plain rounding would change 50 of the 107 levy code rates.
- **Taxes print in whole dollars.** Each line is the PACS amount plus its TAV amount, rounded once. A group total is the sum of its printed lines, which is how the 2026 sheet totals were built (for example Anacortes SD 103 printed $17,148,930 against a PACS subtotal of $17,148,931.02).
- **City totals** show valuation and taxes but no rate, because the general and voted levies apply to different values.
- **A group's total rate is the sum of the full PACS rates, then cut off.** It is not the sum of the four decimal rates printed above it, so it can be 0.0001 higher than those added by hand. Example from the certified 2026 sheet: 0.1173 and 0.1009 print above a Port 2 total of 0.2183. This matches past sheets and is left as it is. Whether to keep this convention is the Assessor's call.
- **Labels and order set by the levy staff (version 1.4.0).** The county levies print as separate lines with no heading, indent, or total, and Current Expense prints as General Fund. School districts are in alphabetical order. The Hospital 2, Port 2, and Fire 9, 16, and 24 headings are not bold; their totals are. "Public utilities" prints as "State Assessed Properties". The certificate still says UTILITIES.
- **Two documents, two readers.** The rate sheet is for the public, so it uses the largest type its columns allow and fills each page. The recording copy is for the Auditor's record, so it follows the recording margins first.
- **Filling the page (`fitSheet`).** The sheet is laid out once with little space between rows, the end of each column is read, and the space left on the page is shared among that column's rows. Space stops growing at 10 points above and below a row, so a very short column ends early instead of looking stretched.
- **Fire district EMS levies print on their own line.** Fire 24's EMS levy and its regular levy are different levies, so they are never added into one rate. Bond levies in Fire 9 and Fire 16 still print with a total.
- **State school levy.** RCW 84.52.065(2)(a), as amended by 2026 c 163 s 301, sets one state rate for taxes collected in 2027, so the sheet prints one line, "STATE SCHOOL LEVY", with no parts and no total. The reports decide, not the year box: while a Part 2 line carries a rate, as in 2026, Part I, Part II, and the total all print. Dropping Part II from a 2026 sheet would understate the levy by $27,636,121.
- **Digits all have the same width**, so figures line up down a column.
- **The certificate heading** reads "R.C.W. 84.52.080: DELIVERY OF TAX ROLLS". Version 1.2.0 printed a dash where the colon is.
- **Both PDFs carry one sentence on how they were made.** The rate sheet footer says: "AI helped build the tool that laid out this sheet. No figures were generated by AI; they come from County assessment records and are official only as certified by the Assessor." The recording copy says, under the banner on its second page in 8 point type: "AI helped build the tool that laid out this document. No figures were generated by AI; they come from County assessment records. This document is official only when the Assessor certifies and signs it." Danny Hagen chose this over the library's standard sentence on December 23, 2026, so readers do not think AI produced the calculations. No AI runs in the tool: it reads the PACS reports and adds with fixed code.
- **A negative amount** prints as -$250 (version 1.2.0 printed $-250).

## Checks the tool runs

The checks are shown to the user. None of them changes a printed number.

- **Report years.** The tool reads the year from the heading of the Certification of Levies and the Levy Rates Report (a line such as "for 2026") and the pair of years in the Special Assessment report (such as "2026-2027 compared to 2025-2026"). It warns when a year does not fit the year box, when two reports are from different years, or when it cannot find a year ("year not found in this report"). It warns; it does not block. The download step repeats the warning.
- **Order of levy.** The check line and the certificate use the same figure: the taxes entered on step 2 plus the TAV from PACS. If that differs from the PACS total, the line says so.
- **Rate times value.** For every levy line read from the Certification of Levies (before TAV lines are merged), rate times value divided by 1,000 must equal the taxes within 2 cents, plus the small amount the tenth decimal of the rate can hide on very large values (value times 0.00000000005 divided by 1,000). All 90 lines of the 2026 data agree within half a cent.
- **The report's own totals.** The lines read are added up and compared, to the cent, with the Sub-total, Total for Tax District, and Grand Totals lines when the report prints them. If a total line is not found, the check says so.
- **Lines not read.** Any line that has a levy rate in it but did not read as a levy line, any tax area with no Total Levy line, and any special assessment with no current year amount is listed. Nothing is dropped without being reported. (An assessment with no current year amount used to pick up the next assessment's amount; it no longer does.)
- **Figures typed over.** Every typed figure that differs from PACS is listed.
- Real plus personal plus utilities values must equal the county's taxable value in PACS.
- Taxes by class must equal the PACS taxes before TAV, to the cent when typed. When they are the Total Taxes Levied Report's own figures, a gap of up to 10 cents is reported as rounding, with the amount, because PACS rounds each type of property by itself. On the 2026 reports the gap is $0.02.
- **The two tax reports.** Every district total in the Total Taxes Levied Report must match the Certification of Levies, less timber tax, within 3 cents. Districts found in only one report, a wrong year, and typed taxes that differ from the report are flagged.
- New levy codes in PACS, and printed codes missing from PACS, are flagged.
- PACS lines that do not match a known district are listed under Other Levies.
- The rate sheet must come out at exactly three pages; the recording copy keeps each panel on one page and splits a very long panel between districts.

## Validation (December 18, 2026)

Run on the three 2025/2026 PACS reports (run December 18, 2026) and compared with the certified 2026 sheet and with the January 2026 recorded copy (Auditor file 202601080039).

- Every valuation, rate, and tax on the rate sheet matches the certified 2026 sheet except the items below. Compared number by number from the text of both PDFs.
- PACS taxes total $311,530,345.14, of which $487,099.51 is TAV, matching the TAV on the January certificate exactly.
- The same output results from uploading the reports and from the built in example.
- Tested in Chrome only, offline, with no network requests.

Differences from the 2026 sheet, all corrections toward PACS:

| Line | 2026 sheet | PACS | Tool |
|---|---|---|---|
| Central Skagit Library valuation | $4,127,445,721 | $4,127,455,721 | $4,127,455,721 (typo on the sheet; taxes matched) |
| Sedro Woolley SD 101 Bond Service | $499,449 | $499,449.61 | $499,450 |
| Hospital 2 Bond 2012 UTGO | $2,822,560 | $2,822,560.54 | $2,822,561 (Hospital 2 total $10,705,082) |
| Darrington SD 330 total rate | blank | 1.2929 | 1.2929 |
| Special assessments | district requested amounts | calculated on parcels | PACS amounts, by decision of the Assessor, December 18, 2026 (Edison Field Design is not in the report) |
| Header | "2025 Consolidated Levy Rates" | | "2026 Consolidated Levy Rates" |

Taxes by class on the January 2026 certificate total $311,043,245.65; the PACS report run December 18, 2026 gives $311,043,245.63. The tool flags a difference like this rather than choosing a number.

The Total Taxes Levied Report run December 22, 2026 settles this: its Grand Totals are the January certificate's taxes by class, to the cent.

### Version 1.6.0 (December 24, 2026)

- Only the screens changed. Both PDFs were built from the 2026 practice data in version 1.5.0 and version 1.6.0. All 3 pages of the rate sheet and all 5 pages of the recording copy have the same words and are the same picture for picture.
- The page previews on the last step can now be reached and scrolled with the keyboard.
- Not tested: a real screen reader, printing on paper, and browsers other than Chrome.

### Version 1.5.0 (December 23, 2026)

- Recording copy: every mark on all five pages was measured. Version 1.4.0 ran the certificate's signature line 48 points past the right margin. Now everything sits inside 1 inch margins, and page 1 starts below 3 inches. This held with very long names and a printed date.
- Rate sheet: both columns on all three pages end at the same height, with every blue heading equal within one point. This also held with the two new levy codes ticked, with a single state levy, and with every hidden levy line shown. With most rows removed, short columns end early, as intended.
- Every number in both PDFs was compared with version 1.4.0. The only numbers gone are the Fire 24 combined total (1.2338 and $52,753), removed on purpose. None were added or changed.
- Not tested: printing on paper, and browsers other than Chrome.

### Version 1.4.0 (December 22, 2026)

- The real Total Taxes Levied Report was loaded by file upload. All 58 districts and the Grand Totals read, and a separate script reading the same PDF got the same figures. 57 districts match the Certification of Levies, less timber tax, to the cent; Hospital District 2 is off by one cent.
- Every number in both PDFs, built from the 2026 practice data, was compared with version 1.3.0. The only numbers gone are the county total (0.8820 and $31,123,956), removed on purpose. None were added or changed.
- The width of every blue heading was measured in both PDFs: equal within half a point.
- The single state levy line was tested by removing Part 2 from the practice data. No real 2027 report was available, so the name PACS will give that line is not known.

### Version 1.3.0 (December 19, 2026)

Tested with fictional PACS style reports only (made for the audit; none are in the repository).

- The same fictional reports, and the built in 2026 practice data, were run through version 1.2.0 and version 1.3.0, and the text of both PDFs from each was compared number by number. Every number is the same: 155 and 172 numbers for the fictional reports, 372 and 672 for the practice data. The only text differences are the heading colon, the sentence about AI, and "-$250" for "$-250".
- Each new check was exercised both ways with a report built to pass and a report built to fail: wrong year, last year's report, mixed years, no year in the heading, no Grand Totals line, one tax altered, one district total altered, a grand total short by one line, a levy line with a nine decimal rate, a levy line with numbers only, a tax area with no total, an assessment with no current amount.
- No outside requests, no page errors, no sideways scroll at 360 px, contrast passes in light and dark, keyboard focus shows on the three upload boxes.

**Not tested, and this matters:** no real PACS report was available. The year reader, the totals reader, and the "lines not read" list were written against fictional layouts. On a real report they may say "not found" or flag totals that are in fact fine. **Run the real 2026 reports through version 1.3.0 and read every check line before relying on it.** After that run, set `REPORT_YEAR_MEANS` near the top of the script to "assessment" or "payable", whichever year PACS prints on the Certification of Levies. Until then the tool accepts either and says which it found, so a report exactly one year old could pass if PACS labels by payable year.

Not tested: Firefox, Safari, and Edge; real reports from any year (see above); a year in which Veterans Relief and Mental Health are levied outside the General Fund (the panel is built from whatever lines PACS reports, so they should print as their own lines).

## Annual runbook

1. After certification, run the four PACS reports for the new tax year and save them as PDF.
2. Open the tool, upload the reports, and answer the Questions.
3. Work through every Check line until it reads OK or is explained. Start with Report years: it must show the right year for every report.
4. Decide on any highlighted new levy code. The decision is remembered.
5. Create both documents and compare page 1 of the rate sheet against the PACS totals.
6. Sign the recording copy's certificate, collect the Treasurer's and Auditor's signatures, and record it with the Auditor's blank cover sheet if one is needed. RCW 84.52.080(4) sets January 15 for delivering the tax rolls to the Treasurer.

## Data and privacy

The reports are read in the browser and nothing is sent anywhere. Settings (names, contact block, label edits, unticked lines, levy code decisions) live only in the browser that made them. The built in example holds district level totals from the public 2026 certification, no parcel data.

## Libraries

pdf.js 3.11.174 (Mozilla, Apache 2.0) reads the reports and draws the page previews. pdfmake 0.2.7 (MIT) builds the PDFs. Public Sans (SIL Open Font License) is embedded in the page and in the PDFs. All are inside the single HTML file.

## Adapting it

The parsers read the standard PACS (Harris Govern) report layouts. Another county changes the values below, all in the last script block of `index.html`, then checks its output against its own certified sheet before use. Names and contact details can also be changed on step 2 without touching the code.

| Where | What is specific to Skagit County |
|---|---|
| `DEFAULTS` | Assessor, Chief Deputy, Treasurer, and Auditor names; office address, phone, and email; the 108 printed levy codes; the ignored codes; the city name for each 09xx code |
| Lines after `DEFAULTS` | Migration of older saved defaults (an earlier Auditor and the county's old email address) |
| `REPORT_YEAR_MEANS` | Which year PACS prints on the reports: "assessment", "payable", or "either" |
| `defaultYear` | The months in which the year box moves to next year (October through December) |
| `SCHOOL_NAMES`, `SCHOOL_NOTES`, `schoolLine` | School district names (printed in alphabetical order), the "Rate includes Whatcom County value" note, the Conway label |
| `LIB` and the hospital, port, parks, and cemetery labels in `buildModel` | Skagit district names |
| `buildModel` | The county general levies are found by `district === "SKAGIT COUNTY"`. The county taxable value check depends on that match. Another county's lines would not be found and the value check would have nothing to compare. |
| `parseCertification`, the `noise` pattern | `SKAGIT$` |
| `saLabel` | Skagit special assessment codes (CODU, CWA, SCD, SFFP, LCFF, ESCWD, DK, DR, LMD) |
| Section title, letterhead, footer | "SKAGIT COUNTY", "Skagit County", "Skagit County Assessor" |
| `recordDoc` (the certificate) | "Assessor of Skagit County", "County of Skagit", "No paper roll printed per request of the County Treasurer." |
| `DISCLOSE_SHEET`, `DISCLOSE_REC` | The sentence printed on each PDF. Keep it. |
| `download` (file names) | `Skagit_Levy_Rate_Sheet_Payable_YYYY.pdf`, `Skagit_Levy_Recording_Copy_Payable_YYYY.pdf` |
| `LOGO`, `SAMPLE` | The county seal and the 2026 practice data |
