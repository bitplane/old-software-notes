# CYCAS 2.08: feature table

- Seconds are at hand speed, as our script drew the practice piece. "~" is worked out from the number of clicks.
- Film is how good it looks, from 1 (skip) to 5 (a highlight). This is our judgement.
- Works: yes = did its job, care = works, and the trap is in the last column, no = didn't.

| Feature | Where | Seconds | Film | Works | Remark |
|---|---|---|---|---|---|
| Wall along its middle or one side | Wall, Axis and Side | 6 | 4 | yes | thickness and height once in a box, 10 |
| Wall at an angle | Wall, Angle | ~7 | 3 | yes | |
| Gable wall | Unit | 8 | 4 | care | two opposite corners, not a middle line |
| Mitred corner, T, extend | Wall | ~4 | 4 | yes | |
| Take away lines between walls | Wall, Connect, All | 3 | 5 | yes | one click cleans the whole plan |
| Cut a wall | Wall, Erase | ~6 | 3 | yes | |
| Door | Opening | 11 | 4 | care | five clicks: wall, start, direction, outer side, hinge |
| Window, opening | Opening | 10 | 4 | care | four clicks |
| Move a door along the wall | Edit, Move, Opening | ~8 | 5 | yes | the wall closes behind it |
| Move a wall with its doors | Edit, Move | ~7 | 4 | care | making it thinner drops every door |
| Room with area | Room, Area | 12 | 5 | care | not tied to the walls |
| Add to a room, take away | Room, Add | ~10 | 3 | care | takes away unless `+` is pressed |
| Dimension chain | Dim | 21 for five | 4 | yes | follows if link is on |
| Dimension across everything | Dim, Auto | ~6 | 4 | yes | takes every corner on the way |
| Radius, diameter, angle, heights | Dim | ~8 | 2 | yes | |
| Another figure, second figure, moved figure | Dim | ~6 | 2 | yes | |
| Text | Text | ~7 | 3 | yes | 13 stroke fonts |
| Hatching, points, colour | Pattern | ~10 | 4 | yes | holes too |
| Line, frame, polygon | Line | 4 | 3 | yes | |
| Corner, round corner, slanted corner | Line, Join | ~4 | 3 | yes | |
| Circle, arc, ellipse, curve | Circle | ~6 | 3 | yes | |
| Copies in a row or round a centre | Edit, Multi, Series, Polar | ~9 | 4 | yes | |
| Turn, mirror, stretch | Edit | ~8 | 3 | yes | a mirrored door is still a door |
| Ceiling, beam, pillars | Unit | ~10 | 3 | yes | |
| Stairs | Unit, Stairway | ~20 | 4 | care | click the second point, typing it skews the steps |
| Window frame and panes | Unit, Profile | ~15 | 4 | care | stays behind when the wall moves |
| Prism, cuboid, tube, flat polygon | 3D | ~10 | 3 | care | always flat |
| Roof: a flat prism with lifted points | 3D, then Edit in a side view | 15 for one half | 5 | yes | the best step of all |
| Side and corner views | 3D | 2 | 4 | yes | drawing goes on there |
| Camera and perspective | 3D | 8 | 5 | yes | |
| Hidden lines | 3D, Hidden | under 3 | 5 | care | asks to store the result as lines |
| Lamp, spotlight | 3D, Light | 6 | 2 | yes | only for the ray tracer |
| Material | 3D | 6 | 2 | yes | no colour on the screen. It shows only when rendered |
| Render | 3D, Render | | | not tried | needs POV-Ray |
| Symbol of our own | Symbol | ~12 | 3 | yes | a copy, with no link |
| Clipboard | Symbol | ~10 | 2 | yes | between drawings |
| Undo | bottom line | 1 | 2 | care | only the last step. A second click brings it back |
| Guide lines | `+GL` | ~4 | 3 | yes | everything drawn while it's pressed. `-GL` deletes them |
| EPS, POV-Ray | Project, Export | ~12 | 2 | yes | the EPS has the path of the file in it |
| Print to a file | Project, Print | ~15 | 2 | yes | PostScript on A4 |
| DXF, plotter, more layers | | | | no | locked in the public version |
