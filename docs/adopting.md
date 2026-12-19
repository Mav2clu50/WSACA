# Using and Adapting a Tool

Any assessor's office, in Washington or elsewhere, can use these tools. There are four ways to do it, from least to most effort.

For step by step instructions written for office staff, including how to build a new tool with AI, see the Skagit County Assessor's Office guide [Make Your Own Version](https://mav2clu50.github.io/WSACA/skagit/build-your-own/) (`skagit/build-your-own/index.html`).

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

Check with your county IT or web vendor first. Some county content systems strip iframes.

## 3. Host your own copy

Because each tool is one HTML file, you can download it and post it on your own site. This is the right choice if your county requires that public pages be hosted on county infrastructure. Recheck the library for updates each year, especially before the tax year changes.

## 4. Fork and rebrand

To make a county version (your seal, your contact information, your data), fork the repository on GitHub, edit the file, and publish from your fork. Tools under `/skagit/` are the most likely candidates. Levy Trends in particular is built so another county can replace the Skagit district data and follow the same annual runbook.

## Giving feedback

Report a problem or suggest an improvement by opening an issue on GitHub, or by contacting the WSACA President. Much of what makes these tools work came from county feedback, and it is credited in each tool's documentation.
