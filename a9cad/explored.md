# A9CAD 2.2.1: what is explored
Menu screenshot: `shots/menus.png`; main window `shots/start.png`; Layers and Dimension Style dialogs `shots/dialogs-layer-dimstyle.png`; drawn objects `../testdata/pictures/`. Modify command logs were read from screenshots that are not kept here.

## For the writer
Two explore passes, a finish pass and the writing pass done (../guide.md, review.md). Tried: all draw objects and dimensions, Modify (incl. Fillet, Explode), layers, the settings dialogs (opened, fields listed), Undo/Redo, clipboard, most zooms, EMF, opening old files. Open is listed at the end of this section.

Traps and findings, most useful first:
- Text rotation: the number typed at `Rotation angle:` is ignored (tried with 45, twice, text stays level). Set it afterwards in the property panel, "Rotation Angle", which is in RADIANS (the panel says "The rotation angle in radian."). 45 gives 58.31 degrees; 0.785398163397 gives 45 degrees.
- Modify > Rotate takes DEGREES (the help says radians: wrong).
- Explode ignores what was selected before. Choose Explode, at `Select entities: :` CLICK the object, right click. A typed coordinate did not select the polyline.
- Layers: New then OK makes the NEW layer current (seen twice), though the dialog still showed 0 as current before OK. Check "Current Layer:" on the toolbar.
- Layers have no On/Off: only Freeze/Thaw and Lock/UnLock.
- A locked layer does not protect: a line, and later a circle, were clicked and erased (2 of 2).
- Text typed at the command line is stored in CAPITALS.
- A newly opened drawing may show an empty screen: use Zoom Extends.
- Save As offers only DWG and DXF, both AutoCAD 2000 (AC1015). It OPENS older files: see File.
- Fill (Solid, Hatch) is saved as a second object, a HATCH.
- Object snaps: endpoint, midpoint and nearest work on the SECOND and later points; the first point is not snapped; center did not take (2 tries); Clear OSnaps did not stop earlier snaps (2 observations); the command window shows the raw click, not the snapped point.
- SNAP rounds clicks to the snap spacing; ORTHO squares the second point. The screen often needs View > Regen.
- PolyLine: no close option; Ctrl+A arc toggle gave no arc segment (under Wine).
- Printing needs an installed Windows printer; none here.

Command recipes (click = left click in the drawing; prompts are in the command window):
- Layer: toolbar "Layer Manager" (or Draw menu). New: click name box, type name, New. Current / colour / linetype / freeze / lock: click the layer's name, then Current, Color, LineType, Freeze or Thaw, Lock or UnLock; then OK.
- Fillet: toolbar Fillet; pick 1st line (click, or type a point on it, `1.5,0`); pick 2nd line (`4,2.5`); `Enter the Fillet radius :` 1. Radius comes last; the arc appears and both lines are trimmed (`testdata/fillet`).
- Explode: toolbar Explode; click object; right click.
- Undo/Redo: Ctrl+Z / Ctrl+Y (or toolbar arrows).
- Copy/paste: Ctrl+C; `Select entities:` click, right click; Ctrl+V; `Insertion point :` click.
- Text angle: draw text; click it; panel > Rotation Angle > value cell; select all; type radians; Enter.
- EMF: File > Export to EMF..., type the file name, Enter.

Open: Point Style, Justify and Font Name lists, Background Color change; Dim Style New..., Rename...; perpendicular, insert and intersect snaps; Delete of an empty layer; printing; Draw > Arc angle direction by eye; Window > Close prompt; plain File > Save. Do not use Check Web for Update.

## Menus as shown (screenshot shots/menus.png)
File: New, Open..., Save, Save As..., Export to EMF..., Print..., Print Preview, Print Setup..., General Settings..., (recent files), Exit
Edit: Undo Ctrl+Z, Redo Ctrl+Y, Cut Ctrl+X, Copy Ctrl+C, Paste Ctrl+V
View: Redraw, Regen, Pan, Zoom > (Window, Extends [sic], Previous, All, ZoomIn, ZoomOut)
Draw: Point, Line, Rectangle, Arc, Circle, Ellipse, PolyLine, Text, Image, Dimension >, Layer Manager..., Dim Style Editor..., Text Style Editor..., Active Document Settings...
Modify: Select, Deselect, Erase, Copy, Move, Scale, Rotate, Explode, Trim, Extend, Fillet, Offset, Break, Mirror, Join
Window: Cascade, Tile Horizontally, Tile Vertically, Close, Close All Windows, (open drawings)
Help: Contents..., Check Web for Update, About A9CAD
Toolbars: top (File, Edit, Zoom, Pan, dim style, text style, document settings, layer manager, "Current Layer: 0"); left Draw (includes the 6 dimensions) and Modify with object snaps. Properties panel right (Alphabetic / Categorized), command window bottom, status bar SNAP GRID ORTHO OSNAP.

## Draw (command window prompts, exact)
- [x] Point: no prompt; click in the drawing. Log shows `(x , y)`.
- [x] Line: `First point:`, `Second point:`, `Line next point:` until Esc ("(*Cancel)").
- [x] Rectangle: `First corner:`, `Other corner:`.
- [x] Arc: `Arc center point:`, `Arc radius:`, `Arc start angle:`, `Arc end angle:` (degrees).
- [x] Circle: `Circle center point:`, `Circle radius:`.
- [x] Ellipse: `center of ellipse:`, `Axis1 endpoint:`, `Distance to other axis:`.
- [x] PolyLine: `PolyLine start point:`, `PolyLine second point(Ctrl+A) arc/line toggle:` repeated; right click: "End job with mouse."
- [x] Text: `Start Point:`, `Rotation angle:` (ignored), `Text:`. Height 1 by default. Panel on a text: Color, Horizontal Justify (Left), Layer Name, Linetype, Lineweight, Pen Width, Rotation Angle (radians), Text Height, Text String, Text Style, Vertical Justify (Bottom), X, Y.
- [x] Image: file dialog ("All Images formats") first, then `Select Point :`, `Scale factor:`.
- [x] Dimension aligned / vertical / horizontal: `First point:`, `Second point:`, `Position:`.
- [x] Dimension angular: `Angle vertex:`, `First angle endpoint:`, `Second angle endpoint:`, `Position:`.
- [x] Dimension diameter / radial: `Select circle or arc:` (a typed point on the circle works); nothing more is asked.
The dimension submenu of Draw was not captured: the dimensions were run from the toolbar.

## Modify
Move, Copy, Scale, Rotate, Erase work on what is selected first (click the object); the rest ask for their objects.
- [x] Erase: acts at once on the selection, no prompt.
- [x] Move: `Move from point:`, `Move to point:`, then "Cancel Selection Set."
- [x] Copy: `Copy from point:`, `Copy to point:`.
- [x] Scale: `Scale base point:`, `Scale factor:` (2 doubled the radius, seen on screen).
- [x] Rotate: `Rotation base point:`, `Rotation angle:` in degrees.
- [x] Mirror: `Specify first point of mirror line:`, `Specify second point of mirror line:`, `Delete source objects? [Yes/No] <N>:`. n kept both.
- [x] Trim: `Select entities:` (click the cutting edge), right click, `Select entity to trim:` (click the part to remove), right click. Line (0,0)-(4,0) cut at x=2.
- [x] Extend: `Select entities:` (click the boundary), right click, `Select entity to extend:`, right click. Line reached x=5. The final right click then printed `Error in [Extend] : Wrong paramateres!` [sic]; the result was kept.
- [x] Fillet: `Select 1st Line :`, `Select 2nd Line :`, `Enter the Fillet radius :`. Lines (0,0)-(3,0) and (4,1)-(4,4), picks typed 1.5,0 and 4,2.5, radius 1: arc added, lines trimmed or extended to it (LINE, LINE, ARC). `testdata/fillet`. The first pass saw no change with two lines meeting at a corner.
- [x] Offset: `Select entity to offset:`, `Offset distance:`, `Side to offset:`. Circle r 1, 0.5, click outside: new circle r 1.5.
- [x] Break: `Select entity:`, `First point:`, `Second point:`. Line 0..4 broken at 1 and 3 gave two lines.
- [x] Join: `Select entities:` (click each), right click. Two lines end to end became one polyline (0,0)(4,0)(8,0).
- [x] Explode: `Select entities: :`, click the object, right click (`shots/explode.png`). Polyline (0,0)(2,3)(4,0) became 2 LINE. Aligned dimension became 4 LINE, 1 TEXT, 2 INSERT (arrowheads). The log may also show "Not entities has been selected!" and "Cancel Selection Set." although it worked. Selecting first, or typing a point at the prompt, changed nothing.
- [x] Modify > Select: `Select entities:`, click, right click (`Select at point`, `End job with mouse.`): selected, panel filled. Deselect: log `DESELECT`, `Cancel Selection Set.`. A click on empty space starts `Window select: :`. (f25)

## Edit and View
- [x] Undo/Redo: drew a line, Ctrl+Z (log `UNDO`): line gone; Ctrl+Y (`REDO`): back. Zoom commands seem to count as steps too (Ctrl+Z straight after Zoom Extends removed no line).
- [x] Copy, Paste: Ctrl+C logs `CLIPCOPY`, `Select entities:`; click, right click (`Select at point : (x , y)`, `End job with mouse.`). Ctrl+V logs `CLIPPASTE`, `Insertion point :`, shows a preview; click placed a copy. Paste with nothing copied: `Error in [Clipboard Paste] : Invalid Entity! Not entities has been selected!`
- [x] Cut: with a line selected, Ctrl+X logs `CLIPCUT` and removes it at once; Ctrl+V, click, put it back elsewhere (f27).
- [x] Zoom Extends (log `ZOOM EXTENDS`), Zoom All.
- [x] Zoom Window: `ZOOM WINDOW`, `First corner: : (x , y)`, `Other corner: : (x , y)`, two clicks.
- [x] Zoom Out, Zoom In (toolbar): view shrank, then grew back; no log line.
- [x] Redraw (`REDRAW`), Regen (`REGEN`: brought up lines drawn but not shown). Scroll bar arrows move the view. Print Setup: only "you need to install a printer".
- [ ] Zoom Previous (no visible change, 2 tries), Pan (log `PAN`; drag, and two clicks, moved nothing). Left as not working under Wine.
- [x] GRID button (status bar): grid dots appear.
- [x] SNAP: clicks stored as (1.0000,2.0000), (3.0000,1.0000), yellow square; with Snap Space 0.5 as (3.5,2.5), (5,3). ORTHO: second point clicked at y 2.98 stored as End Y 1.0000 = Start Y (log shows the raw click). Commands typed at `Command:` (circle) do nothing.

## Object snaps (bottom of the left toolbar, `shots/snap-tooltips.png`)
Tooltips seen: "Snap to Endpoint", "Snap to Nearest", "Snap to Center", "Snap to Intersect", "Clear OSnaps". Three more icons (2nd, 4th, 6th; by the drawings midpoint, perpendicular and quadrant/insert-like) showed no tooltip in the test: names not confirmed. The buttons stay highlighted when on.
- [x] Command started, then snap icon clicked, then slow move and click. Endpoint as 2nd point: stored exactly (4,3); midpoint 2nd point on a rectangle side: (-0.0000,2.0000); nearest: End X 6.0000 on the edge. As 1st point (endpoint, 2 passes): not snapped. Center: not snapped, clicking centre (3.0061,2.0000) or circle edge (2.0376,2.0000). Perpendicular: inconclusive (nearest still on). Clear OSnaps: snaps still acted afterwards. Icons stay looking pressed.
- [ ] Perpendicular, insert, intersect.

## Properties panel (click an object)
- [x] Circle shows: Area (read only), Center X, Center Y, Color, Fill Bk Color, Fill Color, Fill Mode, Layer Name, Length (read only), Linetype, Lineweight, Pen Width, Radius. A list at the top, tabs Alphabetic / Categorized.
- [x] Color: "..." opens Select Color (number box, BYLAYER, BYBLOCK, standard colours, grey shades, full palette).
- [x] Fill Mode list: None, Solid, Hatch BDiagonal, Hatch Cross, Hatch DiagCross, Hatch FDiagonal, more below.
- [x] Linetype: Select LineType: BYLAYER, BYBLOCK, CONTINUOUS, APIDASH, APIDOT, APIDASHDOT, APIDOTDOT (each "(not scale)"), CENTER, DASHDOT, DASHED, HIDDEN, HIDDEN2, BORDER, BORDER2, more below.
- [x] Lineweight: ByLayer, ByBlock, Default, 0.00 mm, 0.05, 0.09, 0.13, 0.15, 0.18, 0.20, 0.25, 0.30, more below.

## Dialogs
- [x] Layers, Active Document Settings, Text Style Editor, General Settings, Print: see their sections below.
- [x] Dimension Style Editor (Text Height and Arrow Size 0.5, OK: the existing dimension changed at once; a first dimension adds layer Defpoints. Esc does not close it): Current Dim Style STANDARD, Current; Style Name, New..., Rename..., Delete; Arrow Size 0.2; Linear Mode Decimal, Precision 4; Angular Mode Decimal degrees, Precision 0; Enable Tolerance; Text Style STANDARD; Text Color 0, Change...; Text Height 0.2; Vertical Justification "In the line"; Apply, OK, Cancel.
- [x] Save As: Files of type DWG File (*.DWG) / DXF File (*.DXF). The default name is Drawing.DWG.

- [x] Line panel: Area, Color, End X, End Y, Layer Name, Length, Linetype, Lineweight, Pen Width, Start X, Start Y. Polyline panel: Area, Color, Fill Bk Color, Fill Color, Fill Mode, Layer Name, Length, Linetype, Lineweight, Pen Width, Vertex, Vertex X, Vertex Y.

## Layers (`shots/layers-new.png`; command `LAYER`)
- [x] Buttons: Current, New (+ name box; name keeps its case), Select All, DeSelect All, Delete, Freeze, Thaw, Color, LineType, Lock, UnLock, Cancel, OK. Columns: Name, Froz..., Lo..., Col..., Ltype, LWeight.
- [x] New "second": added with colour 7, CONTINUOUS, 0.00 mm; after OK it was the current layer.
- [x] Current: select a row, Current; the name shows beside the button and on the toolbar.
- [x] Color: the same "Select Color" box as the panel; red swatch: layer's lines red (`layer-colour`).
- [x] LineType: "Select LineType" list; DASHED (`layer-linetype`).
- [x] Freeze: the layer's objects disappear (`layer-frozen`, DXF 70=1). On the current layer: "Can not freeze the current layer".
- [x] Lock: icon changes, DXF 70=4 (`layer-locked`); the lines look the same and could still be erased.
- [x] Delete on a layer with objects: "The selected layer was not deleted. The following layers can not be deleted / Layer 0 / Current layer / Layers containing objects."
- [ ] Delete of an empty layer; the LWeight column (there is no button for it).

## Active Document Settings (toolbar; tabs in `shots/docsettings-tabs.png`; buttons Apply, OK, Cancel)
Snap Space and Grid Space set to 0.5, OK: clicks snap to 0.5, grid dots closer. Esc does not close the box. There is no separate units or limits dialog: limits are Grid Lower/Upper here, number formats are in the Dimension Style Editor.
- Line: Color BYLAYER (Change...), Lineweight BYLAYER (Change...), Linetype BYLAYER (Change...), Linestyle Scale 1, Pen Width 0.
- Geometry: General Origin X 2, Origin Y 1.5 (as found after drawing); Snap Space X 1, Y 1; Grid Space X 1, Y 1, Lower X -30, Lower Y -20, Upper X 30, Upper Y 20.
- Hatch, Point and Dim: Fill Color BYLAYER, Fill Bk Color BYLAYER, Fill Mode None, Point Style Dot, Point Size 0, Dimension Style STANDARD (Edit...).
- File Properties: File Name (full path).
- Text: Text Style STANDARD (Edit...), Text Height 1, Text Horizontal Justify Left, Text Vertical Justify Bottom.

## Text Style Editor (`shots/textstyle.png`)
Changed: Height 0.5, OK: new text 0.5 high (drawing Text Height is 1).

Current Text Style STANDARD, Current; Style Name list, New..., Rename..., Delete; Font: Font Name (blank), Height 0, Bold, Italic; Apply, OK, Cancel. 
## File
- [x] Menu: New, Open..., Save, Save As..., Export to EMF..., Print..., Print Preview, Print Setup..., General Settings..., recent files, Exit.
- [x] General Settings (`shots/emf-and-general-settings.png`): Cross Size 20, Grip Size 5, Pick Size 10, Background Color Black; OK, Cancel. Cross Size 100, OK: long crosshair at once. Esc does not close it. Grip/Pick Size not changed; Background Color list: Down, Return left Black.
- [x] Export to EMF: save box with "Enhanced Metafile (*.EMF)", name offered is the drawing's (ending .dxf: replace it). Wrote `testdata/text-rotated-45.emf` (3088 bytes; one text record, glyph numbers, not characters). The EMF was not rendered.
- [x] Print: command `PRINT`, box with Plot Margins (mm / inches; Top, Bottom, Left, Right), Orientation (Portrait, Landscape), Scale (Printer Units mm = Drawing, Scaled to Fit), Color (B & W, Pen Assignments), Print Area (Extends, Window, Choose >), Refresh, Select Printer, Print, Exit. With no printer the fields are empty and Select Printer says "Before you can perform printer-related tasks such as page setup or printing a document, you need to install a printer. Please install one and retry." (`shots/print-no-printer.png`). No PostScript print: the box has no CUPS.
- [x] Open older files (`shots/open-old-versions.png`), all without an error: a DXF R12 (AC1009) of ours with LINE, CIRCLE, TEXT; DWG AC1002 (R2.5, designcad testdata/asymmetric-v0), AC1006 (R10, fastcad-32 exp_r10), AC1009 (R11/12, designcad asymmetric-v4), AC1012 (R13, fastcad-32 exp_r13, with an ellipse and text). Objects and colours showed; not compared object by object.

## Window, Help, Exit
- [x] Window: Cascade, Tile Vertically work; menu lists Cascade, Tile Horizontally, Tile Vertically, Close, Close All Windows, open drawings.
- [x] Help > Contents: a window `A9CADHelp.chm`, blank after 8 s under Wine (the text is readable from the .chm).
- [x] File > Exit with a changed drawing: "The drawing in [...] has changed. Do you want to save the changes?" Yes / No / Cancel.
- [x] Print Preview icon opens the same Print box (log `PRINT`).
