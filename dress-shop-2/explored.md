# Dress Shop 2.0: what was tried

## For the writer
**Tried (2 rounds):** start; all top-menu entries; System Menu incl. Reindex and Delete; Setup through Configure (HPGL plotter, LaserJet 3, Epson FX-80); full measurement entry; copy from another user; SuperFit screens; Print Measurements; F1, F8; drafting in all 5 groups (Skirt A, Pants A, Blouse A, Dress A, Outerwear A); graphics printing (HPGL, EPS, PCX, Epson, LaserJet); character mode to printer and to file.
**Only from the program's files:** the other 28 styles, sleeve lengths and cuffs, most warnings.
**Open, most useful first:** Print > Text mode with .PRN files present (only seen empty: "No files found"); load the cut-down USER-TEST*.DBF files back into the program; PLT pair differing in one option (only the hem 16/20 pair exists); drafting from SuperFit values; Left body side; metric; fraction entry; Printer Config changes and Printer Tests; F7; PCXVIEW.
**Read for the guide:** work folder `help.txt` (LSHELP.DBF: help by screen code, incl. every style's description and the 70xx warning texts), `screens.txt` (all drafting prompts).

**Traps**
- Name field: "Press <Enter> for list".
- Measurement and System Setup screens: type, Enter; PgDn saves ("Do you want to save?(Y/N)"); Esc asks "Are you sure?(Y/N)".
- Esc on the System Menu goes to the top menu; Esc there quits to DOS (`ds2` starts it again).
- Garments need measurements from several screens: a skirt with none entered for inseam stopped with ".Meas. 31 is missing." Dresses screen says "You must enter all bodice and skirt measurements".
- A new person's seam allowance showed 0.000 on the draft screen: type 0.625.
- Graphics printing tiles the piece (join lines "10000_01-Vert @ 7.65 in.", numbered circles, last page first); EPS and PCX are miniatures, not true size. A box on the print says "This box should be 5.000 in. by 11.000 in." (check the scale).
- Reprinting to PCX asks "Overwrite file C:10000_03.PCX? (Y/N)".
- "Pause between pages" Y: "Press Enter" after every page.
- Keep `.PLT` copies before printing (printing rewrites them).
- System Setup showed "Graphic Print N" but the drafting screen still offered Y.
- The dress drafted with finish "2 Kick Pleat" (kick pleat questions asked) is labelled "Shrttail" in the print list and on the piece. Seen once.
- Help code 100 speaks of a serial number on a card; none was ever asked for.

## Menus and screens
Top menu (DS2.BAT / DSWITCH): "Dress Shop Two": Measure & Draft, Print, Configure, Quit
- [x] Measure & Draft -> System Menu
- [x] Print -> Graphics mode / Text mode ("Choose patterns to print in Graphics mode")
- [x] Print/Graphics: list of saved garments "TEST StraightR Front Fit W Zippr Back SqHem 10000 date time"; "Mark garments to print with <spacebar>, press <Esc> when finished"; Enter = list of pieces (`.PLT` names), same marking. Then per piece: "Reading C:10000_03.PLT ... Overall magnification ... Print window ... Plot area ... Output format /F8 ... Writing to printer 1 ... Press Enter". Pieces go last first.
- [x] Print/Text mode with no character-mode files: "*Warning* No files found press <Enter>". [ ] with files (NNNNN_PP.PRN) present. Character-mode garments are not in the Graphics list.
- [x] Configure: "Select Printer: Printer 1 / Printer 2", Enter -> "Choose Printer, Printer Config, Printer Tests: Text mode, Graphics Mode" (shot m1). Choose Printer: port and current brand/model shown, "Press <Enter> to view printer list"; brand list starts at the top each time, PgDn pages; Enter -> models; Enter picks; Esc three times back to the top menu (saved). Chosen this way: Hewlett-Packard / LaserJet 3, Epson / FX- 80. Same screens as `setup CC`.
- [x] Quit / Esc at top menu returns to DOS (Esc seen)

System Menu: "A. MAIN MENU, B. SYSTEM SETUP, C. REINDEX, D. DELETE, Esc. QUIT"
- [x] A Main Menu
- [x] B System Setup (seen; PgDn:Save): New User Defaults: Print side (R/L), Seam allowance; Computer Configuration: Monitor Type (C/M), Graphic Print (Y / N=Char Mode; showed N), Char. output (F/P), Active Printer (1/2), Printer 1 Scale 1.000, Printer 2 Scale, Pattern printed by: (text put on every piece, help).
- [x] C Reindex: runs at once on pressing C, no question and no message; the .NTX files are rewritten (help: after a crash, or if users and measurements don't match)
- [x] D Delete: "Person's name" (Enter for list), then "ARE YOU SURE YOU WANT TO DELETE TEMP?  N"; Y, Enter. The record is removed from USER.DBF (not just flagged).

Setup (`setup CC`): [x] "Select Printer": Printer 1 / Printer 2; menu "Choose Printer, Printer Config, Printer Tests: Text mode, Graphics Mode"
- [x] Choose Printer: port LPT1/COM1/COM2, brand list (PgDn 13 a page; letters don't jump), model list. Chosen: Generic HPGL Plotter, 36"capy RightOrig 36x48. Esc saves.
- [x] Printer Config (seen): Text or Graphics Mode (T/G), Color or Mono display (C/M), Paper Feed Style (C/S), Pause between pages (Y/N), Wide or Narrow paper (W/N), Printer similar to, Color Selection, Print Command prefix, postfix, "Extra" commands, Data Drive Letter, Plot Scale 1.000.
- [ ] Printer Tests (TTEST1PG.PLS, TTEST4PG.PLS are the test plots)
List has (PRTLIST.DBF): dot matrix, HP LaserJet and PCL lasers, PostScript, "PostScript EPS File 300/600" (brand Adobe), "ZSoft PCX File", HPGL plotters (HP 7475A, DraftMaster, DMP61/62, generic 12x9 to 36x48), Video Screen.

Main Menu: "A. MEASUREMENTS, B. SELECT GARMENT, C. PRINT MEASUREMENTS, Esc. SYSTEM MENU"
- [x] A (asks the name; new name creates; strings show "Do you want to copy from another user" / "Name to copy from" [ ])
- [x] B
- [x] C Print Measurements: name field, Enter -> list "Choice letter or  Esc:Quit"; the letter prints at once to the printer, 4 pages (profile, BODICE, SKIRT, PANT ...), no question. With Char. output P no MEAS_REP.PRN was written (the help names that file). Sample: testdata/TEST-hem16-measurements-print.txt

Measurements Menu (labels in ../notes/format.md)
- [x] A User Setup: Body side (R/L), Measure by (R=Regular by halves, S=SuperFit quarters), Seam allowance (5/8 = 0.625), Floor to hem (Dress and Skirt), Date ##/##/##, Height #'##", Weight ###
- [x] B Bodice: columns FRONT, BACK, CIRCUM/TOT; 1-13, 21-25
- [x] C Skirts: 5, 9, 21-29, 40, 41
- [x] D Pants: 5, 9, 21-38, 40; "ALWAYS USE LARGEST SIDE"
- [x] E Dresses: 39, 40, 41
- [x] F Sleeves: 13-20; "ALWAYS USE LARGEST BODY SIDE"
Entry format "##-#/#" (inches and a fraction, up to 99). Only check at entry (from STATREAD): value below 1 -> "Must Enter". Later checks (help 7001-7027): quarters must add to the total within 1/4 in, full length > centre length, shoulder slope / side length / bust depth ratios ("Unusual ..."), darts under 3/8 in not made.

## Keys, SuperFit, copying (round 2)
- [x] F1: help box for the current screen, bottom "Esc:Exit, F1:F-Keys, F10:Print". F1 again: "AVAILABLE COMMANDS F1 - Help, F7 - Print Menu, F8 - View Options" (shot f1f1). F10 prints the page as text with a form feed.
- [x] F8 on a designer menu: a picture sheet of that option ("Neckline Menu", 1 Jewel ... 6 Sweetheart), "Press a key to continue..." (shot dr3). [ ] F7
- [x] Choosing Dresses or Outerwear in the Garment Menu shows a picture page of the styles: "Choices are: A B C ... Type your choice ( <Esc> to back up)" (shots dr1, owm)
- [x] New name -> "Do you want to copy from another user  N": Y, Enter -> "Name to copy from" (Enter for list); then the Measurements Menu
- [x] SuperFit: User Setup "Measure by" S, save. Bodice screen then has FRONT-LT, FRONT-RT, BACK-LT, BACK-RT, CIRCUM/TOT, and copied halves are shown split in quarters (testdata/superfit-bodice-screen.png). [ ] entering and drafting from different quarters

## Garments and styles (menus in MEASDRAF.EXE; [x] = drafted)
- Blouses: [x] A Basic Bodice, [ ] B Unfitted Shirt, C Fitted Shirt, D Shell, E Oversized, F Princess bodice
- Skirts: [x] A Basic Straight, [ ] B A-line, C Three-Tiered, D Circle, E Box Pleat, F Knife Pleat, G Wrap, H Flared
- Pants: [x] A Basic Trouser, [ ] B Tapered/Jean, C Warm-Up, D Leggings, E Slack, F Culottes
- [x] Dresses: [x] A Basic Sheath, B Basic Shift, C Shirt Dress, D Wrap-Around, E A-Line, F Shirtwaist, G Blouson, H Princess
- [x] Outerwear: [x] A Blazer-Fitted, B Blazer-Unfitted, C Double Breasted, D Cape, E Vest-Fitted, F Vest-Unfitted
34 styles in 5 groups.

## Designer menus (number keys; greyed entries don't apply)
Welcome box first ("press Enter to select the defaults"). Bottom line: F1:Help, F7:Print Menu, F8:View options.
- Blouses, Dresses: NECKS 1 Jewel, 2 Scoop, 3 Boat, 4 Vee, 5 Square, 6 Sweetheart; COLLARS 1 None, 2 Standard, 3 Straight, 4 Mandarin (help also names Fold Over, Peter Pan); CLOSURES 1 None, 2 F Button, 3 F Zipper, 4 B Button, 5 B Zipper; SLEEVES 1 Sleeveless, 2 Strt wDart, 3 Strt noDrt, 4 Shirtmaker, 5 Gathered; FINISH 1 Square, 2 Shirttail (dresses: 1 Std Hem, 2 Kick Pleat)
- Skirts: WAISTBANDS 1 None, 2 Fitted, 3 Elastic; CLOSURES 1 None, 2 Button, 3 Fly, 4 Zipper (None greyed with Fitted); PLACEMENT 1 None, 2 Front, 3 Back, 4 Left, 5 Right (Fly: Front only); FINISHES 1 Square Hem, 2 Kick Pleat
- Pants: WAISTBANDS as skirts; CLOSURES None, Fly, Zipper; PLACEMENT as skirts; LENGTH 1 Ankle/Full, 2 Capri, 3 Toreador, 4 Ped Pusher, 5 Knee, 6 Bermuda, 7 Jamaica (help adds standard shorts); FINISHES None, Cuff
- Outerwear: NECKS Jewel, Scoop, Vee; LAPELS None, Notch, Clover; CLOSURES Open, F Button, F Zipper; SLEEVES None, 1-Piece, 2-Piece; FINISH Square, Points, Curve
- Sleeve length (prompt in PATTERNS): 2 Short, 3 Elbow, 4 3/4, 5 Normal Wrist; cuff A Hem only, B Elastic, E Standard-Square, F French-Square, G French-Pointed

### Drafted in round 2
- [x] Dress Basic Sheath: 4 Vee, 1 None (Mandarin greyed with Vee), 5 B Zipper (closure None greyed), 1 Sleeveless, 2 Kick Pleat. Ease shown: bust 2.5, back 1.0, waist 1.0, hip 2.0, bicep 1.0, crotch 0.75, thigh 2.0, calf 2.0. Pieces L/R Front, L/R Back (R = Y). Then "We recommend bottom of this neckline be 3.000 below jewel neck. How far below jewel do you want? 3.000", "Standard hem allowance is 1.000 / Type in 0.000 for no hem...", "Standard kick pleat height= 8.000, width= 3.000. Type your preference (at least .25) Height: Width:". Saved 10004_01 front, _02 back.
- [x] Blazer-Fitted: 3 Vee, 2 Notch, 2 F Button, 3 2-Piece (sleeve None greyed), 1 Square (Points greyed). Pieces L/R Sleeve, Front, Back. "Standard button overlap= 1.500", hem 1.000. Warning: "We shifted the sleeve's top notch -1.420 to accomodate sleeve fitting ... Front bust quarter (9.917) may be too small compared to the back quarter (9.333). Press spacebar to continue..." Saved 10005_01 sleeve, _02 front, _03 back.

## After the options: questions, in order (Enter = next, PgDn = continue, Esc = quit)
- [x] Seam allowance ("To eliminate seams, type 0.000")
- [x] Wear ease, 8 values: Bust, Across Back, Waist, Hip, Bicep, Crotch Depth, Thigh, Mid Calf. Skirt and bodice defaults 2.5, 1.0, 0.0, 2.0, 1.0, 0.75, 2.0, 2.0; trousers all 0. "design ease" is built in besides; negative ease allowed for pants.
- [x] Pieces (Y/N per piece and side, Waistband), "Do you want to use graphic printing mode?" Y, "Okay?"
- [x] Skirt: "2 dart skirt or a 1 dart skirt" (2); fitted waistband width 1.250; hem 2.000; front dart depth 4.000; back dart depth 4.800. Fly: zipper length 7.000. Trousers: "1 dart of = 1.67" or 2 darts, each 0.83", depth 4.000.
- [ ] Other prompts (screens.txt): neckline depth, collar width, button size and overlap, elastic width, cuff height, kick pleat height and width, vest point, pants distance off floor
- [x] Each piece drawn in green, "(Mode: Graphics) Do you want to Save? Y - save this piece and continue / N - don't save / Esc - Return to Designer Menus. Saved pieces can be printed using commands in the Dress Shop TWO Print Menu." Y writes NNNNN_PP.PLT. [ ] N, Esc
- [x] Character mode: on the Pieces screen answer "graphic printing mode?" N (Enter moves L Front, L Back, R Front, R Back, graphic, Okay; PgDn continues). Each piece: "(Mode: Character) Do you want to Print? Y - print this piece and continue / N - Don't print this piece but continue / Esc - Return to Designer Menus". No .PLT. With System Setup Char. output P it goes straight to the printer in strips ("Strip 1 Page 1 R  Skirt  StraightR Front  No WB ..."), drawn with * and .; with F it writes NNNNN_PP.PRN in C:\\DRESS2. Skirt A defaults seen here: no waistband, Button, Front, Square Hem.
- [x] "Garment Complete. Press space bar to continue..." (space -> top menu)
- [x] Warnings seen (bodice, TEST): "We shifted the sleeve's top notch -1.684 ... Front bust quarter (9.917) may be too small compared to the back quarter (9.333)"; "We shortened your side seams by 1.537 to accomodate sleeve measurements ... bicep (12.000) too big or sleeve cap (5.000) too small". Space continues; the warning is also written on the piece.

## Files and other programs on the disks
- [x] Disk file UTILITY.LZH holds TTEST1PG.PLS, TTEST4PG.PLS, SNOOP3.COM (DOS checks used by DS2.BAT), DBV.EXE, 411.EXE, PPD.EXE (PrintGL printer driver by Ravitz Software: turns the HPGL pieces into printer, EPS, PCX output), ED.EXE, EZGRP.EXE, DS2.ICO. DBV, 411, ED, EZGRP not run.
- [ ] PCXVIEW.EXE (DS2.BAT shows the logo with `PCXVIEW EZILOGO.PCX 30`); PCXFILE1/2.LZH = the A1..E5.PCX pictures, presumably for F8
- PLTPRINT.EXE, MAKEPPD.EXE, PPD.EXE in C:\DRESS2, not run by hand. USER.LZH = factory LSSYSTEM.DBF and USER.DBF (with SAMPLE A, B, C).
- AKIRA.COM: never run.
