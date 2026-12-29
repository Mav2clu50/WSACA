# WSACA Tool Library: Documentation

This folder is the reference shelf for the WSACA tool library. Each tool lives as a single HTML file elsewhere in this repository. The pages here explain what each tool does, where its numbers come from, how it was checked, and how to keep it current.

## Catalog

| Tool | Audience | Status | Live | Documentation |
|---|---|---|---|---|
| Property Tax Exemption Screening Tool | Homeowners | Current: v3.1 | [/v3/](https://mav2clu50.github.io/WSACA/v3/) | [exemption-screener.md](tools/exemption-screener.md) |
| Sales Ratio Analysis | Assessor staff | Current: v1.6 | [/sales-ratio/](https://mav2clu50.github.io/WSACA/sales-ratio/) | [sales-ratio.md](tools/sales-ratio.md) and the full [User and Methodology Guide](https://mav2clu50.github.io/WSACA/sales-ratio/manual.html) |
| Tax District Levy Trends (Skagit) | Public | Live, v1.2 | [/skagit/levytrends/](https://mav2clu50.github.io/WSACA/skagit/levytrends/) | [levy-trends.md](tools/levy-trends.md) |
| Remodel and Addition Worksheet (Skagit) | Appraisers | Internal, v1.4.2, in calibration | [/skagit/remodel/](https://mav2clu50.github.io/WSACA/skagit/remodel/) | [remodel-worksheet.md](tools/remodel-worksheet.md) |
| All Staff Agenda Builder (Skagit) | Office staff | Internal, v1.3 | [/skagit/AllStaffAgendaBuilder/](https://mav2clu50.github.io/WSACA/skagit/AllStaffAgendaBuilder/) | [all-staff-agenda-builder.md](tools/all-staff-agenda-builder.md) |
| Levy Rate Sheet Builder (Skagit) | Levy staff | Internal, v1.6.0 | [/skagit/LevyRateSheetBuilder/](https://mav2clu50.github.io/WSACA/skagit/LevyRateSheetBuilder/) | [levy-rate-sheet.md](tools/levy-rate-sheet.md) |
| Comparable Sales Finder (Skagit) | Office page: appraisers, appeal staff. Public page: homeowners | Office v0.33, public v0.30, both in testing | [office page](https://mav2clu50.github.io/skagit-comparable-sales/) and [public page](https://mav2clu50.github.io/skagit-comparable-sales/public.html) | [comparable-sales.md](tools/comparable-sales.md), with the full documentation in [its own repository](https://github.com/Mav2clu50/skagit-comparable-sales) |
| Vibrant Cities Act Impact Calculator | Legislators, cities, assessors | Independent analysis, v2.0, not a WSACA position | [/legislative-modeling/vibrant-cities-act/](https://mav2clu50.github.io/WSACA/legislative-modeling/vibrant-cities-act/) | [vibrant-cities-act.md](tools/vibrant-cities-act.md) |
| Personal Property Exemption Calculator | Legislators, assessors, businesses | Independent analysis, v1.4, not reviewed by WSACA | [/legislative-modeling/personal-property-exemption/](https://mav2clu50.github.io/WSACA/legislative-modeling/personal-property-exemption/) | [personal-property-exemption.md](tools/personal-property-exemption.md) |
| Low Value Exemption Calculator | Legislators, assessors, treasurers, districts | Analysis by the proposal's author, v1.4, not reviewed by WSACA | [/legislative-modeling/low-value-exemption/](https://mav2clu50.github.io/WSACA/legislative-modeling/low-value-exemption/) | [low-value-exemption.md](tools/low-value-exemption.md) |

Pages under `/legislative-modeling/` model the effects of proposed legislation. They are independent analysis by their authors, not WSACA positions.

The [Skagit County page](https://mav2clu50.github.io/WSACA/skagit/) (`skagit/index.html`) lists every tool the Skagit office uses, the Skagit tools and the two statewide tools, grouped by who uses them, plus a Legislative modeling section for tools in `legislative-modeling/`, with the same status labels as this catalog, word for word (the Skagit page adds a "Statewide" tag to the two statewide tools and an "Example of what's possible" tag to the Agenda Builder). When a Skagit tool is added or its version or status changes, update this catalog, that page, and the tool list in the main [README](../README.md) in the same change. Levy Trends is updated each year after certification, and the Levy Rate Sheet Builder is used once a year after certification.

The Skagit page's [Make Your Own Version](https://mav2clu50.github.io/WSACA/skagit/build-your-own/) guide (`skagit/build-your-own/index.html`), maintained by the Skagit County Assessor's Office, is the plain language companion to [adopting.md](adopting.md), for offices that want to copy a tool, fork the library, or build a new tool with AI. When the steps in adopting.md change, update the guide in the same change.

Tools under `/skagit/` were built for the Skagit County Assessor's Office first. They are published here so any county can adapt them, but they carry Skagit data and Skagit conventions until another county forks them.

## Library guides

- [Principles and commitments](principles.md): what this library promises, and what it is not.
- [How the tools are built and checked](building-tools.md): the build pattern and the validation standard every tool meets before it is shared.
- [Using and adapting a tool](adopting.md): linking, embedding, and hosting a county version.
- [What changed](../CHANGELOG.md): every release, whether results changed, and where the evidence is.
- [Roadmap](roadmap.md): what is planned next.

## Conventions

- One tool, one self-contained HTML file. (The Comparable Sales Finder is the exception. It is built from several files in its own repository, and it shows house photos from the county's website.) No build step, no backend, no outside requests, no data leaves the browser. Embedded fonts and libraries are listed in [THIRD-PARTY-NOTICES.md](../THIRD-PARTY-NOTICES.md).
- The address of a superseded version keeps working so counties that linked to it are not broken. `/v1/` and `/v2/` of the exemption screener now show an out of date notice that links to the current version, because they could give a different answer than `/v3/`.
- Every tool says plainly, on the page and on every printed or downloaded report, that it was built with substantial help from AI and that its results are not an official determination.
- Statutes are cited to the RCW or WAC section, and IAAO methods to the standard and section, so a reader can check the source.
