# Home Designer drawing file (SEQ)

Text as written by BASIC `PRINT#`: fields end with CR, numbers have a leading space (or `-`) and a trailing space. Some fields are empty. Reader: `tools/hd_read.py`, run over every `.seq` in `testdata/` (text files excepted). No scale, screen ratio or view is in the file.

1. Flags: 1 = lines present, 2 = circles present (3 = both), 4 = text (from TMERG). `0` alone = empty drawing.
2. For lines, then circles, as flagged: five numbers, one per layer 1-5, each the next free index (entities on the layer + 1), then the entities, layer by layer. A line on layer 2 gives `2 2 1 1 1` with both lines following.
3. Line: x1, y1, x2, y2 in thousandths of a foot, from the lower left of the drawing, in the order the points were picked. Moving, rotating and mirroring rewrite these numbers; nothing records the operation.
4. Circle (also arc, box): x, y, radius a, radius b in thousandths of a foot; then, after an empty field, start, stop and step in thousandths of a radian, and the number of sides. Angles run anticlockwise from start to stop.
   - Box: center; a = half width x 1.414, b = half height x 1.414; start -786, stop 5497, 4 sides. The step field is 1570 in some files and 0 in others (box.seq).
   - Arc: the second picked point only fixes the circle; start and stop are the angles of the first and third.
   - Arcs are stored with step 0 and 0 sides.
   - The empty field before the angles may stand for the rotation angle (VERIFY showed 0).

Text records (seen in `testdata/text-tmerg.seq`): flags 4; five counts; then per string x, y, font (0), an empty field, height, width (thousandths of an inch: 100 = .1"), angle, the string, an empty field. Line spacing 150 (second string y = -150). The reader does not decode text.

`EXECUTIVE` (settings) is the same kind of text file: menu words, then the values.
