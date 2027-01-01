# Wild Things! output files (`.las`, `.dxf`)

Worked out from files the program wrote (every `.LAS` in `../testdata/`, including the 88 drawings in `testdata/fine/`, parses to the last byte).
The reader is `tools/las_read.py` (python3, standard library). The `.las` is the drawing format of
the CAD control the program is built on (`CADEngine3.ocx`); nothing here says it holds for other
programs that use that control.

## Which files the program writes

Into `C:\WGWildThings`, without asking, over whatever is there:

| File | Holds | Written |
|---|---|---|
| `Patterns.las` | the pattern pieces; from Embroidery Planning also the pictures | the moment Print is clicked, before Print Setup is answered; on entering Embroidery; by its Print Pattern |
| `pocket.las` (the exe also spells it `Pocket.las`) | the pocket and flap pieces | when a pocket style is chosen (it then holds what the pocket window showed **before**) and by Print |
| `StyleSheet.dxf` | the style sheet page | with Print |

Centimetre mode does not change `.las` coordinates. Moving, rotating and flipping pieces on the
Print screen is never written to any file.

## `.las`: binary, little-endian

Coordinates are doubles in **inches**, y upwards.

```
u32 4              version?
u32 1              ? (1 in every file)
u32 nblocks
nblocks times:     a block definition (one per pattern piece, or per group)
    u32 len, len bytes   name
    2 doubles            base point
    u32 count
    count entities
u32 ntop           the drawing itself (model space)
ntop entities      block inserts; pictures; loose geometry of ungrouped pieces
                   end of file
```

An empty drawing is 16 bytes: `04 00 00 00 01 00 00 00 00 00 00 00 00 00 00 00` (`pocket.las`
with no pocket).

Block names are layer numbers written as text ("0", "1", "2", "4", "6", "8", "9", "12", "16"),
except BOOTIES, which has "SlipperSole" and "SlipperBody" (from the maker's `Booties.vcd`).
Group in Embroidery Planning makes further numbered blocks.

### Entity (every type has this shape)

```
+0   u8    type
+1   u16   colour number
+3   u16   layer number
+5   36 bytes   attributes: byte +5 is 0 or 1; byte +13 is 1; +14..+16 look uninitialised;
                the rest 0
+41  u32   n, number of points
+45  n x (double x, double y)
     u32   E, length of the type's extra data
     E bytes
```

| type | meaning | n | points | extra |
|---|---|---|---|---|
| 1 | line | 2 | ends | none |
| 3 | circle | 2 | centre, a point on the circle | none. The dots at notches are circles of radius 0.125 |
| 8 | arc | 3 | start, a point on the arc, end | none |
| 7 | text | 1 | where the label sits | below |
| 14 | block insert | 1 | where the block's base point goes | 80 bytes, below |
| 125 | picture | 1 | lower left corner | below |

No other type occurs. There are no polylines or splines: curves are arcs and lines.

Colours seen (the Windows 16-colour set): 0 black, 1 red (Travel Tote fold lines), 9 maroon,
10 olive, 11 green, 12 teal, 13 navy, 14 purple.

**Text extra:** u32 length, the text, then a 136-byte font record (so E = 140 + length). In the
record: +8 "Arial" (a LOGFONT-like area, much of it uninitialised memory), +88 double height in
inches (0.125 usually; 0.25 Ear Warmers "CF"/"CB"; 0.3025 and 0.55 Booties), +96 double 1.0
(width factor?), +104 double angle in radians counterclockwise (±pi/2 on Ear Warmers, else 0),
+112 u32 1. Labels carry computed values ("Zipper Length - 5", "Cut webbing for straps - 96 IN").

**Insert extra:** +8 block name, NUL-terminated; +48 double x scale, +56 double y scale (both
1.0 in every file); +64 double, 0 in every file (taken to be the rotation); the other bytes look
uninitialised. A point p of the block lands at `insert point + (p - base point)`. Inserts nest:
a group is a block holding the inserts of its pieces plus the pictures. Dragging a piece in
Embroidery Planning changes only its insert point.

**Picture extra:** u32 length, the file's path as the program saw it (with a doubled backslash
before the file name; cp1252, so `étoile` has byte `E9`), u32 length, **the whole BMP or JPG file, byte for
byte** (a copy of a picture is a second full copy), then 3 doubles: rotation (radians counterclockwise),
width, height (inches). The entity's point is where the unrotated picture's lower left corner goes when the
picture is turned about its middle (10 x 10 at (10, 10) turned 90: point (20, 10)). The picture covers the
rectangle |width| x |height| from that point, turned by the angle about it; a **negative width** mirrors it
left to right inside that rectangle (the "Flip Vertical" button), a **negative height** upside down ("Flip
Horz."). The flips are in the picture's own frame, so rotate-then-flip and flip-then-rotate give the same
numbers. Negative width and height do not move the point. A newly opened picture has its longest side 10 in
and its corner at (10, 10); scaling is about the middle; Copy puts the copy 5 in to the right.

**A half turn has two spellings.** Rotate by more than 90 and up to 270 degrees (tried: 100, 135, 180, 225,
270) stores angle 0 with width and height negated, whatever was asked. Rotate 90 twice stores angle 180 with
both positive; 90 three times angle 270; 90 then 45 angle 135. Rotate by 30, 45, 90 or 315 stores that angle,
and repeated turns add up. Readers must take the angle and the signs together.

### Groups and ungrouping (Embroidery Planning)

- Group makes a new block, named with a number ("1", "3", "5", ...), holding the pictures and/or the inserts
  of the pieces; its base point equals the insert point at the time of grouping. Moving the group changes only
  the insert point. Grouping a group with something else nests: a block holding an insert of a block.
- Ungroup puts the contents back in the top list; **the block stays in the block table, not inserted.**
- An ungrouped piece's lines, circles and text are loose top-level entities; moving them changes their points.

### Geometry of the patterns

Seam line and cut line are both drawn, the outer 0.375 in outside the inner. Sun Hat at Around
Head 22: crown circles of radius 3.501 (= 22 / 2 pi) and 3.876; band 22.75 x 4.75 (22 x 4 plus
0.375 each side). Travel Tote's fold lines and all notch marks are ordinary entities.

Ungroup explodes a piece: its lines and text become loose top-level entities and the old block
definition stays in the file, no longer inserted. Read the top list, not the block list, to know
what is drawn.

Two saves of the same settings give the same length and geometry but differ inside the
uninitialised bytes, so compare parsed entities, not checksums.

## The reader

```sh
python3 -I tools/las_read.py FILE.LAS ...          # pieces, cut sizes, labels, pictures
python3 -I tools/las_read.py --svg out.svg FILE.LAS
python3 -I tools/las_read.py --images DIR FILE.LAS  # also write the embedded pictures
```

`read()` returns blocks and the top list; `pieces()` applies the inserts and gives each piece's
entities as world polylines, its labels and its box. Checked: all test files parse; box sizes
agree with the settings (Sun Hat, Tote, Gym Bag, Apron, ear muff diameter, patch pocket); SVG
drawings of Gym Bag, Booties, Cape, Clutch, Travel Tote, Baseball Hat, three pockets and two
embroidery files were compared by eye with the program's own display of them. The SVG shows a
picture as a grey box, without the image.

## `StyleSheet.dxf`

Ordinary AutoCAD R12 ASCII (`$ACADVER` AC1009, CR LF, full header and tables). Three blocks:
one named after the style (`SUNHAT`, `BEACHBAG` for Tote Bag, `YOGABAG`, `HEADBAND` for Ear
Warmers, ...) with the sketch as LINE and ARC; block `0`, which inserts it; block `DESIGN`, with
the TEXT lines (maker, copyright, date, "Style = ...", one "Name = value" per setting, "Seam
Allowance = 0.375") and an insert of `0`. ENTITIES holds one INSERT of `DESIGN`. **No pattern
pieces.** A stock DXF reader that expands nested inserts is enough.

## Not decoded or not seen

- The meaning of attribute byte +5 (set on a handful of lines) and of the header's second u32.
- How group block numbers are chosen.
- An insert with a scale other than 1 or any rotation: the program offers no way to make one.
- DXF, DWG or VCD output of the patterns: the control can, the program has no command for it.
