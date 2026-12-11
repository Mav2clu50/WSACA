# Vibrant Cities Act Impact Calculator

**Live:** [/legislative-modeling/vibrant-cities-act/](https://mav2clu50.github.io/WSACA/legislative-modeling/vibrant-cities-act/)
**Audience:** legislators, city officials, assessors, and anyone following the bill
**Status:** independent analysis, December 2026

> **Not a WSACA position.** This page is independent analysis by Danny Hagen, Skagit County Assessor. It is hosted in this library because that is where assessors share tools, but WSACA has not reviewed, endorsed, or supported it, and it does not speak for WSACA or any member. It takes no position on the Vibrant Cities Act. It tries to show what the bill would do.

## What it is

The Vibrant Cities Act (draft of September 15, 2026) would let a city, county, school district, or PUD exempt buildings from a property tax levy, so the same levy falls on land. This page:

- shows what that would do in Mount Vernon, using Skagit County's 2026 assessment roll (summary figures and charts only);
- gives any county a calculator to run its own city from one CSV pulled from its CAMA system;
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
- **Not tested.** No county other than Skagit has run the calculator yet. Land and building splits carry no separate tax weight today and are the least tested numbers in most rolls; results inherit their quality.

## Data on the page

No parcel level data is embedded. The Mount Vernon section shows totals and charts only. The "Try with sample data" button generates a made up city in the browser.

## Updating

When the bill is redrafted, update the method if the mechanics change, rerun the Mount Vernon figures, and update the findings, the two embedded documents, and this page in the same change.
