# MiniCAD 7 demo: 3D, building parts, views, rendering, MiniPascal

Third explore agent (3D), 29 December 2026. Workspace **7STANDRD**. 2D and data are in `explored.md`.
Marks: **[x]** tried to completion; **[~]** tried in part (dialog, menu or prompt seen, effect not checked); **[ ]** open.
"help [n]" = from the help, not tried. Quoted words are as on screen or, where said, as in the program's resources.

## For the writer

Most useful facts:
- **All the modelling shown here works in the demo** (it only cannot save or export): Extrude, Multiple Extrude,
  Sweep, Add / Subtract / Intersect Solids, Floor, Column, walls, eight renderings, standard views, perspective.
- Extrude: select 2D shapes, Ctrl+E (Model > Extrude), "Set Z Height" > type the height > OK.
- **Walls are flat unless the layer has a height**: Organize > Layers..., field **±Z** (help calls it DZ), before
  drawing (help [281]). The script below does it with `SetZVals(0,1.5)`.
- **Trap: choosing the Fancy Door tool killed the program** ("Runtime Error! ... abnormal program termination",
  `3d-fancy-door-crash.png`). Seen once, in Wine; not retried. Do not say doors cannot be made: only this.
- **MiniPascal works from a text file** (File > Import > Import Text Format) and is the quickest way to make 3D.
  The program's resources hold a reference of about 400 routines (names at the end); the help text has none.
- A 3D tool on a layer in plan view asks: "The 3D tools are not available while the active layer is in plan
  projection.  Would you like to switch this layer to orthogonal projection?" (wording from `MINICAD.RSR`; the
  dialog had a "Yes Always" button). Walkthrough outside perspective asks: "This tool works only in perspective
  projection. Would you like to change projection to perspective?"
- **Trap:** while a prompt such as "Draw the view line..." or a wall chain is unfinished, menus do not open and
  clicks on the drawing or palettes count as points.

Added by the second 3D round (details in "Second round" near the end):
- **Stacked layers:** give Layer-1 a height (±Z 1") and press New: the next layer comes with **Z 1", ±Z 1"** by itself.
- **Door and window libraries** are `ToolKit\5_AEC\08_DR&WN\` (`RESDOR3D.MCD`, `RESWIN3D.MCD`, 2D and commercial
  ones beside them), reached through Window > Resources (Ctrl+R). **Trap:** set the layer scale first: in a 1:1 drawing
  Import answers "The symbol is too large to fit into the current document.  Try setting your scale to match the source
  document and import again."
- **MiniCAD 7 has no sphere, hemisphere, cone or mesh drawing tool** (none in the palette, the menus or the help;
  searched the help and `MINICAD.RSR`). Meshes come from Convert to Mesh, pointed solids from Multiple Extrude to a
  locus (help [550]).
- **3D Polygon works** (click the corners, then the first one again).
- **Convert to Mesh** and **Convert to 3D Polys** work on an extrude (Obj Info **Mesh**; **Group**).

Open, most useful first: a door and a window actually put into a wall (import works, placing was not reached), roof,
Set 3D View, walkthrough / flyover, sun and light effect on shading, 3D Reshape, working
planes, Create Layer Link, terrain, MiniPascal editor, 3D Locus, Mirror, Rotate, Align Plane, Wall Framer, Cut
2D/3D Section, textures, Fancy Door retry. **Unexplained:** Extruded Rectangle and Extruded Polygon made no object
here; do not write that they do not work, give the help's steps and say they were not confirmed.

## How this session ran (for another agent)

Own copy of the set: `~/work/minicad-3d` (prefix copied, display 186): `s10-start.sh` starts it,
`lib.sh` drives it, `s75-start.sh` restarts and lays out the screen. No textures, lights or QuickDraw 3D files were
added. Layout: drawing window maximized (button 727,35), 2D palette moved to 700,45, Obj Info to 775,45, 3D to
940,330, constraints to 940,480. Menus then at y 11: File 31, Edit 62, Tool 95, Organize 141, Page 191, Text 229,
Model 268, View 310, Window 354, Help 399. At 100 %, 1" = 72 px. After the View bar's page button and "100", 0",0"
was at screen 505,405 (before that 388,297). A double-click to end a wall chain often did nothing with xdotool;
two `click 1` 0.1 s apart worked.

## Model menu (`3d-menus-model-view.png`)

Add Solids, Subtract Solids..., Intersect Solids | Extrude (Ctrl+E), Multiple Extrude, Sweep, Convert to Mesh,
Convert to 3D Polys | Terrain Modeler > | Floor..., Column..., Roof..., Wall Framer | Cut 2D Section, Cut 3D
Section | Rotate to Zero. With nothing selected everything from Extrude to Convert to 3D Polys, Floor, Column,
Roof and Rotate to Zero is grey.

- [x] **Extrude**: rectangle 2" x 1" (double-click the Rectangle tool > "Create Rectangle": Width (x), Height (y),
  Use Next Click or X, Y, Align Point To; click in each box) > Ctrl+E > **Set Z Height**: "Height (Z):" 0", OK,
  Cancel. Typed 1: Obj Info **Extrude**, ±X 2", ±Y 1", Extr 1" (`3d-set-z-height.png`, `3d-extrude.png`).
  Two extrudes selected together read **Extrudes**.
- [x] **Multiple Extrude**: squares 2" and 1", one inside the other; Edit > Select All; Model > Multiple Extrude >
  "Set Z Height" > 1. A truncated pyramid: Obj Info **Multiple**, ±X 2", ±Y 2", Extr 1" (`3d-multiple-extrude.png`).
  Help [550]: a 2D locus in the series gives a point (pyramid, cone).
- [x] **Sweep**: 2D locus at 0,0 (2D palette, flyout of the symbol/locus button); rectangle from x = 1" to about
  1.58", y = 0 to 1" (the 30° angle snap set the width, .57735"); select both; Model > Sweep. No dialog. It turns
  the shape about a line through the locus **parallel to the drawing's Y axis**, so the ring stands on edge.
  Obj Info **Sweep**: Height 1", Pitch 0", Radius 1.5773", more... (`3d-sweep-floor-dialog.png`). Help [601]:
  arc 360° and 10° segments by default; without a locus it turns about itself; not on groups.
- [x] **Add Solids**: a 2" square extruded 1" and a 1" circle on its corner extruded 2"; select both; Model >
  Add Solids. One object, Obj Info **Solid** (only Class and Layer) (`3d-add-solids.png`).
- [x] **Subtract Solids...**: same two. A small untitled box: "Back |< < > >| Front", "Description", Cancel, OK;
  the arrows step through the objects, the one drawn **thick** is the one to be cut from. OK with the box thick:
  the box with a quarter-round bite (`3d-subtract-dialog.png`, `3d-subtract-intersect.png`).
- [x] **Intersect Solids**: same two; only the shared quarter cylinder stays, **Solid**.
- Selecting a finished Solid with these again (after Add Solids, Select All, Subtract) gave: "There were objects
  selected which are illegal in 3D solids. They have been deselected." Ctrl+Z after a change of rendering did
  not take the solid operation back (seen twice). Help [433]: extrudes, multiple extrudes, sweeps; not walls.
- [x] Convert to Mesh, Convert to 3D Polys (see "Second round").
- [ ] Rotate to Zero, Cut 2D Section, Cut 3D Section, Wall Framer.
- [x] **Floor...**: rectangle 2" x 1" > **Create Floor**: Bottom Z 0", Thickness 0" (click in the box), OK, Cancel.
  With 1/4": Obj Info **Floor**, Bot Z 0", Thick 1/4"; a slab in isometric (`3d-floor-column-roof-dialogs.png`).
- [x] **Column...**: circle > **Column Preferences**: Height 0". The box is **not** preselected: double-click it
  first, or the column gets height 0 and looks dashed. With 2: Obj Info **Column**, Bot Z 0", Thick 2"
  (`3d-roof-prompts-column.png`).
- [~] **Roof...**: square > **Create Roof**: Roof Slope: Angle / Rise over Run / Peak Height above Axis; Axis Z,
  Angle; Thickness and Miter: Vertical Miter / Horizontal Miter / Double Miter; Thickness; OK, Cancel. After OK
  the mode bar says "Drag a single line to define the roof axis." then "Click on the side of the axis which will
  represent the high side of the roof." With Axis Z 1, Angle 30, Thickness 1/4 an object **Roof** was made (Axis Z
  1", Angle 30°, Rise .00283..., Run...), but with stray points from the script, and its shape was never seen.
- [~] **Terrain Modeler >** (menu seen, `3d-light-terrain.png`): New DTM..., Recalculate, Settings..., View
  Options..., Go to Data View, Display Area, Volumes..., Float 3D Objects, Delete..., Filter 3D Polygons...

## Walls (2D palette, bottom right)

- [x] **Wall**: mode bar "Wall tool. Create wall mode.": 3 buttons (create wall and two joining modes), 4 control
  line modes (help [281]: back edge, centre, front edge, offset), preferences. **Wall Preferences**: Separation 0"
  (thickness), Control Offset 0", Caps: None, Type: Flat, Auto Join (ticked), Cavity Lines..., OK, Cancel
  (`3d-wall-preferences.png`). Separation 1/4, click the start, click each corner, double-click to end: a 4" x 2"
  room with mitred corners, each piece a **Wall** (Obj Info: X, Y, ±X, more...). Menus stay shut until ended.
  Help [281] says press-drag-release; separate clicks worked.
- [ ] Join tools (help [283-284]), Duplicate Symbol In Wall, ButtJoin, YJoin, double-click "Create Wall" (help [282]).
- **Windows / doors.** [!] Fancy Door: hold the Straight Stair button (row 279, right) and slide one place right.
  Mode bar "Create fancy doors", 4 kind buttons and a preferences button; then the runtime error above.
  [ ] Straight Stair, Shutter (third in that flyout). Help [287-289]: choose a symbol in Resources, take the 2D
  Symbol tool and click on a wall; the symbol breaks the wall. Not tried. `AddSymToWall` was refused (below).

## Layers and the stacked model

- [x] Organize > Layers... > **Layers Setup**: Name, list, Active Layer, Normal / Grayed / Invisible, **Z**,
  **±Z**, Transfer Mode (Paint), Colors..., Scale..., New, Remove, Description, OK. ±Z = 1 accepted
  (`3d-layers-z-dz.png`).
- [ ] Two layers at different Z, View > Create Layer Link..., Align Layer Views. Help [70]: a new layer's Z starts
  at the previous layer's Z + ±Z. From the resources: "You do not have another layer with which to create a
  Layer Link."

## 3D Tools palette (`3d-tool-flyouts.png`, `3d-tool-mode-bars.png`)

Five rows of two; flyouts in brackets.
1. Light Creation | 3D Selection
2. Walkthrough (Translate View) | Flyover (Rotate View)
3. Set Working Plane | 3D Reshape
4. Extruded Rectangle (3D Polygon, Extruded Polygon; the resources call one "3D Slab") | 3D Symbol Insertion (3D Locus)
5. 3D Mirror | 3D Rotate (Align Plane)

Mode bars: Light "Create Directional Light", 3 kinds (directional, point, spot) and a preferences button;
3D Selection, 5 view buttons; Walkthrough, 4 moves and a view button; Flyover, 3 rotation-centre buttons and 4
moves; Mirror, 2 + 1; 3D Rotate, 2 + 2.

- [~] **Light Creation**: a click in the drawing brought up **Light Preferences** (seen once, after a muddled
  script): All Lights On/Off, Brightness 75 %, Color, Cast Shadows [on]; Point Lights: Dist Falloff None; Spot
  Lights: Spread 30°, Beam 15°, Dist Falloff None, Ang Falloff Normal (`3d-light-terrain.png`). Placing and its
  effect on rendering: not checked.
- [~] **Walkthrough**: the perspective prompt, "No" and another button. In perspective a short upward drag
  changed nothing visible.
- [~] **Flyover / Rotate View**: took the second item of the right-hand flyout (by the icons, Rotate View) and
  dragged: the model tumbled (`3d-perspective-flyover.png`). Which of the two it was is not confirmed. Help [304]:
  drag to circle the model; Shift shows outlines only.
- [ ] 3D Selection, Translate View, Set Working Plane, 3D Reshape, all drawing tools, Mirror, Rotate, Align Plane.
  Help [291-312, 364-382] for how. From the resources: "The Align Plane tool does not work with walls or roofs.";
  "Only one 3D object can be reshaped at a time."
- [ ] Working planes: View > Move Working Plane..., Rotate Working Plane... (grey in plan), Window > Working
  Planes. Help [432]: Add saves a plane, double-click it to go back.
- 3D constraints: in a 3D view the Constraints palette's last row changes to two plane icons.

## View menu (`3d-menus-model-view.png`)

Standard Views > | Projection > | Rendering > | Perspective > | Lighting > | Create Layer Link... | Move Working
Plane..., Rotate Working Plane... | Set 3D View (Ctrl+0), Rotate 3D View...

- [x] **Standard Views**: Top/Plan (Ctrl+5), Top, Front, Right, Bottom, Back, Left, Right Isometric, Left
  Isometric, Right Rear Iso, Left Rear Iso, Lower Right Iso, Lower Left Iso, Lower Right Rear, Lower Left Rear.
  Tried: Top/Plan, Front, Right Isometric.
- [x] **Projection** (`3d-projection-menu-walk-prompt.png`): Top/Plan, Orthogonal, Perspective, Oblique Cavalier
  45, Cavalier 30, Cabinet 45, Cabinet 30. Tried: Perspective (converging walls). [ ] the obliques.
- [x] **Rendering**, all on one house (`3d-rendering-kinds.png`): **Wireframe** all edges; **Quick** fast surfaces
  with grey sides; **Solid** white hidden-surface; **Shaded Solid** white and grey by face; **Shaded - No Lines**
  grey faces only, white ones vanish on white paper; **Final Shaded Solid** like Shaded; **Final Hidden Line**
  lines only, hidden ones removed; **Dashed Hidden Line** hidden ones dashed. Shaded pictures are flat greys.
  No textures were seen in any menu; no QuickDraw 3D item in this menu (only File > Export, grey).
- [~] **Perspective**: Set Perspective..., Narrow, Normal, Wide Perspective. **Set Perspective**: "Perspective:"
  9.76, OK, Cancel (`3d-set-perspective-set-view.png`).
- [~] **Lighting > Set Layer Ambient...**: **Set Ambient Light**: On/Off, Brightness 25 %, Color, Description.
- [~] **Lighting > Set Sun Position...**: **Set Sun Position**: Latitude 39° N/S, Longitude 77° E/W, Time Zone
  Meridian "Eastern 75° W", Page North 0°, Month, Day, Time (AM/PM), Daylight Savings; Results: Azimuth 6°,
  Elevation 33°, True Solar Time 11:38 AM (for January 31, 12:00). OK, Cancel (`3d-light-terrain.png`).
- [~] **Set 3D View** (Ctrl+0): no dialog; mode bar "Draw the view line starting at the viewer location."
- [ ] Rotate 3D View... (help [579]), Create Layer Link..., working plane items.

## MiniPascal

- [x] Run a file: File > Import > Import Text Format > file box, type the path, Return; it runs at once.
  Our first script (`3d-minipascal-box.png`), which drew a 2" square and extruded it 1" (Obj Info **Extrude**,
  ±X 2", ±Y 2", Extr 1"):

        PROCEDURE BoxTest;
        BEGIN
          BeginXtrd(0,1);
            Rect(-1,1,1,-1);
          EndXtrd;
        END;
        RUN(BoxTest);

- [x] A house: symbol, layer with height, four walls, floor, 3D polygon. It ran and made what
  `3d-rendering-kinds.png` shows (the walls stand on layer "Walls"; the triangle is the Poly3D):

        PROCEDURE House;
        BEGIN
          BeginSym('OurWindow');
            BeginXtrd(0,0.6); Rect(-0.4,0.1,0.4,-0.1); EndXtrd;
          EndSym;
          Layer('Walls'); SetZVals(0,1.5); SetWallWidth(0.2);
          Wall(-2,-1.5,2,-1.5);  Wall(2,-1.5,2,1.5);
          Wall(2,1.5,-2,1.5);    Wall(-2,1.5,-2,-1.5);
          BeginFloor(0.2); Rect(-2.5,2,2.5,-2); EndGroup;
          Poly3D(2.5,0,0, 3.5,0,0, 3,0,1.5);
        END;
        RUN(House);

- Errors: "A MiniPascal error has occurred.  Refer to the file "Error Output" for a further explanation."
  (`ErrorOut.txt` in the program folder). One bad line and nothing is drawn.
- **Two lines the built-in reference gets wrong or we misread** (both refused):
  `AddSymToWall(h,'OurWindow',1,0.5);` after `h := LNewObj;` > "Invalid parameter.", "Comma expected.", "Number of
  parameters does not agree with declaration." (reference: `AddSymToWall(h:HANDLE;Name:STRING;Distance,Height:REAL)`).
  `BeginRoof(-2,-1.5,2,-1.5,0,0,1,3,0.1,1,0);` > "Incorrect symbol after statement.", "Right parentheses expected."
- [ ] The editor. Help [422-423]: Window > Resources > New... > "MiniPascal Command" > Create, choose or make a
  command palette, name it; "MiniCAD Command Editor" with Procedures and Criteria buttons; Edit... to change it.
  Help [425]: select a macro in Resources and click Run. Not tried.

## Command names (from the program's built-in reference, not the help)

**Menus and selection** (5)
DoMenu, DSelectAll, SelectAll, SetSelect, SetDSelect

**2D objects and dimensions** (24)
Arc, ArcTo, CurveThrough, CurveTo, DimArcText, DimText, AngularDim, CircularDim, LinearDim, EndObject, Layer,
LayerReference, Line, LineTo, Locus, Locus3D, Move, MoveTo, Oval, PenLoc, Poly, Poly3D, Rect, RRect

**Groups, worksheets, symbols, folders, text** (14)
BeginGroup, UnGroup, SprdSheet, SprdAlign, SprdBorder, SprdFormat, SprdWidth, LoadCell, BeginSym, SymLocus, Symbol,
BeginFolder, TextOrigin, BeginText

**3D objects** (8)
BeginMesh, BeginXtrd, BeginMXtrd, BeginSweep, BeginPoly, BeginRoof, BeginFloor, AddPoint

**Walls** (7)
Wall, WallTo, BreakWall, WallPeak, WallCap, AddCavity, ClearCavities

**Arrows, fill, pen, names, visibility, text style** (31)
ArrowHead, ArrowSize, ClosePoly, OpenPoly, CopyMode, NameObject, NameClass, FillPat, FillFore, FillBack, PenFore,
PenBack, LckObjs, UnLckObjs, PenPat, PenSize, PushAttrs, PopAttrs, Smooth, ShowLayer, HideLayer, GrayLayer,
ShowClass, HideClass, TextFace, TextFlip, TextFont, TextJust, TextRotate, TextSize, TextSpace

**Drawing settings and units** (28)
GetUnits, SingleTolerance, DoubleTolerance, DoubleFixedTolerance, LimitTolerance, AddDashStyle, Absolute, Relative,
AngleVar, DoubLines, DrwSize, GridLines, Marker, PenGrid, Redraw, SetOrigin, SetScale, Snap, SetUnits, Units,
SetTool, SetConstrain, SetActSymbol, SetZVals, SetZoom, SetVCenter, SetWallWidth, SetLScale

**Editing and moving** (13)
DeleteObjs, Duplicate, FlipHor, FlipVer, Forward, Backward, MoveFront, MoveBack, MoveObjs, Move3D, Rotate,
Rotate3D, Scale

**Views, date, waiting, colour** (11)
DelClass, DelName, VSave, VRestore, VDelete, SysBeep, FndError, Date, Wait, ColorIndexToRGB, RGBToColorIndex

**Dialogs** (26)
AngDialog, DistDialog, IntDialog, PtDialog, RealDialog, StrDialog, YNDialog, AlrtDialog, AngDialog3D, PtDialog3D,
DidCancel, BeginDialog, EndDialog, AddButton, AddField, GetDialog, ClrDialog, DialogEvent, GetField, SetField,
SelField, SetItem, ItemSel, ValidNumStr, ValidAngStr, GetScreen

**Files and running** (13)
Open, GetFile, Read, ReadLn, EOF, EOLN, Rewrite, PutFile, Append, Close, Write, WriteLn, Run

**Loops, cells, measuring objects** (23)
ForEachObject, CellString, CellValue, Angle, Area, Count, Height, Length, ObjectType, Perim, SelectObjs,
DSelectObjs, Width, XCenter, YCenter, LeftBound, TopBound, RightBound, BotBound, GetFont, GetSize, GetStyle,
GetLVis

**Maths, strings, geometry** (32)
Trunc, Round, Abs, Sqr, Sin, Cos, Exp, Ln, Sqrt, ArcTan, ArcSin, ArcCos, Rad2Deg, Deg2Rad, Ord, Chr, Len, Pos,
Concat, Copy, Delete, Insert, Str2Num, Num2Str, Num2StrF, UprString, PtInPoly, Distance, PtInRect, UnionRect,
EqualRect, EqualPt

**Finding objects (handles)** (21)
FObject, LObject, FActLayer, FSActLayer, LSActLayer, ActSSheet, GetObject, FLayer, LLayer, ActLayer, FSObject,
GetLayer, FSymDef, FInGroup, FIn3D, FInSymDef, FInLayer, FInFolder, PickObject, LNewObj, ActSymDef

**Reading object properties** (34)
GetType, GetName, GetClass, GetBBox, GetFillFore, GetFillBack, GetFPat, GetLW, GetLS, GetPenFore, GetPenBack,
GetTextJust, Selected, GetText, GetSegPt1, GetSegPt2, HasDim, GetDimText, GetSymName, GetSymRot, GetLocPt,
GetRRDiam, GetArc, GetVertNum, GetPolyPt, Get3DCntr, Get3DInfo, SprdSize, CellHasNum, CellHasStr, GetCellStr,
GetCellNum, GetCWidth, GetCAlign

**Layers, document, defaults** (34)
HArea, HPerim, HLength, HWidth, HHeight, HAngle, HCenter, WallWidth, WallHeight, GetLName, NumObj, NumSObjs,
GetLScale, GetSDName, GetFName, NumLayers, SymDefNum, NameNum, NameList, ActiveClass, ClassNum, ClassList, GetCVis,
GetOrigin, FMarker, FFillPat, FPenSize, FPenPat, FPenFore, FPenBack, FFillFore, FFillBack, GetWallWidth, GetPref

**Changing objects** (34)
SetName, SetClass, SetFPat, SetLW, SetLS, SetBBox, SetPenFore, SetPenBack, SetFillFore, SetFillBack, SetSegPt1,
SetSegPt2, SetPolyPt, SetArc, Set3DRot, Set3DInfo, Move3DObj, SelectSS, CloseSS, SetText, SetTextFont,
SetTextStyle, SetTextSize, SetTextJust, HMove, HRotate, HWallWidth, HWallHeight, AddSymToWall, AddWallPeak,
DeleteWallSym, DelObject, SetView, SetCursor

**Walking lists, vectors** (21)
NextLayer, PrevLayer, NextObj, PrevObj, NextSObj, PrevSObj, NextDObj, PrevDObj, NextSymDef, PrevSymDef, Norm, Perp,
Vec2Ang, Ang2Vec, UnitVec, Comp, AngBVec, GetRect, GetLine, GetPt, GetPtL

**Keyboard, mouse, records** (18)
GetKeyDown, MouseDown, KeyDown, AutoKey, GetMouse, Option, CapsLock, Shift, Command, NewField, SetRecord,
SetRField, Eval, EvalStr, NumRecords, NumFields, GetRecord, GetFldName

397 names. The groups are ours, following the order of the reference. Signatures and one-line descriptions are
Pascal strings in `MINICAD.RSR` between offsets 787010 and 833884 (a copy as text: `pascal_ref.txt` in the work
folder). Seen there but not tried: `SetView(h, x, y, z angles, xCenter, yCenter, zCenter)`, `AddWallPeak`,
`HWallHeight`, `Move3D`, `Rotate3D`, `Set3DInfo`; no routine for rendering or lights was found by name.

## Second round (3D, 29 December 2026, second and last)


### 3D Tools palette, drawing tools (Right Isometric view)
- [x] Flyouts: **Extruded Rectangle, 3D Polygon, Extruded Polygon** share one button, **3D Symbol Insertion, 3D Locus**
  the next. The tool last used moves to the front of its flyout.
- [x] **3D Polygon**: clicked three corners and the first again (also a double-click on the first): a triangle, Obj Info
  type **3D**: Class, Layer, Edit: (Vertex...), Vertex arrows, X, Y, Z, more... While drawing, the data bar shows
  ±I, ±J, ±K, L, A.
- [~] **Extruded Rectangle**: mode bar "Extruded Rectangle Tool". Two clicks, two clicks plus a third higher up, a drag,
  and click + double-click, on a layer with ±Z 0 and on one with ±Z 1": **no object and no dialog**. Help [313]: a
  "Height (Z)" box should appear at the first click. Cause unknown (possibly our scripted clicks).
- [~] **Extruded Polygon**: mode bar "Extruded Polygon Tool". After three corners and a click on the first, the outline
  showed short upright edges and the chain went on; never finished into an object; no height box. Help [315]:
  height box after the first click, double-click to end.
- [ ] 3D Locus (only seen in the flyout), 3D Symbol Insertion, 3D Mirror, 3D Rotate, Align Plane, 3D Reshape, Set
  Working Plane.
- Keys: typing `1` with no dialog open switched to the Text Insertion tool (number keys are tool shortcuts).

### Converting (Model menu)
- [x] A 2" square extruded 1", selected: **Convert to Mesh** turned Obj Info from Extrude into **Mesh**: Class,
  Layer, Edit: (Vertex...), Vertex arrows, X, Y, Z, more... No dialog.
- [x] The same extrude: **Convert to 3D Polys** gave a **Group** (±X 2", ±Y 2", X -1"); no dialog
  (`3d2-convert-3dpolys.png`). The faces inside the group were not looked at.

### Layers, walls
- [x] **Layers Setup** (`3d2-layers-dialog.png`): Name, Layer list, Top / Up / Down / Bottom, Active Layer, Normal /
  Grayed / Invisible, Z, ±Z, Transfer Mode, OK, New, Remove, Colors..., Scale... With ±Z 1 on Layer-1, **New** made
  Layer-2 with Z 1", ±Z 1", active, listed above Layer-1. (Layer link and the stacked 3D view not tried.)
- [x] MiniPascal walls in real sizes: `SetScale(48); SetZVals(0,96); SetWallWidth(6);` then four `Wall(...)` of
  192 x 144 and a `BeginFloor(6)`: a 16' x 12' room (Obj Info ±X 16'0", rulers in feet). Separate `Wall` calls are not
  joined at the corners at 1:1; at 1:48 a 6" wall looks like a thin line in plan. In Right Isometric with a shaded
  rendering: walls with grey inner and outer faces (`3d2-walls48-shaded-light.png`).
- [~] **Light** object: that picture has a light selected (round marker at one corner). Obj Info **Light**: On / Off,
  Brightness slider (%), Color, more... How it got there is not known; its effect on shading was not compared.

### Resources palette and symbols (Window > Resources, Ctrl+R)
- [x] It is a file browser: double-click a folder to go in; the box at the top lists the path, drives (C:, Z:) and the
  open drawing. Buttons change with what is listed: Run / Enter / Open / Import, Find..., New..., Rename..., Delete,
  Move..., Attach... The row of five small buttons switches kinds of resource on and off (the first, a cross-hair =
  symbols: clicking it emptied the list and showed a red X). A `<<` and two preview boxes show the symbol.
- [x] Path to the doors: MC7Demo > ToolKit > 5_AEC > 08_DR&WN > `COMDOR2D`, `COMDOR3D`, `RESDOR2D`, `RESDOR3D`,
  `RESWIN2D`, `RESWIN3D`. In `RESDOR3D`: folders 2Panel, 4Panel, 6Panel, Entrance; 2Panel holds 2P1668H, 2P1868H,
  2P2068H, 2P2468H, ...
- [x] **Import** of 2P1668H: refused at 1:1 (message above, `3d2-symbol-too-large.png`); at 1:48 no message.
- [~] 2D Tools, the Locus button's flyout: Locus, **Symbol Paint**, and a third icon "x" (by its look the 2D Symbol
  insertion tool; not tried). Symbol Paint: mode bar "Symbol Paint Tool.  No replace.", two mode buttons; with no
  symbol chosen: "No symbol is currently selected.  Select the symbol you wish to insert before using this tool."
  Import alone does not choose it; help [411-412]: choose it in the Resources list of your own drawing first. **No
  door or window was placed.**

### For another agent
Work folder `~/work/minicad-3d/r2/`: `start.sh` (restart and lay out, about 60 s), `res.sh` (walks
Resources to the door folder), `../lib.sh` now has `P X Y` (screen point for X,Y inches on the ground in Right
Isometric at 100 %: 510+49.6(X+Y), 401+28.6(X-Y)). Test scripts `prefix/drive_c/imp/w48.txt`, `walls.txt`.
