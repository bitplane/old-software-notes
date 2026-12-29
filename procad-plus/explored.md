# ProCAD+ 1.08 evaluation: what has been explored

## For the writer (finish stage, 29 Dec; replaces older notes below where they differ)
- **Tried and worked:** typed coordinates (click the box at the right of the Snap bar, type `20,20`, Return; used for rectangle, circle, line). Line by click + double-click. Maker's samples BandStand, Chainset, Kingpin, SmallBlock, KeyStrip open by double-click (each CADfile says "Your drawing file has just been upgraded. Please save the new version." [Continue]) (`samples-*.png`). Ctrl+Q zooms out. Ctrl+F8 closes, changed or not, no question.
- **Editing tried:** Ctrl+Shift+F9 Reflect (two typed points; original kept, Item info called the copy GROUP); Ctrl+P Pivot (click direction, click new direction: 90 deg turn); F8 undo; F7 copy (one click for one item); Shift+F7 move; Shift+F8 delete; Ctrl+F7 break (one click, two halves); F4 group (then click the reference point); F5 select all; Ctrl+I item info; Ctrl+Z clear; Adjust click adds to selection; Parallel tool (click line, click side: new line at the click); Area fill: select the closed shape, Ctrl+Shift+F6 = hatch at 45 deg.
- **Ctrl+C and Ctrl+V did nothing** in RPCEmu here (tried with a typed point and a clicked point); F7 and Shift+F7 did.
- **Failed once, not chased:** Fillet tool on two sides of one rectangle gave nothing. Dawlish did not open by double-click (2 tries). After closing KeyStrip and clicking the icon bar icon: "ProCAD+ may have gone wrong. Click Continue to try to resume or Quit to stop ProCAD+." (Describe: "Illegal window handle"); Continue recovered (once).
- **Refusals, exact words:** CAD file (F3), Draw file (^F3), PDF file, DXF file all: "This function is not available from an evaluation copy." [Buy full copy on-line] [Continue]. Misc > Print: "No current printer driver selected" [Continue] (we have no printer driver, so what the demo says with one is unknown).
- **Menus seen:** Style (Pen, Style type, From selection, To selection, Reset style, Save style); Misc; Save > File; Layers dialogue; icon bar menu (Info, Help, Remove drawing, Preferences..., Desktop, Quit).
- **Only from the manual** (`../../` how-to: html2txt): everything else, incl. snaps by mouse, layers beyond seeing the box, style changes, text styles, dimension kinds, symbols, preferences, views other than zoom, extend, trim/cut out, scale.
- **Not opened:** Drg1, Drg2 (FCA), Spiral (CSV), Plural.
- **Write stage:** Quit on the icon bar menu also drops a changed drawing with no warning. Line by click + double-click, linear dimension by typed points and hatch all repeated from the guide. See `review.md`.

## Earlier notes from the first explore stage
- **Cannot save.** Exact refusal (F3): window "ProCAD+ Evaluation Copy", "This function is not available from an evaluation copy.", buttons "Buy full copy on-line" and "Continue". Tried once; no way round was looked for.
- **Closing a changed drawing (title with `*`) closes it at once, with no warning** (seen 3 times).
- **Opens/imports** (tried): DXF R12, a newer DXF (AC1015, partly), Draw files. See `../testdata/README.md`. From the manual only (ch. 10, app. J): own CADfile (type C33), binary DXF, DWG (type 0F9), IGES, Text, CSV, NTF, Gerber/drill, Vector VecFile (C56), Sprite, BMP, JPEG, GIF. The `Samples` folder has CADfiles that were **not opened** - do that first.
- Trap: DXF/DWG only into a blank drawing: "DXF and DWG files may only be loaded into a blank drawing, with no symbols, that has been set to the required paper size." [Continue]. Then a box "Input scale factor" (default 1) with OK.
- Trap: newer DXF: closed LWPOLYLINE comes in open, SPLINE is dropped silently. DXF layer names did not become layers (our file had no LAYER table; with one: open).
- The menus are complete below. The manual (see how-to) explains every item; most items were only seen in the menu, not run.
- Toolbox: Message bar (prompts, orange while drawing), Snap bar (X, Y, Off, grid, orthogonal, end, mid, bend, object, centre, quadrant, point, perpendicular, tangent, intercept, reference; Abs, Rel, Pol; coordinate box in mm), Tool bar down the left. Status bar per window: tool, snap, "Pen 1", line type or font, layer, text class.

## A. Drawing tools (order on the tool bar, top to bottom)
Click (Select button) picks a tool; Adjust on its icon opens its dialogue; Escape abandons. shows the dialogues (line and curve cut off at the top).
- [x] Line: click points, double-click ends (made 3 segments). Dialogue: angle, along, Two point, Free-hand, Closed.
- [x] Curve: 4 clicks and a double-click gave a smooth curve. Dialogue: Three point, Free-hand, Closed.
- [x] Rectangle: two corners. Modes: Two vertices, Cen. Vertex, Cen. Wd. Ht., L.L. Wd. Ht., Three points, Parallelogram; Wd 10mm, Ht 5mm, Rotate angle, Isometric.
- [x] Polygon: centre, vertex (hexagon by default). Modes: Cen Vertex, Cen Edge, Two Vertices, Cen Out Rad, Cen In Rad, Cen Side; sides 6.
- [x] Circle: centre, point. Modes: Centre Point, Three Point, Two Point, Cen. Radius, Radius 2Tan.
- [x] Circular arc: 3 clicks (St. Mid End). Also St. End Mid, Centre 2Pt, Cen Rad 2Pt, Cen Rad Ang, Radius 2Tan.
- [x] Ellipse: centre, axis end, point. Modes: Isom. Circle, Centre Ax Pt, Ax1 Ax2 Pt, Rad Cen Ax, Rad Cen.
- [ ] Elliptical arc (dialogue only). Cen Ax St En, Ax1 Ax2 Pt, Rad Cen St En, Rad Cen.
- [ ] Symbol (dialogue only): list (empty in a new drawing), Delete, X/Y scale, Angle, Scale lines, Ang/2pt/2pt*X/2pt*XY, Shape.
- [x] Text: the dialogue opened by itself on first choosing it: typed text, OK, clicked to place. Use "User text"; Left, Mid, Right, Centre, Offset; 2pt align, Symbol align, At Points; Width 3mm, Height 3mm, Angle 0; Line spacing 1; Italics angle 90; Enumerate from/step/qty; Font "Plain"; Kern.
- [ ] Point.
- [x] Dimension: two points, then a third for the position; box "Dimension text" with the measured "48", OK. Dialogue: Type, Direction, Angle, Decimal places 0, Units, Text dialogue, Use symbols/Pick, Fixed spacing, Horizontal text, Boxed text, Centre mark, Leader 1, Leader 2, Save.
- [ ] Area fill: dialogue seen (Hatch, Cross hatch, Solid fill, Dot fill, Brickwork, Tile or Mesh, Double Rule ...; Angle 45, Size 1 5mm, Size 2; Save, ?, OK, Fill). One try (OK, then a click inside a rectangle) filled nothing: see manual ch. 4.
- [ ] Multi-copy (dialogue only): Linear, Circular, Object centre, Follow item, Break text, Qty 6, Angle 30, Spacing 5mm, Tracking, Keep upright, Clockwise, In situ.
- [ ] Fillet (dialogue: Radius 5mm, Break points). [ ] Chamfer (Length 1 5mm, Length 2 5mm, Trim). [ ] Parallel (Fixed dist. 5mm).
- [ ] Geometric (dialogue: Extension, Normal, Perpendicular, Tangent, Co-tangent, Ang. bisector; Angle, Fixed length).
- [ ] Select tool: clicking/dragging items, moving, editing points (manual ch. 7). Select all was tried.
- [ ] Library button (green folder): "ProCAD+ File Manager" window opened, empty; Symbols switch, "Selected 0".

## B. Main menu (Menu button over a drawing) -
Misc., Save (F3), Style, Select (F6), Edit (^F6, grey), Layers... (^L), Text classes..., Zoom, Grid, Prompts, Tool, Snap, Find & replace (^F4), User menu (grey), Function box...
- [ ] Misc.: Info, File, Colours..., View colours, New view (^N), Paper size, Page position, Arrow head, Drawing scale, Length units, Angle units, Date format, Purge, Function, Print (Print key), Plot (^Print), Undo (F8), Redo (F9). Only Undo tried (F8 brought back a deleted selection).
- [x] Save: File, Selection, Symbols only, Colours, DXF O/P scale. File: CAD file (F3), Draw file (^F3), PDF file, DXF file, Binary DXF file, Symbol CSV (grey), Text file, Extd. Gerber, Drill only (1), Drill & rout (2). Only F3 tried: refused. **Draw, PDF, DXF and the rest, and Print/Plot, are not tried**: try one of each for the wording, and whether any of them writes.
- [ ] Style: Pen, Style type, From selection, To selection, Reset style, Save style.
- [ ] Select: Select all (F5, tried: every item boxed in red), Clear (^Z), Copy (^C), Move (^V), Delete (^X, tried), Break (^B), Cut out (^K), Area fill (^F), Transform, Extend, Justify, Join (^J), Text class, Level, Bounding box, Group (F4), Ungroup (Shift F4), Convert.
- [ ] Zoom: Scale view, New view, Last view (^R), To view, Store view, Selection (^Tab), All selected (^Shift F8), View layers, Layer order, Tile views (^Shift F4), Auto pan (Tab). Manual/ReadMe: Shift-drag zooms in, Shift-click out (not tried).
- [ ] Grid: Show (F1), On top, Auto adjust, Cm, Inch, Cm (y only), Inch (y only), Rectangular, Isometric, Oblique, Origin.
- [ ] Prompts: Toolbox (^F1), Status bar, Rulers, Item info. (^I), Extension lines, Points, Construction lines, Sprites, Bitmaps, JPEGs, Enhanced Meta Files, GIFs, Animate GIFs, Recover toolboxes (^T), Coord. focus swap (^Y), No scroll, Fast display.
- [ ] Snap: X projection, Y projection, Snap off, Grid point, Orthogonal, End point, Mid point, Bend, Object, Centre, Quadrant, Point, Perpendicular, Tangent, Intercept, Reference point, Absolute, Relative, Polar.
- [ ] Find & replace: Text... (^F4), Symbol..., Text find only..., Symbol find only...
- [ ] Layers: dialogue "Layers for Untitled1": No., Name, Vis, Sel, Col, Sty, Tool; one "0 Layer 0"; "Total: 1", All, All, ?, Cancel, OK. Adding/naming layers not tried (manual ch. 9).
- [ ] Text classes, Function box.
- [ ] Icon bar menu (our click went to a full screen window). [ ] Coordinate entry by typing. [ ] Keys (`Docs/Keys`), preferences (manual ch. 11).
- [ ] !Plotter+ (separate program), `Help` file (needs a browser), MonitorDef, NTF.
