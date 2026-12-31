# MultiCAD .MDF and .BLK (version "120", written by MultiCAD 1.30, Atari ST)

Big-endian (68000). Floats are IEEE single. Reader: `tools/mdf.py`. Worked out from our files in `../testdata` and `../testdata/fine` (120 drawings, all read).

## Header, 64 bytes
| Offset | Meaning |
|---|---|
| 0 | `MULTICAD c1994 JHTaylor` NUL |
| 0x18 | `120` NUL |
| 0x1C | name of the settings file (`LINE.INF` NUL), 12 bytes, leftovers after the NUL |
| 0x28 | u16 units: 9 = inches, 5 = mm, 6 = cm (seen) |
| 0x2A, 0x2E | float sheet width and height in **mm**, always as for portrait (210, 297 = A4; 297, 420 = A3) |
| 0x32, 0x36 | u32, u32 drawing scale (1, 1; with 1, 2 it draws things at twice their size) |
| 0x3A | float inches per drawing unit (1.0; mm 0.03937; cm 0.393701) |
| 0x3E | u8 1 = landscape |
| 0x3F | u8 1 or 3, not known |

Records follow to the end of the file; no count. Each starts `u8 level-1, u8 type` on an even offset. Coordinates are in drawing units, y up. A saved block (`.BLK`) is the records alone, no header, with coordinates measured from the top left corner of the box that marked them (so y is usually negative). Deleted and undone objects are removed from the file.

| Type | Kind | After level and type | Bytes |
|---|---|---|---|
| 0 | line | x1 y1 x2 y2, 6 line attributes | 24 |
| 1 | circle | x y r, 6 fill attributes | 20 |
| 2 | arc | x y r start end (degrees, anticlockwise from start to end), 6 line attr | 28 |
| 3 | bitmap text | x y, 6 text attr, string NUL | var |
| 4 | rectangle | x y width height (may be negative), 6 fill attr | 24 |
| 5 | polygon | 4 fill attr, u8 write mode, u8 count, count x (x y) | 8+8n |
| 6 | ellipse | x y rx ry, 6 fill attr. Always the whole ellipse | 24 |
| 7 | elliptical arc | x y rx ry start end, 6 line attr | 32 |
| 8 | polyline | 6 line attr, 1 junk byte, u8 count, count x (x y) | 10+8n |
| 9 | vector text | x y angle size, 8 attr, string NUL | var |

Strings are padded to an even length; the pad byte is junk. An empty text is stored (one NUL and a pad). Clicked polygons can hold doubled corners.

### Attributes
- **Line** (6): `[width][colour 1 black, 0 white][line style 1-6][start end][finish end][write mode]`. Ends: 0 square, 1 arrow, 2 round. Write mode: 1 Rep, 2 Tr, 3 Xor, 4 Rev. Colour 0 is what switching Bk off gives.
- **Fill** (6): `[interior 0 hollow, 2 pattern, 3 hatch][colour][style][outline 1/0][write mode][junk]`. These are the GEM VDI numbers. Seen: pattern 1, 8 (solid black), 9 (bricks), 13; hatch 2, 12 (the `WH` cell). Switching Bk off did not change a filled box.
- **Bitmap text** (6): `[u16 angle in tenths of a degree: 0, 900][u8 point size: 4, 6, 13, 26; scale 3 of 13 is 39][u8 effects: 1 thickened, 2 light, 4 skewed, 8 underlined, 16 outline][1][1]`. The last two look like colour and write mode.
- **Vector text** (8): `[0][font 0 Filled, 1 Line, 2 Stencil, 3 CADja][interior][colour][style][outline][orientation 0 normal, 1 mirrored, 2 upside down][write mode]`. Bytes 2 to 5 look like a fill block that the program sets by itself: `01 01 01 01` for Line and CADja, `00 01 00 01` for Filled and Stencil, `02 01 08 01` in dimension text.

### Things made of ordinary records
- **Thick line:** a polygon of 4 points, half the width each side, with the current fill.
- **Dimension:** leaders and dimension line (type 0), arrowheads (3-point polylines; solid arrows are 3-point polygons filled with pattern 8; dots are two filled circles; oblique ticks are lines), number (vector text), all on level 5 as set in Dim setup. No dimension record, nothing that ties them together.
- **Library symbol:** its lines, arcs, circles, polylines, polygons and rectangles. No symbol record.
- **Draw guide:** a line across the whole sheet on level 16, line style 3.
- **Rotating a block** turns points and arc angles (0 to 359.9 by 45 becomes 45 to 44.9); a rectangle stays upright where it was in relation to the block.

## .INF (746 bytes)
Settings saved beside each drawing as `INFFILES\NAME.INF`: view, preferences, level display and the 16 level names (22 bytes each from offset 0x2A). Byte 0x0C was 1 with level 2 displayed and 0 with it switched off (so the display flags probably start at 0x0B), but the level showed again when the drawing was loaded. The rest is not decoded.

## CADja ASCII (import), as we wrote it
CR LF lines. `M,1,1` / `D,3,Q` / `x0=0,y0=0`, then: `LI,pen,3,Vo` + `x=,y=,x1=,y1=`; `KR,pen,3,Vo` + `xm=,ym=,r=,aw=,ew=` + `x1=,y1=,x2=,y2=,g=3` (aw=0,ew=0 gives a dot: use ew=360); `TE,pen,3,Vo` + `x1=,y1=,th=,tw=0` + the text line. Units mm.
## DXF (import)
A bare `ENTITIES` section with LINE, CIRCLE, TEXT imports. Units are taken as mm.
