# Vibrant Cities Act Impact Calculator

**Live:** [/legislative-modeling/vibrant-cities-act/](https://mav2clu50.github.io/WSACA/legislative-modeling/vibrant-cities-act/)
**Audience:** legislators, city officials, assessors, and anyone following the bill
**Status:** independent analysis, December 2026

> **Not a WSACA position.** This page is independent analysis by Danny Hagen, Skagit County Assessor. It is hosted in this library because that is where assessors share tools, but WSACA has not reviewed, endorsed, or supported it, and it does not speak for WSACA or any member. It takes no position on the Vibrant Cities Act. It tries to show what the bill would do.

## What it is

The Vibrant Cities Act (draft of September 15, 2026) would let a city, county, school district, or PUD exempt buildings from a property tax levy, so the same levy falls on land. This page:

- shows what that would do in Mount Vernon, using Skagit County's 2026 assessment roll (summary figures and charts only), switchable between the three designs and the bill as written;
- gives any county a calculator to run its own city from one CSV pulled from its CAMA system;
- runs the draft as written on the same roll (a city regular levy, and a city reaching the school district's enrichment levy) and lists each section the assessor could not administer, with the amendment that fixes it;
- includes the full analysis (administrability, Assessor's Office cost, Mount Vernon results) and proposed amendments that would let assessors administer the bill.

It is the first page in `legislative-modeling/`, a folder for modeling the effects of proposed legislation. Each bill gets its own subfolder.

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

Downloads: a visual report (.html, prints to PDF) with the charts for each design, a results workbook (.xlsx) with six sheets (Summary, By property type, Homes by value, By land share, Accounts, How it works), built in the browser, and a per account CSV.

## Method

The calculator models the version the author believes assessors could administer: the exemption applies only to a new voter approved excess levy.

1. Taxable value for the new levy is each account's regular taxable value, or zero for senior and disabled participants, who pay no excess levies on their residence (RCW 84.36.381).
2. Other exemptions come off building value first (draft Sec. 5); the building exemption comes off what is left, a base amount then a percentage of the rest (Sec. 4).
3. Business personal property and state assessed property get no building exemption (Sec. 4(2)). State assessed accounts are held harmless (Sec. 6).
4. The levy amount is fixed. The rate without the exemption is the levy divided by total taxable value. The rate with it collects the rest of the levy from the smaller base, in closed form: R1 = (L − R0 × held harmless value) ÷ remaining taxable value after the exemption. Every design collects exactly the levy amount.
5. An optional test applies a full building exemption to the city's regular levy and checks the result against the $5.90 limit (RCW 84.52.043).

Property types follow the first two digits of the DOR land use code, so the calculator's groupings differ slightly from the Skagit groupings used in the Mount Vernon findings.

## Validation

- **Independent recalculation.** The Mount Vernon results were recomputed directly from the county's raw data download, outside the model, and agree to the cent: $605,938.19 moved, 5,196 accounts paying more and 6,288 paying less for the 100 percent design on a $4.0 million levy; $225,726.59 and $432,410.92 for the other two designs.
- **Roll tie out.** The Mount Vernon roll ties to the county's total taxable value for the city to the dollar ($6,359,538,720).
- **Collections check.** Every design collects exactly the levy amount, and held harmless accounts change by $0.00.
- **Statutes.** Every citation on the page was checked against the RCW, the Constitution, DOR, or the State Auditor's revenue guide in December 2026. The amendments' conforming changes are flagged for confirmation with the Code Reviser.
- **As written.** W1 was recomputed independently from the prepared roll without the model code: same rates, same counts, dollars moved within $1. The per building test used the county's improvement records, one value per improvement record.
- **File formats.** Nine fictional 300 account files (plain CSV, CSV with a byte order mark, a title row with punctuated column names, UTF-16 tab delimited, semicolon, tab delimited with alternate names, Windows-1252, an Excel workbook, and wrong names) were loaded before and after the fix. Before, four valid files were refused as missing columns; after, all seven valid files load to identical totals, the workbook gets a Save As message, and the wrong file lists the columns found.
- **Excel workbooks.** Six workbooks were loaded: written by openpyxl, xlsxwriter and LibreOffice, one with a title row and the data on its second sheet, one with 12 digit numeric parcel IDs and a blank column, and an old .xls. All five .xlsx files load to the same totals as the CSV, and the .xls gets a Save As message. The full Mount Vernon roll saved as a workbook gives the same results as the CSV to the cent. No file written by Microsoft Excel itself was available to test.
- **Results workbook.** Built from the sample city and from the Mount Vernon roll; every XML part parses, openpyxl and LibreOffice open it, the Summary figures read back equal the regression, property type changes total zero for each design, and the Accounts sheet holds every account with a working filter. Not yet opened in Microsoft Excel itself.
- **Visual report.** Built from the sample city and the Mount Vernon roll; it opens with no errors and no outside requests, carries ten charts, and prints to a five page Letter PDF with colors intact (overview, one page per design, combined table and method), for both Mount Vernon and the sample city with the as drafted test. No horizontal scroll at phone width. Figures come from the same results as the page.
- **Stale results.** Running one file and then loading a smaller one without rerunning used to export the first file's results against the second file's accounts. A test now runs Mount Vernon, loads the sample city, confirms the old results are hidden, reruns and checks the export matches the sample city. Spokane's workbook was recomputed independently from its account rows and matches to the cent for every account and design.
- **Not tested.** No county other than Skagit has run the calculator yet. Land and building splits carry no separate tax weight today and are the least tested numbers in most rolls; results inherit their quality.

## The bill as written

Two scenarios on the Mount Vernon roll, plus a table of where the draft breaks.

- **W1, city regular levy, every building exempt (Sec. 3(1)(a)).** $2,167,418 a year moves to land; 5,697 accounts pay more and 6,463 less; the city rate goes from $2.2048 to $4.9928 per $1,000. With the county current expense levy the $5.90 stack is $5.87 on this roll and $5.99 scaled to the rate the city certified (2.2537), so whether Sec. 8 triggers turns on cents. Lowest tenth of homes +6.7 percent of the whole bill, highest tenth −5.5 percent.
- **W2, the appendix reaching Mount Vernon School District.** $3,531,674,909 of city building value exempted from the excess levy base. RCW 84.52.0531(1) caps enrichment levies at $2.50 per $1,000 of "the assessed value of property in the school district" and does not say whether that is before or after an exemption. Read after, at least $8.8 million a year of capacity is lost, about 36 percent of the district's estimated $24.5 million 2027 levy (district levy page). The outside parcels' equalization exemptions would add to that loss; the page reports only the lower bound.
- **Sec. 4, per building or per account.** 445 Mount Vernon accounts carry two or more improvement records. With a $250,000 base on the $4.0 million excess levy, reading the base per improvement record instead of per account exempts $37,975,600 more and moves $34,340 a year to 10,500 accounts; 262 accounts gain, mostly apartment complexes. The amendments now add Sec. 4(4): the base applies once per account.

## Data on the page

No parcel level data is embedded. The Mount Vernon section shows totals and charts only. The "Try with sample data" button generates a made up city in the browser.

## Updating

When the bill is redrafted, update the method if the mechanics change, rerun the Mount Vernon figures, and update the findings, the two embedded documents, and this page in the same change.
