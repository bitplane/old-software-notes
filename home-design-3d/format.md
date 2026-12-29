# Home Design 3D 2.0 `.HD3` (and `.LIB`)

Worked out only from the three shipped samples (the evaluation cannot save). Reader: `tools/hd3.py`. Little-endian.
The files are the program's memory written out: unused parts hold random bytes.

## Header
`"Home Design 3D Document" 0A 0D "Version 2.0" 1A`, then in all samples `01`, u16 3, u16 3 (probably the three floors),
then u16 n, u16 0, u16 n' : GARAGE 15/15, GAZEBO 20/20, DECK 76/31. n matches the number of objects in GARAGE (15),
and is one more than the reader finds in GAZEBO and DECK, each of which has one library object (**guess**). How floors 2 and 3
are framed, and the tail of the file (heap rubbish after the last object), are not worked out.

## Object
`u16 type, u32 len, i16 x0 y0 x1 y1, u16 children, children...`
Coordinates are **inches**, origin top left, y down (GARAGE: a 408-72 = 336 wide dimension reads "28.00 Ft").
`len` is not reliable for finding the next object (text objects in GARAGE have FFFFFFFF); the reader looks for the pattern.

| type | object | seen |
|---|---|---|
| 2301 (08FD) | floor/slab | all |
| 2302 (08FE) | wall | all |
| 2303 (08FF) | roof | GARAGE, DECK |
| 2304 (0900) | dimension line (2 children) | GARAGE |
| 2305 (0901) | text | all |
| ? | library object | not decoded |

## Child (`D1 07` = 2001, a shape)
`u16 2001, u32 len, u16 0, len bytes`: a block of drawing-style data (a colour FFFFFF00, an array tagged `EB 03`), mostly not
understood, then the outline and the attributes.

**Outline:** `EA 03, u16 4 (?), u16 capacity (?), u16 count, count * (i16 x, i16 y)`. Count checked against floor (4 to 12
points), wall (8), roof (6: four corners and the two ridge ends), dimension (2), text (4).

**Attributes, straight after the points** (the values match the dialogs' defaults):
- floor: u16 elevation, u16 height (inches), colour R G B 0
- wall: u16 type (1 closed, 2 open), u16 thickness (8), u16 elevation (0), u16 height (120), u16 opening height (84), colour
  (80 FF FF cyan). A wall's 8 points include the opening's edges; in a closed wall those pairs coincide.
- roof: u16 type (1 = hip/gable, 2 = flat: **guess** from the pictures), u16 pitch code (GARAGE 4, DECK 2; meaning not known),
  u16 elevation (120), u16 height (8), colour (C0 40 40 red)
- dimension and text: a Windows LOGFONT (`Times New Roman`) and the string (`28.00 Ft `; the text of a note) follow.
  The reader reports the font only.

## Library `.LIB`, old design `.DG3`, costing `.CST`
`FURNITUR.LIB` (80505 bytes) not looked at. No `.DG3` or `.CST` seen.

## Open
Text strings and font size, floors 2/3, library objects, the style block. No `.HD3` of our own was made or tried (it would
have to be written by hand, and the framing above is not complete enough).
