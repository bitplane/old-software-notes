# MultiCAD .MDF (version "120", written by MultiCAD 1.30, Atari ST)

Big-endian (68000). Floats are IEEE single. Reader: `tools/mdf.py`. Worked out from our files in `../testdata`.

## Header, 64 bytes
| Offset | Meaning |
|---|---|
| 0 | `MULTICAD c1994 JHTaylor` NUL |
| 0x18 | `120` NUL |
| 0x1C | name of the settings file (`LINE.INF` NUL), 12 bytes, leftovers after the NUL |
| 0x28 | u16 units: 9 = inches, 5 = mm (seen) |
| 0x2A, 0x2E | float page width and height in **mm** (210, 297 = A4; 297, 420 = A3) |
| 0x32, 0x36 | u32, u32 drawing scale 1:1 |
| 0x3A | float inches per drawing unit (1.0; 0.03937 for mm) |
| 0x3E | u16, 3 or 0x0103, not known |

Records follow to the end of the file; no count. Each starts `u8 level-1, u8 type` on an even offset. Coordinates are in drawing units, y up.

| Type | Kind | After level and type | Bytes |
|---|---|---|---|
| 0 | line | x1 y1 x2 y2, 6 attribute bytes | 24 |
| 1 | circle | x y r, 6 attr | 20 |
| 2 | arc | x y r start end (degrees), 6 attr | 28 |
| 3 | bitmap text | x y, 6 attr (byte 3 = point size 13), string NUL | var |
| 4 | rectangle | x y width height, 6 attr | 24 |
| 5 | polygon | 4 attr, 1 byte, u8 count, count x (x y) | 8+8n |
| 6 | ellipse | x y rx ry, 6 attr | 24 |
| 8 | polyline | 6 attr, 1 byte, u8 count, count x (x y) | 10+8n |
| 9 | vector text | x y angle size, 8 attr (byte 1 = font: 0 Filled, 1 Line, 2 Stencil, 3 CADja), string NUL | var |

Strings are padded to an even length; the pad byte is junk. Type 7 has not been seen (elliptical arc?). Bezier shapes, dimensions and library parts not made.

Attribute bytes, 6-byte kinds: line: `[fill interior][fill style][line type][start end][finish end][width]` (LINE `01 01 01 00 00 01`, dashed line type 03, end arrow byte 4 = 01). Rectangle: `[interior 0 hollow, 2 pattern][1][style 9 = bricks][1][1][junk]`. Interior seen on lines follows whatever fill was current.

## .INF (746 bytes)
Settings saved beside each drawing as `INFFILES\NAME.INF`: view, preferences and the 16 level names (22 bytes each from offset 0x2A). Not decoded.

## CADja ASCII (import), as we wrote it
CR LF lines. `M,1,1` / `D,3,Q` / `x0=0,y0=0`, then: `LI,pen,3,Vo` + `x=,y=,x1=,y1=`; `KR,pen,3,Vo` + `xm=,ym=,r=,aw=,ew=` + `x1=,y1=,x2=,y2=,g=3` (aw=0,ew=0 gives a dot: use ew=360); `TE,pen,3,Vo` + `x1=,y1=,th=,tw=0` + the text line. Units mm.
## DXF (import)
A bare `ENTITIES` section with LINE, CIRCLE, TEXT imports. Units are taken as mm.
