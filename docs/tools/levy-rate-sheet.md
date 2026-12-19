# Levy Rate Sheet Builder (Skagit County)

**Live:** [/skagit/LevyRateSheetBuilder/](https://mav2clu50.github.io/WSACA/skagit/LevyRateSheetBuilder/)
**Audience:** the Assessor's levy staff, once a year after certification
**Status:** version 1.2.0, December 2026. Replaces the Microsoft Publisher file the office used to lay out the sheet by hand.

## What it does

Reads three PACS reports, shows the levy data as an editable draft with checks, and creates two PDFs from the same data:

1. **Levy rate sheet, 11x17, three pages.** The public sheet. Page 1 (framed each year) holds the letterhead, total taxable value, city and state levies, the consolidated rate for every levy code, and the county levies. Page 2 holds school and fire districts. Page 3 holds library, parks, hospital, cemetery, port, and special assessments.
2. **Recording copy, letter size.** Page 1 is the delivery of the tax rolls under [RCW 84.52.080](https://app.leg.wa.gov/RCW/default.aspx?cite=84.52.080): values and taxes by class, the timber assessed value (TAV) distribution, the order of levy, and the certification with signature lines for the Assessor, Treasurer, and Auditor. The pages after it repeat the levy panels (no special assessments, no levy code rates). The layout follows the Skagit County Auditor's [Document Standards Guide](https://www.skagitcountywa.gov/government/auditor-s-office/recording-department/document-standards-guide/): a clear 3 inch top margin on page 1, 1 inch margins elsewhere, no page numbers or logos in a margin, and no type smaller than 8 point.

One data load produces both, so the public sheet and the recorded copy can no longer drift apart. (In 2026 they did: the recorded copy showed Darrington SD 330 taxes as $19,123, the TAV portion only, while the public sheet had $81,893.)

## Workflow

The page walks staff through four steps, one screen at a time.

1. **Add the PACS reports.** Drop each report (below) on its box. The Certification of Levies alone is enough for the recording copy, which is recorded first; the rate sheet needs all three. The Special Assessment report is usually not ready until the Treasurer's Office creates tax statements, so the office can make the recording copy first and come back for the rate sheet. They are read in the browser; nothing is sent anywhere. "Practice with last year's reports" loads the 2026 reports for training.
2. **Answer a few questions.** Levy year; real property, personal property, and utilities values and the taxes on each (from the tax roll recap, not in the PACS reports); Assessor, Treasurer, and Auditor names; an optional certificate date. The letterhead and office contact block sit behind a "change only when something changes" link. Names and contact details are remembered in that browser for next year.
3. **Check the draft.** A plain language list of anything that needs attention (values or taxes that don't match PACS, new levy codes, missing reports), each with a link to the fix, then a preview of the three rate sheet pages. "Make a correction" opens one section at a time: every name, valuation, rate, and amount can be typed over, and any line can be unticked so it does not print. The PACS line names are hidden unless "Show the PACS line names" is ticked.
4. **Download.** With only the Certification of Levies (or without the Special Assessment report), builds the recording copy and says the rate sheet waits for all three reports. With all three, builds both PDFs, shows each page, offers each download, and lists what to do next (print, sign, collect the Treasurer's and Auditor's signatures, record).

Defaults: Treasurer Jackie Brunson, Auditor Jeremy Harrison-Smith, office email assessor@skagitcountywa.gov. A browser that saved the earlier defaults (Auditor Sandra Perkins, assessor@co.skagit.wa.us) picks up the new ones; anything typed in by hand is kept.

## PACS reports used

| Report | What the tool takes from it |
|---|---|
| Certification of Levies Report | Every district levy: fund, taxable value, rate (10 decimals), and taxes. TAV lines (no fund number, same rate as the line above) are added to their levy. County Road and the Road Diversion Fund print as one County Road line. "(Senior)" city lines print as Voted (RCW 84.36.381). Zero rate lines start unticked. The sum of the TAV lines is the TAV distribution on the certificate. |
| Levy Rates Report (by tax area) | The total rate for each levy code. AG codes, 901, 9901, 9999, R, and retired codes are ignored. Codes printed last year that are missing are reported. |
| Special Assessment Calculation Comparison Report | The current year total for each assessment. These print on the rate sheet only. |

## Formatting rules matched to past sheets

These were worked out by comparing PACS to the certified 2026 sheet; they are not choices to "fix".

- **Rates print to four decimals, cut off rather than rounded.** The PACS rate is first rounded to 8 decimals (so 2.4999999993 prints 2.5000), then truncated. Every 2026 district rate and all 107 levy code rates on the 2026 sheet match this rule; plain rounding would change 50 of the 107 levy code rates.
- **Taxes print in whole dollars.** Each line is the PACS amount plus its TAV amount, rounded once. A group total is the sum of its printed lines, which is how the 2026 sheet totals were built (for example Anacortes SD 103 printed $17,148,930 against a PACS subtotal of $17,148,931.02).
- **City totals** show valuation and taxes but no rate, because the general and voted levies apply to different values.

## Checks the tool runs

- Real plus personal plus utilities values must equal the county's taxable value in PACS.
- Taxes by class (hand entered) must equal the PACS taxes before TAV, to the cent.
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

Not tested: Firefox, Safari, and Edge; reports from a year other than 2025/2026; a year in which Veterans Relief and Mental Health are levied outside the General Fund (the panel is built from whatever lines PACS reports, so they should print as their own lines).

## Annual runbook

1. After certification, run the three PACS reports for the new tax year and save them as PDF.
2. Open the tool, upload the reports, and answer the Questions.
3. Work through every Check line until it reads OK or is explained.
4. Decide on any highlighted new levy code. The decision is remembered.
5. Create both documents and compare page 1 of the rate sheet against the PACS totals.
6. Sign the recording copy's certificate, collect the Treasurer's and Auditor's signatures, and record it with the Auditor's blank cover sheet if one is needed.

## Data and privacy

The reports are read in the browser and nothing is sent anywhere. Settings (names, contact block, label edits, unticked lines, levy code decisions) live only in the browser that made them. The built in example holds district level totals from the public 2026 certification, no parcel data.

## Libraries

pdf.js 3.11.174 (Mozilla, Apache 2.0) reads the reports and draws the page previews. pdfmake 0.2.7 (MIT) builds the PDFs. Public Sans (SIL Open Font License) is embedded in the page and in the PDFs. All are inside the single HTML file.

## Adapting it

The parsers read the standard PACS (Harris Govern) report layouts. Another county would replace the seal, the school district names and order, the library and hospital labels, and the default printed levy code list near the top of the script, then check its output against its own certified sheet before use.
