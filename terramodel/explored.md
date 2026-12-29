# Terramodel 10.60: what is explored

## For the writer
**Finishing session (29 Dec); guide.md is written, see notes/review.md.** Run to the end: Object On (Objs: Layer, Space, pick layer, OK, OK); closed set (Draw > Set > Set, type in Loc, OK the "Creating a point" box, Close set: "Added pn 5 to set."); Offset distance ("Hal" click, Dist, Offset); MultiCopy (each To copies at once); Break ("Pline broken at element 1."); Connect; Extend; Delete line segment (box "3:3"); Spline ("1 plines splined."); Set smooth, Convert set to pline (nothing visible); Renumber all (WARNING box, Yes); Edit object on a pline (bar: Move, Cp, Loc, OK, Undo, CAD, Close); layer Visible off; List > Layers; P3Pad Alt+F, A saves RTF (select the default name first); `earthwork` opens the volume bar, Surface to datum fails with "Unable to compute volume isopach." / "Layer (isopach) has less than three 3d points."; Quick profile window black; Elevation on points changed nothing (twice); Explode circle "Unable to explode objects.". Point Loc accepts N,E,Z. Screenshots W/shots/f and W/shots/g.

**Done (29 Dec 2026, three agents):** install, export fix; new/open/save/save as; points, polyline, circle, arc; new layers; DXF/DWG export and import; ESRI shape and **ASCII points export**; ASCII import; **selecting (click, Window, Layer, point numbers); Delete, Copy, Move, Rotate, Scale, Join, Trim, ReLayer, Color, Name, Object Off; Identify, Area, Inverse, List (Layers, Objs, Points)**, checked by hand where numbers come out; Raw Data Editor (opens after Continue); Project information, Measurement units, Layer settings, View/Window/Help menus (contents read).

**The main finding for the guide:** the Field Data module has most of the drawing editor, but **no text, plotting, contours, surfaces (spot, grid, profile, design), pads, hatch, or typed Cogo (bbear, bdist, twopl, threepc, traverse)**. Table below ("What the module allows").

**Open:** Object On to completion; Modify > Elevation, Spline, Set smooth; a closed set; Edit > Extend, Break, Delete line segment, Clip, Connect, Convert, MultiCopy, Explode, Renumber, Offset, Station; changing anything in Layer settings; Linetype loading; the other Settings dialogs beyond opening them (pictures of the earlier agent: `W/shots/sw_*.png`); snap modes BrgDist, BrgBrg, Intersect etc. (menu seen, none run); reports to do with alignments, stakeout, user defined; System Configuration items; Help > Contents/About.

**Traps**
- Program folder must be `Terramodel` beside `Shared`, or DWG/DXF export says "Load of 'custom control' fails."
- AutoCAD export: nothing is written unless you press "Pick objects" (c c = Crossing, two corners, OK), yet it still says "Export operation successful".
- **Edit > Raw Data Editor** gives an "SPAssert" box, "had request for 1000 bytes!", "Assertion 'cb <= 0xFFE' failed At line #386 in 'RDEmisc'" (Continue / Disable / Debug / Abort). Escape there ended the whole program (seen once, under Wine) and the unsaved project was lost. **Press Continue**: the editor then opens normally (seen once).
- Open with a project loaded writes the old one without asking ("(writing project)"); New asks "Save changes in ...?" after changes. Keep a copy before experimenting. NAME.~pr is the previous save.
- Point objects are drawn as single pixels: a drawing of points looks empty.
- Cancel on any page of an import wizard cancels the whole import.
- Selecting by clicking adds in "Record" mode; typing record numbers gave "No records found.".
- A leftover "This command is not available!" box (OK / Help) takes the command line's place; press OK.

## Command line
Type a command in the box at the bottom. Coordinates are `N,E,Z` (north first); `@N,@E` is relative (from the help). Commands seen to work: po, pl, ci, arc, a (zoom all), contour (module), st (module), text (module).
Aliases from `alias.ini` (from the file, untried): 2p=twopl 3p=threepc a=all bb=bbear bd=bdist br=break co=copy con=contour cu=curve d=distance dd=ddist div=divide dp=dtmpts dy=dynaview e=elevation ed=edit er=delete ex=extend exp=explode f=fillet hat=hatch hi=hide in=GeomInq jo=join l=linetype la=label li=list ls=layerset m=move mc=mcopy mi=mirror mt=mtext n=name no=node od=offsetdist of=off p=previous pa=pan pi=pipe pl=pline po=point q=qprofile r=redraw rec=recenter rel=relayer ro=rotate s=set sa=save sc=scale st=stext sta=station sv=vsave t=text tr=trim vol=volume w="zoom window" xl=xlines xx=explode z=zoom zi/zo=magnify 1.5/0.5

## AutoCAD export wizard (tried)
1. "AutoCAD target file": Dwg/Dxf file; Conversion mapping file (`Shared\Locale\English (US)\default.acf`, Browse, Edit); "Create binary DXF"; "Save as version": 10, 11 (default), 13, 14, 2000.
2. "DTM surface options": "Export DTM surface as 3D faces", DTM layer, "Show surface triangle edges", "Vertical exaggeration" 1.000000.
3. "Point options": "Export points as blocks with attributes", "Center elevation around point marker", text height 5.000000, spacing 5.000000.
4. "Select objects": "Explode custom linetypes", "Make file 3D", "Export from view" (Plan), "Sheet view objects will be placed in Paper space.", Pick objects.
5. "Export summary": Export >, then "Export operation successful", Finish. Version 11 writes $ACADVER AC1009, 2000 writes AC1015. Lines and circles come out as POLYLINE, points as POINT.

## ESRI Shape export wizard (tried, points only)
"Export ESRI Shape files": Shape file; Export objects Points / Sets / Plines; 2D / 3D; Common attributes Name, Color, Layer, Attributes. Then "Export point properties": Pick points, Point number, Elevation. Then summary, "ESRI Shape file export was successful." Writes .shp .shx .dbf.

## Export/Upload menu (entries seen; only AutoCAD and ESRI tried)
Export script manager...; 3300; 3600 Elta, GDM, TDS; 5600 Elta, GDM, TDS; ASCII points; AutoCAD (dwg or dxf); Constructor 100, 55; DiNi Digital Level; ESRI (shp); MicroStation (dgn); Nikon; SCS900; SiteVision Office (dxf); Survey Controller; Survey Data Card; TDS (dtm); TDS Roads layout files; TDS Survey Pro CE; Terramodel (pro); Trimble DTM (ttm); Trimble Roading 3D (dc); TS315

## AutoCAD import (tried, DWG 2000 and DXF R11)
File > Download/Import > AutoCAD (dxf or dwg). One page "AutoCAD source file": "Import to view:" Plan; "Paper space objects will be inserted on the sheet view."; "Dwg/Dxf file(s):" (Browse); "Conversion mapping file:" ...\Shared\Locale\English (US)\default.acf (Browse, Edit...); "Import >". Message pane: "Reading AutoCAD file. / Converting AutoCAD entities to Terramodel. / Cleaning resources used by AutoCAD transfer.", then "Import of file shapes.dwg successful." Then press `a` to see it (shots ok_impdxf.png, impdwg.pro reopened).

## ASCII point import (tried)
File > Download/Import > ASCII points. File used: `testdata/points4-pnezd.txt` (`1,2000.00,3000.00,25.00,STN`).
1. "Points source file": "File(s):", "Template:" C:\tm2\Shared\Formats\Generic Points.lgr. Next.
2. "View file contents": "Data order: P N E Z D" (editable), "P-PointID N-North E-East Z-Elevation D-Desc". Next.
3. "Point settings": "Point layer:" POINTS; "Starting point ID:" 1; "Undefined Z:" -99999; "Point ID shift:" 0; "Use last description if none present"; "Clip to boundary:" 0 / Pick boundary; "Duplicate point ID's": Renumber (default), Make unique, Overwrite, Discard. Next.
4. "Point descriptor expansion": "Expand point descriptors" (off). Next.
5. "Import summary", "Import >": "Total 4 points imported. 4 points imported normally." (Detailed report..., Finish).

## Import menu (entries seen)
Import script manager...; 3300; 3600 Elta, GDM, TDS; 5600 Elta, GDM, TDS; ASCII points; AutoCAD (dxf or dwg); AutoCAD Import for SCS900; Callidus ASCII; Constructor 100, 55; DiNi Digital Level; Elta GPS; ESRI (shp); LandScape; LandXML (xml); MicroStation (dgn); Nikon; SCS900 (dxf); Survey Controller; Survey Data Card; TDS Roads Layout files; TDS Survey Pro CE; Terramodel (pro); Trimble DTM (ttm); Trimble raw survey data (dc); Trimble Roading 3D (dc); TS315; USGS (dem)

## What the module allows (for the guide's table)
Menus shown in Field Data: File, Edit, View, Draw, Draft, DTM, Reports, Modify, Settings, Cogo, Roads, Window, Help. No Hydro, Pipe or Tunnels.

**Menu items: "This command requires another module!"** (buttons OK, Products): only **Cogo > Streets > VAL editor (design criteria based)** and the same under **Roads > Alignments**. Every other item tried opened its prompt.

**Typed commands (not on the Field Data menus)**

| answers "requires another module!" | runs |
|---|---|
| plot, plotset, plotterset, carousel (all plotting) | matrix (Objs, Rows, Cols, Horz, Vert) |
| stext, text, textalong, textscale, styleset (all text) | closefig (close lines: Lines, "Use name mask") |
| contour, contouratelev, labelcontours | varioff (HAL, Variable offset line, Interval) |
| spot, dtmgrid, dtmarea, dtmshot, profile, design, merge | drape (Plines, DTM layer) |
| pad, autoset, gridmake, filter, stream, hatch, dynaview, mirror | avgend (Align, Outside, Inside, Calc) |
| labelsets, labelgrid, labelseg, labelhal, draftset, ddist | match (Objs, Ref obj), active (Set, Clear), gridset (dialog) |

`planset` shows a box and "This TML required an additional module" in the message pane. `macro`, `projcopy`, `hideseg`, `ctext` answer "This command is not available!" (probably not the real command names: untested).
Prompts that opened were not run, so a module check could still come at OK (not seen).

## Exact steps (all run in this session)
Positions are screen pixels in the maximized 1280x960 window with a project open. Menus, y=37: File 31, Edit 62, View 96, Draw 134, Draft 172, DTM 208, Reports 251, Modify 300, Settings 349, Cogo 397, Roads 437, Window 486, Help 530. The command bar (fields of the running command) is at y=923 and **replaces the command line**: press Escape before typing a command, or the text goes into a field.

### The test drawing `testdata/base.pro`
New project (File > New, File name `C:\d\base`, Enter). `po`: click Loc, type `1000,1000`; click Z, `10`; click Name, `P1`; Enter. Same for 1000,1100/12/P2, 1100,1100/14/P3, 1100,1000/11/P4. Escape. Layer box on the toolbar (200,62) > "Layer selection" > New > "New layer" (Name, Color, Pt color, Line type, Visible, Snap, Lock) > name `LINES`, OK, OK. `pl`: `1200,1000` Enter, `1200,1400`, `1500,1000`, `1200,1000` (closes a 300 x 400 x 500 triangle). Same way layer `CIRC`, then `ci`, `1050,1300`, Tab, `50`, Enter. `a` = zoom all. `sa` = save ("(writing project)").
In the view after `a`: triangle bottom edge at (640,538), circle's left edge (715,761), points around the rectangle (320,848)-(520,660).

### Selecting (every command with an "Objs" box)
- Status bar: command name at left, what was picked in the middle ("RefFile: , Type:Pline, Layer:LINES"), "Select" at right.
- The box says **Record**. Click an object: "+Record", "1 item was selected.", object drawn grey. Click more to add. Click the object's line, not inside it ("Nothing was selected.").
- **Right-click in the drawing** for the modes: Color, Crossing, Elev, Group, Inside, Layer, Linetype, Name, NearLine, OfLine, Points, Record, Reference, Type, View, Window, Expression, Previous, EQUALS (=), OR (+), AND NOT (-), XOR (^), AND (*), NOT (!). Down arrow also steps the mode (Record > Reference).
- **Window**: choose it, click two corners (a box follows the mouse): "4 items were selected.".
- **Layer**: choose it and click one object of the layer; or press Space for "Select by layer(s)" (list, OK).
- **Points**: choose it, Space, "Select by point number", "Points:" ("Example: 1,3,6-34,35..39"), `1-2`, Enter: "2 items were selected.".
- Then OK (194,922). Escape closes the menu or box first; a second Escape drops the command. The sets mode is OfLine (help), not tried.

### Edit and Modify
- **Delete** (Edit > Delete, `er`): select, OK. Command ends. Edit > Undo: "Undo 4 object(s)." brings them back.
- **Copy** (Edit > Copy, `co`): fields 3d, Lay, Objs, From, To, OK. Select; click From, type `1200,1000`; click To, `1200,1500`; OK: "Copied 1 object(s).".
- **Move** (Modify > Move, `m`): 3D, Objs, From, To. Circle, `1050,1300` to `1050,1500`: "Moved 1 object(s).". If From is not filled: "No location specified." and the command stays.
- **Rotate** (`ro`): Objs, Around, Angle. Triangle around `1200,1000`, `90`: "Rotate 1 object(s).". **Positive angles turn clockwise** (the north leg ends up pointing east).
- **Scale** (`sc`): Objs, Loc, X, Y. `1200,1000`, 2, 2: "Scaled 1 object(s).", twice the size.
- **ReLayer** (Modify > ReLayer 300,142; `rel`): select, the button beside "New layer" > "Layer selection" (OK, Cancel, New) > LINES > OK, OK.
- **Color** (Modify > Color 300,57): select, the "New color" button > "Color selection" (0-63, "Range 0..63") > click 1 > OK, OK. The line turns dark red.
- **Linetype** (300,91): "New linetype" list holds only SOLID in a new project.
- **Name** (300,125): select, type in "New name" (`BOUNDARY`), OK.
- **Object Off** (300,253): select, OK: the object vanishes. **Undo does not bring it back** (the next Undo took back the colour change made before it; seen once). **Object On** (300,236): an off object cannot be clicked; choose Layer in the Objs box (dialog seen; not run to the end).
- **Join** (Edit > Join, `jo`): "First object" (click a line; it shows "r=3"), "Select lines:" click the other, OK. They become one line.
- **Trim** (Edit > Trim, `tr`): To bdy (ticked), Boundaries, Line, Add pt / Move pt (on), Trim. Click the boundary line; click in the Line box; click the line **on the part to cut off**: it is cut at once. Pressing the Trim button afterwards only says "No object found.".

### Reports and calculations (answers in the message pane, feet)
- **Identify** (^I): click object: "PLINE 4  North 1050.00  East 1250.00 / Layer LINES, Color 15, Obj 6, Ref Obj 0,Group 0, Linetype SOLID" (circle, after ReLayer); named line: "PLINE 1*2  BOUNDARY  North 1200.00  East 1199.67". Buttons Edit, Delete, Id, Close.
- **Area/Perimeter** (Reports 251,83): Mode Line, click: "Pline: r=5  Area: 60000.00 SQ FT (1.38 ACRES)  Perimeter: 1200.00 ft" (by hand 300x400/2 = 60000, 300+400+500 = 1200); circle: "Area: 7853.98 SQ FT (0.18 ACRES)  Perimeter: 314.16 ft" (pi 50^2, 2 pi 50).
- **Inverse**: Reports > Geometry inquiry (251,177): Mode Points, From `1200,1000`, To `1500,1400`, Inverse: `0°0 N53 07'48"E  500.00ft` (atan 400/300 = 53.1301 deg). From then holds the old To, so legs chain.
- **Distance** (earlier agent): see Checklist.
- **Bearing and distance, intersections**: the typed commands need another module. With a location box active, right-click gives snap modes including BrgBrg, BrgDist, Intersect, Center, DxDy, End, Mid, Perp, PI, Point, Quadrant, Tangent, XY, StaElev, Offset beg/end, OffHal, OffInt, OffIntHal, PerpHal, IntHal, Mid2Pt, Fact2Pt, Factor, FactHal, Free, Gravity, Ins, Name, Nearest (menu read, none run).
- **List** (Reports 251,117): buttons Layers, Objs, Points, Upts, Sets, Plines, Lots, Close. The report opens in an editor window "Document - P3Pad" (File: New, Open, Save, Save As, Print, Print Preview, Page Setup, Close). **Under Wine, Ctrl+S and Save As opened nothing**, so the output in `notes/reports.txt` is copied from the screen. Layers runs at once; Objs wants a selection and OK; Points wants "Select points", has Options ("Point listing options": Point number, Record Number, Northing, Easting, Elevation, General Information, Name, Layer, Color, View, Symbol number) and List. With nothing selected: "No points selected!".

### Files, settings, menus
- **Save project as**: type the name; an existing one asks "File already exists. Do you want to replace it?". **Open** writes the current project first without asking; **New** asked "Save changes in C:\d\colour.pro?" (Yes, No, Cancel).
- **ASCII points export** (File > Export/Upload 86,228 > ASCII points 318,372): "Points target file": Export to file (type `C:\d\base-points.txt`), Output format `P,N,E,Z,D` (codes P PointID, N North, E East, Z Elevation, D Desc, X Station, O Offset, S space, "string" literal; each may carry width.precision), Pick points; Next: "Point settings" (Point ID shift 0, East shift, North shift, Default units "-- As per project --", Undefined Z -99999); Next: "Export summary", Export >, Finish. Enter walks through. D writes the point name. Result: `testdata/base-points-export.txt`.
- **File > Project information**: Description, Draftsperson, Revision, Drawing no; Created, Last modified, "Last plotted: Never plotted."; OK.
- **File > Measurement units**: "Measurement unit selection": Feet (default), Meters, User defined units; Convert units (grey); International foot 0.3048 (default) or U.S. Survey foot; Sheet units inch; Scaling: Project to project / Project to sheet. Not changed.
- **File > System Configuration** submenu: Autosave, Change menus, Command alias, Favorites, Palette+Colormap, System (not opened).
- **Settings > Layer settings** (`ls`): list (name, "VS", colour/point colour, linetype); Name, Color, Pt color, Line type; Status: Visible, Snap, Lock, Isolate, Delete; Select all, Select by Llist..., Info..., Offsets..., New...; Mask setup: Use mask, Include: Off, Locked layers, Mask; OK, Cancel. Only opened.
- **View**: New view, Close view ^F4, Restore view, Maximize view, Minimize view; All ^A, Redraw ^R, Magnify ^M, Pan ^P, Zoom ^Z, Recenter, Rotate view, Previous view; Recall view, Save view.
- **Window**: Coordinate scroll..., Toolbar >, Message scroll, Command line, Status bar (ticked); Tile horizontal, Tile vertical Shift+F4, Cascade Shift+F5, Arrange icons; Clear message scroll; the list of views.
- **Help**: Contents, About.
- **Set** (`set`): first typed point "Defined first point in set as 5."; entering the next ones brought up a box "Creating a point" (Loc, Elev, Layer, View, Name, Pn, OK, Cancel) and the typed text went into its Name. A set was not closed: open.
- **Edit > Raw Data Editor**: save first (`sa`). The "SPAssert" box has Continue (default), Disable, Debug, Abort. **Enter/Continue opens the editor**: "Raw Data Editor (RDE)", menus File, Edit, Settings, Report, Help; "Survey job: <Hand entry> created at ..."; line "LEVEL Primary"; tabs Summary, Reductions, Warnings, Tolerance failures, Assumptions, Results, O-C's, Corrections. Nothing was entered. Escape on the box ended the program (first agent, once).

## Checklist by menu
The "Exact steps" section above overrides the [p] marks below for: Delete, Copy, Join, Trim, Identify, Area, Inverse, List (Layers, Objs, Points), Move, Rotate, Scale, ReLayer, Color, Name, Object Off, Layer settings (opened).
Screenshots: `W/shots/it/NAME.png`, sheets `W/shots/sw_*.png` (work folder, not kept in git). Fields are as shown in the command bar; "quoted" text is the status bar's description.

### File
- [x] New, Open, Save project (writes NAME.pro, previous as NAME.~pr), Save project as (typed a name; saved at once).
- [x] Download/Import > AutoCAD, ASCII points (above). [x] Export/Upload > AutoCAD, ESRI.
- [x] Project information, Measurement units (read, not changed). [x] Export ASCII points. [ ] Close project; System Configuration > Autosave, Change menus, Command alias, Favorites, Palette+Colormap, System; Geodimeter File Editor; Geodimeter directory/delete files; Command line. Exit = Alt+X. No Plot entry.

### Edit
- [x] Undo ("Undo 4 object(s)."), Redo ("Redo 4 object(s)."). Menu shows Alt+Bs, Alt+Sh+Bs.
- [x] Raw Data Editor: assertion box, Continue, editor opens (nothing entered).
- [p] Edit object: Obj | Edit, Close. "Edits the properties of a selected object."
- [p] Break: Repeat, Set or pline, Break. "Breaks a polyline or set line into two parts."
- [p] Delete line segment: Segment to delete.
- [p] Clip: Mode (Inside), Bound, Objs. "Breaks lines to closed lines or text objects."
- [p] Connect: Repeat, 1st line, 2nd line.
- [p] Convert: Lines; To: Set / Pline; Del old; Dup pts ok; Lay. "Creates sets from polylines and vice-versa."
- [p] Copy, MultiCopy: 3d, Lay, Objs, From, To.
- [p] Explode: "Lines, text or blocks", Delete old.
- [p] Join: First object, Select lines.
- [p] Renumber points: Compress: All / Some / Shift; Start.
- [p] Offset distance: Hal, Dist, Side (Left). [p] Offset point: Hal, Loc.
- [p] Trim, Extend: To bdy, Boundaries, Line, Add pt / Move pt.
- [p] Station: Alignment, Beg. Station.
- [p] Delete: Objs | OK, Cancel.

### View
- [x] zoom all (command a). [ ] (menu read) New, Close, Restore, Maximize, Minimize view; All ^A; Redraw ^R; Magnify ^M; Pan ^P; Zoom ^Z; Recenter; Rotate view; Previous view; Recall view; Save view.

### Draw
- [x] Point (po): Loc, Z, Pn, Name. Echo "Created Point at 1050.00,1050.00,18.00, Name: TOP   Pn: 5  View: Plan". Clear Name by hand or names pile up.
- [p] Point > Divide line: Line, Num segs (2), Entire line, Even sta, Insert pts.
- [x] Set (command set): Loc | Close set, Undo, Settings, New, Pn, Add. Typing N,E + Enter makes points: "Defined first point in set as 1." "Created new set with point 2." (Close set not pressed; the set was undone.)
- [p] Breakline: Pn, Settings, Bl. [p] Trace enclosing boundary: Boundaries, Loc inside set. [p] Interpolated 3D set: Elevation, Loc, Settings, New, Add. [p] Update interp. 3D set: Sets, Modify.
- [p] Arc > Fillet: Seg1, Seg2, Radius, Trim. [p] Set curve: Set pt, Radius. [x] Curve (arc): Start, End, Radius, Type.
- [x] Pline > Line (pl): Loc | Create, Curve, Undo, Close pline, New. "Created new pline." / "Added control point 3 to pline." Retyping the first coordinate closes the square (5 control points).
- [x] Pline > Box by two clicks. [x] Circle (ci): Center loc, Radius. "New circle - Center: 1060.00,1030.00 with Radius: 20.00".
- [p] Building: Origin, Brg, Dist. [p] Pline > Arc: Start, End, Radius, Type. [p] Splined leader line: Beg cp, Next cp, Add Cp, Settings. [p] Plot box: Loc, Brg, Ht, Wid. [p] Parabola: Origin, A, B, Exp ("y = A - x ^ EXP / B"). [p] Polygon: No. Sides, Distance, Center. [p] Xlines: Horizontal alignment. [p] VAL from 3D set: Set, Pline, Curr Lay.
- [p] Block: Create list, Select, Origin, Name. [p] Insert unit block: dialog (1, 2 or 3 point, rotate, scale). [p] Hatch enclosed area: pattern list ([None]), Scale 50.00, Obj, Loc. [p] Mark vertices: Line.

### Draft
- [p] Automated drafting from points: Points, Config file, Browse, Edit. [p] Linework from points: Points, Map file, Properties, Create. [p] Blocks/symbols on points: Points, Alignment, Settings. [p] Points on 3D blocks: Blocks.
- [p] Label points with blocks: Freeze, Settings, Pts, On, Off, Explode, Move, Label. [p] Label points with text...: Pts, Settings, Label. "Quick point labels."
- [p] Label coord. tables: Points, Origin, Settings. [p] Label profiles: Select Profiles, Settings. [p] Dimensioning: Segment, Seg, Loc, Props, Dim. [p] Label angle-right: Set. [p] Label PI's: Hal, Offset. [p] Label station values: Hal, Offset, Station. [p] Crowfoot toggle: Seg. label.

### DTM (6 items only)
- [p] Define multilayer DTM: dialog, Layer, Normal layer / Multi-layer DTM base layer. [p] DTM edge: DTM Layer. [p] Quick profile: From, To. [p] Earthwork reports: Surface to surface, Settings, First, Second, Boundary. [p] Remove links: "Remove dtm links" OK. [p] 3D Visualizer: Dtm Layer, Point objects.

### Reports
- [p] Identify object ^I: Obj | Edit, Delete, Id. [p] Area/Perimeter: Mode (Line), Line (a pick gave "Unable to get record's area.", nothing closed under it).
- [x] Distance: From, To, Accumulate. 2000,3000 to 2040,3050 answered "64.03 ft (1.28 in @ 1 : 600)".
- [p] List: Layers, Objs, Points, Upts, Sets, Plines, Lots ("to the screen, printer, or file"); Points then shows "Select points", Options, List.
- [p] Identify station: Alignment, Point. [p] Identify angle: 2 Line / 3 Pt, Pvt, Ahd, Defl. [p] Geometry inquiry: Mode (Points), From, To, Inverse. [p] Geometry/Stakeout: Settings, Points, Sets, Plines, Radial, Lot summary, HAL. [p] Staked/Monitoring. [p] User defined: Report (Alignment), Objs, Setup, User.

### Modify
- [p] Color (New color), Linetype (New linetype), Move (3D, From, To), Name (New name), ReLayer (New layer), Rotate (Around, Angle), Scale (Loc, X, Y), Spline/Despline (None, B Spline, Overhauser), Set smooth (Soft, Hard, Sharp, Dead), Object On, Object Off. All take "Objs".
- [p] Elevation > Elevation (Objs, Elevation, Absolute or not). [p] Scale point elevations: factor 0.305 offered.

### Settings (all open)
- [p] Contour settings (dialog), Convention settings (slope ratio run:rise 4:1 or rise:run 1:4), Layer settings (name, colour, linetype, visible, lock, masks), Quick layer settings (Layer, Auto All, Visible, isolate, Info), Linetype settings (Load, Purge, Done), Link settings, Layer list settings, Search settings, Running snaps, Snap to grid (100.000 x 100.000), Point settings (Automatic / Prompt numbering, Start pn 1, Max integer pn 33554432), Units settings, GPS geodetic system, Display settings, View settings, Cursor settings (None, Ortho, Perpendicular, Snap settings).

### Cogo (only Streets)
- [p] HAL data entry, VAL data entry (HAL/VAL, New). [p] HAL editor (command SegEdit; Obj, New). [M] VAL editor (design criteria based).

### Roads
- [p] Road job workflow guide, Materials, Shape class manager, Shape manager (dialogs). Shape editor: box "Insufficient data", no shape classes defined.
- [p] HAL data entry, VAL data entry, HAL manager, VAL manager, Slope manager, HAL editor. [M] VAL editor (design criteria based).
- [p] Settings > Design, Editor grid. [p] Road job manager, Road xlines (Horizontal alignment), Generate DTM (Road, Layer, Settings, Create).
- Road job surfaces: box saying there is no road job. Template manager, Template editor: "Templates require a roadjob with a roadway." XSection manager, XSection editor: "Cross-Sections require a defined Road Job".

### Window, Help
- [x] menus read (see Exact steps); items not run.

Added at the end: Object Off survives save and reopen (`testdata/base-relayered-circle-off.pro`); the colour change does too. The "Elements" column of List > Objs is the number of polyline vertices (a circle has 6).
