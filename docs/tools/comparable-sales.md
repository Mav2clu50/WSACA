# Comparable Sales Finder (Skagit County)

**Office page:** [mav2clu50.github.io/skagit-comparable-sales](https://mav2clu50.github.io/skagit-comparable-sales/), for appraisers, appeal staff, and front counter staff
**Public page:** [public.html](https://mav2clu50.github.io/skagit-comparable-sales/public.html), for homeowners. It is a separate file without the appeal packets, settings, or other office tools
**Status:** office page 0.33 and public page 0.30, both in testing. Each page has its own version and its own list of changes: [office](https://github.com/Mav2clu50/skagit-comparable-sales/blob/main/changes/office.md), [public](https://github.com/Mav2clu50/skagit-comparable-sales/blob/main/changes/public.md)
**Full documentation:** [README](https://github.com/Mav2clu50/skagit-comparable-sales#readme) and [guide for other counties](https://github.com/Mav2clu50/skagit-comparable-sales/blob/main/ADOPTING.md)

This page is a short catalog entry. The tool holds real parcel data from Skagit County's public download, and this library does not take parcel data, so the tool and its documentation live in [their own repository](https://github.com/Mav2clu50/skagit-comparable-sales).

## What it does

Pick a home and it finds the five recent sales most like it. It shows them on a map, side by side, and in a report that prints. Staff can turn the same sales into an appeal packet, a stipulation, a withdrawal, or a first letter to a taxpayer who appeals. A packet can start from a petition or from a parcel number alone.

- Each sale has a score from 0 to 100, from size, location, quality, age, condition, style, lot size, sale date, and site. Every weight and limit can be seen and changed in Settings.
- Each sale is marked more desirable, less desirable, or about the same as the home.
- Sale prices are shown as they were paid. They are never adjusted.
- Staff can swap, add, remove, and lock sales. The tool suggests and staff decide.

## What it is not

It does not set values. Skagit's values come from a ratio study, neighborhood by neighborhood. The sales are screened by rules and have not been confirmed by the office. AI helped write the code. The scores and figures come from fixed formulas, not from AI. Its results are not an official determination.

## For another county

1. **Look around** the live page.
2. **Try it with your own homes.** One spreadsheet is enough. The page reads it on your own computer and does not send it anywhere. Turn off house photos in Settings first, because photos come from Skagit's website by parcel number.
3. **Publish your own version.** This takes someone comfortable editing files, or an AI assistant your county has approved.

The [guide for other counties](https://github.com/Mav2clu50/skagit-comparable-sales/blob/main/ADOPTING.md) has the steps, the columns to include, what is specific to Skagit, known limits on parcel numbers, and what to check first.

## How it was checked

Separate code works out the same top five from the written rules, checks the numbers in the appeal packets, and tests reading a made up petition. What was tested, what was not, and how close the picks come to real prices are under "What is known about accuracy" in the [README](https://github.com/Mav2clu50/skagit-comparable-sales#readme). It has not had an outside county review, which the library asks for before a tool is offered statewide.
