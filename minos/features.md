# MINOS 2.2: what it can do

"Films" is how good it looks: A is worth showing, B is fine in passing, C is best left out.

| Feature | Tried | Films | Notes |
|---|---|---|---|
| Lines, closed shapes, rectangles | yes | B | points typed exactly |
| Circles by centre and radius, arcs through three points | yes | B | they lie in the plane of the view |
| Circles and arcs that touch other lines | no | | 8 kinds |
| Rounding between two lines | failed | C | nothing happened with two lines, "Branch not found" with one line with a corner |
| Curves by control points, through points | yes | A | degree 2 to 5 tried |
| Several lines as one | yes | C | |
| Shape with holes | yes | B | |
| Pull an outline | yes | A | also slanted |
| Turn an outline, whole or part | yes | A | |
| Box, round bar, cone | yes | B | |
| Pipe along a path with corners | yes | A | mitred corners |
| Between lines | yes | B | open lines only |
| Swept volume | yes | C | hard to follow |
| Cut with one or more tools | yes | A | at once, with "Result is correct" |
| Join, common part | yes | A | |
| Tree of steps, drawn over the model | yes | A | boxes CUT, POLY, POLY |
| Replace a part in the tree | failed | C | "Branch not found" for a box with a round bar in its place |
| Patch from curves | yes | A | the sun sail |
| Patch cut by a curve | failed | C | "Branch not found" |
| Patch or solid to flat faces, triangles | yes | C | |
| Loose faces into a solid | failed | C | takes one face for each click. We didn't get a solid |
| Move, turn, mirror, scale, several copies | yes | A | |
| Copies as a set | yes | C | |
| Four views and one large view | yes | A | hidden lines of each object go away by themselves |
| Zoom and turn with the keys | yes | A | at once, with the mouse in the view |
| Units | yes | C | six, set for the next start |
| Perspective | yes | A | |
| Volume | yes | A | answer in the corner. Good for "how much do I need?" |
| Area, centre of gravity | failed | C | "Branch not found" |
| Shaded picture | yes | A | wants a lamp. At once |
| Lamps | yes | B | from all sides, bulb, one direction |
| Bring back something deleted | list seen | C | |
| List of what is in an object | yes | C | |
| Colours, widths, styles | yes | B | 14 colours |
| Names for objects | yes | C | |
| Libraries: make, store, copy | yes | B | |
| Links to a library | yes, broken | C | gone from the screen after opening again |
| Flat drawing from a view | yes | A | hidden lines removed |
| Text, hatching | yes | B | 3 fonts, 2 patterns |
| Dimensions | not there | | the maker's list of wishes has them |
| IGES out and in | yes | C | see `how-to.md` |
| VRML out | yes | C | |
| Print | no | | |
