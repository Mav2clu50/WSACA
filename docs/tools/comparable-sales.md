# Comparable Sales Finder (Skagit County)

**Office page:** [mav2clu50.github.io/skagit-comparable-sales](https://mav2clu50.github.io/skagit-comparable-sales/), for appraisers, appeal staff, and front counter staff
**Public page:** [public.html](https://mav2clu50.github.io/skagit-comparable-sales/public.html), for homeowners. It is a separate file without the appeal packets, settings, or other office tools
**Status:** office page 0.36 and public page 0.32, both in testing. Each page has its own version and its own list of changes: [office](https://github.com/Mav2clu50/skagit-comparable-sales/blob/main/changes/office.md), [public](https://github.com/Mav2clu50/skagit-comparable-sales/blob/main/changes/public.md)
**How it works and make your own:** [guide](https://mav2clu50.github.io/WSACA/skagit/comparable-sales/) and [maker](https://mav2clu50.github.io/skagit-comparable-sales/make/)
**Full documentation:** [README](https://github.com/Mav2clu50/skagit-comparable-sales#readme) and [guide for other counties](https://github.com/Mav2clu50/skagit-comparable-sales/blob/main/ADOPTING.md)

This page is a short catalog entry. The tool holds real parcel data from Skagit County's public download, and this library does not take parcel data, so the tool and its documentation live in [their own repository](https://github.com/Mav2clu50/skagit-comparable-sales).

## What it does

Pick a home and it finds the five recent sales most like it. It shows them on a map, side by side, and in a report that prints. Staff can turn the same sales into an appeal packet, a stipulation, a withdrawal, or a first letter to a taxpayer who appeals. A packet can start from a petition or from a parcel number alone.

- Each sale has a score from 0 to 100, from size, location, quality, age, condition, style, lot size, sale date, and site. Every weight and limit can be seen and changed in Settings.
- Each sale is marked more desirable, less desirable, or about the same as the home.
- Sale prices are shown as they were paid. The office page also makes a rough estimate of market value from similar sales, to sort appeals. It is for staff, it never prints, and it is only right about half the time, so an appraiser decides each one.
- Staff can add a batch of appeals at once. They are grouped by neighborhood. Each one gets a suggested outcome, and its packet is ready when it opens.
- Staff can swap, add, remove, and lock sales, or enter one by hand. The tool suggests and staff decide.

## What it is not

It does not set values. Skagit's values come from a ratio study, neighborhood by neighborhood. The sales are screened by rules and have not been confirmed by the office. AI helped write the code. The scores and figures come from fixed formulas, not from AI. Its results are not an official determination.

## For another county

1. **Look around** the live page.
2. **Make your own.** The [maker](https://mav2clu50.github.io/skagit-comparable-sales/make/) takes an office's name and one spreadsheet, and gives back a finished public page with its own homes in it. It reads the files on the office's own computer and does not send them anywhere.
3. **Want the office page too,** with appeal packets? That takes someone comfortable editing files, or an AI assistant your county has approved. The [guide for the office page](https://github.com/Mav2clu50/skagit-comparable-sales/blob/main/ADOPTING.md) has the steps.

## How it was checked

Separate code works out the same top five from the written rules, checks the numbers in the appeal packets, and tests reading a made up petition. What was tested, what was not, and how close the picks come to real prices are under "What is known about accuracy" in the [README](https://github.com/Mav2clu50/skagit-comparable-sales#readme). It has not had an outside county review, which the library asks for before a tool is offered statewide.
