# Changelog

Changes to the tools in this repository, newest first. Each entry says what changed, whether results change, and where the evidence is.

## Make Your Own Version guide and Skagit page sharing (December 18, 2026)

**New page:** [/skagit/build-your-own/](https://mav2clu50.github.io/WSACA/skagit/build-your-own/), a plain guide from the Skagit County Assessor's Office for other offices, with three paths: copy one tool (no GitHub account), make your own copy of the library (fork and publish with GitHub Pages, click by click), and build a new tool with AI, using the All Staff Agenda Builder as the example. It closes with the rules to keep before sharing (AI disclosure, citations, no real records, checked numbers, MIT notice and credit). Questions go to Danny Hagen, Skagit County Assessor (dhagen@skagitcountywa.gov), rather than to a WSACA office, so the contact stays right when the WSACA presidency changes hands. That is also why the guide lives under the Skagit page and is linked from it, not from the WSACA main page. Same look as the Skagit page; one self contained file with no network requests.

**Skagit page:** added a "Make your own version" section at the bottom with links to the guide and the GitHub repository, so the page can be shared with other offices as a starting point. Added link preview tags so the link shows a title, description, and the Skagit Valley photo when pasted into email or Teams. The preview image is a separate file, `skagit/share.jpg` (1200 by 630, no camera or location data), because preview services need an image address; the page itself does not load it.

**Links:** README.md, docs/README.md, and docs/adopting.md point to the guide. No existing file or folder was moved or renamed, and no tool or number changed.

**Checked:** no outside requests at load on either page; no sideways scrolling at 360, 390, 800, and 1280 pixels; header text contrast against the photo 6.9 to 1 or better at every width; every relative link resolves to a file in the repository. GitHub menu names in the guide (Fork, Create fork, Settings, Pages, Deploy from a branch, Add file, Upload files, Commit changes, Sync fork) were written from GitHub's labels as of this change and should be rechecked if GitHub changes its layout. Lesson learned: a page meant to be shared outside the office needs link preview tags, or it arrives as a bare address. A second lesson: put a person's contact on a page tied to the office they will keep, not a rotating association role.

## Levy Rate Sheet Builder 1.2.0: recording copy first (December 18, 2026)

The recording copy can now be made from the Certification of Levies alone, because the January 2026 recorded copy carries no special assessments or levy code rates, and the Special Assessment report is usually not ready until the Treasurer's Office creates tax statements. The rate sheet is offered once all three reports are added. **No number changed:** with the 2026 reports, the recording copy made from two reports and the rate sheet made after adding the third match version 1.1.0 number by number. Docs: [docs/tools/levy-rate-sheet.md](docs/tools/levy-rate-sheet.md).

## Skagit County landing page (December 18, 2026)

**New page:** [/skagit/](https://mav2clu50.github.io/WSACA/skagit/). The address had no page; it now lists every tool the Skagit office uses in one place for staff and the public. Tools are grouped "For the public" (Levy Trends, the Exemption Screening Tool) and "For office staff" (Sales Ratio Analysis, Remodel Worksheet, Levy Rate Sheet Builder, All Staff Agenda Builder), each with a plain description, its status as shown in [docs/README.md](docs/README.md), and links to the tool and its documentation. The internal tools are listed and marked internal; the All Staff Agenda Builder is marked as an example of what's possible. Theme follows Skagit County colors, with the Skagit seal, Public Sans, and a header photo of the Skagit Valley and Mount Baker by Danny Hagen (cropped, compressed, and stripped of camera and location data). Everything is embedded in the one file; the page makes no network requests and has no analytics. The main library page, README.md, docs/README.md, and the CLAUDE.md layout table now link to it. Also corrected the Levy Rate Sheet Builder's version in the docs/README.md catalog from v1.0.0 to v1.1.0, to match this changelog and its docs page.

**No tool changed and no number changed.** No existing file or folder was moved or renamed.

**Checked:** no requests to any outside host when the page loads (Chrome, desktop and phone widths); no sideways scrolling from 320 to 1920 pixels wide; header text contrast measured against the photo pixels behind it at nine widths, lowest 6.9 to 1 (AA needs 4.5); status labels, links, and buttons at AA or better in light and dark mode; visible keyboard focus and a skip link. Lesson learned: a photo header needs its contrast measured at narrow widths too. The first overlay passed on desktop but fell to about 3 to 1 on a 360 pixel phone, where the subtitle wraps lower onto the lighter part of the photo.

## Levy Rate Sheet Builder 1.1.0: guided steps for office staff (December 18, 2026)

The page now walks staff through four steps one screen at a time (add the reports, answer a few questions, check the draft, download) in plain language. The checks read as a short list of things to look at, each linked to its fix; the rate sheet preview shows before download; corrections open one section at a time; PACS line names are hidden unless asked for. New defaults: Auditor Jeremy Harrison-Smith and office email assessor@skagitcountywa.gov. **No number changed:** the 2026 reports produce the same figures in both PDFs as version 1.0.0, compared number by number. Docs: [docs/tools/levy-rate-sheet.md](docs/tools/levy-rate-sheet.md).

## Levy Rate Sheet Builder (December 18, 2026)

**New tool:** [/skagit/LevyRateSheetBuilder/](https://mav2clu50.github.io/WSACA/skagit/LevyRateSheetBuilder/). Replaces the Publisher file Skagit used to lay out its annual levy rate sheet. Reads the PACS Certification of Levies, Levy Rates, and Special Assessment reports, shows an editable draft with checks, and creates the 11x17 rate sheet and the letter size RCW 84.52.080 recording copy from the same data. Embeds pdf.js and pdfmake; no network requests. Checked against the certified 2026 sheet number by number; the differences are corrections toward PACS and are listed with the test record in [docs/tools/levy-rate-sheet.md](docs/tools/levy-rate-sheet.md). No other tool changed.

## Vibrant Cities Act Impact Calculator: fix stale results after loading a new file (December 18, 2026)

**Fix.** After running one file, loading a second file without pressing Run again left the first file's results on screen, and the downloads combined them with the second file's accounts. Found when a Spokane Valley workbook carried the City of Spokane's results. Loading any file now clears earlier results, and every download checks that its results were computed from the file now loaded. No calculation changed; the Mount Vernon regression is unchanged.

## Vibrant Cities Act Impact Calculator: visual report (December 17, 2026)

New download: a self contained visual report (.html) with the same charts as the page, for each design: who pays more and who pays less, homes by value, land share, the incentive to build, a comparison table and plain language findings, plus the disclosures and method. It opens in any browser and its Print button saves a PDF of five Letter pages: the overview, one full page per design with its charts side by side, and one combined property type table with the method. Colors print as shown. Suggested by Whatcom County after running Bellingham. Built in the browser; no library, no network. No calculation changed.

## Vibrant Cities Act Impact Calculator: results workbook (December 17, 2026)

The summary download is now a formatted Excel workbook in place of a plain CSV. Six sheets: Summary (the levy tested, every measure side by side for the three designs, and a plain language paragraph for each), By property type, Homes by value (tenths), By land share, Accounts (every account with filters), and How it works (method, assumptions, citations and disclosures). Paying more shows in red and paying less in green. The workbook is built in the browser with the built in compressor: no library, nothing sent anywhere. The per account CSV download stays. No calculation changed; the Mount Vernon figures read back from the workbook match the regression.

## Vibrant Cities Act Impact Calculator: reads Excel workbooks (December 17, 2026)

The calculator now reads an Excel workbook (.xlsx) directly, the format most counties export to. It unzips the workbook with the browser's own decompressor (no added library, nothing leaves the browser) and reads the sheet that has the most of the required columns, saying which sheet it used. Older .xls files get a Save As message. No calculation changed; Mount Vernon loaded from a workbook matches the CSV regression to the cent.

## Vibrant Cities Act Impact Calculator: reads more file formats (December 17, 2026)

**Fix.** A file with correct column names could be refused as "missing columns" when Excel saved it as tab delimited text, "Unicode Text" (UTF-16), or with semicolons, or when a title row sat above the column names. The calculator now detects the delimiter and encoding, finds the header row among the first ten rows, ignores punctuation in column names, accepts a few common alternate names (for example "Parcel Number", "Improvement Value"), lists the columns it found when one is missing, and says plainly when a file is an Excel workbook rather than a CSV. No calculation changed; the Mount Vernon regression is unchanged to the cent.

## Vibrant Cities Act Impact Calculator: switch designs in the findings (December 11, 2026)

The Mount Vernon findings now switch between the three amended designs and the bill as written, with the summary figures, charts and lead sentence for each. Figures come from the same model run; no calculator logic changed.

## Vibrant Cities Act Impact Calculator: the bill as written (December 11, 2026)

Added a section running the draft as written on the Mount Vernon roll (city regular levy; city reaching the school district's enrichment levy) and a table of each section the assessor could not administer, with the fixing amendment. Added amendment Sec. 4(4): the base exemption applies once per account. No calculator logic changed. Test record: [docs/tools/vibrant-cities-act.md](docs/tools/vibrant-cities-act.md).

## Vibrant Cities Act Impact Calculator (December 11, 2026)

**New page** in a new `legislative-modeling/` folder: [/legislative-modeling/vibrant-cities-act/](https://mav2clu50.github.io/WSACA/legislative-modeling/vibrant-cities-act/). Independent analysis by Danny Hagen, Skagit County Assessor; not a WSACA position. Mount Vernon findings, a calculator any county can run from one CSV, and the full analysis and proposed amendments. No other tool changed. Test record: [docs/tools/vibrant-cities-act.md](docs/tools/vibrant-cities-act.md).

## Sales Ratio Analysis Tool v1.4 (November 30, 2026)

**Results change.** A v1.4 run will not match a v1.3 run in the places listed under "Changes that move a number". The default decision rules, the target ratio curve, and the 90 to 100 cent public standard are unchanged, and default modifier results were verified identical to v1.3 on the sample file.

Full test record and what we learned: [docs/tools/sales-ratio-v1.4-validation.md](docs/tools/sales-ratio-v1.4-validation.md).

**Released December 5, 2026.** Before release, v1.4 was run side by side with v1.3 on a fictional file shaped like a Skagit residential study. The User and Methodology Guide was updated the same day with a "Known limits of version 1.4" section and reading notes on the neighborhood trend check and the "both" lever projection. No tool code changed.

### Changes that move a number

- **Secondary levers rebuilt.** A land table or plat is compared with the other sales in the same neighborhoods, never with a median that contains its own sales. Flags must pass a rank sum test (Mann Whitney in one neighborhood, van Elteren across several) under a 5 percent false discovery rate and be at least 5 percent off. Land tables are settled before plats. A code needs 5 sales to be tested (was 2). The flag gap default is 5 percent (was 10 percent, scaled by sale count).
- **Review list.** Codes that miss the flag but sit at least 10 percent off their neighbors with a p value under 0.05 are listed as leads. No factor from the list enters any figure.
- **COD interval.** Basic bootstrap on the log scale replaces the percentile interval. PRD keeps the percentile interval.
- **PRB.** Student t p value with n minus 2 degrees of freedom and a 90 percent interval (was normal and 95 percent).
- **Duplicate rows.** A row repeating an earlier row's parcel, sale date, and sale price is dropped and counted.
- **Land and improvement split.** Fit on the ratio scale so each sale counts once (was in dollars).
- **Scoreboard sample tile.** Passes on the measured width of the median interval, not on a count of 30 sales.

### Fixes

- Dates in the BOE packet, presentation view, synopsis, and deep dive no longer show one day early in Pacific time.
- One VEI verdict drives the scoreboard, the diagnostics table, and the synopsis. The synopsis no longer says "deciles" when the sample uses quartiles or halves.
- BOE compliance table: intervals added, VEI added, "not conclusive" finding when an interval reaches back into the range, Spearman shown without a pass or fail because the standard sets no range for it.
- Presentation view ranks homes by the IAAO value proxy and will not report a fairness gap that PRB and VEI call acceptable.
- Advisories compare a land table with its own neighbors in each neighborhood, so differences in level between neighborhoods no longer read as a problem with the table.
- A returning visitor no longer finds Run analysis hidden inside a collapsed step.
- Printed study fits a letter page. Run manifest prints small p values correctly.
- CSV exports neutralize cells that a spreadsheet would run as a formula.

### Additions

- Valuation date: both candidate January 1 dates are one click, with a notice citing RCW 84.40.020 when sales run into the last quarter.
- Built in preset "Full market value (100% target)".
- Time step checks whether neighborhoods moved at different rates.
- Outlier fences can be set inside each neighborhood with 20 or more sales.
- Lever factors carry a 90 percent interval and, for a land table, the factor on land alone.
- Thin plat note recommending a longer sales window.
- BOE packet: optional neighborhood detail with that neighborhood's sales, and a caution box.
- Printed study cover: jurisdiction, preparer, valuation date, sales window.
- Excel: Sales sheet and Time Trend sheet. Workbook is compressed.
- Every report says so when a significant market trend was left unapplied.
- Mapping step: checkbox for whether a slash in a code marks a multi parcel sale.
- Fonts embedded; the page makes no outside request and works offline.
- Accessibility: named controls, keyboard sorting with announced sort state, glossary definitions read aloud, WCAG AA text contrast. Automated audit went from seven kinds of violation to none.

### Not done

Sold versus unsold comparison, sale validity filter, before and after mode, downloadable template, and tagged releases. See [docs/roadmap.md](docs/roadmap.md).

## Sales Ratio Analysis Tool v1.3 (November 2026)

Bootstrap intervals on COD and PRD, slope test and confidence band on the time trend, up to three custom stratifiers, run manifest. See the guide's "What is new in v1.3".
