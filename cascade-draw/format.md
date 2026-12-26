# Cascade DRAW DWG

This is the binary drawing format written by the 1990 DOS build of Cascade DRAW. The source is the [archived disc](https://discmaster.textfiles.com/browse/10958), which contains `programs/cad_gen/cascade.zip`. The 212,206-byte ZIP has SHA-256 `23d9ef05254611821ecdf5f3f077e98a7725468b2f457f5adce9a68e706487c3`. The ZIP lists `CASSTART.EXE` dated 9 April 1990. The supplied operations manual gives 4 April 1990 as its revision date. The running program shows copyright 1990. No separate version number was seen.

Offsets below are hexadecimal. All numbers tested are little-endian. Sheet settings include IEEE binary32 values. Geometry is signed 32-bit fixed point. Treat the stored integer as the original value. At the default size and scale there are about 381,300.4 steps per inch. X increases right and Y up. `LINE`, `LINEX` and `POLY` show this, including a signed negative origin and a half-inch change. Typed positions are measured from the middle of a new sheet.

## File and settings

There is no text magic at byte zero. A candidate has 512-byte blocks, a plausible object-area length at 001C and the object-area prefix `02 00 60 00` at 1000 in every file inspected. Check all three and then validate the record stream. The extension alone is ambiguous.

| File offset | Observation |
| --- | --- |
| 001C | Unsigned 16-bit used length, measured from 1000. In EMPTY it is 0058. In LINE it is 0092. |
| 0020 | Sheet unit code. 1 for inches (LINE), 5 for millimetres (METRIC) and 6 for centimetres (CUSTOM). |
| 004E | binary32 drawing scale. 1.0 in LINE and 0.5 in SCALE. |
| 006A, 006E | binary32 paper X and Y of the most recent typed pick. LINE and LINEX differ here in X. SCALE stores 4.0 and 2.5 after the typed point (8,5). |
| 0076 | binary32 sheet width. Standard sheet is 17 × 11 inches. |
| 0052 | binary32 sheet height. |
| 00EE–00F5 | Time bytes through 00F1, then day byte, month byte and 16-bit year. The fixed-date fixtures have day 1, month 1 and year 1990. Time appears to be minute, hour, second and a zero byte. |
| 00FA | Length plus 15 spaces after a blank logon. The manual says the logon name is recorded by DRAW. |
| 01D0 | Length-prefixed DOS file name, with redundant copy at 0464. Read only the declared length. Early saves contained a prior file name or input prompt beyond it. |
| 0202 | 32-bit RAMBUFF capacity in bytes. 6000 in fixtures, larger in some supplied files. |
| 0206–0305 | 256 level visibility bytes. Level 7 is 1 in LEVEL and 0 in HIDELVL. Both have the same line on level 7. |
| 0400–09FF | Includes configuration fields and the keyboard table. Their exact layout has not been worked out. |
| 0A00–0FFF | A second work area. For the 6000-byte setup it duplicates the first 1536 bytes at 1000. Three supplied files made with larger RAMBUFF values show different bytes here. Use the header and geometry beginning at 1000. |
| 1000 | 88-byte prefix before the first object. Includes its own sheet extents and drawing defaults. Exact roles of the other prefix fields are open. |
| 1058 | First object, if any. There are no objects if 001C equals 0058. |

Record order is creation order in the tested multi-object drawings. Editing can add replacement records and retain deleted ones. Stop at `0x1000 + read_u16(0x001c)`. The remaining allocation is padding and can contain old drawing bytes after Pack. The complete files seen are 6144, 8192 or 10240 bytes, with the physical end at the next multiple of 2048 bytes at or after the logical end. THREE crosses that boundary with a used length of 080E and a file length of 8192. The seven supplied samples stayed private.

The paper tick factor also fits METRIC. The metric sheet is 42 × 29.7 in the header's paper units, and its typed 8 mm endpoint is 0.8 cm on the paper. SCALE halves the geometry's tick values at the same sheet size. To recover typed distances, divide the tick distance by about 381,300.4 and then by drawing scale. Multiply by 10 for unit code 5. CUSTOM uses centimetres at half scale on an 18 × 12 cm sheet, with a typed 3 cm endpoint represented by 1.5 cm of paper distance. Coordinate rounding is about one tick per conversion.

The ordinary program saved uninitialized RAMBUFF bytes after the logical end. Some sequences in that space exactly matched the resident driver's executable. Blank logon and a fresh process alone did not fix it. The fixture launcher clears RAMBUFF before CASSTART runs and gives the guest a fixed date. Each fixture starts from a cold emulator and unmodified hardware configuration. The saved file is copied as-is from the floppy.

## Objects

Offsets here are relative to the start of each record. The common part is 44 bytes. Integer points are in order X, Y.

| Offset | Field |
| --- | --- |
| 00 | Unsigned 16-bit kind. |
| 02 | Status bits. `0x08` marks membership in a group; `0x80` marks a deleted record. |
| 04 | Level number, checked with LINE and LEVEL. |
| 05 | Pen number, checked with LINE and PEN. |
| 06 | Colour index. PALETTE gives 0 white, 1 aqua, 2 magenta, 3 blue, 4 yellow, 5 green and 6 red. |
| 12, 16 | Signed 32-bit origin X and Y. For a line it is the first point, for a circle the centre and for an arc the start. |
| 1A–29 | Four signed 32-bit bounding values relative to the origin, in order minimum X, minimum Y, maximum X, maximum Y. The circle fixture has a symmetric box. |
| 2A | Depends on type. An unfilled rectangle has 0 and its filled pair has 83. Unfilled ellipses have 78 (solid) or 79 (dashed). The filled ellipse has 83. |
| 2B | Intensity. Default 3. INTENS stores 2. |

### 1. Point

45 bytes. Byte 2C is the point glyph number. POINTS puts four objects in sequence with glyphs 1 to 4 for plus, cross, star and dot.

### 2. Polyline

At 2C is a 16-bit count of following vertex entries. At 2E is the 16-bit line style. The entries start at 30. Each is a 16-bit mode followed by a relative signed 32-bit point. Mode 0 draws a segment and mode 1 moves the current point. The first current point is the record origin. LINE, LINEX and POLY have one, one and three entries. The style is 11 for solid, 12 for dash, 13 for centre and 14 for phantom. Checked with the four line pairs.

RECT uses this kind with four segments and closes by repeating the start. FILLRECT changes the byte at 2A to 83. ELLIP and HALF contain 61 and 31 entries, starting with a move. DRAW saves their line approximation. ELLDASH still has style word 11, with dash gaps encoded as vertex moves and flag 79. In GAPS the middle entry has mode 1, and the next segment starts at that hidden vertex. UNERASE restores that span to mode 0. LINEEDIT retains the original line as deleted and adds a new polyline with move and draw spans in the gapped area. Its Trim/Extend and Move Vertex examples change the vertices in place. Erase Segment sets mode 1 in place. ARROW stores two independent filled three-segment polygons. ARWENDS and ARWSTYLE show further shapes made with the same polyline record, including floating stroke and filled forms.

### 3. Circular arc

64 bytes. The word at 2C is 0000 for counterclockwise and 0101 for clockwise in the tested pair. The word at 2E is line style. At 30 is the absolute endpoint and at 38 the absolute centre, each a pair of signed 32-bit coordinates. The starting point comes from the common record. ARC and ARCCW have the same stored points and different bounds and direction words. The radius and angles can be computed from those three points.

### 4. Text

The byte at 3E counts the text bytes beginning at 3F. LABEL and LABELROT both contain the literal three-byte string `Jig`. The vectors at 2C and 30 are the signed 32-bit X and Y displacement between successive characters. The word at 34 is 0 in LABEL and 2 in FONT2, which displays the same VGA pixels in this test. Four signed 16-bit values at 36, 38, 3A and 3C are the X component of the glyph's right vector, the Y component of its up vector, and the other two components respectively. Multiply by 256 to get paper ticks. At 30 degrees, LABELROT gives right (774,447) and up (-447,774) before that multiplication. The anchor is at the common origin. TEXTSTEP shows nonzero signed Y displacements of +114,390 and −114,390 ticks. Both glyph-up vectors have a positive X displacement after the attempted change of slant from +25 to −25 degrees.

### 5. Group

In GROUP a line and a circle appear before their group. Word 02 of each member is 8 and word 0A points to the group's relative record offset. Their origins are relative to the group origin. A top-level live group has word 02 equal to zero. At 2E and 32 are binary32 values of 1.0, consistent with X and Y scale. At 36 is a zero binary32 value, with role unconfirmed. At 3A is the 16-bit member count. At 3C each of those members has a four-byte link with a zero word then a 16-bit offset measured from 1000. NESTED uses the same member link and relative origin scheme when one group contains another. NEWORIG adjusts the stored origins of the group and the members while the rendered geometry stays fixed. Group transforms and nonzero link banks remain unverified.

### 7. Circle

50 bytes. Signed 32-bit radius at 2C and 16-bit line style at 30. The CIRC fixture gives a radius of about 762,601 steps for two inches.

## Deletion, packing and backup

DELETED retains a circle with status `0x80` and a valid record length. DELGROUP marks only the group record as deleted. Its members keep their status `0x08` and parent pointers, so suppress anything reached through that group. UNNEST detaches the live members from their former parents and marks the now-obsolete group records as deleted. The outgoing links of a deleted group are historical and can point to objects that have since changed parents or become independent. Traverse active groups for rendering.

PACKED has logical length `0x92` with only the line. DELETED has logical length `0xc4` and retains the deleted circle. Both are 6144 bytes on disk. PACKED retains nonzero bytes in the allocation beyond its logical end, which the reader reports under `--strict`.

BACKUP.BDG has the same binary drawing layout as the DWG. It was the first version of BACKUP.DWG before adding a circle. It reopened in DRAW under a fresh `.DWG` name. The backup is stored unchanged in the fixtures.

## Checks and open fields

[cascade_draw.py](tools/cascade_draw.py) decodes the fixture records, checks their lengths, follows the tested group links and reports unknown object kinds, modes and unexpected bytes after the drawing. `--json` exposes the stored positions and `--png DIR` gives rough previews with Pillow. The settings table and several common record fields remain opaque. The preview uses its own plain text and line rendering. The screenshots in [testdata](../testdata/README.md) show the native appearance.

The original 30 files passed the fixture reader's strict check. For LINE, POLY, ARC, ARCCW, CIRC, ELLIP, HALF, GROUP, RECT, FILLRECT, GAPS, THREE and JIG, comparison at 640 × 480 found each drawing pixel within two pixels of a preview pixel after masking the sheet edge and cursor. The expanded set of 55 DWGs and one BDG decodes. PACKED alone triggers the trailing-byte warning. Reopened screenshots accompany every fixture.

The shared drawing model's survey points 1, 3, 4, 5, 7, 9, 16, 29, 30 and 32 have examples here. The files show an original circular curve, a paper scale and unit, indexed colour, font and text, group links, visibility, integer steps and hidden polyline moves. The duplicate work area and its leaked memory are storage details covered by the survey's guidance on unknown bytes and stale data. Other hardware tables, pen appearance, unit codes beyond inches, millimetres and centimetres, and the exact meaning of the opaque header words remain open.
