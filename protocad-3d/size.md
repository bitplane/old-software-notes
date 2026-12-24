# ProtoCAD 3D 2.0: how big it is, and how long the film should be

## In short

**One film of about 7 minutes.** It would show about 20 of the 98 commands, and end on a shaded picture in 256 colours. The surface commands are the heart of it: draw a flat outline, then revolve it, pull it, sweep it or stretch a skin over it.

## Counts

Commands in the menus, counting each choice of a submenu:

| Menu | Commands | Must | Worth | Leave |
|---|---|---|---|---|
| File | 25 | 3 | 1 | 21 |
| Draw | 11 | 4 | 4 | 3 |
| 3D | 10 | 2 | 5 | 3 |
| Edit | 10 | 3 | 5 | 2 |
| Surf | 12 | 3 | 4 | 5 |
| Image | 7 | 1 | 1 | 5 |
| View | 10 | 3 | 2 | 5 |
| Option | 5 | 0 | 1 | 4 |
| Plot | 4 | 0 | 0 | 4 |
| Render | 4 | 2 | 2 | 0 |
| **Total** | **98** | **21** | **25** | **52** |

Beside the menus there are 22 buttons and fields in the strip and panel, 32 layers, 6 kinds of facet, 4 shading modes and 86 help topics.

**Must show:** Line or Complex, Circle, Box; Cone or Prism; Copy, circular Array, Mirror; Bind, Xtrude, Revolve; layers with colours; Iso, Perspective, the ball; Facets Uni-Side and Shade Drawing in 256 colours; Save.

**Worth showing if the subject needs them:** Sweep, twisted Xtrude, Skin, Spline, Text, the walled tube, Point Move, the hidden-line picture, Lighting.

## How the times were worked out

The practice wheel took 149 seconds for 16 steps at normal hand speed, 9.3 seconds each. Positions are typed, so most of that is typing.

| Step | Seconds |
|---|---|
| Choose and name a layer | 7 to 8 |
| Circle, both positions typed | 7.5 |
| Circular array of 5 | 14.6 |
| Bind | 8.6 |
| Xtrude | 15.5 |
| Walled tube | 13.9 |
| Joined line, 7 positions | 29 |
| Revolve | 13.9 |
| Iso and All | 2.1 |
| Shade | 4 to 9 |
| Save | 5.9 |

The program answers within a second at our speed (about a 486DX2), except shading, which takes one to three seconds, and Revolve on many points.

The estimates allow 10 seconds a step. These are estimates: the step times are measured, the number of steps is my judgement.

| Film | Steps | Working time | Opening and ending | Running time | Words |
|---|---|---|---|---|---|
| Short tour | 20 | 3 min 20 | 1 min | about 4.5 min | 360 |
| **One good object** | 36 | 6 min | 1 min | **about 7 min** | 560 |
| Everything worth seeing | 60 | 10 min | 1 min 30 | about 11.5 min | 920 |

## What looks good on film

- The change from wires to a shaded solid. It is worth doing twice, once halfway and once at the end.
- Revolve and Sweep, as the shape draws itself with a counter along the bottom.
- The circular array: one part becomes a ring.
- Dragging the ball, and the perspective view with a wide lens angle (V 60).
- The bright layer colours in 256 colours on black.

**Poor on film:** typed positions with three numbers (about 4 seconds each), windows full of numbers, the leftover white lines while typing (Image, Update clears them), text, and anything to do with files.

## Before planning a film

- Shade and save often in rehearsal. A group of about 300 faces or a Patch breaks the shading (see how-to, Surf).
- Plan every part in empty space and Move it into place, so that windows catch only what they should.
- There is no undo.
- Set ASPECT to 1, the unit, the printer and the layers' colours first, off camera. File, New sets facets, printer and unit back.
- Revolve only turns round an upright axis. Use Rotate afterwards for wheels and shafts.
- There are no dimensions, hatching, line styles or curved lines in shaded pictures. Pick a solid thing with few flat drawings on it.
- The letters UNREGISTERED COPY stay in view all the time, except in the full-screen pictures.
