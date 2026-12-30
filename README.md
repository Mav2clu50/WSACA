# WSACA Tools

Free, open-source tools for the public work of property tax assessment. Built once, shared freely, and improved together.

County assessors do essential public work, often with limited staff and budgets. Some of the tools they need are too small or specialized to be worth building and maintaining commercially, but they are needed all the same. This repository is a small, growing collection of tools like that, developed by the Washington State Association of County Assessors (WSACA) and free for any county assessor's office to use.

**Live site:** https://mav2clu50.github.io/WSACA/

**Documentation:** [docs/](docs/README.md) holds a page for every tool, the library's principles, how tools are built and checked, how to adopt them, and the roadmap.

## The idea

A few simple commitments shape every tool here:

- **Built once, shared with all.** A small rural county gets exactly the same tool as the largest urban one.
- **Open by default.** The code, methods, and assumptions behind every tool are open to inspection. Anything that affects the public should be something the public can examine.
- **Free, and free to stay that way.** No logins, no fees, no data collection, nothing to lock into.

These tools were built with substantial help from AI. That is stated plainly here, and again on each tool, because work done for the public should be honest about how it was made.

## The tools

### Property Tax Exemption Screening Tool

*For homeowners.* A screening tool that helps Washington homeowners check whether they may qualify for the expanded 2027 property tax exemption program for senior citizens and people with disabilities.

In 2026 the Washington State Legislature passed Engrossed Substitute Senate Bill 6162, which substantially expanded the property tax exemption program beginning in tax year 2027: new income thresholds, new deductions, a consolidated state school levy, and larger benefits at every qualification level. In 2025, Engrossed House Bill 1106 lowered the disabled veteran service-connected evaluation requirement from 80% to 40%, effective for the same 2027 tax year.

The tool walks a homeowner through five questions (county, age or disability status, ownership and occupancy, household composition, and income) and returns a clear, county-specific answer about whether they may qualify and at what level, with the taxes that level exempts and the documents to bring. It does not estimate a dollar amount. It is not an official determination; only the county assessor can make that. But it gets the homeowner to the assessor's office with the right expectations and the right documents.

No login, no data collection, no installation. It runs in any browser and points the applicant toward their local county assessor for the official determination.

**Current version:** v3.1, at [/v3/](https://mav2clu50.github.io/WSACA/v3/)

#### Versions

**Version 3.1, current.** Live at [/v3/](https://mav2clu50.github.io/WSACA/v3/). It reflects several rounds of feedback from member counties. Key points:

- Rental income deduction. Rental income (up to $6,000 a year from renting living space in the principal residence) is one of the itemized deductions listed in RCW 84.36.383(2), item (n). It is available only when the applicant itemizes, and it cannot be added to the standard deduction (Department of Revenue special notice "Changes to property tax relief programs and state school levy," June 10, 2026). The tool applies the larger of the standard deduction or the itemized total, which includes rental income, and says which one it used.
- Documents-to-bring list grouped by category in the printable result (Identity and residence, Eligibility basis, Household considerations, Income documentation, Deduction documentation), with empty categories filtered out based on the user's actual inputs.
- Statutory citations: the veteran 40% threshold change is attributed to EHB 1106 (2025); ESSB 6162 (2026) is cited for the income thresholds, standard deduction, rental income deduction, and school levy consolidation provisions.
- Accessibility: semantic heading hierarchy, debounced screen reader announcements, and color contrast brought to WCAG AA on dark backgrounds.
- Disability requirement language matching DOR's policy.
- Capital gains losses add-back called out in the income line and reminder note.
- New-construction caveat on the taxable value freeze, on screen and in the printed result.
- Trust document handling broken out as its own line in the documents list.

**Versions 1 and 2, out of date.** The addresses [/v2/](https://mav2clu50.github.io/WSACA/v2/) and [/v1/](https://mav2clu50.github.io/WSACA/v1/) still work, so counties that linked to them are not broken, but each now shows a short out of date notice that links to version 3. They were retired in December 2026 because they could give a different eligibility level than version 3: in the guided itemized path they accepted a rental deduction above the $6,000 limit, and they did not apply the standard deduction when it was larger than the itemized total. Counties that link to /v1/ or /v2/ should change the link to /v3/.

### Sales Ratio Analysis

*For assessor offices.* A self-contained sales ratio analysis tool for assessor staff to use during the assessment cycle, before certified values are finalized.

Upload a validated sales file and the tool produces ratio statistics, vertical equity diagnostics, and modifier recommendations. It is built to support in-cycle analysis. It is **not a substitute for the official vertical equity report**, and it does not replace the Department of Revenue's ratio study, which remains the official county ratio.

**Which IAAO standard it follows.** The IAAO Standard on Ratio Studies approved in September 2026, since version 1.5. COD ranges follow Table 11.1, the Vertical Equity Indicator and its interval follow Appendix E, and median intervals follow Appendix D. On the standard's own 54 sale example the tool reproduces the published median, COD, PRD, PRB, and VEI.

- Accepts CSV or Excel (.xlsx) sales files with automatic column mapping
- Level, uniformity, and vertical equity: median, COD, PRD, and PRB with HC3 standard errors, with 90 percent intervals so borderline results are marked not conclusive. Small and blank groups are flagged, not dropped
- Time adjustment with a slope significance test, and stratified analysis by neighborhood, characteristic, or custom column, with a scan that lists what stands out
- Modifier recommendations with editable, bounded decision rules
- Printed study, Excel workbook, Board of Equalization packet, presentation view, and a reproducible run manifest
- Runs entirely in the browser; no data leaves the analyst's machine

**Current version:** v1.6 · **Tool:** [/sales-ratio/](https://mav2clu50.github.io/WSACA/sales-ratio/) · **User and Methodology Guide:** [/sales-ratio/manual.html](https://mav2clu50.github.io/WSACA/sales-ratio/manual.html)

### County built tools (Skagit)

Tools built for the Skagit County Assessor's Office and published so other counties can adapt them.

**Skagit page:** [/skagit/](https://mav2clu50.github.io/WSACA/skagit/) lists every tool the Skagit office uses, including the two statewide tools above, grouped by who uses them, with each tool's status.

**Make your own version:** the Skagit page links a plain guide, [/skagit/build-your-own/](https://mav2clu50.github.io/WSACA/skagit/build-your-own/), for offices that want to copy a tool, make their own copy of the library, or build a new tool with AI. Questions go to Danny Hagen, Skagit County Assessor, at dhagen@skagitcountywa.gov.

- **[Tax District Levy Trends](https://mav2clu50.github.io/WSACA/skagit/levytrends/).** Every Skagit taxing district, every year since 2010, from the certified levy sheets, with the reason behind each notable change. Includes an annual update runbook another county can follow. Live, v1.2. [Docs](docs/tools/levy-trends.md)
- **[Remodel and Addition Worksheet](https://mav2clu50.github.io/WSACA/skagit/remodel/).** Suggested effective age, condition, and quality after a remodel or addition, using IAAO weighted effective age. Internal, v1.4.2, in calibration. [Docs](docs/tools/remodel-worksheet.md)
- **[Comparable Sales Finder](https://mav2clu50.github.io/skagit-comparable-sales/).** Finds recent sales like a Skagit County property, on a map, side by side, and in a report. Also builds appeal packets, stipulations, and appeal letters. It holds real Skagit parcel data from the county's public download, so it lives in its own repository and not in this one. Another office can [make its own](https://mav2clu50.github.io/WSACA/skagit/comparable-sales/) from one spreadsheet, on its own computer. It has an office page and a separate [public page](https://mav2clu50.github.io/skagit-comparable-sales/public.html) without the office tools. Each page has its own version. Office page internal, v0.34, staff testing. Public page early version, v0.31, in testing. [Docs](docs/tools/comparable-sales.md) and [guide for other counties](https://github.com/Mav2clu50/skagit-comparable-sales/blob/main/ADOPTING.md)
- **[All Staff Agenda Builder](https://mav2clu50.github.io/WSACA/skagit/AllStaffAgendaBuilder/).** A one page printable monthly staff meeting agenda, shared as an example of what a small office tool can do. Internal, v1.3. [Docs](docs/tools/all-staff-agenda-builder.md)
- **[Levy Rate Sheet Builder](https://mav2clu50.github.io/WSACA/skagit/LevyRateSheetBuilder/).** Reads four PACS reports and builds the 11x17 levy rate sheet and the letter size copy recorded with the Auditor, which carries the RCW 84.52.080 certificate, from the same data, with an editable draft and checks. Internal, v1.6.0. [Docs](docs/tools/levy-rate-sheet.md)

### Legislative modeling

**Independent analysis by Danny Hagen, Skagit County Assessor. Not a WSACA position.**

Pages under `/legislative-modeling/` model what a proposed law would do. They are kept in their own section because they are one author's analysis. WSACA has not reviewed, endorsed, or supported them.

- **[Vibrant Cities Act Impact Calculator](https://mav2clu50.github.io/WSACA/legislative-modeling/vibrant-cities-act/).** Shows what the Vibrant Cities Act (draft of September 15, 2026) would do in Mount Vernon using Skagit County's 2026 assessment roll, and gives any county a calculator to run its own city from one file. It takes no position on the bill. Results are estimates for discussion, not an official determination of any tax. v2.0. [Docs](docs/tools/vibrant-cities-act.md)
- **[Personal Property Exemption Calculator](https://mav2clu50.github.io/WSACA/legislative-modeling/personal-property-exemption/).** Shows who would pay if every business got a $50,000 personal property exemption, and which taxing districts would lose money. Has a rough estimate for each of the 39 counties, and a closer answer from a county's own file. Early version, v1.6, open for feedback. [Docs](docs/tools/personal-property-exemption.md)
- **[Low Value Exemption Calculator](https://mav2clu50.github.io/WSACA/legislative-modeling/low-value-exemption/).** Shows what would happen if the $500 exemption in RCW 84.36.015 rose to 2 percent of a county's median residential value. Danny Hagen proposed this change. Early version, v1.6, open for feedback. [Docs](docs/tools/low-value-exemption.md)

## How these tools are built

Each tool is plain HTML, CSS, and JavaScript: no build step, no framework, and no external dependencies at all. Fonts and libraries are built into each file, so a page makes no outside requests when it loads or runs. Each is a single self-contained file that runs entirely in the browser, with no backend and no data transmission. The one exception is the Comparable Sales Finder, which is kept in its own repository: its page is built from several files, and it shows house photos from the county's website. The embedded fonts and libraries and their licenses are listed in [THIRD-PARTY-NOTICES.md](THIRD-PARTY-NOTICES.md). The repository is structured to hold multiple tools side by side as the collection grows.

The tools were built with substantial help from AI and refined through feedback from WSACA member counties. No tool here makes an official determination.

## Using and adapting the tools

Every tool here is open source and free to use. Any assessor's office, in Washington or anywhere else, is welcome to:

- Link to a live tool from a county website
- Embed it via iframe
- Fork the repository and host a county-branded version
- Download one tool and post it on a county website
- Try a tool with its own data before deciding anything, since files are read in the browser and never uploaded
- Suggest improvements via issue or pull request

Nothing about the approach is specific to Washington. If the model is useful, use it.

## Acknowledgments

Built by Danny Hagen, Skagit County Assessor and current WSACA President.

The Property Tax Exemption Screening Tool was developed with feedback from many WSACA member counties, most consistently Whatcom County (Falon Hoven, Chief Deputy Assessor), along with substantive review from Thurston (Steven Drew, JJ), Spokane (Tom, Jess), Pierce, Skamania (Gabe), Yakima, and San Juan (Melanie Correll, Annie Minich, Megen). Initial inspiration came from a draft DOR flyer prepared by Thurston County.

The v3 screener also reflects Grays Harbor feedback (Dan Lindgren).

The Sales Ratio Analysis tool was developed with feedback from Yakima, Clark, and Whatcom counties.

The WSACA Public Engagement Committee provided structural feedback during development.

## About WSACA

The Washington State Association of County Assessors is a standing professional organization representing the elected and appointed assessors of Washington's 39 counties. WSACA works alongside the Washington Association of County Officials (WACO) to advance the practice of property assessment statewide.

## License

This repository is open source. It is published with the intent that any county assessor's office, in Washington or elsewhere, may freely use, adapt, embed, or extend these tools for the benefit of the homeowners they serve. It is released under the MIT License. See [LICENSE](LICENSE) for the full terms.

The MIT License covers the code and the text in this repository. It does not cover the Skagit County seal, the WSACA logo, or the photographs, which stay with their owners; replace them with your own in any copy you publish. Fonts and libraries built into the tools keep their own licenses, listed in [THIRD-PARTY-NOTICES.md](THIRD-PARTY-NOTICES.md).
