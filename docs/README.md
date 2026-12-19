# WSACA Tool Library: Documentation

This folder is the reference shelf for the WSACA tool library. Each tool lives as a single HTML file elsewhere in this repository. The pages here explain what each tool does, where its numbers come from, how it was checked, and how to keep it current.

## Catalog

| Tool | Audience | Status | Live | Documentation |
|---|---|---|---|---|
| Property Tax Exemption Screening Tool | Homeowners | Current: v3 | [/v3/](https://mav2clu50.github.io/WSACA/v3/) | [exemption-screener.md](tools/exemption-screener.md) |
| Sales Ratio Analysis | Assessor staff | Current: v1.4 | [/sales-ratio/](https://mav2clu50.github.io/WSACA/sales-ratio/) | [sales-ratio.md](tools/sales-ratio.md) and the full [User and Methodology Guide](https://mav2clu50.github.io/WSACA/sales-ratio/manual.html) |
| Tax District Levy Trends (Skagit) | Public | Live, updated each year after certification | [/skagit/levytrends/](https://mav2clu50.github.io/WSACA/skagit/levytrends/) | [levy-trends.md](tools/levy-trends.md) |
| Remodel and Addition Worksheet (Skagit) | Appraisers | Internal, v1.4.0, in calibration | [/skagit/remodel/](https://mav2clu50.github.io/WSACA/skagit/remodel/) | [remodel-worksheet.md](tools/remodel-worksheet.md) |
| All Staff Agenda Builder (Skagit) | Office staff | Internal utility | [/skagit/AllStaffAgendaBuilder/](https://mav2clu50.github.io/WSACA/skagit/AllStaffAgendaBuilder/) | [all-staff-agenda-builder.md](tools/all-staff-agenda-builder.md) |
| Levy Rate Sheet Builder (Skagit) | Levy staff | Internal, v1.1.0, used once a year after certification | [/skagit/LevyRateSheetBuilder/](https://mav2clu50.github.io/WSACA/skagit/LevyRateSheetBuilder/) | [levy-rate-sheet.md](tools/levy-rate-sheet.md) |
| Vibrant Cities Act Impact Calculator | Legislators, cities, assessors | Independent analysis, not a WSACA position | [/legislative-modeling/vibrant-cities-act/](https://mav2clu50.github.io/WSACA/legislative-modeling/vibrant-cities-act/) | [vibrant-cities-act.md](tools/vibrant-cities-act.md) |

Pages under `/legislative-modeling/` model the effects of proposed legislation. They are independent analysis by their authors, not WSACA positions.

The [Skagit County page](https://mav2clu50.github.io/WSACA/skagit/) (`skagit/index.html`) lists every tool the Skagit office uses, the Skagit tools and the two statewide tools, grouped by who uses them, with the same status labels as this catalog. When a Skagit tool is added or its status changes, update that page in the same change.

The Skagit page's [Make Your Own Version](https://mav2clu50.github.io/WSACA/skagit/build-your-own/) guide (`skagit/build-your-own/index.html`), maintained by the Skagit County Assessor's Office, is the plain language companion to [adopting.md](adopting.md), for offices that want to copy a tool, fork the library, or build a new tool with AI. When the steps in adopting.md change, update the guide in the same change.

Tools under `/skagit/` were built for the Skagit County Assessor's Office first. They are published here so any county can adapt them, but they carry Skagit data and Skagit conventions until another county forks them.

## Library guides

- [Principles and commitments](principles.md): what this library promises, and what it is not.
- [How the tools are built and checked](building-tools.md): the build pattern and the validation standard every tool meets before it is shared.
- [Using and adapting a tool](adopting.md): linking, embedding, and hosting a county version.
- [Roadmap](roadmap.md): what is planned next.

## Conventions

- One tool, one self-contained HTML file. No build step, no backend, no data leaves the browser.
- Superseded versions stay live in their own folder (`/v1/`, `/v2/`) so counties that linked to them are not broken.
- Every tool says plainly that it was built with substantial help from AI.
- Statutes are cited to the RCW or WAC section, and IAAO methods to the standard and section, so a reader can check the source.
