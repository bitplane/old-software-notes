# DESI-III format: additions

Adds to `notes/format.md`. Drawings: `new/testdata/`. Offsets in the header count from the start of its first record (file offset 180); offsets in an object count from the start of its record.

## Findings

Each was checked with `notes/tools/desi_din.py` and a byte comparison of our own files. The reader read every `.DIN` without failing.

Settled by pairs (object bytes that differ, leaving out the links at 4 to 11 and the box at 154):

| Pair | Differs at | Meaning |
|---|---|---|
| BASE, DASH | 20 | line pattern, 1 and 2 |
| BASE, WIDTH7 | 18 | width, 3 and 7 |
| BASE, ACT7 | 12 | layer bit, 1 and 7. Header 78 (active) and 90 (used) are 0x40 in ACT7 |
| RECT, HATCH1 | 34 to 41 | hatching: 45 degrees, mode 0 (i16 45), width 1, distance f32 1.0 |
| TEXT3, TEXT5 | 22, 24 | text colour and size, both 3 and both 5. Only the size was chosen: the colour followed it |
| CIRCLE, ARC | the sweep at 54 | 2 pi and pi/2 |
| DIMROM, DIMOBL | 32 | font, 0 roman and 1 oblique |

Other facts:

- **Header 2132 isn't the number of the active layer.** ACT7 has layer 7 active and 2132 is 1. (The older notes guessed it was.)
- **Header 168, 172** is filled in a drawing that was never reopened, so it isn't only "last opened". In BASE (made 19:17:57, 11 seconds spent) it is 19:18:08, which is when the drawing was left. The same sum holds for the other drawings made in one sitting, except DIMDIA, where it is 40 seconds short.
- **Header 166, 126, 146:** 0 in the drawings made in one sitting. In BASE2 (reopened once and changed) 166 is 1, 126 the date and 146 the time 19:31:27. One pair only.
- **Deleting** leaves no record: ERASE has one object and header count 1. So still no example of a layer mask of 0.
- **Dimension bit 9 isn't the font:** it is set in DIMROM and DIMOBL alike. The font of a dimension is offset 32, as for texts.
- **Coordinate series** (COORD3, three dimensions): bit 23 of the settings is set on the third only, not the second as guessed before. Bit 26 (extension lines, 2 and 3) differs there too.
- **A text at a free angle** (ANGLE45, two points): f32 at 28 is 0.7854 (pi/4). Offset 32 is 0 (roman).
- **Multiple lines** (MULT) are three ordinary lines, the middle one first (width 3, y 100), then y 105 and 95 (width 2). Nothing in the records ties them together.
- **Diameter dimension** (DIMDIA): kind 14, text `φ60`, direction 3 (along the points), P2 and P3 on the circle.
- **Units** (FEET): header 58, the length of a unit, is 304.8; the typed line 1,1 to 1.5,1 is stored as (304.79998779296875, 304.79998779296875) to (457.1999816894531, 304.79998779296875), in mm.
- **Project name, header 2138:** `0Learn` in drawings made in the database with the samples, 16 blanks in those made in an empty one. DIMANG45, made later in a copy of the database with the samples, has 16 blanks too, so the database alone doesn't decide it. The name at 10 is `mpt=...` in both.

- **Units line checked against FEET.DIN:** `notes/format.md` says header 58 is the length of a unit in mm, and a typed position is stored as origin + typed x unit x scale. FEET agrees: 58 is 304.8, scale 1, origin 0, and 1 and 1.5 feet are stored as 304.8 and 457.2. No change needed. There is no FEET.ASC to compare.
- **Angle dimension** (DIMANG45, text export): record `17 'DMAN'`, points 50,50 and 148.489,50 and 119.642,119.642, text `45°`.
- **The project name at 2138 isn't what Import shows as Class:** the field is empty for BASE and ERASE, which have 0Learn there, and Import refuses them.

## Still without a drawing

Text attributes and their export, macro export, a symbol inside a symbol, export with and without symbols, radius dimension, area dimension, diameter+, boxed text, text colour chosen apart from the size, other sheet sizes, handles, the dimension texts of SPECIAL_LINES, the last-plotted fields.
