# How the Tools Are Built and Checked

## The build pattern

Every tool in the library follows the same pattern, because it is the one a small office can host, audit, and maintain:

- **A single HTML file.** Markup, styles, and script in one file. Libraries the tool needs (for example SheetJS for Excel files in the sales ratio tool) are embedded, not loaded from elsewhere.
- **No backend.** Nothing is sent to a server. Hosting is any static web host, including GitHub Pages or a county website.
- **No install.** It runs in any current browser.
- **Accessible.** Semantic headings, keyboard focus indicators, screen reader announcements, and WCAG AA color contrast. The exemption screener's v3 release brought these up to standard after member feedback.
- **Versioned in place.** A new major version gets its own folder. Old versions stay reachable.

## How AI is used

The tools are written with substantial help from AI. The division of labor is what makes that defensible:

- The assessor supplies the domain knowledge: the statute, the IAAO method, the decision rules a Washington office actually uses, and what a correct answer looks like.
- The AI accelerates the execution: writing and restructuring the code, the interface, and the first drafts of documentation.
- The assessor checks the output against real data and professional judgment before anything is shared.

A tool that runs is not the same as a tool that is correct. The gap is invisible to someone without the underlying expertise, which is why every tool here is validated by practitioners before release.

## The validation standard

Before a tool is offered to other counties it has to pass these checks.

1. **Statutory and methods review.** Every rule traces to a cited RCW, WAC, DOR publication, or IAAO standard section. Draft standards are labeled as draft.
2. **Real data test.** The tool is run on real county data and its results compared against an independent professional result. For the sales ratio tool that meant comparing its modifier suggestions against what Skagit's own appraisal staff proposed independently.
3. **Outside county review.** At least one county other than the builder's runs it and reports back. The exemption screener went through rounds with Whatcom, Thurston, Spokane, Pierce, Skamania, Yakima, San Juan, and Grays Harbor. The sales ratio tool was reviewed by Yakima, Clark, and Whatcom.
4. **Edge cases written down.** When feedback exposes a confusing result, the fix is recorded next to the code so the reason survives. Example: after Grays Harbor feedback in November 2026, the screener now states which deduction it applied and why, because a rental income entry that correctly changed nothing looked like a broken field.
5. **Disclosure.** The tool states that it was built with AI help and that its result is not an official determination.

## Maintaining a tool

- Keep a runbook for any tool that needs annual data. The Levy Trends runbook in [levy-trends.md](tools/levy-trends.md) is the model: what to update, where each number comes from, and the checks to run before publishing.
- Record source data corrections beside the data, with the reason, so nobody "fixes" a correct value back to a typo in the source.
- Update the tool's documentation in the same change as the tool.
