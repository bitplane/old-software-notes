# Generic CADD 6.0: what has been explored

### Tried here (retail 6.0, 29 Dec 2026)
All drawing commands, common edits and trims, text, linear/angular/radial/diameter dimensions, leader, hatch and fill by boundary, components, every save type but attributes, loading GCD / DWG (Level3) / DXF / batch / component after a restart, plotting to file (printer, HP-GL, PostScript). Screens and prompts are quoted below; drawings in the test drawings.

### Only from the help or menus (open, most useful first)
1. Snaps SI, SP, ST, SO, SL, SR; TO, QP.
2. Edits and shortcuts: MP, BE, OC/WC, OE/WE, OM/WM/WS/WR/DR, WZ/DZ, OG/WG/DG, UU.
3. Trims: AF, IT, MT, MX.
4. Object/window/fitted hatch and fill (OH, WH, FH, OF, WF, FF) and the HS settings.
5. Component handling: CE, CN, CX, CZ, CR, CD, XY, CI; attributes (all of them).
6. Text editing: TA, TG, TE, TP, TI, TD, TX, WT, LA; TS choices.
7. Layers: YD, YH, AL, YE/YR/YZ/YG, YL/YS. Views: ZV, NX, VP.
8. Dimension settings (US), UM modes, UV, UG.
9. FILE and MENUS extras: PL, EN, PD, DU, SV, DN, DX (file remove), FP, LV, VX, digitizer commands, DWGIN, HPGL to GCD, BOM, macros.
10. The help viewer beyond its first page.

### Traps
- Saving over a file asks "Overwrite or Rename old file to *.BAK (O/R)"; Esc cancels the save without a word.
- Loading adds to the drawing on screen: `dx` first.
- Keys pressed while an image is being written can cut the file short (Esc truncated a PCX).
- MSP 1 and MSP 2 both use `.MSP`.
- If CADD is killed while Help (a shell-out) is open, the next start says "Shell file detected. Restore session (Y/N)?".
- F10 (leave Help, finish Attribute Create) did not arrive through DOSBox-X from xdotool. A person at the keyboard may not have this problem.
- Mouse: middle button runs the highlighted menu entry; at Y/N prompts button 1 = yes, 2 = no.

## Checklist

`[x]` tried to completion here, `[~]` run but only partly checked, `[ ]` open. "help:" marks what only comes from the program's help or menu. Codes are typed; groups are the right-hand menus.

### DRAW

- [x] `PO` Point: one point per command; prompt for the point, then back to the command line (the second point needs PO again). Saved POINT.GCD.
- [x] `LI` Line: chain: typed `0,0` Return `10,0` Return, Esc ends. LINE.GCD.
- [ ] `L1` Indvl Line
- [x] `RE` Rectangle: two opposite corners `0,0` `10,6`. RECT.GCD.
- [x] `RP` Reg Polygon: "Change number of sides (5)  Limits: 3 to 255 >" 6 Return; menu "( Center construction )  Side construction", `c`; "Enter center of polygon >" `5,5`; "Enter one corner of the polygon >" `8,5`. RP.GCD.
- [x] `C2` Circle 2: centre `5,5`, rim `8,5`. CIRC2.GCD.
- [x] `C3` Circle 3: three rim points `0,0` `6,0` `3,3`. CIRC3.GCD.
- [x] `A2` Arc 2: centre `5,5`, start `8,5`, end `5,8`: quarter arc counterclockwise. ARC2.GCD.
- [x] `A3` Arc 3: `0,0` `5,3` `10,0`. ARC3.GCD.
- [x] `EP` Ellipse: major axis ends `0,0` `10,0`, minor point `5,3`, then Return = true ellipse. ELLIPSE.GCD.
- [x] `BV` Bezier Curve: chain through `0,0` `3,4` `6,0` `9,4`, `pu` finishes. BV.GCD.
- [x] `BW` Indvl Bezier: one Bezier: start, control, control, end (`0,0` `2,5` `8,5` `10,0`). BEZIER.GCD.
- [x] `CV` Curve: points `0,0` `3,4` `6,1` `10,5`, `pu` finishes. CURVE.GCD.
- [x] `L2` Double Lines: "Enter start point >>" `0,0` `10,0` `10,6`, Esc: two lines, mitred corner; default offsets left 1.0", right 0.0". DOUBLE.GCD.
- [~] `DB` Dbl Settings: menu seen: "Left offset (1.0")  Right offset (0.0")  Solid (OFF)  Auto fillet (OFF)  Fillet radius (0.5")"
- [x] `MU` MultiDraw: default settings draw 16 parallel lines in different colours around the path `0,0` `10,0` `10,6`. MULTI.GCD.
- [~] `MS` Mlt Settings: menu seen: "( Lines )  Beziers  Curves  Rubberbanding (OFF)  Auto fillet (OFF)"

### SNAPS

- [~] `SC` Close Point: used with `0.2,0.2`; result not checked on its own.
- [ ] `SO` Object
- [x] `SM` Midpoint: typed at a point prompt, then a point near the object `10,3`: line started at the midpoint of the right side (10,3).
- [ ] `SR` Percentage
- [ ] `SI` Intersction
- [ ] `SL` Parallel
- [ ] `SP` Perpendiculr
- [ ] `ST` Tangent
- [~] `SN` Arc Center: typed at a point prompt and used with `7,3`; result not checked on its own.
- [x] `SG` Grid: "* [SG] Snap to Grid is ON". Toggle.
- [ ] `GC` Component
- [ ] `SY` All Layer Sn
- [ ] `TO` Tolerance
- [ ] `QP` QuickPick

### TRIMS

- [x] `RM` Trim: "Object to trim >" `8,0`, "Trim to >" `6,2`: the part of the line that was PICKED is KEPT (6..10 stays, 0..6 goes). TRIMMED.GCD.
- [x] `XT` Extend: "Object to extend >" `3,0`, "Extend to >" `6,2`: line 0..4 reaches 6. EXTENDED.GCD.
- [x] `FI` Fillet: "Enter a point on the object to fillet >" picked `5,0` then `10,3` (typed): corner rounded at radius 2 and lines trimmed. FILLET.GCD.
- [x] `FR` Fillet Rad: fillet radius; set to 2 before FI.
- [ ] `AF` Autofillet
- [x] `CH` Chamfer: "Enter a point on first object to chamfer >" `5,0`, then `10,3`. CHAMFER.GCD (distances 2 and 0.5).
- [x] `CA` Chamfer Dist: "Change chamfer distance 1  (0.500) " >" 2, then "Change chamfer distance 2  (0.500) " >": Return keeps the old 0.5, so the chamfer is lopsided.
- [ ] `IT` Intersection
- [ ] `MT` Multi Trim
- [ ] `MX` Multi Extend

### CONSTRAINTS

- [x] `OR` Ortho Mode: "* [OR] Ortho Mode is ON". Toggle.
- [ ] `OA` Ortho Angle
- [ ] `TK` Tracking
- [ ] `SD` Show Dist
- [ ] `CF` Cursor Free
- [x] `GR` Grid On/Off: "* [GR] Display Grid is ON": dot grid, 1" spacing. Toggle.
- [~] `GS` Grid Size: "Change Grid Size X (1.000) " >"
- [ ] `GO` Grid Reorgin
- [ ] `CM` Cursor Move
- [~] `GS 1,!` 1.0  Grid: "Change Grid Size X (1.000) " >"
- [~] `GS 0.5,!` .5   Grid: "Change Grid Size X (1.000) " >"
- [ ] `MO` M E Origin
- [ ] `MR` M E Relative
- [ ] `MB` M E Basepnt
- [ ] `BP` Set Basepnt

### EDITS

- [ ] `MP` Move Point
- [x] `MV` Move: selection menu, `d` Return, reference point `0,0`, "Enter new location of reference point >" `5,2`. MOVED.GCD.
- [x] `CO` Copy: as MV, then after the new location asks "Enter number of copies (1 - 99) >": 2 with `0,0`>`6,0` makes copies at 6 and 12. COPIED.GCD.
- [x] `MI` Mirror Copy: selection, "Enter starting point of axis line >" `5,0`, "Enter ending point of axis line >" `5,5`: keeps the original and adds the mirror image. MIRROR.GCD.
- [x] `RC` Radial Copy: selection, "Enter an axis point >" `10,0`, "Enter total degrees to span >" 360, "Enter total number of items in span >" 4 (the original counts as one; copies turn). RADCOPY.GCD.
- [x] `RO` Rotate: selection, "Enter an axis point >" `0,0`, "Enter the angle >" 30: counterclockwise. ROTATED.GCD.
- [x] `SZ` Scale: selection, "Enter a reference point >" `0,0`, "Enter new X scale  (1.000)  >" 2, "Enter new Y scale  (2.000)  >" Return takes the X value. SCALED.GCD.
- [~] `CG` Change: selection, then "Change object(s) to: laYer (0)  Color (11)  Type (0)  Width (0)", selected objects shown dotted.
- [x] `OB` Object Break: "Enter a point on the object to break >" `5,0`, "Enter first break point >" `4,0`, "Enter second break point >" `6,0`: gap. BROKEN.GCD.
- [x] `SS` Stretch: first the selection menu (`d` Return), then "Place window around points to be moved >" two corners `3,-1` `5,4`, "Enter a reference point >" `4,0`, "Enter new location of reference point >" `6,0`: rectangle 4 wide becomes 6. STRETCH.GCD.
- [ ] `BE` Bezier Edit
- [ ] `ER` Erase
- [x] `EL` Erase Last: removes the last object made. ERASED.GCD.
- [x] `UE` UnErase: brings back what was erased. UNERASED.GCD.
- [x] `OO` Undo: undid the last circle. UNDONE.GCD.
- [ ] `UU` Redo

### SHORTCUTS

- [ ] `OC` Object Copy
- [ ] `WC` Window Copy
- [ ] `OE` Object Erase
- [ ] `WE` Window Erase
- [ ] `OM` Object Move
- [ ] `WM` Window Move
- [ ] `WS` Win Stretch
- [ ] `WR` Win Rotate
- [ ] `DR` Dwg Rotate
- [ ] `WZ` Window Scale
- [ ] `DZ` Dwg Scale
- [ ] `OG` Obj Change
- [ ] `WG` Win Change
- [ ] `DG` Dwg Change

### TEXT

- [x] `TL` Line Place: "Enter starting point >" `1,1`, type the line, Return, Esc. Default font MAIN, height 1.0". TEXT.GCD.
- [ ] `TA` Append
- [ ] `TG` Change
- [ ] `TE` Edit
- [ ] `TP` Char Place
- [ ] `TI` Insert
- [ ] `TD` Delete
- [ ] `TX` Replace
- [ ] `WT` Font Create
- [ ] `LA` Load ASCII
- [~] `TS` Txt Settings: menu: "Font (MAIN)  siZe (1.0")  fIlled (OFF)  Justification (left)  Slant (0.0°)  Aspect (1.0)  Rotation (0.0°)  Color (11)  sPacing"
- [ ] `MH` Match Params

### COMPONENTS

- [x] `CP` Place: "Select component from side menu >>" type PAD Return; "Enter placement location >" `8,0`; "Type [IP] to change insertion point". COMP2.GCD.
- [x] `CC` Create: selection menu "Window Object laYer Drawing Crossing Last Filter[OFF]"; `d` Return (# objects = 5); "Enter component name >" PAD; "Enter component reference point >" `0,0`; "<RET> to complete  Replace original", `r`. COMP.GCD.
- [ ] `CW` Win Create
- [ ] `CZ` Scale
- [ ] `CR` Rotation
- [ ] `CE` Explode
- [ ] `CN` Replace
- [ ] `CX` Remove
- [ ] `CI` Image
- [ ] `XY` Explode Layr
- [x] `SA c` Save: menu "Drawing Component Batch file aTtribute Level3 drawing Image DXF"; `d`, then "Save file as >> \CADD6\GCD\UNTITLED"; typing a name replaces the default.
- [x] `LO c` Load: menu "Drawing Component Batch file aTtribute aScii AutoCAD drawing DXF"; after the name a drawing asks "Enter an insert origin >  Press <RET> for 0,0 origin". Loading adds to what is on screen, so `dx` first. `lo d`, `lo x`, `lo b`, `lo c` tried.
- [ ] `CD` Comp Dump

### ATTRIBUTES

- [~] `AC` Create: "Enter attribute name >" TAG, "Enter first label >", "Enter next label >", "Press <F10> when finished". F10 sent by xdotool (two ways) never arrived; the workshop's other notes say a BIOS-level F10 works.
- [ ] `AT` Attach
- [ ] `DE` Detach
- [ ] `AE` Edit
- [x] `LO t` Load: menu "Drawing Component Batch file aTtribute aScii AutoCAD drawing DXF"; after the name a drawing asks "Enter an insert origin >  Press <RET> for 0,0 origin". Loading adds to what is on screen, so `dx` first. `lo d`, `lo x`, `lo b`, `lo c` tried.
- [x] `SA t` Save: menu "Drawing Component Batch file aTtribute Level3 drawing Image DXF"; `d`, then "Save file as >> \CADD6\GCD\UNTITLED"; typing a name replaces the default.
- [ ] `XA` Export
- [ ] `AS` Atb Settings

### ZOOMS

- [x] `ZA` All: fits the drawing to the screen.
- [x] `ZW` Window: two corners `0,0` `5,3` filled the screen with that window.
- [x] `ZI` In: "Enter center of zoom >" `5,3`: scale 1:1.433 became 1:0.717.
- [~] `ZO` Out: typed at the ZI prompt both show: "[ZI] Zoom In [ZO] Zoom Out".
- [x] `PA` Pan: "Enter new center of view >".
- [x] `ZP` Previous: back to the previous view.
- [ ] `VP` Multiview
- [ ] `VS` MV Settings
- [x] `RD` Redraw: redraws.
- [ ] `BR` Backwards
- [ ] `WD` Win Redraw
- [ ] `ZL` Limits
- [ ] `ZM` Value
- [x] `NV` Name View: "Enter view name >" DETAIL Return: names the view on screen, no points asked. VIEW.GCD.
- [ ] `ZV` Zoom to View
- [ ] `NX` Delete View

### DIMENSIONS

- [x] `UD h,lx` Horizontal: as typed: `ud` `h` `lx`. "Enter first point >" `0,0`, "Enter next point >" `10,0`, "# = 10.000"  > #" Return accepts, "Enter location of dimension >" `5,3`. DIMHOR.GCD.
- [x] `UD v,lx` Vertical: as typed: `ud` `h` `lx`. "Enter first point >" `0,0`, "Enter next point >" `10,0`, "# = 10.000"  > #" Return accepts, "Enter location of dimension >" `5,3`. DIMHOR.GCD.
- [x] `UD a,lx` Aligned: as typed: `ud` `h` `lx`. "Enter first point >" `0,0`, "Enter next point >" `10,0`, "# = 10.000"  > #" Return accepts, "Enter location of dimension >" `5,3`. DIMHOR.GCD.
- [x] `UD e,~,lx` At an Angle: as typed: `ud` `h` `lx`. "Enter first point >" `0,0`, "Enter next point >" `10,0`, "# = 10.000"  > #" Return accepts, "Enter location of dimension >" `5,3`. DIMHOR.GCD.
- [~] `UM` Mode: menu: "( Single )  Partitioned  Cumulative"
- [ ] `PF` Proximity
- [x] `AX` Angular: "Enter center point >" `0,0`, "Enter point on first radius >" `6,0`, "Enter point on next radius >" `6,6`, "Enter location of dimension >" `5,2`, "# = 45.000°" Return. ANGLE.GCD.
- [x] `RX` Radial: "Select arc or circle >" typed rim point `8,5` works, Return accepts "#", "Place dimension >" `11,8`. RADIAL.GCD.
- [x] `IX` Diameter: diameter: "Select arc or circle >" `8,5`, Return accepts "#", place `11,8`: shows 6.000". DIAM.GCD.
- [x] `LE` Leader: "Enter string >" Note, "Enter leader starting point >" `0,0`, "Enter leader terminal point >" `4,4`, then "Enter a point indicating shoulder direction >" `8,4`: arrow, shoulder and the text. LEADER.GCD.
- [ ] `LL` Shoulder Length
- [ ] `UV` Dim Move
- [ ] `UG` Dim Change
- [~] `US` Dim Settings: menu: "Text  Extensions  Arrows  Dim line  Font (ENGINEER)  Layer (0)  Color (11)"

### LAYERS

- [ ] `AL` All Layers
- [x] `YC` Set Current: "Select layer from side menu >>", typing 5 Return works; status "Layer: 5". LINELAY.GCD.
- [ ] `YD` Display
- [x] `YN` Name: "Select layer from side menu >>" 0, "Enter layer name (8 chars max.) >" WALLS; status line shows "Layer: WALLS". LAYNAME.GCD.
- [ ] `YH` Hide
- [ ] `YE` Erase
- [ ] `YR` Rotate
- [ ] `YZ` Scale
- [ ] `YG` Change
- [ ] `UL` Dimension
- [ ] `YL` Layer Load
- [ ] `YS ~,~` Layer Save

### HATCH/FILL

- [ ] `WH` Window Hatch
- [ ] `OH` Object Hatch
- [ ] `FH` Fitted Hatch
- [x] `BH` Bound Hatch: four corners `0,0` `10,0` `10,6` `0,6`, `pu` closes and hatches with the default NET pattern at 1.0" scale, boundary not kept. HATCH.GCD.
- [~] `HS` Hch Settings: menu: "Pattern (NET)  Scale (1.0")  Rotation (0.0°)  Color (11)  Display (ON)  Boundary (OFF)"
- [ ] `PU` --------------
- [ ] `WF` Window Fill
- [ ] `OF` Object Fill
- [ ] `FF` Fitted Fill
- [x] `BF` Bound Fill: same points, solid fill. FILL.GCD.
- [~] `FC` Fill Color: prompt: "Change color number  (11)   Limits: 0 to 255 >"

### DISPLAY

- [x] `LC` Line Color: "Change color number  (11)   Limits: 0 to 255 >" 12: status line shows 12 in red. LINECOL.GCD.
- [x] `LT` Line Type: "Change Line type  (0)   Limits: 0 to 255 >" 2 = long dashes. LINETYPE.GCD.
- [x] `LW` Line Width: "Change Line width  (0)   Limits: 0 to 255 >" 3 = thick line on screen. LINEWID.GCD.
- [~] `LZ` Line Scale: prompt: "Change multiplier  (1.000) " >"
- [~] `CS` Color: menu: "Line (11)  Text (11)  Dimension (11)  Attribute (11)  Hatch (11)  Fill (11)"
- [ ] `UN` Units
- [ ] `DC` Coordinates
- [ ] `NF` Num Display
- [ ] `DI` Screen Dsply
- [ ] `PR` Ref. Points
- [ ] `PC` Con. Points
- [ ] `PS` Std. Points
- [ ] `OD` Object Drag
- [ ] `RB` Rubberband
- [ ] `FA` Fast Redraw
- [ ] `HI` Highlight

### UTILITIES

- [ ] `EX` Explode
- [x] `ME` Measure: menu "Distance  Area  2-point angle  3-point angle". `d`: `0,0` `10,6` gives "Distance = 11.662"   Total Distance = 11.662"   Angle = 30.964°", Esc ends. `a`: "Enter first point >", points, `pu`, "press <ESC> to show area !" (the area figure itself not captured).
- [ ] `SF` Screen Flip
- [x] `OI o,@,!` Object Info: selection menu; `o`, "Pick object >", Return: full text screen "Object: line  ID#: 16  Data Points: 2 / Color: 11  Layer: 0  Ltype: 0  Width: 0 / Pt1: X 10.000 Y 3.000  Pt2: X 5.000 Y 3.000 / Length: 5.000"  Angle: 180.000°", keys PgDn, PgUp, G, Home/End, Esc.
- [ ] `EF` Filter
- [ ] `SE` Selection
- [ ] `SH` Shell Exe
- [ ] `TV` View Fst Txt
- [ ] `LS` Set Limits
- [ ] `DO` Dwg Origin
- [ ] `SB` Save Batch
- [ ] `BS` Sel Save Btc
- [ ] `MA` Macro Assign
- [ ] `BI` Bill Materl
- [ ] `SH bom,!` Shell to BOM

### FILE

- [x] `DP 1,1` Plot: text screen "Output menu for: EPSON 8 PIN - HIGH RES.": "1) Send to (plotter, printer, postscript)  2) Port (COM1, COM2, LPT1, LPT2, LPT3, File)  3) Page size  4) Options  5) Select view type: Fit full drawing  6) Page setup  7) Start plot  ESC) Return to drawing". File: `2`, `6`, type the name, Return, `7`. PostScript ports: 6 "Device file", 7 "EPS file". Plotter preset: H.P. 7475A; its options: "Configure new plotter, Plot hardware arcs & circles: OFF, Pen settings, Import plotter command file OFF, Number of copies 1".
- [x] `DP 1,2` Print: text screen "Output menu for: EPSON 8 PIN - HIGH RES.": "1) Send to (plotter, printer, postscript)  2) Port (COM1, COM2, LPT1, LPT2, LPT3, File)  3) Page size  4) Options  5) Select view type: Fit full drawing  6) Page setup  7) Start plot  ESC) Return to drawing". File: `2`, `6`, type the name, Return, `7`. PostScript ports: 6 "Device file", 7 "EPS file". Plotter preset: H.P. 7475A; its options: "Configure new plotter, Plot hardware arcs & circles: OFF, Pen settings, Import plotter command file OFF, Number of copies 1".
- [x] `DP 1,3` Postscript: text screen "Output menu for: EPSON 8 PIN - HIGH RES.": "1) Send to (plotter, printer, postscript)  2) Port (COM1, COM2, LPT1, LPT2, LPT3, File)  3) Page size  4) Options  5) Select view type: Fit full drawing  6) Page setup  7) Start plot  ESC) Return to drawing". File: `2`, `6`, type the name, Return, `7`. PostScript ports: 6 "Device file", 7 "EPS file". Plotter preset: H.P. 7475A; its options: "Configure new plotter, Plot hardware arcs & circles: OFF, Pen settings, Import plotter command file OFF, Number of copies 1".
- [ ] `PL` Select Plot
- [ ] `EN` Environment
- [ ] `PD` Pack Data
- [ ] `DU` Def Unload
- [ ] `SV` Sel Save Dwg
- [ ] `DN` Dwg Rename
- [x] `DX` Dwg Remove: "Do you really want to remove the current drawing? (Y/N) >"; `y` clears. Colour, type, width, layer settings stay.
- [x] `LO` Load: menu "Drawing Component Batch file aTtribute aScii AutoCAD drawing DXF"; after the name a drawing asks "Enter an insert origin >  Press <RET> for 0,0 origin". Loading adds to what is on screen, so `dx` first. `lo d`, `lo x`, `lo b`, `lo c` tried.
- [x] `SA` Save: menu "Drawing Component Batch file aTtribute Level3 drawing Image DXF"; `d`, then "Save file as >> \CADD6\GCD\UNTITLED"; typing a name replaces the default.
- [ ] `FP` File Paths
- [x] `QU` Quit: "[QU] Quit !  Save current drawing?  (Y/N) >  ( mouse: 1 = yes  2 = no )".

### MENUS

- [ ] `LV` Load Menu
- [ ] `VX lv` New Menu
- [ ] `VX` Remove Menu
- [ ] `VM` Display Menu
- [ ] `LD` Load Dig Mnu
- [ ] `DM` Select Dmenu
- [ ] `DA` Dwg Align
- [ ] `AA` Active Area
- [ ] `TM` Trace Mode
- [ ] `RZ` Trace Scale

### CONVERT

- [x] `LO a` DWGIN: menu "Drawing Component Batch file aTtribute aScii AutoCAD drawing DXF"; after the name a drawing asks "Enter an insert origin >  Press <RET> for 0,0 origin". Loading adds to what is on screen, so `dx` first. `lo d`, `lo x`, `lo b`, `lo c` tried.
- [x] `LO x` DXFIN: menu "Drawing Component Batch file aTtribute aScii AutoCAD drawing DXF"; after the name a drawing asks "Enter an insert origin >  Press <RET> for 0,0 origin". Loading adds to what is on screen, so `dx` first. `lo d`, `lo x`, `lo b`, `lo c` tried.
- [x] `SA x` DXFOUT: menu "Drawing Component Batch file aTtribute Level3 drawing Image DXF"; `d`, then "Save file as >> \CADD6\GCD\UNTITLED"; typing a name replaces the default.
- [ ] `XG` Xchg Setup
- [ ] `SH hp,!` HPGL to GCD

### Other commands and keys

- [x] `UD h LX`: menu "( Aligned )  Horizontal  Vertical  at an anglE"; `h`.
- [x] `LX`: "Linear Dimension - Single mode"; see UD.
- [x] `TR`: "Change Text Rotation  (0.000)  Limits: -360.000 to 360.000 >" 30. TEXTROT.GCD.
- [x] `TZ`: "Change Text Size (1.000) " >" 2. TEXTBIG.GCD (pair with TEXT.GCD).
- [x] `SA (name exists)`: "File exists, Overwrite or Rename old file to *.BAK (O/R) >".
- [x] `SA (formats)`: `sa` then `d` drawing (.GCD, in \CADD6\GCD), `c` component (.CMP, asks to "Select component from side menu >>", goes to \CADD6\CMP), `b` batch (.MCR, \CADD6\MCR), `l` Level3 drawing (.DWG, in GCD), `x` DXF, `i` image. All written; see testdata/README.md.
- [x] `SA i`: image menu "PCX  TIFF  BMP  IMG  MSP 2.0  MSP 1.0", then "Number of colors (16)  Background (white)", Return, "Save file as >>". "Image saved". Do not press keys while it writes: Esc truncated a PCX.
- [~] `HE`: opens "Generic CADD 6.0 On-line Manual" (F1 Help, F10 Exit, Esc), first page "Alphabetical Contents A,B". F10 from xdotool never arrived and Esc did not leave the first page, so CADD had to be stopped.
- [x] `middle button`: runs the highlighted right-menu entry (saw it run QUIT).
