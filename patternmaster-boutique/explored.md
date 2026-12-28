# PatternMaster Boutique 2.2 Demo: checklist

**Read section O first: the write stage corrected some entries below.**

`[x]` tried (result beside it). `[ ]` still to do; "seen" means on screen but not operated,
"exe" means wording taken from the program file and not yet seen on screen. Screenshots are in
`~/work/patternmaster-boutique/shots/`. Wording is the program's own, including "Semi Fittted".

## What the start stage found

- [x] Installs and runs (wine 11), see `how-to.md`.
- [x] Saving: no Open/Save/Print commands at all. The one output is `DesignFile.dxf`, written
  when Print Design Sheet is opened: garment sketch + settings text, no pattern pieces.
- [x] After exit and restart: settings are back to defaults; the DXF is still on disk
  unchanged. The demo cannot reopen it.
- [x] Measurements are locked (typing ignored). Chart is always "Sample Measurements".
- [x] No help file: "Cannot find 'Boutique.HLP'..."
- Sample DXFs kept: `~/work/patternmaster-boutique/dxf/blouse-default.dxf` and
  `blouse-vneck.dxf` (they differ in the neckline). Not yet copied to `testdata/`.

## How to split the exploring: 3 stages

1. **E1 tops**: groups D, E, F, G (Blouses, the shared Sleeve/Collar/Pocket and fit panels,
   Coats, Jackets), plus B's Print Design Sheet, and DXF test drawings for tops with the DXF
   format notes and reader.
2. **E2 bottoms and the rest**: groups H to M (Dresses, Jumpsuits, Sheaths, Pants, Skirts,
   Accessories), with their DXF drawings.
3. **E3 window and full version**: groups A, C, rest of B, and N (the maker's movies and the
   Pattern Editor strings). Small; could be folded into the writing stage if wanted.

It is mostly radio buttons: don't try every combination. Operate every control once, note what
greys out, and use contact sheets (`montage`) to keep screenshot reading cheap. Test drawing
pairs that differ in one setting are what's wanted.

## A. Install and welcome menu

- [x] Installer "Pattern Master: Boutique 2.0 Demo" (Wise): welcome, blank page, "Destination
  Folder" `C:\BoutiqueDemo` with Browse..., ready, "has been successfully installed", Finish.
  Shortcuts "Boutique 20 Demo" (desktop) and "Boutique 2.0 Demo" (Start menu, "Pattern Master
  2.0 Demo").
- [x] Window "Welcome to Pattern Master: Boutique Demo": "Boutique 2.0 Demo" (starts the program).
- [x] "Pattern Editor Movie Demo" (under wine: "Run-time error '53': File not found"; the movie
  plays when run directly).
- [x] "Yardage Calculator Movie Demo" (E2): same "Run-time error '53': File not found" (title
  "BoutiqueDemoWelcome") under wine; after OK the welcome menu closes (e2-wm-yard.png).
- [x] "Exit" (E2): closes at once, no question. The welcome window shows the Pattern Master Boutique
  logo, the four buttons with icons and the Wild Ginger Software seal (e2-wm.png).

## B. Menus, toolbar, print window

- [x] File > Exit (the only File item, checked again after printing worked). Closes without asking.
- [x] View menu (tried): Zoom All, Zoom Window, Show Full Screen, Show Small Screen, Show/Hide
  Sloper. All greyed on the measurement screen; live on the design screens. Same as the toolbar.
- [x] View > Show Full Screen (pattern pieces fill the window; this is how piece labels become
  readable) / Show Small Screen
- [x] View > Show/Hide Sloper: the basic block drawn in red over the pieces (tops)
- [x] Toolbar Zoom All (55), Zoom Window (76: drag a box on the pieces), Full Screen (99), Small
  Screen (121), Sloper (148): all tried on Blouses. Right-click, double-click and mouse wheel
  on the pieces do nothing.
- [x] Help > Contents: missing Boutique.HLP (Yes opens an "Open" dialog for *.hlp). Toolbar "?"
  is the same.
- [x] Help > Technical Support (E3, tried): window "Pattern Master: Technical Support", frame
  "Obtaining Technical Support": phone, fax, e-mail, hours; button Done. No web link. Text in
  `full-version.md` section 8 (e3-helpmenu.png, e3-techsupport.png).
- [x] Help > About Boutique 2.0: "About Pattern Master: Boutique", Version 2.2, "Copyright ©
  1998 -2001, Wild Ginger Software, Inc.", "Written and Developed by: Lisa Shanley, Ph.D. and
  Dianne Tatara, Ed.D.", Close
- [x] "Seam Allowances:" list (tried on tops): 0, 0.125, 0.25, 0.375, 0.5, 0.625 (default),
  0.75, 0.875, 1 in. It redraws the cutting line around the pieces at once; at 0 the outer line
  and the hem strip disappear. In the design sheet it changes only the text "Seam Allowance = n".
  [strings, still open] the exe also lists 0, 0.5, 1, 1.5, 2, 2.5, 3 cm and a Units item
  (IN/CM) that isn't on screen.

### Print Design Sheet (toolbar blue "i", x=176)

**It works once wine's printer is set up right** (our fault before, not the demo's; see how-to.md).
It prints the **design sheet only** (the sketch and the settings text), never the pattern pieces:
there is no command anywhere in the demo that prints the pieces.

- [x] The window "Print : DesignFile" fills the screen: grey surround, a white page with a red
  border showing the sheet. Bar: scale list, "Tile Select" / "Piece Select", rotate icon,
  previous / next arrows, "All to Black" box, line weight list, page setup, printer icon, X icon.
  (e1-fix0.png)
- [x] Scale list (tried all): **Full Scale** (default; 1 DXF unit = 1 inch on paper, the sheet sits
  in the middle of a Letter page), **Half Scale**, **Quarter Scale** (both shrink it toward the
  centre; text hardly readable), **Fit to Paper** (enlarged to fill the page). All 1 page on
  Letter. (e1-fix-s1..3.png)
- [x] Tile Select / Piece Select, rotate icon, previous / next: **all greyed** with a one-page
  job. [not tried] what they do with more than one page.
- [x] "All to Black" (ticked): sheet drawn black instead of blue lines. Line weight list:
  Normal (default), Medium, Bold; Bold gives thick lines in the preview. Medium not tried.
- [x] Page setup button: standard Windows "Print Setup" (printer, paper size, source, Portrait /
  Landscape). Choosing Landscape turns the preview and "Page Area" to 10.50 X 8.00. The paper
  sizes listed (Letter, Legal, Tabloid, A4, A3) come from our printer, not the program.
- [x] Printer icon: box "Print": "Drawing: DesignFile.dxf / Printer: PSFile / Pages: 1 / Page
  Area: 8.00  X 10.50 / Are you ready to print?" Yes / No / Cancel. Yes prints (here: wine asks
  "Print to File", "Output File Name:"). Cancel closes the box.
- [x] The paper (tried, two prints): corner crop marks, the sheet, and a small footer
  "DesignFile -- Col: 1  Row: 1 -- 1 of 1" (so larger jobs are tiled in columns and rows).
  Outputs: testdata/blouse-base.print-full-scale.ps and ...print-fit-landscape-black-bold.ps.
- [x] X icon (next to the printer): closes the print window, no question.
- [x] Title bar: "Pattern Master: Boutique v. 2.2 Demo   Chart:  Sample Measurements" (on the design
  screens; no chart part on the measurement screen); window scroll bars right and bottom
  (e3-design.png).

## C. Measurement screen (first screen)

- [x] "First Name:", "Last Name:" (preset Sample / Measurements; typing ignored)
- [x] "Date Entered:" (preset today): the arrow drops a month calendar with left/right month arrows,
  today circled and "Today: M/D/YYYY"; a date can be picked (e2-mdate.png, e2-mdate3.png). The design
  sheet's "Date:" line stays **today's** date, not this one (tried: picked 12/1, sheet said 12/28).
- [x] Bodice Front: Center Front Length 15.5, Front Shoulder Width 13.25, Front Shoulder Slope
  18, Shoulder Length 5, Bust Circumference 40, Under Bust 34, Shoulder to Bust Point 11, Bust
  Point to Bust Point 7.5
- [x] Bodice Back: Center Back Length 17, Back Shoulder Width 15.5, Back Shoulder Slope 17.5,
  Neck Circumference 12.5, Natural Waist 30
- [x] Skirts/Pants: Skirt/Pant Waist 32, CF/Waist to Floor 41.5, CB/Waist to Floor 42.5, Hip
  Circumference 42, Hip Depth 7, Knee Depth 22, Crotch Depth 10.5
- [x] Sleeves: Shoulder to Wrist 24, Bicep Circumference 11, Wrist Circumference 6;
  Dresses/Jumpsuits: Sideseam Length 42
- [x] "Buttocks" and "Abdomen": Very Flat, Flat, Average, Round, Very Round (radio buttons
  do work: see below)
- [x] Clicking a measurement box shows a colour photo of the tape measure on a body, top right, with
  the instruction under it (full texts in `help/measurement-help.txt`; seen for Center Front Length
  and Crotch Depth; e2-mcf.png, e2-mhip.png).
- [x] Next (to the design screen, opens on Blouses).
- [x] Back (only on this screen): **"Run-time error '53': File not found", and OK ends the program**
  (e2-mback.png). The program looks for a `Welcome.exe` that the demo does not install (its string
  table has "\Welcome.exe").
- [x] There is **no way back** to this screen from the design screens (no button, menu or toolbar
  item); exit and start again.
- [x] Buttocks / Abdomen "Very Round" (E2, on Pants): the crotch curve of the pieces changes slightly
  (mostly the back), and the pants/skirt design sheet says "Buttocks Adjustment = Very Round",
  "Abdomen Adjustment = Very Round" (e2-vr.png). Other values and other garments not compared.

## D. Blouses > Bodice (`cat-blouses.png`)

Done by E1. Screenshots in `shots/e1-*.png`, contact sheets in `~/work/patternmaster-boutique/e1/`.
The screen: left, the choices; top right, the **pattern pieces** (blue = front, green = back, red/purple
= extra pieces; coloured outline = cutting line, black = sewing line and darts); below it "Fit
Options", "Armhole Shape", "Settings" and the **garment sketch** (front view). Every choice redraws
both at once (4-6 s here); there is no Apply button.

State at first visit: Blouse, Jewel, Side/Waist, No Yoke, Dart Length Front 4 / Back 6, CB/Neck to
Hem Length 24, Flare 5 (greyed), Single Breasted, Fit "Close" (3 / 2 / 3), Button Size 0.5, Num.
Buttons 5, Neckline Depth .25, Neck Width .25, Armhole Depth 0, Shoulder Pad 0, Armhole Shape Front,
seam allowance 0.625 in. The choices stick when you change silhouette (a later "Jewel" shows
Neckline Depth 0.5, not .25; Flare reads 0 afterwards).

### [x] Silhouette (all 18 tried: `sil1.png`, `sil2.png`, `panels.png`, `flbox.png`)

"Darts greyed" = the whole Darts group is greyed. "Yokes greyed" = only "No Yoke" is left.

| Silhouette | Pieces drawn (besides front and back) | Necklines greyed | Darts available | Yokes | Flare | Armhole Depth | Armhole Shape |
|---|---|---|---|---|---|---|---|
| Blouse | bust dart, two waist darts each; back shoulder dart | none | all 5 | all | greyed | yes | yes |
| Sleeveless Blouse | as Blouse | none | all 5 | all | greyed | yes | yes |
| Casual Blouse | no back shoulder dart | Bateau | Side/Waist, French, Waist | greyed (but see quirk) | greyed | yes | yes |
| Yoked Blouse | separate back yoke and front yoke; back has a centre-back pleat strip; sketch shows gathers under the yoke | all but Jewel | greyed | greyed (the yoke is built in) | greyed | greyed | yes |
| Shirt | back no darts, front one waist dart; shirt-tail hem | Bateau | greyed | greyed | greyed | yes | yes |
| Casual Shirt | no darts, sloped shoulder, shaped sides | Bateau, Boat | greyed | greyed | greyed | yes | greyed |
| Oversized Shirt | boxy, no darts, rounded shirt-tail; sketch gains long sleeves | Bateau, Boat | greyed | greyed | greyed | greyed | greyed |
| Tank | no darts | Bateau | greyed | all | greyed | yes | yes |
| T Shirt | straight sides, no darts; sketch gains long sleeves | Bateau | greyed | greyed | greyed | yes | greyed |
| Vest | waist darts only chosen | Bateau | all 5 (Waist selected) | all | greyed | yes | yes |
| Weskit | pointed front hem | Bateau | all 5 (Waist selected) | all | greyed | yes | yes |
| Raglan | raglan seam lines from neck to underarm; sketch gains sleeves | all but Jewel, V-Neck | Waist only | greyed | **live (0)** | greyed | greyed |
| Kimono | sleeve cut in one with the bodice (wide T shape) | Bateau, Boat | Waist only | greyed | **live (0)** | greyed | greyed |
| V-Hem | pointed front hem | Bateau | all 5 | all | greyed | yes | yes |
| Classic Vest | one waist dart each, running to the hem; pointed front | Bateau | Waist only | all | greyed | yes (CB/Neck to Hem Length is greyed too) | yes |
| Swing | A-line, no waist darts, back shoulder dart | none | greyed | greyed | **live (5)** | greyed | yes |
| Sundress | straight top edge, plus a separate strap (purple rectangle) | all (see quirk) | Side/Waist, French, Waist | greyed | greyed or live (0) depending on the previous choice | greyed | greyed |
| Halter | short back band, halter front, plus a facing/neck piece (purple) | Bateau, Boat, Lapel, Shawl, Wing Shawl | Side/Waist, French | all | **live (0)** | greyed | greyed |

**Quirk (tried on Casual Blouse and Sundress):** clicking any Darts option brings back to life
Yokes (and Bateau/Boat) that the silhouette had greyed.

### [x] Necklines (all 10 tried on Blouse: `nk.png`)

| Neckline | What changes | Greys |
|---|---|---|
| Jewel | round, close to neck | - |
| Scoop | deeper round; Neckline Depth jumps to 5 | Yokes |
| V-Neck | straight V; Depth 5 | Yokes |
| Bateau | wide shallow, narrow shoulders at neck; back dart goes | Neckline Depth, Neck Width, Shoulder Princess, Yokes |
| Boat | wide straight across | Neckline Depth, Neck Width, both Princess darts, Yokes |
| Sweetheart | shaped, two-part curve; Depth 5 | Yokes |
| Square | square cut-out; Depth 5 | Yokes |
| Lapel | front grows a lapel with a fold/roll line | Yokes |
| Shawl | front grows a long shawl collar in one piece | Yokes |
| Wing Shawl | shawl with a pointed wing | Yokes |

### [x] Darts (`dy.png`)

- Side/Waist: bust dart from the side seam + two waist darts front and back.
- French: one long diagonal dart from low on the side seam, + waist darts.
- Waist: waist darts only (no bust dart, no back shoulder dart).
- Shoulder Princess: front and back are each split into a centre and a side panel along a seam from
  the shoulder (4 pieces). Greys Bateau, Boat and Yokes.
- Armscye Princess: the same with the seam starting in the armhole (4 pieces). Greys Boat and Yokes.

### [x] Yokes (`dy.png`), only live with Jewel and a non-princess dart

No Yoke; Square (straight yoke seam: two extra yoke pieces); Pointed (V-shaped seam); Curved
(scalloped/curved seam); Western (not a shoulder yoke here: a long slanted panel down the front, one
extra piece; the sketch shows two lines from the shoulders meeting low on the centre front).

### [x] Dart Length, length, Flare, Closures

- "Dart Length" Front: list 2 to 7 in steps of 0.25 (default 4); Back: 2 to 7 (default 6). Changes
  the length of the waist darts.
- "CB/Neck to Hem Length:" list 19 to 35 in whole numbers (default 24 on Blouse). Longer/shorter
  pieces.
- "Flare:" list 2 to 8 (shows 0 when unset). Live only for Raglan, Kimono, Swing, Halter
  (sometimes Sundress). Widens the hem.
- "Closures:" (all 7 tried, `cl.png`, `misc.png`); vertical text "Place On Fold" marks a fold edge:

| Closure | Front | Back | Button Size / Num. Buttons | Sketch |
|---|---|---|---|---|
| No Closure | Place On Fold | Place On Fold | greyed | plain |
| Single Breasted (default) | extension + button marks along centre front | cut with seam allowance | live | one row of buttons |
| Double Breasted | wider overlap, two lines of marks | as above | live | two rows |
| Front Zipper | seam at centre front | Place On Fold | greyed | centre front line with zip pull |
| Back Zipper | Place On Fold | seam | greyed | plain |
| Side Zipper | Place On Fold | Place On Fold | greyed | plain |
| Back Button | Place On Fold | button marks down centre back | live | plain |

### [x] The drawing areas

- Labels on the pieces (readable after Show Full Screen or Zoom Window): front "Pattern Master:
  Boutique v. 2.0 / Wild Ginger Software, Inc. / Copyright: 1998-2000 / Sample Measurements / Front /
  (date)"; back "Sample Measurements / Back / (date)".
- Right-click, double-click and the mouse wheel on the pieces do nothing.
- The sketch is a picture only.

## E. Panels shared by the garment categories

### [x] Fit Options (`fit.png`) and the eases

List: No Ease, Very Close, Close, Fitted, Semi Fitted, Loose, Very Loose. Choosing one fills the
three boxes (on Blouses):

| Fit | Chest Ease | Waist Ease | Hips Ease |
|---|---|---|---|
| No Ease | 0 | 0 | 0 |
| Very Close | 2 | 1.5 | 2 |
| Close (default) | 3 | 2 | 3 |
| Fitted | 4 | 2.5 | 4 |
| Semi Fitted | 5 | 3 | 5 |
| Loose | 6 | 4 | 6 |
| Very Loose | 7 | 5 | 7 |

"Chest Ease:" list 0 to 15 by 0.5; "Waist Ease:" 0 to 10 by 0.25; "Hips Ease:" 0 to 15 by 0.5.
Changing one by hand blanks the Fit Options box.

### [x] Settings (inches; `cb1.png`, `cb2.png`, `cbs.png`, `ef.png`)

| Box | List | Effect on the pieces |
|---|---|---|
| Button Size | 0.125 to 1.5 by 0.125 (default 0.5) | size of the button marks / width of the button overlap |
| Num. Buttons: | 2 to 30 (default 5) | number of button marks on the closure edge |
| Neckline Depth: | -0.5 to 1.5 by 0.25 with Jewel; with Scoop/V-Neck etc. whole numbers from 5 (seen 5-12 and up) | neckline lower |
| Neck Width: | 0.25 to 2 by 0.25 | neck opening wider |
| Armhole Depth: | -1 to 4 by 0.25 | armhole deeper (negative: shallower) |
| Shoulder Pad: | 0 to 1.25 by 0.25 | raises the shoulder line |

Typing a value: End/Backspace and digits in the CB/Neck to Hem Length box changed nothing; pick from
the list, or click the box and use the Up/Down arrow keys (tried; redraws at each step).

### [x] Armhole Shape (`ah.png`)

Option buttons "Front" / "Back", four arrow buttons (tooltip "Right/Left" on the side ones) and
"Reset". Each click nudges the armhole curve of the chosen piece a little (up/down/left/right);
"Reset" puts it back. The effect is small: eight clicks to one side is clearly visible on the front.

The next three panels were worked through on Blouses (Coats/Jackets differences are in F and G).
Selections and greying depend on the bodice silhouette, neckline and on what was chosen before.

### [x] Sleeve (`sl.png`, `slc.png`, `slcb.png`, `g-sl.png`)

At first visit on Blouse nothing is selected, the pattern area is empty and the four boxes are
greyed: choose a Silhouette. Choosing one draws the sleeve pattern and adds sleeves to the sketch.
"Armhole Facing" is the sleeveless finish.

| Silhouette | Pieces / shape | Lengths | Cuffs | Boxes live |
|---|---|---|---|---|
| Fitted | close sleeve with an elbow dart | fixed Bracelet (all greyed) | No Cuff only | Sleeve Cap Height |
| Semi Fittted (program's spelling) | tapered straight sleeve with hem | all | all | Hem Circ. (9), Cap Height, Cuff Width |
| Puff | gathered top and bottom | all | all | Cap Height, Gather Ratio, Cuff Width |
| Full | straight, wide at the wrist | all | all | Cap Height, Gather Ratio, Cuff Width |
| Two Piece | upper and under sleeve with vent | fixed Bracelet | No Cuff | Cap Height |
| Leg O' Mutton | full cap, fitted forearm with dart | fixed | No Cuff | Cap Height |
| Petal | two overlapping short pieces | fixed | No Cuff | Cap Height |
| Circular | a ring (cut circle) | Short etc. all live | No Cuff | none |
| Bell | flared short sleeve | all (Short chosen) | all | Cap Height, Cuff Width |
| Bishop | full lower sleeve, curved hem | all (Short chosen) | all | Cap Height, Cuff Width |
| Set In | plain set-in sleeve with hem | all (Short chosen) | No Cuff (others greyed) | Hem Circ. (12), Cap Height |
| Armhole Facing | two facing pieces (front, back) | greyed | greyed | none |

- "Lengths": Short, Elbow, Three Quarter, Bracelet, Extended (all five tried on Full: piece gets
  longer in that order; Extended is slightly longer than Bracelet).
- "Cuffs": No Cuff, Barrel (rectangle with button extension), French (double-depth rectangle),
  Knit (short rectangle), Western (rectangle with a pointed scalloped edge). All five tried on Full.
  "Placket" check box (live with a cuff): adds a separate placket strip with a pointed end.
- "Finished Hem Circumference:" list 4 to 13 whole numbers. "Sleeve Cap Height:" -0.5 to 1.5 by
  0.25 (default 0). "Gather Ratio:" 2 to 5 by 0.5 (default 3). "Finished Cuff Width:" 0.5 to 5 by
  0.5 (default 2).
- Button Size etc. in "Settings" and "Armhole Shape" are greyed on this panel.

Which sleeves are live for each Blouses silhouette (anything not listed is greyed):

| Bodice silhouette | Sleeve choices |
|---|---|
| Blouse, Yoked Blouse, V-Hem, Swing | Fitted, Semi Fittted, Puff, Full, Two Piece, Leg O' Mutton, Petal, Circular, Bell, Bishop, Set In, Armhole Facing |
| Sleeveless Blouse | Armhole Facing (preselected) |
| Casual Blouse | Semi Fittted, Bell, Bishop, Set In, Shirt, Knit, Cap |
| Shirt | Bell, Bishop, Set In, Shirt, Knit |
| Casual Shirt | Shirt, Knit |
| Oversized Shirt | Oversized (preselected; Lengths Elbow or Bracelet) |
| T Shirt | Knit (preselected) |
| Raglan | Raglan (preselected) |
| Kimono | Kimono (preselected) |
| Tank, Vest, Weskit, Classic Vest, Sundress, Halter | none |

So "Shirt", "Knit", "Cap", "Oversized", "Raglan" and "Kimono" sleeves come only with those bodices.
(The Shirt, Knit and Cap sleeve pieces were not each drawn; see review.)

### [x] Collar (`g-co.png`, `nc.png`, `co.png`, `cow.png`, `cocb.png`, `nkc.png`)

With "No Collar" the pattern area shows the front and back **facing** pieces for the neckline.
Which collars are live depends on the **neckline** chosen on the Bodice panel:

| Neckline | Collars live (besides No Collar) |
|---|---|
| Jewel | Straight, Mandarin, Flat, Square, Wing Tip, Turtleneck, Tab, Hood, Knit Band |
| Scoop | Mock Cowl |
| V-Neck | Front V-Neck, Sailor |
| Lapel | Notched (preselected; No Collar greys) |
| Shawl | Shawl (preselected) |
| Wing Shawl | Wing Shawl (preselected) |
| Bateau, Boat, Sweetheart, Square | none |

Quirk: right after start, and after changing silhouette without clicking a neckline, Jewel does not
offer Turtleneck and Tab (seen: Straight, Mandarin, Flat, Square, Wing Tip, Hood, Knit Band);
click another neckline and then Jewel again and they appear. Sundress and Halter offer no collar.

| Collar | Pieces (their printed names) |
|---|---|
| Straight | "Collar" + "Stand Collar" |
| Mandarin | "Stand Collar" |
| Flat | "Collar" (curved, lies flat) |
| Square | "Collar" (square-cornered, flat) |
| Wing Tip | "Wing Tip Collar" + "Stand Collar" |
| Turtleneck | "Turtleneck Collar" (rectangle on the bias, fold line) |
| Tab | "Under Tab", "Upper Tab", "Collar"; sketch shows a buttoned tab placket |
| Hood | "Hood" with a dart |
| Knit Band | "KnitBand Collar" rectangle |
| Mock Cowl | "Mock Cowl" rectangle on the bias |
| Front V-Neck | curved collar piece |
| Sailor | large square back collar |
| Notched | separate collar + front facing with lapel + back facing |
| Shawl / Wing Shawl | front facing with the collar in one |

- "Style Line" Straight / Curved, "Collar Points:" (1 to 3 by 0.5, default 2), "Collar Spread:"
  (-4 to 4 by 0.5, default 2): live only for **Straight** and **Tab**. Curved bows the outer edge.
  Points changes the depth of the collar at the points; Spread how far the tip angles out.
- "Collar Width at Center Back:" 0.5 to 6 by 0.5 (default 2): greyed for Mandarin, Hood, Mock
  Cowl, Front V-Neck, Sailor.

### [x] Pocket (`g-po.png`, `pol.png`, `pou.png`, `pot.png`, `rec.png`)

Two columns, "Lower Pockets" and "Upper Pockets", each with "Flap", "Height:" (5), "Width:" (4).
Lower: No Pocket, Patch, Welt, Chevron, Bellows, Cargo, Inseam (Lined Inseam, Trouser, Western,
Scoop greyed on all Blouses). Upper: No Pocket, Patch, Welt, Chevron, Cargo, Bellows. The same
choices are live for all 18 Blouses silhouettes.

- Each choice adds its piece to the pattern area, named e.g. "Lower Patch Pocket", "Upper Welt
  Pocket". Patch and Welt pieces look the same (rounded lower corners); Chevron pointed bottom;
  Bellows with two fold lines; Cargo with one cut corner; Inseam: a half-round "Lower Sideseam
  Pocket" bag (no Height/Width, no Flap).
- Flap adds a "Lower Flap" / "Upper Flap" piece (pointed).
- Upper pockets are drawn on the sketch (patch outline; welt as a short bar; bellows with its
  folds). Lower patch with flap did not show on the sketch.
- Height and Width are **typed** (click the box, type, Tab); typing works here (8 and 9 accepted).
- **Trap:** choosing lower Cargo or Inseam empties the lower Height and Width boxes. Choosing
  Patch etc. afterwards then says "Please enter pocket height." and draws nothing. Press OK, type
  a height and a width in the two boxes (or restart).

## F. Coats (Torso, Sleeve, Collar, Pocket) (`cat-coats.png`)

Coats differ from Blouses in: silhouette list, no Yokes, more ease, longer lengths, 4 closures.
Defaults: Darted Classic, Jewel, Side/Waist, length 24, Flare 0, Single Breasted, Fit "Close"
6 / 3 / 6, Dart Length 4 / 6, other Settings as Blouses.

### [x] Torso: Silhouette (all 10: `ct.png`)

| Silhouette | Pieces | Necklines greyed | Darts | Flare | Armhole Depth | Armhole Shape |
|---|---|---|---|---|---|---|
| Darted Classic | back shoulder dart, bust dart, waist darts | none | all 5 | live | live | live |
| Darted Casual | no back shoulder dart, curved front hem corner | Bateau | Side/Waist, French, Waist | live | live | live |
| Box | straight, no darts; length becomes 20 | none | greyed | greyed | live | live |
| Swing | A-line, back shoulder dart; Flare 5 | none | greyed | live | greyed | live |
| Raglan | raglan seams, waist darts | Scoop, Bateau, Square, Lapel, Shawl, Wing Shawl | greyed | live | greyed | greyed |
| Cape | flared, cape shape from the neck | Bateau, Square | greyed | greyed | greyed | greyed |
| Oversized | boxy, rounded shirt-tail hem | Bateau | greyed | greyed | greyed | greyed |
| Kimono | sleeves cut in one with the body | none seen greyed | greyed | live | greyed | greyed |
| Casual | straight, no darts | Bateau | greyed | greyed | live | greyed |
| Panel | back with slanted panel line, a side panel piece, front with one waist dart | none | greyed | greyed | live | live |

### [x] Darts and necklines (on Darted Classic: `ct2.png`)

Same effects as on Blouses. Princess Shoulder and Princess/Armscye give four pieces, grey "Dart
Length" (not so on Blouses) and Bateau. Bateau, Lapel, Shawl and Wing Shawl grey Princess
Shoulder; Bateau greys Neckline Depth and Neck Width.

### [x] Length, Flare, Closures, Fit

- "Center Back/Neck to Hem Length:" 19 to 59.
- "Closures:" only No Closure, Single Breasted, Double Breasted, Front Zipper (`ctcb.png`).
- Fit presets (`ctfit.png`), Chest / Waist / Hips: No Ease 0/0/0, Very Close 4/1/4, Close 6/3/6,
  Fitted 8/5/8, Semi Fitted 10/7/10, Loose 12/9/12, Very Loose 14/10/14.

### [x] Coats' Sleeve, Collar, Pocket (`ct-sl.png`, `ct-co.png`, `ct-po.png`)

Panels, lists and pieces are as described in E. Differences:

| Coat silhouette | Sleeves live |
|---|---|
| Darted Classic | Fitted, Semi Fittted, Puff, Full, Two Piece, Leg O' Mutton, Petal, Circular, Bell, Bishop, Set In, Armhole Facing |
| Darted Casual | Semi Fittted, Bell, Bishop, Set In, Shirt, Knit |
| Box, Swing | Semi Fittted, Puff, Full, Two Piece, Circular, Bell, Bishop, Set In |
| Raglan | Raglan |
| Cape | none |
| Oversized | Oversized |
| Kimono | Kimono |
| Casual | Knit |
| Panel | Fitted, Semi Fittted, Puff, Full, Two Piece, Circular, Bell, Bishop, Set In |

- Collar with Jewel: No Collar, Straight, Mandarin, Flat, Square, Wing Tip, Turtleneck, Tab,
  Hood, Knit Band. With Wing Shawl neckline: Wing Shawl.
- Pockets: the same list as Blouses on every silhouette.

## G. Jackets (Torso, Sleeve, Collar, Pocket) (`cat-jackets.png`)

### [x] All tried: `jk.png`, `jk2.png`, `jk-all.png`, `jkfc.png`

Same controls, lists and greying as Coats (section F) on every silhouette, including the sleeve,
collar and pocket tables. Differences seen:

- Less ease. Fit presets, Chest / Waist / Hips: No Ease 0/0/0, Very Close 3/2/3, Close 4/2.5/4,
  Fitted 5/3/5, Semi Fitted 6/3.5/6, Loose 7/4/7, Very Loose 8/4.5/8.
- Darted Classic and Darted Casual jackets draw a **back vent** (extension at the lower centre back).
- Princess darts do not grey "Dart Length" on Jackets (they do on Coats).
- "Center Back/Neck to Hem Length:" 19 to 59, default 24 (Box: 20); closures No Closure, Single
  Breasted, Double Breasted, Front Zipper.

## H. Dresses (Bodice, Sleeve, Collar, Pocket, Skirt) (`cat-dresses.png`)

Done by E2. Screenshots `shots/e2-d*.png`, contact sheets `~/work/patternmaster-boutique/e2/`.
Part icons on this screen (x=35): Bodice y=156, Sleeve 215, Collar 273, Pocket 332, Skirt 390.
As on Blouses, every choice redraws at once. All [x] tried unless marked.

### Bodice: first visit
Bodice, Jewel, Side/Waist, No Yoke, Waist Length, Blousing 0, Raise Waistline 3 (greyed), Closures
Single Breasted, Fit "Close" 3 / **0.5** / 3 (Blouses have waist ease 2), Settings as Blouses (0.5,
5, .25, .25, 0, 0). No "Dart Length" and no hem length box on the Bodice panel (Dart Length is on the
Skirt panel). The sketch shows the whole dress, bodice and skirt together. (e2-dr0.png)

### Silhouette (`dsil.png`)
| Silhouette | Pieces | Greys (before any Darts option is clicked) |
|---|---|---|
| Bodice | back (shoulder dart, one waist dart), front (bust dart, one waist dart) | nothing |
| Sleeveless Bodice | same | Yokes |
| Casual Bodice | no back shoulder dart | Bateau; Side, both Princess; Midriff, Empire Waist; Yokes |
| Raglan | raglan seam lines; sketch gains long sleeves | all necklines but Jewel and V-Neck; Side, both Princess; Midriff, Empire; Yokes; Armhole Shape |
| Kimono | wide T shape, sleeve in one; two waist darts | Bateau, Boat; all darts but Waist; Midriff, Empire; Yokes; Armhole Depth and Shape |
| Sundress | straight top edge, plus a strap (purple rectangle) | all necklines; both Princess; Midriff, Empire; Yokes; Armhole Depth and Shape |
| Halter | short back band, halter front, a purple facing strip; darts French selected | Bateau, Boat; Side, both Princess; Midriff, Empire; Yokes; Armhole Depth and Shape |
| Yoked Bodice | back with centre-back pleat strip, front, two yoke pieces; darts Waist selected | all necklines but Jewel; darts but Waist; Drop Waist; Yokes; Armhole Depth |

### Darts and Lengths (`dd.png`, `dl.png`, `dm.png`)
Darts: Side/Waist (bust dart from side + waist), French, **Side** (bust dart only, no front waist
dart; not on Blouses), Waist (waist dart only), Shoulder/Princess (4 pieces; greys Bateau, Boat,
Yokes), Armscye/Princess (4 pieces; greys Boat, Yokes).
Clicking a Darts option changes which Lengths are live (Bodice silhouette):

| Darts clicked | Waist Length | Midriff | Empire Waist | Drop Waist |
|---|---|---|---|---|
| Side/Waist, French | live | grey | grey | live |
| Side | live | live | live | grey |
| Waist, Shoulder/Princess | live | live | live | live |
| Armscye/Princess | live | grey | grey | live |

(Before any Darts option is clicked all four are live.) Choosing Midriff greys Side/Waist, French
and Armscye/Princess; Drop Waist greys Side.
- Waist Length: bodice ends at the waist. "Blousing:" live, "Raise Waistline:" greyed.
- Midriff: bodice ends above the waist; adds two curved midriff band pieces (front and back).
  Raise Waistline live (3), Blousing greyed.
- Empire Waist: bodice ends under the bust, no band pieces. Raise Waistline live (3), Blousing greyed.
- Drop Waist: bodice runs down to the hips with long double-pointed darts; the sketch shows a low
  waist seam. Raise Waistline live (0), Blousing greyed.

### Blousing, Raise Waistline, Closures (`cbs.png`, `bl.png`, `blsw.png`, `blz.png`)
- "Blousing:" list 0, 1, 2, 3, 4 (default 0). With Side/Waist darts it makes the bodice pieces
  longer. **Glitch:** with Waist darts and Blousing 2 or 4 the front piece gets a half-circle bite
  out of its bottom edge at the side seam (seen at both values; e2-bl4.png).
- "Raise Waistline:" Midriff/Empire list 1 to 4 by 0.5 (default 3); Drop Waist list 0 to 5 by 0.5
  (default 0). At 5 the drop-waist bodice is shorter than at 0 (the seam moves up).
- "Closures:" same 7 as Blouses: No Closure, Single Breasted, Double Breasted, Front Zipper, Back
  Zipper, Side Zipper, Back Button.

### Yokes and Necklines (`dy.png`, `dn.png`)
- Yokes (Jewel, non-princess darts): Square, Pointed, Curved give two yoke pieces; Western gives
  one long slanted front panel. Same as Blouses.
- Necklines: same 10 and same drawing as Blouses. All but Jewel grey Yokes; Scoop, V-Neck,
  Sweetheart, Square, Lapel, Shawl, Wing Shawl set Neckline Depth to 5 (Bateau/Boat grey Depth and
  Width). On Dresses a neckline also greys silhouettes: Scoop, V-Neck, Sweetheart, Square, Lapel,
  Shawl, Wing Shawl grey Yoked Bodice; Bateau greys Raglan, Sundress, Halter, Yoked Bodice (and
  Shoulder/Princess); Boat greys Raglan, Kimono, Sundress, Halter, Yoked Bodice (and both Princess).

### Skirt part (`ds.png`, `dk.png`, `ends.png`, `cbk.png`)
Panel: "Silhouette" Darts (default), Pleats, Gathers, Gored, Circle, Yoked, Knife Pleats; a group
labelled "Darts" with Straight, Flared, Gathers, Gored (live only with Yoked); "Hemline Sweep"
Straight (default), Flared; "Waist to Hem Length:" (22); "Pleats": "Number of Pleats:" (20), "Pleat
Depth:" (2); "Dart Length": Front (4), Back (6). Fit Options stay live; Settings and Armhole Shape
are greyed. There are no closure or waistline choices here (the skirt takes the bodice's closure).

| Silhouette | Pieces | Live boxes |
|---|---|---|
| Darts | back and front, two darts each; a fold-out shape at the back (vent) | Hemline Sweep, Dart Length |
| Pleats | back as Darts; **the front piece is drawn broken** (crossing lines and a half circle; seen on Dresses with Single Breasted) | Hemline Sweep, Dart Length |
| Gathers | two plain rectangles; sketch shows gathers | Hemline Sweep |
| Gored | 4 pieces (front, side front, side back, back) | Hemline Sweep |
| Circle | one curved piece | - |
| Yoked | two yoke pieces with darts, plus skirt pieces below. At 22 the lower pieces are drawn as very thin strips | the "Darts" group, Dart Length |
| Knife Pleats | one long rectangle with pleat lines | Number of Pleats, Pleat Depth, Hemline Sweep (Straight only) |

- Hemline Sweep Flared (on Darts): one dart per piece, flared side, curved hem; the flared pieces
  have stray straight lines across the lower corner.
- Yoked sub-choices: Straight, Flared (curved hem), Gathers (very wide lower strips), Gored (4 strips).
- Lists: Waist to Hem Length 17 to 42 (whole); Number of Pleats 4 to 40 by 4; Pleat Depth 1 to 5 by 0.5.

### Its Sleeve, Collar, Pocket (`dsl.png`, `dco.png`, `dco2.png`, `dp.png`)
Panels as in E.
- Sleeves live: Bodice, Yoked Bodice: the 11 from Fitted to Set In (Armhole Facing as on Blouses);
  Sleeveless Bodice: Armhole Facing (preselected); Casual Bodice: Semi Fittted, Bell, Bishop, Set
  In, Shirt, Knit, Cap; Raglan: Raglan; Kimono: Kimono; Sundress, Halter: none.
- Collar: after changing silhouette **every collar is greyed** until a neckline is clicked on the
  Bodice panel (click another one, then Jewel). Then Jewel gives Straight, Mandarin, Flat, Square,
  Wing Tip, Turtleneck, Tab, Hood, Knit Band; V-Neck gives Front V-Neck, Sailor. Sundress: none.
- Pockets: **all** lower pockets are live on a dress, including Inseam, Lined Inseam, Trouser,
  Western, Scoop (Blouses grey the last four). Pieces (tried with the Darts skirt):
  Inseam "Lower Sideseam Pocket" (half round); Lined Inseam "Pocket Bag", "Pocket Facing" and a
  third piece, plus a stray large circle (glitch); Trouser "Pocket Bag" + "Trouser Pocket"; Western
  "Pocket Bag" + "Western Pocket"; Scoop "Pocket Bag" + "Scoop Pocket". For these five the lower
  Height and Width boxes are empty and Flap is greyed. The sketch shows the pocket opening.

## I. Jumpsuits (Bodice, Sleeve, Collar, Pocket, Pants) (`cat-jumpsuits.png`)

Done by E2 (`e2-j*.png`, `e2/js.png`, `jz.png`, `jps.png`, `jsc.png`, `jsc2.png`). All [x] tried.
Part icons (x=35): Bodice y=188, Sleeve 248, Collar 307, Pocket 366, Pants 426. The Necklines
group sits lower left on this screen (not beside Silhouette).

### Bodice part
- Silhouette: Bodice, Sleeveless Bodice, Casual Bodice, Raglan, Kimono, Sundress, Halter, Yoked
  Bodice (pieces and greying as Dresses) + **Overalls, Coveralls**. First visit: Bodice, Jewel,
  Side/Waist, Waist, No Yoke, Blousing 0, Raise Waistline 3 (grey), Single Breasted, Fit Close
  3 / 0.5 / 3.
  - Overalls: full-length (shoulder to ankle) bib-front pieces: front, back with the strap, and a
    separate red strap/facing piece. Greys all Darts, Lengths, Necklines, Yokes.
  - Coveralls: full-length front and back in one with the legs, no waist seam. Greys all Darts,
    Lengths, Yokes; all 10 necklines live.
- Darts as Dresses (Side/Waist, French, Side, Waist, Shoulder/Princess, Armscye/Princess).
- "Lengths": only **Waist** and **Midriff** (no Empire, no Drop Waist). Midriff adds the two
  midriff bands, makes "Raise Waistline" live (3) and greys Blousing; while selected it greys
  silhouettes Casual, Raglan, Kimono, Sundress, Halter, Yoked and darts Side/Waist, French,
  Armscye.
- Necklines (10), Yokes (5), Blousing, Closures: as Dresses.
- The sketch shows bodice and legs together.

### Pants part (first visit)
Panel: Silhouette **Slacks** (default), Trousers, Culottes, Pull On, Jeans, Skort (only 6; the
Pants category has 12). Lengths: Shorts, Jamaica, Bermuda, Pedal Pushers, Toreador, Capri, Ankle,
**Pants** (default), Floor. "Darts": Darts / Pleats; 1 Front Dart / 2 Front Darts; 2 Back Darts /
3 Back Darts. "Crotch Curve": L Shaped / J Shaped. "Dart Length" Front 4, Back 6. "Finished Hem
Circumference:" 15, "Crotch Ease:" 1. "Pant Leg Style" Straight / Tapered (greyed for all 6).
There is **no Waistline group** (the pants join the bodice). Controls behave as in K.

| Silhouette | Pieces | Greyed |
|---|---|---|
| Slacks | back, front, fly facing strip (purple) | - |
| Trousers | same, longer back crotch | - |
| Culottes | wide back and front | Pleats, Finished Hem Circumference |
| Pull On | wide pieces with slanted lines to the ankle | all Darts, Crotch Curve, Dart Length |
| Jeans | as Slacks | all Darts, Dart Length |
| Skort | back, front, and an extra overskirt panel (purple) | Pleats, Finished Hem Circ., Shorts length |

### Its Sleeve, Collar, Pocket
- Sleeves: Bodice-type silhouettes as Dresses; **Coveralls**: Semi Fittted, Bell, Bishop, Set In,
  Shirt, Knit, Cap; **Overalls**: none.
- Collars: as Dresses (all greyed until a neckline is clicked after a silhouette change; Coveralls
  with Jewel then offers the 9 Jewel collars). Overalls: none.
- Pockets: with Slacks every lower pocket is live; with Skort selected on the Pants part, Lined
  Inseam, Trouser, Western and Scoop are greyed.

## J. Sheaths (Torso, Sleeve, Collar, Pocket) (`cat-sheaths.png`)

Done by E2 (`e2-s*.png`, `e2/ss.png`, `sd.png`, `sends.png`, `ssl.png`, `scp.png`). All [x] tried.
Part icons (x=35): Torso y=222, Sleeve 281, Collar 340, Pocket 399. A sheath is a one-piece dress
(shoulder to hem). No Yokes group and no Skirt part.

First visit: Sheath, Side/Waist, Jewel, "Center Back/Neck to Hem Length:" 39, "Flare:" 0,
Closures Single Breasted, Dart Length 4 / 6, Fit Close 3 / 2 / 3, Settings as Blouses.

| Silhouette | Pieces | Necklines greyed | Darts | Flare | Armhole Depth / Shape |
|---|---|---|---|---|---|
| Sheath | back (shoulder dart, two double-pointed waist darts, back vent), front (bust dart, waist darts) | none | all 5 | live | live / live |
| Casual | no back shoulder dart, rounded front hem corner | Bateau | no princess | live | live / live |
| Sleeveless | as Sheath | none | all 5 | live | live / live |
| Oversized | straight, no darts, rounded hem; sketch has long sleeves | Bateau, Boat | none | grey | grey / grey |
| T-Shirt | straight, no darts; long sleeves | Bateau | none | grey | live / grey |
| Tank | waist darts, no vent | Bateau | none | grey | live / live |
| Jumper | waist darts, deeper armhole | none seen | none | live (0) | grey / live |
| Tent | very wide A-line, curved hem | none | none | live (10) | grey / live |
| Raglan | raglan seam lines | Scoop, Bateau, Boat, Sweetheart, Square, Lapel, Shawl, Wing Shawl | none | live | grey / grey |
| Kimono | sleeves cut in one | Bateau, Boat | none | live | grey / grey |
| Sundress | straight top edge + strap piece | all | Side/Waist, French, Waist | live | grey / grey |
| Halter | halter front, short back, purple facing strip | Bateau, Boat | Side/Waist, French | live | grey / grey |
| Yoked | two yoke pieces; back with centre pleat | all but Jewel | Waist only | grey | live / live |

- Darts (on Sheath): Side/Waist, French, Waist as on Blouses; Shoulder/Princess (greys Bateau,
  Boat) and Armscye/Princess (greys Bateau only) give four long panels.
- Hem length list 33 to 59 (whole). "Flare:" list 0 to 10 (10 makes a very wide skirt on Sheath).
  Closures: the same 7 as Blouses.
- Sleeves: Sheath, Tent, Yoked: Fitted to Set In (11) + Armhole Facing; Casual: Semi Fittted, Bell,
  Bishop, Set In, Shirt, Knit, Cap; Sleeveless, Jumper: Armhole Facing; Oversized: Oversized;
  T-Shirt: Knit; Raglan: Raglan; Kimono: Kimono; Tank, Sundress, Halter: none.
- Collars (Sheath, Jewel, after clicking a neckline): same 9 + No Collar as Blouses.
- Pockets: Lower Patch to Inseam live; Lined Inseam, Trouser, Western, Scoop greyed (as Blouses).

## K. Pants (Pants, Pocket) (`cat-pants.png`)

Done by E2 (`e2-p*.png`, `e2/ps.png`, `pp.png`, `pl.png`, `pw.png`, `pends.png`, `pends2.png`,
`ppo.png`). All [x] tried. Part icons (x=35): Pants y=206, Pocket 266. There is **no Settings group**
and no Armhole Shape; Fit Options and "Dart Length" (Front 4, Back 6) are in the middle.

First visit: Slacks, Pants length, Waistband, Darts, **2 Front Darts**, 2 Back Darts, L Shaped,
"Finished Hem Circumference:" 15, "Waistband Width:" 1.5, "Elastic Width:" 1 (grey), "Crotch
Ease:" 1, "Flare:" 10 (grey), Fit Close 3 / 0.5 / 3. Pieces: back (green), front (blue), a long
waistband and a small fly facing strip (purple).

| Silhouette | Pieces / shape | Waistline choices (selected) | Greyed |
|---|---|---|---|
| Slacks | back, front, waistband, fly strip | all 4 (Waistband) | - |
| Trousers | same, longer back crotch | all 4 | - |
| Culottes | wide straight legs | all 4 | 2 Front Darts, Crotch Curve, Finished Hem Circ. |
| Sweat Pant | wide pieces with slanted lines, casing at top | Elastic only | all Darts, Crotch Curve |
| Jeans | casing at top | all 4 (Elastic was selected) | all Darts |
| Hip Huggers | lower waist, waistband | Waistband, Facing | all Darts |
| Skort | back, front, overskirt panel (purple), waistband | Waistband, Facing, Elastic Back | Pleats, back darts, Finished Hem Circ., Shorts |
| Yoked Jeans | adds a back yoke piece (red) | Waistband only | all Darts |
| Flared | flared legs, waistband | all 4 | Pleats, back darts, Finished Hem Circ., every length |
| Pull On | waistband strip, plain legs | Elastic only | all Darts |
| Hiking Pants | legs split into upper and lower pieces (4) | Waistband, Facing | all Darts, every length |
| Briefs | brief back and front, long band | Waistband, Elastic, Elastic Back | all Darts, every length |

- Lengths (tried all on Slacks): Shorts, Jamaica, Bermuda, Pedal Pushers, Toreador, Capri, Ankle,
  Pants, Floor, shortest to longest (the last three look nearly alike). Only the pieces change; the
  sketch stays full length.
- Waistline (Slacks): Waistband = one long band; Facing = two curved facing pieces; Elastic = no
  band, the legs get a fold-over casing on top, darts greyed, sketch gathered; Elastic Back = two
  short band pieces, back darts greyed.
- Darts: Darts or Pleats (Pleats puts pleats in the front and greys "1 Front Dart"); 1 or 2 Front
  Darts; 2 or 3 Back Darts.
- Crotch Curve: L Shaped or J Shaped (a different crotch seam shape).
- **Quirk:** greyed or changed values can stick after switching silhouette or waistline (e.g. "2 /
  3 Back Darts" stayed greyed on Slacks after visiting Briefs; Waistband Width showed 1 instead of
  1.5 after trying the other waistlines).
- Lists: Finished Hem Circumference 10 to 21 (whole); Waistband Width 0.5 to 3 by 0.25; Elastic
  Width 0.25 to 3 by 0.25; Crotch Ease 0.25 to 2 by 0.25; Flare 1 to 10 (Flared only); Dart Length
  Front and Back 2 to 7 by 0.25.
- [exe, not seen] the Pants form also holds three unlabelled option buttons ("optBodyShape").
  Nothing like them is on screen.
- Pocket part: the full Lower and Upper lists are live on every silhouette, except Yoked Jeans
  (Lined Inseam and Trouser greyed).

## L. Skirts (Skirt, Pocket) (`cat-skirts.png`)

Done by E2 on a fresh start (`e2-k*.png`, `e2/ks.png`, `kc.png`, `kends.png`). All [x] tried.
Part icons (x=35): Skirt y=239, Pocket 298.

First visit: Darts, Button Front, Waistband, 2 Front Darts, 2 Back Darts, Straight hemline,
"Waistband Width:" 1.5, "Elastic Width:" 1 (grey), "Waist to Hem Length:" 22, "Number of Pleats:" 20
and "Pleat Depth:" 2 (grey), Dart Length 4 / 6, Fit Close 3 / 0.5 / 3. A small "Settings" group has
only "Button Size" (0.5) and "Num. Buttons:" (5); **both are greyed until a silhouette is clicked**.
Pieces: back with vent, front with button marks, waistband.

| Silhouette | Pieces | Greyed |
|---|---|---|
| Darts | back, front, waistband | - |
| Pleats | front has pleats (drawn properly here, unlike the Dresses skirt) | 1 Front Dart, Elastic |
| Gathers | two rectangles + waistband | darts, Facing |
| Gored | 4 gores + waistband | darts, Elastic |
| Circle | one curved piece + waistband | darts, Elastic, Facing, Hemline Sweep, buttons |
| Jeans | front, back, back yoke piece (red), waistband | darts, Facing, Elastic |
| Yoked | yoke back and front with darts, lower back and front, waistband | darts, Hemline Sweep |
| Knife Pleats | one pleated rectangle + waistband; Closures forced to Zipper | Button Front, Wrap Front, darts, Facing, Elastic |
| Pull On | back, front, long casing strip; Zipper + Elastic selected | Waistband, Facing, darts |

- "Yoked Skirts" (live only with Yoked): Straight, Flared (lower pieces flare), Gathers (wide
  lower rectangles), Gored (4 lower gores).
- "Hemline Sweep": Straight / Flared. Flared: one dart per piece, A-line pieces.
- "Closures": **Button Front** (button marks), **Wrap Front** (wide overlap lines on the front, sketch
  shows the wrap edge), **Zipper** (plain front, zip on the sketch).
- "Waistline": Waistband = one long band; Facing = two curved facings; Elastic = two short band
  pieces and gathered sketch, back darts greyed. The choice sticks across silhouettes.
- 1 / 2 Front Darts, 2 / 3 Back Darts.
- Lists: Waist to Hem Length 17 to 42; Num. Buttons 2 to 30; Waistband/Elastic Width, Pleats as
  in K and H. Button Size not opened here.
- Pocket part: all Lower and Upper pockets live (checked with the Darts skirt).

## M. Accessories (`cat-accessories.png`, `acc-hat.png`, `acc-beret.png`)

Done by E2 (`e2-ac-*.png`, `e2/acc.png`, `af.png`, `av*.png`, `at.png`, `am*.png`). All [x] tried.
One panel, no part icons, no Fit Options, no garment sketch: just the choices and the piece(s).
Groups: "Hats" (Hat, Beret, "Around Forehead:" 22); "Outerwear" (Mittens, Slippers); "Bibs"
(Square, V); "Ruffles and Sashes" (Straight, Circular, Sash, "Finished Width:" 2, "Finished
Length:" 10, "Gather Amount:" 3); "Templates" (Points, Scallops, "Width:" 3, "Depth:" 3, "Finished
Width:" 120). Nothing is selected at first.

- Each group keeps its own dot, so several look selected; the drawing is the **last one clicked**.
  Typing a new value does not redraw: click the shape's button again, which means clicking another
  button of the same group first if it already has the dot (tried with Templates).
- Typing works in these boxes (double-click, delete, type, Tab).

| Choice | Pieces and lettering on them (read with Zoom Window / Full Screen) |
|---|---|
| Hat | one gore: "Hat / Cut 1 on Fold / 3/8 in (10 cm) Seam Allowance / 3 in (7.5 cm) Hem" (sic), "Foldline" |
| Beret | circle "Beret Top / Cut 1"; band "Beret Band / Cut 1 on Fold / 3/8 in (10 cm) Seam Allowance / 1 in (2.5 cm) Casing", "Foldline" |
| Mittens | three nested sizes S, M, L with cuff line: "Mittens / Cut 4 / 3/8" (1 cm) Seam Allowance" |
| Slippers | sizes S, M, L: "Slippers / Cut 2 on Fold / 3/8" (1 cm) Seams", "Elastic Placement Line", "Ankle Line", CB, CF; "Slipper Sole / Cut 2 / 3/8" (1 cm) Seams" |
| Bib Square | "Square Bib" and a long "Strap" (chart name and date on each) |
| Bib V | "Bib Back" and "Bib Front" |
| Ruffle Straight | long lens shape with a centre line, no lettering |
| Ruffle Circular | ring with one cut: "Circular Ruffle", "1/4 in (.6 cm) Hem" |
| Sash | pointed strip with a centre line |
| Points | a strip of 4 points: "Finished Width = 120 / Cut 10" |
| Scallops | a strip of 4 scallops, same lettering; "Depth:" is greyed |

- The hat, mittens, slippers and template lettering has its own seam allowance; bibs are drawn
  with the toolbar seam allowance (two lines).
- Around Forehead 30 instead of 22: the beret band gets longer and the top bigger (tried).
- Finished Length and Finished Width stretch / widen the ruffle. "Gather Amount:" list 1.5 to 5 by
  0.5 (default 3); greyed for Circular and Sash.
- Templates: Width = width of one point or scallop, Depth = height of a point. The number to cut is
  Finished Width / (4 x Width), **not rounded**: 120 and 3 gives "Cut 10", 120 and 6 "Cut 5", 50 and
  6 "Cut 2.083333".
- Messages (title "Pattern Master:  Boutique", OK), seen with a box emptied: "Please enter an
  around head measurement.", "Please enter ruffle length.", "Please enter ruffle width.", "Please
  enter sash length.", "Please enter sash width.", "Please enter width of points.", "Please enter
  depth of points.", "Please enter width of scallops." [exe, not seen] "Please enter gather amount."
  (emptying that box drew the ruffle anyway).
- **Crashes:** an empty template "Finished Width:" gives "Run-time error '13': Type mismatch" and
  the program closes. Once, choosing Sash with an empty length after using Templates gave
  "Run-time error '6': Overflow" (on a fresh start it gives the normal message).

### No design sheet, and no printing, for accessories
**The toolbar's Print Design Sheet button closes the program on this screen** (tried twice, with
Scallops and with Hat shown; e2-hatsel.png, e2-hatp1.png). No message on screen; no DesignFile.dxf is
written; `Error.txt` in the program folder gets the line
`"MM-DD-YYYY hh:mm:ss 438 Object doesn't support this property or method Main Menu"`. So there is no
accessory DXF and nothing of an accessory can be printed or saved.

### Design sheets for groups H to L (tried, one fresh start each; testdata/)
Print Design Sheet works on Dresses, Jumpsuits, Sheaths, Pants and Skirts exactly as for tops (the
sketch plus settings lines; line names and blocks in format.md). What differs:
- Dress and jumpsuit sheets list `Skirt Style` / `Pant Style` etc. **empty** until that control has
  been clicked, even though the screen shows a default.
- Pants sheets say `Length = Ankle` until a length is clicked (screen shows "Pants").
- Pants lengths do not change the sketch, only the text.
- Accessories: the button closes the program (see M).

## N. The full version, from the maker's movies and strings (mark as such in the guide)

Done by E3. Everything is written up with sources in **`full-version.md`**. None of it could be
tried: it is from the movies, the program file's strings and the maker's archived site.

- [x] Movie PatternEditorProject: all 8 contact sheets read. Menus File, Edit, Create, Tools,
  Snap, Zooms, Measure, Utilities, Help (only Tools opened); yoke example, prompts, panels.
- [x] Movie Yardage: all 7 sheets read. File menu, fields, toolbar, captions, Print Layout.
- [x] Movie PrintStyle: all 4 sheets read. The full version's design window (menus File, View,
  Utilities, Help; status bar) and print window with Tile Select / Piece Select / Rotate.
- [x] `help/pattern-editor-strings.txt` and the other strings: listed by group in
  `full-version.md` section 6 (menu placement unknown).
- [x] Maker's archived site (2001-2003): FAQ, Knowledge Base answers (saving, printing, fitting,
  measuring), product, requirements, price and 2.2 update pages. No manual found. Pages in
  `~/work/patternmaster-boutique/web/`.

## O. Write stage: retries and corrections (screenshots `shots/v-*.png`)

- [x] **Missed earlier: Empire Waist and Drop Waist give the dress Skirt part another panel**
  (`fraDropSkirt`): Straight, Flared, Gathers, Gored, Flared Gored, Knife Pleats; Waist to Hem
  Length; Flare 1-10 (5); Pleats boxes. Drop Waist: Flared Gored greyed. Empire: Knife Pleats
  greyed, Straight has darts. New test drawing `dress-dropwaist-skirt-flared`.
- [x] After changing Length the skirt drawing can follow the other panel's choice (Midriff showed
  "Darts" selected and drew a circle; after Drop Waist the Darts front is lopsided). This explains
  the "broken" Pleats front, the "thin strips" in Yoked and the "stray lines" on Flared in H: not
  seen as such from a fresh start (Pleats front is lopsided even then; Yoked and Flared are clean).
- [x] **New crash:** tick a pocket Flap while Height/Width are empty: error 13, program ends
  (twice, once with only Width empty).
- [x] Confirmed again: Back (error 53), emptied measurement + Next (13), Print Design Sheet on
  Accessories (438, Error.txt), empty template Finished Width (13), typing ignored, pocket
  height message, Casual Blouse quirk, Turtleneck/Tab quirk, blank Skirt/Pant settings, pants
  "Length = Ankle", 2/3 Back Darts stuck after Briefs, date pick not on sheet, "Cut 2.083333",
  Lined Inseam stray circle (third piece is "Pocket Backing"), printing (Medium weight too).
- [x] Blousing with Waist darts: 2 draws a big loop, 4 a bite, 3 normal.
- [x] Sash "Overflow" not reproduced (normal "Please enter sash length.").
- [x] Waistband Width showing 1 not reproduced via Briefs.
- [x] Shirt, Knit, Cap sleeves drawn (Casual Blouse). Shirt: all lengths and cuffs, Cuff Width
  only. Knit: cuffs No Cuff/Knit, Hem Circ., Cap Height, Cuff Width. Cap: lengths greyed.
- [x] Skirts' Button Size list 0.125 to 1.5; Settings stay greyed until another silhouette is
  clicked. Flap greyed for lower Cargo.
