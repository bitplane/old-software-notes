# Animasia 3-D project file (ProDOS type $C5, auxiliary type $C008)

Worked out from about 100 drawings of our own, mostly pairs that differ in one thing (`../testdata/fine/`). Reader: `tools/a3d.py` (`parse(bytes)` returns objects, points, edges, surfaces, key records). It reads all of them and the ones in `../testdata/`; 93 typed values (positions, angles, sizes, colours, materials, key times, links, counts) were compared by script and agree. All numbers are little-endian. "fixed" = signed 16.16.

## File header

| Offset | Type | Meaning |
|---|---|---|
| 0 | `Anmsa3D\0` | magic |
| 0x08 | u32 | 0x12345678, byte-order mark |
| 0x0C | u32 | 0x34 in every file |
| 0x9E | u16 | frames per second (default 3); repeated at 0x13C and 0x14A |
| 0xA0 | fixed | current time in seconds; 0xA2 is its whole-seconds word (bytes also change at 0x15E, 0x162) |
| 0x126 | u8 | bit 0 Centers shown, bit 1 Names shown, bit 2 Auto-Tweening on (default 0x0C) |
| 0x133 | u8 | bit 1 Shading (3 on, 1 off) |
| 0x13A | u8 | 1 lines view, 2 solids view |
| 0x164 | u16 | next object id (a deleted object's id is not used again) |
| 0x166 | u16 | current camera, as a 1-based position in the object list (3 Main, 6 Top) |
| 0x1C4 | 3 x fixed | background colour R G B, 0 to 1 |

Then the group names (`Lights`, `Cameras`, `Ground`, `Anchor`, `Default`), each a u16 length and text, and the objects.

## Objects

Stored one after another in tree order (a parent, then its children). A new world has Ambient, Directional, Main, Front, Right, Top, Diagonal, Ground, Anchor; ours follow. Each is: a 90-byte header, the name (u16 length + text), counts and geometry, then the key records.

Header (offsets from its start, 90 bytes before the name's length word):

| Offset | Type | Meaning |
|---|---|---|
| 0 | u32 | flags, e.g. 0x000181F0. Byte 0: 0x04 Force Solidity, 0x08 Force Hollowness, bit 1 set on the solids made by Extrude, Cone, Lathe and the like. Byte 1 goes from 0x81 to 0x01 when a material value is typed (bit 0 of byte 0 and this byte: meaning not worked out) |
| 4 | u16 | object id |
| 10 | u8 | 0x02 Outline, 0x04 Box, 0x10 Self-Illuminated, 0x20 Surface Coloring |
| 11 | u8 | 0x04 normally; 0x20 added when hidden |
| 14 | u8 | inheritance from the parent: 1 orientation from orientation, 2 position from orientation, 4 position from size, 8 size from size |
| 20 | u32 | group number (1 Lights, 2 Cameras, 3 Ground, 4 Anchor, 5 Default) |
| 24 | u32 | parent |
| 28, 32 | u32 | first and last child |
| 36, 40 | u32 | previous and next sibling |
| 44 | u8 | on a camera: 1 perspective, 0 parallel |

Parent, child and sibling are **1-based positions in the object list**, not ids; 0 = none.

After the name:

| Size | Meaning |
|---|---|
| 4 x u32 | S surfaces, P points, E edges, A highest key-record number |
| 8 bytes | not worked out |
| P x 16 | points: u32 flag (0x00018000, or 0x00010000 for points a tool added), 3 x fixed x y z. **The first is the object's centre**, not a corner |
| E x 18 | edges: u16 0x8000, u32 point, u32 point, u32 number of surfaces, u32 0 |
| S x surface | 20 bytes (u16 0x8000, u16 3, u16 surface number, ...), u16 number of outlines, then per outline u16 n and n x (u32 point, u32 edge) |
| A x 24 | key records |

Point numbers in edges and surfaces are 1-based and count the centre, so the first real point is 2. A path is stored as a surface too. A hole is a narrow bridge in one outline.

Points are local to the object. World units: a Box dragged 40 x 20 screen pixels (640 x 200 mode) in the Main view is 7.08 x 8.49 units.

## Key records

24 bytes each: u16 0, u16 attribute, u16 record number (1 to A), u16 tween link, fixed time in seconds, 3 x 4 bytes of value.

| No. | Attribute | Value |
|---|---|---|
| 0 | position | 3 fixed; for a child, relative to the parent |
| 1 | orientation | 3 fixed, **radians**, x y z |
| 2 | size | 3 fixed, 1.0 = 100 %, negative mirrors |
| 3 | body colour | 3 fixed R G B, 0 to 1 |
| 4 | visible | first byte 1 or 0 |
| 5 | ambient reflection | fixed, 1.0 = 100 % |
| 6 | body reflection | fixed |
| 7 | highlight reflection | fixed |
| 8 | highlight glossiness | fixed, as typed |
| 9 | opacity | fixed, 1.0 = 100 % |
| 10 | light intensity | fixed: 1.0 = 100 % on a directional light; the distance of balanced illumination on a radial or spot light |
| 11 | field of view | fixed, **half** the angle, in radians (46.007 degrees is 0.40149) |
| 12 | highlight colour | 3 fixed R G B |

For one-value attributes only the first 4 bytes count; the other 8 hold whatever was in memory.

- The records of one object are **not in number order** (a camera's position and orientation come last). Read while the attribute word is 12 or less, the leading word is 0 and the number is new.
- A key added later is appended as a new record with the same attribute and its own time.
- Tween link: 2 on an attribute's only record. With several keys and Auto-Tweening on: 1 on the first, 3 on a middle one, 0 on the last. Keys made with Auto-Tweening off, or planted with Mark, or for visibility, stay 2.

Cameras: the Main camera of a new world is at (0, 30, -100); Move In and Move Out change z by 100.

## Not worked out

Header bytes 0x10 to 0x9D; the 8 bytes after the counts; most of the object header (it holds the object's width, height and depth); the surface record's first 20 bytes (colour of single surfaces with Surface Coloring); groups of one's own. The animation files ($C2) and the Export Image picture ($C0/$0002) are not read.
