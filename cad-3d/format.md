# CAD-3D 1.0 files: what the fine set added

The layout is in the README of `testdata/`, and it held for all 48 drawings in `testdata/fine/`. `c3d.py` reads them, `ani.py` reads the animations, and `check_fine.py FOLDER` compares both with the typed numbers.

## .3d

- 34 bytes of header, then the objects. No end mark. Size: 34 + for each object 9 + 2 + 12 x points + 2 + 8 x triangles. A box is 239 bytes.
- Header bytes 4 to 9 say whether lights A, B, C are on, 10 to 15 their strength. "Off" and "strength 0" are stored apart: `box-lights-off` and `box-light-a0` differ from `box` at offset 4-5 and 10-11.
- Ambient light, way of drawing and camera aren't stored: `box-view-changed` is byte for byte `box`.
- Shade and colour are the last byte of every triangle: 7 in `box`, 4 in `box-shade4`, 14 in `box-colour2`.
- Deleted objects are gone from the file. Save group writes only the chosen ones. `two-boxes-deleted` and `two-boxes-save-group` hold just the first box.
- Merge puts the new objects after the old ones. Names are unique: after a clash the program asks for a new one. It also refuses an empty name.
- An empty drawing can't be saved: File > Save all does nothing.
- A drawing can have an object with 50 points stretched in 1 slice (`extrude-50points`), a stretch of 50 slices (`box-50segments`) or a spin of 48 pieces (`spin-48segments`), which is the most. A spin has at least 3.
- Points on the axis of a spin are stored once: spun points = (outline points off the axis) x pieces + points on the axis.
- A stretch with s slices has (s+1) x points, and 2 x points x s + 2 x (points - 2) triangles.

## .ani

- Offset 0, 16 bits: screen (0 colour, 2 black and white). Offset 2: way of drawing (0 wires, 1 hidden, 2 solid, 3 outlined). Offset 4: 16 colours. Offset 36: pictures, each a zero byte and its triangles. FF ends the file.
- A triangle is the byte 3, a byte (sides in the high half, colour in the low), then 16-bit numbers: **8 of them with wires (18 bytes in all)**, 10 otherwise (22 bytes). The older `notes/tools/ani.py` reads only the 22-byte kind and loses its place in a wire animation. `new/notes/ani.py` reads all eight that we have.
- Modes > All lines or Edges isn't stored. The sides of each triangle are there, and the player chooses (Options > Edges only or All lines).
- Points can differ by one dot between two recordings of the same view.
