# GFA-DRAFT plus 1.5E files

Reader: `tools/read_gfa15.py FILE...` (JSON). The 3.13 layout (programs/gfa-draft/new/format.md) is close but differs as below.

- `.000`: big-endian 16-bit words in 6-byte records, padded to a multiple of 512. Header `0040 n n` (3.13: `0060`); n counts records including the header. Bytes after record n are left over and mean nothing.
- Point record `code x y`: low nibble 1 move, 3 draw; 5 / 7 the same for dashed (line style 2); bits 4-7 width in 0.3 mm steps. Coordinates: (value - 0x8440) / 48 mm at input scale 1:1 (3.13 test files use zero origin). Other scales, inches, and negative positions not examined.
- `0004 ? ?` opens a group, `0000 ? ?` closes it. Circle: `0004 0224 2020`, mark `0038 cx cy`, move, 36 draws, `0000 2020 2020`. Arcs have no parameters, only chords.
- Text: one record per character, low byte = 2 x ASCII, bits 13-15 size index (1.25, 1.75, 2.5, 3.5, 5, 7, 10, 14). `28` low byte trails `CP` text. TYPED text has no record for the space. Words with bit 8 set (`21d8`, seen once) not decoded.
- `.SYM`: starts `0004`; points relative to the window's lower-left corner (48 per mm); name in the 0004 and 0000 payloads; junk after the closing record. Loaded into a level it appears as the same named group.
- `.INF`: CRLF text: selector paths, then numeric presets. `.BAK`: previous version of a level. `GFADRAFT.$$$`: work file.
- Width digit 0 (`0001` move, `0003` draw): a construction line (Options > Construction lines); Join lines left such records too.
- Perpendicular and Angle to a line leave ordinary move/draw pairs. Ellipse segment: mark `0038` at the centre, then chords, no group.
- Entries: each placed label is a group `0004 0520 2020` ... `0000`, glyph records followed by a `28` record per line of text. Text typed into `invisible:` was not in the file (one try).
- Levels are separate files; drawing while levels are shown adds to level 1's file only.
