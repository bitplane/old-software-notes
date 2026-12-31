# TigerCad 1.004 `.tgc`

Little-endian binary, no magic number. A 24-byte header, then elements one after another to the end of the file (no count). They are grouped by type: all lines, then arcs and circles, then texts, then dimensions. So the order in the file is the drawing order only within lines and within arcs; a newer text or dimension comes before the older ones. Doubles are world units with y upwards.

## Header

| Offset | Type | Meaning |
|---|---|---|
| 0 | u32 | 1 in every file seen (the makers' example too), taken as a version |
| 4 | f64 | arrow head length; -1 = none set yet. Set when the first arrow or dimension appears (1.25, 2.5, 3, 3.75 seen), to a size that suits the drawing, or by Settings > Line Styles > Parameters, which sets both this and the next |
| 12 | f64 | bullet diameter; -1 = none set yet |
| 20 | u32 | the same in every drawing of one installation (10961 here; 76 in the makers' example). It ties a drawing to a trial licence: a drawing with 10961 is refused by an installation that writes 10962 ("Drawing Open Problem"), though both are otherwise the same |

## Element: 36-byte start

| Offset | Type | Meaning |
|---|---|---|
| 0 | u32 | 0 line, 1 arc or circle, 2 text, 3 dimension |
| 4 | u32 | COLORREF: 0 black; 0x02E6E0B0 construction; 0x00969696 dimension |
| 8 | 3 bytes | zero |
| 11 | u32 | dash: 0 continuous, 1 dashed, 2 chain |
| 15 | u32 | start: 0 plain, 1 bullet, 2 arrow |
| 19 | u32 | end: 0 plain, 1 bullet, 2 arrow |
| 23 | u32 | thickness: 0 thin, 1 standard, 2 thick |
| 27 | u8 | 1 = owns a region |
| 28 | u32 | hatch when it owns a region: 0 none, 1 left, 2 right. Otherwise leftover memory |
| 32 | u32 | number of boundary elements (0 if no region) |

Then, if it owns a region, that many complete boundary elements (in these, **the type word is one higher**: 1 line, 2 arc), and only after them the owner's own data:

- **line**: x1 y1 x2 y2 (f64). Plain line = 68 bytes.
- **arc**: cx cy r, start angle, sweep (f64, radians, anticlockwise). A circle has sweep 2π. The sweep is always positive: an arc drawn clockwise through three points is stored anticlockwise. The start may be above π and start + sweep above 2π. 76 bytes.
- **text**: x y (bottom left), angle (radians, 0 to 2π: -30 degrees is stored as 330), height (f64), u32 length, bytes in Windows code page 1252. 72 bytes + text. The program's box takes 80 characters at most, and an empty text is saved with length 0. Construction mode has no effect on a text.
- **dimension**: 204 bytes + text.
  - u32 kind: 0 linear, 1 radius, 2 diameter, 3 angular
  - f64 label x, label y
  - u32 length, additional text
  - f64 direction in radians: linear, the direction measured in; 0 for the others
  - a line: 32 bytes of element start (the 36 above without the type word), then x1 y1 x2 y2. Linear: the two points measured. Otherwise 0 0 1 1
  - an arc: 32 bytes of element start, then cx cy r, start, sweep. Radius and diameter: the circle or arc measured. Angular: centre where the two lines meet, the sweep is the angle, and r is the distance to the label. Linear: 0 0 1 0 2π

  The number shown is not stored as text. TigerCad shows three decimals at most, without trailing zeros (`123.457`), `R 100` for a radius, `200 DIA` for a diameter, no degree sign, and the additional text after it (`200 TYP`). Linear: the distance between the two points along the direction, |dx cos a + dy sin a|. Radius r, diameter 2r, angle = sweep.

A rectangle, polygon, ellipse or fitted curve is stored as separate lines. Creating a region moves the owning element to the end of its type's group. **A circle that gets a region is split** into two half arcs (0 to 180 and 180 to 360 degrees), and the first owns the region. A region copied or scaled takes its boundary along; deleting the owner deletes the region. The boundary elements are a complete copy and always form one closed outline, not necessarily in order or in one direction.

Deleted elements don't stay in the file. An undone delete puts the element back at the end of its group.

## DXF (written by the program)

Only an ENTITIES section: `LINE` (layer `line-layer`), `ARC` (`arc-layer`), `CIRCLE` (`circle-layer`), codes 10/20, 11/21, 40, 50/51. Text, dimensions, hatching and line styles are absent; construction lines appear as ordinary lines. The five line-style files give byte-identical DXFs.

## Reader

`tools/tgcread.py` reads everything above. On all drawings in `testdata/` and `testdata/fine/` its lines, arcs and circles equal TigerCad's DXF of the same drawing (`tools/check.py FOLDER`). Texts and dimensions aren't in the DXF; they were compared with what was typed. It was not run on the makers' example.
