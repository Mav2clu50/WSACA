# All Staff Agenda Builder (Skagit County)

**Live:** [/skagit/AllStaffAgendaBuilder/](https://mav2clu50.github.io/WSACA/skagit/AllStaffAgendaBuilder/)
**Audience:** office staff preparing the monthly all staff meeting
**Status:** in use, version 1.1

This tool was built with substantial help from AI. The page says so in its footer. The sentence is not printed on the agenda itself, because an agenda is not a determination of anything.

## What it does

Builds a one page, printable all staff meeting agenda. Fill in what applies this month; blank sections stay off the agenda.

- Meeting date, time, and location, opening with the EOC assignment of duties
- This month's items, one per line, with a leading dash for a sub point
- An optional shaded box: quote, stat, or question of the month, or a "Did you know?"
- Closing trivia question with prize, and "Anything to add?" as the last item
- Work anniversaries generated each month from a staff roster (name, hire month and year)
- County seal, nine header photos with a "change with the season" choice, photo strength, rule color, and mission statement
- A "Fill up to" control that sets how much of the page the text may use; the type size is fitted to it
- **Start a new month:** proposes the next third Thursday, keeps hot topics and budget news, moves "outreach coming up" to "outreach recap", and shows the rest of last month as gray suggestions with a "Reuse last month's" button
- Three ways out: **Download PDF**, **Download Word file**, and **Copy as text**

## Self contained

The page is one file and makes no outside requests. JSZip 3.10.1 (Word file), jsPDF 2.5.1 (PDF), and the Public Sans font are embedded in the file with their license notices. Both downloads work with no internet connection. If a damaged copy of the file ever lacks one of the libraries, the buttons stay on screen and the page says what is missing.

## Date standardization

"Standardize dates and times" is on by default. It turns "12/4" into "December 4th", "1/27-30" into "January 27th to 30th", "Sept. 25" into "September 25th", and "9-10 am" into "9 to 10 AM".

Version 1.1 tightened it so it no longer rewrites fractions and ratios. A bare month/day is left as typed when:

- a ratio or label word comes before it ("COD 8/12", "Ratio 9/10", "Score was 9/10", "Room 3/4", "about 2/3")
- a quantity word follows it ("3/4 complete", "5/8 inch", "2/3 majority vote", "10/12 parcels reviewed")
- it is part of a mixed number ("2 1/2 hours")
- it already has an ordinal ending ("7/4th", "2/3rds")
- the day does not exist ("2/30", "6/31", "April 31")
- another word follows and the number could be a proper fraction with a small bottom number ("3/4 budget items")

When in doubt it leaves the text alone. A date left as "3/4" is harmless; a fraction turned into "March 4th" is wrong. If a real date is not picked up, add the year ("3/4/27") or type the month name. Month names in all lower case or all capitals ("june 3") are not standardized.

The test list has 54 typed strings with expected results; all 54 pass in version 1.1, and 20 of them were wrong in the earlier version.

## What the page checks and tells you

- **Roster lines it cannot read.** Each roster line must be name, comma, hire month as a number, slash, four digit year ("Pat, 3/2016"). Lines in any other form are counted and listed under the roster box, and a note appears under Work anniversaries. A person hired in the meeting year has zero years and is left out on purpose.
- **Characters the PDF cannot print.** The PDF uses a built in font that only has Western European (Latin 1) characters. Names with letters such as Ł, ő, ș, ž, đ, or Vietnamese marks print correctly in the preview, the Word file, and Copy as text, but not in the PDF. The page lists the characters and where they are, and Download PDF asks before saving a PDF without them. Curly quotes, long dashes, and the ellipsis character are swapped for plain ones.
- **Too long for one page.** The status line says so. Download PDF then saves nothing and says why. Download Word file still works and runs onto a second page.
- **A long location.** The date, time, and location line in the PDF is set smaller (down to 9 point) and then wrapped so it never prints over the name on the right.

## Data and backups

Entries live only in the browser that made them (one browser storage entry, which includes the roster). Use **Save backup** to keep a file with the month's entries, roster, logo, and settings, and **Load a backup** on another computer or after clearing the browser. Nothing is sent anywhere.

A backup file is checked when it is loaded: only known fields are kept, each must be the expected kind of value, and a logo must be a PNG or JPEG image. The same check runs on what the browser has stored. The time stamp in a backup is local time.

## Adapting it for another county

A county that forks this tool has to replace every item below. Until it does, its agendas print Skagit's name and Assessor.

| What | Where in `skagit/AllStaffAgendaBuilder/index.html` |
|---|---|
| Office name, the assessor's name, and title that print in the agenda header | the `OFFICE` line near the top of the script |
| The line under the page heading ("Skagit County Assessor's Office. Fill in what applies...") and the page title | the `<title>` and the first paragraph in the page body |
| The office name in the page footer | the `<footer>` near the end of the page body |
| County seal | the `SEAL` line (a 320 by 320 PNG as a data URL), or upload a logo under Look and save a backup |
| Nine header photos and their names, and the season rotation | the `PHOTOS` and `ROTATE` lines |
| Mission statement | the `MISSION` line, or type a new one under Look |
| Staff roster | typed into the page; it is stored in the browser and the backup file, never in the repository |
| "Open with EOC assignment of duties" | the checkbox label in the page body and the matching text in `buildModel` |
| Section names and the gray example text in each box (some examples name Skagit events and places) | the `SECTIONS` list |
| The browser storage name | the `KEY` line (`skagit-allstaff-agenda-v1`); change it so two counties on one site do not share entries |

Keep the AI sentence in the footer, the license notices at the top of the file and in front of each library, and the MIT license notice.

**Photos and seal.** The nine header photos and the Skagit County seal are Skagit's. Whether another county may reuse the photos under this repository's MIT license has not been confirmed with the photographer or owner. Until it is, another county should use its own photos and must use its own seal.

## Leftover code for running inside Claude

A few lines mention `window.claude`. They only run when this same file is opened inside Claude as an artifact, where saving a file works differently. On the published page they do nothing and make no request.

## Not tested

Microsoft Word itself (the Word file was opened with LibreOffice and python-docx only), a real screen reader, and whether jsPDF 2.5.1 has open security advisories.
