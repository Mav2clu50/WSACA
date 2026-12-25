# Remodel and Addition Worksheet (Skagit County)

**Live:** [/skagit/remodel/](https://mav2clu50.github.io/WSACA/skagit/remodel/)
**Audience:** residential appraisers
**Status:** internal tool, version 1.4.2, model in calibration

## What it does

Suggests an effective year built, condition, and quality for a dwelling after a remodel, an addition, or both. Every suggestion is pending appraiser confirmation. The worksheet informs judgment; it does not replace it.

This tool was built with substantial help from AI. Its results are not an official determination; the appraiser of record decides. The same sentence is in the page footer and prints with the worksheet.

Inputs, in three panels:

1. **Property before the work:** original living area, year built, effective year built before the work, quality and condition before.
2. **The remodel:** extent, year completed, remodeled area inside the original footprint, and whether the kitchen, primary bath, or other baths were redone.
3. **Addition (optional):** added living area, year, and quality (defaults to the existing house).

Results compute live as soon as the required fields are complete.

## Method

The worksheet uses a weighted effective age.

1. **Renewed share.** The extent chosen (cosmetic, moderate, major, down to the studs) gives a percentage of replacement cost new. That percentage is multiplied by the share of the original square footage that was remodeled. Kitchen, primary bath, and other bath weights are then added, and the total is capped.
2. **Blend for the original footprint.** The renewed share is carried at the age of the remodel. The untouched share is carried at its prior net depreciation age (effective age plus the condition weight in years).
3. **Addition.** An addition is blended in by its share of the combined **square footage**, at its own age, after step 2. The tool does not blend by cost share. (An "Addition cost factor" setting exists and defaults to 1.0, which means plain square footage. The quality blend always uses plain square footage.)
4. **Condition and the pair.** The suggested condition has a weight in years in the office depreciation model. The suggested effective year built is moved by that weight so that the pair, entered together, lands on the blended target. Enter both or neither.
5. **Quality** reflects the materials and workmanship of the whole dwelling and always requires field confirmation.

This fits the office's working rule that effective age owns documented, permit backed interventions and condition owns ordinary maintenance variance, which keeps the discretionary input tied to auditable events.

## Sources, and what has no source

- **Additions by square footage: confirmed.** Washington State Department of Revenue, Property Tax Division, *Effective Age on Improved Property with an Addition*, at `https://propertytax.dor.wa.gov/sites/default/files/2023-07/EffectiveAgewithAddition.pdf`. The guidance weights each section's effective age by its share of total square footage, rounds, and then leaves the final figure to appraiser judgment. Its worked example (original at effective age 18 and 75 percent of the area, addition at age 1 and 25 percent) gives 13.75, rounded to 14. The worksheet returns 14 for the same case. The guidance also says the method should be written into the office's policies and procedures. The document was re-read on December 18, 2026 through a text summary of the PDF, not by eye; the title above is the document's heading as that reading gave it.
- **IAAO, *Property Assessment Valuation* (3rd ed.): not confirmed.** Earlier versions of this page and of the tool cited the book for the remodel method. No chapter or page has been confirmed, and the book is not online. It is not cited as authority until someone checks the passage.
- **The settings: no published source.** The extent percentages (cosmetic 10 to 15 percent, moderate 25 to 35, major 45 to 60, studs 75 to 85), the room weights (kitchen 10 percent, primary bath 5, each other bath 3), the 90 percent cap, the condition weights in years (L +8, F +4, A 0, G minus 4, VG minus 8, E minus 10), and the 50 year code floor age are Skagit County working values that are still in calibration. They are office judgment, not figures from a cost manual or a published study.

## Known behaviors still under review (calibration questions)

These are how the model works today. None was changed in version 1.4.1 or 1.4.2.

- **Suggested effective year earlier than year built.** On a new or nearly new house, the condition weight can push the suggested effective year built earlier than the year built (for example built 2000, cosmetic update of the whole house in 2026: suggestion 1999 with condition G). Version 1.4.1 shows a plain warning when this happens. It does not change the suggestion.
- **A small job gives a full condition step.** The condition step depends on the extent chosen, not on how much area was touched. A 10 square foot cosmetic update on an average condition house suggests condition G and an effective year four years older. Net depreciation is unchanged only if both are entered.
- **Room weights are added on top of the area percentage.** The area percentage already includes the kitchen and baths, and the room weights add to it. A full gut with a kitchen and three baths adds to more than 100 percent, which is why the cap exists.

## Input checks

The page refuses, with a message: living area under 100 square feet, a year that is not a whole number, a year built or effective year built outside 1850 to the current year, a remodel year before the year built or in the future, a remodeled area of zero or larger than the footprint, other baths that is not a whole number from 0 to 9, and an addition year before the year built or in the future. An effective year built earlier than the year built is accepted with a note.

## Calibration mode

While the model is being calibrated, a Model settings panel is visible. Settings can be saved and loaded as JSON (the file name carries the tool version) or reset to defaults.

When calibration is finished:

1. Set `TUNING_ENABLED = false` at the top of the file.
2. Bake the final values into `DEFAULTS`.
3. Bump `TOOL_VERSION`. Appraisers then see a locked model with the version stamp.

## Validation, version 1.4.2

Version 1.4.2 changed the look of the page and no calculation. 400 made up cases were run through version 1.4.1 and version 1.4.2 in Chrome, and the results text was the same for every one. Not tested: a real screen reader, printing on paper, and browsers other than Chrome.

## Validation, version 1.4.1

Version 1.4.1 changed no calculation. 27 fictional cases were run through version 1.4.0 and version 1.4.1 in a browser and through an independent calculator. All 27 gave the same suggested effective year built, range, condition, and quality in all three. Not tested: whether the settings are right for Skagit (that needs sales and field review), and a real screen reader.

## Self contained

The page makes no outside requests. Its font (Public Sans, under the SIL Open Font License 1.1) is embedded in the file; the notice is at the top of the file. Nothing is stored and nothing leaves the browser.

## Adapting it

The method is general. The extent percentages, room weights, and condition and quality scales are Skagit's; another county should replace them with its own before use, and should write its method into its own policies and procedures.
