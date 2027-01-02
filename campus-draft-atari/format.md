# Campus Draft and ZZ-Draft drawing and plot formats

These offsets were checked against small drawings saved in the running Campus Draft and ZZ-Draft 1.0 editors in Hatari. The files supplied on the distribution disks were used as additional checks for record framing. A German and French save of the same A5 line is byte-identical in both DRA and PLT.

## Numbers and coordinates

Integers are big-endian. Geometric fields use the four-byte Motorola Fast Floating Point format. The first three bytes hold the unsigned 24-bit mantissa. Bit 7 of byte 3 is the sign and bits 0–6 of byte 3 hold the exponent biased by 64. For a nonzero mantissa, the value is `sign × mantissa × 2 ** ((byte3 & 0x7f) - 64 - 24)`. All-zero bytes represent zero. For example, `d2 00 00 48` is 210, `94 00 00 48` is 148, and `80 00 00 41` is 1. The sheet coordinates are millimetres, with x to the right and y up. The full-circle and arc test files also show how the program stores angles in degrees.

## DRA and PLT headers

Both formats start with 24 bytes. All offsets below are zero-based.

| Offset | Bytes | Meaning |
| --- | ---: | --- |
| 0 | 4 | Zero in all examined files |
| 4 | 4 | 16 in all examined files |
| 8 | 2 | 101 (`0065`) for DRA, 99 (`0063`) for PLT |
| 10 | 2 | Zero in all examined files |
| 12 | 4 | MFFP 1 in all examined files |
| 16 | 4 | Sheet width in MFFP |
| 20 | 4 | Sheet height in MFFP |

PLT proceeds directly into a flat sequence of entity records at offset 24. DRA proceeds into layer blocks, each of which begins with a 40-byte header. The next layer header follows the end of that layer's entity data. Files examined so far have no footer. Preserve unknown fields when round-tripping.

## DRA layer blocks

| Relative offset | Bytes | Meaning |
| --- | ---: | --- |
| 0 | 1 | Tag 30 (`1e`) |
| 1 | 1 | State 0 hidden, 1 visible, 2 active |
| 2 | 1 | Header length 40 (`28`) |
| 3 | 1 | Zero in examined files |
| 4 | 4 | Number of bytes of entity data following the header |
| 8 | 4 | Layer number |
| 12 | 8 | Origin of the layer on the sheet, x and y |
| 20 | 8 | Zero |
| 28 | 4 | Sheet width in layer 1, zero in layer 2 fixture |
| 32 | 4 | Sheet height in layer 1, zero in layer 2 fixture |
| 36 | 4 | Scale of the layer, 1 in examined fixtures |
| 40 | variable | Entity records |

The ordinary layer fixture saved while layer 2 was active lists visible layer 1 followed by active layer 2. The hidden-layer variant saved while layer 1 was active lists hidden layer 2 followed by active layer 1. Layer order on disk can differ from numeric order. PLT outputs visible layers including active, and drops hidden layers. The hidden-layer fixture retained both lines in DRA, but its PLT was byte-identical to the original one-line PLT.

## Entity records

The first four bytes are type, subtype, byte count including the prefix, and an attribute byte. On known plain geometry, byte 1 is 1 and the default attribute byte is `19` hex. Take the length from byte 2 to iterate. This traversed each of the eight German DRA examples, five French DRA examples, five French PLT examples and the generated fixtures without losing record alignment. Keep unknown records as raw payloads.

| Type | Bytes | Payload |
| --- | ---: | --- |
| 2 | 20 | Four MFFP words at +4, +8, +12, +16 for x1, y1, x2, y2 |
| 3 | 32 | Seven MFFP words: centre x/y (+4/+8), start point x/y (+12/+16), two zero words in simple fixtures (+20/+24), signed sweep in degrees (+28) |
| 10 | 24 | Hatch group header. A bounded sequence of stroke records follows |
| 12 | Variable, even | Text baseline position, angle, height and a NUL-terminated label |
| 13, 14, 16, 17 | Variable | Dimension text and geometry, detailed below |

A rectangle is four ordinary type-2 records, in consecutive endpoint order. A full circle is type 3 with a +360-degree sweep. A centre/start/end counterclockwise quarter-circle wrote +90 degrees. A three-point arc can write a negative sweep. The program stores the actual radius point, so the radius is its Euclidean distance to the centre. A single-layer DRA has its first entity at file offset 64. The corresponding PLT has the same entity bytes starting at file offset 24.

## Stroke attributes

`STYLES` uses the six `Linie > Art` samples from top to bottom, with pen 3. The respective attribute bytes are `19 1a 1c 1e 1d 1b`. Changing the sixth style to pen 4 yields `23`. The pen number is therefore the attribute shifted right by 3 on these plain strokes, and the low 3 bits are the line type. Top-to-bottom style codes are 1, 2, 4, 6, 5, 3. The PLT preserves the attribute bytes. In the editor the six samples display as solid, long dash, dash-dot, dash-dot-dot, short dash, and dots.

## Text and dimensions

The four `LABELS` lines are type 12, including one record per line of the multiline label. The records have the same bytes in DRA and PLT. Offsets are relative to each record. The ordinary record attribute byte is `19` in this fixture.

| Offset | Bytes | Meaning |
| --- | ---: | --- |
| +4, +8 | 4 each | Text insertion x and y in MFFP |
| +12 | 4 | Text angle in degrees, MFFP, counterclockwise |
| +16 | 4 | Height in mm, MFFP |
| +20 | 2 | Glyph slant angle candidate. 90 for Normal and 75 for Italic in LABELS |
| +22 | 2 | 0 for underline off and 1 for on in LABELS |
| +24 | Variable | NUL-terminated text, with padding to an even record length |

The four recorded angles are 0, 30, 30, 30 and the heights are 2, 8, 8, 8. The fixture uses ASCII characters from the Atari ST character set. Read the length from the entity prefix even when text terminates earlier.

`DIMS` saves the following records in addition to the two input outlines and two circular elements. Dimension records retain their types in PLT. All five have a common leading text-layout block at +4 through +23 matching type 12. The measure can be accepted or replaced in the editor, and the stored display value is a string. Further per-type fields after +24 describe leaders, lines and arcs.

| Type | Observed record length | Tool and stored label | Label offset |
| --- | ---: | --- | ---: |
| 13 | 80 | Distance across the top line, `87.7` | +74 |
| 14 | 84 | Inside angle, `90.0` | +78 |
| 16 | 72 | Full-circle dimension, `34.8` | +66 |
| 17 | 48 | Direct diameter, `34.8` | +42 |
| 17 | 48 | Direct radius, `R7.8` | +42 |

The distance has six coordinate pairs from +26, including the selected ends, their projections onto the dimension line, and the dimension-line endpoints. Type 14 has six pairs from +26 and a further MFFP at +74, near 90 degrees in this case. Type 16 has five pairs from +26. Type 17 has two pairs from +26. Values are MFFP. Treat detailed meanings of the unassigned coordinates and the two bytes at +24 as open.

## Hatch storage and contour layer

`HATCH.DRA` begins with a hidden layer numbered 0 (status `Aus:S` in the editor), followed by active layer 1. Layer 0 stores the eight rectangle edges copied into the working contour, 160 bytes after its 40-byte header. `HATCLR.DRA` was saved after clearing the contour. It has the same record bytes on layer 1 and omits layer 0. Layer 1 holds the original edges, then one type-10 record of 24 bytes and its 35 ordinary type-2 hatch strokes. The type-10 header has a big-endian 32-bit byte count at +4 (700 = 35 × 20) for the following stroke records. Its four MFFP words at +8 through +23 match the low x, low y, high x, high y of the generated hatch strokes. A sequential reader can preserve the marker and strokes, or group exactly the indicated payload length for entity-aware handling. `HATCH.PLT` has the eight original edges and 35 strokes without the type-10 header or working contour.

## Symbol library (SYM)

The tested library created in ZZ-Draft starts empty at zero bytes. After defining variable symbol `ELBOW`, it contains a single 64-byte symbol header followed by its 40 bytes of records. The German distribution library `DEMO.SYM` starts its first entry with the same framing and uses 64-byte headers for consecutive entries. Each entry takes its own byte count at +6 to advance.

| Offset | Bytes | Meaning in MARKS.SYM |
| --- | ---: | --- |
| +0 | 1 | 1 for the variable ELBOW entry and 2 for the example entry named BOULON FIXE. Deleting ELBOW changed only this byte to 255. The French shipped library also has removed entries marked 254 |
| +1 | 1 | 64, header size |
| +2 | 4 | MFFP 1 |
| +6 | 4 | Big-endian byte count of entity records following the header |
| +10 through +25 | 16 | Four MFFP values for the selected bounding rectangle, x-left, y-top, x-right, y-bottom |
| +26 through +41 | 16 | Four MFFP values for the two reference points, x/y then x/y |
| +42 through +49 | 8 | Zero in the test entry |
| +50 through +61 | 12 | Symbol name followed by NUL padding |
| +62 through +63 | 2 | Zero in this entry, unresolved |
| +64 | variable | Entity records in ordinary record framing |

The stored geometry in this entry has its original sheet coordinates. The editor maps the two source references to the two new points when recalling a variable symbol. The two placed copies in `MARKS.DRA` and `MARKS.PLT` are expanded into ordinary segment records. The drawing opens independently of the source library and retains the three pairs of lines, including the original model.

Activating a working copy of the supplied French `EXEMPLE.SYM` removed its ten entries flagged 254 or 255. It changed from 23,282 to 10,610 bytes and retained the original order of the nine active entries, whose flags are 1 and 2. Traverse all entries by their byte counts even when omitting removed ones from an application-facing list.

## What the one-of-each set added (`../testdata/fine/`, January 2027)

The reader was run over 89 DRA/PLT pairs and 6 libraries and compared with the typed numbers.

- **Type 17 is both radius and diameter.** Record byte +25 says which: 0 radius, 1 diameter
  (`DIMRAD`, `DIMDIAM`; the same in `../testdata/DIMS.DRA`). Type 13, 14 and 16 records have 01 01 at +24, +25.
- **Dimensions** are written with attribute `11` (pen 2, solid) whatever the current pen is set to by default (3).
- **Text** is in the Atari ST character set: as code page 437 for ä ö ü Ä Ö Ü (`84 94 81 8E 99 9A`), but § is `DD`
  (ß is `9E` in that set; not drawn here). Slant +20 is 90 upright, 75 italic. The input field holds 40 characters.
  Multi-line input writes one type-12 record per line; at height 5 the lines are 9 mm apart.
- **Hatch with no strokes** (`HATEMPTY`): a type-10 record with byte count 0 whose bounds are (0,0) and
  (2097152, 2097152) (`f42400 55`). Readers must not take those bounds into the drawing's extent.
- **Layers:** states 0 hidden, 1 visible, 2 active confirmed; an empty layer is written with length 0 (`LAYER2`).
  Layer 1's header holds the sheet size at +28, +32.
- **Erased objects leave no record** (`ERASED` is byte-identical to `LINE`).
- **Units** are not in the file: coordinates are always millimetres from the sheet's corner. Each layer's header has its origin and scale, and a measured size is the place on the sheet, less the origin, divided by the scale.
- **Empty drawing:** Datei > Sichern als does nothing; Plotdatei writes the 24-byte header alone (`EMPTY.PLT`).
- **Libraries:** deleting a symbol changes the entry's first byte to 255 and nothing else (`SYMTWO` to `SYMDEL`);
  the next activation rewrites the file without it (`SYMPACK`, byte-identical in length to `SYMONE`).
  The four values at +10 are the two corners of the frame as clicked; the references at +26 are exact when typed.
