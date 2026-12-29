# Low Value Exemption Calculator

**Live:** [/legislative-modeling/low-value-exemption/](https://mav2clu50.github.io/WSACA/legislative-modeling/low-value-exemption/)
**Audience:** legislators, assessors, treasurers, and special assessment districts
**Status:** v1.2, live but not yet listed on the home page or the Skagit page, analysis by the proposal's author, December 2026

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
| **To start:** `assessed_value` for each taxed account at $25,000 or less, plus the county's total taxable value and average levy rate, typed in | How much tax shifts, what it adds to a home, how many are newly exempt, other thresholds |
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

**Totals are worked out from the file:**

- Property tax is its own column when that has amounts in it. If not, it is total taxes less special assessments. The page tests this on accounts with no taxable value, which should owe exactly their special assessments.
- An account with a tax bill and no value (666 in the December 2026 download) gets a taxable value of its bill divided by its levy code's rate.
- Rows that repeat an account with the same values are counted once.
- The page lists each of these when it happens.

**Levy rate sheet (PDF).** A levy line is used only if its value times its rate gives its tax. For Skagit, the levies in each code come from Tax District Levy Trends and the rates come from the sheet, and a levy code is used only if its levies add up to the rate printed for it. The 2026 sheet and the sheet made by the Levy Rate Sheet Builder both read in full: 66 levies, 107 of 107 codes. Other counties get one rate for each levy code, which gives the shift by levy code but not by levy. A scanned sheet cannot be read.

**Levy rates file,** one row for each levy in each levy code: `levy_code`, `district`, `rate`, and an optional `rate_limit`. "Use Skagit County 2026 rates" loads 66 levies in 107 codes from Tax District Levy Trends. Every code adds to its certified rate within $0.002. School levies and Hospital District 2 are split into parts, because a cap applies to one part and not the other. Update them each year with Levy Trends.

## Typing the numbers in

For a county that cannot get a file, "Type in the numbers" in step 2 asks for the total taxable value, the total property tax, and the median, then the count, value, and special assessments of taxed accounts at or under the threshold that median gives. It covers that one threshold. Types of property are optional and show who pays.

The page turns the numbers into a stand in roll with the same counts and values, so typed numbers and files use the same math. The shift is spread at the county average rate, with no results by levy code or levy. An average that does not fit its row, or totals that make an impossible rate, are refused with the reason.

## The report

About two letter pages, and one or two from typed numbers. It shows the county, which is filled in from the roll or the levy sheet when either one names it, and has to be chosen before the report is made. "Print the report" and the browser's own print command both print the report, not the page. It lists 14 levies and 14 levy codes. The workbook has them all.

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

Not checked: city caps, which depend on whether the city annexed to a fire or library district; port and state levies; and the $5.90 and 1 percent limits. For Skagit in 2026 the highest levy code, 0910, has about $4.53 of levies under the $5.90 limit. Other counties enter caps in the `rate_limit` column of a rates file. A sheet with only a rate for each levy code, or typed numbers, cannot show caps, and the report says so.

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

**Not tested:** another county's real roll or levy sheet, Microsoft Excel, and browsers other than Chrome.

## Updating

Change the version above the page title and `VERSION` in the script. When a bill is filed, compare it with the table on the page. Then update `docs/README.md`, `README.md`, the home page, the Skagit page, and the changelog.
