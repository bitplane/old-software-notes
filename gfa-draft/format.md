# Native files in GFA-DRAFT plus 3.13

These findings apply to the English Atari ST build on the archived 800 KiB disk, also released on ST Format cover disk 34B. The numbered specimens were produced by GFA-DRAFT plus itself. The Python reader uses their observed structure and has no third-party dependencies.

## Files to keep together

The binary files with a three-digit extension hold level geometry. The normal first file is **.000**. On the supplied **DIGGER** example the files begin with **.001** and continue as **.002** and **.003**. The same-stem **.INF** sidecar is plain text with DOS newlines. It contains a fixed-looking date marker, file picker states, paths and individual numeric settings. The observed first line is **DATE:190988**, also present in new saves. Preserve original line order, leading spaces and empty lines. The test files include generic Atari drive and directory strings from the running program.

The drawing geometry can be read from a numbered file without the INF. For faithful reproduction in the application keep the sidecar and all numbered files. A single **.SYM** file is a separate reusable symbol, with its own record layout described below. The **.MAC** command language is text, and there is no binary level header in a macro.

**.PLT**, **.PRN** and **.GEM** are output streams. The HP 7475 **.PLT** uses ASCII HPGL commands preceded by ESC device controls. The Epson **.PRN** specimen uses ESC A to set the line-feed pitch and ESC K for eight-bit column graphics. Its graphic block lengths are little-endian. The GDOS **.GEM** has little-endian VDI records, a 24-word header beginning with 0xffff and version 101, four opcode-6 polylines, and an 0xffff end marker. These encodings have different coordinate scales or raster pitches from the numbered drawing files.

## Level records

The file has six-byte records made of three **big-endian 16-bit words**. Numbered drawings start with a record of **0x0060**, followed by two equal word counts. These counts include the header itself and agree with the number of six-byte records in the tested files. The first two bytes alone are a weak signature. The duplicate counts and the record alignment are stronger checks. The six-byte empty fixture is **0060 0001 0001**. There is no separate end marker on the simple line files.

| First word | Subsequent words | Observed interpretation |
| --- | --- | --- |
| 0x0060 at offset 0 | Record count twice | Numbered-file header |
| 0x0001, or 0x0011 in many bundled lines | X, Y | Move the current pen position. The low nibble is 1. |
| 0x0013, 0x0023 and others ending in 3 | X, Y | Draw from previous pen position to this point and make it current. |
| 0x0004 inside a level | Two raw metadata words | Open a group. Seen around the circle specimen. |
| 0x0000 | Two raw metadata words | Close the group. |
| Any other even code | Glyph placement X, Y | For the observed ASCII glyphs, the low byte is twice the character code. Preserve the high byte. |
| 0x0008 | 0, 0 | The mark for the start of a text, character code 4. |

The coordinate unit at the tested 1:1 metric setting is **48 integer counts per millimetre**. X increases rightwards and Y upwards. **LINE** starts at raw (1920, 1920) and ends at (4800, 2880), corresponding to (40,40) → (100,60) mm. **ENDUP** changes only the last word from **0x0b40** to **0x0f00**, for Y = 80 mm. Screen pixels are a different scale. The reader exposes both unsigned words and their metric interpretation. Scaled and non-metric input modes and the signedness of out-of-board coordinates were not established.

The 0.30 mm and 0.60 mm tests use identical geometry. In **THICK** the draw word changes from **0x0013** to **0x0023**. Bits 4–7 therefore encode these two pen widths as counts of 0.30 mm. The reader keeps all upper attribute bits without assuming a line type or colour table for them.

**RING** contains the opening group (0x0004, 512, 0), a centre mark at (3360, 3600), a move to the rightmost point, 36 successive draw records and a close record. It has 41 records including the header. Its source was the native command **CI 25**, so the curve is represented by chords. The group metadata may distinguish it from other grouped linework. There is no fitted arc or parametric circle in the reader output. The first byte of a group says what it is: 1 lines of a hatching or dimension, 2 circle or arc, 3 ellipse, 4 figure of a dimension, 5 entry, 6 rectangle, 13 curve, anything else a symbol.

**LABEL** starts with an 0x0008 record and then six one-character records. X advances independently for each glyph, and their Y positions share the baseline. The space is represented by additional advance in this file. The reader does not join glyphs into a string, because text spacing, orientation and attribution need further evidence. The 0xC238 record at the centre of **RING** also follows the glyph-shaped encoding but has character code 28, which is the mark for the middle of a circle. The reader exposes the code and leaves it uninterpreted.

A letter is bits: 0-8 twice the character, 9 second (bold) set, 10-11 turn (1 is 270 degrees, 2 180, 3 90), 12 mirrored, 13-15 size. Line types (bits 2-3): 1 long dashes, 2 short, 3 dash-dot, where 1.5E and 2.0 have 1 short and 2 long. The program opens our files with 21000 records, which is past the 64 KB that the manual gives. It converts drawings of 1.5E and 2.0 when it opens them; 1.5E converts those of 2.0 and puts those of 3.13 in the wrong place; 2.0 converts nothing.

## Symbol stream

**RECT2.SYM** begins with an 0x0004 record; the following four bytes contain the first part of its name. A 0x0000 record closes the symbol and its four payload bytes carry the rest of the stored name. For this specimen those bytes together read **RECT2.SY**. Interior six-byte move/draw records follow the same convention as the level stream. Their coordinates are relative to the lower-left corner of the capture window. The rectangle is 80×45 mm and is offset from that corner by (11.5, 9.5) mm. Shipped symbol files may be padded to a sector boundary; the reader retains bytes after the outer closing record in hex and stops interpreting records there.

## Reader

```sh
python3 read_gfa_draft.py testdata/LINE.000
python3 read_gfa_draft.py testdata/RECT2.SYM
python3 read_gfa_draft.py --family testdata/LINE.000
```

For each file the JSON includes raw record words and offsets, decoded move/draw coordinates, the segment attributes and recognized glyphs. It preserves unclassified records. It clears the previous pen at unknown records so it does not join two paths across an unparsed operation. The symbol reader tracks nested groups. The family option inspects numeric siblings by stem; it does not interpret layer visibility or paths in the INF. This is a native-geometry inspection tool. It does not reconstruct the application’s fonts, hatches, constraints or rendering for every opcode.
