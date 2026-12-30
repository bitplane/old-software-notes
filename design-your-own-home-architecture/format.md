# Drawing file, ProDOS $C5 / aux $C000 (first notes; all Apple IIGS little-endian)

Reader: `tools/dyoh.py FILE` (`-v` shows the pen and pattern opcodes too).

| offset | what | how sure |
|---|---|---|
| $00 | `00 00 00 01 06 00 00 00 03 00`, same in all 18 | seen |
| $1E | 16 colours, words $0RGB (the screen palette) | sure |
| $4A | page height, width in drawing pixels (378, 320) | likely (matches 44 x 32 ft) |
| $BE... | 4-byte values that look like memory pointers ($00E0xxxx); differ between sessions | likely; ignore |
| $D2 | picture frame (0,0,350,320), then `11 82 01 00 0A 00` = QuickDraw II picture, version $82, ClipRgn | sure |

**Each object is a QuickDraw II picture**: 2-byte opcodes as in Apple's picture format, v before h.
Seen: $01 ClipRgn, $07 PnSize (v,h), $09 PnPat (32 bytes = 8x8 pattern, 4 bits a pixel; one repeated nibble = a palette colour),
$22 ShortLine (v,h,dh,dv signed bytes), $23 ShortLineFrom, $2B DHDVText (dh,dv,Pascal string), $31/$38 paint/frameSameRect,
$40s rounded rect (after $0B OvSize), $50s oval, $60s arc (rect, start angle, sweep), $70s polygon (size, bbox, points).
A filled shape is: fill pattern, paint, pen pattern, frameSame. Zeros after the last opcode.
Coordinates are drawing pixels: 10 per foot across at 1/4" = 1', about 8.6 per foot down.

Not yet decoded:
- the object records round the pictures (tag, bounds, lock, group, kind: Info says "Grouped Object" for a placed door);
- objects with several pictures or parts: the reader finds each `11 82` mark, but in DOOR and arc/oval files it stops at
  bytes after the last opcode that it takes for one;
- where scale, units and grid are stored (no pair made yet);
- the other file kinds: CUSTOM.OBJS $C002, clipboard $C003, patterns $C005, ARCH.OBJS $C001; Interiors layouts $C004,
  Landscape $C006 (the sister programs; ARCH library houses are $C000 like ours).

## Second round, 29 December 2026 (reader: all 18 first-round files and all 120 library houses parse with no unknown opcode)
- The u32 at (the `11 82` mark - 14) = $C8 for the first picture is the picture's length, counted from $CC (mark - 10:
  picSCB word, frame rect, version). What follows it is object records, not opcodes. (This fixed DOOR, ARC, POLY.)
- Opcodes $A0 ShortComment and $A1 LongComment (kind, size, data) occur in library houses; strings in text opcodes are
  **not** padded to even length.
- A house file has one `11 82` picture but many further records (rects, patterns, names such as "Loft Level"), so the
  reader shows only that first picture: the records, probably one per object, are **not decoded**.
- Palette ($1E) is changed by Dupe/Swap/Blend/Mix (PAL, MIX). Sizes: TWO, GRP and LOCK are each 780 bytes.
