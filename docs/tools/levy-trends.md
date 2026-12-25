# Tax District Levy Trends (Skagit County)

**Live:** [/skagit/levytrends/](https://mav2clu50.github.io/WSACA/skagit/levytrends/)
**Audience:** the public, front counter staff, commissioners, city councils
**Coverage:** all 63 Skagit County taxing districts, tax years 2010 to 2026
**Status:** version 1.2, data last updated December 18, 2026. First published September 2026.

## What it is

A public transparency tool that shows where Skagit County property tax goes and why it changes. Figures come from the certified Property Tax Assessments and Levies rate sheet for each year, and each year links to its source PDF. Two figures printed wrong on the 2010 sheet are corrected and listed under "Source data corrections" below. Notable changes carry an explanation and a statutory or bill citation.

The tool is deliberately neutral. It shows what changed and why. It is not a report card on any district; whether a levy is money well spent is for voters and the officials they elect.

The tool was built with substantial help from AI, and the page says so. Its results are not an official determination; the certified levy sheets are the official record.

## Three views

- **Whole county.** All property tax levied in a year, split among schools, cities, the county, and other district groups. Read as dollars, share of total, or dollars per resident in today's dollars.
- **One district at a time.** Levy rate, levied amount, or assessed value for any district or category, with diamond markers on years where something notable happened.
- **My property.** The combined rate for one levy code (TCA) and why it changed. An assessed value typed here is never placed in the address or a shared link. A typed value must be digits (commas, a dollar sign, and cents are fine) and at least $1,000; anything else gets a plain message and no estimate. A link that names a levy code the tool does not have gets the same "could not find" message as a typed one.

Preset questions on the landing page (for example "What happened to the state school levy after McCleary?" and "Why did Mount Vernon city taxes jump in 2026?") open the right view directly.

"Major" and "junior" in the district picker are the tool's own display groups. They are not the legal classes: under [RCW 84.52.043](https://app.leg.wa.gov/RCW/default.aspx?cite=84.52.043) junior taxing districts are all taxing districts other than the state, counties, road districts, cities, towns, port districts, and public utility districts. The glossary says this.

## Data sources

| Series | Source |
|---|---|
| District rates, levies, assessed values | Certified Property Tax Assessments and Levies rate sheet, each tax year |
| Levy code districts | PACS report "Listing of Tax Areas Within Tax District" for the year |
| Population | OFM April 1 allocation file (county, unincorporated, and 8 cities) |
| CPI | BLS CPI-U, Seattle-Tacoma-Bellevue, average of the published bimonthly values. The newest year is a partial year until all its readings are published. |
| IPD | DOR implicit price deflator rate published each September (RCW 84.55.005; WAC 458-30-590) |

## Source data corrections

Where the certified PDF is wrong, the tool carries the corrected figure, records it in a comment right above the `DISTRICTS` data, and shows a note on the district's page.

| District and year | Printed on the sheet | Carried in the tool | Reason | Date |
|---|---|---|---|---|
| Fidalgo Parks / Pool, 2010, assessed value | $44,522,738,695 | $4,522,738,695 | Extra leading digit. The certified rate and levy on the same line resolve to the corrected value. | October 14, 2026, after public feedback |
| La Conner SD 311, 2010, levied amount | $2,310,433.04 (printed total) | $2,641,766.04 | The two lines above the total, Maintenance and Operation $1,342,366.73 and Bond $1,299,399.31, add to $2,641,766.04. The certified total rate times the district value (3.8913424831 x 679,039,856 / 1000 = $2,642,377) agrees with the sum, not the printed total. | December 18, 2026, after an audit of this tool |
| Special assessment totals, 2024 and 2025 | (sheet is right) | corrected totals | A line had been missed when the block was added up. | November 10, 2026 |

The La Conner component amounts were read from the 2010 sheet with a document reading tool, not by eye. They must be confirmed against the PDF by a person.

What the La Conner correction changed on the page (version 1.1): La Conner SD 311 since 2010 went from up 16.7 percent to up 2.1 percent (after inflation, from down 29.4 percent to down 38.2 percent). The county total for 2010 went from $161.5 million to $161.8 million, so the 2026 headline reads "Doubled from $161.8 million" and "up 4.4% per resident" (was 4.6). The local school districts' 2010 share went from 31.8 to 32.0 percent. In My property, the countywide average rate since 2010 reads "down 8.2%" (was 8.0). No other figure moved. Evidence: 631 views were captured before and after and compared line by line.

## Known open items in the data

- Tax year 2010 rates for Mount Vernon SD 320, La Conner SD 311, and Darrington SD 330 do not add up to the 2010 levy code page (37 code years, plus code 1715 in 2011). The My property view starts those comparisons at 2011 and says why. Waiting on the levy officer.
- Fire District 16, 2012 to 2018: rate times value differs from the levy by 2.2 to 3.6 percent. Not a joint district. On the levy officer's list.
- The 2026 CPI value is the average of the readings through April 2026. Replace it when the year is complete.
- Changes over 8 percent with no explanation recorded show as "Not yet explained" on the district's timeline. 18 remain.

## Adapting it for another county

Fork the repository, replace the district data with your own rate sheets, and follow the runbook below. Most year-dependent values derive from two constants (`YEARS` and `CPI_LAST`), so the structure carries over. The district summaries and a few sentences are written by hand and are listed in the runbook. Swap the seal, masthead colors, contact line, and the Property Search link (`ONESTOP_URL`). Keep the AI and "not an official determination" sentences.

## Validation (version 1.2, December 24, 2026)

Version 1.2 changed the look of the page and no data. All 10 starting questions and all 107 levy codes were opened in version 1.1 and version 1.2 in Chrome, and the words and numbers on the page were the same. Not tested: a real screen reader, printing on paper, and browsers other than Chrome.

## Validation (version 1.1, December 18 and 19, 2026)

- Every view was captured from the earlier page and from version 1.1 in headless Chrome and compared: the whole county view for each of the 17 years and each starting year, all 63 districts on all three measures with the inflation, population, and starting year options, all 11 categories, and all 107 levy codes (631 views). 455 are identical apart from one reworded sentence. The 176 that differ do so only where a figure depends on the La Conner 2010 amount, on the Upper Skagit Library 2017 explanation that was added, or on the "no data" wording.
- The figures that moved were recomputed by a separate script from the data and matched the page.
- The data block was compared item by item: five items differ (the La Conner 2010 amount and summary sentence, the Mount Vernon 2026 explanation, and the Upper Skagit Library 2017 explanation in two places). CPI, population, IPD, levy codes, and special assessment lines are untouched.
- No outside requests, no console errors from the page, no sideways scroll at 360 px, contrast passes, every tab stop shows a focus outline. Chrome only.
- Not tested: Firefox, Safari, Edge, a real screen reader, and the figures for the 13 tax years that were never compared with their sheets (see the audit findings).

## Check script

Run this before publishing an update. Open the tool in a browser, open the console, paste the whole block, and press Enter. It only reads the data on the page. Every row marked LOOK needs an answer. On version 1.1 it prints no LOOK rows.

```js
// Levy Trends check script. Open the tool in a browser, open the console, paste all of this, press Enter.
// It reads the data already on the page and changes nothing. Every row marked LOOK needs an answer.
(function () {
  var rows = [], first = YEARS[0], last = YEARS[YEARS.length - 1];
  function add(check, where, detail, flag) { rows.push({ check: check, where: where, detail: detail, result: flag }); }
  var byId = {}; DISTRICTS.forEach(function (d) { byId[d.id] = d; });
  function cell(id, y) { return (byId[id] && byId[id].data[String(y)]) || null; }

  // a. Identity: rate x value / 1000 against the levy, 2 percent
  var nId = 0;
  DISTRICTS.forEach(function (d) { YEARS.forEach(function (y) {
    var c = d.data[String(y)]; if (!c || c.rate == null || c.val == null || !c.taxes) return; nId++;
    var gap = (c.rate * c.val / 1000 / c.taxes - 1) * 100;
    if (Math.abs(gap) > 2) add('a. rate x value', d.id + ' ' + y, gap.toFixed(2) + ' percent', JOINT.indexOf(d.id) > -1 ? 'expected, joint district' : (d.id === 'fire-district-16' && y >= 2012 && y <= 2018) ? 'known, on the levy officer list' : 'LOOK');
  }); });
  add('a. rate x value', 'all districts', nId + ' district years tested', 'info');

  // Whole County rule 1: summary rows equal the rows they repeat
  YEARS.forEach(function (y) {
    var gf = cell('general-fund-total', y), parts = ['current-expense-general-fund', 'veterans-relief', 'mental-health-developmental-disability'].map(function (i) { return cell(i, y); });
    if (gf && parts.every(Boolean)) { var s = parts.reduce(function (a, c) { return a + c.taxes; }, 0); if (Math.abs(s - gf.taxes) > 1) add('General Fund Total', String(y), 'parts ' + s + ' total ' + gf.taxes, 'LOOK'); }
    var st = cell('state-school-total', y), p1 = cell('state-school-part-i', y), p2 = cell('state-school-part-ii', y);
    if (st && p1 && p2 && Math.abs(p1.taxes + p2.taxes - st.taxes) > 1) add('State School Total', String(y), 'parts ' + (p1.taxes + p2.taxes) + ' total ' + st.taxes, 'LOOK');
    if (st && (!!p1) !== (!!p2)) add('State School Total', String(y), 'only one of Part I and Part II has this year', 'LOOK');
  });
  // Whole County rule 2: every district not excluded sits in exactly one group, and the year totals reconcile
  DISTRICTS.forEach(function (d) {
    if (COUNTY_EXCLUDE.indexOf(d.id) > -1) return;
    var n = COUNTY_GROUPS.filter(function (g) { return (g.ids && g.ids.indexOf(d.id) > -1) || (!g.ids && g.cat === d.cat); }).length;
    if (n !== 1) add('county groups', d.id, 'matches ' + n + ' groups', 'LOOK');
  });
  COUNTY_EXCLUDE.forEach(function (id) { if (!byId[id]) add('county groups', id, 'COUNTY_EXCLUDE names a district that is not in DISTRICTS', 'LOOK'); });
  YEARS.forEach(function (y) {
    var s = 0; DISTRICTS.forEach(function (d) { var c = d.data[String(y)]; if (COUNTY_EXCLUDE.indexOf(d.id) < 0 && c && c.taxes != null) s += c.taxes; });
    var t = countyYear(y).total; if (Math.abs(s - t) > 0.5) add('county total', String(y), 'districts ' + s + ' view ' + t, 'LOOK');
  });
  // Special assessment lines add to the year's total
  YEARS.forEach(function (y, i) {
    var s = 0; SA_LINES.forEach(function (l) { if (l[3][i]) s += l[3][i]; });
    var t = cell('special-assessments-total', y); if (!t || Math.abs(s - t.taxes) > 1) add('special assessment lines', String(y), 'lines ' + s + ' total ' + (t ? t.taxes : 'none'), 'LOOK');
  });
  // Population: unincorporated plus the cities and towns equals the county
  YEARS.forEach(function (y) {
    var s = 0; Object.keys(POP).forEach(function (k) { if (k !== 'county') s += POP[k][y] || 0; });
    if (POP.county[y] == null || s !== POP.county[y]) add('population', String(y), 'parts ' + s + ' county ' + POP.county[y], 'LOOK');
  });
  // CPI and IPD cover every year
  YEARS.forEach(function (y) { if (CPI[y] == null) add('CPI', String(y), 'no value', 'LOOK'); if (y > first && IPD_RATE[y] == null) add('IPD_RATE', String(y), 'no value', 'LOOK'); if (!SHEETS[y]) add('SHEETS', String(y), 'no link to the certified sheet', 'LOOK'); });
  if (CPI_LAST !== last) add('CPI_LAST', String(CPI_LAST), 'should be ' + last, 'LOOK');
  if (TCA_YEAR !== last) add('TCA_YEAR', String(TCA_YEAR), 'should be ' + last, 'LOOK');
  // c. Levy codes
  var bad = tcaCheck();
  bad.forEach(function (b) { add('c. levy code sum', b.code + ' ' + b.year, 'certified ' + b.certified + ' districts ' + b.districts, b.year === last ? 'LOOK' : 'known older gap, see the note beside TCA'); });
  // Item 8. District summaries: the year span and the first and last figures written into each summary
  function money(v) { return v >= 1e6 ? '$' + (v / 1e6).toFixed(1) + ' million' : '$' + Math.round(v / 1e3) + 'K'; }
  DISTRICTS.forEach(function (d) {
    var ys = YEARS.filter(function (y) { var c = d.data[String(y)]; return c && c.taxes != null; }); if (ys.length < 2) return;
    var m = d.summary.match(/Across (\d{4})(?:-| to )(\d{4})/);
    if (!m) { add('8. summary', d.id, 'no "Across YYYY to YYYY" span to check', 'info'); return; }
    if (+m[1] !== ys[0] || +m[2] !== ys[ys.length - 1]) add('8. summary', d.id, 'says ' + m[1] + ' to ' + m[2] + ', data runs ' + ys[0] + ' to ' + ys[ys.length - 1], 'LOOK');
    [ys[0], ys[ys.length - 1]].forEach(function (y) {
      var c = d.data[String(y)];
      if (d.summary.indexOf(money(c.taxes)) < 0) add('8. summary', d.id, y + ' levy ' + money(c.taxes) + ' is not quoted in the summary', 'read the summary by eye');
      if (c.rate != null && d.summary.indexOf('$' + c.rate.toFixed(2)) < 0 && d.summary.indexOf('$' + c.rate.toFixed(4)) < 0) add('8. summary', d.id, y + ' rate $' + c.rate.toFixed(4) + ' is not quoted in the summary', 'read the summary by eye');
    });
  });
  var look = rows.filter(function (r) { return r.result === 'LOOK'; }).length;
  console.table(rows);
  console.log(look ? look + ' rows are marked LOOK.' : 'No row is marked LOOK.');
  return rows;
})();
```

## Annual update runbook

This runbook is maintained inside the tool file itself, in the comment at the top of the file. It is reproduced here so it can be read without opening the code. If the two ever differ, the copy in the tool file controls.

```text
ANNUAL UPDATE RUNBOOK  (adding a new tax year, e.g. TY2027)

Most of what displays a year derives from YEARS and CPI_LAST. An update touches the
seven data blocks numbered below (search for the ALL-CAPS markers), then everything in
the ALSO EVERY YEAR list under them. Read the 2027 note before adding tax year 2027.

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

ALSO EVERY YEAR (none of these update themselves):
  8. DISTRICT SUMMARIES. Each district in DISTRICTS has a "summary" with the year span and
     the first and last figures written out by hand, for example "Across 2010-2026 the
     dollars levied rose from $21.3 million to $30.3 million, while the rate eased from
     $1.33 to $0.86". 62 of the 63 summaries carry a span like this (58 are district
     pages with first and last figures). Reword every one for the new last year. The
     check script marks LOOK on any summary whose year span no longer matches the data,
     and lists the few summaries that do not quote the end figures so they get read by eye.
  9. WORDING THAT NAMES THE LAST YEAR. Search the page text for the old year and reread
     every hit. Known places: "2026 dollars" in How to Use This Tool and in What These Terms
     Mean, the inflation sentence in the footer ("2026 uses values through April 2026"),
     the population sentence ("postcensal estimates for 2021 to 2026"), and the version
     line at the very bottom (item 12).
 10. THE NEWEST CPI VALUE IS A PARTIAL YEAR when the sheet is certified. When the year is
     complete, replace it with the average of all the published bimonthly values and
     reword the footer sentence that says which months it covers.
 11. BLOCKS THAT NEED A LOOK IN SOME YEARS: SA_LINES (one value per line every year),
     TCA_TOP, TCA_BOND, TCA_NAME, POP_KEY, JOINT_LEAD and JOINT_PART, COUNTY_GROUPS,
     COUNTY_EXCLUDE, DATA_NOTE. Each is covered in the notes below or beside the block.
 12. VERSION LINE AND CHANGE LOG. In the last paragraph of the footer, raise the version,
     set the Last updated date, and set "Data current through tax year". Add an entry to
     CHANGELOG.md that says what changed and whether any published figure moved.

TAX YEAR 2027 ONLY: THE STATE SCHOOL LEVY BECOMES ONE RATE.
  RCW 84.52.065, as amended by 2026 c 163 s 301, sets one state property tax levy rate of
  $2.075355 per $1,000 of assessed value for taxes levied for collection in 2027 (read on
  app.leg.wa.gov on December 18, 2026). The 2027 certified sheet is expected to print one
  state line where earlier sheets printed Part I and Part II. Follow what the sheet prints.
  If it prints one line:
    - add 2027 to state-school-total only, and give state-school-part-i and
      state-school-part-ii no 2027 entry. A year with no entry is handled, the same way
      2010 to 2017 are for those two rows.
    - reword three sentences that say the levy is split "from 2018": the footer paragraph
      "Where the numbers come from", the state school line in COUNTY_GROUPS (its inc text),
      and the glossary entry "State school levy and McCleary". Say 2018 through 2026.
    - add a 2027 event to state-school-total that cites RCW 84.52.065 and 2026 c 163.
    - the TCA block needs nothing extra: every code already carries state-school-total.
  The rate on the Skagit sheet will not be exactly $2.075355, because of equalization.

VALIDATION BEFORE PUBLISHING (both are cheap and both have caught real errors):
  a. Identity check. For every district and year, rate x value / 1000 must equal
     the levy within about 2 percent. Larger gaps are expected for districts that cross
     the county line (the ids in JOINT; Darrington SD, Concrete SD and Fire 24 show them),
     where cross-county equalization applies. Fire 16 (2012 to 2018, up to 3.6 percent)
     also runs over 2 percent and is not a joint district; it is on the levy officer's
     list. A ratio near 10x or 0.1x means a digit was dropped or added. This is how the
     Fidalgo 2010 error was found. A gap of 14 percent on La Conner SD 2010 is how the
     misprinted 2010 total was found (see NOTE ON SOURCE DATA).
  b. Open the page and click every preset question, then check one district
     on each of the three metrics with the benchmark lines turned on.
  c. Levy code check. Open the browser console and run tcaCheck(). It lists every
     levy code and year where the district rates do not add up to the certified code
     rate within 0.0015. Nothing listed for the new year is a pass. An entry for the
     new year means a wrong district, a wrong rate, or a code not worked out yet (k:'x').
     The older entries it lists are known and noted beside the TCA block.
  d. Check script. Open the page, open the browser console, and paste in the script
     printed under "Check script" in docs/tools/levy-trends.md. It runs check a, the two
     Whole County rules, the General Fund and State School sums, the special assessment
     line sums, the population sum, check c, and the summary check from item 8, and
     prints one table. Every row marked LOOK needs an answer before publishing.

NOTE ON SOURCE DATA: the 2010 certified sheet prints Fidalgo Parks' assessed
value with an extra leading digit ($44,522,738,695). The tool carries the
corrected figure, $4,522,738,695, which the certified rate and levy on that same
line confirm. Do not "fix" it back to match the PDF.
The 2010 certified sheet also prints La Conner SD 311's total levy as $2,310,433.04. The
two lines above that total, Maintenance and Operation ($1,342,366.73) and Bond
($1,299,399.31), add to $2,641,766.04, and the certified total rate times the district's
value (3.8913424831 x 679,039,856 / 1000 = $2,642,377) agrees with that sum, not with the
printed total. The tool carries the sum, $2,641,766.04. Corrected 12/18/2026 after an
audit of this tool. Do not "fix" it back to match the PDF. Both corrections are also
listed in a comment right above DISTRICTS, and DATA_NOTE shows a note on the district page.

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
new group. The check script (validation step d) checks both rules and reconciles each
year's county total to the sum of the underlying districts.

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
