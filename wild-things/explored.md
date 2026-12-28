# Wild Things! 1.0: everything there is, and what has been tried

`[x]` tried (what happened is written), `[h]` known from the help or the program's files only,
`[ ]` open. Screenshots are in `~/work/wild-things/shots/`; help text in `.../help/`.
How to drive it and where to click: `how-to.md`.

## A. Start and welcome screen

- [x] Setup: Welcome, Read Me File, Choose Destination Location (`C:\WGWildThings`), Start
      Installation, Installation Complete (`install01`-`05`). Read Me: freeware, "fully
      functioning", patterns may not be sold, items sewn from them may. Desktop and Start menu
      shortcuts "Wild Things!".
- [x] Welcome window "Welcome to Wild Things! by Wild Ginger Software, Inc." (`welcome`), four
      buttons; **Create Wild Things!** has the focus at start, so Enter goes on.
  - [x] Create Wild Things! -> main screen (`main01`)
  - [x] Wild Ginger on the Web -> box "Wild Ginger's Wild Things!": "Please make certain that you
        are connected to the internet." OK -> the web browser is started. With no browser:
        "Error #11:  Error opening link." (`w-web`, `w-web2`)
  - [x] More Fun Stuff -> a screen of links (`w-altm`): "Please make certain that you are
        connected to the internet before choosing a link." / "Please visit the websites below for
        embroidery design images that can be used with Wild Things!": Singer Sewing Machine Co.
        (www.singershop.com/dealer_line/index.html), The Martha PullenCo. (sic;
        www.marthapullen.com), Cactus Punch (www.cactuspunch.com), Oklahoma Embroidery Supply and
        Design (www.oesd.com); and for "...fabrics, notions, and trims...": The Rainshed
        (www.therainshed.com), The Green Pepper (www.thegreenpepper.com). Button **Back**
        returns (Alt+B; Escape does nothing). The sites were not visited.
  - [x] Exit -> closes at once
- [x] Keyboard: Alt+C, Alt+W, Alt+M, Alt+E press the four buttons; the plain letters do nothing;
      Escape does nothing. Tab goes Create -> Web -> More Fun Stuff -> Exit -> the Wild Ginger
      logo (clicking the logo does nothing) -> Create (`w-tab1`-`4`, `w-logo`).
- [x] Closing: the window's X and Alt+F4 close without any question (also on the main screen).
- [x] Window: opens maximised. It can be restored and resized, but the panel inside stays
      788 x 515 pixels, nothing reflows, a small window just cuts it off; it needs a screen of
      about 800 x 600 (`m-restore`, `m-resized`).
- [x] At start **Sun Hat** (22, 4, 4) and **No Pocket** are already selected (`main`).
- [x] Main screen keyboard: Tab goes from the radio buttons to Around Head, Brim Depth, Band
      Height (arrows change them). F1 does nothing. No way to the menu links by keyboard was
      found.

## B. Main screen menu (title "Wild Things!", menu heading "Patterns")

- [x] Print -> "Print Setup", then the Print screen (section H)
- [x] Embroidery -> "Embroidery Planning" screen (section I)
- [x] Sewing Inst. -> opens `C:\WGWildThings\WildThingsSewingHelp.pdf` in the system's PDF
      reader. With none installed **nothing happens, no message** (`sew-click`). [ ] With a
      reader: not tried (nothing may launch here); the file was read instead (section K).
- [x] Help -> the same with `WildThingsHelp.pdf` (`help1`, `help-click`)
- [x] Units -> box "Set Drawing Units": radios Inches (default) / Centimeters, one button, Save.
      No close button; Escape does nothing (`units1`). What it changes: "Units" below. The help
      says the menu item "toggles".
- [x] About -> "About Wild Things!": "Copyright (c) 1998 -2003 ... All Rights Reserved.
      Software Written and Developed by: Lisa Shanley, Ph.D. www.wildginger.com", licence text,
      Close (`about1`)
- [x] Exit -> closes at once, no question
- [x] The three preview windows: large (pattern pieces, top), lower left (pocket), lower right
      (sketch). **The mouse wheel zooms** each (up in, down out); the zoom of the pattern window
      stays when another style is chosen. Click, double click, drag and middle drag do nothing
      (`pv-*`).
- [x] **Trap: a right click in the sketch window (lower right) ends the program** without any
      message (several times, Sun Hat and Tote Bag; a stack overflow, apparently in the CAD
      control; also after zooming: stage 4 checked the process, which was dead although the
      window stayed painted, so the earlier "survived once" was a misreading). Right click on the other two
      windows is harmless. Seen under wine; [ ] on real Windows.

## Settings in general (stage 2)

- [x] Choosing a style enables only its own settings; the others are grey (they keep showing
      whatever they last held). The patterns redraw at once. All 31 styles clicked (`st-*.png`,
      Print screens `pr-*.png`).
- [x] **Hat** (Around Head, Brim Depth, Band Height) and **footwear** values are kept when you
      change to another style of the group. **Diameter** goes back to 5 each time Ear Muffs is
      chosen (set 20, Sun Hat, Ear Muffs: 5). **Wrap** and **bag** settings go back to the new style's own defaults every time a style is
      chosen (Tote height 10 -> Gym Bag -> Tote = 12 again; Cape length 40 -> Shawl -> Cape = 35).
      Pocket values and the Flap tick are kept across pocket styles and accessories.
- [x] Lists (both ends photographed for every setting of every style, `l-*-top/bot.png`,
      `c-*.png`): Around Head **7 to 30 in steps of 0.5**; Brim Depth, Band Height, Diameter (ear
      muffs) **1 to 20**; wraps Finished Length **10 to 50**; Finished Width **5 to 25** (Evening
      Wrap, Tunic, Apron, Shawl) or **20 to 75** (Poncho, Cape); bag Height **1 to 40**, Width
      **1 to 30**, Depth **1 to 20**, Diameter **1 to 20**; footwear Length **5 to 15**, Width
      **3 to 7**; pocket Height and Width **2 to 15 in steps of 0.5**.
- [x] The box looks typable but typed characters do nothing (digits over a selected value,
      `ty1`-`ty5`). Delete empties the box (patterns unchanged, `ty6`). Choose from the list, or
      click in the box and use Up/Down/PageUp/PageDown, which redraw at each step. After the
      program has filled in a default, the first arrow press does not count from the shown value
      (Tote 12: Down three times gave 10 once; in stage 4 the first Down gave 1, later 2).
- [x] Before any style of the group is chosen the grey boxes show: Diameter 10 (it becomes 5
      when Ear Muffs is chosen), wraps 20 x 15, bags 12 x 15 x 2, diameter 4, footwear 9 x 5,
      pocket 4 x 3.
- [x] All values above are inches (the default). Centimetres: see "Units" below.
- [x] Emptied box (Delete), then Print or another style: no message; the last value is still
      used and printed on the style sheet (`em1`-`em3`).

## Units (group B item, tried for the settings' sake)

- [x] Units -> Centimeters -> Save: every box shows cm at once: defaults Around Head 55.88
      (shown "56" or cut off), Brim and Band 10, Diameter 25 (13 once Ear Muffs was chosen),
      wraps 51 x 38 greyed, bags 30, 38, 5, diameter 10, footwear 23 x 13, pocket 10 x 7
      (`cm1`).
- [x] Lists in cm (`m-cm`, both ends of one example each): Around Head **17.78 to 75.78 in
      steps of 0.5**; Brim, Band, Diameter **3 to 51**; Finished Length **25 to 127**; Poncho
      width **51 to 191**; bag Height **3 to 102**, Width **3 to 76**, Depth **3 to 51**; footwear
      Length **13 to 38**, Width **8 to 18**; pocket Height and Width **5 to 38**. Whole cm steps.
      (Widths of the other wraps and the yoga diameter were not looked at in cm.)
- [x] The pattern files do **not** change: Sun Hat, Tote, Slippers and Patch pocket saved in cm
      have the same coordinates (inches) as in inch mode. The style sheet is in cm: "Around
      Forehead = 55.88", "Seam Allowance = 0.9525" (`testdata/pairs/SUNHAT-CM*`); the slippers
      sheet showed 89 x 152 (the Poncho's wrap values, the bug above).
- [x] **Not remembered:** after a restart the program is in inches again, also after Save and a
      clean Exit from the menu.
- [x] **Trap: changing units resets every box to its default** (22, 4, 4 or the cm equivalents),
      **but the pattern keeps the old sizes** until a style or setting is chosen again. Seen:
      head set to 30, Units -> cm: box shows 56, style sheet "Around Forehead = 55.88", crown
      still radius 4.775 (= 30 / 2 pi); back to inches: box and sheet 22, pattern still 30.
      After choosing Beret, then Sun Hat, it was 22 again (`s30-cm`, `s30-in`; checked in the
      files). Choose units first, then the sizes.
- [x] In cm mode the Print screen's "Page Area" is still in inches and the print is still true
      size (`testdata`; `sc-*` screenshots).

## C. Hats

Defaults: Around Head 22, Brim Depth 4, Band Height 4, Diameter 5. Each style was saved
(`testdata/styles/`). Piece names are as written in the files.

| Style | Enabled settings | Pieces (label exactly) | Sketch / notes |
|---|---|---|---|
| Sun Hat | Around Head, Brim Depth, Band Height | Sun Hat Brim - Cut 2; Sun Hat Crown - Cut 1; Sun Hat Band - Cut 1 | crown circle circumference = Around Head (radius 3.501 at 22) |
| Beret | Around Head, Band Height | Beret Band - Cut 1 (curved); Beret Crown - Cut 1; Beret Lower Band - Cut 1 | |
| Baseball Hat | Around Head, Brim Depth, Band Height | Crown Front - Cut 2; Crown Side - Cut 2; Crown Back - Cut 2; Brim - Cut 2; Tie - Cut 2 | sketch with tie at the back; the five pieces in file: no separate band piece label (the rectangle is "Tie - Cut 2") |
| Visor | Around Head, Brim Depth, Band Height | Visor Brim - Cut 2; Visor Band - Cut 1 | |
| Ear Muffs | Around Head, Diameter | Ear Muff - Cut 4; Front Headband - Cut 1; Back Headband - Cut 1 | |
| Ear Warmers | Around Head, Band Height | Ear Warmers - Cut 2 on CF Fold (marks CF, CB) | |
| Ski Hat | Around Head | one piece: Hat / Cut 1 on Fold / 3 in (7.5 cm) Hem / Foldline | |
| Rain Hat | **none** | Rain Hat - Cut 2; Rain Hat Drawstring - Cut 2 | has a dart |
| Newsboy Cap | Around Head, Brim Depth, Band Height | Crown - Cut 8; Newsboy Hat Brim - Cut 2; Newsboy Hat Band - Cut 1 | |

- [x] Style sheet names: "Sun Hat", "Beret", "Baseball Hat", "Visor", "Ear Muffs", "Ear
      Warmers", "Ski Hat", "Rain Hat", "Newsboy Cap"; lines "Around Forehead", "Brim Depth",
      "Band Height", "Hat Diameter", "Seam Allowance = 0.375". Only enabled settings are listed.

- [x] What each setting changes (each saved at default and with one setting raised, pieces
      compared in the files; sizes include 0.375 seam on each side):
      Around Head 22->24: all pieces of the style (Sun Hat band 22.75->24.75 long, crown across
      7.75->8.39, brim 15.75->16.39); Ear Muffs: only the headbands (longer), not the muff.
      Brim Depth 4->6: only the brim (Sun Hat, Baseball, Visor, Newsboy).
      Band Height 4->6: Sun Hat, Visor, Newsboy: only the band; Ear Warmers: the piece gets
      taller; Baseball Hat: the three crown pieces get taller; Beret: Beret Crown and Beret Band
      get bigger.
      Diameter 5->7: muff 5.75->7.75 across, **both headbands 2 inches shorter**.
- [x] **Trap:** Ear Muffs with a big Diameter: front headband = 12 - D and back = 10 - D inches
      (at head 22, without seam: 7 and 5 at D=5). From D=10 up they become zero or negative and
      are drawn mirrored; D=20 was accepted without a word (`ex-muffs-d20`).

## D. Wraps

| Style | Default length x width | Width list | Pieces |
|---|---|---|---|
| Evening Wrap | 50 x 15 | 5-25 | Evening Wrap - Cut 2 (buttonhole mark near the point) |
| Tunic | 25 x 12 | 5-25 | Tunic Front - Cut 2; Tunic Back - Cut 2 on CB Fold |
| Poncho | 35 x 60 | 20-75 | Poncho - Cut 2 on CF Fold; Poncho Collar - Cut 2 on CB Fold |
| Apron | 35 x 20 | 5-25 | Apron - Cut 1; Tie Ends and Neck Strap - Cut Three |
| Shawl | 30 x 15 | 5-25 | Shawl - Cut 4 |
| Cape | 35 x 60 | 20-75 | Cape - Cut 4 |

- [x] Both settings enabled for all six. Style sheet lines "Finished Length", "Finished Width".
- [x] "Shrug - Cut 2" and "Skirt Overlay" are in the exe, but no saved file of any style has a
      piece with those labels (nor "Pocket Bag", "Pocket Welt"). "BeachBag" is only a name in the
      exe; there is no such button.
- [h] The help's "Vest" (length and width meanings) has no button; Tunic, Poncho, Cape are not in
      the help.

- [x] What the settings change: Finished Length changes the main piece's length only (Tunic
      front and back; Poncho body, not the collar; Apron body, not the ties). Finished Width
      changes the width; on the Shawl a greater width also makes the piece longer (52.9 -> 55.9
      for width 15 -> 20). The Poncho Collar keeps its size.
- [x] No checking: Evening Wrap at length 10, width 15 is accepted and drawn as a lobed shape
      (`ex-ew-len10`).

## E. Bags

Defaults (grey = not enabled):

| Style | Height | Width | Depth | Diameter | Pieces |
|---|---|---|---|---|---|
| Tote Bag | 12 | 15 | 3 | - | Tote Bag Side - Cut 2; Tote Bag Bottom and Side Panel - Cut 1; Tote Bag Straps - Cut 2 |
| Gym Bag | 10 | 25 | 3 | - | Gym Bag Side - Cut 2; Gym Bag Top and Side Panel - Cut 2 (mark "Zipper Placement"); Gym Bag Bottom - Cut 1; Gym Bag Straps - Cut 2 |
| Yoga Mat Bag | 20 | - | - | 4 | Yoga Mat Bag - Cut 1; Yoga Bag Bottom - Cut 1; Yoga Bag Straps - Cut 1 |
| Waist Wallet | 4 | 7 | - | - | Waist Wallet - Cut 2 (with "Zipper Length - 5"); Welt Opening - Cut 2; Waist Wallet Straps - Cut 2 |
| Back Pack | 14 | 16 | 3 | - | Back Pack Body - Cut 2; Back Pack Flap - Cut 2; Bag Bottom and Side Panel - Cut 1 |
| Evening Bag | 6 | 9 | - | - | Evening Bag - Cut 2; Ruffle - Cut 1; Strap - Cut 1 |
| Shoulder Bag | 10 | 12 | - | - | Shoulder Bag Body - Cut 2; Shoulder Bag Flap - Cut 2; Shoulder Strap - Cut Two; Shaped Shoulder Strap - Cut Two |
| Travel Tote | 15 | 25 | 3 | - | Travel Tote - Cut 1, "Cut webbing for straps - 96 IN"; red fold lines |
| Drawstring Bag | 10 | 7 | - | - | Drawstring Bag - Cut 2; Drawstring Bag Lining - Cut 2; Drawing - Cut Two (sic) |
| Carrying Case | 7 | 3 | - | - | Carrying Case - Cut 2; Tab - Cut Two |
| Ergo Bag | 20 | 10 | 3 | - | Ergo Bag Body - Cut 2; Bag Bottom and Side Panel - Cut 1; Ergo Bag Front Pocket - Cut 2; Welt Opening - Cut 2; Bag Side Pocket - Cut 1; Straps - Cut 1 |
| Clutch Purse | 6 | 9 | 2 | - | Clutch Purse - Cut 2; Clutch Purse Bottom - Cut Two; Strap - Cut 1 |
| Tie Bag | 6 | 9 | 2 | - | Bag Body- Cut 4 (sic); Bottom Panel - Cut 1 |

- [x] Style sheet lines "Bag Height", "Bag Width", "Bag Depth", "Bag Diameter"; names as in the
      table ("Carrying Case", "Clutch Purse", ...).
- [x] Pockets that come with a bag: the Ergo Bag has front and side pocket pieces (and a welt
      opening), the Waist Wallet a welt opening. The sketches of Tote, Gym and Yoga Mat Bag show
      a pocket too, but their pattern files have no piece for it (choose one under Pocket).

- [x] What the settings change (from the files): Tote: Height -> side and bottom/side panel,
      Width -> the same two, Depth -> panel width only. Gym: Height -> side and top panel;
      Width -> side, bottom, top; Depth -> bottom and top panel widths. Straps of Tote and Gym
      keep their size. Yoga Mat: Height -> bag and strap; Diameter -> bag and bottom circle.
      Waist Wallet: Height -> wallet; Width -> wallet, welt, zipper length (= width - 2), and
      the waist straps get **shorter** as the wallet gets wider. Back Pack: all three pieces for
      Height and Width, flap and panel for Depth. Evening: Height -> bag; Width -> bag and
      ruffle (27.75 -> 33.75). Shoulder: body and flap; Width also the shaped strap. Travel
      Tote: the one piece for all three; the label "Cut webbing for straps - 96 IN" becomes
      104 IN at width 28. Drawstring: bag and lining; Width also the drawstring. Carrying Case:
      case only (tab fixed). Ergo: all pieces except Straps (Depth: panel, side pocket). Clutch:
      Height -> purse; Width and Depth -> purse and bottom. Tie Bag: Height -> body; Width and
      Depth -> body and bottom. Strap pieces of Evening and Clutch never change.
- [x] No checking: Tote 1 x 1 gives 1.75 inch pieces with full-length straps; Waist Wallet
      width 1 gives "Zipper Length - -1" (`ex-tote-1x1`, `ex-ww-w1`).

## F. Footwear

Slippers and Thongs: Finished Length 9, Finished Width 5 (values shared and kept between
them). Booties: **no setting** (both boxes grey).

- [x] Slippers: Slipper Bottom - Cut 4; Slipper Top - Cut 4.
- [x] Thongs: Thongs Bottom - Cut 4; Thongs Top - Cut Two; Loop - Cut Two.
- [x] Booties: one fixed drawing with sizes S, M, L nested ("S", "M", "L" at the top), from the
      maker's `Booties.vcd`: "Slippers / Cut 2 on Fold / 3/8" (1 cm) Seams" and "Slipper Sole /
      Cut 2 / 3/8" (1 cm) Seams", "CB", "CF", "Elastic Placement Line", "Ankle Line". You cut on
      the line of your size; nothing is chosen in the program. Style sheet: "Style = Booties" and
      seam allowance only.
- [x] **Bug:** the style sheet of Slippers and Thongs prints "Finished Length" and "Finished
      Width" from the **Wraps** boxes, not the footwear boxes: 20 and 15 after a fresh start,
      35 and 60 after Cape had been used, while the footwear boxes showed 9 x 5 (and 6 x 7).
      Seen repeatedly, also after a restart. The pattern pieces follow the footwear boxes.

- [x] Length lengthens the soles and the Slipper Top (not the thong strap). Width widens the
      soles and the Slipper Top and lengthens the Thongs Top (strap). The thong Loop never
      changes.

## G. Pocket

Choices: No Pocket (default), Patch, Pleated, Chevron, Bellows, Pouch, Tulip, Round, Slant,
Tucked, Accordian (sic), Square Cargo; check box Flap. Height 4, Width 3 by default. The pocket
is shown in the lower left window, written to `pocket.las`, and gets the POCKET tab on the Print
screen; the style sheet adds "Pocket Style", "Pocket Height", "Pocket Width". The sketch does
not change. Each was saved with and without flap (`pk-*.png`, `testdata/pockets/`). A pocket can
be chosen with any accessory (tried with Sun Hat and Tote Bag).

| Choice | Pieces (cut size at 4 x 3, inches, from the file) |
|---|---|
| Patch | "Patch Pocket" 3.75 x 5.75, rounded bottom corners, hem line |
| Pleated | labelled **"Tucked Pocket"** (the program's mistake), 5.25 x 5.75 |
| Chevron | "Chevron Pocket" 3.75 x 6.83, pointed bottom |
| Bellows | "Bellows Pocket" 5.75 x 5.75 |
| Pouch | "Pouch Pocket" 6.05 x 3.82 and "Pouch Pocket Band" 3.75 x 1.75 |
| Tulip | "Tulip Pocket" 3.80 x 4.88 |
| Round | "Round Pocket" 5.31 x 4.75 (wider than the width set: a circle with a flat top) |
| Slant | "Slant Pocket" 3.75 x 6.14, slanted top |
| Tucked | "Tucked Pocket" 5.25 x 5.75, more lines than Pleated |
| Accordian | "Accordian Pocket" 9.75 x 8.75, zigzag lower edge |
| Square Cargo | "Square Cargo Pocket" 3.75 x 4.75, one corner cut off |

- [x] Flap: adds "Upper Flap", a flap with a pointed lower edge, finished width = pocket width;
      at 4 x 3 the straight sides are 1.333 (= height / 3) and the point adds 1 inch.
- [x] **Flap is independent of the pocket choice.** With No Pocket the Flap box can be ticked
      (a flap alone is drawn, POCKET tab, `pocket.las` holds only the flap; `fl1`, `nf2`). If you
      choose No Pocket while Flap is ticked, the box goes grey but stays ticked and the flap is
      still drawn and printed (`pp5`, `nf1`). Untick Flap before choosing No Pocket.
- [x] The style sheet says nothing about the flap.
- [x] The Flap box is usable at start without a pocket, but goes grey when you choose No Pocket
      after having had a pocket (ticked or not).
- [x] Pocket Height 4->6 makes the Patch piece 2 inches taller, Width 3->5 2 inches wider. The
      Patch piece at 4 x 3 is 3 x 5 to the seam line: 4 finished plus a 1 inch hem.
- [x] On the POCKET tab, Page Select and Piece Select are grey (`nf2`).

## H. Print (menu Print)

### Before the Print screen

- [x] **The files are written the moment Print is clicked**, before anything is answered
      (section J).
- [x] "Print Setup": the standard Windows box (Name, Properties, Paper Size, Source,
      Orientation, OK, Cancel). The sizes offered come from the printer driver (here A4, A5,
      envelopes, Executive, B5, Tabloid, US Legal, US Letter). **Cancel still opens the Print
      screen** (`ps-setup`, `ps-cancel`, `papers`).
- [x] **No printer installed:** "Before you can perform printer-related tasks such as page setup
      or printing a document, you need to install a printer..." then "Run-time error
      '-2147417848 (80010108)': Automation error" and the program ends (`noprn*`). [ ] on real
      Windows.

### Print screen (title "Print : PATTERNS", "Print : POCKET" or "Print : STYLESHEET")

- [x] Tabs PATTERNS, POCKET (only with a pocket or flap), STYLESHEET. Pages show as red dashed
      tiles. Tooltips: "Rotate", "Flip X", "Flip Y", "Print Setup", "Print" (`tip1`-`4`).
- [x] Scale list: **Full Scale** (at start), Half Scale, Quarter Scale, Fit to Paper. Sun Hat 22
      on US Letter portrait: 8 pages (4 x 2), 2 (2 x 1), 1, 1 (`sc-*`). Quarter and Fit grey
      out Page/Piece Select, rotate and the flips. The scale applies to all tabs (at quarter the
      style sheet is tiny).
- [x] **Full Scale is true size**: crown circles in the PostScript have radius 3.501 and 3.876 in
      (= 22 / 2 pi, plus 0.375). Half 1.751, Quarter 0.875, Fit 1.042 (about 30 percent).
      [ ] Not measured on paper.
- [x] Page Select: click a tile -> yellow; click again -> white. Only yellow tiles print; with
      none yellow all print. The footer keeps each tile's Col and Row and renumbers "1 of 2"
      (`pg-*`). **Trap: yellow tiles stay, and still limit the print, after going back to Piece
      Select.**
- [x] Piece Select (at start): click inside a piece -> red (several can be red); click outside
      the pages to deselect; press and drag to move (a slow drag). Pieces may overlap without
      warning; the tiles and page count are worked out again (8 -> 6 pages) (`pc-*`).
- [x] Rotate: 90 degrees counterclockwise. "Flip X" turns upside down, "Flip Y" left to right
      (the help calls them Flip Horizontal and Flip Vertical) (`pc-*`, `arr-*`).
- [x] The arrangement is **not saved and not written to any file**: after Close, the Print screen
      starts again with the original layout, Full Scale and Normal line width.
- [x] All to Black: everything prints black (`blk`, `style-blk`).
- [x] Line width: Normal, Medium, Bold = 1, 2, 4 printer dots at 300 dpi (corner marks 3, 4, 6);
      shown on screen too (`lw-*`).
- [x] Print Setup button (printer icon): the same Windows box. Paper size and orientation are
      kept until the program ends. Sun Hat 22: Letter landscape 6 pages, "Page Area: 10.66  X
      8.16"; A4 portrait 8 pages, 7.93 X 11.36 (`land`, `a4`). The help says some drivers need
      this box opened again before pieces will move. [ ] The driver's Properties pages, custom
      or banner paper (help: patterns can be printed in one long strip if the driver can).
- [x] Print button -> box "Print": "Drawing: PATTERNS.las / Printer: Paper / Pages: 8 / Page
      Area: 8.16  X 10.66 / Are you ready to print?" Yes, No, Cancel; No and Cancel print
      nothing (`print03`, `pm-cancel`).
- [x] On paper: a filled black square in each corner of every page, footer "PATTERNS -- Col: 1
      Row: 1 -- 1 of 8". Pages are numbered down each column, then the next column. On Letter the
      tiles step 8.08 x 10.62 in, so neighbours overlap by about 0.08 x 0.04 in
      (`testdata/printed/`).
- [x] STYLESHEET tab: "Wild Things! / Wild Ginger Software, Inc. / Copyright: 1998-2003 /
      Date: ..." and "Style = Sun Hat, Around Forehead = 22, Brim Depth = 4, Band Height = 4,
      Seam Allowance = 0.375" plus the sketch; one page, footer "STYLESHEET -- Col: 1  Row: 1
      -- 1 of 1"; Page/Piece Select greyed (`style1`, `style-full`). Each tab is printed
      separately.
- [x] Right click on the Print screen is harmless.
- [x] Close -> main screen
- [x] Seam allowance: no control; every style sheet says 0.375 (0.9525 in cm), and the outlines
      are offset by 0.375 in.

## I. Embroidery Planning (title "Embroidery Planning", menu heading "Embroidery")

Menu: Back, Open Image, Scale Image, Rotate Image, Copy Image, Flip Horz., Flip Vertical, Zoom
All, Zoom Win, Zoom In, Zoom Out, Group, Ungroup, Print Pattern, Help, Exit Program. Test files:
`testdata/embroidery/`, all with our own pictures.

- [x] Opens with the current pattern pieces and the pocket, if any (`emb1`, `emb-pk`). Entering
      it writes `Patterns.las`.
- [x] Back -> "Patterns and embroidery design changes cannot be saved.  Return to previous
      screen?" Yes / No (`emb-back`). Yes throws everything away: the next visit is fresh.
- [x] Open Image -> the program's own "Open File" box (Look In drive and folders, file list,
      preview, Open, Cancel); it starts in `C:\WGWildThings\Embroidery Images` every time (empty
      after setup). BMP and JPG both work (`emb-open`). A picture arrives with its longest side
      10 in, at (10, 10) above and right of the hat pieces, with its white background covering
      what is under it (`e-star`, `e-jpg`, `e-tall`).
- [x] Selecting: click the picture -> red crosshatch. Click a line of a pattern piece -> the
      piece turns red. Drag with the mouse to move either (`emb-sel`, `emb-moved`).
- [x] Scale Image -> box "Scale": "Horz. Dist. 100 %", "Vert. Dist. 100 %" (type, or arrows in
      1 % steps), "Proportional" ticked, Apply. The box stays open. 50 % shrinks about the
      middle; the old area may stay blank until Zoom All (`emb-scale`, `emb-scaled`).
- [x] Rotate Image -> box "Rotate": a diagram, radios 45 (default), 90, 135, 180, 225, 270,
      315 deg, "OR [ ] Deg.", Apply. Turns counterclockwise (`emb-rot`, `emb-rot90b`).
      [ ] a typed angle.
- [x] Copy Image: one copy to the right (`emb-copy2`)
- [x] Flip Horz. turns an unrotated picture **upside down**; Flip Vertical mirrors it **left to
      right** (the names are the axis flipped about) (`e-fh`, `e-fv`).
- [x] Zoom All, Zoom Win (drag a box), Zoom In, Zoom Out; the mouse wheel zooms too (`emb-z*`)
- [x] Group: drag a box round a piece and its pictures, then Group. A click on a line of the
      piece then selects the lot and it moves together (`grp-*`). A group is not an image
      (Rotate Image: "Please select an image."). Ungroup makes them separate again; with nothing
      selected: "Please select the objects to ungroup." Group with nothing selected: "Please
      select the objects to group." (stage 4). With one piece selected, Group left **another**
      piece missing from the screen until Zoom All.
- [x] Scale, Rotate, Copy and the flips with no picture selected: "Please select an image."
- [x] **Delete key removes the selected picture** (not in the help); no undo (Ctrl+Z does
      nothing). Pattern pieces cannot be deleted ("Please select an image.") (`del-*`, `delp*`).
- [x] Print Pattern -> Print Setup, then the Print screen "Print : patterns" with only the
      patterns tab (pocket included, no style sheet), footer "patterns -- Col: ...". It writes
      `Patterns.las` **with the whole picture files inside**. **In wine the PostScript had no
      picture, only a white rectangle of the right size**; probably wine's printing.
      [ ] on real Windows.
- [x] Help -> the help PDF; nothing without a reader (`emb-help`)
- [x] Exit Program -> "Exit the Wild Things! program?" Yes / No (`emb-exitq`)
- [x] **Trap: a right click on the drawing ends the program** (on a fresh screen and after
      zooming) (`emb-rc*`). [ ] on real Windows.
- [h] Help: group a piece and its pictures before moving pieces on the print screen, so they
      stay together. [ ] not tried there.

## J. Files and format

- [x] No Save or Open for patterns or embroidery anywhere; the help says so ("does not provide
      for saving patterns and embroidery designs. Patterns can only be printed").
- [x] Written into `C:\WGWildThings`, **without asking, over the old ones**: `Patterns.las` and
      `StyleSheet.dxf` the moment Print is clicked (before Print Setup is answered);
      `Patterns.las` also on entering Embroidery and by its Print Pattern; `pocket.las` when a
      pocket style is chosen (holding what the pocket window showed before) and by Print.
      Nothing is written at start or exit. No settings file: units and printer settings are not
      remembered.
- [x] Opening a picture leaves `WGxxxx.bmp` copies in the Windows Temp folder (the help advises
      emptying that folder now and then).
- [x] Test files for every style, pocket, flap, pairs, centimetres and embroidery (scale,
      rotate, both flips, group, moved piece, JPG, tall picture, pocket), each shown again by
      the program (`testdata/README.md`).
- [x] `.las` format (`format.md`) and reader (`tools/las_read.py`); DXF style sheet described.
- [x] `WildThingsSymbols.pat` is DXF text; `Booties.vcd` is a Visual CADD 2.0.4 drawing (the
      maker's booties pattern; not decoded).
- [ ] `test.dxf` and `error.txt` (names in the exe): neither was ever seen written. No menu or
      key was found that saves DXF, DWG or VCD.
- [h] "Please select an item to print." is in the exe; no way to get it was found (a style is
      always selected).

## K. Documents that came with it

Both are in `C:\WGWildThings`; as text in `~/work/wild-things/help/` (`pdftotext -layout`).

- [x] `WildThingsHelp.pdf` (14 letter pages), read: navigation, menus, design settings,
      printing, printer setup, assembling the pages (`helppage-01`-`14`)
- [h] `WildThingsSewingHelp.pdf` (26 pages): difficulty, yardage, pattern pieces and sewing
      steps for each style (with "Wrap Vest"; no Tunic, Poncho, Cape)
