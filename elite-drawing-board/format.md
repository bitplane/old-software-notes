# Elite Drawing Board files (6.01.195)

Reader: `tools/readdbp.py FILE` (`python3 -I`; needs `7z` for compressed `.dbp`). Worked out from our own drawings only.

## Container
- `.dbp`, `.dtp`: by default an LHA (lh5) archive with one member, `DBArch.~db`. With View/Drawing Board Options "Compress drawing file when saving" off, the file is that member itself.
- The member is a MetaDraw file: `MDRP`, u16 7, u16 2. `.mdp` export is the same format, without Elite's settings and with coordinates moved to the objects' top left corner.
- Records start `MD`, u16 type; `MD FF FF` ends a section. A native `.dbp` has several sections: catalog and settings data first, the drawing's objects last (at 0x7bc6 or 0x7c02 in ours).

| type | record |
|---|---|
| 0 | container: group, imported picture (also used in the header sections) |
| 1..7 | line, rectangle, rounded rectangle, ellipse, arc, pie, chord |
| 8, 9, 14 | polyline, polygon, bezier |
| 10 | text. A last, invisible text object with Type "LayerSaver" holds the layer list |
| 13 | file header |
| 22 | dimension line (followed by its text) |

## An object record
- `MD`, u16 type, u32 flags (0, or 16 in `.mdp`), i32 x1, y1, x2, y2, u16 0. Units: twips of real size (1440 per inch, 17280 per foot), y down. Lines: the end points. Shapes: the box; arc, pie, chord: the box of the **whole** ellipse.
- Property list: u16 count; each u16 name length, name, NUL, u16 VARIANT type (3 i32, 4 float, 8 = u32 byte length + UTF-16, 11 bool), value. Names: LayerID, Type ("Native" for drawn objects), FillColor, FillStyle, LineColor, LineStyle, LineWidth, TextColor, SheetID. Colours are 0x00BBGGRR (255 = red).
- 50 bytes of pen, brush and shadow (fill colour at +26, line width as float at +16).
- Then, by type: rectangle and ellipse nothing; line 4 more bytes; rounded rectangle 2 x i32 (-10001, -10001 as drawn: corner handles, meaning not checked); arc, pie, chord 4 floats (1,0,0,1: the two end directions); polyline, polygon, bezier u16 8, u32 count, count x (i32 dx, dy) from (x1, y1).
- Text: position, u16 length and ANSI string, a few floats, then the font name (u16 length, "Arial"). The reader finds the string by scanning.

## Settings
A record before the objects has the same kind of property list: VersionLastEditedWith "6.1.195", UnitDisplayType (4 = feet and inches), PaperWidth, PaperHeight, DrawingScale (48), GridWidth, GridHeight, GridStyle, SnapToGrid, Zoom, PicXOfs, PicYOfs, RulersVisible, CatalogNames (full paths under `C:\users\Public\...`), CurrentCatalogFileName. No user name or project path was found in any of our files.

## Other outputs
- `.wmf` (placeable) and `.emf`: real vector records, one per shape. The WMF also carries `MDCR` comment records with the objects' property lists.
- `.bmp`: 24-bit, very large (the objects' extent at 96 dpi of real size over some factor; a 28 x 27 ft drawing gave 5616 x 4116, 69 MB).
- `.dxf`: valid header and tables, ENTITIES always empty (see testdata/README.md).

The reader does not list dimension lines (their record has no LayerID list where it looks).

## Open
Rotation and flip storage beyond the box, dimension line fields, groups' nesting, layer and sheet definitions, smart figures (none could be placed).
