# My Pattern Designer 1.05 (demo): what there is to explore

## Sizes and suggested split
| group | size | suggested agent |
|---|---|---|
| A File, printing, layout, settings | medium-large | 1 (with H) |
| B Measurements (Size menu) | large | 2 |
| C Catalog | very large, repetitive | 3 (with G) |
| D Options, part 1 (incl. necklines) | large | 4 |
| E Options, part 2 | medium | 5 |
| F Files and formats | medium | after 1 and 2 |
| G Toolbar, search, side panel | small-medium | with 3 |
| H Help | medium, mostly reading | with 1 |

The workshop rule is one emulator per job, so run the agents one after another. Each should copy `WORK/vm/`
(overlay plus `base.qcow2`) into its own WORK folder. Setup and traps: `how-to.md`.

Marks: **tried** = opened or used on screen; **from help** = known only from the manual, help or page source;
**open** = listed, not looked at. "Tried" for a dialog means it was opened, not that its controls were exercised.
Screenshots are in `~/work/my-pattern-designer/shots/`; contact sheets: `opt00/01.png`, `tool00.png`,
`misc00.png`, `pv00.png`, `menus00.png`.

## The program
- My Pattern Designer (demo), **version 1.05**, drafting engine 6.19 (Help > About, `misc00.png`). Released October 2006.
- "Designed by Kaaren Hoback, Robert Clardy, and Greg Hightower. Programmed by Robert Clardy and Greg Hightower.
  Web services by Craig Clayton." Copyright 2005/2006 My Pattern Designer, LLC. The manual adds: distributed by
  Livingsoft Northwest under license.

## Demo limits seen
- File menu: Load Pattern, Import Pattern, **Save Pattern greyed** (`m-file3.png`). They stay greyed with a fit test pattern.
  Export Pattern and Complete Chart are hidden.
- **Print** is enabled for the Fit Test garments only (`91-print.png`). For a catalog preview the printer icon says
  "Printing is not enabled for garments you are previewing."
- **Measurement sets save and reopen** (checked after a full restart: `84-load.png`, `85.png`).
- Splash at start ("When you purchase any MPD products, use the File menu - Settings option to activate them.").
- No time limit or expiry seen with the guest clock at 2007-01-15; other dates not tried. No key was entered or made.

## A. File, printing, layout, settings
- tried: File menu; Print on a fit test pattern > "Ready To Print" (page grid; Print Selected Page(s), Select All,
  Clear All, Next Pattern Piece, Sewing Instructions, Done Printing)
- tried: Page Setup: "Before you can print, you need to install a printer." (`v-00.png`)
- tried: Fabric Layout dialog (Show current pattern, Lock current pattern, Clear all patterns, Done)
- tried: Settings (inches fractions/decimals, cm; scroll bars; print by columns; colour; dark lines; never show seam
  allowances; long file names; large dpi; Dress Shop directory; Automatic Activate or Restore; "Click here" for codes)
- tried: Preview MPD-Pro ("My Pattern Designer Pro Preview", `v-01.png`)
- tried: Quit (asks, then does nothing under IE; Alt+F4 closes)
- open: New (used to reset; not studied); the two activation screens (do not enter keys); Ready To Print buttons;
  the layout tool itself (from help: drag, rotate 45, copy, flip, delete, zoom, shortest length, width, fold, nap, plaid)
- open: add a printer in Windows (for example a PostScript driver to FILE:) and print a fit test pattern. That may be
  the demo's only vector output. Not tried.

## B. Measurements (Size menu)
- tried: Standard Sizes (body shape, upper/lower size, tall/standard/petite, plus/standard/slim, Clear, name, Help,
  Save, Done, Advanced >>)
- tried: Measurement Wizard (height, bust, waist, hip, inseam; Advanced greyed until filled)
- tried: Fit Test Patterns (Casual Blouse drafted; Pants, Torso, Bodice radios open; men's: Pants and Shirt from source)
- tried: Load Measurements (standard Open box, `*.mea`); save as `.mea`
- open: Advanced >> (the full chart), Import Measurements (from Dress Shop), Complete Chart (Pro preview),
  other body shapes, the value checks (from source: no commas, colons, hyphens or feet marks; warns over 100)
- from help: 62 measurements, how to take them, common mistakes

## C. Catalog
- tried: Women's > Blouses drafts "#11 Blouse ... Preview Group #11". Women's list in the demo: Blouses, Skirts, Pants,
  Dresses, Waisted Dresses, Jumpers, Waisted Jumpers, Outerwear.
- open: Men's, Girl's, Boy's; every other garment type and its sub-menus
- from help (page source; some may be hidden or "being released soon"):
  - garments: also Jumpsuits, Lingerie, Loungewear, Activewear; male Shirts, Pants, Jumpsuits, Loungewear, Outerwear, Activewear
  - style lines: drawstring/elastic, darted waist, pleated, princess, yoke, gored, wrap, knit, darted, undarted,
    shoulder or armhole princess, side panel, empire
  - fit: stretch, slim, dress, unfitted, one-seam, culottes. Leg: standard, flared, bell, tapered, boot cut
  - waist: high, natural, low-rise, hip-hugger; empire, drop, vee. Skirt: straight, A-line, flared, pegged, slinky,
    trumpet, gathered, tiered, circle. Hem: flat, slanted, vee, hanky, raised, weskit, cropped
  - sleeve type: sleeveless, set-in, raglan, built-in, two-piece, billowy, flaring. Neck type: standard, casual, high,
    wide, bare shoulder, halter, wrap, shawl/lapel, asymmetric, cowl, tank, bib
  - jacket: cropped, indoor, outdoor, tailored, coat, vest, tunic. Closure: wrap, double/single breasted, centre, open

## D. Options, part 1 (all tried on the default Fitted Shirt, `opt00.png`)
- tried: Pattern Settings (seam, centre seam, hem, sleeve hem, placket, facing, casing widths)
- tried: Length (Hip, Ab+2in, Ab, Waist, added length). open: the length lists of other garments
  (from source: floor to micro-mini; thigh to empire; pants full to shorty)
- tried: Sleeve (type straight/darted/gathered/shirtmaker; length; cuff; shape fields)
- tried: Neckline and Collar (Jewel, Vee, Square, Scoop, Sweetheart, Inverted Sweetheart; collar list; 8 size fields)
- open: every control's effect; the other neck families (from source: crew, polo, henley, peasant, sailor, funnel,
  turtleneck, mandarin, boat, cami, halter, wrap, shawl and lapels, cowl, tank, bib)
- open: other sleeve families (raglan, dolman, kimono, batwing, two-piece, lantern, bishop, full, bell, circle)

## E. Options, part 2 (`opt00/01.png`)
- tried: Closure (front/back buttons and zippers, short plackets, Advanced >>)
- tried: Darts and Pleats (waist, side bust, shoulder, centre-back darts, Advanced >>)
- tried: Princess Line; Fit or Ease (standard/semi-fitted; bust, ab, hip, bicep +0 to +3%; Advanced >>)
- tried: Shaping and Finish (hemlines); Vents and Inserts; Extras (pockets, flaps, hood, belt, inseam pocket, belt loops)
- tried: Options Summary (comments box, Print Summary)
- open: Yoke (nothing opened on the shirt; try other garments); all Advanced pages; Crotch tool (`CatCrotchTool.htm`)

## F. Files and formats
- tried: `.mea` "My Pattern Designer Measurement Files": one text line `Records=name:v:v:...:date:...:` in inches,
  colon separated. `/` in a name is stored as `_`.
- tried: `MPDSettings.txt` (key=value, CRLF), `MPDMeasurements.mea` (current set: UserLogin, UserPassword, Records)
- from help: `.pat` "Saved Pattern File": one text line `Pattern=sloper:0.625:0:1:...` (design choices, not geometry).
  95 ship in `mypatterns/`. Also `MPDAlias.txt`, `myfabrics/`.
- from help (source, not tried): a Fit Test radio loads `MyPatterns/Fit Test Garments/<name>.pat` by path, and a loaded
  pattern that is not owned is shown "to preview". Swapping a test `.pat` in under one of those names would be a way round the
  demo's greyed Load: not attempted, and deliberately left alone (see `review.md`).
- from help: no DXF/HPGL or other export in this version's menus (Export Pattern is for Dress Shop builds).

## G. Toolbar, search, side panel (`tool00.png`)
- tried (by clicking the icon, which steps to the next value): scale, grid, measure lines, sloper, view side, search type
- open: the drop-down arrows (from source: scale Fit/25/50/100; grid off/on; measurements off/lines/lines and values;
  sloper off/unadjusted/foundation/zero ease; view right/left/both; search number/name/description/directions)
- open: search box and Go; tabs Show All Pieces, Front, Back, Sleeve, Collar, Facings, Extras; side panel Revise,
  face/body and solid/fabric buttons, legend, model picture, mouse on the drawing

## H. Help menu
- tried: Directions and Articles (directions for the current pattern, article list with glossaries, Print);
  What Do I Own? (empty in the demo); About
- open: User Manual; View Intro Demo (needs `original/MPD_Demo.exe` as `help/Demo.exe`; copied in, not run)
- open: Web Site, Discussion Board, Help Central, Sewing Links, Problem Report (from source: all ask for the Internet)
- from help: 89 help pages (text copies in `WORK/help/pages/`), manuals `../downloads/*.pdf`

---
# Explore stage A, B, F, H (2026-12-28, second agent)

Screenshots named A.., B.., F.., H.. are in `~/work/my-pattern-designer/shots/`.
Set-up added for this stage: printer "Apple Color LW 12/660 PS" (built into Windows 98) on port FILE:, and a blank
1.44 MB image in drive A: to print to and copy files out (`~/work/my-pattern-designer/out/a/*.img`).

## B: Size menu (Standard Sizes, Measurement Wizard, Fit Test Patterns, Load Measurements, Import Measurements)
### Measurement Wizard (tried; B02..B15)
- Text: "From 5 standard measurements, we'll fill in the rest. All values in inches." "Select Body Shape"
  (Select size chart / Misses' / Women's / Men's). "Enter basic values and press Enter": Height, Bust, Waist, Hip,
  Inseam. "To remove your measurements and start again, press [Clear]". "Measurement Set Name". Buttons Help,
  Save, Done, Advanced >> (greyed until the five are filled).
- Entered 66/37/29/39/30, Enter: the name box became "Misses' Size 10 / 12" and the pattern behind redrew (B04).
- Advanced >> (B05): Torso (Center Length Front, Across Shoulder Front, Across Shoulder Back, Bust Depth, Bra Band
  Size, Bra Cup, Abdomen), "Add Front to Back Split" (Bust/Waist/Hips radios Front 6% 3% 0 3% 6% Back), Arm (Shoulder
  Drop, Shoulder Length, Shoulder to Wrist, Bicep, Front/Back Armhole Depth), Leg (Mid Thigh, Floor to Waist Side/
  Front/Back, Crotch Length Front/Back, Crotch Extension Front/Back). Buttons Help, Print, Save, Done, << Simple.
  For 66/37/29/39/30 it showed CLF 14 5/8, ASF 13 3/4, ASB 14 11/16, Bust Depth 9 9/16, Abdomen 36 1/8, Shoulder
  Drop 1 7/8, Shoulder Length 4 13/16, Shoulder to Wrist 24 7/8, Bicep 11 5/16, armholes 5 and 6, Mid Thigh
  22 15/16, Floor to Waist 41 3/16 (x3), Crotch 13 and 16 1/4, Ext 2 1/8 and 3 7/8.
- Print on the chart (tried): the Internet Explorer Print box; prints the screen frame as a web page with header
  "Fashion Designer / Page 1 of 1" and the file URL as footer. On Letter portrait the right column is cut off.
- Save (tried): box "Saving file NAME" OK/Cancel > Windows Save As (type "My Pattern Designer Measurement Files
  (*.mea)", folder MyMeasurements). **The file name chosen there becomes the set's name** (typed "Set A Arm 26" as
  file name while the set was "Test Set A": name box and pattern banner changed to "Set A Arm 26").
- Done (tried): pattern banner reads "Custom designed using the / NAME measurement set / Reference pattern is sloper
  with no adjustments".

## F: files (see notes/format.md)
- .mea format is documented by the program's own page source (CatSizeChart.htm "UserMeas Table", Catalog.htm
  updateMeasurements): 114 colon-separated fields; the record name is replaced by the file name on save.

## A: printing with a PostScript printer (tried, B22..)
- File > Print... on a Fit Test garment opens the "Ready To Print" panel: a page grid (columns A.., rows 1..; "Left
  Click to View", "Right Click to Select", "Blue pages will print"), [Print Selected Page(s)], [Select All],
  [Clear All], [Next Pattern Piece], [Sewing Instructions], [Done Printing]. The scale button changes to 25% and the
  piece is shown with its print labels and dimensions.
- Print Selected Page(s) > Windows Print box > printer to FILE: asks a file name ("Print To File", *.prn). Real vector
  PostScript: coloured line segments and text; the page carries set name, "Total fabric width/height", neckline,
  "Scale = 25%", "Using My Pattern Designer Demo build 1.05 © 2005/2006 ...", day, date and time (B24).
- Next Pattern Piece steps Front Left > Back Left > Sleeve (B25, B26). The sleeve page lists cap height/width/ease,
  armhole and sleevecap lengths, hand circumference, bottom width, bicep and hand ease.
- After Done Printing the Casual Blouse shows as "#11 Blouse, Front Left" / "Group #11: Women's Blouses" (B27).

### Ready To Print controls (tried, B31..B39)
- Scale arrow while printing: "Scale: Show 25% / Show 50% / Show 100%". At 100% the grid grows (Casual Blouse sleeve
  A-C x 1-3; #11 Blouse front A-B x 1-4), pages are unselected (yellow) and Print Selected Page(s) is greyed.
- Right click a grid square selects it (blue) and shows it; left click only shows it. Select All / Clear All work.
- Full-size pages carry numbered registration circles and "Page A1 / set name / garment, piece". On the sleeve the
  label reads "Casual Blouse Sloper, Back Left / Sleeve" (program's own wording).
- Sewing Instructions (B39): article "How To: Construct the Casual Blouse Fit Garment by Kaaren Hoback", with
  "Select an Article to View", GoBack, Print, Done.

### Options on a fit test (tried, B40..B56)
- Only Pattern Settings and Options Summary are enabled; all other Options entries are grey.
- "General Pattern Settings / Values in inches": Seam Allowance, Center Seam Allowance, Hem Width, Sleeve Hem,
  Placket Width, Facings Width, Width of Casings; Show It, Defaults, Done. The blouse fit test had 5/8, 0, 5/8, 5/8,
  1 1/4, 2, 1. **Defaults** sets 5/8, 0, 1, 1, 3/4, 2, 1 (not the fit test's own values). Seam 1 redrew the outline.

### Settings effects (tried, B57..B68)
- "Show patterns in color" off: all lines and text on screen and print become grey.
- "Use centimeters": print dimensions read "11.43 cm." / "8.36 cm." (inches: 4.50" / 3.29").
- "Make pattern lines dark and bold": thick lines.
- "Never show seam allowances": the outer (cutting) line disappears; stitching lines remain.
- "Print by columns, not rows": changes the order pages are printed (see testdata prow/pcol).

### Printing traps (seen once)
- Printing to FILE: on a floppy that had been swapped while Windows was running failed with "Cannot read drive a:.
  Make sure that the drive door is closed and that the disk is formatted and free of errors."; cancelling then gave
  "Printing Error returned from StartDoc (err #63)." (an emulator effect, not the program). Print to C: instead.

## B: more measurement tests (tried, C02..D11, after a restart)
- The current set survives a restart (banner still "Test Set A"; it is kept in Desktop\MPDMeasurements.mea). Scale
  goes back to Auto. The wizard opened on a loaded set shows its five basic values and name (C02).
- Changing a wizard basic value (bust 37 > 39, Enter) renames the set to "Misses' Size 12 with adjustments" (C03).
- With "Use centimeters": "From 5 standard measurements, we'll fill in the rest. All values in cm.." (sic), values
  167.64 / 93.98 / 73.66 / 99.06 / 76.2 (C05). Saving then writes the same bytes as in inches (values stored in inches).
- Name `Odd & 'Name' (2) #50% a-b, c` is accepted and saved (commas and hyphens too). The pattern banner shows the
  "&" as an underline ("Odd _'Name' ...") (C07, C09).
- Standard Sizes (D01..D06): "Find the standard sizes you think best fit you. All values in inches." Body shapes:
  Misses', Women's, Men's, Girl's, Boy's (list starts "Select size chart"). Misses': Upper Body Size / Lower Body
  Size (10, 12, 14 ... 30 and more), Height Tall/Standard/Petite, Fullness Plus/Standard/Slim; name becomes e.g.
  "Misses' Size 16 / 12 with adjustments". Men's: Chest Size / Waist Size ("--" until chosen), Height
  Tall/Standard/Short. Buttons Help, Save, Done, Advanced >> (grey until a size is chosen).
- [Clear] then [Save]: "You have not selected any measurements, please select a standard size before you save."
- Wizard, Men's: fields are Height, Chest, Waist, Hip, Inseam. 70/40/34/40/32 gave "Men's Size 39 / 34" (D10).
- Input checks (D08, D09): "Bad entry. No commas, please." and "Bad entry. The number you entered is over a hundred.
  Please check your numbers." (the over-100 value is still used).
- Fit Test Patterns offers the same four radios with a men's set loaded (D11; choices not drafted with it).

## A: printing the other fit test garments (tried, D12..D17)
- Pants Sloper front at 25% needs 2 pages (A1, A2); "Full length"; 2.13" crotch extension; fabric 17" x 43".
- Torso Sloper front: 2 pages at 25%, "Micromini length" (program's wording), fabric 12" x 36"; a long straight red
  line runs from the side dart down past the hem, on screen and on paper.
- Bodice Sloper front: 1 page, fabric 12" x 20".
- When more than one page is needed, pages start unselected and Print Selected Page(s) is grey.

## Trap: Windows 98 runs out of resources
- After about 20 printouts and redraws in one session (about an hour), the program stopped redrawing, a hidden box said
  "Printing Error returned from StartDoc (err #87)." and Start > Run said "There are not enough system resources
  available to run this program." Restarting Windows cured it. Seen once.

## Later in the same stage (screenshots E-*, F01..F36, H-*)
### Reopen after a full restart (tried)
- Size > Load Measurements, path, Open, then Wizard > Advanced: all six saved sets came back with their name and
  values (pictures in testdata/pictures/reopen-*.png). Done gave no save prompt.

### File menu (tried)
- File > New: reloads to the start screen (splash "My Pattern Designer Demo / Version 1.05 / Be sure to read section 1
  of the User Manaul "Getting Started". / When you purchase any MPD products, use the File menu - Settings option to
  activate them. / (Select from a menu or click here to clear this.)" [sic "Manaul"]); measurements are kept (F26).
- Load Pattern, Import Pattern, Save Pattern: greyed. Print... is greyed on the start pattern, enabled on a fit test.
- Page Setup (F01): Windows box: paper Size (US Letter), Source, Portrait/Landscape, margins 0.5/0.5/0.75/0.75 in,
  Printer... . Not changed.
- Quit (F34): "Are you sure you wish to quit?"; after OK the program was still on screen 90 s later (open: may be an
  emulator redraw matter). Start > Shut Down then worked.

### Fabric Layout (tried in part, F02..F12)
- Box: [Show current pattern] "(Add the current pattern to the fabric tool display)", [Lock current pattern] "(Retain
  this pattern so other patterns can be displayed with it)", [Clear all patterns] "(Remove any patterns that were
  locked)", [Done].
- Show opens "Yardage Calculator": Bolt Width 45 in [Update]; Shortest Length in/yd; [Calculate Shortest Length];
  Fold Options Flat/Folded (Folded); Constraints Nap, Bias; Grid None, Stripes, Plaid, Pattern, Border, 2 Borders with
  Width/Height [Update]; buttons Rotate, Copy, Flip, Delete, Zoom In, Zoom Out, Print, Exit.
- Start pattern, 45 in folded: 46.33 in / 1.287 yd. Click a piece to select it (red). Each Rotate turns 45 degrees.
  Copy adds a second piece, Delete removes it. Flat + Plaid 3 x 3 drew a check and gave 39.67 in / 1.102 yd (both
  changed at once). Print gives a bitmap.
- Not tried: Lock, Clear all, dragging, Zoom, another bolt width, Nap, Bias, the other grids. (open)

### Preview MPD-Pro (tried, F13..F18)
- Splash "My Pattern Designer Pro Preview"; File menu gets "End Preview"; Size menu gets "Complete Chart".
- "Complete Measurement Chart" (F16, F17): Measurements Name, Body Type (Woman), "Last Updated : January 15 of 2007",
  "Help on Measurements"; columns Upper Torso, Lower Torso, Leg, then Arm Measurements; [Clear / New] "To remove your
  measurements and start again, press"; Help, Print, Load, Save, Draft, Done. All labels are in F16/F17 and match the
  .mea fields. Values not edited.

### Size > Import Measurements (tried, F18/F19): TRAP
- "This will import Dress Shop measurements to My Pattern Designer. If your Dress Shop is not at c:\Program
  Files\Livingsoft\DressShop\ then use the File->Settings dialog to set the correct path to Dress Shop. Continue?"
  then "Done! Use Load Measurements to see your measurement choices." With no Dress Shop installed it still says Done,
  **rewrites the current set's file with the record twice** and turns on Complete Chart in the Size menu (compChart=1).

### Settings (tried, F27..F32)
- Title "My Pattern Designer Demo Settings"; radios fractions/decimals/cm; boxes Enable scroll bars, Print by columns
  not rows, Show patterns in color, Make pattern lines dark and bold, Never show seam allowances, Use long descriptive
  file names, Display is set to large scale dpi; "Your Dress Shop directory is :"; "(These settings may be changed at
  any time using the File menu, Settings option)"; Close.
- Decimals: wizard shows 3 places (14.625, 1.886). Scroll bars: appear on the main view. Close reloads the program.
- Long file names and large dpi: ticked, no difference noticed in the Save confirm box or screen. (open)
- "Click here." (manual codes) opens "Activate": "Enter Keycode:" two boxes, [Submit], [Restore] ("restore your
  patterns from your existing activations code configuration file"), Close. Viewed only, nothing entered.
  [Automatic Activate or Restore] not pressed.

### H: Help menu
- Order: User Manual, Directions and Articles, View Intro Demo, Web Site, Discussion Board, Help Central, Sewing
  Links, Problem Report, What Do I Own?, About.
- User Manual (tried): IE "File Download" box for MPD.pdf from ...\MPD\help (no PDF reader in the guest). The PDF is
  51 pages: `~/work/my-pattern-designer/xfer/MPD/help/MPD.pdf`, text already in
  `.../help/shipped/MPD-shipped.txt` (use it for the guide; chapters: Getting Started, Measurements, Printing,
  Constructing patterns, Pattern Diagrams, Layout Tool, Marking and Measuring, Common Measuring Mistakes, Fit Test
  Garments, License, Index).
- Directions and Articles (tried): "Directions for Pattern #" with links, list "Select an Article to View" (glossaries,
  preparation, fit test construction, about 60 technique topics), GoBack, Print, Done.
- View Intro Demo (tried): only the Settings box appeared (from source: runs the tutorial, then opens Settings).
- Web Site (tried): "This option requires an active Internet connection. Continue?" (cancelled). Discussion Board,
  Help Central, Sewing Links: same box (from source). URLs (source): www.MyPatternDesigner.com,
  LivingsoftNW.groupee.net/eve, .../MPD/MPDhelp.htm, .../MPD/MPDlinks.htm.
- Problem Report (tried): same box, then a movable local form: name, E-mail, description; Send, Clear, Cancel.
  Not sent (no network).
- What Do I Own? (tried): empty list; "(Click a pattern id number to draft it or click on this window to close it. You
  can get this list back using Help-What Do I Own)".
- About (tried): "My Pattern Designer Demo / Version 1.05 / Drafting Engine version 6.19 / Computer Generated Clothing
  Patterns for Women, Men, Girls and Boys / Designed by Kaaren Hoback, Robert Clardy, and Greg Hightower / Programmed
  by Robert Clardy and Greg Hightower / Web services by Craig Clayton / Copyright (c) 2005/2006 by My Pattern Designer,
  LLC."

---
# Explore stage C, G (2026-12-29, third agent)

Screenshots C.., G.. in `~/work/my-pattern-designer/shots/`. Full menu lists: `catalog.md`.

## C: Catalog
- Catalog menu (tried, C01): "Women's", "Men's", "Girl's", "Boy's".
- A body type opens "Select Garment Type" beside it; each pick drafts at once and opens the next list to the right
  ("Select Style Line", "Select Neck Type" ...). The default item is shaded. A red X closes a list. The lists vanish
  a few seconds after the pointer leaves them; the [Revise] button in the left panel brings them all back (C15, C19).
- Left panel: "Preview Group #112" while choices remain, "Preview Pattern #112123" when the last list is picked,
  then the name, e.g. "Women's Darted Blouse with Standard Neckline, Set-In Sleeve and Vee Hemline" (C07). The number
  is one digit/letter per choice. Bottom of the drawing: "Pattern #112123: Women's Darted Blouse" / "Group #11: ...".
- Note box by the lists: "NOTE: Patterns for all Blouses include options for length, closure, pockets, darts, finish,
  necklines and collars." (Skirts: "... length, closure, pockets, darts, finish, and waistbands.")
- Picking a neck or sleeve type shows a box "Standard Necklines include: Jewel Vee Square Scoop Sweetheart",
  "Set-In Sleeves include: Straight Darted Gathered Shirtmaker" (C05, C06).
- Women's Blouses > Darted > Standard Neckline > Set-In Sleeve > Vee Hemline drafted #112123 (tried, C02w-C07).
- Women's Skirts > Fitted Waist > Straight > High Waist > Vee Hemline drafted #122113 (tried, C10-C20). Skirt
  drawing carries "TIP: Abd and Hip ease may not be sufficient for your spread ease needs when seated. Please adjust
  as needed." (seen on several screens).
- Women's Pants > Slim Fit > Pleated > Flared Leg > Low-Rise drafted #132323 "Women's Slim Fit Pants with Pleated,
  Flared Leg and Low-Rise" (tried, C21-C27). Same ease TIP as on skirts. Note box: "... for length, closure,
  pockets, darts, finish, waistbands and yokes."
- Women's Dresses > Darted > Standard > Set-In > A-Line > Flat drafted #1421221 "Women's Darted Dress with Standard
  Neckline, Set-In Sleeve, A-Line Skirt and Flat Hemline" (tried, D1-D6, wd_6).
- Greyed choices (tried): after Dresses > Shoulder Princess, Neck Type shows Wide, Halter, Wrap or Surplice,
  Asymmetric, Cowl and Tank grey (cannot be picked) (C30-dress-princess.png, first panel).
- Women's Waisted Dresses > Darted > Standard > Set-In > Natural Waist > A-Line > Slanted drafted #15212322
  (tried, wwd_1..7). The view switched itself to "Both" sides for the slanted hem. Its Options > Closure box is titled
  "Blouse Closure / Waist Treatment" (seen by accident, shot t).

## G: piece tabs under the search box (tried on waisted dress #15212322, Gt_1..Gt_9)
- Tabs: "Show All Pieces", "Top Front", "Top Back", "Front", "Back", "Sleeve", "Collar", "Facings", "Extras"; the
  active one is green. Clicking shows that piece alone, enlarged to fill the window (grid squares rescale).
- One-piece garments have Front, Back instead of Top Front/Top Back/Front/Back (blouse: Show All Pieces, Front, Back,
  Sleeve, Collar, Facings, Extras). Skirts and pants: Show All Pieces, Front, Back, Extras (seen C13, C21).
- A single-piece view adds dimensions and labels not in Show All: "Measurements (dashed cyan lines)", "Measurements
  plus ease (violet lines)", "[gridlines are 1 inch apart]", line names (Front High Bust, Front Bust, Front Under
  Bust, Front Waist), neck depth/width figures (4.50" / 3.29"), grain arrows, "#15212322 Waisted Dress, Front",
  "Standard Fit Pattern", "Using My Pattern Designer Demo build 1.05 (c) 2005/2006 ..." (Gt_1).
- Sleeve view lists: Sleeve cap height, width, Resultant Cap Ease, Front/Back Armhole Length and sleevecap length,
  Front/Back Armhole Depth, Hand circumference, BottomWidth; "Gather or pleat sleeve into cuff" (Gt_5).
- Collar view: "Basic Collar", "Under Collar / Grain on bias", "Interfacing", each "Align pin with shoulder line."
  Facings view: "Front facing", "Back Neck", "Front Neck" (Gt_6, Gt_7).
- Extras with none chosen: "No extras selected." (Gt_8).

## G: scale control and mouse on the drawing (tried, Gz, Gz_100, Gz_50, Gm1..Gm4)
- Scale arrow opens "Scale:" list with a red X: "Fit to screen", "Show 25%", "Show 50%", "Show 100%" (Gz). The icon
  label reads Auto, 25%, 50% or 100%. At 50%/100% the drawing runs off the window with no scroll bars (Settings >
  "Enable scroll bars" adds them, see B68).
- Left click, left drag, right click on the drawing and arrow keys did nothing: no panning, picking or menu (Gm1..4).

## G: grid and measurement controls (tried, Gg, Gg_off, Gme, Gme_off, Gme_lines, Gme_val)
- Grid arrow: "Grid:" "Grid Off" / "Grid On". Off removes the 1 inch squares (and the "[gridlines are 1 inch apart]"
  line); icon reads On/Off.
- Measurement arrow: "Measurement Display:" "Measurements Off" / "Reference Lines Only" / "Lines and Values". Off
  removes the body lines, their names and the neck figures. Lines Only (icon "On", the default) draws named lines.
  Lines and Values (icon "Meas") adds figures, e.g. "Front High Bust 17.29" + 0.458" of ease", "Front Bust 20.38" +
  0.542" of ease", "Front Under Bust 16.04" + 0.375" of ease", "Front Waist 15.38" + 0.708" of ease".

## G: reference pattern control (tried, Gsl, Gsl_off, Gsl_found, Gsl_zero)
- Arrow opens "Reference Pattern:" "Reference Off" / "Sloper w/no adjustments" / "Foundation Pattern" / "Pattern with
  zero ease". Icon letter: Off, S, F, Z. The reference outline is drawn in red over the pattern. The legend on a
  piece view reads "Reference pattern is sloper with no adjustments" (default, S), "Reference pattern is a foundation
  pattern", "Reference is current pattern with zero ease", or no such line when off.

## G: view side control (tried, Gv, Gv_r, Gv_l)
- Arrow opens "View Pattern:" "Right side" / "Left side" / "Both sides". Icon: Rt, Left, Both. Normal symmetric
  garments show one half (Left is the default); Rt/Left mirror it. With an uneven (slanted) hem the program switches
  to Both by itself, and the pieces then show full width in all three settings, the reference colour changing sides.
- Printer icon (red X) on a catalog preview (tried, Gp): box "Printing is not enabled for garments you are previewing."

## G: search (tried, Gs*)
- The words "Search by Number" left of the box are a button that steps Number > Name > Description; its arrow opens
  "Search:" "For pattern by Number" / "For pattern by Name" / "For pattern by Description" (Gs_list). The box shows
  "Enter pattern number/name/description to search for." Clicking the box clears it; Enter or [Go] searches.
- Number: 122113 drafted #122113 Women's Fitted Waist Skirt ... Vee Hemline (Gs_num). (Only this number was tried.) The blue line at the bottom shows a longer id (#1221133).
- Name: "jeans" drafted #132512 "Women's Slim Fit Pants with Yoke, Standard Leg and Natural Waist" (Gs_name). The
  name words are the alias list in catalog.md (from help\MPDAlias.txt; only "jeans" tried).
- Description: "skirt" > Fitted Waist Skirt (Gs_d3); "flared skirt" > Flared Skirt (Gs_d4); "vee dress" > Darted
  *Blouse* with Vee Hemline (Gs_desc2); "dress" > Darted Blouse (Gs_d6); "princess dress flared" (typing not checked)
  > Shoulder Princess Blouse; "flared dresses" left the flared skirt on screen (Gs_d7). An unknown word ("zebra")
  gives no message. So asking for a dress by description did not give a dress.
- "Search for directions" (a fourth type) is switched off in the page source.

## G: side panel (tried, Gsp1..Gsp4; button names are the pictures' alt text in CatIllustrate.htm)
- Model picture above the name: a drawn figure wearing the garment (C41, ms_4). For many garments only the face, or a
  fabric swatch, shows with a small red X (some art is missing from this copy).
- Buttons left to right: "Change the Face" (cycles 3 heads, blonde > red-haired), "Change the Body" (widens the
  figure in steps; not visible here), [Revise] "Change catalog menu selections" (reopens the lists), "Solid Color -
  no fabric" (cycles 10 panel/garment colours), "Use a different fabric" (went back to the fabric; fabrics come from
  myfabrics\). No legend button was found. A "Buy this pattern..." button exists in the page source only for a
  registered user.
- Women's Jumpers > Darted > A-Line > Slanted drafted #16222 "Women's Darted Jumper with A-Line Skirt and Slanted
  Hemline" (tried, j_1..4). Waisted Jumpers likewise (#17222..., then Waist Level) (tried, wj_1..5). Jumpers have no
  neck or sleeve lists.
- Women's Outerwear > Indoor Jacket > Fitted > Wrap > Lapel or Shawl > Two-Piece drafted #1b21111 "Women's Fitted
  Indoor Jacket with Wrap Closure, Lapel or Shawl Neck and Two-Piece Sleeves" (tried, o_1..6, C41). Extra tab
  "Linings"; pattern note "Insert Shoulder Pad 0.25"". Here the side panel did show a whole drawn model figure
  (so the earlier red X is only for some art).
- Men's (tried): garment types Shirts, Pants, Outerwear. Drafted #21212 "Men's Tapered Shirt with Standard Neckline
  and Set-In Sleeve" (ms_1..4) and #232111 "Men's Slim Fit Pants with Drawstring or Elastic, Standard Leg and High
  Waist" (mp_1..5). The model picture becomes a drawn man (ms_4).
- Girl's (tried, t/gs): garment types as Women's (Blouses ... Outerwear), with a red box "NOTE: The patterns in this
  category are being released soon, but are not available today. Please check again after your next update." The
  lists still open and draft previews (e.g. Group #31 "Girl's Blouses").
- Boy's (tried, bs_1..4): garment types Shirts, Pants, Outerwear; Shirts lists as Men's. Drafted #41212 "Boy's
  Tapered Shirt with Standard Neckline and Set-In Sleeve", with Sleeve Vent, Pocket and collar pieces.
- Women's Coat offers only Unfitted, Side Panel, Yoked style lines; Vest offers all six (tried, oc_2, ov_2).

## C and G: still open
- Not walked: Girl's Pants, Waisted Dresses, Jumpers, Waisted Jumpers, Outerwear; Boy's Pants and Outerwear; Vest and
  Tunic past the style list. Only a sample of combinations was drafted; greying rules between choices are only
  partly seen (the rules are in CatMain.htm, functions enableMenus / configureMenus).
- From source, hidden in the demo: Jumpsuits, Lingerie, Loungewear, Activewear; Tailored Jacket/Coat; 18 "Pro only"
  necklines (Inverted Sweetheart, Peasant, Sailor, Funnel, Wingtip Mandarin, Gathered Halter, Short/High Wrap,
  Straight/Pointed/Curved Wing, Wide Vee, Cami, Lariat, Square-Vee, Square-Scoop, Racer, T-Back); Bib neck not listed.
- Search: only one name alias (jeans) tried; "with #" prefix (from source, accepted) not tried.
- The red X closing one list was not tried (from source: closes the lists).

---
# Explore stage D, E: the Options menu (2026-12-29, fourth agent)

Screenshots D.. in `~/work/my-pattern-designer/shots/`. Full control lists per dialog: `options.md`.
Page sources with the markup stripped: `~/work/my-pattern-designer/help/optsrc/*.js`.

## Menu and dialogs: general
- Options menu (tried, D01): Pattern Settings, Length, Sleeve, Neckline and Collar, Closure / Waist Treatment, Darts and
  Pleats, Princess Line, Fit or Ease, Shaping and Finish, Yoke, Vents and Inserts, Extras, Options Summary.
- A dialog opens over the drawing and the drawing moves down below it. A change redraws 10-20 s later (emulator).
  Every dialog has Show It, Defaults, Done; changes apply at once, without Show It.
- Changing an option on the start pattern (Fitted Shirt) renames it: side panel "Preview Group #11 / Women's Blouses",
  drawing "#11 Blouse, Front Left" (D03).

## E: Yoke, on the blouse (tried, D02..D04)
- "Blouse Yoke Options", columns Front / Back: No Yoke, Mid-Armscye Yoke, Chevron, Scoop, Western, Straight Western.
  Pointing at a choice shows a small picture of that yoke at the right of the dialog (D03).
- Front = Western: front pieces split into a yoke piece with a pointed seam and a lower front (D03).
- TRAP: [Defaults] does not remove the yoke: it sets Mid-Armscye Yoke for both front and back (D04). To remove a yoke
  pick "No Yoke" in both columns.

## D: Sleeve, on the blouse (tried, D05..D09)
- "Sleeve Options": type Straight, Darted, Gathered, Shirtmaker; length No sleeve, Cap sleeves, Short sleeves, Elbow
  length, 3/4 length, Full length + "Length Adjust" 0; cuff Hem, Standard Square, Elastic, French Square, French
  Pointed, Ribbed + "Cuff Width" 2, "Button Overlap" 0; "Adjust Sleeve Shape": Cap Ease 1, Bicep Ease 15/16, Bottom
  Width 0, Hem Width 1, Vent Height 0.
- French Square cuff: the sleeve gets shorter and a cuff piece appears under it (D06). Elastic: no cuff piece, casing
  lines at the sleeve bottom, and the two cuff fields are replaced by one "Casing Size" 1 (D07).
- Short sleeves: sleeve cut off, cuff goes back to Hem by itself (D08).
- TRAP: [Defaults] gives Full length with a **Standard Square** cuff, although the shirt started with Hem (D09).

## D: Neckline and Collar, on the blouse (tried, D10..D13)
- "Settings for Standard Necklines": front neckline Jewel, Vee, Square, Scoop, Sweetheart, Inverted Sweetheart; collar
  list "Select Collar Type", No Collar, Straight Collar with Stand, Basic Collar, Peter Pan Collar, Square Mandarin,
  Rounded Mandarin (D11). Fields (Jewel + Basic Collar): Neck Opening Width 0, Front Neck Depth 0, Back Neck Depth 0,
  Back Collar Width 2, Front Collar Width 0, Front Collar Depth 0, Total Collar Length 0, Collar Stand Width 1 1/8.
- Vee: front outline becomes a V, Collar Stand Width turns 0, the collar stand piece is replaced by "Under Collar /
  Grain on bias" and "Interfacing" pieces (D12).
- Front Neck Depth typed 3 + Enter: the V became shorter. A 0 in these fields means the program's own value (D13).

## E: Closure, on the blouse (tried, D14..D17)
- "Blouse Closure Selection": Top Full Closure Options (No Closure, Full Front Button (start), Full Back Button, Full
  Front Zipper, Full Back Zipper, Full Side Zipper); Top Short Closure Options (Short Front Zipper, Short Back Zipper,
  Short Front button placket, Short Back button placket). Button "Advanced >>" / "<< Simple".
- Advanced adds a third column: Placket Width 3/4, Placket Height 5, Band Width 1 (D15).
- Short Front button placket: a placket piece appears, the front centre becomes a fold line, the Placket Width field
  goes (D16).
- TRAP: [Defaults] sets No Closure, not the Full Front Button the shirt started with (D17).

## E: Darts and Pleats, on the blouse (tried, D18..D22)
- "Dart and Pleat Options": Front Waist Dart Choices (No Waist Dart, One Waist Dart, Two Waist Darts (start)); Side Bust
  Dart Choices (Side Dart, Elegant Dart, French Dart - mid, French Dart - low; none marked at start); Back Waist Dart
  Choices (No/One/Two (start)); Back Dart Choices, tick boxes Shoulder Dart, Center Seam Dart.
- Advanced >> adds Front Dart Width (all combined) 0 and Back Dart Width (all combined) 0 (D19).
- French Dart - mid redraws the bust dart slanted from low on the side seam; Shoulder Dart adds a dart to the back
  shoulder (D20).
- TRAP: [Defaults] removed all waist darts and **the whole front half of the dialog disappeared** (front waist and side
  bust choices, and the Advanced button); only the back choices remained, also after Done and reopening (D21, D22).

## E: Princess Line, on the blouse (tried, D23..D25)
- "Princess Line Options": Front Princess Line : Shoulder to hem, Faux Princess line; Back Princess Line: Shoulder to
  hem, Faux Princess Line. Nothing marked at start. No Advanced button and no "none" choice.
- Front Shoulder to hem: the front splits into centre and side panels; a waist dart on the side panel is labelled
  "Optional dart" (D24).
- TRAP: [Defaults] switches princess seams **on** (Shoulder to hem, front and back) (D25).

## Menu differences between garments
- Catalog blouse #112123 (tried, D28): no "Princess Line" entry at all, "Yoke" greyed. (The start Fitted Shirt shows
  all 13 entries with Yoke enabled, D01.)
- Drafting a garment again by number in the search box restores all its options (tried after the traps above, D26).

## E: Shaping and Finish, on blouse #112123 (tried, D27)
- "Shaping and Finish Options", Hemline Shaping: Flat Hemline, Curved In Front Only, Curved in Front & Back, Curved to
  closure, Shirt Tail, Ribbing. Nothing marked for a catalog Vee Hemline blouse.

## E: Fit or Ease, on blouse #112123 (tried, D29..D32)
- "Blouse Fit Adjustments": Standard Fit (start), Semi-Fitted; grid OK / +1% / +2% / +3% for Bust, Ab, Hip, Bicep.
  "Advanced >>" adds boxes: Bust Ease 2 3/16, Waist Ease 1 5/16, Ab Ease 1 1/4, Hip Ease 0, Sleeve Cap Ease 1, Bicep
  Ease 15/16, tick box Shoulder Pads (off), Pad Thickness 1/4 (inches, for Test Set A, bust 37).
- Bust +3%: Bust Ease 2 3/16 -> 3 3/16 (D31).
- Semi-Fitted: Bust Ease 3 1/16, Waist Ease 2 1/16, others unchanged; the +% marks go back to OK; the drawing's label
  reads "Semi-Fitted Pattern" instead of "Standard Fit Pattern" (D32).

## E: Vents and Inserts, on blouse #112123 (tried, D33)
- "Settings for Vent or Pleat Inserts": type list (start None), "How high should it come?" From Hem (use Height), Width
  of Insert 4, Height of Insert 0; Front tick boxes Center Seam, One Third, Side Seam, Gore Seam, Princess Seam; Back:
  Center Seam, One Third, Gore Seam, Princess Seam.

## E: Extras, on blouse #112123 (tried, D34..D37)
- "Extra Pattern Pieces": six lists (chest pocket, chest pocket flap, waist pocket, waist pocket flap, hood, belt),
  tick boxes Inseam Pocket, Belt Loops; button Advanced >>.
- Advanced values (D35): Front Pocket Width 6, Front Pocket Height 10, Front Entry Width 4, Front Entry Height 5, Chest
  Pocket Width 4, Chest Pocket Ht. 4 1/2; Cargo Pocket Width 6, Cargo Pocket Ht. 7, Cargo Entry Width 4, Cargo Entry
  Height 3, Overhead Measure 30, Belt Width 2, Belt Extra Length 6.
- Square patch pocket: a "Pocket / Fold Line" piece appears (D36). Crown Dart Hood: a "Hood" piece with an "Elastic
  Casing" line appears (D37).

## E: Options Summary after changes (tried, D38)
- Title "My Pattern Designer Demo / Options Summary for the Women's Darted Blouse with Standard Neckline, Set-In Sleeve
  and Vee Hemline", "Pattern Number #112123", "Created on January 15 of 2007" (guest clock), Comments box, Print
  Summary, Done; "Summary of Modified Values" with columns Feature / Original / New: Fit Standard Fit -> Semi-fitted,
  Hood No Hood -> Rounded Hood, Pocket None -> Square patch. (The hood chosen in the list was "Crown Dart Hood"; the
  summary calls it "Rounded Hood". Seen once.) Source: ":" typed in the comments is turned into ";".

## D/E: skirt #122113, Women's Fitted Waist Straight Skirt, High Waist, Vee Hemline
- Menu (tried, D40): Sleeve, Neckline and Collar and Yoke greyed; no Princess Line entry.
- Length (tried, D41, D42): "Skirt Length Selection": Floor, Ankle, Ballerina, Midi (start), Knee, Mini, Micro-mini, Use
  Floor To Hem Amount; boxes "From Floor To Hem" 0 and "Added length (+ or - 5")" 0. Knee redraws shorter.
- Closure / Waist Treatment (tried, D43, D44): title "Skirt Closure / Waist Treatment". No Closure, Full Front Button,
  Full Front Zipper, Full Back Button, Full Back Zipper (start), Full Side Zipper, tick box Detached Skirt Fly; Front
  Waist Options: Front Fitted (no darts), One Dart, Two Darts (start); Back Waist Options: One Dart, Two Darts (start);
  tick box Waistband. Advanced: Fly Width 1 1/2, Fly Height 7, Waist Level Adjust 0 "(-2 to 2" plus = lower)", Placket
  Width 2, Placket Height 5, Band Width 1.
- Waistband ticked: a "Waistband / Cut each on fold / Overlap" piece appears (D44).
- Darts and Pleats (tried, D45): Front Waist Choices: Front Elastic, Front Fitted (no darts), One Front Dart, Two Front
  Darts (start); Back Waist Choices: Back Elastic, One Back Dart, Two Back Darts (start); Advanced: Front/Back Dart Width
  (all combined) 0. The "<< Simple"/"Advanced >>" state is remembered from the last time the dialog was open.
- Fit or Ease (tried, D46, D47): "Skirt Fit Adjustments": as the blouse plus a ticked box "Ab Averaging"; the grid still
  lists Bust and Bicep. Advanced: Waist Ease 0, Ab Ease 7/8, Hip Ease 15/16.
- Shaping and Finish (tried, D48): only Flat Hemline, Curved In Front Only (marked for this Vee Hemline skirt), Curved in
  Front & Back.
- Vents and Inserts (tried, D49..D52): Width of Insert 2; "How high should it come?" From Hem (use Height), Near Knee
  level, Near Inseam level, Near Hip level (D50). Type = Vent with nothing ticked redraws the back with a vent
  extension; ticking Back > Center Seam adds a "Vent Facing" piece (D52). The Height of Insert box kept showing 0.

## E: Crotch tool (from source only)
- `CatCrotchTool.htm` ("Crotch Curve Tool": A Front Crotch Extension, B Back Crotch Extension, C Front Curve Break,
  D Back Curve Break; Clear, Done) is in the program folder but **no page in this copy opens it** (grep of the whole
  folder: nothing refers to it). It is not on the Options menu. Treat as not available; do not document as a command.
  The 2012 manual index lists "Crotch tool ... 33"; the shipped manual refines the crotch on the Pro "complete chart"
  and with the centre back dart angle in Darts.
- Extras on the skirt (tried, D53): front pocket, patch pocket, patch pocket flap, waist pocket, waist pocket flap, belt
  (no hood); ticks Waistband (already on after the Closure dialog), Belt Loops, Skirt Fly.

## D/E: pants #132512, Women's Slim Fit Pants with Yoke, Standard Leg, Natural Waist
- Menu (tried, D55): Sleeve and Neckline greyed; Yoke enabled; no Princess Line.
- Yoke (tried, D56): "Pants Yoke Options", Front / Back: No Yoke, Parallel to waist line, Curve down to center, Curve to
  center point, Straight to center point, Straight to point, Curve outwards to point, Curve inwards to point. This
  pattern: front No Yoke, back Curve to center point.
- Length (tried, D57): "Pants Length Selection": full (start), crop, capri, toreador, pedal pusher, knee, bermuda,
  jamaica, shorts, shorty shorts, Use Floor To Hem Amount; From Floor To Hem 0, Added length (+ or - 5") 0.
- Closure / Waist Treatment (tried, D58, D59): "Pants Closure / Waist Treatment": Pants Fly Options No Fly (start),
  Detached Fly, Attached Fly; Front Waist Options: Front Fitted (no darts), One Dart, Two Darts (start); Waistband tick;
  no back waist choices on the yoked pants. Advanced: Fly Width 1 1/2, Fly Height 7, Placket Height 5. Attached Fly adds
  a "Fly Facing" piece and a fly extension on the front.
- Shaping and Finish (tried, D60): "Cuffs": Hem (start), Cuffs, Elastic, Hem Band; Cuff Height 1; "Added length at
  center for the curve" 0.
- Fit or Ease (tried, D61, D62): "Pants Fit Adjustments" with Ab Averaging. Advanced: Waist Ease 0, Ab Ease 0, Hip Ease
  0, Crotch Length 0, Crotch Rise 0, Inseam Ease 1/2.

## D/E: jacket #1b21111, Women's Fitted Indoor Jacket, Wrap, Lapel or Shawl, Two-Piece
- Menu (tried, D64): Shaping and Finish and Yoke greyed; no Princess Line. Note on the drawing "Insert Shoulder Pad
  0.25"".
- Neckline (tried, D65): "Settings for Lapel or Shawl Necks": No Shawl / Shawl Collar (start); Neck Opening Width 0,
  Back Collar Width 3, Wrap Extension 4 1/8, Wrap Depth 8.
- Sleeve (tried, D66): "Using a 2-Piece Sleeve", "This sleeve style in full length only.", Length Adjust 0, the six cuff
  choices (Hem), Cuff Width 2, Button Overlap 0, Cap Ease 1, Bicep Ease 15/16, Bottom Width 0, Hem Width 1 1/2, Vent
  Height 0.
- Fit or Ease (tried, D67, D68): "Outerwear Fit Adjustments": Wear Over Silk / Nothing (start), Wear Over Long Sleeves,
  Semi-Fitted. Advanced: Bust Ease 2 13/16, Waist Ease 2 1/16, Ab Ease 1 13/16, Hip Ease 0, Sleeve Cap Ease 1, Bicep
  Ease 15/16, Linings (ticked), "Shoulder pads": Pad Thickness 1/4.
- Length (tried, D69): "Outerwear Length Selection": Three-Quarter, Inseam, Hip, Ab + 2 inches (start); Added length 0.
- Closure (tried, D70): "Outerwear Closure Selection": only the six Top Full Closure Options (Full Front Button marked,
  on a Wrap Closure jacket); no short closures.

## D/E: men's shirt #21212 (tried, D71..D75)
- Menu: Darts and Pleats and Yoke greyed.
- Neckline: only Jewel, Vee, Square, Scoop; Basic Collar with Back Collar Width 2, Front Collar Width 2, Front Collar
  Depth 3/4, Collar Stand Width 0, the other fields 0.
- Closure: "Shirt Closure Selection", same choices as the blouse (Full Front Button).
- Fit or Ease: "Shirt Fit Adjustments": grid says Chest, Ab, Hip, Bicep.

## D/E: men's pants #232111, Slim Fit, Drawstring or Elastic (tried, D76..D78)
- Menu: Sleeve, Neckline, Darts and Pleats, Yoke greyed.
- Closure / Waist Treatment: Pants Fly Options (Attached Fly start); Front Waist Options: Front Elastic, Front Drawstring
  (start); Back Waist Options: Back Elastic, Back Drawstring (start); box "Center Back Dart Width" 3 7/8; Waistband tick.

## D/E: waisted dress #15212322, Natural Waist, A-Line, Slanted hem (tried, D79..)
- Menu: Princess Line listed but greyed; Yoke greyed.
- Closure: "Blouse Closure / Waist Treatment": Top Full Closure Options (Full Back Zipper start), Top Short Closure
  Options, and Skirt Closure Options: No Skirt Closure, Front Skirt Button, Back Skirt Button, Front Skirt Zipper, Back
  Skirt Zipper (start). Piece tabs include Top Front and Top Back.
- Shaping and Finish (tried, D82): Flat Hemline, Curved In Front Only, Curved in Front & Back (marked); "Skirt Flare
  Settings": Skirt Flare Angle 10, Added length at center for the curve 0. No side-length (slant) boxes (source: Pro only).

## D: other neck and sleeve families (tried, D83..)
- #112233 (Darted Blouse, Casual Neckline, Raglan Sleeve): "Settings for Casual Necklines": Crew (start), Polo, Golf,
  Henley; Neck Opening Width, Front Neck Depth, Back Neck Depth (0). Pieces include "Neck Band". Henley adds placket
  pieces; band labelled "Neck Band - ribbing material" (D85).
- Raglan Sleeve dialog: "Using a raglan Sleeve"; length No sleeve, Short, Elbow, 3/4, Full (no Cap); six cuffs
  (Standard Square marked); Cap Ease 1 1/2, Bicep Ease 2 1/4, Bottom Width 0, Hem Width 1, Vent Height 0 (D86).
- #112363 (High Neckline, Billowy Sleeve): "Settings for High Necklines": Turtleneck, Rounded Mandarin, Square Mandarin;
  Neck Opening Width 0, Neck Height 4 (D88). Sleeve: types Lantern (marked), Bishop, Full; length without Cap; Cap Ease
  1, Bicep Ease 1 1/2, Bottom Width 18 15/16 (D89).
- #112443 (Wide Neckline, Built-In Sleeve): "Settings for Wide Necklines": Boat (start), Ballerina, Bateau, Shoulder
  Straps; collar list "Select Collar Type"; Neck Opening Width, Front/Back Neck Depth, Back Collar Width 2, Total Collar
  Length (D91). Built-in sleeve dialog: Dolman, Kimono (start), Batwing; lengths Elbow, 3/4, Full + Length Adjust only,
  no cuff or shape boxes (D92).
- #112573 (Bare Shoulder, Flaring Sleeve): "Settings for Bare Shoulders": Shoulderless (start), Spaghetti Strap, Bare
  Left, Bare Right; one box "Front Neck Rise" 0 (D94). The Sleeve entry is greyed: a shoulderless blouse gets no sleeve
  although "Flaring Sleeve" was chosen (D96).
- #112173 (Standard Neckline, Flaring Sleeve): sleeve types Bell (marked), Circle; lengths No sleeve, Short, Elbow, 3/4,
  Full; six cuffs; Cap Ease 1, Bicep Ease 1 1/2, Bottom Width 25 1/4, Hem Width 1 (D98, screen caught mid-redraw).
- Cowl neck (open): after about 1 h 45 min in one Windows session the screen stopped repainting (D99, D100 are the old
  Flaring Sleeve picture), probably the Windows 98 resource trap noted by stage A. Seen once.

## D/E: what is still open
- Full explanation of every control and family rule is in `options.md`, with tried/source marks. Not seen on screen:
  halter, wrap, asymmetric, cowl, tank and bib neck dialogs; lapel choices off a jacket; strap, lapel and wrap fields;
  coat, vest, cropped and outdoor jacket length/ease/sleeve dialogs; knit fit controls; pleated and princess dart
  choices; armhole princess; tiered, gored and circle skirt settings; most pocket, belt and insert choices (only square
  patch pocket, Crown Dart Hood and a vent were chosen); Kick Pleat and Box Pleat; Print Summary (not pressed).
- Typed values only tried in one box (Front Neck Depth). Centimetres in Options dialogs not tried.

## Fabric Layout
Not revisited in this stage: Lock, Clear all, dragging, Zoom, other bolt widths, Nap, Bias and the other grids are still
open (see stage A).

---
# Write stage (2026-12-29, fifth agent): what was checked again and what changed
Done on a copy of the VM (`~/work/my-pattern-designer/write/`), after removing the hand-installed program,
its registry keys and its Desktop files, and then running `MPD_1_05_update.exe` **inside Windows 98**.
Screenshots in `write/shots/`. Full list in `review.md`.
- Installer runs (inst1..inst6), installs to `C:\Program Files\My Pattern Designer\MPD`, no Desktop icon; opening
  `Catalog.htm` in IE 6 starts the program, first showing Settings (cat2).
- Data still lands on the Desktop; Fit Test buttons do nothing until `MyPatterns` is copied there (fit2..fit5, s4).
- Fresh-install toolbar: scale Auto, grid Off, measurements Off, reference Off, view Rt (cat3). The "defaults" noted
  above (Lines Only, Left) were remembered settings.
- File > Quit does nothing in an ordinary IE window too (quit1, quit2).
- Printer icon keeps its red X on a fit test but opens Ready To Print (pi1).
- Description search: dress > Darted Blouse; dresses, pants, coat > skirt; waisted dress > blouse; shirtwaist,
  hoodie, culottes right (sd2, d1..d8).
- Options Summary: Pixie Hood is listed as "Pointed Hood" (sm1); source array `hoods` is No/Pointed/Rounded Hood, so
  Crown Dart shows as "Rounded Hood" (not a one-off).
- Darts Defaults: hides the front half on the start shirt (sp2); **no change on catalog blouse #112123** (dp2);
  redrafting by number brings the dialog back (sp3). Closure Defaults > No Closure on #112123 too (cl2).
- Import Measurements doubled the current record again, in the saved file and in MPDMeasurements.mea (im4); Size menu
  gains Complete Chart (ld2). The doubled file loads normally (ld5).
- The Measurement Wizard reopens in the Advanced view if that was last used; the earlier scripted click on
  "Advanced" then hit the Hips 3% radio, which is why five old reopen pictures showed it. Retaken.
