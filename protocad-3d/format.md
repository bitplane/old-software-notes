# ProtoCAD 3D 2.0 drawing (.PCF): additions

## What had no drawing before (list made before drawing, from testdata/README.md, features.md and format.md)

Open questions:
- Record 16: unit codes 2 (m) and 4 (feet); decimals 0 and 3; the u16 100 and the one near 10125; origin on screen; view numbers other than 0, 2 and 5.
- Record 32: what switches 2, 4, 6, 7 are (only ortho 1, snap, grid and attach were changed).
- Record 48: never seen. Record 64: only "byte 4 is probably ambient".
- Records 80, 97, 112: zoom and pan; colour, name, hidden, protected one at a time; text setup one at a time.
- Text (27): only the third of its three reals was ever used. Text placed in other views, text rotated.
- Triangle (29): u16 always 0. Patch with a count of 3. Arc with a typed end (four equal points).
- Xtract, PCF was never run: is its file like a saved one?

Kinds of object with no drawing of their own, or none: each drawing and solid alone; what the VALUE, 3DV, HPGL
and DXF imports make; Explode, Join, Bind, Group, Fragment, Normal, Scale, Rotate, Mirror, Layer Move as pairs.

Settings: colour, layer name, hidden, protected, current layer, units, decimals, each switch, lighting, shading.

## What the pairs settle

Made with ProtoCAD 3D 2.0 (Trius, 1994), unregistered. Offsets are from the start of a file with no objects before them: all the settings have a fixed length, and the first object starts at 1231 (record 112 is at 1200). `tools/pcf.py` reads all of this. "r16+8" means byte 8 of the data of record 16. The drawings are in `../testdata/`.

### Settings that are saved

| Offset | Where | What | Shown by |
|---|---|---|---|
| 14 | record 0, `C8 00` | 200 in every file. Guess: version 2.00 | |
| 24, 26, 28 | r16+0, +2, +4 | view panel R, Y, T in tenths of a degree | camr, camy, camt |
| 32 | r16+8 | unit: 1 mm, 2 m, 3 inch, 4 feet. No coordinate changes | unm, uin, uft |
| 34 | r16+10 | decimals shown, 0 to 3 | fix0, fix3 |
| 36 | r16+12 | light x, y, z, i16. Lighting, Invert has no flag of its own: it negates the three | lightx, linv |
| 42 | r16+18 | **zoom of the current view**, a 6-byte real, pixels per stored unit. Same as in that view's record 80. New: not noise | vright, zhalf |
| 60, 64, 68, 72 | r16+36 to +48 | grid x, y, snap x, y (i32, thousandths). Grid x and snap x are also at r17+0 and r17+12 | gridx, snapx |
| 76, 78, 80 | r16+52, +54, +56 | screen origin x, y (i16) and the view number, of the current view | views, zpan |
| 134 | r17+48 | last position used, three i32 | |
| 146 | r17+60 | lens angle V, real | camv |
| 152 | r17+66 | distance D, thousandths | camd |
| 160 | r32+0 | ortho (F8) | onortho |
| 161 | r32+1 | snap (F9) | onsnap |
| 163 | r32+3 | grid (F6) | ongrid |
| 165 | r32+5 | attach (F10) | onatt |
| 172 | r64+0 | facets: 1 solid, 2 black, 3 dithered, 4 half tone, 5 wire only, 6 uni-side | fsolid, fblack, fhalf, fwire, funi |
| 174 | r64+2 | edges: 0 color, 1 white, 2 black, 3 none | edgec, edgew, edgeb |
| 176 | r64+4 | ambient light in percent (confirmed) | amb50 |
| 188 | r64+16 | 0, and 1 once the drawing has been shaded (in mode E or A) | shaded, shadeda |
| 340 | r97 of layer 1, +3 | layer name, 12 bytes after a length byte | lname |
| 359 | r97+19 | the blue part of the colour (red +15, green +17, u16 each) | lcolor |
| 361 | r97+21 | visible, 1 yes | lhide |
| 362 | r97+22 | protected, 1 yes | lprot |
| 1204 | r112+0 | current layer, 1 to 32. **Written but not read back**: File, Load keeps the layer that was current in the program | cur2, cur32 |
| 1207, 1211 | r112+3, +7 | text height, width (i32, thousandths) | txth, txtw |
| 1221 | r112+17 | text angle in radians, real | txta |

Record 80, one for each view number 0 to 8 (16 bytes each with the header, the first at 192): u16 number, i16 origin x, y, real zoom. Numbers: **0 iso, 2 front, 3 right, 4 top, 5 perspective, 6 back, 7 left, 8 under**. View 1 never changed. Typing in the view panel's fields also refits the view, so the cam* files differ from `base` in origin and zoom too.

### Not saved

Comparing with `base` showed no change at all after: position readout off (F2), iso cursor (F7), pick or window choosing (F4), Option, Toggle: Vertex, Edge Clip and Auto Ctr, Option, Attach: Middle, Option, Axis. So switches 2, 4, 6 and 7 of record 32 are still unknown. 4 and 7 are always 1. Record 48 is still not seen.

### Objects

- **Text (27): the three reals are turns about X, Y and Z**, in radians, in that order. Earlier only the third was seen. Text typed in the top view has x = -90 degrees, in the right view y = +90 degrees (`txttop`, `txtrgt`). Edit, Rotate by 30 about one axis sets that real (`txtrotx`, `y`, `z`).
- **Text typed in the back view (`txtback`) gets rubbish**, not y = 180 degrees: the first real is 0, the second about 0.002 rad, and the third is the six ASCII bytes `Comple` (read as a real, about 1e-19). The memory seems never to have been set. A reader should not trust the angles of such a text.
- **Type 29 is a face with 3 or 4 corners**, not only a triangle: a DXF 3DFACE comes in as a type 29 with 4 positions (`idxf`, body 51 bytes: layer, u16 0, 4 x 12). A Wavefront triangle has 3 (`iwave`). The u16 was 0 in both.
- **Box, circle, spline, etc. in other views** lie in that view's plane: `boxtop` and `circtop` in XZ, `circrgt` in YZ.
- **An arc whose end is typed** is type 14 with four equal positions (`arctyped`): confirmed. An arc made by mouse has a point about every 11 degrees (`arc`).
- **A patch with three edges** is type 26 with a count of 3 and three objects after it (`patch3`): confirmed.
- **Normal** writes a face's positions in the reverse order (`boxnorm`). Explode gives type 1 lines. Fragment on a group gives back the objects (`frag` against `group`). Join gives an open type 14.
- **Imports:** VALUE gives one open type 2. HPGL a type 2 (4000 plotter units came in as 400). 3DV type 1 lines. DXF: LINE as type 1, 3DFACE as type 29, CIRCLE as type 14 of 37 points. The input files are beside the drawings. What the DXF and 3DV imports did to the numbers is described in `../testdata/README.md`.

### Still open

- Records 0 (only ever `C8 00`), 48 (never seen), 32 switches 2, 4, 6, 7, r16+6 (100) and r16+24 to +35.
- File, Xtract, PCF: we didn't get a file out of it. It asks for objects, then a reference point, then (it seems) a file name.
- What the 3DV and DXF imports do to the numbers (`i3dv`, the LINE in `idxf`).

Eight of the drawings (txttop, idxf, patch3, arctyped, bind, txtback, rev360, boxlmove), saved again after a restart, came out byte for byte the same.

## Closed splines

A spline (type 17) whose last point is its first goes all the way around without a corner; `splclose` shows it.
