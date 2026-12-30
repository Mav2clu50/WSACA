# Personal Property Exemption Calculator

**Live:** [/legislative-modeling/personal-property-exemption/](https://mav2clu50.github.io/WSACA/legislative-modeling/personal-property-exemption/)
**Audience:** legislators, assessors, and businesses
**Status:** v1.6, live but not yet listed on the home page or the Skagit page, independent analysis, December 2026

> Raising this exemption is a 2027 priority of county assessors and WACO. The calculator is the work of Danny Hagen, Skagit County Assessor. WSACA has not reviewed or endorsed it.

## What it answers

Today's $15,000 personal property exemption (RCW 84.36.110(2)) is only for a head of family. If every business got $50,000 instead, how much tax would shift, and who would pay it? It tests what county assessors are asking for, not the wording of any one bill.

## Who gets the exemption

- Every business personal property account (type P). Today's exemption is only for a head of family, so LLCs, corporations, and partnerships cannot use it. They file a listing and are taxed from the first dollar, even under $15,000. The calculator has always counted them that way, and it assumes the new exemption is open to all of them.
- One for each owner, or one for each account, by a checkbox. With names and no owner number, two spellings are two owners.
- An assessed value $15,000 or less above the taxable value is read as today's head of family exemption, and the new amount replaces it. A larger gap is another exemption and stays. An account under $500 with no taxable value is exempt under RCW 84.36.015 and stays that way.
- An exempt owner signs an affidavit instead of filing a listing. This affects only the time saved, not the tax.
- An owner's leftover value is spread across the accounts in proportion to taxable value.

## The files

One column is enough to start. Each addition shows more, and the page lists what the loaded data can and cannot show.

| Data | What it shows |
|---|---|
| **To start:** `taxable_value` for each business account, plus your county. Its total taxable value and average rate come from the state's 2025 report unless you load a levy sheet or type them | How much tax shifts, what it adds to a home, how many owe nothing, other amounts |
| `assessed_value` | Today's head of family exemption counted first |
| `owner_id` | One exemption for each owner |
| Every account in the county, with `account_type` (R, M, P, S) | Who else pays, with no total to type |
| `land_use_code` | Who pays, by type of property |
| `levy_code` and `property_tax` | The shift by levy code, with no rate to type |
| Levy rates | The shift for each levy, and the closest answer for a home |

A small file likely runs high, because it cannot show who is already exempt. The page and every export say so. On the made up sample at $50,000: one column gives $531,037 and $22.35 a home. Everything gives $476,122 and $19.22.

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

**Other county downloads read as they come:**

| County | File | How it is read |
|---|---|---|
| Pierce | Tax account zip (`tax_account.txt`), 28 columns with no names | The first of its two tax years, the one being billed. PERS is business, MOBIL is a mobile home, SAPP or SARP is state assessed. It has no tax amounts, so the state's average rate for the county is used. Its appraisal account file has no taxable values and is refused with a note |
| Clark | PACS open data zip, or its files unzipped and dropped together | Four tables are joined by property number: PropAbstractVw, ValueMktTaxVw, PropTaxAreaMillage, and PropLandVw. The year is the one in the levy rate table, and tax is taxable value times that rate. State assessed accounts are not in it |

Neither one has owner names, so each account gets its own exemption and the results can be inflated. The page and report say so beside the results. In the December 2026 Skagit download, going from one for each account to one for each owner cut the tax that moves from $721,317 to $495,583, and the accounts that would owe nothing from 1,136 to 843. If a county changes its layout, update `loadPierce` or `loadClark`.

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
| County staff, Assessor and Treasurer together | 45 | 5 | $50 |

| Mail for each account | Pieces a year | Cost for each |
|---|---|---|
| Change of value notice | 1 | $1.00 |
| Tax statement | 1 | $1.00 |
| Reminder, for the second half or past due tax | 1 | $1.00 |

This assumes the wording county assessors want: an exempt owner signs an affidavit each year that their business personal property is under the limit, and files no listing. If a bill passes with a different filing rule, change the minutes to match.

- **The minutes are starting estimates, not a study.** No Washington time study was found. The 45 staff minutes are the Skagit County Assessor's. The 2 hours for a business is the low end of what one tax preparer (Tax Shark Inc.) says the listing takes, and that page gives no source. The rest are placeholders. A county should put in its own.
- **$50 an hour is a round figure** chosen by the Skagit County Assessor. For comparison, average pay and benefits are $47.39 in private industry and $67.79 in state and local government (Bureau of Labor Statistics, Employer Costs for Employee Compensation, September 2026). At the federal figure for government, the staff line would be about a third higher.
- **The $1.00 for each piece** is $0.78 metered postage (July 12, 2026) and an estimate of $0.22 for paper and printing. A county that sends statements by email, or presorts its mail, pays less.
- **Change of value notices:** RCW 84.40.045 requires them only for real property. A county that does not send them for personal property should enter 0.
- The listing form is not counted, because the affidavit would take its place in the mail.
- The page also counts the accounts whose yearly bill is less than this time is worth.
- Businesses that would owe less, but not zero, still file a listing, so no time is counted for them.
- Tennessee's experience is a caution on staff time. After it let small businesses certify instead of itemize, owners reported saving time, but most assessors there told the state's advisory commission that their own costs did not change ([June 2026 memo](https://www.tn.gov/content/dam/tn/tacir/commission-meetings/2026june/2026June_Tab9PersonalPropertyTax_Memo.pdf)).

## Small businesses that pay today

The page and report count the accounts at $15,000 or less that get no exemption now, the tax they pay, and how many would owe nothing. They also split the shift in two: opening $15,000 to every business, then raising it. In the December 2026 Skagit download, 19 business accounts have the head of family exemption and 602 taxed accounts at $15,000 or less do not. Those 602 pay $40,349. At $50,000, 469 of them would owe nothing, and the rest belong to owners whose accounts add up to more. When the file has an exemption code (HOF), the code decides who has the exemption.

## Typing the numbers in

For a county that cannot get a file, "Type in the numbers" in step 2 asks for the total taxable value, the total property tax, and the count and taxable value of business accounts in five sizes. The sizes break at $15,000, $25,000, $50,000, and $100,000, so the amounts in step 3 have to be from that list. With those, the result is exact: everything at or under the amount is exempt, and each account over it saves the amount. Types of property are optional and show who pays.

The page turns the numbers into a stand in roll with the same counts and values, so typed numbers and files use the same math. The shift is spread at the county average rate, with no results by levy code or levy. An average that does not fit its row, or totals that make an impossible rate, are refused with the reason.

## The state's figures

Choosing a county brings in figures from the Department of Revenue's [Property Tax Statistics 2025](https://dor.wa.gov/about/statistics-reports/data-statistics/property-tax-statistics/property-tax-statistics-2025), for taxes due in 2025. They fill only what the county has not loaded or typed:

- **Total taxable value**, when the file holds part of the county.
- **Average rate**, when there is no tax in the file and no levy rates. It is property tax due divided by taxable value, so it can differ by a few cents from the average rate the report prints.
- **Levies at a rate cap**, when no rate limits are loaded: 86 levies in 24 counties within half a percent of the highest legal rate. A district in two counties is listed in each.

The page and report say when a figure is the state's.

**The loss at each capped levy is an estimate.** It is the levy times the share of value the whole county would lose. The tax that shifts and the home figure still include it, and the page says so. It can run low, because small accounts are not spread evenly and a levy can reach its cap after 2025. For Skagit at $50,000 it gives $28,000 from one levy, and the levy by levy count gives $51,631 from three. Two emergency medical levies printed above $0.50, in Cowlitz and Pacific counties, are left out because the rate does not fit the cap.

**Each year,** replace `STATE` in the script from the new report. In the 2025 report the tables are: Total Assessed Value of All Taxable Property by County (report page 30), Comparison of Property Tax Levies by County (page 39), and Levy Detail, parts 1 to 3 (pages 47 to 93). Compare the levies read with each county total in the report, then keep those at 99.5 percent of the cap or more. All 1,645 levies in the 2025 report were read, and they add up to its county totals.

## The report

About two letter pages, and one or two from typed numbers. It shows the county, which is filled in from the roll or the levy sheet when either one names it, and has to be chosen before the report is made. "Print the report" and the browser's own print command both print the report, not the page. It names the districts that would lose money in the first paragraph. It lists up to 8 levies and 8 levy codes, or 4 when it carries the note about owners with several accounts. The workbook has them all.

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

## Every county, a first look

The page has a summary for each of the 39 counties, with no file to load. Select a county to see it, print it on one page, or download it. The whole list prints on two pages or downloads as a CSV. Every figure is a rough estimate for a $50,000 exemption, using taxes due in 2025.

**What the state gives for each county:** the number of personal property accounts ([2025 Comparison of County Assessor Statistics](https://dor.wa.gov/about/statistics-reports/data-statistics/comparison-county-assessor-statistics-reports/2025-comparison-county-assessor-statistics)), and their total value, the county's taxable value, its property tax, and its levies at a rate cap ([Property Tax Statistics 2025](https://dor.wa.gov/about/statistics-reports/data-statistics/property-tax-statistics/property-tax-statistics-2025)). It does not give the size of each account or its owner.

**Method.** Account sizes in a county are taken to follow a lognormal curve.

1. The curve's average is the county's own: total value divided by accounts. King's is $765,000 and Garfield's is $90,000.
2. Its spread, the standard deviation of the log, is set so the curve gives the value that $50,000 takes off in each county with a public file: Skagit 2.027, Clark 2.354, Pierce 2.423. The estimate uses the middle of the three, 2.268.
3. The value exempted is the expected smaller of the account and $50,000, times the accounts, times 0.684 for one exemption for each owner.
4. The tax is that share of the county's property tax. The loss at each capped levy is the same share of the levy.

**Owners with several accounts can inflate the numbers.** The state counts accounts, not owners. The 0.684 is Skagit's: one for each owner takes off 68.4 percent of what one for each account does. No other county file found has owner names. The bottom of the range uses the widest spread with one for each owner. The top uses the narrowest with one for each account.

**How close it is.** Each of the three counties was predicted from the other two, before owners are counted. It came out 21 percent low for Skagit, 17 percent high for Pierce, and 10 percent high for Clark. One flat average for every county, the first version tried, missed by 27, 15, and 35 percent. Three counties are too few to stand for the state. King County, the smallest counties, and farm counties are the least certain.

The statewide middle figure is $23.7 million a year, with a range of $21.2 million to $40.4 million.

**Each year,** update `EST` with `STATE`. The total value is Personal Property Assessed Value for State Levy, plus farm machinery for local levies, less farm machinery for the state levy (report pages 2 and 3). The 39 counties add to the total the report prints for local levies.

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

Checked for v1.5 on the real Pierce and Clark downloads of December 2026, exactly as they come: a separate script worked out 72 figures from the raw files for both calculators and every amount, with no mismatches. At $50,000 Pierce comes to $2,872,807 and Clark to $2,154,581, with one exemption for each account. Every earlier check was run again, with no mismatches, and no Skagit figure with levy rates changed. Also tried: the state report loaded as a levy sheet (refused), a county chosen or changed after the results, state totals typed over, and Clark's files unzipped. All four reports print on 2 pages.

The county summaries were recomputed in a separate script from the state figures: 312 figures, no mismatches.

Checked for v1.6: the new time and mailing figures were recomputed from the real Skagit files in a separate script. With the earlier ones that is 171, with no mismatches, and every earlier check was run again. No tax figure changed. Both Skagit reports print on 2 pages.

**Not tested:** the minutes themselves, another county's real levy sheet, Microsoft Excel, and browsers other than Chrome.

## Updating

Change the version above the page title and `VERSION` in the script. When a bill is filed, compare it with the table on the page. Then update `docs/README.md`, `README.md`, the home page, the Skagit page, and the changelog.
