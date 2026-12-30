# Low Value Exemption Calculator

**Live:** [/legislative-modeling/low-value-exemption/](https://mav2clu50.github.io/WSACA/legislative-modeling/low-value-exemption/)
**Audience:** legislators, assessors, treasurers, and special assessment districts
**Status:** v1.6, live but not yet listed on the home page or the Skagit page, analysis by the proposal's author, December 2026

> The proposal is a 2027 priority of county assessors, treasurers, and WACO. Danny Hagen, Skagit County Assessor, proposed it and made this calculator. WSACA has not reviewed or endorsed the calculator.

## What it answers

If the $500 exemption in RCW 84.36.015 rises to 2 percent of a county's median residential value, how much tax shifts, and who pays it?

## Who gets the exemption

- Threshold = median x percent, rounded to the nearest $1,000. An account assessed at or under it is exempt. Each account is tested by itself.
- State assessed accounts and accounts fully exempt under another law are never counted.
- "Keep today's exceptions" leaves out current use and forest land (DOR codes 83, 88, 94, 95, a current use adjustment, a timber land value, or `preferential` = Y) and any account with a taxable value below its assessed value, following RCW 84.36.015(2). The proposal does not say whether these stay.
- "Leave out business personal property" avoids counting accounts twice if the personal property exemption also passes.
- Special assessments are fixed charges. They are reported as no longer billed, apart from the shift.
- The three year reset, the Department of Revenue's role, and "never goes down" come from the author. Confirm them against the bill when it is filed.

## The files

One column is enough to start. Each addition shows more, and the page lists what the loaded data can and cannot show.

| Data | What it shows |
|---|---|
| **To start:** `assessed_value` for each taxed account at $25,000 or less, plus your county. Its total taxable value and average rate come from the state's 2025 report unless you load a levy sheet or type them | How much tax shifts, what it adds to a home, how many are newly exempt, other thresholds |
| `taxable_value` | Senior and other partial exemptions left out |
| `preferential` or `land_use_code` | Current use and forest land left out |
| `special_assessments`, or one column for each charge with a name that begins with `sa_` | What districts would no longer bill |
| `unpaid` | How many have an unpaid balance |
| Every account in the county, with `account_type` (R, M, P, S) | Who else pays, with no total to type |
| `land_use_code` | Who pays, by type of property |
| `levy_code` and `property_tax` | The shift by levy code, with no rate to type |
| Levy rates | The shift for each levy, and the closest answer for a home |

A small file likely runs high, because it cannot show who is already exempt. The page and every export say so. On the made up sample at $9,000: one column gives $73,941 and $3.10 a home. Everything gives $60,762 and $2.54.

These names in Skagit's AssessorData.txt are read without changes:

| Download | Used as |
|---|---|
| Parcel Number, PropType, Levy Code | `account_id`, `account_type`, `levy_code` |
| Assessed Value, Taxable Value | the same |
| Total Taxes, less Tot Special Assessments | property tax billed, and a check on the levy rates. General Taxes is an empty column in the download |
| Tot Special Assessments | `special_assessments` |
| Land Use | type of property, from the DOR code in parentheses |
| Exemptions, Current Use Adjustment, Timber Land Value | today's exceptions |
| Owner Name | grouping business accounts by owner |
| Tax Year | the year with the most rows is kept |
| Inactive Date | inactive accounts with no value are left out |

Pipe and tab files are read with no quote handling, because legal descriptions hold inch marks. A line with the wrong number of columns is skipped and counted. A zip is opened in the browser. Several files can be dropped at once. The Land and Improvements files hold no account values, so they are named and set aside. Nothing is sent anywhere, and the page holds no account data.

**Other county downloads read as they come:** Pierce County's tax account zip and Clark County's PACS open data zip. How each is read is in the [personal property page](personal-property-exemption.md). Neither has special assessments. If a county changes its layout, update `loadPierce` or `loadClark`.

**Totals are worked out from the file:**

- Property tax is its own column when that has amounts in it. If not, it is total taxes less special assessments. The page tests this on accounts with no taxable value, which should owe exactly their special assessments.
- An account with a tax bill and no value (666 in the December 2026 download) gets a taxable value of its bill divided by its levy code's rate.
- Rows that repeat an account with the same values are counted once.
- The page lists each of these when it happens.

**Levy rate sheet (PDF).** A levy line is used only if its value times its rate gives its tax. For Skagit, the levies in each code come from Tax District Levy Trends and the rates come from the sheet, and a levy code is used only if its levies add up to the rate printed for it. The 2026 sheet and the sheet made by the Levy Rate Sheet Builder both read in full: 66 levies, 107 of 107 codes. Other counties get one rate for each levy code, which gives the shift by levy code but not by levy. A scanned sheet cannot be read. A PDF with no levies in it is refused, and any rates loaded before it stay.

**Levy rates file,** one row for each levy in each levy code: `levy_code`, `district`, `rate`, and an optional `rate_limit`. "Use Skagit County 2026 rates" loads 66 levies in 107 codes from Tax District Levy Trends. Every code adds to its certified rate within $0.002. School levies and Hospital District 2 are split into parts, because a cap applies to one part and not the other. Update them each year with Levy Trends.

## Time and mailing saved

The page and the report show the hours a year that owners and county staff would save, the mail the county would not send, and what each is worth. Hours = accounts that would owe nothing x (minutes now less minutes still needed) / 60. Every box can be changed, and clearing the minutes now leaves that line out.

| Whose time | Minutes now | Minutes after | Cost per hour |
|---|---|---|---|
| Business owners | 120 | 10 | $50 |
| Property and mobile home owners | 30 | 0 | $50 |
| County staff, Assessor and Treasurer together | 45 | 10 | $50 |

| Mail for each account | Pieces a year | Cost for each |
|---|---|---|
| Change of value notice | 1 | $1.00 |
| Tax statement | 1 | $1.00 |
| Reminder, for the second half or past due tax | 1 | $1.00 |

Assessors would still value these accounts, so some staff time stays. This assumes a business signs a short affidavit in place of its listing, the wording county assessors want for the $50,000 exemption. The low value proposal does not say so.

- **The minutes are starting estimates, not a study.** No Washington time study was found. The 45 staff minutes are the Skagit County Assessor's. The 2 hours for a business is the low end of what one tax preparer (Tax Shark Inc.) says the listing takes, and that page gives no source. The rest are placeholders. A county should put in its own.
- **$50 an hour is a round figure** chosen by the Skagit County Assessor. For comparison, average pay and benefits are $47.39 in private industry and $67.79 in state and local government (Bureau of Labor Statistics, Employer Costs for Employee Compensation, September 2026). At the federal figure for government, the staff line would be about a third higher.
- **The $1.00 for each piece** is $0.78 metered postage (July 12, 2026) and an estimate of $0.22 for paper and printing. A county that sends statements by email, or presorts its mail, pays less.
- **Change of value notices:** RCW 84.40.045 requires them for real property and has no exception for low value accounts. Saving those notices takes a change to that law too. The proposal does not mention it.
- The page also counts the accounts whose yearly bill is less than this time is worth.
- Businesses that would owe less, but not zero, still file a listing, so no time is counted for them.
- Tennessee's experience is a caution on staff time. After it let small businesses certify instead of itemize, owners reported saving time, but most assessors there told the state's advisory commission that their own costs did not change ([June 2026 memo](https://www.tn.gov/content/dam/tn/tacir/commission-meetings/2026june/2026June_Tab9PersonalPropertyTax_Memo.pdf)).

## Special assessments by charge

When the file is the whole county, the page and report show the share of all special assessments that would no longer be billed. For the December 2026 Skagit download at $11,000, that is $69,954 of $12,428,278, or 0.563 percent.

A file with a column for each charge (names beginning `sa_`) gives an exact breakdown. The Skagit download has only one total for each account, so for Skagit the page matches flat charges by amount:

| Charge | 2026 amount | Source |
|---|---|---|
| County drainage utility | $123.60 for a home, $20.60 for undeveloped land | Skagit County Code 12.19: $120 plus 3 percent for 2026. The $20 for undeveloped land is worked out from news reports that a $10 charge was doubled |
| Clean water | $53 for a home | Skagit Valley Herald, June 2024 |
| Skagit Conservation District | $5 a parcel | Skagit Valley Herald, October 2024 |
| State forest fire protection | $17.50 a parcel | RCW 76.04.610 |
| Landowner contingency fund | $6 a parcel | Worked out from the billed amounts. RCW 76.04.630 allows up to $7.50 |

A total is split only if exactly one combination of these makes it, and no total has two. At $11,000, 1,728 of 2,195 accounts match, holding 82 percent of the dollars. The other $12,862 is in the last row. It holds every dike, drainage, and lake district charge, and may hold some of the charges above where one was billed by acre or with a district charge. So the named rows can run slightly low, and the last row slightly high. Shares are of each charge's total on the 2026 levy rate sheet. That sheet's special assessments add to $11,528,548, less than the $12,428,278 in the download, and the difference has not been explained.

Update the amounts and totals in `SKAGIT_SA` each year.

## Typing the numbers in

For a county that cannot get a file, "Type in the numbers" in step 2 asks for the total taxable value, the total property tax, and the median, then the count, value, and special assessments of taxed accounts at or under the threshold that median gives. It covers that one threshold. Types of property are optional and show who pays.

The page turns the numbers into a stand in roll with the same counts and values, so typed numbers and files use the same math. The shift is spread at the county average rate, with no results by levy code or levy. An average that does not fit its row, or totals that make an impossible rate, are refused with the reason.

## The state's figures

Choosing a county brings in figures from the Department of Revenue's [Property Tax Statistics 2025](https://dor.wa.gov/about/statistics-reports/data-statistics/property-tax-statistics/property-tax-statistics-2025), for taxes due in 2025. They fill only what the county has not loaded or typed:

- **Total taxable value**, when the file holds part of the county.
- **Average rate**, when there is no tax in the file and no levy rates. It is property tax due divided by taxable value, so it can differ by a few cents from the average rate the report prints.
- **Levies at a rate cap**, when no rate limits are loaded: 86 levies in 24 counties within half a percent of the highest legal rate. A district in two counties is listed in each.

The page and report say when a figure is the state's.

**The loss at each capped levy is an estimate.** It is the levy times the share of value the whole county would lose. The tax that shifts and the home figure still include it, and the page says so. It can run low, because small accounts are not spread evenly and a levy can reach its cap after 2025. For Skagit at $11,000 it gives $7,300 from one levy, and the levy by levy count gives $9,394 from three. Two emergency medical levies printed above $0.50, in Cowlitz and Pacific counties, are left out because the rate does not fit the cap.

**Each year,** replace `STATE` in the script from the new report. In the 2025 report the tables are: Total Assessed Value of All Taxable Property by County (report page 30), Comparison of Property Tax Levies by County (page 39), and Levy Detail, parts 1 to 3 (pages 47 to 93). Compare the levies read with each county total in the report, then keep those at 99.5 percent of the cap or more. All 1,645 levies in the 2025 report were read, and they add up to its county totals.

## The report

About two letter pages, and one or two from typed numbers. It shows the county, which is filled in from the roll or the levy sheet when either one names it, and has to be chosen before the report is made. "Print the report" and the browser's own print command both print the report, not the page. It names the districts that would lose money in the first paragraph. It lists up to 8 levies and 8 levy codes, or 3 of each when it also lists special assessments by charge. The workbook has them all.

## Rate caps

A levy at the highest rate the law allows cannot raise its rate, so it collects less instead of shifting the tax. The page and the report give these levies their own section.

| Levy | Highest rate per $1,000 | Authority |
|---|---|---|
| School enrichment | $2.50, or a limit per student if that is lower | RCW 84.52.0531 |
| Hospital district, regular levies | $0.75 | RCW 70.44.060 |
| Library district | $0.50 | RCW 27.12.050 |
| Emergency medical | $0.50 | RCW 84.52.069 |
| Fire district | $1.50 | RCW 52.16.130 to 52.16.160 |
| Cemetery district | $0.1125 | RCW 68.52.310 |
| County, and county road | $1.80, and $2.25 | RCW 84.52.043 |
| Conservation futures | $0.0625 | RCW 84.34.230 |

In 2026 three Skagit levies are at their caps: Mount Vernon School District enrichment, Hospital District 2 general, and Upper Skagit Library.

The school and hospital caps were read in the RCW. The rest come from the Department of Revenue's list of statutory maximum rates and general knowledge of the statute, and none of those levies is close to its cap. The levy officer should confirm the table each year.

Not checked: city caps, which depend on whether the city annexed to a fire or library district; port and state levies; and the $5.90 and 1 percent limits. For Skagit in 2026 the highest levy code, 0910, has about $4.53 of levies under the $5.90 limit. Other counties enter caps in the `rate_limit` column of a rates file. With no limits loaded, the state's list stands in.

## How the shift is calculated

1. For each levy: dollars = rate x taxable value of every account in its codes. New rate = dollars / (taxable value less value exempted), stopped at the rate limit if there is one.
2. An account's tax is its taxable value x the sum of the rates in its levy code, before and after.
3. A levy code with no rates loaded uses the rate on its own bills, as if it were one levy.
4. With no levy rates, each code uses the rate on its bills, or the average rate typed in, and every rate rises by the same percentage.
5. A file with no taxed real property over $100,000, or one that adds to less than about 90 percent of the total typed in, is treated as part of a county. The rest is the typed total less the file, taxed at the average rate.
6. The home figure weights each levy code by its single family accounts. Without them, it is the tax that shifts divided by the taxable value left, times the home value.

Not modeled: seniors' extra exemption from voted levies, levies that cross the county line (including the state's), the $5.90 and 1 percent limits, and any change in behavior. The Skagit download carries next year's values beside this year's bills, so today's values are taxed at this year's rates.

## Validation

Checked December 29, 2026:

- A separate Python script recomputed both calculators on the made up sample county (27,175 accounts), for three amounts each, with and without levy rates, and with each main option on and off. All 240 figures match to half a cent, and tax collected before and after balances.
- A stand in for the county download was made up with the same names and layout: 83,646 accounts, 71 columns, Windows-1252, zipped, with quote marks and 25 rows from an old year. It loaded to the exact total in about half a second, and Skagit's rates matched its billed tax.
- Eleven levels of data, from one column to everything, were recomputed the same way for both calculators: 405 figures, no mismatches. Each level also made its report, workbook, and account file.
- Also tried: a one column file with no header, an Excel file with two sheets, a missing or impossible county total, a whole county with no account type (refused), a rates file with two rates for one district (refused), a rates file covering one levy code, a wrong file, both report downloads, the workbook (opened with openpyxl), and phone width.

Checked again for v1.1 on the real Skagit download of December 2026 and the 2026 levy rate sheet: a separate script recomputed 45 figures from the raw file, with no mismatches. The value in the file came to 100.6 percent of the total on the levy sheet, and the levy rates to 101.9 percent of the property tax billed.

Checked for v1.2: 58 figures from typed numbers recomputed by hand arithmetic in a separate script, no mismatches, and every earlier check run again. The report from the real Skagit files went from 6 pages to 2.

Checked for v1.3: the hours, their value, and the count of accounts billed less than that time is worth were recomputed from the real files in a separate script, for all three amounts in both calculators. With the earlier figures that is 108, with no mismatches. Every earlier check was run again, and tax figures did not change. Also tried: each time box cleared, and minutes after larger than minutes now (refused). Both reports from the real files print on 2 pages.

Checked for v1.4: the new figures below were recomputed from the real files in a separate script, for every amount and threshold. With the earlier ones that is 159, with no mismatches. Every earlier check was run again, and no tax figure changed. Both reports from the real files print on 2 pages.

Checked for v1.5 on the real Pierce and Clark downloads of December 2026, exactly as they come: a separate script worked out 72 figures from the raw files for both calculators and every amount, with no mismatches. At a threshold of $11,000 Pierce comes to $472,533 and Clark to $226,810. Every earlier check was run again, with no mismatches, and no Skagit figure with levy rates changed. Also tried: the state report loaded as a levy sheet (refused), a county chosen or changed after the results, state totals typed over, and Clark's files unzipped. All four reports print on 2 pages.

Checked for v1.6: the new time and mailing figures were recomputed from the real Skagit files in a separate script. With the earlier ones that is 171, with no mismatches, and every earlier check was run again. No tax figure changed. Both Skagit reports print on 2 pages.

**Not tested:** the minutes themselves, another county's real levy sheet, Microsoft Excel, and browsers other than Chrome.

## Updating

Change the version above the page title and `VERSION` in the script. When a bill is filed, compare it with the table on the page. Then update `docs/README.md`, `README.md`, the home page, the Skagit page, and the changelog.
