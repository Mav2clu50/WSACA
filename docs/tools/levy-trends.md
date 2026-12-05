# Tax District Levy Trends (Skagit County)

**Live:** [/skagit/levytrends/](https://mav2clu50.github.io/WSACA/skagit/levytrends/)
**Audience:** the public, front counter staff, commissioners, city councils
**Coverage:** all 63 Skagit County taxing districts, tax years 2010 to 2026

## What it is

A public transparency tool that shows where Skagit County property tax goes and why it changes. Every figure comes from the certified Property Tax Assessments and Levies rate sheet for that year, and each year links to its source PDF. Notable changes carry an explanation and a statutory or bill citation.

The tool is deliberately neutral. It shows what changed and why. It is not a report card on any district; whether a levy is money well spent is for voters and the officials they elect.

## Three views

- **Whole county.** All property tax levied in a year, split among schools, cities, the county, and other district groups. Read as dollars, share of total, or dollars per resident in today's dollars.
- **One district at a time.** Levy rate, levied amount, or assessed value for any district or category, with diamond markers on years where something notable happened.
- **My property.** The combined rate for one levy code (TCA) and why it changed. An assessed value typed here is never placed in the address or a shared link.

Preset questions on the landing page (for example "What happened to the state school levy after McCleary?" and "Why did Mount Vernon city taxes jump in 2026?") open the right view directly.

## Data sources

| Series | Source |
|---|---|
| District rates, levies, assessed values | Certified Property Tax Assessments and Levies rate sheet, each tax year |
| Levy code districts | PACS report "Listing of Tax Areas Within Tax District" for the year |
| Population | OFM April 1 allocation file (county, unincorporated, and 8 cities) |
| CPI | BLS CPI-U, Seattle-Tacoma-Bellevue, annual average of bimonthly values |
| IPD | DOR implicit price deflator rate published each September (RCW 84.55.005; WAC 458-30-590) |

## Adapting it for another county

Fork the repository, replace the district data with your own rate sheets, and follow the runbook below. Plan on a developer for several days, not a data swap. Beyond the seal, masthead colors, contact line, and the Property Search link (`ONESTOP_URL`), these are tied to Skagit County and must be replaced:

- District ids, which are used by name in the color table, the default district per category, the question buttons (`PRESETS`), the county groups and their descriptions (`COUNTY_GROUPS`), the population keys (`POP_KEY`), the joint district notes (`JOINT`), and the plain names for the My property view (`TCA_NAME`).
- The Assessor's photo and message, the footer, and the sharing tags at the top of the file, which carry fixed addresses.
- The inflation series. The tool uses the Seattle CPI. Most Washington counties have no local CPI and would pick a regional or national series and say so in the footer.
- The special assessment groups and lines (`SA_GROUPS`, `SA_LINES`), the levy code block (`TCA`), and the assumption that a levy code is four digits.
- Every explanation and summary sentence, and the source lines that name Skagit staff.

## Annual update runbook

This runbook is maintained inside the tool file itself, at the top of the script. It is reproduced here so it can be read without opening the code. If the two ever differ, the copy in the tool file controls.

```text
ANNUAL UPDATE RUNBOOK  (adding a new tax year, e.g. TY2027)

Every figure the page computes derives from YEARS and CPI_LAST, so the data update is the
seven steps below. Search for the ALL-CAPS markers. Written text does not update itself:
after the seven steps, also bring up to date each district's "summary" sentence (most end
"Across 2010-YYYY ... from $X to $Y"), the question buttons, the glossary entries and How to
Use text that name a year, and the footer's CPI and "Last updated" sentences.

1. YEARS            append the new year to the array.
2. CPI_LAST         set to the new year.
3. CPI              add one value: the average of the published bimonthly
                    Seattle-Tacoma-Bellevue CPI-U values for that year (BLS).
4. POP              add the new April 1 figure to each of the 10 series
                    (county, uninc, and the 8 cities) from the OFM allocation file.
                    Check that uninc + the 8 cities still equals county.
5. DISTRICTS        add the new year to each district's data object from the
                    certified Property Tax Assessments and Levies rate sheet,
                    plus any new events for that year.
6. IPD_RATE         add the new tax year's figure: the implicit price deflator rate
                    the Department of Revenue publishes each September for taxes
                    due the next year. Also add the new certified rate sheet's
                    file name to SHEETS so the year links to its source PDF.
7. TCA              (the My property view) from the Levy Code page of the new sheet: add
                    the new year's certified consolidated rate to the end of each code's h
                    list (null if the code is no longer listed) and set TCA_YEAR to the new
                    year. Add any new code with the districts that levy on it, with null for
                    each earlier year, and move a code that has left the sheet into TCA_RETIRED.
                    The district list for each code comes from the PACS report "Listing of Tax
                    Areas Within Tax District" run for the new year. Compare it with TCA and
                    change any code whose districts moved (an annexation, a new or merged district).

WHEN EACH INPUT EXISTS: the rate sheet is certified in winter. The IPD rate is out the September
before. The first CPI value for the new year posts in mid March, and OFM's April 1 population posts
at the end of June. So steps 1, 5, 6 and 7 can be done in winter and steps 2, 3 and 4 cannot.
Until CPI and POP have the new year, the page borrows the last published value for it and says so
under the Whole County bars and in the footer (search for CARRIED). Leave CPI_LAST alone until the
new year has at least one published CPI value; "YYYY dollars" always names CPI_LAST. Come back in
March and again in July to finish steps 2, 3 and 4, and replace a partial year CPI average as more
months post.

VALIDATION BEFORE PUBLISHING (both are cheap and both have caught real errors):
  a. Identity check. For every district and year, rate x value / 1000 must equal
     the levy within about 2 percent. Larger gaps are expected for districts that cross
     the county line (the ids in JOINT; Darrington SD, Concrete SD and Fire 24 show them),
     where cross-county equalization applies. Fire 16 (2012 to 2018, up to 3.6 percent)
     and La Conner SD (2010 only) also run over 2 percent and are not joint districts;
     both are on the levy officer's list. A ratio near 10x or 0.1x means a
     digit was dropped or added. This is how the Fidalgo 2010 error was found.
  b. Open the page and click every preset question, then check one district
     on each of the three metrics with the benchmark lines turned on.
  c. Levy code check. Open the browser console and run tcaCheck(). It lists every
     levy code and year where the district rates do not add up to the certified code
     rate within 0.0015. Nothing listed for the new year is a pass. An entry for the
     new year means a wrong district, a wrong rate, or a code not worked out yet (k:'x').
     The older entries it lists are known and noted beside the TCA block.

  d. Written text check. In the browser console run summaryCheck(). It lists every district whose
     summary sentence does not yet name the new tax year. Rewrite those, then reread the question
     buttons and the footer.

NOTE FOR THE TAX YEAR 2027 UPDATE (read from the current RCW text in December 2026; read the session
laws themselves before writing explanations):
  2026 c 163 rewrote RCW 84.52.065. The state school levy rate is set at $2.075355 per $1,000 for
    taxes collected in 2027, and chapter 84.55 limits apply from 2028. It also amended RCW 84.36.381
    for 2027. Expect a marked event on the State School lines, and add the bill to BILLS.
  2026 c 221 (taxes collected in 2027 and after) amended RCW 84.55.005, 84.52.043 and 73.08.080. The
    veterans levy may now be imposed as a separate levy with its own limit factor, and the mental
    health and developmental disabilities levy has one too. Recheck those two summaries.
  2026 c 260 amends RCW 84.55.010 for taxes collected in 2028 and after.
  HB 1334 and SB 5798 (population plus inflation limit, 3 percent cap) did not pass in 2025 or 2026.
    The glossary and the chart caption say so. Recheck after the 2027 session.

NOTE ON SOURCE DATA: the 2010 certified sheet prints Fidalgo Parks' assessed
value with an extra leading digit ($44,522,738,695). The tool carries the
corrected figure, $4,522,738,695, which the certified rate and levy on that same
line confirm. Do not "fix" it back to match the PDF.

NOTE ON DISTRICT TOTALS: where the sheet prints several lines for a district (general and bond,
expense and EMS, enrichment, bond and capital), the tool carries the SUM OF THE PRINTED LINES for the
levy and for the rate, and the valuation of the first line. Do not copy the sheet's printed TOTAL
line without adding the lines up, because the printed total is sometimes stale or off:
  Hospital 2, 2012: prints $3,100,526.49 and .672035; the lines add to $3,127,025 and .680371.
  Darrington SD, 2013: prints the 2012 total ($142,483.96); the lines add to $167,153.20.
  Port of Skagit, 2025: prints $4,995,788; the lines add to $4,995,932.
  About ten rates differ from the printed total in the fourth decimal for the same reason.
A city line "Voted per RCW 84.36.381" is added to the levy; the rate shown stays the General rate.
OPEN QUESTION, 2010: for Mount Vernon SD 320, La Conner SD 311 and Darrington SD 330 the 2010
levy code rates run higher than the district lines by a constant amount per district ($0.3608,
$0.4270, $0.5161), and La Conner's printed 2010 total disagrees with its own lines. The tool
carries the printed 2010 totals for these three until the 2010 levy certifications are checked.
The 2023 sheet prints the City of Anacortes valuation as $5,758,266,074 (corrected in the tool
12/2026; it had been keyed as 5,758,066,074).

NOTE ON SPECIAL ASSESSMENTS: the total for a year is the sum of EVERY line in the sheet's
Special Assessments block. Line labels change from year to year (the landowner forest
fire line has had three names), so add the block up fresh each year instead of matching
labels. The 2024 and 2025 totals were corrected on 11/10/2026 for a line missed this way.
The same lines are also kept one by one in SA_LINES, which feeds the breakdown card on the
Special Assessments page. Each new tax year, add one value to the end of every SA_LINES row
(null if the line is not on the sheet) and add a row for any new line. The lines must add to
the year's total in DISTRICTS. If they do not, the page leaves that year out of the breakdown
and shows the last year that does add up, so check the heading after updating.
Special assessments are NOT all flat charges: see SA_BASIS and SA_GROUPS for how each is spread.

NOTE ON THE WHOLE COUNTY VIEW: it sums every district in DISTRICTS for the
selected year, so a new tax year needs no separate edit. Two rules keep the sum
honest. (1) Summary rows that repeat other rows (General Fund Total, State School
Part I and Part II) are listed in COUNTY_EXCLUDE and left out. If a future sheet
adds another summary row, add it there. (2) Every other district must belong to
exactly one group in COUNTY_GROUPS, by category or by id. A new category needs a
new group. The test script checks both rules and reconciles each year's group
total to the sum of the underlying districts.

NOTE ON THE DEFAULT VIEW: the page opens on Whole County for the latest year, and a
bare link (no query) means exactly that. Any link that names districts (d=...) or a
measure (view=...) opens One District at a time. scope=county&year=YYYY opens the
county view on another year.

NOTE ON THE MY PROPERTY VIEW: scope=property&tca=NNNN opens one levy code. base=YYYY on
such a link is this view's own comparison year (S.tbase); it never changes the starting
year of the other two views. The view is
built from the TCA block (search for UPDATE 7), which lists the districts that levy on each
code (taken from the PACS report "Listing of Tax Areas Within Tax District") and the
certified combined rate for the code in every year. The breakdown always shows
TCA_YEAR. An assessed value typed into the view is
never placed in the address or a shared link. Inflation and per resident comparisons in
this view are made on dollars only: the taxpayer's own estimated tax (when they enter a
value for both years) and each district's total levy. A rate is never adjusted for
inflation, and a levy code has no population of its own.
The County's Property Search (the office calls it Property One Stop) already shows each
parcel's levy code (Summary and Taxes tabs), its tax by district, and its value and tax for
every year (History tab). This view does not repeat that. It explains why the bill changed,
and it lists its lines the way Property Search does so the two can be read side by side.
Set ONESTOP_URL to make the help text link there.

NOTE ON SOCIAL SHARING: the share image named in the og:image tag below
(levy-trends-share.png) sits next to this file and must be republished with it. The og:url and og:image tags below are absolute and point at the live path;
if the tool moves, update both.

NOTE ON SOURCES AND LINKS: every statute (RCW ...) and bill (EHB, ESSB ...) cited in a
summary, an explanation, or a source line is turned into a link automatically by
linkify(). A new bill number needs one entry in BILLS. An event can also carry its own
link: add "u" (the address) and "ul" (the link text) beside "t", "d", and "s".
Each explanation also links to that year's certified rate sheet through SHEETS.

NOTE ON UNEXPLAINED CHANGES: the timeline lists any year where a district's levied
amount moved more than 8 percent with no event recorded, so the page never claims a
district was routine when it was not. Adding the event removes the year from that list.

NOTE ON CROSS-COUNTY DISTRICTS: ids listed in JOINT show a note that the figures cover
the Skagit County portion only.

NOTE ON THE STARTING YEAR: every "since" comparison and every benchmark line is measured
from the starting year the reader picks (base=YYYY in a link). The default is the first
year in YEARS. The My property view keeps its own comparison year.

NOTE ON CITY BONDS: city bond levies are left out of the city series on purpose. The Whole
County view says so under its bars and reports their certified amounts (the a list) from
TCA_BOND. The My property view lists them on their own line.

NOTE ON SHAREABLE LINKS: the address bar carries the current view, for example
  ?view=amount&d=city-of-mount-vernon&real=1&compare=population
The chart shows one inflation measure at a time (S.infl). compare=inflation is the Seattle CPI line,
compare=ipd is the IPD line, and infl=ipd sets the measure when only inflation-population is on.
An older link that named both inflation lines opens on the Seattle CPI.
Districts are encoded by their id, never by list position. Never rename an
existing district id: links already sent in emails and council packets would
stop finding it. Unknown ids in a link are ignored and the page falls back to
the remaining districts, or to the default view if none remain.
```
