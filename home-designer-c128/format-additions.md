# Home Designer drawing file (SEQ)

Text as written by BASIC `PRINT#`: every field ends with CR (0x0D), numbers have a leading space (or `-`) and a trailing space. Some fields are empty. Reader: `tools/hd_read.py`; `tools/hd_check.py ../testdata/fine` compares the set with the typed numbers. No name, scale, screen ratio or view is in the file.

1. Field 0, flags: 1 = lines, 2 = circles, 4 = text; added together. `0` alone (4 bytes) = empty drawing.
2. Then one section for each flag, in that order: five fields, one per layer 1-5, each entities on the layer + 1; one empty field; the entities, layer by layer. A flag can be set with all five counts 1 (a zero-length line: `1,1,1,1,1,1` and nothing after).
3. Line: x1, y1, x2, y2 in thousandths of a foot from the lower left of the drawing. The ends are stored with the smaller x first (vertical lines: lower end first), whatever order they were picked in. Seen in `three-pairs`, `line-topfirst`, `len3-left`, `len3-down`.
4. Circle (also arc, box): x, y, radius a, radius b, empty field, start, stop, rotation, sides, empty field. Angles in thousandths of a radian, anticlockwise.
   - Box: centre; a = half width x 1.414, b = half height x 1.414; start -786, stop 5497, sides 4. A box taller than wide is stored with a = half height x 1.414, b = half width x 1.414 and rotation 1570.
   - The third number after the empty field is the rotation (45 degrees = 785, 30 = 523, 90 = 1570). It was earlier read as a "step".
   - `ROT` of a box changes the rotation (and centre); `ROT` of an arc changes start and stop and leaves rotation 0. `MIR` rewrites start and stop (mirrored box: 3927, 10210).
   - Arc: sides 0, a = b. Start is within one turn; stop is larger than start and may pass 6283 (`mixed`: 6282, 9425). The second picked point only fixes the circle.
   - `SEL CIR` (number of sides for drawing) is not stored.
5. Text: x, y, font (0), empty field, height, width (thousandths of an inch: 100 = .1"), angle, the string, empty field. The string is raw PETSCII, leading spaces kept, graphic characters as their codes. `TMERG` starts at x = 0, y = 0 and goes down 150 a line (1.5 x the height; its blank-line marker, a line of two CHR$(175), adds another 150). The unit of text x, y has not been checked against the screen. A text file loaded with `LOA` and saved with `FIL` is byte for byte the same.
6. Coordinates of lines stay within the drawing, 0 to 22 ft by 0 to 16 ft: a longer line is cut off, a line moved partly outside is cut off at the edge, and a move that would put it wholly outside left the file unchanged. Circle centres may lie outside (`arc-flat`: y = -27953).
7. Not stored: hidden layers (`EXC`) and the active layer: the files were byte for byte the same. `NEW LAY n` removes the layer's entities from the file.

`EXECUTIVE` (settings) is the same kind of text file: menu words, then the values.
