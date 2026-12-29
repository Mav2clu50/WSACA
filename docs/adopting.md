# Using and Adapting a Tool

Any assessor's office, in Washington or elsewhere, can use these tools. There are four ways to do it, from least to most effort.

For step by step instructions written for office staff, including how to build a new tool with AI, see the Skagit County Assessor's Office guide [Make Your Own Version](https://mav2clu50.github.io/WSACA/skagit/build-your-own/) (`skagit/build-your-own/index.html`). The guide covers the same four ways: its "Easiest" section is ways 1 and 2 here, its path 1 is way 3, and its path 2 is way 4. When one changes, change the other.

For the two statewide tools, linking or embedding is the right choice for most counties. You keep no copy, so a correction to the library reaches your visitors with no work on your part.

## 1. Link to the live tool

Link from your county website straight to the hosted page, for example:

- Exemption screener: `https://mav2clu50.github.io/WSACA/v3/`
- Sales ratio tool: `https://mav2clu50.github.io/WSACA/sales-ratio/`

Skagit County links the screener from its senior exemption page with a "Check if you may qualify" button. That is the simplest pattern and needs no technical help.

## 2. Embed it

Place the tool inside a county page with an iframe:

```html
<iframe src="https://mav2clu50.github.io/WSACA/v3/"
        title="Property Tax Exemption Screening Tool"
        style="width:100%; min-height:1400px; border:0;"></iframe>
```

Check with your county IT or web vendor first. Some county content systems strip iframes, and whether a given county platform allows a page from github.io inside a frame has not been tested. The height in the example is a starting point: the screener gets taller and shorter from step to step, so a fixed height will either scroll inside the frame or leave a gap. Adjust it for your page.

## 3. Host your own copy

Because each tool is one HTML file, you can download it and post it on your own site. This is the right choice if your county requires that public pages be hosted on county infrastructure. The file makes no outside requests, so it works on a locked down network.

A downloaded copy never updates itself. Recheck the library for updates each year, especially before the tax year changes, and read [CHANGELOG.md](../CHANGELOG.md) to see whether a change moved any result.

## 4. Fork and rebrand

To make a county version (your seal, your contact information, your data), fork the repository on GitHub, edit the file, and publish from your fork. Tools under `/skagit/` are the most likely candidates. Levy Trends in particular is built so another county can replace the Skagit district data and follow the same annual runbook.

- **The Comparable Sales Finder is different.** It has a [maker](https://mav2clu50.github.io/skagit-comparable-sales/make/): type your office's name, choose a file, and download a finished public page with your own homes in it. The [guide](https://mav2clu50.github.io/WSACA/skagit/comparable-sales/) (`skagit/comparable-sales/index.html`) explains it. The office page, with appeal packets, still takes changes to the code. [ADOPTING.md](https://github.com/Mav2clu50/skagit-comparable-sales/blob/main/ADOPTING.md) covers that.
- **Accounts.** Each person uses their own GitHub account. GitHub's terms do not allow a shared login. Create a free GitHub organization for the office with at least two owners, and fork into the organization, so the copy does not depend on one person.
- **Where the fork ends up.** At `github.com/your-organization-name/WSACA`, published at `https://your-organization-name.github.io/WSACA/` once Pages is turned on. The address is case sensitive.
- **Replace Skagit data and branding.** The seal, photographs, county name, officials' names, contact details, data, and every link that points to `mav2clu50.github.io` or `github.com/Mav2clu50`.
- **Keep the MIT notice and the credit.** Keep the `LICENSE` file and say which library tool yours started from. Keep the AI disclosure, the "not an official determination" sentence, and the citations.
- **Picking up updates.** On the fork's main page open the Sync fork dropdown, then click Update branch. If GitHub reports conflicts, read the message before discarding anything, and save a copy of every file you edited first.

## Using AI to adapt a tool

- Use an AI account your county has approved, and follow your county's AI policy.
- Never paste real taxpayer records, real sales files, income documents, or other confidential records into an AI tool. Test with made up data.
- Check every number against your own records, and open every law the AI cites.
- The assessor who publishes the tool is responsible for what it says.

## Giving feedback

Report a problem or suggest an improvement by opening an [issue on GitHub](https://github.com/Mav2clu50/WSACA/issues), or by contacting the Skagit County Assessor's Office. Much of what makes these tools work came from county feedback, and it is credited in each tool's documentation.
