# Personal Patterns: what there is, and what has been tried

## Explore stages (proposed)

| Stage | Groups | Program | Also |
|---|---|---|---|
| Explore 1 | A, B, C, H | PP4 Deluxe (and the plain PP4 demo) | `.mes`/`.std` format + reader, measurement test files |
| Explore 2 | D, E, F | PP4 Deluxe | `.ptn` and PostScript test drawings, `.ptn` format + reader |
| Explore 3 | J, K | Jackets, Children (Windows 3.1) | `.wfs`, `.txt`, `.chl` formats and test files |

Status: **tried** (operated and result seen), **seen** (screen opened, controls not yet
operated), **help** (from help/resources only), **open**. Update the row you work on:
what you did, what happened (exact words and numbers), screenshot, status. Screenshots are
in `~/work/personal-patterns/shots/` (names without `.png`). Exact control wording is
from the exe and help files (see `how-to.md`).

## A. Deluxe: start, main window, menus

| Item | Done / what happened | Shot | Status |
|---|---|---|---|
| Start message | "Thank you for trying ... only the semi-fitted blouse front, basic pant front, and basic sloper front bodice will print ... A woman's standard size 34 has been loaded for you." | del-start | tried |
| Second message | "Please click one of the picture buttons, Blouses, Shirts, Pants, or Slopers" | del-main | tried |
| Main window | "Personal Patterns 4 DELUXE"; 5 picture buttons; 5 buttons left, 5 right, Help; "Current Measurements are of: Woman34.std"; red label "Using your front armhole level." / "Using your back armhole level" when a tick is on | e1-main, e1-armhole-label | tried |
| Picture buttons: Blouses, Shirts, Slopers, Pants, Design/Draw | all five open | | tried |
| Alt + underlined letter of a button | Alt+B opened Blouses, Alt+I Interactive Measurements. Alt+F did not open the File menu (may be the window manager) | e1-alt-b | tried (buttons) |
| Keyboard shortcuts (accelerator table: Ctrl + virtual keys 0x6E, 0x6C, 0x73, 0x61, 0x78) | not tried | | open |
| Help button, Help > Contents, Help button in measurement boxes and "Measurement problems." | opens "Personal Patterns 4 Help", Contents page (22 links), also from the boxes. **Trap:** after any file box has left the program folder, Help says "Cannot find 'pp4.hlp'. Do you want to find this file yourself?" (seen once; Help works after a restart) | e1-help-main, e1-prob-help, e1-help-front | tried |
| File > New record... | same as Begin new: "Type in a filename for this person..." | | tried |
| File > Load measurements... | "Select a file." | | tried |
| File > Load PP3+ measurements... | box "Load PP3 format record": "Select a record from a PP3 or PP3+ group and the measurements will load. The shorts measurement will be set to 16 inches." then "Select a PP3+ group. .wfs files." (type "Measurements (*.wfs;*.grp;)"), then "Select a record" list, OK / Cancel; name becomes ".mes". With the Jackets program's files (not real PP3 files): STANDARD.WFS lists only "SIZE EIGHT" and loads scrambled numbers (twice, same values); GRPONE.WFS: "No records on file." | e1-pp3, e1-pp3-box, e1-pp3-record2, e1-pp3-front2 | tried; no real PP3 file |
| File > Use standard size... | "Select a standard size.", "Standard sizes (*.std)" | e1-stdsize | tried |
| File > Save measurements | saves under the current name in the current folder, no box, no message. A .std becomes NAME.mes; if NAME.mes exists there: "This standard size is being renamed when saved. A file with the new name already exists. Do you want to overwrite it?" Yes/No | e1-save-std, e1-save-std-rename | tried |
| File > Save with a different name... | "Type a filename for these measurements"; existing file: "A file with this name already exists. Do you want to overwrite it?" Yes/No; a name typed as .std is saved as .mes | e1-overwrite, e1-saveas-std | tried |
| File > Print Setup... | the normal Windows Print Setup (printer, paper, orientation). Help: lasts until the program closes | e1-printsetup | tried (opened) |
| File > Exit and the close box | "Ordering info": "Personal Patterns 4 Deluxe- $149. To order call Water Fountain Software at 800-605-7460. ... 13 E. 17 St. 3rd fl. NY NY 10003. Add $5 for S&H." then exits. With unsaved changes, after OK: "You have unsaved measurements. Quit anyway?" Yes/No | e1-exit-menu, e1-leftover2 | tried |
| Measurements > four ... measurements | the four boxes (B) | e1-measmenu | tried |
| Measurements > Print Measurements | prints at once (no box of its own), 1 page: "Measurements of: NAME Group:", FRONT BODICE, BACK BODICE, SKIRT, SLEEVE, PANTS, 3 decimals. **In metric "Bottom Circum" stays in inches** (47.000, 51.000; all others in cm; 2 of 2) | ps/measm/page-1.png, page-38.png | tried |
| Measurements > Print measurement form | same page with blanks, "Measurements of: Group:" (no armhole lines) | ps/form/page-1.png | tried |
| Print > Bias Binding | "Print bias binding?" Yes/No. Yes did nothing: no printer file asked, no message (twice) | e1-bias, e1-bias-after | tried; nothing printed |
| Options > Preferences | "Preferences": "Seam Allowance:", "Unit of measure" (Use Inches / Use Metric), "Pattern viewing scale:" list 5 to 29 %, Cancel, OK | e1-pref, e1-pref-list | tried |
| Options > Change to Metric (centimeters) / Change to inches? | asks "Use metric (centimeters)?" / "Use inches?" Yes/No. Applies to this session only (pp4.cfg not written) | e1-back-to-inches, e1-to-metric-q | tried |
| Help > About Personal Patterns | "Personal Patterns 4 Deluxe, Copyright 1999 Water Fountain Software, Inc., R3 112599, WebSite http://www.wfsinc.com" | del-about | tried |

(ps/ paths are under `~/work/personal-patterns/`.)

## B. Deluxe: measurements

| Item | Done / what happened | Shot | Status |
|---|---|---|---|
| Begin new measurements | "Type in a filename for this person..."; then "Current Measurements are of: NAME.mes"; all 0.000 except Shorts 16.000. Nothing is written until Save | e1-begin-new, e1-new-front, testdata/screen/new-blank | tried |
| Load saved measurements | "Select a file.", "Your saved measurements (*.mes" | del-meas-load | tried |
| Load box type "All Measurements (*.mes;*.std)" | in exe strings; not seen | | help |
| Use a standard size | Woman34-44, Misses8-18, Men36-44, MenSmall/Medium/Large .std; Misses12.mes, Misses14.mes also shipped | e1-save-std | tried |
| Save / Save with a different name | see A. Loading or starting another record with unsaved changes: "Unsaved measurements." / "The current measurements are not saved. Do you want to save them with the current name before continuing?" Yes/No | e1-unsaved-prompt | tried |
| Front bodice box, title "Measurements of NAME" | tab order: Full Length, Width Across Shoulders, Center Front Length, Shoulder Slope, Shoulder Length, Body Width, Full Body Width, Width Across Chest, Shoulder To Apex, Center To Apex, Front Waist, OK, Cancel, Help, Armhole Level. Hints: "From high shoulder over bust to waist." / "Measure from shoulder edge to shoulder edge." / "Center neck to waist." / "Shoulder edge over bust to center waist." / "Shoulder edge to neck." / "Side seam to side seam,1/2 inch below armhole. Add 3/4 ease." / "Side seam to side seam across bust. Add 3/4 ease." / "From armhole to armhole 3 inches below neck." / "High shoulder to bust apex." / "Center front to bust apex." / "Side seam to side seam at waist." / "Optional measurement. Enter your front armhole level measurement." Armhole picture: "Not illustrated" | e1-tabf-0..14 | tried |
| Back bodice box | Full Length, Width Across Shoulders, Center Back Length, Back Neck, Shoulder Slope, Full Body Width, Across Shoulder Blades, Back Waist, Armhole Level. Hints include "Nape of neck to waist.", "High shoulder around neck to other side", "Armhole edge to armhole edge, 4 inches below nape of neck." | e1-tabb-0..7 | tried |
| Sleeve box | Overarm ("Top of arm to wrist with bent arm."), Underarm ("1 inch below armhole to wrist with arm straight."), Biceps ("Around fullest part of arm. Add 2 for ease."), Elbow ("... Add 1/2 ease."), Wrist ("Loosely around wrist. Add 3/4 ease.") | e1-tabsleeve-0..4 | tried |
| Skirt and Pants box | tab order: Center Front Length ("Measure waist to floor. Subtract same distance as subtracted on back."), Center Back Length ("... Subtract distance to skirt bottom."), Hip ("Circumferece of hip 8 below waist. Add 1 inch for ease." while the label says + 1/2 in.), Skirt bottom ("Bottom circum. for Aline skirt. Add 6 or 7 inches to hip circum."), Crotch Depth ("Sitting down from waist to seat."), Front Waist, Back Waist, Outseam ("Length of pants from waist to ankle"), Shorts Length ("Desired shorts length.") | e1-tabpants-0..8 | tried |
| Typing in fields | numbers and minus only; space, "/" and letters are dropped, so "18 3/4" becomes 1834. Tab selects the whole field (typing replaces); a mouse click only places the cursor. Return = OK, Escape = Cancel. No range check on OK | e1-typing | tried |
| Armhole level tick ("Use your front armhole level measurement. Ignore the drafted armhole level.") | ticked with 0: on OK "Your front armhole level measurement is entered as 0.00. Using your front armhole level measurements has been turned off." With 7.25 the main window says "Using your front armhole level." The tick is not saved; loading a record with a non-zero level ticks it (also if saved unticked: arm0.mes = arm1.mes byte for byte). The tick stays on when a record with level 0 is loaded next, until restart | e1-arm-zero-msg, e1-arm0-reload, e1-armhole-std38 | tried (front; back box only seen ticked after a PP3 load) |
| Interactive Measurements: tabs Front Bodice, Back Bodice, Sleeve, Pant, Skirt | fields per tab; Pant: Hip, Crotch depth, Outseam, Front waist; Skirt: Center front length, Hip, Bottom, Front waist; typo "Wrist cricumference". Hint "Click on a measurement. Click M+ or M- to change the measurment." (not shown on Pant/Skirt until metric redraw) | e1-inter, e1-inter-tab-* | tried |
| Interactive: M+, M- | step 1/8 in (0.5 cm in metric), drawing redraws at once | e1-inter-mplus4, e1-inter-metric | tried |
| Interactive: typing + Update, Reset, Keep, Cancel | typed value is drawn after Update; no error for impossible values (22 in full length just draws a crossed outline). Reset = values as when opened; Keep = write into the record; Cancel = discard | e1-inter-update, e1-inter-reset, e1-inter-afterkeep | tried (front) |
| Interactive: -, + | smaller / larger drawing | e1-inter-zoomin | tried |
| Interactive: Draw | opens the Drawing window with the piece (stage 1) | | see F |
| "Measurement problems." | set body width 30 > full body width 21.5, then pressed Slopers: "The measurement problems listed below must be fixed before patterns can be drafted. Please consult the help file or your manual about these measurements." "*** These problem(s) must be fixed. ***" "The front body width CANNOT be larger than the front full body width." Help, Print error list, Close. Print = 1 page "MEASUREMENT ERROR LIST for NAME" | e1-prob-slopers, ps/err/page-1.png | tried |
| Other messages in the exe (not provoked) | "The center front length CANNOT be larger than the front full length." "The shoulder to apex CANNOT be larger than the center front length." "The center front to apex CANNOT be larger than the half the front width across shoulders." "The shoulder length CANNOT be larger than the half the front width across shoulders." "The width across chest CANNOT be larger than the front body width." "The front shoulder slope should not be much larger than the front full body length." "The front waist should not be larger than the front full body width." "The center back length CANNOT be larger than the back full length." "The back shoulder slope should not be much larger than the back full length." "Full body width MUST be larger than body width." "Measurement of full body width has been reset .25 inches greater than body width." "Front Bodice / Back Bodice / Sleeve / Pants measurements are incomplete" | | help (program strings) |
| "Information" box: "Some styles cannot be drafted with the current measurements ... (Greyed out)" | belongs to the pattern windows | | help (see D) |
| Metric | values x 2.54 to 3 decimals, labels "+ 2 cm. ease" / "+ 1.25 cm. ease", strip "Metric - centimeters." Files stay in inches. OK in a box re-converts all its values (tiny drift). Seam allowance box keeps the same number (0.625) | e1-metric-front, testdata/screen/plain-a-cm | tried |

## C. Deluxe: files and settings

| Item | Done / what happened | Shot | Status |
|---|---|---|---|
| `.mes` | see `format.md`; reader `tools/ppread.py`; test files and pictures in `../testdata/` | testdata/screen | tried |
| `.std` | same layout; some have `ShortsLength`; Woman36.std has the armhole lines twice; the program cannot write .std | | tried |
| `pp4.cfg` | 3 lines: seam x1000, unit 1/2, scale % - 4. Written on Preferences OK into the **current folder** (last file box's folder); read from the program folder at start, so a change made after loading/saving elsewhere is **lost at restart**. Made before any file box, it is kept (metric, 0.375 came back) | e1-pref-persisted, e1-cfg-follow | tried |
| Preferences box shows | the current folder's pp4.cfg, or 0.625 / Inches / 14 % if none, even while the session is in metric (OK would then switch to inches) | e1-metric-pref-after-load | tried (box); effect of that OK not tried |
| Unexplained | after "Use standard size" of Woman36.std from the program folder the box showed 14 % (twice), Woman38.std showed 10 % | e1-pref-after-load | open |
| Old PP3 / PP3+ groups | see A; no real PP3 file exists in the four installers | | open |
| Cross-loading | plain demo loads Deluxe .mes and on saving drops the two armhole values | e1-std-loaded, testdata/screen/plain-a-plaindemo | tried (.mes). .chl in PP4: open |
| Unused-looking boxes in resources: "Welcome to Personal Patterns" (1907), "How to begin" (1908) | never appeared | | help |

## D. Deluxe: pattern windows (try every option; note greyed ones and the title)

Explore 2, Woman34.std unless said. "Sheets" are contact sheets of the previews, one tile
per choice, in the work folder `e2/` (names without `.png`); other shots in `shots/`.
Opening Blouses, Shirts or Pants first says "Click the Draw button...". The preview redraws
at once on every click. - and + zoom it, and the zoom is kept when the window is reopened
in the same session (e2/blzoom). "Show Collar" shows nothing where the style has no collar
piece. Blouse fronts show a small rectangle at center front and a facing piece beside them.

| Item | Done / what happened | Shot | Status |
|---|---|---|---|
| Blouses: Semi-fitted blouse | Collar: Jewel, V, Sweetheart neckline. Styling: Waist dart, Underarm dart, Shoulder dart, Waist tucks, Princess line: each changes the front only, back the same. Sleeve: Long, Short, Cap, Sleeveless (sleeve view blank). Title "<Long/Short/Cap> sleeve semi-fitted blouses" / "Sleeveless ...". Nothing greyed | e2/blfull, bl1a, bl1b | tried |
| Blouses: Loose blouse with tucks | Title "Long sleeve loose fitted blouses with tucks". Jewel, V neckline, Bias collar, Band collar; One/Two shoulder tuck(s), One/Two neck tuck(s); Long/Short. With V neckline both neck-tuck choices **disappear**. Closure Placket/None is shown only with Jewel neckline (hidden for V, Bias, Band) and changes only the sketch. Bias and Band collar each have a collar piece under Show Collar | e2/bl2 | tried |
| Blouses: Loose tunic | Title "... loose fitted tunic with side seam slit". Jewel, Boat, Square, Drop round neckline (front and back neck and facing change). Placket shown only with Jewel. Pocket: Chest (square on front), Lower patch, Lower welt (slot), None; back unchanged. Long/Short/Sleeveless | e2/bl3 | tried |
| Blouses: Semi-fitted tunic | "... semi-fitted tunic": same choices as Loose tunic, shaped side seam | e2/bl4, blg, blg2 | tried |
| Blouses: Fitted dress shirt | Titles "Fitted dress shirt - long sleeve with cuff / - long sleeve / - Short sleeve / - Sleeveless". Conv., Drop conv., Open conv. collar, V neck. Armhole princess / Shoulder princess change front and back panels. Show Collar: a half-collar piece, different per collar, none for V neck. Cuff sleeve has a cuff piece | e2/bl5 | tried |
| Blouses: Loose dress shirt | "Loose fitted dress shirt - Long bishop sleeve / long sleeve / Short sleeve / Sleeveless". One/Two waist tucks (front; the back has one tuck shape for both). Same collars | e2/bl5 | tried |
| Blouses: Fitted Pullover | "Fitted pullover with convertible collar - long sleeve / short sleeve / sleeveless". Conv. collar only. Closure Placket, Zipper, Tear drop, None: the first three add a placket facing piece on the front; back unchanged. Chest pocket/None | e2/bl5 | tried |
| Shirts: window | Title "Men's Fitted Dress Shirts - Set-in sleeve" (and per style below). **Print greyed for every shirt style** | e2/shfull | tried |
| Shirts: Fitted Dress Shirt | Convertible/Round collar; Placket/None; Long sleeve (with cuff rectangle)/Short; Chest pocket/None; Back Styling Center Tucks, Side tucks, Inverted pleat, Darts (back has a separate yoke). Collar view: collar + stand; round collar a curved band | e2/sh1, sh2 | tried |
| Shirts: Loose Dress Shirt | "Men's Loose Dress Shirts - Set-in sleeve". Back Styling only Center Tucks; Closure only None | e2/sh2, sh3 | tried |
| Shirts: T-Shirt | Titles "T-Shirts - conv. collar, rounded neck, & V-neck", "T-Shirts - crew neck", "T-Shirts with shirttail/side slits/droptail - ...". Convertible, Round (default), Crew Neck, V neck, check box V-line; Plain, Shirttail, Side Slits, Drop tail. "Ribbed Sleeve" is enabled only with Crew Neck (adds a cuff band), else greyed. V-line enabled with Round and Crew (with Round it adds a V at the neck and in the sketch), greyed with Convertible and V neck. With V neck, Chest pocket and Placket are greyed too. Crew and V neck show a neck strip beside the front. "Show Collar" shows the shirt collar + stand even for round, crew and V necks | e2/sh3, sh4, sh6 | tried |
| Shirts: Turtle Neck | "Turtle necks". Plain, Ribbed bottom (adds a "WaistBand" piece marked "Fold"), Drop tail bottom. "Long Sleeve" greyed (the only choice). Closure Zipper/None; Pocket only None; "Neck Band" piece on front; no collar view. Quirk: after clicking Drop tail bottom the front preview shows a chest-pocket square although Pocket is None (seen 3 times) | e2/sh5, sh7 | tried |
| Shirts: Tank Top | "Tank tops". Plain, Shirttail, Side Slits, Drop tail; Chest pocket/None; no sleeve or collar views | e2/sh5 | tried |
| Shirts: "Vest" (in resources) | not on screen: a blank slot above Tank Top; clicking it does nothing | e2/shfull | tried |
| Slopers: all 38 choices | Title "Select Styles -- Measurements of NAME". No message first. Every front, back, sleeve and skirt choice draws; none greyed | e2/slf, slb | tried |
| Slopers: what looks the same | Front "Basic Bodice" and "w/collar" previews identical. Back Basic = w/collar; back V-neck = Round = Asymmetrical. Gathered Short Sleeve has a band piece | e2/slf, slb | tried |
| Pants: Basic Pant, Straight leg | All waist bands, closures, Darts/Pleats/Gathers, Pocket enabled; Open Vent greyed; Cuff enabled for Basic Pant, **greyed for Straight leg** (rechecked at write-up). Title "Pants Patterns -- Measurements of NAME" | e2/pafull, pa1 | tried |
| Pants: Hiphugger | Waist bands all greyed; Placket greyed; Darts only; Open vent, Pocket, Cuff greyed | e2/pafull | tried |
| Pants: Flair | All Elastic only; closures and styling greyed; Pocket enabled; Cuff greyed | e2/pafull | tried |
| Pants: Woven Shorts | Everything enabled including Open Vent | e2/pafull, pa2 | tried |
| Pants: Knit Shorts, Gaucho | All Elastic only; closures and styling greyed; Open Vent and Pocket enabled; Cuff greyed | e2/pafull | tried |
| Pants: Fleece | All Elastic; closures, styling, Open vent, Cuff greyed; Pocket enabled; "Rib Cuff" piece | e2/pafull | tried |
| Pants: Jeans | Basic Waistband only; Placket only; styling greyed; Pocket ticks itself and cannot be unticked (unticks on changing style). Back has yoke + patch pocket; front has pocket cut, fly extension + facing piece | e2/pafull, pa3 | tried |
| Pants: Capri | Basic Waistband only; Side/Back zipper (Placket greyed); Darts only; Pocket enabled; Cuff greyed | e2/pafull | tried |
| Pants: Stretch | All Elastic; closures, styling, Pocket, Cuff greyed; "Stirrup" piece | e2/pafull | tried |
| Pants: what each option changes (Basic Pant) | Back Elastic removes the back darts only; Front Elastic the front darts only; All Elastic both. Side/Back zipper: no visible change. Placket: fly extension + placket piece on front. Pleats, Gathers: front only (back keeps darts). Pocket: curved pocket cut on front. Cuff: "FOLD" hem lines front and back. Open Vent (Woven/Knit shorts): changes only the sketch | e2/pa1, pa2 | tried |
| Greying by measurement | Hip set to 24 (front waist 16.125): opening Pants says "Information": "Some styles cannot be drafted with the current measurements and these choices are disabled. (Greyed out)" + "Usually this means 1/2 of the hip circumference is smaller than the front or back waist measurement.", tick "Show this message again, if necessary.", OK. Then Hiphugger, Jeans, Capri Pants, Basic Waistband, Back Elastic, Darts, Pleats, Gathers greyed. Slopers and Blouses: nothing greyed | e2-hip-pants, e2-hip-blouses, e2-hip-slopers | tried |
| Help button | Blouses: opens "Personal Patterns 4 Help" Contents. Not pressed in Shirts, Slopers, Pants | e2-bl-help | tried (Blouses); others open |
| Plain PP4 demo differences | No Draw button; no "Show Collar" radio in Shirts (seen) or Blouses (resources). Shirts Print greyed too. Option greying per style not compared | e2-std-shirts, e2-std-pa | tried (Shirts, Basic Pant only) |

## E. Deluxe: printing

Print-outs: `testdata/print/`, pictures `testdata/screen/print-*.png`. Wine printer "PSFile"
on FILE: (Wine then asks "Output File Name:"; that box can hide behind the pattern window).

| Item | Done / what happened | Shot | Status |
|---|---|---|---|
| Basic pant front | Print asks "This demo version of Personal Patterns 4 only prints the front basic pants with the currently entered measurements. Do you want to that now. If so make sure your printer is turned on." Yes/No. Then "Pattern Printing": "Basic Pant Front", "Personal Patterns 4 Demo", file name; Print all pattern pieces, Print Front, Back, Waistband, Inside Pocket; Waistband Width 1.000 inch; Seam allowance 0.625; Scale 100 %; Print selected pages only + "Pages to print" list (multi-select, at least 16). The button reads "Select" (greyed) until a piece is ticked, then "Print". 8 Letter pages at 100 %. Pages are labelled "Basic pant front   Dart  -  Scale: 100%", file name, "Page n" (date on page 1) | e2-pa-printbox | tried |
| Ticking Back or "Print all pattern pieces" | still prints only the front. With two pieces ticked, "Print selected pages only" is greyed ("Only one piece can be selected to print selected pages.") | e2-pa-allbox | tried |
| Scale | 50 %: 2 pages (seam allowance shrinks with it). 200: box "Enter scale": "Enter a number between 1 and 100." | e2-pa-scale200 | tried |
| Selected pages | ticked pages 1 and 3: exactly those two printed | e2-pa-selbox3 | tried |
| Seam allowance in the print box | 1.500 moves the dashed line out. Kept for the rest of the session (Scale goes back to 100); Preferences still shows 0.625 | e2-pa-remember, e2-pref-after-print | tried |
| Waistband Width | 100: balloon "Value out of range." Effect of a valid change not seen (the waistband does not print) | | tried (limit only) |
| Metric session | print box unchanged ("inch", 0.625); pages identical to the inch print apart from the date on page 1; seam is always inches | e2-pa-metricbox | tried |
| Paper: File > Print Setup... | PSFile, Size, Source, Portrait/Landscape. Under Wine a new size or orientation reached the pattern print only after Print Setup had been opened and OKed a second time (seen twice; may be Wine only). A4 portrait 8 pages, A4 landscape 10 | e2-printsetup, lag-setup | tried |
| Sloper front | "Pattern Printing" with only Scale and pages (no seam allowance, no piece ticks). 100 %: 4 pages; 50 %: 1. No dashed line. Back Basic or front V-neck: "The demo only prints the front bodice pattern." | e2-sl-printbox, e2-sl-print-back, e2-sl-print-vneck | tried |
| Semi-fitted blouse front | "The demo only prints the semi-fitted front blouse pattern. Print this pattern?" Yes/No. Box "Front semi-fitted blouse", "Personal Patterns": Front, Back, Sleeve (greyed), Pockets, Collar, Other; Seam allowance, Scale, selected pages. 6 pages at 100 % (page 6 nearly empty), label "Semi-fitted Waist Dart - Scale: 100%", seam allowance dashed. Ticking Collar too gave identical output; with V neckline + Underarm dart selected it still printed the waist-dart jewel-neck front | e2-bl-print1, e2-bl-printbox | tried |
| Shirts | Print greyed | e2/shfull | tried |
| T-Shirt Size list (Extra Small ... Extra Large) | not reachable | | help |
| Print > Bias Binding | "Yes" did nothing (three tries over the stages) | e2-bias3 | tried (no result) |
| Print Measurements | done in Explore 1 (group A) | | see A |
| Plain PP4 demo, pant front | same box without "Print selected pages only" and the page list; 8 Letter pages with **no labels** (as for its sloper) | e2-std-pabox, e2/plain-pant-front | tried |

## F. Deluxe: Design/Draw ("Drawing" window)

Entered from the main Design/Draw button (empty) or the Draw button of a pattern window
or Interactive Measurements (with that piece). Window title "Drawing". "Drawing
instructions" first: "Click on a node and hold the mouse down while moving it / or drag a
rectangle around a bunch of nodes and click on one of them to move them all. / Right click
to zoom in and out. / Click on 'Help' for instructions on how to draw." OK, Cancel.
Default zoom 15 screen px per inch. Rulers count downwards. Help:
DRAWING.HLP. `e2/d/NAME` are crops of the canvas.

| Item | Done / what happened | Shot | Status |
|---|---|---|---|
| From a pattern window's Draw button | the piece shown (front, back, sleeve) arrives as nodes and lines, with its seam-allowance outline (slopers have none). Unchanged, Close shuts without asking. Draw from Interactive Measurements not tried | e2-bl-draw, e2-sleeve-draw, e2-paback | tried |
| Select | click a node; drag a box (selected turn blue); Shift-click adds/removes; dragging a selected node moves all selected; Delete key removes them | e2/d/mv1, dk1 | tried |
| Draw (freehand) | one polyline with a node every few pixels; a single click leaves a lone node | e2-dr-free, e2/d/freehand | tried |
| Line | drag. Starting on an existing node does not join: moving the node later moves one line only. Status "Click and drag the mouse to draw a line." | e2/d/line | tried |
| Delete | click a node. A middle node: removed, neighbours joined. An end node of a two-node line: the other stays as a lone point. Status "Click on nodes to delete them." | e2/d/end-node-deleted | tried |
| Pan; double-click | drag moves the view. Double-click moved the drawing near the middle (not exactly), once; repeating changes nothing. Status "Hold the mouse button down and drag to move the drawing around. Double-click to center drawing." | e2/d/dc1-dc6 | tried |
| Add Node | click on a line. Status "Click on a line to add nodes. Zoom in to make it easier." Clicks a few px off can miss | e2/d/added-node | tried |
| Separate | "Click on a line break it into two lines. Zoom in to make it easier." Two lines with a shared position | e2/d/separated | tried |
| Rotate | select first; box "Rotate points": "To rotate points you must first select the points you want to rotate. Then click the 'Rotate' button. Then click to pick the rotation apex. Then click and drag with the left mouse button. (up for clockwise, down for counter-clockwise)." **Observed the opposite: drag down = clockwise, drag up = counter-clockwise** (the Help file is right; box and status bar are wrong). Status "Click the point to rotate the selected points around." Box under Measure shows e.g. "-20 deg." (cumulative, + = counter-clockwise, 1 degree per screen pixel) | e2-dr-r3, e2-dr-r6, e2-rot-post | tried |
| Measure | popup "Between two points", "Additive", "Cancel". "Click one point and then another. Look under the Measure button for length." Showed "10.00 in.", additive "16.00 in.", metric "25.40 cm". Points need not be nodes | e2-dr-m1 to m5, e2-metric-line | tried |
| Undo | greyed until there is something to undo; multi-level (4 lines and a move undone). The first line drawn in an empty drawing could not be undone. Tooltip "Undo last action". Depth limit not tested | e2/d/undone, mv2 | tried |
| - and + zoom; right click | - / + step the zoom (tooltips "Zoom out"/"Zoom in"). Right click: Zoom to 10%, 15%, 25%, 50%, 100%, Cancel | e2-dr-rc, e2-pa-draw10 | tried |
| Options | "Drawing Mode Options": Show Grid; 1/8, 1/4, 1/2 (default), 1 inch; Cancel, OK. Grid is visual only, no snapping. Kept when the window is reopened (as are pan and zoom). Same inch labels in a metric session | e2-dr-opt, e2-dr-grid, e2-metric-opt | tried |
| Close with changes | "Pattern changed": "This pattern has been changed. Do you want to save if before closing this window?" Yes (box "Select a file.", "Your saved patterns (*.ptn", Save), No, Cancel (window stays). Close is the only way to save | e2-dr-closeq, e2-dr-savebox | tried |
| Readout and ruler signs | x: y: show what the file stores. Empty drawing and blouse back: y positive downward. Sloper, blouse front and sleeve, pants front and back: y positive upward, so readout and ruler disagree in sign | e2-sl-line | tried |
| File menu, Print | greyed in the demo from every entry; contents from help/resources ("Print freestyle pattern": Scale to print, selected pages) | e2-filemenu | help |
| Reopen a `.ptn` | no route: File menu greyed, command line ignored, no drag and drop (exe imports no shell32), no pattern Load in other windows. Refusal text "This is not a Personal Patterns pattern file." Accelerators were not probed | | tried (none) |
| `.ptn` format | written up in `format.md`, reader `tools/ptnread.py`, files in `testdata/` | | tried |
| "DXF File Name" box, needs PP3DXF.exe (strings "Make a DXF", "DXF file has been created.", "pp3dxf.dxf") | not reachable in demo | | help |
| Help button | opens "Drawing with PP4 Deluxe" help, "How to use the drawing window". **Trap:** after a file box has moved the current folder it says "Cannot find 'drawing.hlp'. Do you want to find this file yourself?" | e2-dr-help2, e2-dr-help | tried |

## H. Plain "Personal Patterns 4" demo: only the differences

| Item | Done / what happened | Shot | Status |
|---|---|---|---|
| Start message ("Please click the 'load a standard size' button...") then "Personal Patterns 4 - Startup Screen" ("Select what you want to do."): Begin new, Load saved, Load a standard size, Help, Exit Personal Patterns | Load saved and standard size used | e1-std-start, e1-std-startup | tried (Begin new, Help, Exit not pressed) |
| Standard sizes: Woman8-18, 34-44 only | | std-loadstd | tried |
| Main window, menus | no Design/Draw button; same File, Measurements, Print (Bias Binding), Options items | e1-std-filemenu, e1-std-measmenu | tried |
| Measurement boxes | no armhole level field or tick; re-saving a Deluxe file drops those values | e1-std-front | tried |
| Pattern windows | Slopers and Blouses as Deluxe but no Draw button. Shirts, Pants not opened | e1-std-slopers, e1-std-blouses | tried (2 of 4) |
| **Trap:** Blouses after saving to another folder | "File Error": "The file 'names.txt' is missing or damaged. Personal Patterns needs to be reinstalled." (NAMES.TXT is in the program folder; restart cures it). Came up after "Save with a different name" into C:\PP | e1-std-blouses | tried (seen twice) |
| Printing the sloper front | box "Print sloper": "Print currently showing pattern at scale: 100%" Yes/No (no "Pattern Printing" box, no page choice). 4 Letter pages with outline and cut lines, but **no labels**: the PostScript puts the name/scale/page text at negative y, off the sheet (Woman34 values and Woman38; may depend on the printer driver) | ps/std/one.png | tried |
| Ordering info | "Personal Patterns 4- $189. To order call Water Fountain Software at 212 929 6204. ..." | e1-std-exit | tried |

## J. Jackets (Windows 3.1)

Toolbar: New, Load, Jackets, Alter, Meas, record drop-down, pattern title box. Status bar
shows menu hints and the name of a skirt/pants/sloper view. Screenshots `e3-...` in `shots/`.

### Start, menus, views

| Item | Done / what happened | Shot | Status |
|---|---|---|---|
| Install, start message | "... functional in all ways except that printing is disabled.  Full online help is available. Double click on 'STANDARD.WFS' in the following dialog box and then select a standard size from the list box." | e3-jkt-start | tried |
| Splash, then "Open a group" | "Personal Patterns Jackets for Windows, copyright 1995 Water Fountain Software, Inc". File box "Open a group", type "Measurements (*.wfs;*.grp)". Cancel leaves an empty window | e3-jkt-open, e3-jkt-open2, e3-jkt-cancelopen | tried |
| "Select a record" | STANDARD.WFS lists SIZE EIGHT, TEN ... EIGHTEEN, THIRTY FOUR ... FORTY FOUR (12 names seen; the file holds 14 records of 155 bytes). Then "The measurements of SIZE EIGHT  were loaded successfully." | e3-jkt-selrec, e3-jkt-loadedmsg | tried |
| First jacket view | "Wow, it's so easy": "You can design any jacket by simply clicking on different options in the following dialog box..." then the "Jacket Design" box | e3-jkt-design, e3-jkt-design2 | tried |
| View > Jackets..., toolbar Jackets, Print > Jackets... | all three open "Jacket Design" (Print > Jackets does not go straight to printing) | e3-jkt-printjk | tried |
| Jacket Design: fit | Fitted, Semi-fitted, Boxy. Changing the fit redraws the front. Title box e.g. "Semi-fitted front notched collar one button", "Boxy front ..." | e3/m-views | tried |
| Lapel Style | Notched Collar ("notched collar"), Tuxedo Collar ("tuxedo notched collar"), Shawl Collar ("shawl"), Convertible Collar ("convertible collar"), Jewel Neckline ("jewel neckline"), V Neckline ("V-neck") | e3/m-lapel | tried |
| Button Layouts and what is greyed | Notched, Tuxedo, Shawl, V Neckline: 4 Button greyed, the other six work. Convertible and Jewel: only 3 Button and 4 Button (3 is picked). Title says "one button", "2 button (upper)" for 2 Button (high), "2 button (lower)" for (Low), "3 button", "4 button", "2 button double-breasted", "4 button double-breasted" | e3/m-lapel, m-btn, m-views | tried |
| Upper Pocket | Slanted Upper Welt, Straight Upper Welt, Upper Patch (drawn as one line), No Upper Pocket. Title box does not change | e3/m-btn | tried |
| Lower Pockets | Straight Lower Welt, Lower Patch, No lower pocket | e3/m-btn | tried |
| View Front / Back Jacket / Sleeve | title "Fitted/Semi-Fitted/Boxy Back Jacket", "... Sleeve" (upper and under sleeve with cuff lines). Fitted back = two panels; Boxy back = one. Changing an option returns to the front | e3/m-views | tried |
| Print in Jacket Design | "The demo version of Personal Patterns does not print.  But you can see the printable pattern piece choices in the next dialog box." then "Pattern Piece Printing Selection": Pattern Pieces: Jacket Front, Jacket Back, Sleeve, Collar, Pockets. Linings: Front Lining, Back Lining, Side back lining, Upper sleeve lining, Lower sleeve lining. Facings: Front Facing, Back Neck Facing (Lined). "Print all pieces including linings and facings". "Scale: 100". Only Cancel (no OK, no DXF button showing) | e3-jkt-printbox, e3-jkt-printsel | tried (opened) |
| Jacket Design Help / Close | Close closes the box; Help opens the program help (not operated here) | e3-jkt-design2 | Close tried; Help help |
| "Fitted Jacket Styles" table (dialog 1500) | never appeared on any path tried | | resources only |
| View > Skirt front / Skirt back > Straight, Aline, Highwaist | all six draw. Status "Straight Skirt Front", "Aline Skirt Front", "High Waist Skirt Front"; the back ones also set the title box ("Straight Skirt Back" ...) while the front ones leave the old title there (stale) | e3/m-v | tried |
| View > Pants front / back > Trousers, Pleated Trousers, Capri pants, Jeans | all eight draw; title "Trousers Front", "Pleated Trousers Front", "Capri Front", "Jeans Front", "... Back" | e3/m-v | tried |
| View > Front Torso sloper, Back Torso sloper | both draw (status "Front Torso sloper"); title box keeps the previous title; Alter greyed | e3/m-v | tried |
| Views with incomplete measurements | title box "Measurements incomplete"; Jackets: box "Incomplete measurments" (sic) "Front Jacket measurements are incomplete."; skirt: status "Skirt measurements incomplete." | e3/m-mc (incomplete) | tried |
| Toolbar Alter ("Alterations" / "Skirt/Pants Alterations") | with a skirt or trousers showing: "Hip depth: 8.000", "1st dart pos: 3.000", "1st Dart width: 0.750", "1st dart depth: 3.500", "2nd dart pos: 4.250", "2nd dart depth: 3.500"; Jeans: only Hip depth. Buttons Update, Restore default, Help, Cancel, OK. "Use up and down arrow keys to change values interactively." Up adds 0.125 and the drawing follows at once; a typed value needs Update. **Restore default puts the drawing back but the boxes keep showing the changed numbers** until the box is reopened (2 of 2). Help button opens the ALTERATIONS topic. Greyed with a jacket or torso sloper showing | e3-jkt-alter*, e3/m-al, m-al2 | tried (OK not pressed; "kept until another pattern is picked" is from help) |
| Toolbar Meas | opens the Jacket Front measurement box | e3-jkt-measbtn | tried |
| Toolbar drop-down | lists name, then "FRONT BODICE", "Full Length: 18.125", "Width Acr Shlders: ..." etc. for all groups of measurements. Picking a line opens the box that holds it (2 of 2). The list is rebuilt when values are loaded or a box is OK'd; **after OK in a metric session it shows inch values divided by 2.54** (18.125 shows as 7.13572; 2 of 2) | e3-jkt-combo*, e3-jkt-cmok-combo | tried |

### Print menu, DXF, Options, Help

| Item | Done / what happened | Shot | Status |
|---|---|---|---|
| Print > Pants..., Skirts..., Front/Back Torso sloper | **all greyed**, whatever is on screen (checked with jeans, skirt and torso sloper views). So the dialog with "Export to DXF file" (resources, dialog 1800) cannot be reached in the demo | e3-jkt-printmenu, e3/m-menus | tried: not reachable |
| DXF | no other visible control: the jacket pieces box shows no "Make DXF Files" button. **DXF cannot be made with this demo.** From resources: full version has "Make DXF Files" (jacket pieces) with "DXF File Name": "Enter a name of this file.  (5 characters maximum)", "A number representing each pattern piece will be added to the filename." | | resources only |
| Options > Change to metric? / Change to inches? | "Use metric (centimeters)?" / "Use inches?" Yes/No. Boxes then show cm with 3 places, labels "+ 2 cm. ease", sign "Metric - centimeters.". Not remembered: inches again after a restart (no settings file is written) | e3-jkt-metric1, e3-jkt-metric-front, e3-jkt-persist-opt | tried |
| Help > Contents | "Personal Patterns Help", "Contents for Personal Patterns Jackets Help", 17 links | e3-jkt-helpcontents | tried |
| Help > About Personal Patterns | nothing appeared (3 tries, keyboard and mouse) | e3-jkt-about* | tried: no effect |
| Ctrl+x (the menu shows it for Exit) | did nothing (2 of 2). The accelerator table has virtual key 0x78 (= F9), so Ctrl+F9 is probably the real key; not pressed (DOSBox-X uses it) | e3-jkt-ctrlx2 | tried: no effect |

### File menu

| Item | Done / what happened | Shot | Status |
|---|---|---|---|
| New record | "New record" / "Enter a name to start a new record.", prefilled with the current name; at most 20 characters are taken. All values 0 (but see the hidden values in format.md: they carry over from a record loaded before) | e3-jkt-newrec, e3/m-nr | tried |
| Edit > Front jacket measurements | "Measurements of NAME", "Jacket Front": Front Full Length, Front Width Across Shoulders, Center Front Length, Front Shoulder Slope, Shoulder Length, Front Body Width + 3/4 in. ease, Front Full Body Width + 3/4 in., Width Across Chest, Shoulder To Apex, Center To Apex, Front Waist. Tab goes in this order. A hint for each field shows at the foot. "1/8 = .125 3/8 = .375 5/8 = .625 7/8 = .875" | e3-jkt-mfront* | tried |
| Edit > Back jacket measurements | "Jacket Back": Back Full Length, Back Width Across Shoulders, Center Back Length, Back Neck, Back Shoulder Slope, Back Full Body Width + 3/4 in., Width Across Shoulder Blades, Back Waist | e3-jkt-mback | tried |
| Edit > Sleeve measurements | "Sleeve": Overarm Length, Underarm Length, Biceps Circum + 2 in. ease, Elbow circum +1/2 in. ease, Wrist circum + 3/4 in. ease | e3-jkt-msleeve | tried |
| Edit > Pantsskirt measurements | "Skirt and Pants": Center Front Length, Center Back Length, Hip circum + 1/2 in. ease, Bottom circum, Crotch Depth, Outseam, Front Waist, Back Waist (the waists are the same values as in the front/back boxes). **Tab skips Outseam** (after Crotch Depth it goes to the buttons): click the Outseam box. Has its own Help button (not operated) | e3-jkt-mpants* | tried |
| Edit > Print measurement form | Windows "Print To File" box (the printer was on FILE:), 1 page: "Measurements of: Group:" and all labels, no values. Works in the demo | testdata/print/jkt-measurement-form.ps | tried |
| Load measurements (file box, then record list) | works; the values come back exactly after a restart | e3-jkt-load1, e3/m-a | tried |
| Load or New with unsaved changes | "Unsaved measurements.": "The current measurements are not saved.  Save them before continuing?" Yes/No | e3-jkt-unsaved-load | tried (No) |
| Save measurements > To new group... | box titled "Open a group"; type a name, `.WFS` is added. No message. Existing file: "A file with this name already exists.  Measurements not saved." | e3-jkt-newgroup, e3-jkt-exists | tried |
| Save measurements > To old group... | "The measurements of PLAIN A were saved successfully." **A record with the same name in that group is replaced without asking** | e3-jkt-old | tried |
| Save measurements > third item | reads "Save to NAME.wfs" (the group last used; after loading STANDARD.WFS it is "Save to STANDARD.WFS"). Same name replaces, a new name is appended; message "...saved successfully." | e3-jkt-savemenu-two, e3-jkt-savecur, e3-jkt-resave | tried |
| Change record name... | "Edit record name." Renames the record in memory only; saving it to the same group then adds a second record and keeps the old one | e3-jkt-rename | tried |
| Delete a record... | file box, "Select a record", then "The measurements of PLAIN B were deleted." One earlier time (after a rename and several saves) it gave "ProtoView Screen Manager: Application error detected. Invalid view handle", then a box reading "! f", and deleted nothing | e3-jkt-del3, e3-jkt-delete, e3-jkt-del-after | tried (error seen once) |
| Save as Text file... | "Enter a text file name", `*.txt`; overwrite case not tried. Report of the current values, in cm if metric (no unit mark) | testdata/jkt-a.txt, jkt-acm.txt | tried |
| Print Measurements | asks for the printer file at once, 1 page, "Measurements of: PLAIN A     Group:". Works in the demo | testdata/print/jkt-measurements.ps | tried |
| Print Setup... | the Windows 3.1 "Print Setup" box (printer, Portrait/Landscape, paper size and source) | e3-jkt-printsetup | tried (opened) |
| Exit | with unsaved changes "You have unsaved measurements. Quit anyway?" Yes/No; otherwise quits at once. No ordering box seen | e3-jkt-exit-unsaved, e3/m-mc | tried |

## K. Children 2.0 (Windows 3.1)

Window "Personal Patterns - Children", About: "Personal Patterns for Children Copyright Water
Fountain Software Inc.1998Version 2.00". Shots `e3-chl-*` (Explore 3), `w31-chl-*` (start stage).

### Start, main window, files

| Item | Done / what happened | Shot | Status |
|---|---|---|---|
| Start messages | "Thank you for trying Personal Patterns for Children 2.0" / "The demo is completely functional except you can only print a front bodice. We think it is so easy to use you won't need any help, but a help file is included." Then "We have loaded a standard size for you. It is the measurements of a girl 50 inches in height" (girl50.std) | w31-chl-run1, w31-chl-main | tried |
| Main window | Picture buttons Dresses, Shirts, Pants and Skirts, Slopers. Buttons: Begin New Child's Measurements, Load Measurements, Use a standard size, Save Measurements, Save with a different name, Edit Top / Bottom / Sleeve Measurements. "Current Measurements are of:" name, box "Girl"/"Boy". The unlabelled button bottom right opens Help. **Alt+O presses "Load Measurements", not the Options menu** | w31-chl-main | tried |
| Begin New Child's Measurements (File > Begin a new girl record... / boy record...) | Button pops up Girl / Boy / Cancel; box "Type in a filename for this child..."; then **"A file with this name already exists. Do you want to overwrite it?" even for a new name** (every time, 4 names). No cancels; Yes makes NAME.chl the current record, nothing on disk until Save | e3-chl-blank0, e3-chl-blank1 | tried |
| Pattern button with an empty record | "Incomplete measurements": "Top Measurements are incomplete. Would you like to complete them now?" No: nothing opens (Yes not tried) | e3-chl-blank2, e3-chl-blank3 | tried |
| Load Measurements / File > Load measurements... | "Select a file.", type "Your saved measurements" (`*.chl`). No confirmation message | w31-chl-reload, e3-chl-loadmsg2 | tried |
| Load with unsaved changes | "Unsaved measurements.": "The current measurements are not saved. Do you want to save them with the current name before continuing?" Yes / No (No continues) | e3-chl-load-unsaved | tried |
| Use a standard size / File > Load standard size... | "Select a standard size. Numbers refer to height in inches.", `*.std`: BOY48,50,53,57,60,62,64,66; GIRL48,50,53,55,57,60; LITTLE36,39,41,43,45. Loaded boy53.std: box shows "Boy" | e3-chl-std, e3-chl-std-loaded | tried |
| Save Measurements | Silent. On a standard size it writes NAME.CHL beside it (BOY53.CHL, byte-identical to BOY53.STD); the window goes on showing BOY53.STD | e3-chl-std-saved | tried |
| Save with a different name | File box; an existing name asks "A file with this name already exists. Do you want to overwrite it?"; No returns to the main window (does not ask for another name) | e3-chl-saveas-exist, w31-chl-saveas | tried |
| File > Print Measurements | "Print To File" (printer is on FILE:), 1 page "Measurements of: CHL-A.CHL Sex: G", 17 labelled values. Saved: testdata/print/chl-measurements.ps | | tried |
| File > Print Setup... | Windows "Print Setup" box (printer, orientation, paper size and source, Options...) | e3-chl-printsetup | seen |
| File > Exit (Ctrl+X in menu) | First "Ordering info": "Personal Patterns for Children- $129. To order call Water Fountain Software at 212-929-6204. ... 13 E. 17 St. 3rd fl. NY NY 10003. Add $5 for S&H." With unsaved changes then "You have unsaved measurements. Quit anyway?" Yes / No. Ctrl+X itself not pressed | e3-chl-exit-unsaved, e3-chl-exit2 | tried (menu) |

### Measurements, options, help

| Item | Done / what happened | Shot | Status |
|---|---|---|---|
| Edit Top ("Children's Top Measurements") | Tab order: Height, Chest/bust, Waist, Across Back, Neck, Shoulder, Scye Depth, Neck to Waist. Picture and hint per field (hint opens with a stale "Taken around the fullest part of the seat."); "Measure on back"; strip "1/8 = .125 ..." | e3-chl-pref-top | tried |
| Edit Bottom ("Children's Skirt and Pants") | Hip/Seat, Waist to hip, Body rise, Trouser bottom, Skirt length, Inside Leg, Waist To Knee, Waist (same value as top Waist). **Tab goes Inside Leg > Waist > OK > Cancel > Waist To Knee.** Same box for boys | e3/m-chl-* | tried |
| Edit Sleeve ("Sleeve measurements") | Sleeve Length ("From the shoulder edge to the wrist. (bent arm)"), Wrist circumference. Stored as "Overarm Length" in the file | e3-chl-bias-no | tried |
| Saved values reopen | chl-a, chl-asho, chl-boy, chl-cm: all three boxes identical after restart | testdata/screen/chl-*.png | **tried, pass** |
| Measurements > Print Measurement Form... | 1 page, the same labels with blank values (testdata/print/chl-measurement-form.ps) | | tried |
| Measurements > Print Bias Binding... | "Print bias binding?" Yes: no print box, nothing printed, and **the program freezes** (no button or menu responds; restart) 2 of 2 times. No closes the question (checked: Sleeve box opens after) | e3-chl-bias-hang2 | tried |
| Options > Switch to Metric / Inches | "Use metric (centimeters)?" / "Use inches?" Yes / No; boxes show "Metric - centimeters.". Does not write CHILDREN.CFG, so lasts for the session. Typing 120 (cm) as Height stored 47.243999 and the other top values drifted by ~0.0002 | | tried |
| Options > Preferences | Seam Allowance (0.625); Unit of measure Use Inches / Use Metric; Pattern viewing scale, list 5-29 % (14); tick "Show 'Measurements Loaded Successfully' message after loading measurements."; OK / Cancel. OK with 0.500, Metric, 20 % wrote CHILDREN.CFG and all three were in force after restart. **The tick did not stick** (unticked on reopening, no message on load; 2 of 2) | e3-chl-pref-changed, e3-chl-pref-after, e3-chl-pref-again | tried |
| Help > Contents, About | "Contents for Personal Patterns for Children 2.0"; About as above | | tried (opened) |

### Pattern windows

Titles: "Select Styles -- Measurements of NAME" (Dresses, Pants and Skirts, Slopers), "Shirt
design" then "T-Shirts - ..." (Shirts). `-` / `+` zoom the preview. No greyed styles.

| Item | Done / what happened | Shot | Status |
|---|---|---|---|
| Dresses | Shift, Torso, V-Neck, Umpire strap, Ruffle, Bow flair, Overall dress, Jumper, Princess Line. View: Show front / back / sleeve pattern (sleeve only Torso, V-Neck, Ruffle, Princess Line). All drew; Umpire strap and Overall dress previews look alike front and back | e3-chl-d1..d9, -back | tried |
| Dress print box ("Pattern Printing") | Shift: Print all pattern pieces, Front, Back, Front Facing, Back Facing, Bows. Torso: Front, Back, Sleeve, Collar, WaistBand. Seam allowance 0.625, Scale 100 %, Cancel. Print button does nothing / greyed in the demo | e3-chl-dpr1..4 | tried (no printing in demo) |
| Shirts | Style groups Round collar blouse, Dress blouse, T-Shirt, Turtle Neck, Tank Top; front / back / sleeve. Blouses: no collar or pocket choice, Closure None (dress blouse sleeve has a cuff). T-Shirt: Convertible collar, Round collar (default), Crew Neck, V neck; Pocket None; Closure Placket / None (Placket greyed with V neck, selectable with Round collar). Turtle Neck: Closure Zipper / None. Tank Top: Chest pocket / None; its "sleeve" view shows the front. Title turns into "T-Shirts - Crew neck" after Crew Neck and stays so for other styles | e3-chl-t-*, e3-chl-t-zip2, e3-chl-t-placket2 | tried |
| Shirts "V-line" tick (in resources) | never appeared | | open (not forced) |
| Shirt print box | Print all; Front, Back, Sleeve, Other; Pockets and Collar greyed for T-Shirt; Print greyed | e3-chl-sprint | tried |
| Pants and Skirts | Basic Skirt, Denim Skirt, Circular Skirt, Shorts, Elastic Pants, Overalls; front / back. All drew (Denim "Cut 4", Circular "Cut 2") | e3-chl-p1..p6, -back | tried |
| Skirt print box | Basic skirt: Print all, Front, Back, Pocket; Print does nothing | e3-chl-pprint2 | tried (Basic Skirt only) |
| Slopers ("Slopers - (Basic patterns)") | Front / Back Bodice, Front / Back Overgarment, Front / Back Skirt, Front / Back Trousers, Sleeve, Overgarment Sleeve: all draw; "Scale to print" (help: 1-100). **Overgarment Sleeve's radio dot stays filled** after picking another; the preview and print follow the new one | e3-chl-sl1..sl10, sl10b | tried |
| Print, Back Bodice | "Print sloper": "Print currently showing pattern at scale: 100%" Yes, then "The demo only prints the front bodice pattern." | e3-chl-backprint | tried |
| Print, Front Bodice | same question, Yes, "Print To File". 100 %: 2 Letter pages ("Basic front bodice - Scale: 100%", record name, date and time, "Page n", "Cut Paper Here"); 50 %: 1 page. Outline and dart only, no seam allowance line | e3-chl-fbprint; testdata/print/chl-front-bodice*.ps | **tried** |
| DXF | no DXF control in any Children menu, window or print box, nor in resources | | tried |
| `.chl` format, reader | notes/format.md, notes/tools/wfsread.py | | done |
