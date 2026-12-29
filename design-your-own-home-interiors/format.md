# Interiors drawing file, ProDOS $C5 / aux $C004

Reader: `tools/dyoh.py FILE` (`-v` for pens and patterns). It is the Architecture reader unchanged and reads all 13 drawings.
Everything is little-endian. Compare `../../../design-your-own-home-architecture/new/notes/format.md` (aux $C000).

| offset | what | how sure |
|---|---|---|
| $00 | 4 bytes `c4 ef 02 00` or `ba ee 02 00`: differs between sessions (Architecture: `00 00 00 01`) | seen |
| $08 | `03 00 00 00` | seen |
| $1E | 16 colours, words $0RGB: 0 black, 1 grey, 7 red, F white | sure |
| $4A | page 378 high, 320 wide | likely |
| picture-14 | 4-byte length of the picture (here $108) | sure (the reader relies on it) |
| $10C | QuickDraw II picture: size word 0, frame (0,0,177,320), `11 82`, then ClipRgn etc. | sure |
| after it | object records (used for the side views) | not decoded |

Same as the sister: palette, QuickDraw II picture opcodes (v before h), a filled shape = fill pattern + paint + pen pattern +
frame, 4-bit 8x8 patterns. Different: aux $C004; one picture holds the whole plan (walls and objects) where Architecture has
one per object; frame 177 x 320 instead of 350 x 320.

Seen:
- Room walls are PnSize 3,3 lines: default 15 x 12 ft room from h 86 to 233, v 42 to 135; 14 ft wide: h 91 to 228
  (about 9.8 pixels a foot across, 7.75 down).
- PICT1/PICT2: the object's height above the floor is stored in inches (54 / 57) at $269 and again at $32D.
- RECT1/RECT2: fill pattern colour F / 7.

Other files on the program disks: `INTERIORS.OBJS`, `INTERIORS.PATS`, `INTERIORS.T` ($C001), `INT.CUSTOM.OBJS` ($C002),
`INT.CLIPBOARD` ($C003), `INT.CUSTOM.PATS` ($C005). Not looked into.
