# All Staff Agenda Builder (Skagit County)

**Live:** [/skagit/AllStaffAgendaBuilder/](https://mav2clu50.github.io/WSACA/skagit/AllStaffAgendaBuilder/)
**Audience:** office staff preparing the monthly all staff meeting
**Status:** in use, version 1.3

This tool was built with substantial help from AI. The page says so in its footer. The sentence is not printed on the agenda itself, because an agenda is not a determination of anything.

## What it does

Builds a one page, printable all staff meeting agenda. Fill in what applies this month; blank sections stay off the agenda.

- Meeting date, time, and location, opening with the EOC assignment of duties
- This month's items, one per line, with a leading dash for a sub point
- **Paste a whole agenda:** one box that reads the section names and fills every section at once
- **Speaker notes:** lines starting with `>` print only on **Download my copy (with notes)**, along with the trivia question and answer
- **Promotions and growth:** its own section near the top of the agenda
- **Past agendas:** every agenda is kept in the browser and can be opened again
- **Undo:** one step back, with redo
- An optional shaded box: quote, stat, or question of the month, or a "Did you know?"
- Closing trivia question with prize, and "Anything to add?" as the last item
- Work anniversaries generated each month from a staff roster (name, hire month and year)
- County seal, nine header photos with a "change with the season" choice, photo strength, rule color, and mission statement
- A "Fill up to" control that sets how much of the page the text may use; the type size is fitted to it
- **Start a new month:** proposes the next third Thursday, keeps hot topics and budget news, sorts outreach and conferences by date (below), and shows the rest of last month as gray suggestions with a "Reuse last month's" button
- Three ways out for the handout: **Download PDF**, **Download Word file**, and **Copy as text**

## Paste a whole agenda

Put each section name on its own line with its items under it. The names on the boxes and the names on the printed agenda both work, so text from Copy as text can be pasted back in. Plain text, numbered lists, and Markdown lists are read.

- Only the sections named in the text are replaced. The rest stay as they are.
- Everyday words such as "Budget" or "Social" count as section names only when marked as a heading (`#` or `**bold**`), ending in a colon, or in capitals. Otherwise they are items.
- Lines that fit no section stay in the paste box, and the page says how many. Nothing is dropped silently.
- It also reads the meeting date, time, and location, "Something to think about" (Kind, Text, Source), the trivia question and answer, and the next meeting date.

## Speaker notes

A line starting with `>` is a note on the item or sub-point above it. Notes never appear in the preview, the PDF, the Word file, or Copy as text. They do appear on the form, in Past agendas, and in the backup file. The speaker copy is a separate PDF marked "SPEAKER COPY WITH NOTES. NOT THE HANDOUT." on every page, in 12 point type, on as many pages as it needs.

## How Start a new month sorts by date

It reads the last date in each item and its sub-points and compares it with the new meeting date.

| Box | Before the new meeting | On or after it | No date |
|---|---|---|---|
| Outreach coming up | moves to Outreach recap | stays | stays, and the page says to check it |
| Conferences and travel | offered by "Add last month's other lines" | stays | offered by the same button |

A date with no year is taken as the first one on or after 90 days before last month's meeting, so "January 15" in a December agenda is next January. "In April" with no day counts as the whole month. The date standardizer's rules decide what is a date, so an unclear "3/4" counts as no date.

## Past agendas and undo

An agenda is kept when you start a new month, download it, paste over it, load a backup, or open another one. Each has its own identity, so two drafts for the same meeting date are both kept. Opening an old agenda and changing it updates that agenda. The roster, logo, mission, and look are not part of a past agenda.

Undo goes back one action (starting a new month, filling the boxes, opening or deleting a past agenda, loading a backup). It is lost when the page is closed; Past agendas are not.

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

Entries live only in the browser that made them, in two browser storage entries: this month's agenda with the roster, and Past agendas. If the browser refuses to store them, the page says so. Use **Save backup** to keep a file with the month's entries, speaker notes, past agendas, roster, logo, and settings, and **Load a backup** on another computer or after clearing the browser. Nothing is sent anywhere.

Loading a backup replaces this month's agenda and adds its past agendas to the ones already here. Backups from version 1.1 still load.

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
| The section names Paste a whole agenda understands | the `HEADS` and `LOOSE` lists |
| The browser storage name | the `KEY` line (`skagit-allstaff-agenda-v1`); change it so two counties on one site do not share entries |

Keep the AI sentence in the footer, the license notices at the top of the file and in front of each library, and the MIT license notice.

**Photos and seal.** The nine header photos and the Skagit County seal are Skagit's. Whether another county may reuse the photos under this repository's MIT license has not been confirmed with the photographer or owner. Until it is, another county should use its own photos and must use its own seal.

## Leftover code for running inside Claude

A few lines mention `window.claude`. They only run when this same file is opened inside Claude as an artifact, where saving a file works differently. On the published page they do nothing and make no request.

## Validation, version 1.3 (December 24, 2026)

Version 1.3 changed the look of the page. The sample agenda was downloaded from version 1.2 and version 1.3 in Chrome. The PDF and the speaker copy are the same picture for picture, and the Word file is the same.

## Validation, version 1.2 (December 23, 2026)

55 automated checks in Chromium, all passing, with made up entries:

- With no notes and an empty Promotions and growth box, the preview, Copy as text, Word document text, and PDF are the same as version 1.1.
- Notes placed in every box, plus the trivia question and answer, appear in none of the handout outputs and all appear on the speaker copy.
- Copy as text pasted back in gives the same agenda.
- Date sorting, undo and redo, past agendas, backups (including a 1.1 file and a crafted file), a full browser store, a phone width screen, and no outside requests.

## Not tested

Browsers other than Chromium for version 1.2, Microsoft Word itself (the Word file was opened with LibreOffice and python-docx only), a real screen reader, and whether jsPDF 2.5.1 has open security advisories.
