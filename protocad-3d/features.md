# ProtoCAD 3D 2.0: feature table

- **Film** is how good it looks, from 1 (skip) to 5 (a highlight).
- **Works:** yes = worked each time. care = works, with the trap named. no = didn't do its job here. opened = we saw the window and went no further. read = only read.
- Letters are the menu letters, one key each. "o" in windows means OK.
- Most things were tried two or three times, some once.

## Files

| Feature | Letters | Film | Works | Remark |
|---|---|---|---|---|
| New | F N | 1 | care | the unit chosen there is ignored. Hidden and protected layers carry over |
| Load, Save | F L, F S | 2 | yes | asks before saving over a file |
| Erase | F E | 1 | yes | |
| Import PCF | F I P | 1 | opened | |
| Import HPGL | F I H | 1 | yes | flat outlines |
| Import VALUE | F I V | 1 | yes | a list of positions becomes a joined line |
| Import DXF | F I D | 2 | care | comes in with Z up, and at the DXF's own numbers |
| Import 3DV | F I 3 | 1 | yes | |
| Import WAVE | F I W | 2 | care | 10 times too big |
| Xtract PCF | F X P | 1 | opened | asks for objects |
| Xtract HPGL | F X H | 1 | care | only a message that sends you to Plot |
| Xtract PCX | F X C | 1 | yes | whole screen picture. Part of it (CLIP) only opened |
| Xtract POV | F X O | 1 | yes | |
| Xtract DXF | F X D | 1 | care | numbers are a tenth. Leaves out text, Beziers and splines. Layers become colour numbers |
| Xtract TGA | F X T | 1 | yes | 320x200 |
| Config: printer, colours, output, port speed, defaults, save | F C | 1 | care | colour settings and port speed only opened |
| Get Info | F G | 1 | yes | |
| OShell | F O | 1 | opened | goes to DOS |
| Quit | F Q | 1 | yes | asks to save |

## Drawing

| Feature | Letters | Film | Works | Remark |
|---|---|---|---|---|
| Line | D L | 3 | yes | separate lines |
| Box | D B | 3 | yes | |
| Circle | D C | 3 | care | an oval until ASPECT is 1 |
| Text: place, set up, change | D T P, S, A | 3 | yes | one font of thin strokes |
| Arc | D A | 3 | care | a typed end gives nothing. Clockwise |
| Polygon, 3 to 9 sides or a number | D P | 3 | yes | |
| Bezier | D E | 4 | yes | the curve follows the mouse |
| Complex | D O | 3 | yes | |
| Spline | D S | 4 | yes | |

## Solids

| Feature | Letters | Film | Works | Remark |
|---|---|---|---|---|
| Mesh | 3 M | 4 | yes | |
| Sphere | 3 S | 4 | yes | can be stretched |
| HemiSphere | 3 H | 3 | yes | open or closed |
| Cone, tapered cone, cylinder | 3 C | 4 | yes | |
| Prism, walled tube | 3 P | 4 | yes | |
| Block | 3 B | 3 | yes | |
| Tetra, Octa, Icosa, Dodeca | 3 O | 4 | yes | |

## Changing

| Feature | Letters | Film | Works | Remark |
|---|---|---|---|---|
| Copy, Move | E C, E M | 3 | yes | |
| Point Move | E P | 4 | yes | pulls single corners about |
| Erase | E E | 1 | yes | no undo |
| Scale | E S | 3 | care | remembers its factors |
| Rotate | E R | 4 | yes | |
| Array, linear | E A | 4 | yes | |
| Array, circular | E A | 5 | yes | Total counts the new copies. Can climb in a spiral |
| Trim | E T | 3 | care | flat lines only |
| Flip, Mirror | E F | 4 | yes | |
| Layer Move | E L | 2 | yes | |

## Surfaces

| Feature | Letters | Film | Works | Remark |
|---|---|---|---|---|
| Revolve | S R | 5 | yes | |
| Xtrude | S X | 5 | care | holes go right through. Over 270 faces in one group breaks shading, so Fragment it first |
| Xtrude with a twist | S X | 5 | yes | |
| Sweep along a path | S S | 5 | care | path first, and raise Division |
| Skin | S K | 5 | yes | |
| Patch | S P | 4 | care | the wires are good, but the drawing no longer shades |
| Explode, Fragment | S E, S O F | 1 | yes | |
| Intersect | S I | 2 | yes | |
| Bind (holes) | S O B | 3 | yes | |
| Group, Join | S O G, S O J | 1 | yes | |
| Normal | S N | 1 | yes | |

## Looking and layers

| Feature | Letters or key | Film | Works | Remark |
|---|---|---|---|---|
| Six flat views | Shift or Alt with F1 to F3 | 3 | yes | |
| Iso, perspective | Shift-F4, Alt-F4 | 5 | yes | no drawing in perspective |
| Ball | drag | 5 | yes | |
| Number fields Y R T V D | click, type | 4 | yes | |
| Observer | V O | 3 | yes | |
| Center View | V C | 2 | yes | |
| Zoom: All, Window, Half, Double, Last, Pan, Update | I | 2 | yes | |
| Grid, Snap, Attach, Ortho | F6, F9, F10, F8 | 2 | yes | attach missed once on a circle |
| Vertex marks | O T | 2 | yes | |
| Edge Clip, Auto Ctr | O T | 1 | yes | no difference seen |
| Axis | O X | 1 | yes | |
| Query | O Q | 1 | yes | lists the layer and points |
| Calculator | F3 | 2 | yes | |
| SYNC | button | 1 | no | opened, did nothing for us |
| Layers: name, colour, hide, protect | LAYER | 3 | care | click the row, not only the number |
| Help | F1 | 1 | yes | 86 topics |

## Shading and plotting

| Feature | Letters | Film | Works | Remark |
|---|---|---|---|---|
| Shade in 16 colours | R S E | 4 | yes | in the drawing area, dithered |
| Shade in 256 colours, 320x200 | R S V | 3 | yes | |
| Shade in 16 colours, 800x600 | R S S | 4 | care | set SVGA to 106 first |
| Shade in 256 colours, 800x600 | R S A | 5 | yes | |
| Grey | R S G | 3 | yes | the background came out blue-green |
| Facets, six kinds | R F | 4 | yes | Uni-Side is the best |
| Edges, and a hidden-line picture | R E | 5 | care | in the 16-colour mode only: Facets Black, Edge White |
| Lighting | R L | 4 | yes | |
| Plot to an HPGL file | P G | 1 | care | save the plotter choice in the config first |
| Print | P G | 1 | yes | Epson FX80 graphics, written to a file. Not seen on paper |
| Eject, Image size, Tune | P E, P I, P T | 1 | opened | |
