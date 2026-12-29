# Dress Shop 4 Lite: everything to explore

Marks: **[tried]** done on the running program; **[seen]** on screen but not used;
**[src]** read from the program's own HTML/JavaScript, not yet seen; **[help]** from its
help files or manual; **[open]** still to do. Screenshots are in the work folder
`~/work/dress-shop-4/shots/`. "PDF p." is a page of `Instructions/DS4.pdf`.

## The program in short

- "Dress Shop(TM) 4 Lite!", "Current build is 4.61" (title page). The pattern label says
  "Using Dress Shop 4.60 by Livingsoft, Inc."; the manual is for 4.0.
- Livingsoft, Inc. (Susanville, CA). Title page: "Copyright 2001 by NW Synergistic
  Software, Inc." The manual's title page: "Designed by Annette Schofield, Programmed by
  Robert Clardy - Art by Marian Jasper".
- It makes sewing patterns drafted from body measurements. There is no drawing tool: you
  enter numbers, pick garments and options, and the Java applet draws the pieces.
- The workflow, stepped with the hand icons: title page > welcome ("It's Sew Exciting!") >
  Enter Measurements > Select garments (and options) > Select Your Fabrics or Colors >
  Print Pattern Pieces. **[tried]** all of that order (`r3, r4, n1, fa1, p1`).

Size: 43 garments in five lists (9 skirts, 9 pants, 9 dresses, 7 blouses, 9 outerwear),
each with its own option page; an Accessories page; about 40 sewing options and about 15
advanced ones; 26 measurement fields; 4 fabric modes; a pattern view with about 12 buttons
plus a print panel. No menu bar of its own (the IE one belongs to the browser).

## Help and manual (main source for the guide)

| What | Where | Text in work folder |
|---|---|---|
| Manual, 113 pages | `C:\DS4\Instructions\DS4.pdf`; title page "View The Manual" | `text/DS4-manual.txt` |
| Page help, 21 files ("?" button) | `C:\DS4\Help\*.htm` | `text/help/` |
| Help Central and 4 glossaries (fabric, techniques, terms, tools) | `C:\DS4\Instructions\*.htm` | `text/instructions/` |
| Every page's text and controls | `C:\DS4\*.htm` | `text/pages/` |
| Every message box | in the pages | `text/alerts.txt` |
| Option groups per garment page | | `text/options.txt` |

Manual chapters: installation and buttons p.9-11; marking and measuring p.13-34;
garments and options p.35-39; fabrics p.40; printing, edit curve and construction p.41-44;
test garments p.45-60; pattern descriptions p.61-75; measurements and ease p.76-85;
sewing p.86-106 (printed page numbers; PDF page numbers are about one higher).

## Saving, output and limits (this stage)

- [x] **Saves: yes.** Measurements page > Save writes an IE cookie. Set "Sample Ten" (size
  10, one value changed: Crotch Length 31.5) came back after IE was closed, Windows shut
  down and the machine booted again: "Sample Ten   (1 of 1)", all values, "Last modified
  on: March 1 of 2002" (`q3, q4`). **[tried]**
- [x] On Save (and on first entering the page): "NOTE: Your measurements will be saved in
  a cookie file in your Window's Cookie directory. Do not delete your cookie files if you
  wish to preserve your measurements for future use." **[tried]**
- [x] File: `C:\WINDOWS\Cookies\anyuser@C__DS4_[N].txt`. It holds `Records` (the sets),
  `currentRecord`, and print settings `PageWidth`, `PageHeight`, `PageScale`, `BW`,
  `LeftRight`. Copy in `testdata/measurements-sample-ten.cookie.txt`. **[tried]**
- [x] The **garment choice** is not saved (see Group A, saved files). **[tried]**
- [x] **Printing ordinary pages works**: PRINT on Measurements > IE Print box > PostScript
  file. `testdata/measurement-chart-sample-ten.ps` (+png). **[tried]**
- [x] Other PRINT links: garment options (Group B), fabric page and design summary (Group C)
  print. Sewing directions cannot be reached (Group C). **[tried]** / **[src]**
- [x] **Pattern printing is blocked.** "Print It" in Full view: "Printing is disabled in
  this demonstration version. You will need to purchase a Dress Shop Lite authorization
  code from Livingsoft to enable printing." (`pt1`) **[tried]** The check is in that one
  button; we did not try to get round it (browser menu, keyboard or otherwise), and
  shouldn't. Needs a Lite authorization code. Screen pictures of the patterns are fine.
- [ ] "Sorry, that item is not available." for a garment the edition lacks. **[src]**
- [ ] "The sewing instructions and videos are only included in the full release of Dress
  Shop 4.0. Visit Help Central for upgrade directions." **[src]** find where it shows.
- [x] No export to any other file format was found in the pages. **[src]**
- [x] Welcome page link "If you wish to enter an activation code, click here." asks
  "ENTER YOUR NAME: Or, just cancel to get the default garments." then "What is your
  authorization code?" **[src]**; opened and cancelled in Group A (`w_act`).

## Group A: start pages, help, measurements, files  (done, stage 2)

Screenshots are in the work folder `shots/`. **[tried]** / **[help]** / **[src]** / **[open]** as above.

### Title page `DS4Lite.htm` ("Dress Shop - Microsoft Internet Explorer", menus and toolbar shown)

- [x] "Click here to continue." opens the program's own window (no menus or toolbar), titled
  "Dress Shop version 4.0 by Livingsoft, Inc.". The title page stays open behind it. **[tried]**
- [x] Credits (click the lady, or "Published and Produced by Livingsoft, Inc."; lady tried,
  `t_credits`): "Dress Shop(TM) Version 4 - Build 4.42", "Designed by Annette Schofield,
  Programmed by Robert Clardy, Art by Marian Jasper", "Documentation, Testing, and Support by
  PeggySue Moellman", "Fashion Consulting and Pattern Verification by Zhanna Arujava",
  special thanks to Kaaren Hoback, Marcia Gallagher and Joyce. "Shipping and Customer
  Support by Patricia Coleman" is on `tellme.htm` only **[src]**. **[tried]**
- [x] Tell Me More (`tellme.htm`, `t_more`): links Who Are The People / Add-ons / Doll Shop /
  Update / Discussion Boards / Replacements / FAQs, then "What it's all about". **[tried]**
- [x] Tell Me What's New! (`WhatsNew.htm`, `t_new`): "Dress Shop 4 was first published on
  May 11, 2001..." The included manual describes that release only. Free features by build
  (flare angle 4.41, print scale 4.41, strap width 4.42, length adjustment 4.43-4.45, doll
  sizes 4.46, pant flare 4.47, shoulder extension and pockets 4.48) are in
  `FreeStuff.htm` **[src]**. **[tried]**
- [x] Tell Me About Add-Ons (`Addons.htm`, `t_addons`). What Lite lacks **[src]** text:
  Pack 1 swimsuit, jumpers, princess jacket, pegged skirt, crop top, slinky skirt; Pack 2
  slinky dress, flared fitted dresses, tank top, tunic vest, Chanel jacket, hip hugger and
  low rise pants; Pack 3 top coat, greatcoat, A-line, princess and swing coats,
  windbreaker, revised sleeves/cuffs/collars, belt, loops, pockets; Pack 4 denim, wrap,
  golf and kimono coats, raincoat/trenchcoat. **[tried]** opened
- [x] View The Manual: without Acrobat Reader IE shows "File Download ... DS4.pdf from
  C:\DS4\Instructions" (Open / Save to disk) (`t_manual`). The PDF is
  `C:\DS4\Instructions\DS4.pdf`, readable anywhere. **[tried]**
- [x] Online Extras: web links. With no Internet set up, "Dress Shop Home Page" started
  Windows' "Welcome to MSN Internet Access!" wizard (`t_home`); Cancel, OK. The company's
  site was www.livingsoft.com. **[tried]** that one; the rest **[src]**
- [x] Right click on the title page gives IE's normal menu (`t_rclick`). **[tried]**
- [x] Right click in the program window: "That feature is not supported." on the welcome page
  and the model panel (`w_rc`); "That is not allowed here." on the Measurements form
  **[src]**. **[tried]** first

### Every program page

- [x] Help Central (bobbing purple "?", top right) opens a window "Help Central" (`hc`) with
  **nine** links: I need instruction (User Manual), I need some definitions, I have
  questions, I need advice, I need coaching one-on-one, I need help getting measurements, I
  am interested in user groups, I want to report a problem, I want to learn more about
  Dress Shop and Livingsoft. **[tried]** definitions > glossary of sewing terms (`hc2, hc3`).
  Four glossaries: fabrics, sewing techniques, sewing terms, sewing tools. FAQ, discussion
  board, workshops, educators, user groups are web links **[help]**.
  Contact **[help]**: Livingsoft, Inc., P.O. Box 819, 40 South Lassen Street, Susanville, CA
  96130; voice (530) 257-1100, fax (530) 257-1111; support@livingsoft.com.
- [x] Page Help (red "?" button, bottom) opens a window "Learning To Sew by Livingsoft, Inc."
  (`w_help`); close with its X / Alt+F4. **[tried]** on the welcome page
- [x] Bottom buttons: back hand, next hand, and two shortcut icons that differ by page:
  Measurements page has garments (left) and printer = print patterns (right); garment page
  has measurements (left) and printer (right); print page has measurements (left) and
  garments (right). Hovering shows a tip ("Next"). **[tried]**
- [x] Back hand (stage C, `back1, bk_m`): on the welcome page it **closes the program window**,
  leaving the title page (`back1`). On Enter Measurements it goes back to the welcome page, but
  the bottom bar keeps the Measurements page's icons and PRINT link (seen 40 s later). **[tried]**
  once each.
- [x] "?" on Enter Measurements (`mh1`): window "Help Measure", "How To Enter Measurements",
  which describes the **Pro** edition ("Dress Shop Pro includes 4 options for taking
  measurements": Full Set 58, Quick Fit 26, Man / Child 22, Casual Fit 16). Lite has Quick Fit
  only. **[tried]**
- [ ] `report.htm` problem report form: name, e-mail, Windows and IE version, product,
  build, page... It posts to the web. **[src]** not opened

### Welcome page "It's Sew Exciting!"

- [x] Text: "...check the "Page Help" button at the bottom of each page. Or, visit "Help
  Central", the bobbing purple question mark at the upper right of each page." **[tried]**
- [x] "If you wish to enter an activation code, click here." opens "JavaScript Prompt: ENTER
  YOUR NAME: Or, just cancel to get the default garments." with `undefined` already in the
  box (`w_act`). Cancelled. **[tried]** Source: after a name it asks "What is your
  authorization code?"; the name is stored in a cookie `username`. **[src]**

### Enter Measurements (Quick Fit)

Layout: top frame "Enter Measurements / or choose standards: [list]", `|<<` `<` [name (n of
m)] `>` `>>|`, then Metric, Clear, New, Copy, Save. Below, "Dress Shop 4 Quick Fit - Values
in [inches]", Name, and 26 boxes in two columns (scroll for the lower ones), "Last modified
on:". Left: the model and the instruction for the box you are in. **[tried]**

The 26 boxes in Tab order: Name, Shoulder Length, Shoulder Slope Front, Shoulder Slope Back,
Across Shoulder Front, Across Shoulder Back, Full Length Front, Full Length Back, Bust Front,
Bust Back, Bust Depth, High Bust, Bust Span, Side Length, Waist Total, Overarm Length, Bicep,
Wrist, Abdomen Total, Hip Total, Crotch Length, Inseam, Floor to Waist Side, Floor to Waist
Front, Floor to Waist Back, Floor to Hip, Ankle/Heel. (Name + 26 measurements.) **[tried]**

- [x] **How to measure** (text shown for each box; from `SelectModel.htm` **[src]**, several
  seen): 
  - Shoulder Length - measure from the shoulder point at the neck to the outside point of the shoulder.
  - Shoulder slope front - measure from the outside shoulder point to the center front at the waist.
  - Shoulder Slope Back - measure from the outside shoulder point to the center back at the waist.
  - Across Shoulder Front - measure from left shoulder seam to right shoulder seam, across the front of the body. (Back: the same across the back.)
  - Full Length Front / back - measure from the point where the shoulder seam meets the neck edge, straight down to the front / back waist.
  - Bust front - measure around the fullest part of the bust in front from side seam to side seam.
  - Bust back - measure from the top of the side seam across the back to the opposite side seam.
  - Bust Depth - measure from the outside shoulder point to the bust point.
  - High Bust - measure from top of side seam left to top of side seam right, keeping the tape straight and level.
  - Bust span - measure the bust from bust point to bust point.
  - Side Length - measure from where you want your side seam to begin, down to the waist at the side.
  - Waist Total - around the circumference of your waist. When you bend over, this is where you bend at side and front.
  - Overarm Length - measure the length of the arm from the shoulder seam, past the wristbone to where the hand begins.
  - Bicep - measure the total circumference of the upper arm at its widest point, almost always high up on the arm.
  - Wrist - measure around the wrist at the point marked.
  - Abdomen Total - measure around the abdomen with a taut measure.
  - Hip Total - measure around the widest part of the hip.
  - Crotch - measure between your legs from waistline front to waistline back.
  - Inseam - measure from the crotch to the floor.
  - Floor To Waist Side - from the waist at the side, over the hip, straight down to the floor. Front / Back: from the floor to the waist at the center front / back.
  - Floor To Hip - measure from the floor to the hip line.
  - Ankle/Heel - measure the ankle across the heel with the foot extended and toes pointed.
  - Name and the first view: "Around Head - measure around the widest part of the head."
  - Manual p.13-32 on marking the body first; measure to the nearest 1/8", round up; add no
    ease. **[help]**
- [x] **Entry.** Decimals and mixed fractions (`16 7/8`), stored as typed. Checked when you
  leave the box; the bad text stays in the box. Messages, each "Bad entry for Shoulder
  Length. ..." (`v1`-`v7`) **[tried]**:
  `5'4` "Please enter values in inches. No single quote for feet, please."; `12,5` "No
  commas, please."; `16 7/` "You have a measurement that ends in a slash (a fraction with no
  denominator). Please correct this before continuing."; `16 7` "You have a space not
  followed by a fractional value."; `3 3/2` "Your fractional value is greater than 1.";
  `101` "The number you entered is over a hundred. Did you mean to do that?".
  `abc`, `1..5` and `12"` gave **no** message. Other messages **[src]**: more than one
  decimal point; space and decimal point; decimal point and slash.
- [x] **Choose standards** list: Select defaults..., Clear, Size 6, 8, 10, 12, 14, Test Size
  24, 12" Fashion Doll, 18" American Girl Doll, 18" Magic Attic Doll, 22" My Twinn Doll
  (`m_list`). Choosing one **replaces every box and the Name** ("Size 8") of the set shown,
  without saving; no "unsaved" warning follows, so moving to another set and back throws it
  away (the last part **[src]**). Values: table below. **[tried]**
- [x] **Fault:** for dolls and Test Size 24 some "Total" boxes show `NaN` (seen for 12" doll:
  Abdomen, Hip, Crotch, `doll3`; Test Size 24: Abdomen, `std24`): the program cannot add
  fraction halves. Type those boxes yourself. **[tried]**
- [x] **Fault:** choosing a standard **while in Metric** fills every box with `NaN`
  (`m_cmsize`, Size 10). Switch to English first. **[tried]**
- [x] **Clear** button: re-applies whatever the standards list shows. With "Select
  defaults..." it blanks the form (Waist, Abdomen, Hip Total show `0`) (`m_clear`, `A0`);
  with "Size 8" selected it puts Size 8 back (`m_s8clear`). Nothing is saved. **[tried]**
- [x] **Doll sizes:** leaving the page with Full Length Front under 9 asks "This seems to be a
  rather short person. Would you like to use doll sized sewing option values?" OK / Cancel
  (`doll2`). OK sets 1/4" casing, small hems etc.; over 40 later asks "You have doll sized
  seam allowances. Do you want to switch to larger settings?" **[src]**. Question **[tried]**,
  Cancel continued.
- [x] **New**: blank set, label "(n of m)" with n = m+1, button turns into **Cancel**
  (`L_11new`). **Copy**: same with the values kept (`E_copy` "(2 of 1)"). Cancel goes back to
  the stored set (`E_cancel`). The new set exists only after **Save**. **Copy (or New) before
  saving does not save the set you were on.** **[tried]**
- [x] **Save**: always shows the cookie NOTE; writes the set in view. Name box label and count
  update then. **[tried]**
- [x] Arrows `|<<` `<` `>` `>>|` move between sets. With unsaved typed changes the first press
  shows "Measuring Buddy Warning: If you wish to use the measurements that you have changed
  here, you must SAVE them before continuing." and stays (`m_first`); the next press moves
  and the changes are lost. **[tried]**
- [x] Name box at the top is display only; click message "NOTE: This field is displayed for
  reference purposes only..." **[src]**
- [x] **No Delete button** in Lite, although the manual (p.34) speaks of one: the delete code
  and its warning exist but no button calls it. Reuse a set by overwriting it. **[tried]**
  seen on screen + **[src]**
- [x] **Limit 10 sets**: New/Copy on set 10 says "I'm sorry, but you cannot have more than 10
  measurement sets. Please reuse one of your current sets." (`L_lim`). The check only looks
  at the number of the set shown: from set 1, New still gave "(11 of 10)" and set 11 saved
  (`L_11new, N_saved11`). **[tried]**
- [x] **Metric / English** button: converts every box, one decimal (`16 7/8` -> `42.9`),
  "Values in cm." and the button reads "English". **[tried]**
- [x] **Serious fault: Metric sets come back as inches.** Saved in cm, then shown again (other
  set and back, or after a restart): the centimetre numbers appear under "Values in inches",
  button "Metric" (`m_cmtop`, picture `d-saved-in-metric.reopened.png`). Pressing on to
  Print Patterns complained "Bad entry for Floor to Waist Side. The number you entered is
  over a hundred..." (`m_pp`), and a Straight Skirt drafted "Total fabric height = 65",
  width = 28"" (`m_pp2`, from Size 10 saved in cm). **Always press English before Save.**
  Pressing Metric on a wrongly loaded set multiplies by 2.54 again. **[tried]**; the draft
  size for the same set in inches was not noted for comparison (**for stage C/write**).
- [x] **Fault:** the Metric button misreads an entry of eight characters (`Convert3` cuts the
  fraction at character 7): `10 11/16` became `53.3` cm (should be 27.1), and English then gave
  `21` (`frac`). `17 1/16` (seven) is read correctly. **[tried]** + **[src]**
- [x] Metric then English rounds every box to 0.1 inch (4.75 -> 4.8, 16 7/8 -> 16.9). **[tried]**
- [x] Drafting while still in Metric is correct (Size 10 straight skirt 73 x 27 cm); only a
  reloaded cm set is wrong (65 x 28 inches against 29 x 11). **[tried]**
- [x] **Names.** `Ann, Lee`: "Commas are not allowed, so yours will be replaced with dashes."
  -> `Ann- Lee` (`N_comma`). `Ann: 8` saved: shows as `Ann`, every field shifted by one
  (`N_colon`). `Ann; B` saved on set 1 of 11: **all other sets gone** and the boxes read
  `undefined` after restart (`N_semi_after`). `=` cuts the same way **[src]**. A comma as the
  first character is not replaced **[src]**. Use letters, digits, spaces, dashes. **[tried]**
- [x] **Leaving the page** (next hand or shortcut icons) after touching a box: with blank/zero
  boxes, three warnings one after another: "Measuring Buddy Warning: Missing measurements.
  Shirt or dress patterns may not draft properly.", "...Pants and skirt patterns...",
  "...Sleeve patterns..." and stays; next press "...If you wish to use the measurements that
  you changed at a later time, you must SAVE them..." and stays; next press goes on
  (`w1`-`w5`). **[tried]**
- [x] **PRINT** (bottom right): printed the chart to PostScript (stage 1). **[tried]**
- [x] The 58-measurement Full Set, Man/Child and Casual Fit forms have their buttons only in
  Pro; Lite has Quick Fit only. Their description: `text/help/HelpMeasurePro.txt`
  (Lite's page help on this page shows that Pro text **[src]**, check by pressing "?"). **[src]**

### Saved files (see `format.md`, reader `tools/ds4cookie.py`, `../testdata/`)

- [x] `Records` cookie decoded: 59 `:` fields per set, sets joined by `,`; units, name, type,
  55 measurements, date. Pairs made and opened again after restarting the program. **[tried]**
- [x] The Records cookie **expires one year after the last Save** (file says written
  2002-03-01, expires 2003-03-01). **Confirmed:** a set saved on 1 March 2002 was not shown with the clock at 1 April 2003 (the garment page's date header read "Tuesday - April 1, 2003", `x1, x3`): the form came up blank, with an empty name box and no message. The file was still on disk. (It is blank, not the "NOTE" first-run message, because the longer-lived settings cookies are still there.) **[tried]**
- [x] Printed-page size and view settings are cookies too (`PageWidth`...). **[tried]** seen
  in the file
- [x] Garment choice not saved: a Straight Skirt picked before closing the program was gone after starting it again ("none", "First select some garments using the menus provided.", `g4, x2`). **[tried]** Options and fabrics: not tried, but no code writes them **[src]**.
- [x] **Copying a saved cookie file back did not work.** A `Records` file saved by the program,
  copied over IE's cookie file with the program closed (tried twice, once with the file's
  time touched), was ignored: the program started with no sets (the "NOTE" message and blank
  boxes), and IE removed the file (`rs1, rs7`). So a copy of the file is not a ready-made
  backup. IE's File > Import and Export (cookies) was not tried. **[tried]** / **[open]**. To
  be safe: PRINT the chart.

### Standard sizes (values the list fills in; computed from `MeasureQuick.htm` **[src]**; Size 8, Size 10, 12" doll and Test Size 24 seen on screen and agreeing)

| Box | Size 6 | Size 8 | Size 10 | Size 12 | Size 14 | Test Size 24 | 12" Fashion Doll | 18" American Girl Doll | 18" Magic Attic Doll | 22" My Twinn Doll |
|---|---|---|---|---|---|---|---|---|---|---|
| Shoulder Length | 4.5 | 4 5/8 | 4.75 | 4 7/8 | 5 | 4.5 | 5/8 | 1 1/4 | 7/8 | 1 3/4 |
| Shoulder Slope Front | 17 | 17 3/8 | 17.5 | 18.25 | 18.5 | 23 | 2 7/8 | 4 3/4 | 4 1/4 | 6 |
| Shoulder Slope Back | 16.75 | 16.5 | 16 7/8 | 17 1/8 | 17 3/8 | 19.25 | 2 1/2 | 4 7/8 | 4 1/8 | 5 7/8 |
| Across Shoulder Front | 13.5 | 14 | 14.25 | 14 5/8 | 15 | 14.25 | 1 7/8 | 4 1/4 | 3 7/8 | 6 1/4 |
| Across Shoulder Back | 14 | 14.25 | 14.75 | 15 1/8 | 15.5 | 16.25 | 2 | 4 3/8 | 3 5/8 | 5 3/4 |
| Full Length Front | 16.75 | 17 | 17.25 | 18 | 18 3/8 | 22.5 | 2 7/8 | 4 1/2 | 4 1/8 | 5 3/4 |
| Full Length Back | 16 | 16.25 | 16.5 | 16.75 | 16.75 | 18.25 | 2 1/2 | 4 3/4 | 4 1/8 | 5 1/2 |
| Bust Front | 18 | 19 | 20 | 20.5 | 21.75 | 26.75 | 3 1/2 | 5 1/8 | 4 3/4 | 8 |
| Bust Back | 16 | 16.5 | 17 | 17.5 | 18.25 | 23.75 | 2 5/8 | 5 7/8 | 4 3/8 | 7 |
| Bust Depth | 8.5 | 8.75 | 9 | 9.25 | 10 | 11.5 | 1 5/8 | 2 1/2 | 2 1/4 | 3 |
| High Bust | 17.5 | 18.5 | 19 | 19.5 | 20.25 | 22.5 | 3 1/2 | 5 1/8 | 4 7/8 | 8 |
| Bust Span | 7 | 7.25 | 7.5 | 8 | 8.25 | 10.5 | 1 1/8 | 2 3/8 | 1 7/8 | 2 1/2 |
| Side Length | 8.25 | 8.25 | 8.5 | 8.75 | 8.75 | 10.75 | 1 1/2 | 2 1/8 | 2 | 2 1/2 |
| Waist Total | 26 | 27 | 29 | 31 | 32 | 43.25 | 4 | NaN | NaN | NaN |
| Overarm Length | 22 1/8 | 22.25 | 23 | 23.25 | 23 3/8 | 24.5 | 3 3/4 | 5 3/8 | 5 3/4 | 8 1/2 |
| Bicep | 11 3/8 | 11.5 | 11.75 | 12 | 13 | 17 5/8 | 1 5/8 | 4 1/4 | 3 1/2 | 5 3/4 |
| Wrist | 5.75 | 5.75 | 6 | 6.25 | 6.5 | 7.5 | 1 | 3 1/2 | 2 5/8 | 3 |
| Abdomen Total | 31.5 | 33 | 36 | 38.5 | 39.5 | NaN | NaN | NaN | NaN | NaN |
| Hip Total | 35 | 36 | 38.5 | 40 | 41.5 | 46.5 | NaN | NaN | NaN | NaN |
| Crotch Length | 24.75 | 24.75 | 25.25 | 25.5 | 25.75 | 30 | NaN | NaN | NaN | NaN |
| Inseam | 31 | 31 | 31 | 31 | 31.25 | 31 | 5 3/8 | 7 | 6 7/8 | 9 1/2 |
| Floor to Waist Side | 41 | 41 | 41 | 41 | 41 | 42.75 | 6 3/4 | 10 | 9 3/4 | 12 1/4 |
| Floor to Waist Front | 41 | 41 | 41 | 41 | 41 | 41 | 6 1/2 | 10 | 9 3/4 | 12 1/4 |
| Floor to Waist Back | 41 | 41 | 41 | 41 | 41 | 44.25 | 6 3/4 | 10 1/4 | 9 3/4 | 12 1/8 |
| Floor to Hip | 32 | 32 | 32 | 32 | 32.5 | 37 | 6 | 7 7/8 | 8 1/2 | 10 |
| Ankle/Heel | 10.5 | 10 5/8 | 10.75 | 11 | 11.25 | 15 | 1 1/2 | 5 1/2 | 4 1/8 | 5 |

## Group B: garments, accessories and sewing options

Select garments (`n1`; menus `m_skirt, m_pants, m_dress, m_blouse, m_outer`). **Done, stage
B1; full tables in `garments.md`.**

- [x] All 43 garments picked once, with option page, model and pattern pieces (shots
  `skirt_*, pants_*, dress_*, blouse_*, outer_*`; `_o` = page, `_pN` = pieces). Lists: 9
  skirts, 9 pants, 9 dresses, 7 blouses, 9 outerwear, each with a "No ..." entry. **[tried]**
- [x] Option groups and choices per garment, and piece names and sizes. **[tried]** seen on
  screen; groups below the fold from the page source **[src]**.
- [x] Defaults: blank radios; Sleeveless, Jewel Neck, no collar, no closure, "Default" /
  "Full length", elastic waist, no waistband. **[src]** + pieces.
- [x] **Trap:** after Princess Line Pants the next pants keep a princess-line front. **[tried]**
  twice (stage B1, and B2 with Warm-ups).
- [x] Top + bottom together, dress replacing both, "No Skirt". **[tried]** (`c_both, k0-k7`)
- [x] Forced messages: seven seen, exact wording in `garments.md`. **[tried]** once each.
- [x] Garment and option choice do **not** survive closing the program. **[tried]** (`r_sw`)
- [x] PRINT on a garment page prints the option list only. **[tried]**
  `../testdata/garment-options-shirtwaist.ps`.
- [x] Pattern picture pairs (neckline, sleeve length, skirt style) in `../testdata/`. **[tried]**
- [ ] Most individual option values (darts, other lengths, necklines, collars, closures,
  raglan). **[open]**, list at the end of `garments.md`; spot checks by B2 are below.
- [ ] Not listed in Lite, in the code for fuller editions **[src]**: Pegged and Slinky
  skirts; Hip Huggers, Low-rise pants; Jumper, Slinky Dress; 2-Piece Dress list; Crop and
  Tank Top; A-Line, Denim, Golf, Great, Kimono, Princess, Swing, Wrap coats, Topcoat,
  Raincoat, Chanel and Princess jackets, Tunic, Tunic Vest, Wind Breaker, Swimsuit; a
  Lingerie list (13 items). Raglan sleeve (except on the Overcoat) and Shawl Collar are also add-on only.

### Accessories page (stage B2) **[tried]**

Opened with the Accessories button. Screenshots `ac0, ac1, ac_sel, ac_sel2, a0`-`a5, b_*, c_*`.

- [x] Lists (first entry "Select a ... here ->" = none): shirt pocket (Square, Chevron,
  Rounded); shirt pocket flap (Square / Chevron / Rounded pocket flap); coat pocket (Square,
  Chevron, Rounded, Cargo with curved entry, Cargo with slanted entry); coat pocket flap
  (3, as shirt); pants pocket (Square pocket w/curved entry, Square w/slanted entry, Curved
  w/curved entry, Curved w/slanted entry, Inseam pocket); belt (Decorative - back only, Full
  belt square tip / slanted tip / chevron tip). Each list ends with a blank-looking line
  "This is the end of this options list." **[src]**
- [x] Size boxes and their values on screen: shirt pocket Height 4.5, Width 4; coat pocket
  7 x 6, Opening 3 x 4; pants pocket 10 x 6, Opening 5 x 4; Belt Width 2, Extra Length 6;
  Loop Width 0.5; Kick Pleat and Dbl. Inverted Box Pleat: Pleat Height 8, Width 3 (two rows,
  one shared value **[src]**); Fly Height 7, Width 1.5; Over Head 0 (both hoods, shared);
  Pad Height 0.25.
- [x] Check boxes: Belt Loops, Kick Pleat, Dbl. Inverted Box Pleat, Pants Fly, Ribbing,
  Pointed Hood, Hood - no point, Mock Cape, Shoulder Pad. Buttons Help, Done.
- [x] **Help button does nothing** (pressed once, 20 s; the page calls a function that does
  not exist). Use the "?" at the bottom of the page instead **[help: HelpAccessories]**.
  Over Head tip on mouse-over **[src]**: "Measure vertically over the head, from the center
  of jewel neckline depth, over head, then back to the start point.."
- [x] **All accessories come out together on one view**, the "Accessories" step of Next
  Piece, after the garment's pieces (needs a garment selected). Tried with Fitted pants and
  every list set plus loops, fly, ribbing, pointed hood, mock cape, shoulder pad (`a2`):
  "Total fabric height = 37", width = 74"", pieces labelled Mock Cape, Front; Mock Cape,
  Back; Hood (with "Overhead measurement not supplied.", "Join to front neckline", "Join to
  back neckline"); Belt; Belt Loops; Pants Fly; Ribbing ("cut on fold"); Coat Pocket; Coat
  Pocket Flap ("Fold Line"); Shirt Pocket; Shirt Pocket Flap; Pants Pocket. The view's title
  read "Boxy Jacket" once although the garment was Fitted pants; not seen again in stage 6
  ("Fitted Pants / Accessories", "Shell / Accessories"). Labels overlap on screen. The
  hood also shows on the model.
- [x] **Trap: opening the Accessories page clears every accessory** (lists back to "Select
  ...", all boxes unticked, shoulder pad too), even if you change nothing and press Done
  (`b_ac, b3`: "No accessories selected."). The model can still show the hood until it is
  redrawn. Set all accessories in one visit, then go on with the bottom buttons or Done and
  don't open the page again. Size boxes keep their values (they are not cleared). **[src]**

- [x] Second set of choices (`c_ac1, c_ac2, c3`): shirt pocket Chevron (size typed 6 x 5),
  Square pocket flap, coat pocket Cargo slanted, Inseam pocket, belt Decorative - back only,
  Kick Pleat, Hood - no point with Over Head 28, on Fitted pants. View "Fitted Pants /
  Accessories", "Total fabric height = 19"", width = 50"": Hood (no "not supplied" line),
  Belt ("cut on fold"), Kick Pleat, Coat Pocket (slanted top), Shirt Pocket (pointed),
  shirt pocket flap ("Fold Line"), "Inseam Pocket - cut ...". So **Over Head must be filled
  in (it is 0 to start with) before a hood is right**. **[tried]**
- [ ] Kick Pleat and Dbl. Inverted Box Pleat share one setting; tick only one (ticking both
  leaves whichever the arithmetic gives) **[src]**. Ticking Dbl. Inverted was not tried;
  the other pocket styles / belts were not looked at one by one. Choosing only a coat
  pocket etc. with no garment at all was not tried.

### Pattern Sewing Options (Options button) (stage B2) **[tried]**

Screenshots `o0`-`o2` (three scroll positions). Title "Pattern Sewing Options", "Enter values
in inches, please.", buttons **Defaults** and **Done**. Values as the program opens:

| Left column | | Middle column | | Right column | |
|---|---|---|---|---|---|
| Bust Ease | 0 | Seam Allowance | 0.625 | Button lap | 2 |
| Waist Ease | 0 | Center Seam | 0 | Front Neckline Depth | 0 |
| Ab Ease | 0 | Skirt Hem | 2 | Back Neckline Depth | 0 |
| Hip Ease | 0 | Pant Leg Hem | 1 | Flare Angle (degrees) | 0 |
| Bicep Ease | 0 | Sleeve Hem | 1 | Flare Pivot | 0 |
| Crotch Ease | 0 | Dress Hem | 2 | Length Adjustment | 0 |
| Upper-Thigh Ease | 0 | Blouse Hem | 1 | Strap Width | 0 |
| Mid-Thigh Ease | 0 | Pleat Size | 1 | Strap Offset | 0 |
| Knee Ease | 0 | Pant Bottom Width | 0 | Collar Width | 1 |
| Ankle Ease | 0 | Sleeve Bottom Width | 0 | Casing Size | 1.25 |
| Across Back Ease | 1 | Pant Cuff Width | 1 | Shoulder Extension | 0 |
| Sleeve Cap Ease (%) | 0 | Sleeve Cuff Width | 2 | Neck Width Offset | 0 |

- [x] **There is no Advanced button in Lite** (scrolled to the end, `o2`). The page only
  writes it when the edition is not Lite **[src]** (`SewOptions.htm`, `DSLiteFlag`). So
  `Advanced.htm` and `HelpAdvanced` (Design Ease OFF, Sloper, Ab Avg., dart overrides, armhole
  ease, inseam and crotch adjustments) belong to the full program only; nothing in Lite opens
  them. We did not force the page open. The manual describes them **[help]**. So also: the
  "Use this garment as sloper" choice in the Options help is not available.
- What each box does, in the program's own mouse-over tips **[src]**: Bust/Waist/Ab/Hip/Across
  Back Ease = added to that circumference on top of design ease; Bicep = looser upper sleeve
  and shorter cap; Crotch = longer crotch curve; Upper-/Mid-Thigh = taper of pant outseams;
  Knee = leggings fit and taper of fitted pants inseams; Ankle = leggings shape and hem width
  of fitted pants; Sleeve Cap Ease = percentage ("Default value is 8% for most sleeves, 20%
  for gathered sleeves."); Seam Allowance ("If you set this to zero, no seam allowances will
  be drawn."); Center Seam = a seam line at centre instead of a fold; hems; Pleat Size (box
  pleat uses double); Pant / Sleeve Bottom Width; Pant / Sleeve Cuff Width = height of cuff;
  Button lap = twice the button width; neckline depths = added to the neckline's own, plus or
  minus; Flare Angle = degrees, flares skirts, dresses, pants (over 5 for pants), long coats;
  Flare Pivot = distance from hip where dress flare begins, positive below; Length Adjustment =
  any garment except bodices; Strap Width / Offset; Collar Width = all collars; Casing Size =
  elastic waist casing; Shoulder Extension = longer shoulder line; Neck Width Offset =
  neckline side in (negative) or out.
Effects, one change at a time on Fitted pants at defaults, set Sample Ten (piece label
"Total fabric height x width", Front Left / Back Left; at defaults 45x17 / 45x20, scale 26%).
Shots `base*, sa0*, hem3*, hip4*, len*, frac*, def*`:

| Change | Front | Back | Seen |
|---|---|---|---|
| Seam Allowance 0 | 45x16 | 45x19 | black cutting line gone, only the blue line |
| Pant Leg Hem 3 (was 1) | 47x17 | 47x20 | deeper hem flap; scale 25% |
| Hip Ease 4 | 45x18 | 45x21 | wider at the hip |
| Length Adjustment -10 | 35x17 | 35x20 | shorter leg; scale 33% |
| Seam Allowance typed `5/8` | 45x16 | 45x19 | as 0 |
| Flare Angle 20 | 45x27 | 45x30 | bell bottoms from about the knee/thigh, curved hem (`fl20`) |
| Flare Angle -20 | 45x17 | 45x20 | **broken piece**: the inseam runs straight from the crotch to near the outseam at the hem, leg comes to almost a point (`flm`, seen twice) |

On the Shell top (Front Left / Back Left at defaults 29x12 / 30x12; shots `sh*, bust4*,
neck3*`):

| Change | Front | Back | Seen |
|---|---|---|---|
| Bust Ease 4 | 29x13 | 31x12 | wider at the bust |
| Front Neckline Depth 3 | 29x12 | 30x12 | front neckline 3" lower; label still says "Neckline: jewel" |
| Center Seam 1 + Blouse Hem 3 (together) | 31x13 | 32x13 | centre fold replaced by a seam with its allowance (+1 width); deeper hem (+2) (`cmb*`) |
| Strap Width 1.5 (Sleeveless) | 28x12 | 29x12 | shoulder line cut down to a narrow strap; back shoulder dart gone (`str*`) |
| Sleeve Bottom Width 14 (was 0 = default), Shell with "Straight no dart" sleeve | sleeve 15.875 wide x 25.375 (was 15.0 x 25.375) | | wider at the wrist (`s2`, `j2`) |

- [x] **Trap: no fractions on this page.** `5/8` typed in Seam Allowance gave no message, the
  pattern was drawn with **no seam allowance**, and the box read `NaN` when the page was
  opened again. Type decimals (0.625). By the source the same is true of every box here
  except Strap Width and Strap Offset **[src]**. **[tried]** on Seam Allowance.
- [x] Values hold while the program is open (the page shows them when reopened); they are not
  saved **[src]**. A changed value is used as soon as you leave the box and press a bottom
  button.
- [x] **Defaults** button puts the table above back (seen: 0.625, hems, flare, length).
  It also clears the accessories, **except Kick Pleat** (and Shoulder Pad **[src]**): after
  Defaults the accessory view still showed a "Kick Pleat" piece, "Total fabric height = 10",
  width = 5"" (`defA`). **[tried]**
- [x] Flare Angle -20: **no message** (the "Only positive flare angles supported here."
  check is in the page but nothing calls it) `flneg`. **[tried]** Other message boxes: none
  seen on this page, and none in its source.

- [ ] Help of the manual p.36-39; `HelpOptions.txt` **[help]**.

### Spot checks of garment options (stage B2) **[tried]**

- [x] Shell with Straight no dart sleeve, Square Neck, Standard collar, Front Button
  (`sh2_o, s0`-`s5`): labels "Neckline: square", "Shell, Sleeve / Sleeve type: Straight No
  Dart / Sleeve length: full length"; Front Left grows from 29x12 to 28x16 (button lap, also
  Strap Width 1.5 was still set); square facings. **No collar piece with Square Neck** (seen
  once). Model: square neck with buttons.
- [x] Same with Jewel Neck (`j0`-`j5`): the collar is drawn **on the Accessories view**, as a
  piece "Straight Collar", not with the garment pieces. So to print a collar, step to the
  "Accessories" view.

- [x] Straight skirt with Skirt Length Knee, Side Zipper, Finish Dbl. Inverted Box Pleat,
  Waistband Yes (`sk_o, k0`-`k4`): "Straight Skirt, Front Left / Knee length, Elastic waist",
  33x11 and 33x12 (at Default length it is 29x11 / 29x12, so Knee is longer than Default);
  the label still says "Elastic waist". The **Accessories view** holds the "Waistband" ("cut
  on fold") and pleat piece ("Kick Pleat"), "Total fabric height = 24", width = 12"".
- [x] **Princess-line carry-over confirmed a second time:** Princess Line Pants, then
  Warm-ups with Shorts length (`w_sh, wu*`): "Princess Line Warmups, Front Left / Shorts
  length, Princess Line" (19x20, two panels) and "Warmups, Back Left / Shorts length, Elastic
  waist" (21x19).

- [x] Overcoat, Coat Length Knee (`oc_knee, c0k`): Front Left 51x14 (default length 46x15).
  Its page shows Sleeve: Straight / **Raglan**, and Raglan **works in Lite** (stage 6: raglan
  seams on the model, sleeve labelled "Sleeve type: Raglan").
- [x] Sewing option values stay when you pick another garment (Strap Width 1.5 was still
  applied after picking Shell again). Defaults, closing the program, or having **no garment at
  all** selected resets them (stage 6: Pant Leg Hem 3 went back to 1). **[tried]**

Still open after B2: Dbl. Inverted Box Pleat on the Accessories page; each pocket and belt
style looked at singly; hood/pocket fit on a top; sewing boxes not tried for effect (Waist,
Ab, Bicep, Crotch, thigh, knee, ankle, across back and cap ease, skirt / sleeve / dress hem,
pleat size, pant bottom and cuff widths, button lap, back neck depth, flare pivot, strap
offset, collar width, casing, shoulder extension, neck width offset); the options page in
Metric; that choosing 1 dart or a skirt clears the princess line; Raglan; other option values.

## Group C: fabrics, pattern view and printing, summary, demo

Select Your Fabrics or Colors (`fa1`); help `HelpFabric`, `HelpColor`, `HelpSwatch`,
`HelpInternet`; manual p.40. **Done, stage C** (shots `f2`-`f8, c1`-`c3, w1`-`w6, i1, i2, pr1`-`pr3`).
Garments used: Shell and Straight Skirt, set Sample Ten.

- [x] The page opens on **Samples**. Buttons top left: Colors, Samples, Swatches, Internet. `<<` `>>`
  "Show next group". No "none"/clear button was seen. **[tried]**
- [x] Two check boxes over the model, named after the garments ("Shell", "Straight skirt"), both
  ticked on entry. A click on a sample or colour goes to every ticked garment; unticking "Shell"
  then clicking changed only the skirt (`f3`). **[tried]**
- [x] **Samples**: "These samples from FabricClub.com", 3 groups of 24, `>>` and `<<` wrap round.
  Tiles have no names on screen. **[tried]**
- [x] **Colors**: a colour wheel and "Left click a color for your garments. See Page Help for
  details.", boxes R G B, H S I, C M Y, "Hex Value" and a name box. Moving the pointer over the
  wheel fills the boxes and shows a swatch bar under the wheel; click applies. Seen: #ff454a
  "Brown1" (R255 G69 B74, H254 S122 I132, C0 M186 Y180) and #b9ff0c "Green Yellow" (R185 G255
  B12, H53 S234 I150, C70 M0 Y243). **[tried]** Typing into the boxes: not tried; the page has no
  code that reads them **[src]**.
- [x] **Swatches**: heading "null's swatch book." (the name is that of an activation-code user;
  with none it reads `null`; the source's other text is "My personal swatch book." **[src]**).
  Buttons ".JPG swatches" and ".GIF swatches". 8 groups of 24 slots per type, `s000`-`s191`
  (.jpg or .gif); empty slots show a broken-picture mark and the file name (`w1, w6`). The help
  says 192 of each; agrees. **[tried]**
- [x] **Adding your own swatch**: copied our own `s000.jpg` (60x60), `s001.jpg` (150x150) and
  `s000.gif` (60x60) into `C:\DS4\Fabrics\` while the program was open (Start > Run,
  `command /c copy ...`). They showed the next time the swatch group was drawn; click applies
  them. Tiles are drawn at their own pixel size, on the slot page and repeated on the model, so
  the 150-pixel one makes bigger checks (`w2`-`w5`). Files: `../testdata/swatch-s00*.jpg`,
  pictures `f2-swatch-*`. **[tried]** The other way, IE "Save Picture As" into that folder, and
  the scanner advice are **[help: HelpSwatch]** (scale to about 60x60, up to 150x150).
- [x] **Fault:** the group number is shared by Samples and Swatches. Coming from swatch group 4-8
  to Samples shows 24 slots marked "undefined" (`pr1, pr2`, from group 8); press `>>` or `<<` to
  get back. Swatches also opens on the group you left in Samples (`w1`: s048 after sample group
  3). **[tried]** once each.
- [x] **Internet**: "Use this list of fabric selling web sites to search for the fabrics you would
  like to add to your swatch book. Those highlighted in green are perfect for gathering into your
  swatch book with no further effort. Those in yellow will require you to use a paint program to
  crop them before they can be used.", list "Select a fabric site..." (FabricClub.com, Fashion
  Fabrics Club, Quilt Fabric Online, Jo-Ann Fabrics and others; 14 green, 9 yellow **[src]**),
  and "Send to: DressShopBob". The sites are of 2001. No site was opened. **[tried]** list opened
- [x] Right click on this page: "Sorry. That is not allowed here." (`f4`). The source also has a
  right-click "Go to ... to buy fabric item 00...?" on `Fabrics.htm`, not the page in use.
  **[tried]** / **[src]**
- [x] PRINT (bottom right) on Samples: the usual IE Print box, printed to file (`C:\fabric.ps`).
  **[tried]**; see testdata for what was kept.

Print Pattern Pieces (`p1, f1`); help `HelpPrint`, `HelpPrint2`; manual p.41-44. **Done, stage C.**
Shell (sleeveless, jewel neck) + Straight Skirt, set Sample Ten. Each button press redraws the
whole piece: allow 10 to 45 s.

- [x] Layout: "View->" Sloper, Grid, Ease, Right, Left, Summary; "Size->" Screen, Quarter, Full,
  Other, Next Piece. The page opens on Screen view of the first piece. **[tried]**
- [x] Grid: toggle, pale yellow grid with heavier lines (`v_grid`). Ease: toggle, lines across the
  piece labelled "Across Chest", "High Bust", "Bust", "Waist", "Abdomen", "Hip" (`v_ease`). Sloper:
  toggle, the basic fitted shape in red over the piece (`v_slop`). Pictures
  `../testdata/v1-shell-front-*.png`. The help: sloper = "no-ease" garment, grid = one inch,
  ease = body measurement plus ease **[help]**. **[tried]**
- [x] Right / Left: "Shell, Front Right" is the mirror image of "Front Left" (`v_right, v_left`).
  The choice is stored with the print settings (cookie `LeftRight`). **[tried]**
- [x] **Next Piece order** (`n1`-`n8`): Shell Front Left; Shell Back Left; "No sleeve selected.";
  Shell "Neckline and Armhole Facings"; "No accessories selected."; Straight Skirt Front Left;
  Straight Skirt Back Left; "No accessories selected."; then **back to Shell Front Left**.
  Nothing else comes after the last piece: it just goes round. **[tried]**
- [x] Screen view label: "Shell, Front Left / Total fabric height = 29" / Total fabric width =
  12" / Neckline: jewel / Scale = 40% / Custom designed for Sample Ten / Using Dress Shop 4.60
  by Livingsoft, Inc." **[tried]**
- [x] **Quarter**: left panel "Page Setup / Enter Printable Page Size in inches (see Help for
  directions)", Height 9.5, Width 7.5, Show, Black & White, Edit Curve, Print It. Piece label
  "Scale = 25%" with a line of date and time ("Friday - March 1, 2002 12:41:25"), and a key:
  "LEGEND: Seam Lines, Cut Lines, Sloper, Body Measurement Lines, Center Line, Grainline",
  "Back Ease: 1.0"". The piece is bigger than the window: use the scroll bars (`q1`-`q3`).
  **[tried]**
- [x] **Black & White** draws all lines black/grey and the button becomes "Color" (`q4`,
  `../testdata/v2-*.png`); press again for colour. Stored in cookie `BW`. **[tried]**
- [x] **Full**: as Quarter, plus "Only if your registration markers are not 3 inches apart..."
  Adjust Scale, and the page grid: letters across, numbers down, current page red, others yellow.
  The Shell front (29 x 12) is A-B by 1-3 on 7.5 x 9.5 pages (`fu1`). Clicking a square shows
  that page (B2: dart tip and a circled registration mark "5", `fu2`). **[tried]**
- [x] **Page Setup**: typed Height 40, Width 20 and Show: the grid became the single page A1
  (`ps1`); 9.5 and 7.5 brought back A-B x 1-3 (`ps2`). Show returns to page A1. Stored in cookies.
  Use decimals in sixteenths **[help]**. **[tried]**
- [x] **Adjust Scale**: toggle; the drawing gets about 1.25 times bigger (`as1`), pressing again
  restores it. It is for IE 5.0 with Large Fonts, which prints at 75% **[help]**. **[tried]**
- [x] **Print It**: blocked in Lite without a code (stage 1). Not pressed again.
- [x] **Edit Curve** (Quarter or Full only). The button changes to `^`, `<` Stop `>`, `v`, and the
  piece says "You are adjusting the armhole shape. Use the arrow buttons to move the red crosshair
  until the curve shape works for you. Horizontal = 0 Vertical = 0". Each press adds or takes 1
  and redraws; 20 presses of `>` on the Shell front made a clear change to the armhole
  (`e1`-`e4`). Stop keeps it. The screen view then adds "Curve adjusted - horz = 20, vert = 0"
  (`e6`). Pictures `../testdata/v3-*`. **[tried]**
- [x] **One edit at a time:** editing the Back armhole (it started again at 0, 0; one press of `>`
  read -1 there, the piece being mirrored) gave the Back "Curve adjusted - horz = -1, vert = 0",
  and the Front then came out as first drafted, with no such line (`e9`-`e12, m7`). **[tried]**
  once; the help says the same. Stage 6: **Next Piece** is what zeroes the pair. Leaving with
  the bottom buttons instead keeps it, and a sleeve-cap edit then showed on the Shell front
  ("horz = 2, vert = -6").
- [x] **Other**: asks "Enter the horizontal percentage scale factor that you want between 1% and
  200%. Enter the percentage amount (25%, 50%, 80%, 200%, etc.)", then "Enter a seperate vertical
  percentage scale factor if you want." (both boxes hold `undefined`; leaving it in the second
  uses the first). Then a full-size style view with page grid (80 x 100: A-B x 1-3, `o3`).
  **0** gives "Please enter values in percentages, not decimal. Values must be greater than
  one." but carries on and draws only piled-up text ("Scale = 0%", `o6`). **300 is accepted**
  (A-E x 1-9, `o7`): the 200% limit is not checked. **[tried]**
- [x] **Design Summary** (Summary button; `su1`-`su4`): title = the top garment's name only
  ("Shell", with a Straight skirt also picked), "Created by null using the Sample Ten
  measurements." ("null" = no activation name), date, a comment box, then every sewing option
  **including the Advanced ones** Lite has no page for (Bust dart point offset, Armhole Depth
  Adjust, Inseam adjustment, Raise Back Waist, ...). It does not list the garment options or
  accessories (from `DesignSummary.htm`). On opening: "Add whatever comment you would like in the
  entry box at the top, then click the Print icon below. Be sure to select "As laid out on
  screen" in the print dialog." Picture `../testdata/design-summary-shell-screen.png`. **[tried]**
- [x] PRINT on the summary with "As laid out on screen", to file (`C:\summary.ps`). **[tried]**
- [x] Next hand on the pattern page goes to the summary **[src]**; next hand on the summary shows
  "Thank you for using Dress Shop 4!" ... "Do drop by often and Happy Sewing!" with links to
  www.Livingsoft.com and www.livingsoft.com/ds4 (`ld1`). That is the last page. **[tried]**
- [x] **Sewing directions are not reachable in Lite:** nothing calls the page's function for them
  (`Intro.htm`, `doInstruct`, which would only say "The sewing instructions and videos are only
  included in the full release of Dress Shop 4.0..."), and nothing links `ButtonsPrint.htm`
  ("Print These Directions"). **[src]**
- [ ] IE File > Page Setup margins (manual p.10, p.41) - setup advice for the guide **[help]**;
  the program window has no menus, so it is set from an ordinary IE window. Not tried.
- [x] Pattern pictures for testdata: groups B2 (`p1`-`p6`) and C (`f1, f2, v1`-`v3`), settings
  in `../testdata/README.md`. **[tried]**
- [x] **The summary comment is printed on every pattern piece:** after typing in the Design
  Summary comment box, each piece's label (Screen view) ends with that text ("Test garment:
  sleeveless shell, jewel neck, with straight s...", cut off at the edge), including pieces of
  garments picked later (`s2x, pt_a, pt_c`). **[tried]**
- [x] **Edit Curve on a sleeve** (Shell, Straight no dart, Quarter): "sleeve cap" edit with four
  red crosses and, on the piece, "Front Armhole Length = 7.375" / Back Armhole Length = 8.375" /
  Front sleevecap length = 7.875" / Back sleevecap length = 8.75" / Back Armhole Depth = 7.875" /
  Sleeve cap height = 4.625"" (`sl2`). Six presses of `^` changed nothing visible (`sl3`); two
  presses of `>` moved the crosses and gave cap height 4.5", and the piece width went 14.875 to
  15.0 (`sl5, sl6`). Stage 6: `^` `v` change the "vert" count but not the drawing (the sleeve
  code uses the horizontal offset only). On the crotch curve all arrows work. **[tried]**
- [x] **Edit Curve on pants** (Fitted pants front, Quarter): "...adjusting the shape of the crotch
  curve. Use the arrow buttons to move the red crosshair until the curve shape works for you.",
  offsets 0, 0 (left edge of the text is off the view, `cr2`). Arrows not pressed. **[tried]**
  opened only.
- [x] Quarter view of a long piece (pants front) spans pages A1-A2 and then also shows Adjust
  Scale and the page grid (`cr1`). **[tried]**
- [ ] `Patterns.class` (130 KB, Java 1.1): the drafting itself. `javap` is in
  `~/.local/opt/jdk17/bin` if a class outline helps; not needed for the guide.

## The demo (`DS4Demo.exe` = `DressShop4Demo.exe`)

- [x] A self-running screen recording of the program with player buttons (to start, back,
  play, pause, forward, close, info). Runs in the same Windows. **[tried]** (`dm1, dm2`)
- It shows Enter Measurements (measurement names as links, a set "Craig", a "Select
  standards..." list), then Select Garments of a later, fuller build (dates in July 2002):
  Skirt, Pants, Dress, Waisted Dress, Blouse, Outerwear and Activewear lists, Options and
  "Extras" buttons, links for an upper body sloper (basic bodice) and a lower body sloper
  (fitted pants), and an edit-curve-like icon at the bottom. It opens the Dress list
  (`demo01.png`), then stays on that page: 48 frames over 8 minutes are alike, and play and
  forward did nothing (`demosheet.png`, `dm3`-`dm5`). Probably waits for sound; see
  `how-to.md`. Don't describe its extras as Lite features.
- [ ] The rest of the demo, if a sound card can be given to Windows. **[open]**, low value.
  Stage C did not run it again.

### Open after stage C

Sewing directions (unreachable), IE page margins, `^` `v` on the sleeve cap and any arrow on the
crotch curve, Edit Curve in Full view, typing into the colour boxes, `.gif` swatch clicked onto
the model (shown in the list only), "Save Picture As" from a web page, fabrics with a dress, the
rest of the demo, the "?" help windows of the fabric, pattern and summary pages (their texts are
in `text/help/`, not looked at on screen). Printing pattern pieces needs a code.

## Proposed split for explore agents

Three, one after another: **A** (start pages, help, measurements, cookie format, reader,
saved-file test data), **B** (all 43 garments, accessories, sewing options, advanced),
**C** (fabrics and colours, pattern view, print settings, edit curve, design summary,
pattern pictures, demo). B is the big one; if it has to be two, split skirts + pants +
accessories from dresses + blouses + outerwear + sewing options.
