# TigerCad 1.004 `.tgc`

Little-endian binary, no magic number. A 24-byte header, then elements one after another to the end of the file (no count). Doubles are world units with y upwards.

## Header

| Offset | Type | Meaning |
|---|---|---|
| 0 | u32 | 1 in every file seen (the makers' example too), taken as a version |
| 4 | f64 | arrow head length; -1 = none set yet. Set when the first arrow or dimension appears (1.25, 2.5, 3, 3.75 seen) |
| 12 | f64 | bullet diameter; -1 = none set yet |
| 20 | u32 | the same in every drawing of one installation (10961 here; 76 in the makers' example). Probably ties a drawing to a trial licence: see the guide's licence section. Not tested |

## Element: 36-byte start

| Offset | Type | Meaning |
|---|---|---|
| 0 | u32 | 0 line, 1 arc or circle, 2 text, 3 dimension |
| 4 | u32 | COLORREF: 0 black; 0x02E6E0B0 construction; 0x00969696 dimension |
| 8 | 3 bytes | zero |
| 11 | u32 | dash: 0 continuous, 1 dashed, 2 chain |
| 15 | u32 | start: 0 plain, 1 bullet (2 presumably arrow) |
| 19 | u32 | end: 0 plain, 2 arrow (1 presumably bullet) |
| 23 | u32 | thickness: 0 thin, 1 standard, 2 thick |
| 27 | u8 | 1 = owns a region |
| 28 | u32 | hatch when it owns a region: 0 none, 1 left, 2 right. Otherwise leftover memory |
| 32 | u32 | number of boundary elements (0 if no region) |

Then, if it owns a region, that many complete boundary elements (in these, **the type word is one higher**: 1 line, 2 arc), and only after them the owner's own data:

- **line**: x1 y1 x2 y2 (f64). Plain line = 68 bytes.
- **arc**: cx cy r, start angle, sweep (f64, radians, anticlockwise). A circle has sweep 2π. 76 bytes.
- **text**: x y (bottom left), angle (radians), height (f64), u32 length, bytes (Windows code page assumed). 72 bytes + text.
- **dimension**: u32 kind (0 linear, 1 radial, 3 angular; 2 not seen), then from offset 40 (from the element's start) f64 label x, label y, u32 length, additional text, and 144 more bytes. Those hold the geometry measured (the value 300 and radius 100 and, for angular, the arc radius and the angle π/4 are visible in them); not decoded. The number shown is not stored as text. 204 bytes + text.

A rectangle, polygon, ellipse or fitted curve is stored as separate lines. Creating a region moves the owning element to the end of the file.

## DXF (written by the program)

Only an ENTITIES section: `LINE` (layer `line-layer`), `ARC` (`arc-layer`), `CIRCLE` (`circle-layer`), codes 10/20, 11/21, 40, 50/51. Text, dimensions, hatching and line styles are absent; construction lines appear as ordinary lines. The five line-style files give byte-identical DXFs.

## Reader

`tools/tgcread.py`. On all 36 test drawings its lines, arcs and circles equal TigerCad's DXF of the same drawing. It does not decode dimension geometry. It was not run on the makers' example.
