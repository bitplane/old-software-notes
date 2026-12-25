# FastCAD 32 demo 5.16: how big it is, and how long a film should be

## In short

**One film of 4 to 5 minutes.** One drawing from loose lines to a solid shape with holes, or a plan where the program lists what to buy. It answers at once, so only typing takes time.

## Counts

- 15 menus. Without Actions, Assembly and Help, their file has **226 choices** with 222 different commands, counting those in submenus. Many commands have no menu entry, such as `SCRIPTM`.
- We used about 100 of them.
- 256 colours, 7 dimension commands, 7 DXF and DWG versions.
- **Must show:** typing a command and a point, circles with tangents, breaking what's too much, one solid shape with its holes, a dimension.
- **Worth showing:** symbols that ask a question, the list from them, copies in rows and round a centre, stretching with the dimension, our own hatch.
- **Leave:** 3D, print assemblies, macros, views, notes, settings.

## Times

Measured with `tools/hand.py`, see `how-to.md`. The gasket took 57.8 seconds, the orchard 44.4.

| Part of the film | Seconds, estimated |
|---|---|
| Notice and empty window, why it's drawn | 25 |
| First two commands, typed slowly | 25 |
| The outline from circles and tangents | 50 |
| Breaking the pieces | 40 |
| One solid shape, and the leak if an end is missed | 35 |
| Dimensions | 25 |
| A second feature, such as rows of copies or a list | 45 |
| Whole drawing, the answer to the question | 20 |

That's 4 minutes 25.

## What looks good

- Bright colours on black.
- `MPOLY2`: thin lines turn into a solid shape, and the holes open.
- Tangents that jump onto two circles.
- Six trees that each ask for their kind, and then the list.
- Rows of copies with `REPEAT`, and wheels with `CARY`.
- A dimension that changes its number after a stretch.

## What doesn't

- The first notice has the maker's name and phone number, and the About box has the authors' names.
- Green hairlines are thin on a small screen. Yellow and white show better.
- Old dimension numbers can stay behind as dark ghosts until `REDRAW`.
- The symbol catalogue on the left is full of electronic parts of the maker's. Close it or keep it out of the picture.
- Most Edit commands open a small window each time, unless `SELBYA` or `SELBYE` was typed.
- The solid fill floods the drawing if two ends don't meet. That's worth one try in a film.
- It hung once after an hour, and crashed once on leaving, both under Wine.

## Five subjects

1. **A gasket for a leaking pump.** The old one came off in pieces. How far apart are the bolts, and what shape has to be cut from the sheet? Tangents, breaks, one solid shape, holes, a dimension. It's what the program does better than the others, and `gasket2` in the drawings is a first try.
2. **A school orchard.** Six trees, three kinds. How many of each to order, and do they stand far enough apart? A symbol that asks for its kind, and `EXTRACT` for the list. It lists all six, and the narrator has to add them up. `orchard` is a first try.
3. **A pantry shelf for jars of two sizes.** How many jars go in a row, how far apart do the boards have to be, and how many boards does it take? Jars as symbols in rows with `REPEAT`, one `STRETCH` when the tall ones don't fit, and the dimension follows.
4. **A clock face to be painted on a stable gable.** Where does each mark go, and how long is it? `CARY` copies one mark round the centre, 12 and then 60, with radius dimensions for the ladder.
5. **The wiring of a doorbell with two buttons.** Which wire goes where? Our own symbols for bell, button and battery, and a colour for each wire. Flat and clear, and the least motion.

The first is the best. The second shows something that no other program here had.
