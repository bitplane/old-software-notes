# Varkon 1.15B: feature table

- Film is how good it looks, from 1 (skip) to 5 (a highlight). This is our judgement.
- Seconds are at hand speed, without looking or talking. "~" is worked out from the number of clicks.
- Works: yes = did its job, care = works, and the trap is in the last column, no = didn't.
- "By program" means that we only used it in a typed program.

| Feature | Where | Seconds | Film | Works | Remark |
|---|---|---|---|---|---|
| Change a parameter and Run | variation, active module, parameters, edit | 15 | 5 | yes | the reason to use Varkon |
| Create a parameter | same, create | ~14 | 4 | yes | name, prompt, type, value |
| Line, two positions | create, line | 16 | 3 | yes | typed positions. By cursor it's ~5 |
| Other lines | create, line | | 3 | yes | by program: parallel, square, angle, tangents |
| Arc by centre | create, arc | ~14 | 3 | yes | radius and both angles are asked for |
| Other arcs, rounding | create, arc | | 4 | yes | by program |
| Splines, conics, offset, joined | create, curve | | 4 | care | by program. A large offset stops the run |
| Text | create, text | | 2 | yes | by program |
| Length dimension tied to a line | create, dimension | ~14 | 5 | care | the text doesn't move along |
| Other dimensions | create, dimension | | 3 | yes | by program |
| Hatch with holes | create, dimension, hatch | | 4 | yes | by program: name the edges, then the holes |
| Coordinate system, activate | create, coordsys | ~30 | 3 | yes | |
| Flat face | create, bplane | | 4 | yes | by program |
| Surfaces: ruled, cylinder, turned, swept, conic, offset | create, surface | | 4 | yes | by program. Shown as a few lines until shaded |
| Part from the library | create, part, add | | 4 | care | by program. See loops in `how-to.md` |
| Program editor | MBS button | 3 to open | 5 | care | vi in a grey window. Comments get lost |
| Loop that makes shapes | in the editor | ~25 to type | 5 | care | `#5` is always the first pass |
| Delete | delete, one entity | 5 | 3 | care | refuses if others use it, and says so |
| Eight views, choose one | graphics, view, and View | ~6 | 3 | yes | |
| Zoom, Auto, Pan | buttons | 2 | 2 | yes | |
| Hide | button | 2 | 4 | yes | faces and surfaces only |
| Shade | button | 2 | 5 | care | 256 colours. Give pens first |
| Perspective | Persp | ~8 | 3 | care | circles are wrong |
| Second window | graphics, view, new window | ~5 | 3 | care | drag the frame |
| Levels: names, hide | levels, and Levels | ~10 | 2 | care | the list can show a name twice |
| Listing of the program | variation, active module, list | 3 | 3 | yes | |
| Analysis of system data | analysis, system | 3 | 1 | yes | |
| DXF out, flat | create, part, dxf | ~12 | 1 | yes | |
| DXF out, space | same | ~8 | 1 | care | flat faces only |
| DXF in | same | ~15 | 1 | yes | |
| Plot file | graphics, plot | ~15 | 1 | yes | |
| Drafting mode | start with `-r` | | 2 | yes | line and circle only. The editing commands weren't tried |
| Macros, protection, attributes to a file, project list | save/exit | | 1 | | not tried |
