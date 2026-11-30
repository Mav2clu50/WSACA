# Remodel and Addition Worksheet (Skagit County)

**Live:** [/skagit/remodel/](https://mav2clu50.github.io/WSACA/skagit/remodel/)
**Audience:** residential appraisers
**Status:** internal tool, version 1.4.0, model in calibration

## What it does

Suggests an effective year built, condition, and quality for a dwelling after a remodel, an addition, or both. Every suggestion is pending appraiser confirmation. The worksheet informs judgment; it does not replace it.

Inputs, in three panels:

1. **Property before the work:** original living area, year built, effective year built before the work, quality and condition before.
2. **The remodel:** extent, year completed, remodeled area inside the original footprint, and whether the kitchen, primary bath, or other baths were redone.
3. **Addition (optional):** added living area, year, and quality (defaults to the existing house).

Results compute live as soon as the required fields are complete.

## Method

Weighted effective age per IAAO, *Property Assessment Valuation* (3rd ed.). The effective age of a modernized or remodeled improvement is built from its components: the renewed share of replacement cost is weighted at the age of the remodel and the untouched share at its prior effective age. Additions are blended by their share of total cost at their own age, after the modernized portion is computed. Quality reflects the materials and workmanship of the whole dwelling and always requires field confirmation.

This fits the office's working rule that effective age owns documented, permit backed interventions and condition owns ordinary maintenance variance, which keeps the discretionary input tied to auditable events.

## Calibration mode

While the model is being calibrated, a Model settings panel is visible. Settings can be saved and loaded as JSON (the file name carries the tool version) or reset to defaults.

When calibration is finished:

1. Set `TUNING_ENABLED = false` at the top of the file.
2. Bake the final values into `DEFAULTS`.
3. Bump `TOOL_VERSION`. Appraisers then see a locked model with the version stamp.

## Adapting it

The method is general. Component cost shares and condition and quality scales are Skagit's; another county should replace them with its own before use.
