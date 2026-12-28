# CADTERNS: what has been explored

States: **T** tried (by the start stage), **H** known only from help/manual/files, **O** open.
Pictures: `~/work/cadterns/shots/`. How to run: `how-to.md`.

## Sources to read

| File (from the downloads) | Text copy in `~/work/cadterns/help/` | What |
|---|---|---|
| v5 `CADHELP.HLP` (in `Cadterns.CAB`, 16.7 MB) | `v5.txt` | full help, definitions of every measurement |
| v4 `CADHELP.HLP` (both 4.0G) | `v4.txt` | adds CAD loading, Configure, Grade |
| v4 `README.WRI` | `readme-v4.txt` | version history 4.0C–4.0G, AutoSketch 5/6/7, contacts |
| `SKETCH.HLP` | `sketch.txt` | AutoSketch 2 help |
| v5 `ReadMe.txt`, `HELLO.WR_`, `BETATEST.RE_` (v4, SZDD packed) | — | `HELLO` (= `HELLO.WRI`) and `BETATEST` read in stage 2, see the end |

README mentions a printed "CADTERNS User Guide and Reference Manual"; not in the downloads.
Makers: CADTERNS Custom Clothing Inc., 15540 Columbia Ave., White Rock, BC V4B 1K4, Canada
((604) 980-6249, fax 980-2044, www.cadterns.com). Splash: "© 1986-2001".

## Group A — Slopers: definition, measurements, preview  (explored, stage 1)

All in 5.0.34 LV. Pictures are in `~/work/cadterns/shots/`; key ones also in
`new/notes/pictures/`. **T** tried, **H** help/strings only, **O** open.

### Making a sloper
- T Order: New (Ctrl+N, toolbar 1) > Apparel Type > Sloper Type > Ease Description > Units >
  User's Name, Height, Bust/Chest, Waist, Hip (women only), Weight (Opt.) > Measurements tab >
  Sloper Preview tab. Lists are single click; numbers are typed, Tab moves on.
  Field labels appear after a Sloper Type is picked; units `cm`/`kg` or `in`/`lb`.
- T Leaving the folder too early: with nothing chosen, "Error message: Cannot proceed until screen
  is complete." (A13-cannot-proceed). Typing in a number box before the four lists are set:
  "Error: Apparel Type, Sloper Type, Ease Description and Units must be set before measurements can
  be entered" (A13b-must-be-set).
- T User's Name is optional. The box takes more than 25 characters (39 typed); the `.ctn` layout
  holds 25 (see format note in group D). H help: up to 25.
- T Weight: any number accepted (9999), no warning seen.
- T Apparel Types: Womenswear = Skirt, Pant, Bodice, Blouse, Sheath. Menswear = Trouser, Casual
  Shirt, Classic Shirt, Jacket, Vest. **Trap:** changing Apparel Type on a filled form clears
  Sloper Type and all the numbers (x099).
- T Menswear definition asks Height, Chest, Waist only (no Seat; Seat appears on Measurements).

### All ten types made and previewed
(women: 165 cm, bust 92, waist 72, hip 98; men: 70 in, chest 40, waist 33; Close ease)
Pieces seen in the preview (`pictures/preview-*.png`; piece names are my reading of the shapes,
the screen does not label them):
| Type | Pieces |
|---|---|
| Skirt | back (2 darts), front (1 dart), waistband |
| Pant | back, front, waistband |
| Bodice | back, front, long sleeve with elbow dart |
| Blouse | back, front, front facing, sleeve, collar, two strips (cuff etc.) |
| Sheath | back, front, collar, short sleeve |
| Trouser | back, front with pocket and fly marks, several small pieces (waistband, fly, pocket) |
| Casual Shirt | back, front with pocket mark, facing, collar, sleeve, pocket |
| Classic Shirt | back, front, placket strip, collar, sleeve with pleats, cuff, pocket, small placket |
| Jacket | back, side panel, front, facing, two-part sleeve, collar and pocket pieces |
| Vest | back, front, facing |

Preview drawing: black = cutting line outside, green dashed = stitching, blue dash-dot = bust/
waist/hip/grain lines, yellow dashed circles = dart points, red = fold/opening marks, red crescent
"C" logo on each piece. No labels, sizes or name on the screen preview.

### Ease
- T The list offers only **Precise, Close (default), Gentle**. The help and What's This list a
  fourth, "Custom", but it is not in the list box (arrow keys, End and typing "c" don't reach it).
  Editing ease on Measurements does not rename the description (x033).
- T Women, 165/92/72/98 cm: ease is the same for all five sloper types.
  Bust, Waist, Hip, Front UBW, Back UBW, Crotch: Precise 0 0 0 0 0 0; Close 7.7, 2.0, 8.2, 3.0,
  2.8, 2.6; Gentle 15.3, 4.0, 16.3, 6.1, 5.6, 5.2 (others 0 to 0.2). Ease scales with body size
  (90/70/96: Close 7.5, 1.9, 8.0). (A10-*-meas, A12-sheath-precise/gentle-meas)
- T Men, 70/40/33 in: ease **depends on the sloper type**. Chest / Waist / Seat:
  | | Precise | Close | Gentle |
  |---|---|---|---|
  | Trouser | 0 (all lines 0) | 4 3/8, 6 7/8, 6 5/8 | 8 3/4, 13 7/8, 13 3/8 |
  | Casual / Classic Shirt | 0 (casual tried) | 4 3/8, 6 7/8, 6 5/8 | O |
  | Jacket | 8, 9 5/8, 7 1/4 | 8, 9 5/8, 7 1/4 | 8, 9 5/8, 7 1/4 |
  | Vest | 5 5/8, 6 7/8, 0 | 5 5/8, 6 7/8, 0 | 5 5/8, 6 7/8, 0 |
  So for Jacket and Vest the body ease does not change with the description; only the other lines
  (widths, lengths) go 0 > Close > double. "Precise = zero ease" (help) is not true for them.
  (A11-*-meas, A12-men-*)

### Units
- T Switching in/cm on a filled form converts every number, ease included; no prompt; edited values
  are kept (165 cm > 65 in, 92 > 36 1/4, 22 > 8 5/8) (A15-units-in-def, x048).
- T **Input traps.** Inches: rounded to the nearest 1/8 (65.3 > 65 1/4, 36 3/16 > 36 1/4);
  `28-1/2` with a hyphen is read as **14**; `38,5` becomes **38**. Type `28 1/2` with a space.
  Centimetres: one decimal (72.55 > 72.6), `92 1/2` is accepted (92.5). Negative numbers are
  accepted. Letters become 0. (A63-number-formats, A64-cm-formats, x020)

### Limits and messages
Checked when you leave the folder (not on Tab). Dialog "Warning":
`<Name> less than recommended minimum value of <n> <unit>.  Choose Yes to re-enter value or No to
accept the value entered.` / `<Name> more than recommended maximum value of ...`.
**Yes** = go back and retype; **No** = accept and go on. (A70, A71, A72, A02, A04)

| | Women min-max | Men min-max |
|---|---|---|
| Height | 121.9-203.2 cm (48-80 in) | 130.0-210.0 cm (51 1/8-82 5/8 in) |
| Bust / Chest | 68.6-160.0 cm | 76.0-140.0 cm (29 7/8-55 1/8 in) |
| Waist | 50.8-139.7 cm (20 in min seen) | 57.5-137.5 cm (22 5/8-54 1/8 in) |
| Hip | 71.1-167.6 cm | (not asked) |

(Other women's inch values are the cm ones / 2.54; only Waist 20 in was seen in inches.)
Calculated measurements have limits too, e.g. for height 165 cm: Shoulder to Elbow min 27.2,
Shoulder to Wrist min 43.8, Back Waist Length min 30.5, Waist to Knee min 43.4, Waist to Floor min
75.2, Waist to Hip max 38.1 cm; they are warned one after another.
- T **Ease allotments are not checked at all**: -5, -500, +500 are accepted and the preview draws a
  wrecked shape, no message (A75, A76, A77).

### Measurements folder and recalculation
- T Women: 14 lines; men: 17 lines (Chest, Waist, Seat, Across Front, Across Back, Shoulder, Neck,
  Shirt Sleeve Length, Scye Depth, Back Waist Length, Waist to Seat, Outseam, Inseam, Rise, Jacket
  Cuff, Jacket Length, Jacket Sleeve Length). The same lines are shown for every sloper type of one
  apparel type. Calculated values green, typed ones black. Up/Down arrows move between lines.
- T Values are estimated from Height/Bust/Waist/Hip when first opened
  (A03-skirt-defaults: 165/90/70/96: FUBW 35.6, BUBW 33.1, Shoulder 12.3, Sh-Elbow 36.7, Sh-Wrist
  57.9, Midsh-Bustpoint 25.8, Back Waist 40.2, W-Hip 19.7, W-Knee 58.9, W-Floor 101.9, Crotch 27.4).
- T Change Height/Bust/Waist/Hip afterwards and open Measurements: "Reset Defaults: Reset CADTERNS
  default measurements and ease?" (A05). **Yes** recalculates everything and throws away your
  changes (typed Waist to Hip 22 and Hip ease 12 went back to 19.7 and 8.2: A79, A80); **No** keeps the old calculated and typed values (only the line you changed updates).
- T Change Ease Description or Sloper Type: "Reset CADTERNS default ease?" (x049, x051). Yes resets
  the ease column; measurements you typed stay.
- T Calculated values that fall out of range are warned when you leave Measurements.

### Sloper Preview
- T Zoom list on the toolbar (only on this tab): 60% to 200% in steps of 10, default 100%. No other
  value can be typed, no scroll bars or panning; the drawing is anchored bottom left and large
  zooms or small seam settings can push pieces off screen (A73, A74, A17-zoom-list).
- T Redrawn from current values every time the tab is opened.

## Group B — Version 5: menus, dialogs, options, printing, help, install  (explored, stage 1)

### Install and start
- T Installer screens (s01–s14): welcome; licence "I agree"; "Registered User and Serial Number"
  ("Please enter the Serial No. shown on the software package or LV for the CADTERNS Limited
  Version.", default `LV`); Program folder `C:\Program Files\Cadterns`; Default Sloper Folder
  (`Documents\Cadterns\Slopers`); AutoSketch Demo folder; program group "CADTERNS"; Confirm
  Configuration Settings ("AutoSketch for Windows Release 2"); Installation Complete (3 boxes).
  H (program strings): "The User Name must consist of 5 or more letters."
- T Title "CADTERNS Limited Version®". Start box "CADTERNS Custom Patternmaking Tutorial":
  "1 Demo - an overview of CADTERNS features", "2 Tutorial - a step by step look at CADTERNS",
  "3 Program - trial use of the CADTERNS program", "4 Exit - end CADTERNS".
- T 1 Demo in v5 **fails here**: "CADTERNS Error / Error 53: Path or file not found in subroutine
  CADAutoSketch ... CADTERNS will then end." (A01-v5-demo-error53). It needs AutoSketch; whether
  this is Wine's doing is unknown. The slides (`*.SLD`, `W1DEMOSH.MCR`, `W2demosh.mcr`) are in the
  program folder. O: try viewing them in Windows 3.1 (group C).
- T 2 Tutorial runs to the preview, then Error 70 at printing (start stage; tut01–tut23).

### Limited Version refusals
- T Print of any sloper that is not the tutorial's demo measurements: "LV Limitation: Only slopers
  with the demo measurements can be saved or printed from this CADTERNS Limited Version program.
  Please run demo again." (A14-print-nondemo). **On OK the sloper is closed and discarded** and the
  start box returns (A14b). So our own measurements can be previewed on screen only: no printout,
  no PostScript, no file.
- T Demo sheath (MiniMum 49/27/20 1/2/28 1/2 in, Waist to Hip 7 1/2, Hip ease 3 1/4) prints.
  Saving it writes nothing (start stage; see how-to.md). Not worked around, on purpose.

### File menu
- T New Ctrl+N, Open... Ctrl+O, Close, Save Ctrl+S, Save As..., Delete, Print Setup...,
  Print... Ctrl+P, Exit, then recent files (A49, A51).
- T Only one unsaved window: New while `Untitled.ctn` is open: "C:\...\Slopers\Untitled.ctn already
  exists in memory" (A32).
- T Open: "Open File", "Version 5 Sloper Files (*.ctn)" or "Version 4 Sloper Files (*.pat)".
  **Trap:** typing a name that does not exist gives no error: an empty window with that name opens
  and a **0-byte file is created** on disk (A48; seen once, file checked). O: `.pat` conversion (no
  specimen; strings: "Do you wish to convert Version 4 file ... to Version 5?").
- T Close: no "save?" prompt in LV, neither for a new previewed sloper nor for an opened file with
  a changed value; the changes are lost (x041, A68). H help: asks to save.
- T Save and Save As are greyed for an opened file until the preview has been shown (A51). With no
  window their greyed state varied (A49 enabled, A50 greyed). H strings: "Cannot save file until Sloper has been generated".
- T Delete (enabled for a named file): "File Delete: Are you sure you want to delete
  C:\...\name.ctn" Yes/No; Yes deletes the file and closes the window (A52, A53).
- T Recent files listed under Exit, numbered; a file that no longer exists is greyed
  (A50-filemenu-after-delete).
- T Print Setup: the standard Windows dialog (printer, paper size, source, Portrait/Landscape).
- T Exit ends the program.

### Print dialog (Ctrl+P, toolbar)
- T Printer/Port/Orientation + Setup...; "Print What?": Sloper Definition, Measurements, Sloper
  Preview (nothing ticked at first, OK greyed); "Sloper Preview Print Scale?": Full, Half, Quarter,
  Eighth, Fit to single sheet (default); "Sheet Range": All / Sheets From-To (Column, Row);
  Test..., Help, Cancel, OK (A55, A57).
- T Ticking Sloper Preview draws the page grid in blue over the preview, sheets labelled
  column-row. Demo sheath on Letter: Full 5 x 4 portrait, 4 x 5 landscape; Half 3 x 2; Quarter 2
  across; Eighth 1 (A58-scale-*, A62). The grid follows the orientation.
- T Sheet Range "Sheets": boxes start at 1-1 to the last sheet; typed From 1,1 To 2,2 shows only
  those 4 in blue and prints 4 pages in the order 1-1, 1-2, 2-1, 2-2 (A60). "Sheets" is greyed
  for Fit to single sheet (A57).
- T Printed preview is black lines only (no colours or dashes); each sheet has small arrows at the
  corners and "column-row" at top left; Half scale "All" = 6 pages including blank/near-blank ones
  (`pictures/print-demo-sheath-half-6-sheets.png`).
- T Definition and Measurements print as pictures of the folder, one page each.
- T Test...: "Print Test Squares: Please ensure that the printer is turned on and loaded with
  paper." OK prints "CADTERNS Printer Test" with a "10 cm Test Square" and a "4 in Test Square";
  both measured correct in the PostScript (`pictures/print-test-squares.png`).
- H "Please select a printer page size with a height not exceeding 560 mm (22 in)" (largest paper
  offered here was A3/Tabloid, so not provoked).
- Printouts (PostScript + PNG): `~/work/cadterns/prints/`.

### CAD Program, Tools
- T CAD Program: a box only: "To load a CADTERNS sloper into a CAD program such as AutoCAD,
  QuickCAD or AutoSketch: Start the CAD program; Open or import the appropriate CADTERNS .dxf file".
- T Tools: "Options..." and "Upgrade to CADTERNS Lite or Pro".
- T Upgrade dialog "Upgrade CADTERNS": "Contact CADTERNS at support@cadterns.com for special rates
  to upgrade this program to CADTERNS Lite or Pro. Enter the new Serial No. obtained from CADTERNS
  below:" OK/Cancel. Nothing was entered (A65).

### Tools > Options
- T View tab (A19): Screen Colors (CADTERNS Default / Windows Default / Custom + Change);
  Settings: Seam allowance, Hem allowance, Space between pieces, with a cm / in choice (defaults
  1.0, 1.0, 2.0 cm); Display: Overlay slopers, Group sloper pieces. Help, Cancel, OK.
- T Overlay and Group were greyed the first time Options was opened in that session and active on
  later openings; why is unknown (A19 vs x064).
- T cm > in shows 0 3/8, 0 3/8, 0 3/4; back to cm gives 1.0, 1.0, **1.9** (rounding drift).
- T Seam 3, hem 5, space 10: cutting line moves out, hem deepens, pieces spread; applied to the
  open preview at OK (`pictures/preview-seam3-hem5-space10.png`).
- T No limits: seam 100, hem 0, space -3 accepted with no message; preview then blank (x063).
- T **Overlay slopers** on: each new preview is drawn over the earlier ones, so changes can be
  compared (e.g. Close then Gentle: `pictures/preview-overlay-close-and-gentle.png`). Works.
- T **Group sloper pieces on = crash.** "CADTERNS Error / Error 13: Type mismatch in subroutine
  DrawMain" at the next preview, program ends. The setting is saved, so **every preview crashes,
  also after restarting**, until `GroupMode=False` is set in `Cadterns.ini` (tried) or, probably,
  it is unticked in Options before opening any preview (not tried). Tried: both on (twice), Group alone (crashes),
  Overlay alone (fine). (A23, A23b, A24-*). O: not tried on real Windows.
- T Screen colours: Windows Default = white. Custom > Change: "Custom Screen Colors" (Select
  Feature: Screen Background / Screen Foreground / Boxes Background / Boxes Foreground; Red, Green,
  Blue sliders; Example; Help, Cancel, OK). **Custom colours show only in sloper windows opened
  afterwards** (A27, A28d); Windows/CADTERNS default switched the open window at once.
- T File Locations tab (A20): Default Sloper Folder (folder button > "Change Folder": Path,
  Folders, Drives, New Folder, Help, Cancel, OK; "Create New Folder" box), CADTERNS Program
  pathname, User Settings folder, AutoSketch Demo release and pathname (last four read-only).
  In New Folder, clicking where Cancel is gave "Folder already exists" once (x061/A21c; unsure).

### Window menu
- T Cascade, Tile, Arrange, then the numbered list of open slopers (tick on the current one).
  Cascade and Tile (one above the other) work (A34, A35). Arrange changed nothing with open
  windows (it is presumably for minimised ones: O). Opening a file while only an `Untitled.ctn`
  with a sloper in it was open left just the file in the list (A33; seen once).

### Help
- T Menu: Contents, Search for Help on..., How to Use Help, CADTERNS Sheath Tutorial...,
  CADTERNS Skirt Tutorial..., Contacting CADTERNS..., About CADTERNS... (A40).
- T Sheath Tutorial = the start box again. Skirt Tutorial = a help page "Creating a Skirt Sloper".
  Contacting = help page with phone, fax, e-mail, web, address. About: "CADTERNS Limited Version,
  Copyright © 1986-2006 CADTERNS ® Custom Clothing Inc.", Version 5.0.34, Release Date 14-Apr-2006,
  Serial No., Registered User, Apparel Type "Womenswear and Menswear", No. of computers licensed 1.
- T Contents and Search open the help viewer; here that is Wine's (Search says "Not yet
  implemented"), so their real behaviour is O.
- T F1 on a field opens its help (A16). The toolbar "?" is a What's This switch: press it, then
  click a field (A67). Toolbar order: New, Open, Save, Print, Delete, What's This (?).
- T Keys: Tab/Shift+Tab, Up/Down on Measurements, Ctrl+N. **Alt+letter did not switch folders
  here** (Alt then M typed into the Apparel Type list instead); H help says Alt + underlined letter
  (S, M, P) does.
- H Alt, W, number switches windows. Error reporting offers to e-mail the logs.
- H Naming convention: SK PN BD BL SH (women), TR CL CC JT VT (men) + 4 letters + PE CE GE ME.
  One .dxf per sloper pathname, so save each sloper type under its own name.

### More from the v5 help for the writer (H, not tried)
- Upgraded from v4: 32-bit, long names, toolbar, own printer choice, custom colours, zoom, What's
  This, Options in two tabs, multi-user, `.pat` renamed `.ctn` and converted on opening. Install v5
  in a different folder from v4. DOS Cadterns 2 files cannot be read; re-enter them.
- Needs: 386+, 4 MB, about 7 MB disk, VGA, mouse, Windows 95 or later.
- Pro writes `name.dxf` beside `name.ctn` at every save; import it (AutoSketch: File > Import).
- Print order in the help tutorial: set Landscape, Half scale; "Cadterns automatically tiles the
  sloper"; arrow points mark the sheet corners; sheet 2-3 = second column, third row.
- Slopers: Bodice about 7.5 cm (3") bust ease, one-dart long sleeve, jewel neckline; Blouse about
  15 cm (6"), straight sleeve, straight collar, barrel cuff; Sheath about 15 cm bust and hip, flat
  collar, short sleeve, mid-knee; Skirt about 7.5 cm hip, straight waistband, mid-knee; Pant about
  7.5 cm hip, finishes 5 cm above floor. (Note: the program showed the same ease values for all five.)
- Points used per type: Skirt 4 (waist, hip, waist-hip, waist-knee); Pant 6 (+ waist-floor, crotch
  depth); Bodice/Blouse 7 (bust, waist, shoulder, shoulder-bustpoint, back waist, shoulder-elbow,
  shoulder-wrist); Sheath 8. So the other lines on the screen don't affect that type.
- Measuring instructions: definitions of every measurement are in `help/v5.txt` (lines 423-730);
  the guide should carry them. It refers to a "Cadterns Measurement Sheet" not in the downloads.
- Support: free for 90 days; training offered in White Rock.

## Groups C and D — from the start stage

What was open here (demo slide show, Program mode, Configure, AutoSketch, the formats) is covered in
the two stage 2 sections below. Still worth keeping:

- T Installer (c01–c05, i01–i03): Welcome, licence, Drive and Directory (`\cad4lv`, 5,588 K).
  Program group "CADTERNS": "Cadterns LV 4.0", "Cadterns Readme", "Cadterns Hello".
- T Splash: "Version 4.0G 2001-01-14, Serial No. 30001130, Licensed to CADTERNS Limited Version".
- T Print dialog (j15–j17): What (3), "Pattern Preview Print Scale?" (5), Setup, Test, Help; no
  Sheet Range seen. T Printing to FILE: works in the tutorial (30 KB PostScript, `C:\TUT.PS`).
- T Tutorial runs completely (j01–j19, k, l01–l07), ending "Tutorial Complete".
- H Load Template; Test Rectangle (4" x 30", prints).
- H Grade Menu: "custom grade CADTERNS slopers", optional add-on; not in LV.
- H DOS Cadterns 2 files can't be read; DOS AutoSketch/AutoCAD can import the `.dxf`.
- Proposed split: stage A+B (version 5), stage C+D (version 4, AutoSketch, formats).

## Group C — explored (explore stage 2, 28 December 2026)

All in 4.0G LV and the AutoSketch demo under Windows 3.1 in DOSBox-X. Pictures in
`~/work/cadterns/shots/` (`c2xx`, menus `m*`, AutoSketch `s*`, `w-*`, `p*`).

### 4.0G LV: start box and demo slide show
- T Start box "CADTERNS Custom Patternmaking Tutorial": 1 Demo, 2 Tutorial, 3 Program, 4 Exit (same as v5).
- T **1 Demo works in 4.0G**: it starts the AutoSketch demo and plays slides (macro `W2DEMOSH.MCR`
  showed here; `W1DEMOSH.MCR` is the shorter, womenswear-only list). Click in the drawing for the
  next slide; 37 slides, then "To return to CADTERNS, go to the FILE menu above and select EXIT.
  (Answer "NO" to the next question ". . . would you like to save the changes?")". File > Exit
  returned to the start box. Montage: `new/notes/pictures/v4-demo-slides-styling-a-line-skirt.png`
  (slides 24-35).
- T What the slides say (exact facts for the writer): "CADTERNS is a patternmaking program that
  generates custom sloper patterns." "Slopers are patterns consisting of basic blocks." "Range:
  Height 4'1" to 6'8", Circumference 29" to 60"". "5 different personal slopers for ANY number of
  people." "The 5 personal slopers include a total of 17 patternmaking blocks!" City Set = Casual
  Shirt, Classic Shirt, Trouser, Vest, Jacket. "Use CADTERNS Lite to style the printed sloper
  manually at the work table." "Use CADTERNS Pro plus a CAD (Computer-Aided Drafting) program for
  Computer-Assisted Patternmaking." Address on the last slide: "104 - 1500 Merklin Street, White
  Rock, B.C. Canada V4B 4C5, Phone or Fax (604) 535-5199, 9am - 4pm Pacific Time" (older than the
  Columbia Ave. address in the README).
- T Slide lesson "Styling an A-Line Skirt" (the program's own method for moving a dart; menu
  names are the older AutoSketch's, "Change" = today's "Modify"): 1 "Start with a skirt sloper."
  2 "Isolate skirt front." 3 "Draw,Line - Draw a construction line from dart point to kneeline."
  4 "Change,Group - Group objects for dart rotation:" 5 "Change,Rotate - Rotate dart closed at
  waist to open new dart position at knee." 6 "Change,Erase - Remove all unnecessary objects."
  7 "Change,Stretch - Stretch skirt to desired length." 8 "Finished A-Line skirt front: Repeat
  styling procedures on skirt back." then "Print or Plot Pattern" (tiled pages).

### 4.0G LV: Program mode, menus and Configure
- T Menus: File, CAD Program, Configure, Window, Help. No toolbar, no Tools menu, no zoom list on
  Sloper Preview. Window title "CADTERNS for Windows - [untitled.pat]". Status bar
  `{ALT=Menu} {TAB=Next} {SHIFT+TAB=Prev} {F1=Help}` (Measurements adds `{DN ARR=Down} {UP ARR=Up}`)
  and the date at the right.
- T Definition folder adds "Date Created: yyyy-mm-dd" under Weight (Opt.). Measurements: the same
  14 women's lines and the same ease values as v5 for the same body (e.g. MiniMum 27 in bust:
  Bust 2 1/4, Waist 5/8, Hip 2 3/8, upper bodice widths 7/8, Crotch 3/4).
- T File: New Ctrl+N, Open... Ctrl+O, Close, Save Ctrl+S, Save As..., Delete, Print Setup...,
  Print... Ctrl+P, Exit, recent files. Before a preview Save, Save As, Delete, Print are grey;
  after the preview Save As and Print are enabled, Save and Delete stay grey (c226).
- T **Save As hangs (seen a third time)**: after the preview, File > Save As shows no dialog, the
  window stops responding, no file is written (sa2-sa4). Windows has to be restarted.
- T CAD Program: "AutoSketch..." (submenu) and "AutoCAD..." (grey, none configured). Submenu:
  Load Sloper..., Load Template, Test Rectangle. In Program mode Load Template and Test Rectangle
  are grey, with or without a sloper.
- T **Load Sloper in Program mode works**: box "Load Autosketch Demo / This LV will only display
  the sheath sloper" (OK), then "Warning / Your CAD program may take longer to load than usual due
  to necessary interaction with CADTERNS. Please be patient." (OK); AutoSketch opens with the
  shipped MiniMum sheath (not the one on screen: the file is `minimum.dxf`, run by `CADDXF.MCR`).
  Exit from AutoSketch returns to the sloper and Cadterns goes on responding (unlike after the
  Tutorial). (c235-c237)
- T Configure is one dialog "CADTERNS Configuration": Default Sloper / Directory + Change;
  AutoSketch Release + Change, Pathname + Delete; AutoCAD Release + Change, Pathname + Delete;
  Screen Colours (CADTERNS Default / Windows Default; no Custom); Display (Overlay slopers, Group
  sloper pieces); Settings (Seam allowance, Hem allowance, Space between pieces, cm / in; here
  0.0, 0.0, 2.0 cm as installed); Cancel, Help, OK.
  AutoSketch releases: for Windows Release 2, 5.0, 5.03, 6, 7. AutoCAD: for DOS, for Windows,
  LT for Windows 3.1, LT for Windows 95, LT 2000i. Display boxes are grey the first time Configure
  is opened and active the second time (as in v5).
- (Corrected by the write stage, see the end: the cutting line IS drawn in 4.0G.) T Seam 1.5 and hem 3 cm were saved (`C:\WINDOWS\CAD4LV.INI`: SeamSetting, HemSetting,
  GapSetting, UnitsSetting ...) but the 4.0G preview did not change, also after leaving and
  re-entering the folder: no cutting line is drawn on its screen.
  (H: help says the lines are added to the sloper; the .dxf is made by Pro only.)
- T Window: Cascade, Tile, Arrange. Help: Contents, Search for Help on..., How to Use Help,
  CADTERNS Tutorial..., Contacting CADTERNS..., About CADTERNS... Help Contents opens in Windows
  Help (c220): How to... list, Commands, Frequently Asked Questions.
- T About: "CADTERNS for Windows Limited Version, Copyright CADTERNS Custom Clothing Inc." Version
  4.0G, Release Date 2001-01-14, Serial No. 30001130, Registered User CADTERNS Limited Version,
  System Type Standalone, Apparel Type Womenswear and Menswear, No. of computers licensed 1.

### AutoSketch 2 demo, as far as a Cadterns user needs it
- T Menu bar: File, Edit, View, Draw, Modify, Assist, Measure, Custom, Window, Help. Only File,
  Custom, Window and Help drop down; Edit, View, Draw, Modify, Assist and Measure swap the row of
  tool icons under the menu. Holding the pointer on an icon names it in the title bar.
- T Modify tools, left to right: Erase, Trim, Selection Lock, Break, Explode, Move, Copy, Multiple
  Copy, Mirror, Rotate, Scale, Stretch, (chamfer, fillet, box array, ring array, edit curve, edit
  text). Draw tools: Arc, (curve), (freehand), Point, Line, Polyline, (arc mode), Box, Polygon,
  Circle, Ellipse, (pattern fill), Quick Text, (text editor). (Names in brackets from position and
  help.)
- T Custom: Drawing Settings..., Preferences..., Create/Edit/Open Toolbox..., Button Editor...,
  Record Macro..., Play Macro..., User Input Ctrl+F10. Drawing Settings: Arc, Attach, Box Array,
  Chamfer, Circle, Color, Curve, Dimension, Ellipse, Fillet, Grid/Snap, Layer, Line Type, Part
  Base, Pattern, Polygon, Property, Ring Array, Text, Units, Width.
  Window: Tile, Cascade, list of drawings. Help: Contents, Search, Using Help, Read Me,
  SmartCursor, Quick Help, About.
- T Layers of a loaded sloper / the `cdtrnsin` template (15): 0, ArrowHeads, Changes, cutting,
  DartEnds, facings, grainlines, HIDDEN, logo, marking, nodes, options, stitching, text, work.
  Current layer box at top right. Custom > Drawing Settings > Layer: "Layer Settings" with a
  Visible tick per layer, Add, Rename, Delete, Current, On, Off. Unticking `logo` removed the red
  C marks from the sloper (s6).
- T Line types: Solid, Dashed, Hidden, Center, Phantom, Dot, Dashdot, Border, Divide, Dots, with a
  Scale Factor (0.5 in the template). Colours: swatches down the right edge. Colour and line type
  belong to the object, not to the layer chosen: a box drawn on layer `stitching` stayed white and
  solid.
- T Coordinates can be typed at any point prompt ("2,2" Enter), which gives exact work.
- T Measure > Measure Distance: two picks, box "Distance is 8." across the back hip line of the
  MiniMum sheath (hip 28 1/2 + ease 3 1/4 = 31 3/4, a quarter is 7.94): the sloper is full size.
- T Printing a loaded sloper: at first File > Print Preview offers only Drawing Extents / Fit to
  Printer Page. For full size: File > Sheet Setup, OK with the offered sheet (48" x 48", 1:1,
  "Enclose entire drawing" ticked), then Print Preview shows Current Sheet, Use Sheet Scale,
  "Tiling: 30 pages" on Letter; Print. Result: 30 black-and-white Letter pages, rows of 6 from the
  bottom row upwards, small corner marks, many blank; **every page is stamped "Drawn with the
  limited demo version of AutoSketch for Windows. Please contact Autodesk at 1-800-228-3601 to
  order."** (`new/notes/pictures/autosketch-demo-full-size-30-pages.png`, `...-detail.png`). The
  sloper carries its labels, the table of measurements and ease, and a key to the line types.
- T File menu: New, Open, Close, Save (F12), Save As, Delete, Print Preview, Print (F11), Sheet
  Setup, Print Setup, Import, Export, Part Insert, Part Clip, View Slide, Exit. New asks for a
  template (Normal, Quick Start, Caddwgcm, Caddwgin, Cdtrnsin, ...; Cadterns sets `cdtrnsin`:
  "CADTERNS Computer Assisted Patternmaking Template, Without Titleblock, inch").
  Exit did not ask to save.

### What the AutoSketch demo writes
- T **Refused**, each with "This feature is not available in the AutoSketch Limited Demo version.":
  Save, Save As, Export, Part Clip (w-save, w-export, w-clip, l06).
- T **Record Macro works** (Custom > Record Macro, name, draw, Custom > End Macro): a text file
  `.MCR` of the commands and typed points. Recorded: drawing commands, colour swatches
  (`SET COLOR 3`), Drawing Settings line type (`SET LINETYPE 1`) and layer
  (`CURRENTLAYER stitching`). Choosing a layer in the box at top right is **not** recorded. An Esc
  press is recorded as `STRING \027`.
- T **Print to FILE:** works (Windows printer on FILE:): PostScript with the Apple LaserWriter II NT
  driver, HPGL after adding "HP 7475A [HP Plotter]" from the Windows 3.1 disks in Control Panel.
  Both carry the demo stamp.
- Test drawings made this way are in `new/testdata/` (8 drawings, each `.MCR`, `.PS`, `.PLT`; see its
  README). So the start stage's "the drawings need a Lite or Pro serial" holds for CADTERNS' own
  `.pat`/`.ctn`/`.dxf` only. None of the three can be read back by the demo except `.MCR`.
- T All eight macros replayed after a full restart of DOSBox-X gave the same drawings
  (`testdata/screen/`).
- T HPGL plotter on A paper clips at about 7.8 x 10.1 in; the B size (7475A dialog > Size) takes all.
- T `tools`: AutoSketch is run from Program Manager, File > Run `c:\cad4lv\sketch.exe`.

### Not tried (O)
- v4: Group sloper pieces and Overlay (their effect); Default Sloper "Change" button (clicked twice,
  no dialog seen); File > Open, Delete, Print Setup dialogs; CAD Program > AutoCAD (none installed);
  Window menu with several slopers.
- AutoSketch: Print Preview options beyond Current Sheet, Import, Part Insert, View Slide by hand;
  adding a seam allowance by hand; moving a dart with Group/Stretch exactly as the slides do
  (ours used window Rotate).

## Group D — Files and formats (explore stage 2)

- `notes/format.md` has the formats: `.ctn` (full layout, checked against the Measurements screen),
  `.dxf` as Pro writes it (from the shipped samples), CADLAYER.DAT, CADMEAS.DAT, settings, `.MCR`,
  `.PLT`. Reader: `notes/tools/cadterns.py` (`--png` draws `.dxf`, `.mcr`, `.plt`); run on the three
  `.ctn` specimens, seven DXFs, both DAT files and all testdata `.MCR`/`.PLT`.
- No `.pat` specimen exists, so nothing is known about its layout.
- T Corrects stage 1's description of `.ctn`: the words are fixed 7-character fields, not
  length-prefixed; the `M` it saw is the first letter of the user name (from 0x1F).
- T `HELLO.WRI` (installed by 4.0G LV, packed as `HELLO.WR_`): welcome text. It says: start at Help >
  CADTERNS Tutorial, "1 Demo" then "2 Tutorial"; the tutorial can run automatically or with you doing
  the steps, "you must use it consistently"; at Print Setup you must click OK; "Only the sample
  MiniMum sheath can be imported"; the documented styling example converts darts to seamlines as for
  princess styling; leave AutoSketch with File > Exit and "No"; Lite is womenswear, Pro menswear,
  womenswear or both.
- T `BETATEST.RE_` (full installer only): a blank bug-report form (WordPerfect), asking for version,
  serial, computer, DOS and Windows versions, printer. Nothing about use.

## Retried: things seen once

- T v5 File > Open with a name that does not exist (`NOSUCH.ctn`): seen again, no message, an empty
  window `[NOSUCH.ctn]` and a **0-byte file** on disk (`shots/open-nosuch-again.png`; file removed
  after).
- T v4 File > Save As hang: seen a third time (above).
- Not retried: A33 (Open while only an unsaved sloper is open), x061 "Folder already exists".

## Write stage: checks against the running program (28 December 2026)

Pictures in `../notes/pictures/`; working shots `w01`-`w30` (v5, Wine), `d01`-`d26`, `s01`-`s08`
(Windows 3.1) in `~/work/cadterns/shots/`.

- T v5 Overlay/Group boxes: greyed with no sloper window, and in a new window with nothing chosen;
  active once Apparel and Sloper Type are chosen. (This explains "greyed the first time".)
- T v5 Group sloper pieces: crash seen again (Error 13 DrawMain). **Cure tried:** restart, New, pick
  types, Options, untick, OK, then preview: works.
- T **4.0G Group sloper pieces crashes too** (Windows 3.1), same message; program ends; unticked via
  Configure (opened twice) afterwards.
- T 4.0G Overlay works (Close then Gentle).
- T **4.0G does draw cutting lines** (white, outside the green stitching). A new seam width did not
  show in the open sloper, it did in one made afterwards. Stage 2's "no cutting line" was wrong.
- T 4.0G Alt+M / Alt+P / Alt+S change folders; v5 under Wine: Alt+M does not (focus jumps to
  Apparel Type).
- T 4.0G File > Open: box with File Name, Directories, Drives, File information; missing name:
  "File not found" (no file made). Print Setup: the Windows 3.1 box. Save and Delete grey on a
  previewed untitled sloper. Default Sloper "Change" button: still no box.
- T v5 "Folder already exists": seen again, New Folder with an existing name.
- T v5 Open while only an unsaved Untitled sloper is open: it is replaced without a question (again).
- T v5 Window > Arrange: lines minimised windows up along the bottom.
- T v5 ease list: Precise, Close, Gentle only (again; 4.0G the same).
- T v5 inch entry: 36-1/2 gives 18; 38,5 gives 38; 65.3 gives 65 1/4 (again).
- T v5 with no printer: Error 91 GetDefaultPrinterTrap, then "unresolvable error", ends (again).
- T v5 Save/Save As greyed for a previewed sloper with our own measurements (w21). Once (w18, first
  New after a restart) they were not greyed; not chosen there.
- T AutoSketch demo File > Import of `suzyq.dxf` works ("Import DXF Control Settings": Explode Large
  Blocks, Import Visible Attributes). View Slide of `skirt.sld` works.
