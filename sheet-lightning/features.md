# Sheet Lightning 3.60: what it has

"Used" means that it worked for us. The rest is from the manual.

| Area | Used | Only read about |
|---|---|---|
| Pieces | pipe, cone, regular, rectangle, adapter, square to round, oval, rectangle with a root radius | |
| Placing | typed positions, along the axes, along another piece, at an angle, oblique, construction lines | snap, copy, rotate, parallel copies, perpendicular from a point |
| Joining | branch, branch at an angle or beside the middle, bend, pipes in line, bend in segments | two pieces that cross |
| Matching | same width, grow, taper | sides to sides, copying faces and angles |
| Seam | turning it | seams in more than one place |
| Cutting | wires, faces, points passed on from piece to piece once | twice, points where three pieces meet, cutting plan for welding |
| Looking | wires, one piece as wires or faces, flat pattern | shaded, from the front, top and side, zoom |
| Sheet | patterns, views, turning, erasing, sheets of several pages | several copies, a frame |
| Parametric half | finding sizes, changing them, dropping some, saving, patterns from there | joining a group to a design |
| Out | DXF and HP-GL of patterns, 3D DXF, sheet as DXF, HP-GL and text | plotter, printer, face data, paths for a welding or cutting robot |

## Good

- The patterns are exact. Our formulas give the same corners to five decimals.
- Typing a number works everywhere, with one key.
- The design is a short text file that says what was meant.
- Changing a diameter among the parameters changes the cut, the hole and both patterns.

## Bad

- No sheet thickness, no overlap at the seam, no flanges.
- No sizes or text on a pattern.
- A pattern exported without a cut looks fine and has a wrong hole.
- Nothing in the file says that seven pipes were one bend.
- No undo that we found.
- The limit on export comes after the work, not before it.
