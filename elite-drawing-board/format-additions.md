# Elite Drawing Board files (6.01.195)

Reader: `tools/readdbp.py FILE` (`python3 -I`; needs `7z` for compressed `.dbp`). Worked out from our own drawings only, and checked against the numbers typed into `testdata/fine/`.

## Container
- `.dbp`, `.dtp`: by default an LHA (lh5) archive with one member, `DBArch.~db`. With "Compress drawing file when saving" off, the file is that member itself.
- The member is a MetaDraw file: `MDRP`, u16 7, u16 2. `.mdp` export is the same format, without Elite's settings and with coordinates moved to the objects' top left corner.
- Then a file header record (`MD` 13) and one list of object records, back to front. The program's own records are in the same list: `Type` = `Figure` or `SaveDrawing` containers (catalog data, saved settings, starting at 0xbf) and, last, an invisible text with `Type` = `LayerSaver`. Drawn objects usually start near 0x7bc6, but **Send to Back puts an object at 0xbf, before the program's own records**, so don't look for the drawing by offset.
- Each record starts `MD`, u16 type. `MD FF FF` closes a container's or catalog figure's list of children.

| type | record |
|---|---|
| 0 | container: group, imported picture, the program's own Figure records |
| 1..7 | line, rectangle, rounded rectangle, ellipse, arc, pie, chord |
| 8, 9, 14 | polyline, polygon, bezier |
| 10 | text |
| 13 | file header; also a placed catalog figure |
| 22 | dimension line (followed by its text, a separate record) |

## An object record
- `MD`, u16 type, u32 flags (0; 16 in `.mdp`; 32 on LayerSaver), i32 x1, y1, x2, y2, u16 0, property list. Units: twips of real size (1440 per inch, 17280 per foot), y down from the page's top left. Lines: the two end points. Shapes: the box; arc, pie, chord: the box of the whole ellipse. Inside a container, coordinates count from the container's top left.
- **Container**: `MD 00 00`, float x scale, float y scale (1, 1 for a group), then flags, box, u16, properties as above. Children follow.
- **Catalog figure**: `MD 0D 00`, a header of its own (pen, font), then float x scale, float y scale, u32, box, u16, properties (`ContainerType`, `OriginalDrawingWidth/Height`, `CatalogRecordSubType`, ...). The children keep the figure's own size; box / scale shows the size they were made at. Typing Width and Height changes box and scale only; **rotate and flip rewrite the children's coordinates**. A figure that is a single shape (Round Table) is stored as that shape.
- **Property list**: u16 count; each u16 name length, name, NUL, u16 VARIANT type (3 i32, 4 float, 5 double, 8 = u32 byte length + UTF-16, 11 bool), value. Names: LayerID (0 = none), Type, FillColor, FillStyle, LineColor, LineStyle, LineWidth, TextColor, SheetID. A typed line width is stored as a double. **Text colour is `TextColor`**, not the pen's line colour. Colours 0x00BBGGRR.
- **Pen, brush, shadow: 50 bytes** after the list:

| offset | what |
|---|---|
| 14 | u16 line style: 0 solid, 1 dash, 2 dot, 3 dash dot, 4 dash dot dot, 5 invisible |
| 16 | float line width |
| 20 | u32 line colour |
| 24 | u16 fill style: 0 solid, 1 transparent, 2 horizontal, 3 vertical, 4 "upward diagonal" (drawn \\), 5 "downward diagonal" (/), 6 cross, 7 diagonal cross |
| 26 | u32 fill colour (a hatch is drawn in it) |
| 30 | float rotation, degrees, counterclockwise (Rotate Right = -90); seen on text |
| 34 | u16 shadow: 0 none, 1 light, 2 normal (not seen), 3 solid |
| 36 | u32 shadow colour |
| 40 | i32 shadow x, i32 shadow y (twips). With both 0 no shadow is seen |

- After the 50 bytes, by type:
  - rectangle, ellipse: nothing; line: 4 bytes; rounded rectangle: 2 x i32 corner (-10001 as drawn).
  - arc, pie, chord: 4 floats = two unit vectors (x, y up). The arc runs **clockwise from the second to the first**. A quarter dragged down and right is (1,0) (0,1).
  - polyline, polygon, bezier: u16 8, u32 count, count x (i32 dx, dy) from (x1, y1). A bezier has 7 points (two segments) as drawn by one drag.
  - text: i32 x, i32 y, u32 0, u16 length, cp1252 string; ...; then before the font name (u8 length, "Arial"): u8 style (0 standard, 2 enclosed multiline, 3 boxed), u8 horizontal (2 right), u8 vertical (0 top, 1 middle), ..., u8 bold, italic, underline, strikeout. A float a little after the string is minus the size x 132.57 (unexplained factor).
  - dimension line: properties include `Dimline Text Units`, `Dimline Decimal Places` (-1 = drawing's), and `DimlineArrowWidth/Length` (twips) once changed. The record ends: u8 arrow style, u8, u8 arrow style, u8 (low four bits: 0 none, 5 open, 9 perpendicular arrow; high bits vary), 4 floats arrow sizes (stock 30, 12" = 130.42), 01 01.

## Settings, layers, sheets
- Property lists among the program's own records: VersionLastEditedWith "6.1.195", UnitDisplayType (3 feet, 4 feet and inches, 9 meters), PaperWidth, PaperHeight (twips of paper: 12240 x 15840 = Letter), DrawingScale (48, 96), GridWidth, GridHeight, SnapToGrid, Zoom, PicXOfs, PicYOfs, CatalogNames (paths under `C:\users\Public\...`). No user name or project path in any of our files.
- The LayerSaver record holds strings with `¦` between entries: LayerIDs, LayerNames, LayerVisible, LayerSelectable, layer styles and colours, SheetNames, SheetInactiveOption (per sheet; "2" = not visible), SheetActive. An object's LayerID and SheetID point into these. Objects on the inactive sheet are saved with their own properties, but the pen may hold the grey they were shown in.

## Other outputs
- `.wmf` (placeable) and `.emf`: vector records, one per shape. The WMF also carries `MDCR` comment records with the objects' property lists.
- `.bmp`: 24-bit, very large.
- `.dxf`: header and tables only, ENTITIES always empty.

## Open
Bytes of the file header record; corner radius; what Light changes against Solid shadow (the screen looks the same).
