# tbxCAD `.TBX` drawing files

From our converter files (`../testdata`) and a look at the disk's samples OFFICE, TRAIN and BEV_GEAR. Reader: `tools/tbxread.py`; it parses all of these up to the parts marked unknown.

Plain text, CR LF, one value per line, numbers as decimal text (up to 13 digits). Sections come in a fixed order, each starting with a count.

| section | contents |
|---|---|
| version | `-2` (converter, OFFICE, TRAIN) or `-4` (BEV_GEAR) |
| lines | count, then per line 8 values: x1, y1, x2, y2, slope, intercept, attribute, layer |
| circles and arcs | count, then per entity 7 values: cx, cy, radius, start, end, attribute, layer |
| ellipses | count. Record unknown (none in any file seen) |
| Bezier curves | count (`-1` or `0` = none), then 9 values each: four x,y points (apparently in curve order) and a ninth value, 0 |
| labels | count (`-1` or `0` = none), then per label: x, y, a, b, height, text |
| rest | dimensions, hatching and view or settings values: not decoded |

- **Slope and intercept** are redundant: slope = (y2-y1)/(x2-x1), intercept = y1 - slope*x1. A vertical line has slope `40000` and intercept y1 - 40000*x1 (e.g. x = 100, y1 = 0: `-4000000`).
- **Angles** are in tenths of a degree, anticlockwise from +X. start = end = 0 is a full circle. An arc from 90 to 0 degrees is stored `900`, `3600`.
- **Attribute** = 16 x thickness (1-15) + line style (1 = solid, 2 = dashed, the order of the `Line Style` menu). Default `17`. Checked: `81` in a hand-edited drawing is drawn 5 thick, `18` dashed (`testdata/THICK`, `DASHED`); the demo's own `TBXCAD.DEF` holds `81` after thickness 5. So OFFICE's `25` would be solid style 9 or thickness 1 with a high bit: not explained.
- **Layer**: the last value of lines and arcs. Checked with hand-edited files: a line set to `3` is not drawn, and `VIEW layer status` lists layer 3 (no `V`, no `A`). `testdata/LAYER3`.
- **Label text** ends with CR LF NUL, and can hold bare CR between the lines of a multi-line label (OFFICE: `Book\rcase`, then CR LF CR LF NUL). a = 1 and b = 0 in every label seen; which is font, skew or rotation is unknown.
- **End of a converter file**: after the labels, `-1` (no dimensions, apparently) then `1 1 1 1`.
- **Version -4** ends with the same values as `TBXCAD.DEF`.
- Coordinates: Y up. At the default view 1 unit = 1 pixel of a 640x400 screen and (0,0) is at pixel (320,200).

## TBXCAD.DEF
87 bytes, same style: `17 0 0 -1 0 10 0 2 2 -1 1 11 0 12 0 1 12 20 45 0 -1` and two folder paths `\TBX\`. By matching the menus' defaults: the first value is the line attribute, `10` the grid spacing, `12` a text height, `20` and `45` the hatch spacing and angle. The others are unknown.

Values of `TBXCAD.DEF` (counted from 1) that changed after thickness 5, grid spacing 25, Snap ON and Show Grid: 1 (17 to 81), 6 (10 to 25), 4 (-1 to 0), 5 (0 to -1) and 21 (-1 to 0); which of 4, 5 and 21 is which switch is not known. Pair: `testdata/TBXCAD.DEF`, `TBXSNAP.DEF`.

## TBX_DXF.PRG (DXF to TBX)
- Reads LINE, CIRCLE, ARC, POLYLINE, TEXT and 3D faces. Screen counts: Lines, Circles, Arcs, Polylines, Strings, 3D Objects, Errors skipped, Completion (%).
- Drops layer, colour, linetype, text rotation, Z, a polyline's closed flag and the fourth side of a 3DFACE. Ignores POINT, SOLID and ELLIPSE (only these were tried; INSERT and blocks were not).
- **Loses the first TEXT of a file.** Put a throw-away TEXT first.
- **Keeps its counts between files of one run**: the next file gets empty entries (lines of zeros, circles of radius 0, blank labels). Convert one file per start.
- A file with nothing it can read (or a name that doesn't exist) gives `No entities found in source file!` and it quits.
