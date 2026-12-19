# Instructions for AI assistants working on the WSACA Tool Library

This file is for Claude and other AI coding assistants. If you are a person, start with `README.md` and `docs/README.md`.

This repository holds free, open source tools for county assessors, published by the Washington State Association of County Assessors (WSACA) and served live on GitHub Pages at https://mav2clu50.github.io/WSACA/. Counties link to and embed these pages. Treat every change as a change to a public website that other governments depend on.

## Read before changing anything

| If you are... | Read |
|---|---|
| Changing any tool | `docs/principles.md` and `docs/building-tools.md` |
| Changing a specific tool | its page in `docs/tools/` |
| Adapting a tool for another county | `docs/adopting.md` |
| Refreshing annual data | the runbook in that tool's page in `docs/tools/` |

## Layout

| Path | Tool |
|---|---|
| `v3/` (with `v1/`, `v2/` kept live) | Property Tax Exemption Screening Tool |
| `sales-ratio/` | Sales Ratio Analysis, with `manual.html` |
| `skagit/` (`skagit/index.html`) | Skagit County landing page: lists every tool the Skagit office uses, with status. Update it when a Skagit tool is added or its status changes. |
| `skagit/levytrends/` | Tax District Levy Trends, Skagit County |
| `skagit/remodel/` | Remodel and Addition Worksheet, Skagit County |
| `skagit/AllStaffAgendaBuilder/` | All Staff Agenda Builder, Skagit County |
| `skagit/LevyRateSheetBuilder/` | Levy Rate Sheet Builder, Skagit County |
| `legislative-modeling/vibrant-cities-act/` | Vibrant Cities Act Impact Calculator (independent analysis, not a WSACA position) |
| `docs/` | Library documentation |

## Rules

1. **Do not move or rename published folders or files.** Counties link to these exact URLs. A new major version gets a new folder, and the old one stays live.
2. **One tool, one self contained HTML file.** Markup, styles, script, and libraries in the file. No build step, no backend, no external requests at runtime.
3. **No data leaves the browser.** Do not add analytics, logging, uploads, or calls to any server. Never commit county sales files, taxpayer records, or other real parcel level data to this repository. Use fictional test data.
4. **Cite the authority.** Every rule traces to an RCW, WAC, Department of Revenue publication, or IAAO standard and section. If you cannot confirm a citation, say so; never invent one.
5. **Name the statistical method.** State the estimator and its assumptions, and flag where it is fragile. Small samples are reported, not dropped.
6. **Keep the disclosures.** Each tool says it was built with substantial help from AI and that its result is not an official determination.
7. **Keep accessibility.** Semantic headings, visible keyboard focus, screen reader announcements, WCAG AA contrast.
8. **Respect deliberate defaults.** Defaults that reflect Washington practice or statute (for example a January 1 valuation date under RCW 84.40.020) stay the defaults unless the maintainer agrees to change them.
9. **Document in the same change.** Update the tool's manual or `docs/tools/` page, and record any edge case or source data correction beside the code or data with the reason.

## Validation

A tool that runs is not the same as a tool that is correct. Before proposing a change that can move a number:

- Test against fictional data with known answers.
- Recompute changed statistics independently and compare.
- Run the same input through the current live version and the change, and explain every difference.
- Write up what was tested and what was not.

The full standard is in `docs/building-tools.md`. Final responsibility for every published number rests with the assessor who publishes it, not with the assistant.

## Forking for your county

If you are helping a county adapt a tool, work in that county's fork. Replace Skagit data and branding, keep the disclosures and citations, and follow the tool's runbook. Credit the original tool and keep the MIT license notice.
