# Changelog

Changes to the tools in this repository, newest first. Each entry says what changed, whether results change, and where the evidence is.

## Skagit page: Comparable Sales, office v0.36 (December 31, 2026)

- **Version number** on this page and in the docs, and one line in the tool's catalog entry about batches. In the tool's own repository, appeal packets are now one screen, and a batch of appeals is grouped by neighborhood. The public page stays at v0.32. The [change log for the office page](https://github.com/Mav2clu50/skagit-comparable-sales/blob/main/changes/office.md) has the details.

**No results change** in any tool in this library.

## Skagit page: Comparable Sales, public v0.32 and office v0.35 (December 30, 2026)

- **Version numbers** on this page and in the docs, and two lines in the tool's catalog entry about the new batch list and market estimate. In the tool's own repository, both pages have newer county data, list the most similar sale first, and count finished garage area as living area. The office page also has what the appraisers asked for after a demo. The sales picked for many homes change. The change logs for the [public page](https://github.com/Mav2clu50/skagit-comparable-sales/blob/main/changes/public.md) and the [office page](https://github.com/Mav2clu50/skagit-comparable-sales/blob/main/changes/office.md) have the details.

**No results change** in any tool in this library.

## Skagit page: Comparable Sales, public v0.31 and office v0.34 (December 30, 2026)

- **Version numbers** on this page and in the docs. In the tool's own repository, both pages now add valid sales that the county file no longer holds. That file keeps only the latest transfer of each parcel, so a later $0 deed or a resale used to hide the sale. The sales picked for some homes change. The change logs for the [public page](https://github.com/Mav2clu50/skagit-comparable-sales/blob/main/changes/public.md) and the [office page](https://github.com/Mav2clu50/skagit-comparable-sales/blob/main/changes/office.md) have the details.

**No results change** in any tool in this library.

## Two exemption calculators listed for feedback

- The Personal Property Exemption Calculator and the Low Value Exemption Calculator are now on the home page, the Skagit page, and the README, marked as early versions.
- Each calculator says where to send feedback.
- The Skagit page no longer says that everything in legislative modeling takes no position, because the Skagit County Assessor proposed the low value change. Each card says who made it.

**Results:** no figure changes.

## Two exemption calculators, v1.6

- **Mailing saved.** The time section now also counts mail the county would not send: a change of value notice, a tax statement, and a reminder for each exempt account, at $1.00 each to start. All four numbers can be changed.
- **New starting numbers.** Staff time is 45 minutes an account for the Assessor and Treasurer together, up from 30. Owner and staff time are both $50 an hour, instead of $47.39 and $67.79.
- The report shows county staff time and mailing beside owners' time, with one total.

**What we learned.** RCW 84.40.045 still requires a change of value notice for real property that would be exempt under the low value proposal. Saving that mail takes a change to that law too.

**Results:** no tax figure changes. Hours and their worth change with the new starting numbers. **Evidence:** the Validation section of each tool's page in `docs/tools/`.

## Two exemption calculators, v1.5

- **Taxing districts that would lose money are named in the first paragraph** of the results and the report, with the dollars each would lose. Before, the paragraph gave only a total, and the names were in a table further down.
- Each page now says in its introduction that districts at a rate cap would lose money, not shift it.
- One leftover line on the personal property page now says today's exemption is only for a head of family.
- **Pierce and Clark county downloads read as they come.** Before, both had to be converted first.
- **Choosing a county brings in the state's 2025 figures:** its total taxable value and average rate when the county has not loaded or typed its own, and its levies at a rate cap when no rate limits are loaded. The loss at each capped levy is an estimate, and the page and report say so.
- **A PDF with no levies in it is refused.** The page used to say the state's statistics report had loaded, with 0 levies, and it dropped the rates already loaded.
- **A summary for every county** on the personal property page, from Department of Revenue figures, with no file to load. Each one prints on a page. They are rough estimates, and each shows a range.
- **Owners with several accounts can inflate the results,** and the page and report now say so beside the numbers, with how much it mattered in Skagit County.

**What we learned.** Reading another county's file found problems that Skagit's file could not. The state's list also finds less than a levy by levy count: about half as much for Skagit at $50,000. A list from one year misses a levy that reaches its cap the next. For the county summaries, one average for the whole state treated King and Garfield counties alike. Using each county's own average account cut the largest miss in testing from 35 to 21 percent.

**Results:** no figure changes for a county that loads its own levy rates. A county without them now gets an estimate of what capped districts would lose, where the report said not checked. **Evidence:** the Validation section of each tool's page in `docs/tools/`.

## Two exemption calculators, v1.4

- **Correction: today's $15,000 exemption is only for a head of family.** The personal property page read as if every business had it. It now says that every other business files a listing and pays tax from the first dollar.
- **Small businesses that pay today** have their own section: how many accounts at $15,000 or less get no exemption, what they pay, and how many would owe nothing. The shift is split into opening the exemption to every business and raising it.
- **Special assessments: the share no longer billed, and which charges.** The low value page and report show the share of all special assessments in the county and a breakdown by charge. For Skagit, flat charges are matched by amount, because the download has one total for each account.
- When a file has an exemption code, the code decides who has the head of family exemption.

**What we learned.** The math taxed these small businesses correctly, but the words around it described the law wrong. Checking figures does not check the sentence that introduces them.

**Results:** no tax figure changes. **Evidence:** the Validation section of each tool's page in `docs/tools/`.

## Two exemption calculators, v1.3

- **Time saved** has its own section on the page, near the top of the report, and in the workbook: hours a year for owners and for county staff, and what those hours are worth. It used to show staff time only, and only when someone typed it in.
- **It assumes an affidavit.** An exempt owner signs a short affidavit that their business personal property is under the limit, and files no listing. That is the wording county assessors want. The page now follows what assessors are asking for and no longer names a single bill.
- **Starting numbers are filled in** and can be changed. The minutes are estimates, not a study. The hourly costs are from the Bureau of Labor Statistics.
- The report lists 10 levies and 10 levy codes instead of 14, to stay on two pages. The workbook has them all.

**What we learned.** The time inputs were optional and blank, so both reports left out a main reason for the proposals.

**Results:** no tax figure changes. **Evidence:** the Validation section of each tool's page in `docs/tools/`.

## Two exemption calculators, v1.2

- **The report fits on about two pages.** It ran to six from the real Skagit files, most of them half empty. Bars now sit inside the table, short tables sit side by side, and nothing forces a new page.
- **The report shows the county.** The page fills it in when the roll or levy sheet names it. If not, it asks before making the report.
- **Districts that would collect less** because of a rate cap have their own section on the page and near the top of the report, with the dollars each would lose.
- **Correction: two capped levies were missed.** Hospital District 2 general is at $0.75 (RCW 70.44.060) and Mount Vernon School District enrichment is at $2.50 (RCW 84.52.0531). Earlier versions capped only Upper Skagit Library, so they shifted tax those districts would lose.
- **Print the report** from the page, with no download. The browser's print command prints the report too.
- **Type in the numbers.** A county with no file can enter a few totals instead.

**What we learned.** Keeping each section whole on a page sounds tidy, but with long tables it leaves most of the paper blank. The report had been checked on screen and on a small sample, not on a real county's print. The caps were missed because each district had been entered as one combined rate, which hid that one part was at its cap.

**Results:** changed for Skagit. Less tax shifts and more is lost. On the December 2026 download at $50,000, the shift goes from $495,008 to $443,952 and the loss from $575 to $51,631. At an $11,000 threshold, the shift goes from $124,384 to $115,631 and the loss from $641 to $9,394. No change for other counties. **Evidence:** the Validation section of each tool's page in `docs/tools/`.

## Two exemption calculators, v1.1

- **The page does the total math.** It works out property tax, total taxable value, and the average rate from the roll. The Skagit download has an empty General Taxes column, so property tax is total taxes less special assessments.
- **A levy rate sheet can be loaded as a PDF.** Skagit's gives every levy. Other counties' sheets give a rate for each levy code.
- Fire District 24 and its EMS levy are listed separately, not as one combined rate.
- **Several files at once.** The Land and Improvements files are recognized and set aside. A wrong file no longer clears the roll already loaded.
- Accounts with a bill and no value get a value from the bill. Repeated rows are counted once. Inactive accounts are left out.
- The low value calculator fills in the median from the single family homes in the file, and says to replace it with the Department of Revenue's figure.
- pdf.js, the PDF reader already used by the Levy Rate Sheet Builder, is now in both pages. Each page grows to about 1.8 MB.

**What we learned.** Version 1.0 was tested on a stand in for the download with tax in the General Taxes column. The real column is empty, so the real file showed no tax. A made up file only tests what we already believe about the real one.

**Results:** no change on files version 1.0 could read, apart from repeated, inactive, and blank accounts. **Evidence:** the Validation section of each tool's page in `docs/tools/`.

## Skagit page: Comparable Sales, how it works and how to make your own (December 29, 2026)

- **New guide** at `skagit/comparable-sales/`. It explains how the page picks its sales, and how any office can make its own.
- **It leads to a maker** in the tool's own repository. An office types its name, chooses a file, and downloads a finished page with its own homes in it. The maker's [change log](https://github.com/Mav2clu50/skagit-comparable-sales/blob/main/changes/maker.md) says what was tested and what was not.
- **Links** to the guide from the Skagit page, the general make your own guide, and the docs.

**No results change** in any tool in this library.

## Skagit page: Comparable Sales, public v0.30 and office v0.33 (December 29, 2026)

- **Version numbers, and one sentence on the public card,** on this page and in the docs. In the tool's own repository, v0.30 makes the public page work better on a phone: it can be searched before everything has loaded, Back closes a window without losing the home, and the report shows on the screen before printing. The office page is the same on a computer. The sales picked do not change. The change logs for the [public page](https://github.com/Mav2clu50/skagit-comparable-sales/blob/main/changes/public.md) and the [office page](https://github.com/Mav2clu50/skagit-comparable-sales/blob/main/changes/office.md) have the details.

**No results change** in any tool in this library.

## Two exemption calculators, v1.0

Two new pages under `legislative-modeling/`. Both answer one question: if value leaves the roll, how much tax shifts, and who pays it?

- **Personal Property Exemption Calculator.** Raising the $15,000 exemption to $50,000, or any amount.
- **Low Value Exemption Calculator.** Raising the $500 in RCW 84.36.015.
- Both start from one column and two county totals, and show more as more data is added. The page lists what the loaded data can and cannot show.
- The Skagit public data download loads as it is, still zipped.
- Skagit's certified 2026 rates for 107 levy codes are built in, taken from Tax District Levy Trends. Other counties load a three column rates file. Without rates, the shift is spread by county average.
- Results by type of property, by levy, by levy code, and for an example home, with a printed report, a workbook, and an account file.
- Live at their own addresses. Not yet listed on the home page, the Skagit page, or in `README.md`.

**What we learned.** The first draft took a file of only the exempt accounts and gave one county average. That could say how much shifts but not who pays it. That answer needs every account and the levies in each code. A small file still gives a useful first number, but it runs high, so the page says why.

**Results in other tools:** no change. **Evidence:** the Validation section of each tool's page in `docs/tools/`.

## Skagit page: Comparable Sales, public v0.29 and office v0.32 (December 29, 2026)

- **Version numbers, and one sentence on the office card,** on this page and in the docs. They had stayed at 0.26 since December 25, so this covers several releases. In the tool's own repository:
  - **Both pages:** distance counts in the score and shows for every sale. Beds, baths, size, and sale date show on every row.
  - **Public page:** it explains why Zillow or Redfin shows a different number, and gives the appeal deadline.
  - **Office page:** it reads scanned appeals, drafts in the office's own wording, starts an appeal packet from a parcel number alone, and now lists the most similar sales, as the public page does.
  - The change logs for the [public page](https://github.com/Mav2clu50/skagit-comparable-sales/blob/main/changes/public.md) and the [office page](https://github.com/Mav2clu50/skagit-comparable-sales/blob/main/changes/office.md) have the details.

**No results change** in any tool in this library.

## Sales Ratio Analysis v1.6 (December 2026)

Fixes the 12 problems found in an audit of v1.5 by ten fictional users, run on real public sales and made up files, and builds the four other ideas the audit raised.

**Do results change?** No study statistic changes on a file v1.5 could read. **One default modifier rule is new:** moves under 1 percent are held. With that rule set to 0, every statistic, interval, and modifier matched v1.5 on every file compared. Settings saved before v1.6 load with it off. Beyond that, the numbers move only when someone chooses to combine or leave out sales of several parcels, or when a file has dates like 20250103, which v1.5 rejected. Some verdicts and sentences change, listed below.

- **What stands out.** Step 7 opens with a scan of every grouping. It lists groups of 30 or more sales clearly off the overall level (median test) and steady patterns across size, age, or quality (Spearman and isotonic regression), with false discoveries held to 5 percent. It says whether each is still there inside neighborhoods. Also in the results panel, the printed study, the workbook, and the manifest (Guide, Section 4.7).
- **Smallest move.** Moves under 1 percent are held and labeled Too small. The row shows the move it would have made. Editable, and 0 turns it off.
- **Smaller moves when sales are few.** A switch, off by default. Each move is multiplied by n / (n + 5), so every neighborhood still gets one.
- **Neighborhood names.** An optional name column puts plain names beside the codes on the public summary.
- **Skip box.** It is now checked on a row held by a minimum. Before, those boxes were already clear, so the advice to clear them did nothing.
- **Public summary.** It no longer says two halves are treated "at effectively the same rate" when there are too few sales to tell. The sentence now comes from a 90 percent interval on the gap (MOVER method), and it follows the VEI and PRB when either confirms a problem.
- **Board of Equalization packet.** It said extreme ratios "were reviewed" on every packet. It now says they are flagged unless the office checks a box saying it reviewed them. COD for a neighborhood under 10 sales reads "too few sales to judge"; before, a single sale printed COD 0.0, "Outside IAAO range". Extreme sales are marked in the sales list. Recommended modifiers are left out unless asked for.
- **Excel.** The workbook failed on studies with more than about 250 neighborhoods, because the run manifest passed Excel's limit for one cell. It is now split across rows.
- **Sales of several parcels.** Rows that look like one sale listed once per parcel, each at the full price, are found and reported in Step 3, with a choice to combine them, leave them out, or keep them. Keep is the default.
- **Modifier step.** The sentence about COD comes from the leave one out figure. The count of neighborhoods that would change is the same everywhere; v1.5 showed three different counts.
- **Property class.** A menu in Steps 2 and 5. Reports on land and commercial property no longer talk about homes.
- **Sales chasing.** A new screen flags studies where ratios pile up at one level (Guide, Section 4.6). It is the tool's own screen, not an Appendix B test.
- **Column names and dates.** PACS and other vendor names added. When a file has several likely columns, the order in the tool's list decides, not the order in the file. Dates like 20250103 are read. The "schema detected" message waits until every required column is matched, and the message for a file with no usable rows says why.
- **One reading everywhere.** The scoreboard, results panel, and the Step 4, 5, and 6 readings follow the same rules. The scoreboard no longer puts a check mark on a VEI outside the range. The results panel suggests a time adjustment only when Step 4 does.
- **Corrected files.** "Load a corrected file" keeps settings. Old results leave the screen as soon as a new file is chosen.
- **Charts and phones.** The public neighborhood chart stops at 60 cents and $1.40. Codes in capital letters are no longer cut off. The score bar is one short line on a phone, and the neighborhood name stays in place in the modifier table.

**What we learned.** A tool can get every number right and still mislead with the sentence beside it. Sentences that make a claim need tests of their own, on files where the claim is false.

**Evidence.** [docs/tools/sales-ratio-v1.6-validation.md](docs/tools/sales-ratio-v1.6-validation.md).

## Skagit page: Comparable Sales, public v0.26 and office v0.26 (December 25, 2026)

- **Version numbers only** on this page and in the docs. In the tool's own repository, the printed reports are new on both pages: property photos, what is better and worse about each sale, parcel numbers, and English or Spanish. Staff can print a work sheet or a one page handout. The change logs for the [public page](https://github.com/Mav2clu50/skagit-comparable-sales/blob/main/changes/public.md) and the [office page](https://github.com/Mav2clu50/skagit-comparable-sales/blob/main/changes/office.md) have the details.

**No results change** in any tool in this library.

## Skagit page: Comparable Sales, public v0.25.1 and office v0.25.1 (December 25, 2026)

- **Version numbers only** on this page and in the docs. In the tool's own repository, the map's Color by ranges now fit the homes on the screen, and staff can edit the ranges, colors, and facts on the office page. The change logs for the [public page](https://github.com/Mav2clu50/skagit-comparable-sales/blob/main/changes/public.md) and the [office page](https://github.com/Mav2clu50/skagit-comparable-sales/blob/main/changes/office.md) have the details.

**No results change** in any tool in this library.

## Docs: Comparable Sales, a version number for each page (December 25, 2026)

- The public page and the office page now have their own version numbers and change logs. Both are at 0.24 today and will move apart from here.

**No results change** in any tool in this library.

## Skagit page: Comparable Sales v0.24 (December 25, 2026)

- **Version number only** on this page and in the docs. In the tool's own repository, v0.24 corrects the ratings in appeal packets, sets new standard settings for three inspection cycles, and finds more sales for farm homes. It changes some picks on both the office and public pages. The [tool's change log](https://github.com/Mav2clu50/skagit-comparable-sales/blob/main/CHANGELOG.md) has the details.

**No results change** in any tool in this library.

## Skagit page: Comparable Sales v0.23 (December 25, 2026)

- **Version number only** on this page and in the docs. In the tool's own repository, v0.23 keeps the public page with the most similar sales, and no longer swaps one in just because it is more or less desirable. The [tool's change log](https://github.com/Mav2clu50/skagit-comparable-sales/blob/main/CHANGELOG.md) has the details.

**No results change** in any tool in this library.

## Skagit page: Comparable Sales v0.22 (December 25, 2026)

- **Version number only** on this page and in the docs. In the tool's own repository, v0.22 lets the public page find sales for nearly every home and home site, marks the ones from a wider search, gives each home its own link, and adds a one page report. The office page picks the same sales as before. The [tool's change log](https://github.com/Mav2clu50/skagit-comparable-sales/blob/main/CHANGELOG.md) has the details.

**No results change** in any tool in this library.

## Skagit page: Comparable Sales, public and office pages, v0.21 (December 25, 2026)

Requested by Danny Hagen.

- **Two cards.** The Skagit tools page now lists the new public page under For the public, marked as an early version in testing, and the office page under For office staff. The [tool's change log](https://github.com/Mav2clu50/skagit-comparable-sales/blob/main/CHANGELOG.md) has the details.
- **Correction.** The office card said the sales are not confirmed by the office. Since v0.20 the tool uses the office's PACS sale types, so that sentence is gone.

**No results change** in any tool in this library.

## Skagit page: Comparable Sales Finder v0.20 (December 24, 2026)

- **Version number only** on this page and in the docs. In the tool's own repository, v0.20 uses PACS sale types, starts with sales within 9 months of January 1, adds a street map, and lets people choose their own sales in the public view. The [tool's change log](https://github.com/Mav2clu50/skagit-comparable-sales/blob/main/CHANGELOG.md) has the details.

**No results change** in any tool in this library.

## Skagit page: Comparable Sales Finder v0.19 (December 24, 2026)

- **Version number only** on this page and in the docs. In the tool's own repository, v0.18.1 corrects the office email on the appeal letters, and v0.19 corrects the unit counts for 2 to 4 unit homes, which changes some of their picks. The [tool's change log](https://github.com/Mav2clu50/skagit-comparable-sales/blob/main/CHANGELOG.md) has the details.

**No results change** in any tool in this library.

## Skagit page: Comparable Sales Finder v0.18 (December 24, 2026)

- **Version number only** on this page and in the docs. In the tool's own repository, v0.18 puts condos and manufactured homes on leased land on the map, which changes some picks because the real distance is now used. The [tool's change log](https://github.com/Mav2clu50/skagit-comparable-sales/blob/main/CHANGELOG.md) has the counts.

**No results change** in any tool in this library.

## Documentation refresh (December 24, 2026)

Requested by Danny Hagen, so other offices can use the readmes as they are.

- **Version numbers** in the main README now match the tools: Levy Trends v1.2, Remodel and Addition Worksheet v1.4.2, All Staff Agenda Builder v1.3, and Levy Rate Sheet Builder v1.6.0.
- **Comparable Sales Finder** is now in the documentation catalog, with [its own page](docs/tools/comparable-sales.md). Its repository has a new [guide for other counties](https://github.com/Mav2clu50/skagit-comparable-sales/blob/main/ADOPTING.md), which the adoption guide and Make Your Own Version now point to.
- **Using it in your county** was added to the pages for the exemption screener, Sales Ratio Analysis, and the Vibrant Cities Act calculator. The other tool pages already had one.
- **Corrections.** The principles page said nothing is kept after a tab closes. Some staff tools keep a draft in the browser, and it now says so. The Sales Ratio Analysis page pointed to an old heading in its guide.

**No tool changed and no results change.**

**Learned.** Version numbers sit in several places, and the main README was missed when the Skagit look was released. The pre release checklist in [building-tools.md](docs/building-tools.md) already lists all of them.

## The Skagit look: one style for the Skagit pages (December 24, 2026)

Requested by Danny Hagen, so the Skagit tools look like they came from one office. The style grows out of the printed levy rate sheet: the county seal, sheet blue section bars, ruled lines, and black type.

- **Pages changed.** The Skagit tools page, Make your own version, Tax District Levy Trends v1.2, Remodel and Addition Worksheet v1.4.2, All Staff Agenda Builder v1.3, and the screens of the Levy Rate Sheet Builder v1.6.0.
- **Comparable Sales Finder v0.17** has the same look, in its own repository. Its card now says so.
- **Not changed.** The levy rate sheet and the recording copy, the printed agenda, and everything with the association's branding, including Sales Ratio Analysis and the exemption screener.
- **What is different.** The seal hangs from the top bar. Rounded cards, colored stripes, pills, and gradients are gone. A chosen button is black, and every warning has a sign and words, not color alone. Text is larger and buttons are at least 44 pixels tall.
- **Light screens only.** The Agenda Builder and the Levy Rate Sheet Builder no longer switch to a dark version.
- **On a phone,** the county list in Levy Trends puts each name, bar, and amount on its own line, so the names no longer wrap one word at a time. The Levy Rate Sheet Builder names the step you are on.
- **Header photo removed** from the Skagit page and Make your own version, along with its credit.
- **Fonts.** The Remodel worksheet and Levy Trends now embed only Public Sans.

**No results change.** Old and new were run side by side. Rate sheet and recording copy: all 8 pages are the same picture for picture. Agenda: the PDF, the speaker copy, and the Word file are the same. Remodel: 400 made up cases gave the same text. Levy Trends: all 10 starting questions and all 107 levy codes gave the same words and numbers.

**Checked.** Automated accessibility checks (axe, WCAG 2.1 A and AA) found no problems on any page at phone and computer widths, and nothing runs off the side at 320 pixels or with text at 200 percent. Not tested: a real screen reader, printing on paper, and browsers other than Chrome.

**Learned.** White type on a filled button prints as pale gray when the browser drops backgrounds. Chosen buttons now keep their black fill on paper.

## Skagit page: Comparable Sales Finder added for staff testing (December 24, 2026)

Requested by Danny Hagen so staff can test it.

- **New card** under For office staff on the Skagit page, marked Internal, now v0.16, staff testing.
- **v0.16** adds appeal packets, stipulations, a withdrawal form, and the first letter to a taxpayer who appeals. The card says so.
- **Its own repository.** The tool holds real parcel data from the county's public download, with no owner names. This library does not take parcel data, so the tool lives at [Mav2clu50/skagit-comparable-sales](https://github.com/Mav2clu50/skagit-comparable-sales) and this page only links to it.

**No results change** in any tool in this library.

## Vibrant Cities Act Impact Calculator v2.0: the bill as supporters describe it (December 24, 2026)

Requested by Danny Hagen as the bill gained attention. Version 1 opened on the author's amended version. Version 2.0 opens on the bill as its supporters describe it, and keeps the amended version as the second choice.

- **Two versions in step 3.** The bill as supporters describe it: the city's existing regular levy, starting with the coalition's standard design, the first $200,000 of each building plus 50 percent of the rest. The author's proposed amendments: a new voter approved excess levy only, as in v1.
- **Three challenges.** A new section, linked from the top of the page, covers running it, appeals, and other districts' say over their own levies. Each gives what the bill asks, what supporters say, the challenge, and Mount Vernon figures.
- **How much the city rate changes** now leads the findings and the results: before, after, the change, the city's own limit, and the aggregate.
- **Two rate limits.** The city's own limit ($3.375 per $1,000, or $3.60 with a firefighters' pension levy) is now checked along with the $5.90 aggregate. When either is passed, the calculator shows what is left if the assessor cuts only the base, or only the percentage. The September 15, 2026 draft does not say which. This replaces the optional side test in v1.
- **Seniors and whole bills.** On a regular levy, senior and disabled participants pay on the value they have left, and the levy is already inside each account's current bill. Both are handled separately from the excess levy case.
- **Where the bill stands.** A dated note says there was no bill number or public text on December 24, 2026, and names the sources used.
- **Mount Vernon** was rerun from the December 2026 data download and opens on the standard design: $1,169,128 a year moves, 3,425 accounts pay more and 8,737 pay less, the city rate goes from $2.2048 to $3.8273, and the aggregate from $3.09 to $4.71. That passes the city's own limit of $3.375, so the exemption would have to be cut: to a base of $88,200, or to 21.29 percent. The $200,000 plus 75 percent design was added too. Every earlier headline figure was reproduced exactly.
- **Correction.** v1.1 said the every building exempt design came within 3 cents of the limit in Mount Vernon. That was the $5.90 aggregate only. The design passes the city's own limit by $1.62, and in the levy codes that include Hospital District 304 the aggregate is $5.96.
- **Four cities.** Anacortes, Burlington, and Sedro-Woolley were run the same way. Mount Vernon and Sedro-Woolley pass their own rate limit under all three designs. Anacortes and Burlington fit under all three.
- **Revenue.** If the exemption is cut to fit the rate limit, neither city loses revenue. If it were not cut, the standard design would cost Mount Vernon $1.65 million a year and Sedro-Woolley $0.88 million.
- **Apartments and rents.** Buildings with five or more units pay more as a group on this county's roll, and that depends on the share of value in land. The page shows the result at 20, 30, and 40 percent land, and gives both sides of whether a tax change reaches rents, with three studies.
- **Incentive after a cut.** In Mount Vernon, cutting the percentage would raise the tax on each added $100,000 of building from $220 to $266. The cut table now shows this.
- **Lowest value homes.** 205 residential coded parcels in Mount Vernon have no building value and sit mostly in the lowest tenth. Without them that group comes out even under the standard design, so the wording now says about even.
- **Audit fixes.** 1,725 Mount Vernon accounts, not 1,304, have no taxable value. Two apartment figures also include mobile home parks and now say so. The page now notes that state law already requires separate land values (RCW 84.40.030(3)(c)).
- **School levies.** The coalition now says a city cannot reach a district that extends beyond the city. The September 15 draft's appendix says it can. The page gives both.
- **The 1,314 unexplained accounts are explained.** 1,304 are fully exempt with no tax, 8 are state assessed, and 2 have land use codes outside the groups shown. The as written chart had also left out 74 taxable accounts with no 2026 bill; single family, multifamily and leased land mobile homes moved by $1,088 to $2,522, and the bars now add to zero.
- **Home value wording.** The calculator called any design "regressive" when the lowest tenth did worse than the highest. It now says how many of the ten groups pay more and less.

**Results change** only for the new version and the three as written bars above. The amended version gives the same numbers as v1.1.

**Learned.** Opening on the author's own amendments let the page be read as if it modeled the bill. Model the bill as proposed first. Check every rate limit that applies to a levy, not only the best known one: the city's own limit was missed until the supporters' FAQ was read closely.

**Evidence and what was not tested.** [docs/tools/vibrant-cities-act.md](docs/tools/vibrant-cities-act.md), Validation.

## All Staff Agenda Builder v1.2 (December 23, 2026)

Requested by Danny Hagen. An agenda that uses none of the new features prints the same as in v1.1.

- **Paste a whole agenda.** One box reads the section names and fills every section. Lines that fit no section are handed back.
- **Speaker notes.** A line starting with `>` prints only on a separate speaker copy, with the trivia question and answer.
- **Start a new month** sorts by date. Outreach that has not happened yet stays under Outreach coming up, and conferences carry forward until they pass. Before, all outreach moved to the recap.
- **Past agendas and undo.** Every agenda is kept in the browser and in the backup file. Starting a new month, pasting, and loading a backup can be undone.
- **Promotions and growth** is its own section, right after the opening.
- **Fixed.** The page now says so when the browser cannot store entries. Before, it failed silently.

**Learned.** Moving a list by its box name instead of its dates put future events in the past. The date decides now, and lines with no date are pointed out instead of guessed.

**Evidence and what was not tested.** [docs/tools/all-staff-agenda-builder.md](docs/tools/all-staff-agenda-builder.md), Validation.

## Skagit County page: Vibrant Cities Act calculator added (December 23, 2026)

Requested by Danny Hagen, so staff and visitors can see what is possible. Listed in a new Legislative modeling section, since more bill models are expected, with the label that it is independent analysis and not a WSACA position. No tool changed.

## Vibrant Cities Act Impact Calculator v1.1: two separate steps (December 23, 2026)

First numbered release. The December 11, 2026 original counts as v1.0, and the updates between them stay listed by date. The version now shows on the page, in the workbook, and in the printed report.

Requested by Danny Hagen after another assessor read the page as saying two things at once: new revenue, and a net change that comes out neutral. **No number changes.**

- **Two steps box** above the Mount Vernon findings and the calculator results. Step 1, the levy adds money. Step 2, the exemption adds nothing and moves part of it between owners. The as written test says the levy already exists, so it adds no new money.
- **Worked example** in the same box: a home and a vacant lot, today, with the new levy, and with the exemption. A home can pay less than without the exemption and still pay more than today.
- **Labels.** "Net change" is now "Change from the exemption alone". "Accounts paying more" and "paying less" now say than without the exemption. "The city collects the same total" now gives the amount.
- **Workbook and printed report** carry the same wording.
- **Corrected.** Workbook columns headed "Tax today (whole bill)" and "Average tax today" already included the new levy. They now say so. One Mount Vernon sentence compared the $250,000 base design with today; it now compares it with the same levy without the exemption.

**Learned.** "Pays less" needs its comparison beside it. One sentence above the results did not carry to the charts, the workbook, or the Mount Vernon section.

**Evidence and what was not tested.** [docs/tools/vibrant-cities-act.md](docs/tools/vibrant-cities-act.md), Validation.

## Levy Rate Sheet Builder v1.5.0 (December 23, 2026)

Requested by Danny Hagen and Annette DeVoe. **No levy figure changes.** The Fire 24 combined total no longer prints.

- **Recording copy:** the Treasurer and Auditor sign on separate lines, and everything on every page is inside the margins.
- **Both documents:** Fire District 24's regular levy and its EMS levy print as two separate lines with no combined rate.
- **Rate sheet:** larger type (11.5 point, was 10.4), and both columns fill each page to the bottom. Unincorporated levy codes print three across instead of four to make room.
- **AI wording:** both documents and the tool now say AI helped build the tool and that no figures were generated by AI.

**Learned.** The recording copy's page setup had correct margins, but fixed width signature lines ran past them. Margins have to be measured on the finished PDF.

**Evidence and what was not tested.** [docs/tools/levy-rate-sheet.md](docs/tools/levy-rate-sheet.md), Version 1.5.0.

## Levy Rate Sheet Builder v1.4.0 (December 22, 2026)

Requested by Annette DeVoe and Ida Ekkelkamp after reviewing the printed sheet. **No levy figure changes.** The county total line no longer prints.

**Rate sheet.**
- Boxes rearranged to match their marked up copy. Every blue heading is the same width, every levy box has the same number columns, and every digit is the same width.
- County levies: no General Fund heading, indents, or total. Current Expense prints as General Fund.
- "Public utilities" is now "State Assessed Properties". The county, port, hospital, library, cemetery, and parks headings end in "LEVIES".
- School districts are alphabetical. The Port 2, Hospital 2, and Fire 9, 16, and 24 headings are no longer bold.
- One "STATE SCHOOL LEVY" line when the reports carry a single state levy, as RCW 84.52.065(2)(a) provides for 2027. The 2026 practice sheet still shows Part I, Part II, and the total, because it had two levies.
- The recording copy uses the same labels. Its box order did not change.

**Recording copy.** A fourth upload, the Total Taxes Levied Report, fills in the real, personal, and state assessed taxes. The three values are still typed.

**Learned.** The $0.02 difference the tool has been flagging is PACS rounding: this report's Grand Totals match the January 2026 certificate to the cent. It is now reported as rounding. Also, the footer of the report begins with the same words as its total line, which the reader first mistook for the total; loading the real file caught it.

**Evidence and what was not tested.** [docs/tools/levy-rate-sheet.md](docs/tools/levy-rate-sheet.md), Version 1.4.0.

## Sales Ratio Analysis: banner and disclosure text (December 21, 2026)

The banner at the top of the page named v1.5 but still described v1.4.1. It now describes v1.5. The statement about AI is also split in two, on the page, in the guide, and in every report: the math comes from the IAAO standard and the code was written with substantial help from AI, and, separately, the results are not an official determination. Danny Hagen: read together, it almost sounded like AI came up with the ratio study. **No number changes.** Found by reading the live page right after pull request 25 merged.

## Sales Ratio Analysis v1.5 (December 21, 2026)

Moves the tool to the IAAO Standard on Ratio Studies approved in September 2026, corrects and adds charts, and makes limiting change of value notices optional. **Some results change.** The median, mean, weighted mean, COD, PRD, PRB, bootstrap intervals, and time trend do not.

**What changes a result.**
- **Default modifiers.** The rule that held any move under 3 percent, to limit change of value notices, is now behind a switch that is off by default. Requested by Danny Hagen: many counties do not manage to the number of notices. The no-change zone stays on. Configurations, presets, and manifests from earlier versions load with the switch on.
- **VEI value.** Sales that do not divide evenly are grouped by the R7 method (Appendix E.5). Before, the extra sales went to the lowest groups, which is neither method the standard describes.
- **VEI verdict.** Judged by a 90 percent interval on the VEI (Appendix E.3 and Table E.7.1), in place of the 2025 draft's comparison of group intervals.
- **COD ranges.** Table 11.1: new lower bounds for six classes and five added profiles. Residential improved stays 5 to 15.
- **Median intervals.** Appendix D: interpolated for 5 to 30 sales, the published rank formula above 30. The smallest sample with an interval is now 5 sales, not 6.
- **Outlier fences.** Quartiles located as in Appendix C.4. No statistic moves unless a trimming rule is chosen.

**Corrected.**
- Presentation view: the chart of lower and higher valued homes rescaled itself, so every gap of 2 cents or more was drawn the same length, with no axis. It now has a fixed scale.
- Printed study: the fitted line on the value group chart was invisible while its label printed.
- Phones: axis text was about 3 pixels tall. Charts are drawn at the real width.
- Step 5 synopsis: when PRD and VEI both failed in the same direction it said they disagreed, and the reverse. The sign of the VEI was read backwards in that sentence only.
- Histogram labels sat up to a fifth of a bar from the edges they named.
- Step 6 note: a positive PRB outside its range was described as low value homes over-assessed. It is the reverse. The PRB card and the main reading above it were right.

**Reordered so the answer comes first.** Requested by Danny Hagen. No statistic changes, and Step 8 is untouched.
- A results panel opens after each run: what passed, what did not, what to do next. The recommended actions moved there from Step 9.
- One question, working or final values, sets the wording in every report. Saved with the configuration and manifest.
- The printed study opens with a one page summary, shows only what needs review in the body, with reasons, and moves the full tables to an appendix. Reports and Excel sort "needs review first" by default; saved configurations keep their own sort. The Excel group sheets gain a "Needs review" column.
- Neighborhoods are listed by how far the median is from the overall level, however few sales they have, with a label for how well the sales back it up: confirmed, not enough sales to confirm, or fewer than 5 sales. Danny Hagen: 2 to 5 sales in a neighborhood is normal in Washington, more cannot be created, and every recommendation is reviewed.
- Vertical equity by group is removed, with the recommended actions that rested on it. One action now covers vertical equity for the whole study. Danny Hagen: it was pointless. The overall VEI, PRB, PRD, and Spearman results do not change.
- Two new sample files, a mid size county (1,511 sales) and a small one (247), replace the 954 sale sample. Made up by `sales-ratio/validation/generate_samples.py`, which says what is off in them and why.
- BOE packet: a chosen neighborhood comes first, and long sections may cross pages, which removes most of the blank space.
- Steps 4 to 7 have one short reading each, with detail under "More on this". Strata are called groups. Step 9 is organized by audience.

**Added.** Charts of where each neighborhood moves (Step 8), every sale and the spread in each value group (Step 6), and level by neighborhood (Step 7); all groups are drawn, not the first 40. Sale counts on the histogram. Charts in the printed study and the BOE packet. The 5 percent test of level among neighborhoods (Section 11.2.1) in Step 7, the printed study, and Excel.

**Wording decisions approved December 20, 2026.** The presentation view band is the office's working target, with RCW 84.40.030 and the IAAO range beside it. Neighborhoods under 5 sales keep their modifier and are flagged "review before applying". A note by the CSV buttons points to the disclosure. The four IAAO statements that could not be confirmed then were checked against the approved text and now cite it (Appendix C, Sections 9.2 and 9.3). Two others, on how the time trend is fit, are not in this standard and no longer name IAAO.

**Evidence.** [docs/tools/sales-ratio-v1.5-validation.md](docs/tools/sales-ratio-v1.5-validation.md).

## Levy Rate Sheet Builder: empty panel on step 1 (December 21, 2026)

Found on the live site right after pull request 23 merged: before any report was loaded, an empty green bar showed under the upload boxes. It was the step 1 path panel. The page marked it hidden, but the panel's own display style overrode that. **No number changes.** The test that passed had read the hidden setting, not what was drawn, so the check now measures the panel's drawn height: 0 before any report, and shown after the practice reports load.

## Levy Rate Sheet Builder: clear paths by report (December 21, 2026)

Asked for by Danny Hagen after trying the branch with only the Certification of Levies: the tool read as if a lot of data was missing, when the January recording copy is a complete job of its own. **No printed number changes.**

**What changed.**
- Step 1 says what this round makes. Certification of Levies alone: the recording copy, with a plain note that the rate sheet is a later round and nothing more is needed today. All three reports: a choice of both documents (default), the rate sheet only (certificate already recorded in January), or the recording copy only.
- Steps 2 to 4 follow the path. On the rate sheet only path the three taxes, the signers, and the certificate date are not asked for, and the tax, order of levy, and signer checks are left out. On the recording copy path the levy code checks, the Levy code rates and Special assessments editor sections, and the rate sheet download and next steps are left out. The step 3 preview shows the document being made.
- The "Recording copy only for now" check line is gone; step 1 says it once.
- Step 2 shows the PACS totals under the six boxes (county taxable value; taxes as all levy lines less timber tax) and, as figures are typed, whether they add up to the same or the difference. The boxes are still typed from the tax roll recap: the split by property type is not in the PACS reports, and prefilling them would turn the match against PACS into PACS checked against itself. With the practice reports the guide shows the documented $0.02 tax difference, the same figure step 3 reports.
- The 11 x 17 rate sheet is no longer built while any of the three values is blank (it printed "Total Taxable Value $0"). Approved by Danny Hagen December 20, 2026. Taxes are not needed for the rate sheet.

**Evidence.** With the built in practice reports, the rate sheet and recording copy document definitions (every text, number, and layout instruction pdfmake receives) were compared as JSON between the version before this change and after it: identical for both documents. Each path was driven in headless Chrome: what step 2 asks, the step 3 lead, preview, checks, and editor sections, and the step 4 cards, messages, download buttons, and next steps. Rate sheet only with taxes blank builds the sheet; with a value blank it is refused and names the blank. No script errors and no outside requests.

**Not tested.** Real PACS reports. The Certification of Levies only path was exercised by removing the other two practice reports in the page, not by loading a single real file, so the step 1 panel text for that path was checked in code, not on screen. Browsers other than Chrome.

## Follow up fixes after the pre merge review (December 20, 2026)

Small fixes approved by Danny Hagen while reviewing pull request 23. **No published number changes.**

**What changed.**
- `LICENSE`: a note after the MIT text, saying the seal, logo, and photographs are not covered, was added and then removed in this round. Any added text stops GitHub from recognizing the file as the MIT License (it reported NOASSERTION). The exclusion stays in README.md (License) and THIRD-PARTY-NOTICES.md; LICENSE is the plain MIT text again.
- Levy Rate Sheet Builder: the "next steps" list now ends with the January 15 delivery date for the tax rolls (to the Treasurer) and the abstract (to the Auditor), citing RCW 84.52.080(4).
- `README.md` and `docs/tools/levy-rate-sheet.md`: the letter size output is described as the copy recorded with the Auditor that carries the RCW 84.52.080 certificate. The statute requires the certificate and the January 15 delivery; it does not require recording, which is Skagit practice.
- Exemption screener v3.1: phone numbers added for Chelan (509-667-6364), Garfield (509-843-3631), and King (206-296-3920). Each was read on that county's own assessor page on December 20, 2026. On screens 520 px wide or less, the middle threshold label under the income bar drops to a second row so the three labels no longer run together.
- Vibrant Cities Act page: the multi year levy sentence now names Amendment 64 (approved November 2, 1976) and Amendment 95 (approved November 5, 2002), as listed in the notes to Article VII, section 2 on the Legislature's site.

**Evidence.** Axis labels: the income bar was drawn for all 39 counties at a 360 px viewport. Before, the threshold labels touched or overlapped in all 39 (worst overlap 4 px, King). After, the smallest gap between labels on the same row is 35 px, the page does not scroll sideways, and the page made no outside requests. Wider screens are unchanged (the rule sits inside the existing 520 px media query).

**Not tested.** Real phones, Safari, and Firefox. The new phone numbers appear only in the printed result; the print window was not opened for these three counties.

## December 2026 library audit (December 19, 2026)

Every tool, page, and document in the library was audited against CLAUDE.md and docs/principles.md. Independent calculations on fictional data matched every tool's numbers. The entries below record the fixes that followed, tool by tool. Each says what changed, whether results change, and where the evidence is. Items left for the maintainer to decide are listed in the pull request for this change.

## Shared pages and documents: December 2026 audit fixes (December 19, 2026)

Note on this log: earlier changes to the exemption screener (v1, v2, v3), Levy Trends, the Remodel and Addition Worksheet, and the All Staff Agenda Builder were not recorded here. They are recorded from this release on. No past entry was rewritten.

**What changed.**
- Main page (`index.html`): fonts are now built into the file, so the page makes no outside requests. Added a skip link, a main landmark, a correct heading order, and a clear keyboard focus ring. Added a separate "Legislative modeling" section that lists the Vibrant Cities Act Impact Calculator as independent analysis by Danny Hagen, Skagit County Assessor, not a WSACA position. The sales ratio card now says which IAAO text the tool follows. The screener card says v1 and v2 are out of date. Dashes removed.
- `404.html`: a mistyped address is now matched against the list of real pages without regard to capitals, hyphens, or a missing end slash. The two folders with capital letters (`skagit/AllStaffAgendaBuilder/`, `skagit/LevyRateSheetBuilder/`) are rescued; before, they could not be.
- Skagit page: versions and status labels now match the catalog in `docs/README.md` word for word. Each "Open the tool" and "How it works" link names its tool for screen readers. The page and the guide now print with their titles.
- Make Your Own Version guide: recommends a free GitHub organization with two owners in place of a shared login (GitHub's terms allow one person per login); completes the Sync fork step (Update branch) and warns the reader to read any conflict message before discarding anything; adds linking and embedding, where a fork ends up, replacing Skagit data and branding, keeping the MIT notice and credit, and plain advice on using AI in a government office. `docs/adopting.md` now says the same things, and its contact line is the Skagit County Assessor's Office.
- `README.md`: the rental income deduction is described the way version 3 applies it, citing RCW 84.36.383(2), item (n), and the Department of Revenue special notice of June 10, 2026. The earlier text cited a subsection that does not exist and described the calculation backwards. The sales ratio section says IAAO approved its Standard on Ratio Studies in September 2026, that tool v1.4.1 follows the September 2025 exposure draft, and that v1.5 will move to the approved text. "No external dependencies" is now true with no exception. The screener is no longer described as showing what a homeowner would save.
- `docs/roadmap.md`: the next exemption threshold refresh is for tax year 2030 (thresholds are posted for 2027 to 2029), not 2028. Finished and past dated items were moved; no new dates were set.
- `docs/building-tools.md`: a short pre release checklist drawn from the audit.
- New `THIRD-PARTY-NOTICES.md` lists every embedded library and font with its license. New `.gitignore`.
- Correction to the December 18 entry for the Skagit page and guide: header text contrast of "6.9 to 1 or better at every width" holds for the Skagit page (lowest 7.85). On the guide the lowest is 5.32 to 1, at 800 px wide. Both pass WCAG AA.

**Do results change?** No. These pages compute nothing. The documents now describe what the tools already do.

**Evidence.** Headless Chrome on a local copy served the way GitHub Pages serves it: zero outside requests on the four pages; 160 of 160 internal links and anchors resolve with exact case; 29 test addresses through the new 404 page behave as intended; lowest text contrast 5.12 (main page), 7.68 (404), 6.44 (Skagit page), 7.06 (guide); no sideways scroll at 320 or 360 px; 3 px focus ring on every tab stop. Statute, Department of Revenue, and GitHub statements were re-read on the official sites on December 18 and 19, 2026.

**Lesson.** The same fact typed by hand in several places drifts within hours. Versions and statuses now use one set of words in the catalog, the README, and the Skagit page, and the pre release checklist asks for that comparison every time.

## Sales Ratio Analysis v1.4.1 (December 19, 2026)

A correction release after an outside audit of v1.4. The audit recomputed every headline statistic independently and found the arithmetic right. The problems were around it.

**Do results change?** One number can. The 90 percent interval on the median is now exact (ranks taken from the binomial distribution). It is one rank wider on each side at 257 sample sizes between 95 and 3,000 (95, 134, 196, 232, 251, 270, and so on; the full list is in the validation record) and unchanged at every other size. Anything that reads that interval can move with it at those sizes: a "not conclusive" reading, a confidence grade letter, the VEI significance step, the optional "Require interval to exclude target" rule. The median, COD, PRD, PRB, VEI, bootstrap intervals, time trend, default modifier recommendations, and secondary levers are identical to v1.4 on the same file.

**What changed.**
- Median interval ranks computed exactly. The guide called the old interval exact; it was a normal approximation.
- Sales with no neighborhood are shown as a flagged row in every neighborhood table, export, and report. They get no modifier, as before, and the tool now says so.
- The presentation view lists the neighborhoods under 5 sales it does not draw. The BOE packet marks a neighborhood under 6 sales "too few sales to judge" where v1.4 counted it as outside the range. A file under 6 sales gets numbers and no pass or fail.
- The Prepared date on the BOE packet and the dates in download file names use the local date. v1.4 used the Greenwich date, a day ahead in the evening.
- IAAO citations say plainly that the tool follows the September 2025 exposure draft. IAAO approved the final standard in September 2026. A note in the tool, the guide, and every report names the two differences (COD lower bounds for six of seven property classes, and the VEI significance step). Neither was changed; both are planned for v1.5.
- The statement that the tool was built with substantial help from AI and that its results are not an official determination is always on the page and in every report.
- Screen reader announcements for file loaded, upload error, and analysis complete; focus moves to the results after a run; a visible focus ring on every control; no sideways scroll at 360 pixels.
- The guide embeds its fonts and makes no outside request. The unused network fallback for the spreadsheet library is removed.
- Dashes removed from the page and reports. Reports say "sales", not "verified sales".

**Evidence.** docs/tools/sales-ratio-v1.4.1-validation.md. Ranks checked against SciPy for every sample size from 6 to 400,000. Twelve side by side runs of v1.4 and v1.4.1 on fictional files, workbooks compared cell by cell (164,275 cells). Tested in headless Chrome only.

**Lessons.** The v1.4 record said the median interval matched the exact one "at every sample size tested from 6 to 101". It did not at 95. A claim about every size needs a test that loops over every size and prints the count. A draft standard has to be labeled a draft everywhere it is cited. A group that cannot be judged needs its own state, not a pass or a fail.

## Property Tax Exemption Screening Tool v3.1, and v1 and v2 retired (December 19, 2026)

**What changed**
- v1 and v2 now show a short "this version is out of date" notice with a link to the current tool. The addresses still work. They do not redirect on their own, because a county may show them inside a frame; the link opens the current tool in the full window.
- v3 is now v3.1 at the same address. Fonts are embedded, so the page and the printed result make no outside requests. The footer and the printed result carry the standard AI and "not an official determination" sentence and the version number.
- Keyboard and screen reader fixes: the county list keeps focus, arrowing through answers no longer scrolls the page away, "Start over" returns focus to the county list, hints are tied to their fields, contrast raised where it measured under 4.5 to 1.
- A typed minus sign is accepted, counted as $0, and explained under the field. Zero income now shows a message instead of nothing. A "may not qualify" result stays up when the county changes.
- Citations corrected: threshold percentages are RCW 84.36.383(8) to (10); the rental income deduction is RCW 84.36.383(2)(n), one of the itemized deductions, available only when itemizing (DOR special notice, June 10, 2026). README and the docs page had described this backwards and cited a subsection that does not exist.
- County links: Columbia, Jefferson, and Ferry now go to the assessor's own pages; two past "applications open November 2026" lines removed. The forms note reflects DOR's December 2026 revisions of Forms 64 0002 and 63 0036.
- The docs page has a full yearly runbook with 14 tests and expected results.

**Do results change?** No. 429 boundary households (all 39 counties at, one dollar under, and one dollar over each threshold and the 5 percent buffer) and 31 hand built households were run through v3 and v3.1 in a browser and compared field by field: identical. Both match an independent calculator written from RCW 84.36.383, except one known rounding display case that is the same in both. All 312 embedded threshold values match the Department of Revenue tables. The one intended difference: a loss typed with a minus sign used to be counted as positive income and now counts as $0.

**Why v1 and v2 were retired:** they did not cap the rental deduction at $6,000 and did not fall back to the standard deduction when it was larger, so they could give a different level than v3 for the same household.

**Lesson learned:** the code was right and the documents were wrong. A document that describes a rule the opposite way from the code is as dangerous as a bug, because the next maintainer will "fix" the code to match it. Check the docs against the tool, and both against the statute, in the same pass. And an old version left running is still a published answer.

## Levy Rate Sheet Builder 1.3.0: guard rails from the December audit (December 19, 2026)

**What changed.** The recording copy can no longer be built or downloaded while any value or tax on step 2 is blank; the page says which are missing. The check list and the certificate now take the order of levy from the same figure. The tool reads the year from each PACS report, shows it, and warns when it does not fit the year box, when reports are from different years, or when no year can be found. The year box starts from the calendar and accepts only a four digit year. New checks compare rate times value divided by 1,000 with the taxes on every line (within 2 cents), compare the lines read with the report's own Sub-total, Total for Tax District, and Grand Totals lines, and list any line, tax area, or assessment the tool could not read. A special assessment with no current year amount is now reported instead of taking the next assessment's amount. Typed figures must be numbers, and every typed figure that differs from PACS is listed. Keyboard focus now shows on the upload boxes, every correction field has a name for screen readers, and contrast in dark mode is fixed. Both PDFs now carry one sentence saying the tool was built with substantial help from AI and what makes the figures official. The certificate heading uses a colon in place of a dash.

**Do results change? No.** The same fictional reports and the built in 2026 practice data were run through 1.2.0 and 1.3.0, and every number in both PDFs is the same (155 and 172 numbers for the fictional reports, 372 and 672 for the practice data). A negative amount now prints as -$250 where it printed $-250.

**Evidence.** docs/tools/levy-rate-sheet.md, "Version 1.3.0".

**Not tested.** No real PACS report was available. The year, totals, and unread line readers were written against fictional layouts and say "not found" when a pattern is missing. Run the real 2026 reports through before relying on them, then set `REPORT_YEAR_MEANS`.

**Lesson learned.** A green check that shows a different number from the signed page is worse than no check. One figure, one function. And a tool that reads a report should say what it could not read.

## Levy Trends v1.1: La Conner SD 2010 corrected, AI disclosure added (December 18, 2026)

**What changed.** The 2010 levied amount for La Conner SD 311 was the 2010 sheet's printed total, $2,310,433.04. The two lines above that total add to $2,641,766.04, and the certified rate times the district's value agrees with the sum. The tool now carries the sum, records the correction beside the data, and shows a note on the district's page. The page now says it was built with substantial help from AI and is not an official determination; the certified levy sheets are the official record. It shows a version and a last updated date for the first time. Upper Skagit Library's 2017 jump now carries the explanation the tool already had (the Town of Concrete joined the district). The glossary says the major and junior groups are the tool's own and cites RCW 84.52.043 for the legal ones. The assessed value boxes refuse entries that are not a plain dollar amount of at least $1,000, with a reason. A missing value reads "no data". The update runbook now lists everything a new tax year touches, including the 2027 change to a single state levy rate (RCW 84.52.065, 2026 c 163), and the docs carry a check script.

**Do results change? Yes, for 2010 only.** La Conner SD 311 since 2010 goes from up 16.7 percent to up 2.1 percent. The 2010 county total goes from $161.5 million to $161.8 million, so the 2026 headline reads "Doubled from $161.8 million" and "up 4.4% per resident" (was 4.6). The school districts' 2010 share goes from 31.8 to 32.0 percent. The countywide average rate since 2010 reads down 8.2 percent (was 8.0). No other figure moved.

**Evidence.** 631 views compared before and after, and the changed figures recomputed by a separate script. docs/tools/levy-trends.md, "Validation" and "Source data corrections".

**Earlier changes not recorded here before.** October 14, 2026: Fidalgo Parks 2010 assessed value corrected after public feedback. November 10, 2026: special assessment totals for 2024 and 2025 corrected. The My property view was added after first publication in September 2026.

**Lesson learned.** Rate times value against the levy catches a bad total as well as a dropped digit. A 14 percent gap sat on a known list instead of being traced. Trace every gap that is not a joint district.

## Remodel Worksheet v1.4.1, All Staff Agenda Builder v1.1, and Vibrant Cities Act calculator: audit fixes (December 19, 2026)

**Remodel and Addition Worksheet v1.4.1 (internal, in calibration).** Results do not change. Fonts are embedded, so the page makes no outside requests. The page and the printed worksheet now say the tool was built with substantial help from AI and that its results are not an official determination; the appraiser of record decides. A plain warning appears when the suggested effective year built is earlier than the year built. All 46 inputs have labels, dates use local time, and the input limits the fields state are enforced (whole years, at least 100 square feet, other baths 0 to 9). The methodology note now says which parts have a source (the Department of Revenue guidance "Effective Age on Improved Property with an Addition") and which are Skagit working values with no published source. Evidence: 27 fictional cases gave identical results in v1.4.0, v1.4.1 and an independent calculator. Lesson: say plainly when a setting is office judgment, and never cite a book without a page.

**All Staff Agenda Builder v1.1.** JSZip 3.10.1, jsPDF 2.5.1 and the font are embedded, so the page makes no outside requests and both downloads work with no internet connection. The date standardizer no longer turns fractions and ratios into dates (54 test strings pass; 20 were wrong before). The page now reports roster lines it cannot read, lists characters the PDF cannot print before saving, refuses to save a PDF that would overprint its footer, checks backup files before loading them, and no longer scrolls sideways on a phone. One visible change: the date line in the PDF header may print slightly smaller so it never runs under the name. Lesson: a tool that hides a button when something fails to load teaches nobody what went wrong; say it on the page.

**Vibrant Cities Act Impact Calculator (independent analysis, not a WSACA position).** Calculator results do not change except "median", which is now the true median for groups with an even count (24 of 7,195 workbook cells moved on the test roll, all medians; all 51 match numpy.median). The school levy share in scenario W2 is corrected from 36 percent of a $24.5 million estimate to about 46 percent of the $19,132,721 certified for 2026, with the year of each figure stated. The page now says in several places that it is a first year, static model with no behavior change, gives the supporters' case beside the administrability concerns without endorsing either, and rewords lines that read as argument. New warnings: repeated account numbers, blank values read as zero, a stale levy amount, and results that no longer match the inputs. A refused file now clears earlier results. Evidence: 6,805 values matched an independent model before and after. Lesson: a model that measures only the cost side must say what it does not measure.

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
