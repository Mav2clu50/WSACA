# Roadmap

Working list of planned and possible work. Dates are targets, not commitments.

## Near term

- **Sales ratio tool v1.4.1: fixes from the December 2026 pre-release check.** Size neighborhood modifiers after land table factors in the "both" projection; test neighborhood trends after land tables are settled and name a change in sales mix as a possible cause; report one countywide annual rate or label both; require more than a single row before the day first date notice; add `initial_imp_av` to the column aliases; add a study stage setting (initial or final values) to the printed study. Each is described in the guide under "Known limits of version 1.4".
- **Sales ratio tool: standard citations.** The tool cites "IAAO 2025" section numbers and its footer says "Built to IAAO 2025 Standard on Ratio Studies." The 2025 text is an exposure draft, and the May 2026 draft may renumber sections. Label these as draft citations now, and update them to the adopted standard when IAAO approves it.
- **Sales ratio tool: carried over from the v1.4 review.** Sold versus unsold comparison to detect sales chasing; filter on a sale validity column; before and after mode for prior and proposed values; downloadable template file; tagged releases; time adjustment by market area where neighborhoods move at different rates.
- **Sales ratio tool: "wildcard" data analysis.** Next feature update, late 2026.
- **Sales ratio tool: four hour hands on CE training.** Late 2026 or early 2027. Built around IAAO 330 and 333 statistical material. Needs DOR approval for continuing education credit.
- **Exemption screener: 2028 threshold update.** Refresh county thresholds when DOR publishes them (see the maintenance steps in [exemption-screener.md](tools/exemption-screener.md)).
- **Levy Trends: tax year 2027.** Add after certification, following the runbook.
- **Repository housekeeping.** LICENSE added (MIT).

## Teaching and outreach

- **GIS/ValTech 2027, Louisville, February 22 to 25.** Session on how to build your own tools, drawing on [building-tools.md](building-tools.md).
- Adoption tracking: at least 20 Washington counties use the sales ratio tool as of fall 2026.

## Under consideration

- **Analytical layer on top of CAMA systems with API write back.** Ratio workflows, modifier calibration, and cost table management built for Skagit first, then offered free to other counties on the same platform.
- **Senior exemption intake support.** Document extraction and form population for exemption packets. Feasible, but the sensitivity of the data and an active vendor pilot involving several Washington counties argue for waiting.
- **Guided and advanced modes** in the sales ratio tool for offices without an analyst, inside one codebase.
- **Skagit residential cost table documentation.** The locally derived, sales backed cost table rebuild, written up as a method other counties can follow.
