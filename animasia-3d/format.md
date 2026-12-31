# Animasia 3-D project files

ProDOS type $C5, aux type $C008. All numbers are little-endian. "Fixed" is signed 16.16 fixed point. Worked out from our own files; the object
counts agree with the program's Object Info window. Reader: `tools/a3d.py`.

| Offset | Bytes | Meaning |
|---|---|---|
| 0 | `Anmsa3D\0` | magic |
| 8 | u32 0x12345678 | byte-order mark |
| 0x0C | u32 0x34 | same in all files, perhaps the header length |
| 0x10 | words | counts and offsets, not decoded |
| 0xA2, 0xAA, 0x15E, 0x162 | byte | the current time in seconds in file 04, 0 in 03 |

After the header come the group names (Lights, Cameras, Ground, Anchor, Default) and then the objects: lights, cameras, the Ground, the Anchor
and what was drawn. Records between objects are not decoded (the links, group and solidity settings must be there), so the reader finds
each object by its name.

## An object

`u16` length and the name, then:

| Bytes | Meaning |
|---|---|
| u32 | number of surfaces |
| u32 | number of points, plus 1 for the centre |
| u32 | number of edges |
| u32 | number of attributes |
| u32, u32 | 0 |

**Points**, 16 bytes each: `u32` flags (0x18000, or 0x10000 for the centre and for points made by a tool), then x, y, z as fixed, y upwards,
counted from the object's own origin. The first is the centre, and the points are numbered from 1, so the first real point is number 2.

**Edges**, 18 bytes: `u16` flags, then four `u32`: point, point, surface, surface. 0 means no surface on that side.

**Surfaces**, 24 bytes and a list: `u16` flags, `u16` 3 (body colour), `u16` identifier, `u16` 1 or 2, red, green and blue as fixed (0 to 1), `u16`
count, then that many pairs of `u32` point and `u32` edge, going round the outline. A path has one surface too; its last edge is 0.

**Attributes**, 24 bytes: `u16` flags, `u16` kind, `u16` identifier, `u16` state, time in seconds as fixed, then three values.

| Kind | Meaning | Values |
|---|---|---|
| 0 | position | x, y, z, fixed |
| 1 | orientation | three angles in radians, fixed |
| 2 | size | width, height, depth; 1.0 is 100 % |
| 3 | body colour | red, green, blue, 0 to 1 |
| 4 | visible | 1 as an integer |
| 5 to 12 | not matched to their names; they are the reflection, highlight, light, opacity and field of view settings | |

State is 2 on an attribute with one key moment. In file 04, with a second key moment, the first position has state 1 and the new one, at 1.0 s,
state 0.

A colour pair: the purple box of file 03 differs from 02 only in its body colour (0.4667, 0, 0.4667), and the cup is orange
(1, 0.4667, 0) in 06 and white in 07.

Open: the records between objects, camera and light settings by name, the animation ($C2) files and the exported picture ($C0/$0002).
