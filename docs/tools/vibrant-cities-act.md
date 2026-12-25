# Vibrant Cities Act Impact Calculator

**Live:** [/legislative-modeling/vibrant-cities-act/](https://mav2clu50.github.io/WSACA/legislative-modeling/vibrant-cities-act/)
**Audience:** legislators, city officials, assessors, and anyone following the bill
**Status:** v2.0, independent analysis, December 2026 (last revised December 24, 2026)

> **Not a WSACA position.** This page is independent analysis by Danny Hagen, Skagit County Assessor. It is hosted in this library because that is where assessors share tools, but WSACA has not reviewed, endorsed, or supported it, and it does not speak for WSACA or any member. It takes no position on the Vibrant Cities Act. It tries to show what the bill would do.

## What it is

The Vibrant Cities Act (draft of September 15, 2026) would let a city, county, school district, or PUD exempt buildings from a property tax levy, so the same levy falls on land. This page:

- shows what that would do in Mount Vernon, using Skagit County's 2026 assessment roll (summary figures and charts only), switchable between the three designs and the bill as written;
- gives any county a calculator to run its own city from one CSV pulled from its CAMA system;
- sets out, side by side and without endorsing either, the case supporters make for the bill (from Sightline Institute's December 2025 policy explainer) and the administrability concerns the author raises, with a short note on what the published evidence can and cannot say;
- runs the draft as written on the same roll (a city regular levy, and a city reaching the school district's enrichment levy) and lists each section that could not be administered as drafted, with a proposed amendment;
- includes the full analysis (administrability, Assessor's Office cost, Mount Vernon results) and proposed amendments that would let assessors administer the bill.

It is the first page in `legislative-modeling/`, a folder for modeling the effects of proposed legislation. Each bill gets its own subfolder.

## What the model is, and is not

**This is a first year, static model with no behavior change.** It shows who would pay in year one with every value, building, land price and rent held as it is on the roll. It does not model any change in construction or prices, and it does not look past the first year. The bill is intended to change what gets built over time. The model cannot confirm or refute that, in either direction. The page says this next to the findings, in the Method limits, in the visual report, and in the results workbook.

The page is analysis, not advocacy. It takes no position on the bill, and it keeps the label "Not a WSACA position" at the top, in the footer, and in both exports.

## Two versions of the bill

Step 3 of the calculator offers two versions:

- **The bill as supporters describe it (default).** The city's existing regular levy. Designs: $200,000 plus 50 percent (the coalition's standard), every building, and $200,000 plus 75 percent (its example for Spokane). Source: [Vibrant Cities Coalition](https://vibrantcitiescoalition.org/vibrant-cities-act/), page updated December 18, 2026. Senior and disabled participants pay on the value they have left. "% of bill" uses total_tax as it is, because a regular levy is already in it.
- **The author's proposed amendments.** A new voter approved excess levy only. This is all v1 did, with the same designs and the same results.

**The rate limit cutback.** In the first version two limits are checked (RCW 84.52.043): the city's own limit, $3.375 per $1,000 or $3.60 with a firefighters' pension levy (RCW 41.16.060), and the $5.90 aggregate of the city's rate and the other rates entered. If either is passed, the calculator finds the largest base that fits with the percentage held (to the nearest $100), and the largest percentage that fits with the base held (to the nearest hundredth). The September 15, 2026 draft (Sec. 8) leaves the choice to the assessor. Not tested: the 1 percent limit, overlapping districts that also adopt, and tax code areas with different totals. The user is told to enter the highest total.

**Status on December 24, 2026.** No bill number; not on the Legislature's prefiled list; no public text found. When a bill is filed, compare it with the page and update both.

## Two separate steps

The page keeps two effects apart, in the findings, the results, the workbook, and the printed report:

1. **The levy adds money.** Every account that pays a new levy owes more than today.
2. **The exemption moves money.** It raises nothing more; it changes who pays the levy.

Every "change", "pays more", and "pays less" figure is step 2 only: the levy with the exemption compared with the same levy without it, not with today's bill. Keep that comparison beside any new figure. The as written test (W1) uses a levy the city already collects, so its step 1 adds no money.

The example home ($200,000 land, $300,000 building) and vacant lot ($200,000) use the rates on screen. In the Mount Vernon section those are the published rates rounded to the cent, so the examples are within about $3 for the $4.0 million levy.

## Using it for your city

The Mount Vernon section is Skagit data. The calculator works for any Washington city: save one file from your property system with the columns below, load it in the calculator, and enter the levy and the current rates. The file is read in your browser and is not uploaded. Compare the total taxable value it shows with your certified total for the city before you use any result.

## The data a county pulls

One row per account, every account inside the city limits, saved as CSV.

| Column | Contents |
|---|---|
| `account_id` | Parcel or account number |
| `land_value` | Market value of land; current use value for current use and open space parcels; 0 for personal property |
| `building_value` | Market value of buildings and improvements; the home's value for mobile homes; 0 for business personal property |
| `taxable_value` | Taxable value for regular levies, after all exemptions |
| `account_type` | R real property, P business personal property, M mobile home on the personal property roll, S state assessed |
| `senior_exempt` | Y if in the senior and disabled persons exemption program (RCW 84.36.381) |
| `land_use_code` | DOR land use code, used only to group results |
| `total_tax` | Optional: total tax on the current statement |

File format: an Excel workbook (.xlsx), CSV from Excel ("CSV UTF-8" or plain CSV), tab delimited text, or Excel's "Unicode Text" all load. A workbook is unzipped in the browser with its built in decompressor, and the calculator reads the sheet with the most of the required columns, telling the user which one. Text files have their delimiter and encoding detected. In every format the header row is found among the first ten rows, capitals, spaces and punctuation in column names are ignored, and a few alternate names are accepted (Parcel Number for account_id, Improvement Value for building_value, Taxable for taxable_value). An older .xls file is refused with instructions to save it as .xlsx or CSV.

What the calculator tells the user when a file is loaded:

- rows skipped because a value is not a number, rows with an unknown account type, and rows with negative values (as before);
- **blank values read as zero**, with a count for each of land_value, building_value and taxable_value;
- **account numbers that appear on more than one row**, with the number of account numbers and of extra rows. Every row is still counted, so a repeated account is counted more than once. The calculator does not remove repeats; whether it should is an open question for the author;
- rows with a blank account_id;
- when a levy amount typed for an earlier file is still in the box.

A file that is refused (an .xls file, an unreadable workbook, missing columns, no data rows) clears any earlier results from the screen. Editing the levy or a design after a run shows a note that the results on screen are for the earlier inputs.

In the per account CSV, an account number that begins with =, +, - or @ gets a leading apostrophe so a spreadsheet does not run it as a formula.

Downloads: a visual report (.html, prints to PDF) with the charts for each design, a results workbook (.xlsx) with six sheets (Summary, By property type, Homes by value, By land share, Accounts, How it works), built in the browser, and a per account CSV.

## Method

The calculator models the version the author believes assessors could administer: the exemption applies only to a new voter approved excess levy.

1. Taxable value for the new levy is each account's regular taxable value, or zero for senior and disabled participants, who pay no excess levies on their residence (RCW 84.36.381).
2. Other exemptions come off building value first (draft Sec. 5); the building exemption comes off what is left, a base amount then a percentage of the rest (Sec. 4).
3. Business personal property and state assessed property get no building exemption (Sec. 4(2)). State assessed accounts are held harmless (Sec. 6).
4. The levy amount is fixed. The rate without the exemption is the levy divided by total taxable value. The rate with it collects the rest of the levy from the smaller base, in closed form: R1 = (L − R0 × held harmless value) ÷ remaining taxable value after the exemption. Every design collects exactly the levy amount. The one exception is a file where a design leaves nothing to tax (for example every account is all building under a 100 percent exemption); the calculator then says so instead of showing a rate of $0.00.
5. An optional test applies a full building exemption to the city's regular levy and checks the result against the $5.90 limit (RCW 84.52.043).

Property types follow the first two digits of the DOR land use code, so the calculator's groupings differ slightly from the Skagit groupings used in the Mount Vernon findings.

"Median" in the property type table and in the workbook is the true median: for a group with an even number of accounts it is the average of the two middle values. Before December 18, 2026 the calculator used the upper of the two middle values for even counts.

## Validation

- **Independent recalculation.** The Mount Vernon results were recomputed directly from the county's raw data download, outside the model, and agree to the cent: $605,938.19 moved, 5,196 accounts paying more and 6,288 paying less for the 100 percent design on a $4.0 million levy; $225,726.59 and $432,410.92 for the other two designs.
- **Roll tie out.** The Mount Vernon roll ties to the county's total taxable value for the city to the dollar ($6,359,538,720).
- **Collections check.** Every design collects exactly the levy amount, and held harmless accounts change by $0.00.
- **Statutes.** Every citation on the page was checked against the RCW, the Constitution, DOR, or the State Auditor's revenue guide in December 2026. The amendments' conforming changes are flagged for confirmation with the Code Reviser.
- **As written.** W1 was recomputed independently from the prepared roll without the model code: same rates, same counts, dollars moved within $1. The per building test used the county's improvement records, one value per improvement record.
- **File formats.** Nine fictional 300 account files (plain CSV, CSV with a byte order mark, a title row with punctuated column names, UTF-16 tab delimited, semicolon, tab delimited with alternate names, Windows-1252, an Excel workbook, and wrong names) were loaded before and after the fix. Before, four valid files were refused as missing columns; after, all seven valid files load to identical totals, the workbook gets a Save As message, and the wrong file lists the columns found. (That test predates workbook support. Today an .xlsx workbook loads; see the next entry.)
- **Excel workbooks.** Six workbooks were loaded: written by openpyxl, xlsxwriter and LibreOffice, one with a title row and the data on its second sheet, one with 12 digit numeric parcel IDs and a blank column, and an old .xls. All five .xlsx files load to the same totals as the CSV, and the .xls gets a Save As message. The full Mount Vernon roll saved as a workbook gives the same results as the CSV to the cent. No file written by Microsoft Excel itself was available to test.
- **Results workbook.** Built from the sample city and from the Mount Vernon roll; every XML part parses, openpyxl and LibreOffice open it, the Summary figures read back equal the regression, property type changes total zero for each design, and the Accounts sheet holds every account with a working filter. Not yet opened in Microsoft Excel itself.
- **Visual report.** Built from the sample city and the Mount Vernon roll; it opens with no errors and no outside requests, carries ten charts, and prints to a five page Letter PDF with colors intact (the page count grows with the number of property types; a 15 type test roll printed to six pages) (overview, one page per design, combined table and method), for both Mount Vernon and the sample city with the as drafted test. No horizontal scroll at phone width. Figures come from the same results as the page.
- **Stale results.** Running one file and then loading a smaller one without rerunning used to export the first file's results against the second file's accounts. A test now runs Mount Vernon, loads the sample city, confirms the old results are hidden, reruns and checks the export matches the sample city. Spokane's workbook was recomputed independently from its account rows and matches to the cent for every account and design.
- **December 18, 2026 revision.** A fictional 425 row roll (422 accounts read) was run through the earlier page and the revised page with a $1,250,000 levy, and both were compared with an independent model. Earlier page: 6,805 values checked, 0 mismatches against the model computing the upper middle value. Revised page: 6,805 values checked, 0 mismatches against the model computing the true median. Between the two pages the per account CSV is identical, and 24 of 7,195 workbook cells differ: the 3 "Median increase" figures on the Summary sheet and 21 "Median change per account" figures on the By property type sheet, all in groups with an even count. Every one of the 51 medians in the revised workbook equals numpy.median. No rate, dollar total, count, share, decile or per account figure changed. Edge cases run on the revised page: an .xls file after a run (results cleared, no script error on resize), a roll that is all building, a roll that is all senior participants, repeated account numbers, blank values, and formula text in an account number.
- **Mount Vernon class figures, resolved December 24, 2026.** The 1,314 accounts outside the class table are 1,304 fully exempt accounts with no taxable value and no tax, 8 state assessed accounts, and 2 accounts with land use codes outside the groups. The as written chart had also dropped 74 taxable accounts with no 2026 bill. The charts now include all of them and add to zero.
- **December 23, 2026 wording revision.** The sample city was run through the live page and the revised page. Rates, dollars moved, counts, collections, and every account's change are identical; so are the property type table and every number in all six workbook sheets. The Mount Vernon example was checked by hand from the rates shown. The printed report stays at six pages for the sample city, nothing scrolls sideways at 380 pixels, and the box hides when a design leaves nothing to tax. Not tested: a real county roll, Microsoft Excel, and browsers other than Chrome.
- **v2.0, December 24, 2026.** On the sample city, the amended version matches v1.1 for every account, count, rate, and total. The new version was recomputed with a separate Python script from the sample file: rates, dollars moved, counts, every account's change, and both cuts agree, and one step more in either cut would pass a limit. Also checked: a levy already over the limit, a limit left blank, a design that leaves nothing to tax, switching versions and back, both downloads, and phone width. Mount Vernon was run through the calculator and a separate script from the December 2026 download (13,895 accounts, $6,359,538,720 taxable, city levy $14,021,733, county general fund rate $0.8820 from the 2026 levy rate sheet): both agree, and the earlier A1, A2, A3 and W1 figures reproduce exactly. The certified 2026 totals for levy codes 0930 to 0933 were rebuilt from their parts to within $0.0004, which confirms which levies count toward the $5.90. Standard design: $2.2048 to $3.8273 against the city's own limit of $3.375, $1,169,128 moved, 3,425 more, 8,737 less. The levy is for taxes payable in 2026 and the roll is for 2027, as in v1. Five account numbers appear twice in the download and are counted twice. Not tested: other county rolls in the new version, Microsoft Excel, and browsers other than Chrome.
- **Four Skagit cities, December 24, 2026.** Certified 2026 levies on the 2026 roll: Mount Vernon $14,021,733, Anacortes $8,702,903, Burlington $3,555,491, Sedro-Woolley $5,086,227. Every city and design was run through the calculator and a separate script against limits of $3.375 and $3.60: rates, dollars moved, counts, and cuts all agree. Each city's certified total rate was rebuilt from its parts to within $0.0006, to confirm which levies count toward the $5.90. Account numbers that repeat in the download and are counted twice: 5, 10, 3, and 2. City limits come from each city's own pages where found (Mount Vernon $3.375; Sedro-Woolley's pages give both $3.60 and $3.375; Anacortes from its 2019 and 2020 budget); none could be opened for Burlington, so $3.60 is used and $3.375 gives the same answer.
- **Apartments and land share.** The 223 taxable accounts with land use code 130 were checked against the raw land and building fields in the download. Aggregate land share: Mount Vernon 66 percent, Anacortes 62, Burlington 54, Sedro-Woolley 42. The 20, 30, and 40 percent cases keep each account's total value, reset the split for these accounts only, and solve the rate again.
- **Homes with no building.** 205 Mount Vernon parcels with a residential land use code have no building value. The tenths of homes still include them, as in v1; the page gives the lowest tenth both ways.
- **Not tested.** No county other than Skagit has run the calculator yet. Land and building splits carry no separate tax weight today and are the least tested numbers in most rolls; results inherit their quality.

## The bill as written

Two scenarios on the Mount Vernon roll, plus a table of where the draft could not be administered as written.

- **W1, city regular levy, every building exempt (Sec. 3(1)(a)).** $2,167,418 a year moves to land; 5,697 accounts pay more and 6,463 less; the city rate goes from $2.2048 to $4.9928 per $1,000. That is $1.62 over the city's own limit of $3.375, so Sec. 8 applies. The $5.90 aggregate (city plus county general fund, 0.8820) is $5.87 on this roll, $5.96 in levy codes 0931 and 0933, where Hospital District 304 (0.0901) also counts, and $5.99 scaled to the rate the city certified (2.2537). The $2.2048 starting rate is the 2026 regular levy divided by the taxable value on the 2026 assessment roll (taxes payable 2027), so it mixes two years. Lowest tenth of homes +6.7 percent of the whole bill, highest tenth −5.5 percent.
- **W2, the appendix reaching Mount Vernon School District.** The coalition's FAQ, read December 24, 2026, says a city cannot reach a district that extends beyond it, so this may not be in the bill that is filed. $3,531,674,909 of city building value exempted from the excess levy base. RCW 84.52.0531(1) caps enrichment levies at $2.50 per $1,000 of "the assessed value of property in the school district" and does not say whether that is before or after an exemption. Read after, at least $8.8 million a year of capacity is lost ($3,531,674,909 × $2.50 per $1,000 = $8,829,187). That is about 46 percent of the $19,132,721 the district's enrichment levy was certified to collect in 2026 (Skagit County 2026 levy rate sheet: rate $2.50 on $7,653,088,490). The building value is from the 2026 assessment roll, for taxes payable in 2027, so the two figures are one year apart; the district's certified 2027 levy was not available. The page earlier showed 36 percent, which divided the same dollars by the district's own estimate of about $24.5 million for 2027 (district levy page). A levy at the $2.50 cap on about $7.65 billion of value is about $19.1 million, so the certified figure is used. RCW 84.52.0531(1) sets the limit at the lesser of $2.50 per $1,000 and a per pupil amount; the estimate assumes the $2.50 limit binds after the exemption. The outside parcels' equalization exemptions would add to that loss; the page reports only the lower bound.
- **Sec. 4, per building or per account.** 445 Mount Vernon accounts carry two or more improvement records. With a $250,000 base on the $4.0 million excess levy, reading the base per improvement record instead of per account exempts $37,975,600 more and moves $34,340 a year to 10,500 accounts; 262 accounts gain, mostly apartment complexes. The amendments now add Sec. 4(4): the base applies once per account.

## Citations checked December 18, 2026

- RCW 84.12.280 is captioned "Classification of real and personal property." Apportionment of state assessed value is RCW 84.12.350 ("Apportionment of value by department of revenue") and RCW 84.12.360 ("Basis of apportionment"), confirmed on app.leg.wa.gov. The amendments document describes the draft as citing RCW 84.12.280 for apportionment; a note beside that line now points to the two correct sections. Whether the error is in the draft itself has not been checked, because the draft is not public.
- RCW 84.52.0531(1): the enrichment levy limit is the lesser of $2.50 per $1,000 of assessed value and a per pupil limit; latest amendment 2025 c 404. Confirmed on app.leg.wa.gov.
- Article VII, section 2(a): school districts and fire protection districts may have operating levies for up to four years. The amendment notes show school levies of more than one year since Amendment 64 (1976) and fire protection districts added by Amendment 95 (2002). The page no longer credits the 2002 amendment for both.
- Supporters' case: Sightline Institute, "Vibrant Cities Act policy explainer," December 2025 (PDF on sightline.org). It has no bill number or section numbers.
- Evidence note: H. Spencer Banzhaf and Nathan Lavery, "Can the land tax help curb urban sprawl? Evidence from growth patterns in Pennsylvania," Journal of Urban Economics 67(2), 2010, pages 169 to 179. Only the abstract was read. The page does not review the wider literature.
- Could not confirm: the draft of September 15, 2026 (not public, so no section number on the page can be checked), the 17 percent budget reduction, the terms of any county's software contract, and what the district's $24.5 million estimate assumes.

## Test hook and leftover code

The page sets `window.__vca` with two functions, `load` and `run`, so a regression script can load text and run the model without clicking. It makes no request. One line mentions `window.claude`; it only runs when the same file is opened inside Claude as an artifact and does nothing on the published page.

## Data on the page

No parcel level data is embedded. The Mount Vernon section shows totals and charts only. The "Try with sample data" button generates a made up city in the browser.

## Updating

Change the version in two places on the page: the line above the title and `VERSION` in the script, which feeds the workbook and the printed report. Then update this page, `docs/README.md`, the main `README.md`, the cards on the home page and the Skagit page, and the changelog.

When the bill is redrafted, update the method if the mechanics change, rerun the Mount Vernon figures, and update the findings, the two embedded documents, and this page in the same change.
