# Giga-CAD 1.0 (C64) files

## Object `ob.NAME` (SEQ). Reader: `tools/obread.py`
From `listing 3`/`listing 2` (`print#2,d / v / k`, then a machine routine, then the names), the 64'er article and our
own files in `../testdata/`.

1. Three numbers as text, each space, digits, space, CR (BASIC `PRINT#`): d = surface entries (surfaces + 1),
   v = points, k = macro names.
2. d entries of 3 bytes: index of the surface's first point (uint16 LE), flag. Flag bits 6-7 = connection rule
   (Verbindungsvorschrift 0-2, from the 64'er article), bits 0-5 = macro number. Entry 0 is a dummy (0 0 0).
3. v+1 points of 6 bytes, point 0 a dummy (six zero bytes). Each coordinate is **uint16 LE, offset binary, in tenths**:
   **value = (u - 32768) / 10**. So 0 = `00 80`, +30 = `2c 81`, +31 = `36 81`, -30 = `d4 7e`. Range -3276.8..3276.7.
4. k macro names in upper case, each CR-ended (`PYR` CR in `ob.pyramid`). With k = 0 our files have 13 bytes 0xBF and
   a CR here: meaning unknown (the reader ignores it).

Settled with `pair1`/`pair2` (one corner one unit lower): exactly one byte differs, `2c` -> `36`, at offset 40.

**Difference from GIGA-CAD Plus** (`programs/giga-cad-plus/new/notes/format.md`): same container (three text numbers,
3-byte entries, 6-byte points, names), but Plus holds **signed int16 LE in 1/16 units** (+30 = `e0 01`, -30 = `20 fe`),
this version **unsigned offset-32768 in 1/10 units**. A reader for one gives garbage for the other. Plus's
`giga.converter` takes these old files (book).

Axes (a, b, c): a = depth (toward the viewer is positive, as Plus's book says of its x: key `4` with a positive value
*lowers* a, and in the side view the surface goes left), b = right, c = **down** (screen up is negative). A corner drawn
at screen pixel (x, y) in Flaeche is a = 0, b = x-160, c = y-100. In Rotation the axis is the screen line y = 180:
radius = 180 - y, c = x - 160. Outlines are not repeated at the end. `+` then `*` gives original, copy, then one
surface per edge, as 6 separate 4-point surfaces for a cube (shared corners stored again).
Transforms (checked against `cube`/`cuberot`) are applied to the stored coordinates about the origin and rounded:
key 2 by t: a' = a cos t - b sin t, b' = a sin t + b cos t; key 1 by t: b' = b cos t + c sin t, c' = -b sin t + c cos t.
Rules 1, 2 and more than one macro have not been checked against a file of ours.

Checked later with `ob.w4`: a macro gives header k = 1, the name (`WUERFEL` CR) after the points, macro number 1 in
the flag bytes of its surfaces; a surface made afterwards has macro 0; a 3-corner surface drawn with Zeichnen is
stored like any other. `ma.teilfel`: `" 0 " CR`, `TEILFEL` CR, then per surface 2 bytes (0x00 and the number of
points, 4) followed by the points (6 bytes each, same coding), a final CR (5 surfaces = 143 bytes).
Film frames `fi.NAME n`: PRG, load address $2000, 1920 bytes (160 x 96, C64 cell order). `pi.`: 8192 bytes at $2000.

## Other files (not analysed further)
- `ma.NAME` SEQ (source): number, CR; macro name, CR; binary surfaces and points.
- `pi.NAME` PRG: the disk's `pi.bohrinsel` is 8195 bytes, load address $2000.
- `hv.NAME 1-4`, `hz.NAME 1-10`, `fi.NAME 1-24` PRG; `cad.printer.data` SEQ (200 bytes); `cad.main.datas` swap file.
