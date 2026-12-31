# 3D Home Architect 1.1 files

Read by `tools/readplan.py` (`--json` for one JSON object per file). Little-endian. Checked on the
plans in `../testdata/fine/` against the DXF export of each and against the numbers chosen in the
program: walls, doors, windows, box objects, texts, dimensions, stairs, lights and outlets all agree.

## Plan: .PL0 foundation, .PL1 1st floor, .PL2 2nd floor (.PB0/1/2 = copy made on opening)
One file per floor.

| offset | type | meaning |
|---|---|---|
| 0x000 | u16 | offset of the record list, 0x02B8 in every file here (size of the header) |
| 0x002 | u16 | 30 (version?) |
| 0x004 | u16 | file length in bytes (so a plan is at most 64 KB) |
| 0x006 | u16 | number of walls (checked on all) |
| 0x008 | u16 | the same number in every file here |
| 0x00A | u16 | 0 without a closed room, more with one: meaning not known |
| 0x1B9 | u8 | colour number of standard walls (3 black in `WT10`, 6 yellow in `WCOLOR`) |
| in header | | the file's own full path, NUL-terminated, e.g. `C:\3DHOME\W.PL1` |

The rest of the header (colours and other settings, with leftover memory in between) is not decoded.
Two plans with the same content can differ there.

## Record list (from 0x02B8)
Each record: **u16 length (including these 4 bytes), u16 type**, payload. The list ends at a length
of 0. Payloads begin `30 18`. Offsets below are **into the payload** (record offset + 4). Lengths
and positions are inches as doubles, y up, origin near the middle of the drawing area.

| type | length | record | fields |
|---|---|---|---|
| 9 (first) | 30 | plan settings | not decoded |
| 4 | 28 | wall end point | 2 x, 10 y (double), 18 u16 index |
| 6 | 110 | wall | 2 x, 10 y of the start; 18 u16 index of the end point; 20 cos, 28 sin, 36 length (double); 44 s16 direction code; 46 u16 thickness in 1/16"; 96 u8 flags |
| 9 | 60 | door | 2 centre, measured along the wall from its start; 10 width (double); 26 u16 height; 44, 46, 48 u16 kind and swing (below) |
| 10 | 54 | window | 2 centre along the wall; 10 width; 26 u16 top above floor; 28 u16 bottom above floor |
| 11 | 438 | bay or box window | not decoded |
| 12 | 242 | bow window | not decoded |
| 13 | 70 | fireplace | 2 centre along the wall; 10 width; 26 u16 height |
| 14 | 46 | pier or pad | 2 position along the wall; 10 size; 26 u16 80; 40 u16 1 round, 2 square |
| 15 | 120 | cabinet, fixture, furniture | 2 x, 10 y of the middle of the back; 20 cos, 28 sin of the way it faces; 36 depth (double); 44 s16 code; 46 u16 width; 48 top, 50 bottom in 1/16" |
| 23 | 105 | room (two per room) | 8 u8 room name number (0xFF none; 0x0A = Family); 13 area (double, sq in, negative on the second); 55 u16 ceiling height in 1/16", 0x7FFE = default |
| 24 | 96, 110 | dimension | 2 x, 10 y of the first point; 20 cos, 28 sin; 36 length between the reference points |
| 25 | varies | text, also the room labels | 2 x, 10 y; 22 u16 string length; 24 float character height; string (Windows ANSI, CR LF between lines) is the last thing, then NUL |
| 26 | varies | text with arrow | the same head; arrow points (floats) between it and the string |
| 29 | 24 | foundation setup (.PL0) | 2 u16 wall thickness, 4 wall height, 8 footing width, 10 pier diameter, 12 pier depth, 14 max separation |
| 44 | 80 | stair sizes | doubles at 16, 24, 32, 40: 8.5, 10, 10, 108 (riser, tread, tread, rise: names inferred) |
| 46 | 122 | stairs | 2 x, 10 y of the foot; 20 cos, 28 sin; 36 run length |

Openings, fireplace and piers **follow the wall record they belong to**; their distance is along
that wall. A wall-end record list comes first, then walls.

Wall flags (payload byte 96): 0x01 invisible, 0x02 beam (inferred), 0x04 no locate, 0x08 no room
definition (inferred), 0x40 railing. The program's kinds set several at once: Beams 0x0E, Room
Definition 0x05, Railings 0x44.
Direction code (byte 44): 1 = +x, -1 = -x, 2 = +y, -2 = -y, 4 = 45 degrees, 13 = 30 degrees.

Doors: word 46 is the kind: 0 doorway, 1 hinged, 3 sliding, 4 pocket, 5 bifold, 6 garage. Words
44 and 48 give the swing: hinged opening down 1 and -2, opening up 0 and 2; garage 44 = 1.

**Library symbol drawings** are stored inside the list after the first object that uses them: a
record whose "type" is two ASCII digits (`00`, `02`) with a name such as `001`. Skip by the length.
Not decoded.

A record's distances along a wall are between reference points: exterior dimensions hold the
centre-line length (122), while the screen and the DXF show the outside-face length (126).

## Electrical list (after the record list, near the end of the file)
Records of length 34, type 21, one after another:

| payload | type | meaning |
|---|---|---|
| 0 | u16 | 5 |
| 2 | u16 | 1 110V outlet, 2 220V outlet, 3 light, 4 switch |
| 6 | u16 | 1 for items on a wall (side of the wall?) |
| 8 | float | on a wall: distance along it; light: x |
| 12 | float | light: y |
| 16 | u16 | height above floor, inches (12 outlet, 48 switch, 96 light) |
| 18 | u16 | wall number, counting wall records from 1; 0 for a free item |

The curve joining a switch to a light (`ECONN`) is not decoded.

## Materials list: .MT1 (and presumably .MT0/.MT2)
Written when the plan is saved after a list was built. Starts `18 01 1e 00 ff ff ff ff`; item sizes
and names are readable strings. Not decoded. Keeps entered prices.

## Exports
- **DXF** (AC1006): inches, same origin as the plan. Layers `FLn-WALLS`, `-CAB` (cabinets and
  fixtures), `-FURN`, `-ELEC`, `-OPEN` (doors, windows), `-TEXT`, `-DIMEN` (n = 0, 1, 2). Walls are
  LINEs for both faces; furniture and fixtures are INSERTs (`Toilet`, `love3654`; the insert point
  is up to half an inch from the plan's record); lights are a CIRCLE and four LINEs; dimensions
  are loose LINE and TEXT. The automatic room-total label (`LIVING AREA`) is not exported.
  "DXF All" holds all floors in memory in one file.
- **Materials TXT:** tab-separated: ID, size, item, count, unit, price (`$0.0` if none). Quotes
  doubled, CSV style. No header row, no subtotals.
- **WMF:** picture of the box dragged, size asked in inches. **Print to file:** the Windows
  driver's PostScript. Examples of both are in `../testdata/`.
