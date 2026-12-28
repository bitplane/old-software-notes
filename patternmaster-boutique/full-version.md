# The full Pattern Master Boutique, as far as the evidence goes

Nothing here was tried on a full copy: we only have the demo. Every statement carries its
source, so that the guide can say "the maker's movie shows", "the maker's site said" and so on.

## Sources

| tag | what it is | version / date |
|---|---|---|
| PE t0000 | maker's movie `PatternEditorProject.scm` (in the demo), about that many seconds in | full version, 2.0 era |
| YC t0000 | movie `Yardage.scm` | full version |
| PS t0000 | movie `PrintStyle.scm` | "v. 2.0"; its design sheet is dated 3/31/00 |
| STR | string table / strings of `Boutique20Demo.exe` (`help/pattern-editor-strings.txt`, `exe-utf16.txt`). Present in the program file, **not seen on screen** unless another source is given | 2.2 |
| FORM | form texts in the same exe (`help/forms-compact.txt`) | 2.2 |
| DEMO | seen in the running 2.2 demo | 2.2 |
| W-FAQ | wildginger.com/SUPPORT/FAQ.htm | copy of Jan 2003, says current is 2.2 |
| W-KB:x | the maker's Knowledge Base, wildginger.com/knowledge/x.htm (filea, printa, othera, shapesa, fita, measurea) | copies of 2002 |
| W-PM, W-B | wildginger.com/patmast/pmtoc.htm, /patmast/boutique.htm | copies of Dec 2001 |
| W-REQ, W-PRICE | /PRODUCTS/systemrequirements.htm, prices.htm | Jan 2003 |
| W-UPD | /pm2update/boutique.htm (2.2 update instructions) | Dec 2002 |

All web pages are copies at `https://web.archive.org/web/2002/http://www.wildginger.com/<path>`
(patmast and knowledge pages: `/web/2001/` or `/2002/`); downloaded to
`~/work/patternmaster-boutique/web/`. The site's "Literature", "Product Descriptions",
"At-a-Glance" and "Screen Shots" pages were "under construction" in the copies, and **no user
guide or manual was found**. The movie frames are in
`~/work/patternmaster-boutique/movies/` (times are frame names, to about 5 s).

## 1. What the full version has that the demo lacks

- Typing your own measurements and keeping charts (demo: locked; DEMO). Up to 2000 charts
  (W-FAQ 14).
- Saving patterns as DXF files (W-FAQ 6, W-KB:filea 2). "Demos ... will not print or save"
  (W-FAQ 17; in fact the 2.2 demo does print the design sheet, DEMO).
- Printing the pattern pieces at full size, tiled (PS, W-KB:printa).
- Pattern Editor (PE, W-FAQ 8) and Yardage Calculator (YC, W-FAQ 9).
- Garment construction sheets as a PDF, opened from the Welcome screen (W-KB:othera 6, W-UPD).
- A "Measurement Coach" that points out suspicious measurements (W-FAQ 3, W-KB:measurea 1).
- Manual ("User's Guide") with measuring pictures and standard size charts at the back
  (W-FAQ 3); Help file `Boutique.HLP` (the demo asks for it; DEMO).

Sold on CD with a User Guide; Boutique v.2 cost US$195 (W-PRICE). A **password** is needed,
"printed on a sticker which is stuck to the CD-ROM case" (W-KB:othera 1). Windows 98 to XP,
VGA 800x600 or better, 64 MB RAM, 65 MB disk, CD drive (W-REQ); the site also says Internet
Explorer 5.0 or newer is needed (W-KB:othera 18). Siblings: Tailor Made (men) and Child's Play
(children 2 to 16) (W-FAQ 10).

### Program files of a full installation
- Folder `Boutique20` (W-KB:othera 4; YC t0040 shows `c:\Boutique20`, with a `DXF` folder).
- `Welcome.exe` (start), `Boutique20.exe` (the "Pattern Drafter"), `PEditor.exe` (Pattern
  Editor), `Yardage.exe` (Yardage Calculator) (W-UPD).
- `styles.mdb`: the database of measurement charts. Back it up to keep your charts (W-UPD).
- `Drawings` folder: drawing files the Accessories screen needs (W-KB:othera 4).
- `Construction Sheets.pdf` (W-UPD).
- The Welcome screen offers the programs (e.g. "Pattern Editor", W-KB:printa 2), the
  construction sheets and "Updates" (the update site is long gone). `File > Show Welcome Screen`
  returns to it (W-KB:printa 2; also in the Yardage File menu, YC t0035).

## 2. Measurement charts

- About 25 measurements go into a chart (W-PM, W-B). The demo's screen with its fields is the
  same form (DEMO, FORM frmMeasure).
- Charts can be saved, up to 2000 (W-FAQ 14), in `styles.mdb` (W-UPD). Charts have names: PS
  shows the chart "Measurements Test".
- Two ways of measuring, **parallel** and **tilted** (W-B: if the waist level is tilted, e.g.
  a waistband worn above or below the belly, use "tilted"). The full version's status bar shows
  "Figure: Parallel" (PS t0000). The demo's measure form has a frame named `fraParallel` but
  offers no choice on screen (DEMO, FORM).
- Buttocks and Abdomen: Very Flat, Flat, Average, Round, Very Round (W-B; DEMO).
- Measurement Coach: appears when measurements look inconsistent; you do not have to satisfy it
  (W-KB:measurea 1). All boxes must be filled in (W-KB:measurea 7).
- Units: the status bar shows "Units: Inches" (PS t0000). STR has "Set Units", "Decimal Chart",
  `ID_Units`, and seam allowances in cm (0 to 3 cm), so centimetres were offered somewhere; where
  is not known.
- STR also: "Cannot have two sizes with the same name. Please rename one size.", "Cannot find a
  table with this name.", "Name already exists in database. Please choose another.", "Unable to
  calculate. This generally means that there is an error in the measurement chart or a setting.
  Please review measurements and settings and try again." (which screens show these: unknown).

## 3. The full version's design window (PS t0000-t0015, t0195)

- Title "Pattern Master: Boutique v. 2.0". Menus: **File, View, Utilities, Help** (the demo has
  no Utilities). 
- It shows the garment sketch at the left and six boxes of pattern pieces (torso, collar and
  facing, sleeve, three empty). The maker calls this the **Show All Patterns** screen
  (W-KB:filea 2).
- Status bar: "Chart: Measurements Test | Figure: Parallel | Units: Inches | Seam Allowance:
  0.625".
- Toolbar, left to right: three buttons (icons: a wand/brush, a ruler, and a greyed one), Zoom All,
  Zoom Window, two greyed, a red square, a floppy disk, a printer, the blue "i" (tooltip **Print
  Design Sheet**), a target-like icon, a calculator, a bar chart, "?". Only the tooltip of "i"
  is shown; the red square shows/hides the fitting shell (W-KB:fita 3 and 5; DEMO). The others'
  names are not known from the movie.
- **Utilities > Settings**: sets the ease of the red fitting shell (W-KB:fita 5), and has the
  option "Always start printing with print setup" (W-KB:printa 8).

## 4. Saving

(W-KB:filea unless marked)

1. Make the style, then go to the Show All Patterns screen. A grey box asks for a pattern name;
   type it and OK. This only puts the name on the pattern, **it does not save**.
2. There, **File > Save**, choose drive and folder, Save.
3. **One DXF file per box on that screen.** The maker's example: name "Blouse14" with bodice,
   sleeve and collar gives `Blouse14torso.dxf`, `Blouse14sleeve.dxf`, `Blouse14collar.dxf`. (The
   files in YC t0040 are named `French Dart Blouse Torso.DXF`, `... Sleeve.DXF`,
   `... Collar.DXF`, with spaces, in `c:\Boutique20\DXF`.)
4. The **design sheet is saved too**, with all the settings of the design.
5. **A saved file cannot be opened again in the Pattern Drafter** (the style screens), only in
   the Pattern Editor or Yardage Calculator (also W-FAQ 15, W-KB:shapesa 7). To change a style,
   build it again from the settings on the design sheet.
- Format: "standard DXF-formatted files", readable by other CAD programs (W-FAQ 6), including
  the maker's Symmetry (W-PM; patmast/pmfaq.htm 6). STR: file filter "Pattern Master Boutique Save
  Files", `*.dxf`, `SaveDXF`, `LoadDXF`. The DXF we have from the demo is in `format.md`.
- Pattern Editor and Yardage Calculator have their own save commands (below).

## 5. Printing and tiling

### From the style screens (PS; captions quoted)
- "To print a design sheet for your style, choose **Print Design Sheet** from the menu or
  toolbar." (PS t0005) "When the print screen opens, press the Print button." (t0025) Window
  "Print : DesignFile".
- "To print your patterns, choose the **Print Patterns** button from the menu or toolbar."
  (t0045) Window "Print : Torso".
- "When the print screen opens: 1. Set the desired scale. 2. Set your printer properties.
  3. Arrange the pattern pieces on the screen. 4. Press the Print button to print the patterns."
  (t0065)

### The print window with pattern pieces (PS t0065-t0190)
- One file (box) at a time: title "Print : Torso", "Print : Sleeve", "Print : Collar". The blue
  arrows go to the previous / next one (also W-KB:printa 5).
- The page preview is cut by red dashed lines into sheets (tiles).
- Scale: Full Scale, Half Scale, Quarter Scale, Fit to Paper (list: YC t0430; DEMO). At Quarter
  Scale the two torso pieces fit one page and Tile/Piece Select grey out (t0085).
- **Piece Select** (on at the start in PS): a clicked piece turns red and can be dragged
  (t0110-t0115); the **Rotate** button (tooltip, t0125) then turns it (the movie shows it upside
  down). The sheet layout resizes around the pieces (t0120).
- **Tile Select**: clicked tiles turn pale yellow (t0155-t0165, then Print). The maker's advice
  for printers short of memory: send one or two pages at a time "using our Tile feature"
  (W-KB:printa 6). So the yellow tiles are presumably the ones printed (our reading).
- **All to Black** draws everything black (t0140). Print Setup is the Windows dialog; in PS
  t0105 the paper list is A4, A5, envelopes, Executive, Legal, Letter, User-defined (from their
  HP LaserJet 5P, so it comes from the printer).
- Tooltips: "Print" (t0035), and "Close/Cancel Print" on the X (YC t0440).
- Some printers need Print Setup opened first before pieces can be moved; otherwise change the
  "Always start printing with print setup" setting (W-KB:printa 8). From Pattern Editor or
  Yardage Calculator the setting is "Show/Hide Print Setup" (same source).

### Paper (maker's statements)
- Letter or legal sheets, taped together; the program puts registration marks at each corner and
  numbers each tile (W-FAQ 5). The demo's footer "Col: 1 Row: 1 -- 1 of 1" agrees (DEMO).
- Tractor-feed or banner paper for long strips (printer's banner or user-defined size, e.g.
  8.5 x 22 in); wide printers and plotters print without taping (W-FAQ 5, W-KB:printa 4).
- Cannot be taken to a print service: the program must be on the computer with the printer
  (W-FAQ 18; a saved DXF is another matter, not addressed there).

### Printing a saved pattern (W-KB:printa 2, 3)
Open the Pattern Editor, File > Open. If little x marks show around a piece it is not grouped:
draw a selection window round one whole piece (turns red), press **Group Patterns** (perhaps two
or three times) until the x marks go. Then Print. Ungrouped pieces "break up" when moved in the
print window.

### Sheet problems (W-KB:printa 5, 7)
Only the bodice shows: press the blue arrows. Patterns look "like pick-up-sticks": a measurement
is wrong or missing.

## 6. Pattern Editor

"True CAD Pattern Editor" for changing pieces made by the Drafter: new style lines, colour
blocks, moving darts, collar lines, necklines and facings, asymmetrical designs (W-FAQ 8,
W-KB:othera 13). It cannot regrade a pattern to another size (W-KB:shapesa 8; the maker pointed
to Symmetry E.S.P.). Open saved `.dxf` files in it; several can be merged onto one drawing, with
an "ungroup" option on opening (ungroup to edit, grouped is easier to move) (W-KB:othera 15).
The maker shipped several movies and tutorials with the full program (W-KB:othera 14). "The
most important aspects ... to learn is the difference between CLICKING and SNAPPING and the role
of selecting lines and curves" (same).

### The window (PE t0000 onward)
- Title "Pattern Master: Pattern Editor".
- Menu bar: **File, Edit, Create, Tools, Snap, Zooms, Measure, Utilities, Help**. Only **Tools**
  is opened in the movie.
- Top toolbar (by icon; order): open, new/clear, save | print | undo | line, curve | copy, flip
  horizontal, flip vertical, intersect, locate points, mirror, move point, offset, rotate,
  scissors | ? | "Units:" list (shows IN). Names of the tool icons are those of the Tools menu,
  which uses the same icons.
- Left toolbar: about ten icons; tooltips seen **Zoom All** (PE t0215) and **Zoom Window**
  (t0360). The rest are unnamed in the movie.
- A **command line** under the toolbar prompts for each step, "Follow the prompts on the command
  line." (PE t0050). Each prompt starts with the command's name and a two-letter code.
- Commands that need a number open a **panel at the right** with a box and an **Apply** button;
  the X at its top closes it (PE t0065-t0080).

### Tools menu, in order (PE t0045)
Copy Objects, Flip Horizontal, Flip Vertical, Intersect, Locate Points, Mirror, Move Point,
Offset, Rotate, Scissors.

(The exe has many more command names, below. The movie's Tools menu does not list them, so they
are under other menus, or came with a later version: unknown.)

### Mouse and selection
- "Draw in the desired style line using the **right mouse button to snap to the nearest point**."
  (PE t0080)
- "Select the objects ... by holding down the **Shift key and clicking** down with the left mouse
  button." Selected objects turn red. (t0170-t0195)
- "**Drag** the mouse to move the sections apart." (t0200)
- "Turn the **construction points** on under the Utilities menu. Constructions points will show
  you the points that create each line and arc." (t0015) They are drawn as small x marks.

### The movie's worked example: "Creating a Styled Yoke" (PE)
1. Utilities menu: construction points on (t0015-t0030).
2. Tools > Locate Points: click the centre front line, snap to its top end; panel "Locate Point":
   **Single Point**, "Dist: __ In/Cm", or **Multiple Points**, "Number of Points:"; Apply. Dist 2
   puts a point 2 in down (t0035-t0075). Close the panel with X.
3. Line button: draw the style line, right-clicking to snap to points; a Snap Object (SO) point
   sets the armhole end (t0095-t0115).
4. Tools > Scissors: cut the seam line (centre front) and the armhole at each point. Click the
   object, then the point where the cut begins, then where it ends (t0120-t0165).
5. Shift-click the objects of the top section, drag it away (t0170-t0210); Zoom All.
6. Select the yoke line; Tools > Copy Objects: start point, end point of the offset, "Copies:" 1,
   Apply (t0225-t0270). The lower piece now has its own copy of the line.
7. Tools > Offset: "Distance: __ In/Cm" .625, Apply; then "Click on object to offset and then
   click on side to place offset." Repeat line by line: seam allowances (t0280-t0335,
   t0440-t0475).
8. Zoom Window on a corner; Tools > Intersect to close the corners: "Click on the object to
   lengthen or shorten." then "Click or snap to a point on target object." (t0345-t0420,
   t0485-t0505).

### Commands and prompts in the program file (STR, exact wording)
The grouping below is ours; the menu each belongs to is **not known** except where Tools is named
above. Codes are the two letters that start the prompts.

**File** (status-bar/menu hints): Open New Drawing; Open Existing Drawing; Merge Drawing Files;
Close Drawing Window; Clear Drawing Window ("Clear drawing?  This command cannot be undone.");
Save Current Drawing; Save Current Drawing As...; Print Current Drawing; Exit Pattern Master
Pattern Editor. Also "Save drawing before closing?", "This file is already open.", "The maximum
number of drawing windows are open." (so several drawing windows can be open).

**Edit**: Cut to Clipboard; Copy to Clipboard; Paste from Clipboard; Undo Last Command; Redo Last
Command; Select All; Select Crossing; Select Object; Select Window; Selection Filter; Clear
Selections; Selection Arrow; Change Object Properties; Object Information; Object Properties;
Match Object Properties; Ungroup Patterns.

**Create**: Draw a Line; Draw an Arc; Draw a Circle; Draw a Rectangle; Draw a Point; Draw a
Curve; Place Text; Create a Symbol; Place a Symbol.

| command | prompts |
|---|---|
| Line (LI) | Click or snap to place first point. / Click or snap to place second point. |
| Arc (AR) | Click or snap to place the start point / the end point / the mid point of the arc. |
| Curve (CV) | Click or snap to place the start point / the end point / the mid point of the curve. |
| Circle (CI) | Click or snap to place the center point of the circle. / ... the second point as the radius of the circle. |
| Rectangle (RE) | Click or snap to place the first corner / the opposite corner of the rectangle. |
| Point (PO) | Click or snap to place the point. |
| Text Place (TE) | Click or to place the insertion point. |

**Pattern tools** (names: Dart Transfer, Slash/Spread, Slash/Pivot, Mitre, Rounding, True Dart,
True Pleat, Move Dart Point, Scissors):

| command | prompts and messages |
|---|---|
| Dart Transfer (DT) | Snap to point for new dart opening. / Snap to dart point. / Snap to end of one dart leg. / Snap to end of other dart leg. / Enter percentage to transfer, select objects, and press Apply. ("Please enter percentage of dart to transfer.", "Please select the direction to rotate.", "Please select objects to rotate.") |
| Slash/Spread (SS) | Click on slash line. / Enter distance and direction, select objects and press Apply. ("Please enter distance to move.", "Please enter a direction to move.") |
| Slash/Pivot (SP) | Snap to pivot point. / Snap to other end of pivot line. / Enter distance, direction, select objects and press Apply. ("Please enter an amount to pivot.", "Please enter a direction to pivot.") |
| Mitre (MR) | Click on the first line to mitre. / Click on the second line to mitre. ("Please enter a mitre distance.") |
| Rounding (RN) | Click on the first line or arc to be rounded. / Click on the second ... / Click when the preview is in the correct location. ("Please enter a rounding radius distance.") |
| True Dart (TD) | Choose line closest to center or bottom of pattern piece. / Snap to dart end attached to previous line. / True Dart: Snap to dart point. / True Dart: Snap to end of second dart leg. |
| True Pleats | Choose line closest to center or bottom of pattern piece. / Snap to pleat end attached to previous line. / Snap to other end point of pleat. / Snap to first end of second pleat leg. / Snap to other end of second pleat leg. |
| Move Dart Point (MD) | Click on center line of dart. / Click on one dart leg. / Click on other dart leg. / Snap to dart point. / Enter distance to move point and press Apply. ("Enter distance to move dart point.", "Dart legs do not meet at dart point.") |
| Scissors (SR) | Click on the object to be cut. / Click or snap to point where cut is to begin. / Click or snap to point where cut should end. (seen: PE) |

**Editing tools** (names: Change Object Properties, Copy Objects, Locate Points, Mirror Objects,
Move Point, Rotate Objects, Scale Objects, Segment Objects, Stretch Objects, Intersect, Offset,
Align, Align Ortho):

| command | prompts and messages |
|---|---|
| Copy Objects (CO) | Click or snap to place the start point for the offset of each copy. / ... the end point ... / Enter the number of copies and press Apply. ("Please enter number of copies.") (seen: PE) |
| Locate Points (LP) | Click on object on which to locate the point. / Snap to the end point to measure from. / Enter distance or number of points and press Apply. ("Please enter distance for point.") (seen: PE) |
| Mirror (MI) | Click or snap to the first point / the second point of the mirror line. |
| Move Point (MP) | Snap to the point(s) to move. / Click or snap to place the new location for the point(s). |
| Offset (OF) | Enter the offset distance and press Apply. / Click on object to offset and then click on side to place offset. (seen: PE) |
| Rotate (RO) | Snap to pivot point. / Snap to other end of pivot line. / Enter units or degrees to rotate and press Apply ("Enter degrees to rotate.", "Enter units to rotate.") |
| Scale (SZ) | Click or snap to place reference point for scaling. / Enter the X and Y scale factors and press Apply. |
| Segment (SG) | Enter the number of segments and press Apply. |
| Stretch (ST) | Drag a window that encloses the points to be moved. / Click or snap to place a starting reference point. / Click or snap to place an ending reference point. |
| Intersect (IN) | Click on the object to intersect. (the movie shows "... to lengthen or shorten.") / Click or snap to a point on target object. |
| Extend (XT) | Click on object to extend. / Click or snap to point on target object to extend to. |
| Align (AL) | Click or snap to the first point on the selected piece. / ... second point on the selected piece. / ... first point on the target piece. / ... second point on the target piece. |
| Align Ortho (AO) | Snap to the pivot point. / Snap to the other end of the pivot line. |

("Please select objects.", "Please place values in boxes 1 and 2." belong to commands above;
which ones is not marked.) Selection prompts: Select Object (SB) "Click on the object to
select."; Select Window (SW) and Select Crossing (SC) "Click or snap to place the first corner /
the opposite corner of the selection window."

**Snap** (names: Snap Object, Snap Midpoint, Snap Intersection, Snap Perpendicular; a fifth
appears only in a prompt):

| command | prompts |
|---|---|
| Snap Object (SO) | Click on the target object where the point is to be set. (seen: PE) |
| Snap Midpoint (SM) | Click anywhere on the target line or arc. |
| Snap Intersection (SI) | Click a point near where the two target objects intersect. |
| Snap Perpendicular (SD) | Click on the target object. / Click or snap to place the start point on the object. / Click, snap, or enter desired distance to place the termination point. |
| Snap Mid 2 Points (SN) | Snap to the first point. / Snap to the second point. |

**Zooms**: Zoom All; Zoom Window (ZW: "Click to place first corner of zoom window." / "Click to
place opposite corner of zoom window.", seen: PE); Zoom In; Zoom Out; Zoom Previous; Zoom
Selected; Redraw.

**Measure** (names: Measure, Tape Measure):

| command | prompts |
|---|---|
| Measure Distance (MS) | Snap to point to measure from. / Snap to point to measure to. / Press the Escape Key when finished. |
| Measure Angle (MA) | Snap to the intersection of the lines. / Snap to the end point of one ray. / ... of the other ray. |
| Measure X/Y | Snap to first point. / Snap to second point. |

("Please select objects to measure.")

**Utilities and others**: Preferences; Construction Points (on/off, seen in PE's caption); Layer
Manager; Set Units; Open Style Manager; Decimal Chart; Digitize; Specification. Layer names:
Sew Lines, Cut Lines, Symbols, Text, Specs. Colour names: Black, Dk Red, Dk Yellow, Dk Green,
Teal, Dk Blue, Dk Purple, Dk Gray, Lt Gray, Red, Yellow, Green, Lt Blue, Royal, Magenta.
**Help**: About Pattern Master; Search for Help On...; Contents; Technical Support; Wild Ginger
on the Web. Errors: "Not enough memory.  Free up resources and try again.", "The directory could
not be found.", "An unanticipated error has occured.  See Error.txt for details.", "Selected item
is not available.  Please note the item and report to technical support."

(Some of these strings may serve other Wild Ginger programs that share code, such as Symmetry:
that they are in the Boutique file does not prove Boutique offers them.)

## 7. Yardage Calculator (YC; captions quoted)

Works out how much fabric a design needs, by laying saved pattern files on a drawn piece of
fabric (also W-FAQ 9).

### Window (t0000)
- Title "Yardage Calculator". Menus: **File, Set Up, Tools, Utilities, Help**; "Units:" list (IN).
  Only File is opened in the movie.
- **Fabric Dimensions**: "Width:" (empty) and "Goal Length:" (72), in/cm. **Spread Type**:
  Single Ply or **Fold** (preset). **Current Length**: two boxes, in/cm and yd/m.
- Floating toolbar **Yardage Calculator Tools**: Group Patterns (tooltip, t0080), **Create**
  (tooltip, t0210), an unnamed button, Zoom All (tooltip, t0465), a magnifier (zoom window), undo,
  then copy, rotate (by their icons), **Flip Horizontal** (tooltip, t0310), a second flip
  (vertical, by its icon), **Calculate** (tooltip, t0370). Buttons not usable yet are greyed.

### File menu (t0035, t0130, t0395)
Open, Merge, Clear Drawing, Save Patterns, Save Layout, Print Layout, Show Welcome Screen, Exit.
With an empty drawing Clear Drawing, the two Saves and Print Layout are grey; Save Layout stays
grey until the layout is made.

### Steps
1. "Open the files containing the pattern pieces for your layout." (t0015) "You may need to
   merge several files to create a complete layout." (t0025) File > Open: window "Pattern
   Master: Open File" with drive list, folder list, file list, Open and Cancel (t0040); File >
   Merge: "Pattern Master: Merge File", button Merge (t0105).
2. "Group each pattern piece separately using the Group Patterns command." (t0050) "Drag to draw
   a selection window around one pattern piece and press Group Patterns. Repeat until all
   patterns have been grouped." (t0060) The selection turns red; a box says "Pattern piece 2 has
   been grouped." (t0095; its title reads "Patter Master: Yardage Calculator"). Grouped pieces
   lose their x marks.
3. "Enter the fabric width.  Enter a goal length, if desired." (t0170) The movie enters 45.
4. "Select to lay the pieces single ply or on a folded piece of fabric." (t0185)
5. "Press the Create button on the toolbar." (t0200) The fabric rectangle appears, labelled
   "Foldline" along one edge for a fold, with a red line at the goal length; Width, Goal Length
   and Spread Type grey out (t0215-t0270).
6. "Once the fabric rectangle appears, you can move, rotate, flip, and copy your pattern pieces to
   create a layout." (t0220) "Click on a pattern piece to select it before editing." (t0230) "To
   select more than pattern piece, hold the Shift Key down while clicking on each pattern.
   Selected patterns will highlight in red." (t0240) Drag to move (t0265).
7. "Once satisfied with the layout, press the Calculate button to determine the current length of
   the layout." (t0365) The movie gets 80.87 in/cm and 2.246 yd/m, and the fabric rectangle is
   redrawn to that length (t0375). The figure does not follow later moves until Calculate is
   pressed again (68.92 stays shown with a piece sticking out, t0355-t0370).
8. "To print, choose Print Layout from the menu." (t0385) Window "Print : Layout", tiled, with
   "Tile Select" on and "Piece Select" greyed (t0405). "Set the desired scale and press the Print
   button." (t0410) The movie picks Landscape, then Fit to Paper (t0425-t0435).
9. "The length and width of the fabric will be printed on the layout." (t0445) Sideways text at
   the left end: "Fabric Length/Inches: 80.87 / Fabric Length/Yards: 2.25 / Fabric Width: 45"
   (t0460).

The maker's site also lists a "Tilt" button beside Rotate and Flip (W-FAQ 9).

## 8. Help, support and odds and ends

- **Help > Technical Support** (DEMO, `shots/e3-techsupport.png`; also FORM): window "Pattern
  Master: Technical Support", frame "Obtaining Technical Support": "If you cannot find the
  answers you need in the product Help file or manual, you can resolve problems quickly using any
  of the following three options:" Telephone Support 888-929-9453 (U.S. and Canada), 615-885-3777
  (others), "9:00 A.M. to 4:30 P.M Central Time Monday through Friday excluding holidays"; Fax
  Support 615-885-3729; E-mail support info@wildginger.com ("often answered after business hours
  in the evening and on weekends"). "Please be prepared to provide a detailed description of the
  problem including your printer make and model and your measurement charts.  We may ask you to
  provide screen shots for further clarification." Button **Done**. No web link in this window.
  (Historic contacts: the guide should not present them as working.)
- Demo Help menu: Contents, Technical Support, About Boutique 2.0 (DEMO, `e3-helpmenu.png`).
- "Why can't I see all of the screen?": use 800x600 or more and small fonts (W-KB:othera 7).
- Runtime error 339 "MSComct2.ocx is missing": the site says Internet Explorer 5.0 does not fix
  it; get the update (the answer is garbled, W-KB:errora 1).
- The 2.2 update page warns that `IGThreed40.ocx` could report "ActiveThreed is an unlicensed
  demo copy only" on some Windows 98 machines (W-UPD).

## 9. The maker's advice that applies to the demo too

Useful for the guide's how-to and traps; all are the maker's claims, not our tests.

- **Fitting shell** (= sloper, block; the red outline, red-square button): use it to compare a
  style with the basic fit (W-KB:fita 1, 3, 5). A dress shell: Side/Waist darts, Jewel neckline,
  waist length, fitted sleeve, straight darted skirt to the knee; pants: slacks with darts; Very
  Close fit up to size 12-14, Close above (fita 1, 2).
- Suggested Close ease: blouse or dress 3" bust / 2" waist / 3" hips; coat 6 / 3 / 6 (fita 3).
- Ease is added to bust, waist, hip, crotch depth and sleeve cap (fita 11).
- "Waist darts" only styles take up less and have a bigger front armhole; for a closer fit choose
  a two-dart style (fita 4).
- Bust cup comes from Bust minus Under Bust; 6" difference = B cup, standard (measurea 6).
- Buttocks/Abdomen move the crotch point and side seam of pants and skirts and redistribute
  darts; they do not move side seams on dresses and jumpsuits (measurea 5, fita 6).
- L-shaped crotch curve: longer, for a rounder seat; J-shaped: shorter, flatter seat (fita 9).
- Jeans have the shortest crotch and hug; Slacks between; Trousers longest and hang away
  (measurea 10). Hip Huggers and Yoked Jeans sit 1.5" below the skirt/pant waist (fita 10).
- Measurement checks (measurea 2): CB length about 1.5" (+/- .25) longer than CF; Back Shoulder
  Width .5" to 2" more than Front; Front Shoulder Slope about .25-.5" more than Back Shoulder
  Slope and about 2.25-3" more than CF Length; Back Shoulder Slope longer than CB Length;
  Shoulder Length about 5"; Hip Depth not more than Crotch Depth (the back dart ends 1" above Hip
  Depth); Natural Waist is for all upper-body garments, Skirt/Pant Waist only for skirts/pants.
  **Conflict:** the program's own measurement help says the Front Shoulder Slope should be about
  1" longer than the Back Shoulder Slope (FORM frmImages; DEMO), the Knowledge Base .25-.5".
- Armhole that comes to a point: adjust Armhole Shape (Front/Back arrows, Reset); the sleeve
  follows (shapesa 1).
- Facings are made for necks and armholes; no linings (shapesa 4). Not every sleeve or collar
  goes with every bodice or neckline, so some are greyed (shapesa 6).
- On sleeve pieces the **front is on the right**, the back on the left (shapesa 9).
- Styles with straight side seams (T Shirt) are drafted to the largest of bust and hip
  (shapesa 11).

## Not known

Menus other than Pattern Editor's Tools and Yardage's File; how the full version's chart screen
saves and opens charts; the Utilities menu of the design window; which menu holds most Editor
commands; whether the two-letter codes can be typed; the exact DXF the full version writes (only
the demo's design-sheet DXF is in `format.md`).
