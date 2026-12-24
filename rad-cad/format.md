# Rad CAD drawings: what our own files show

Every drawing named here is ours, made in Rad CAD revision 1.01 with known positions, except where it says "sample". "Checked" means that the file agrees with what we did in the program. Guesses are marked.

The page's layout is right: a head of 6 bytes, objects of 74 bytes plus 16 for each point, and no other data. All our files, and the 6 drawings of the package, can be read this way to the last byte.

## Where the page is wrong or incomplete

1. **The number of objects counts. Don't read to the end of the file.** One sample has 13 objects and says 12. Rad CAD opens it, shows 12, and writes 12 when it saves it again. The 13th is not part of the drawing. Checked. How it got there isn't known: erased objects aren't written, and none of our files has a wrong number.
2. **Points are kind 0.** One point alone, or a group of points as one object. Checked. The page says that they weren't seen.
3. **The change numbers** (offset 2) can be filled in, see below.
4. **An undo copy isn't always the older state.** After Undo the two change places: the first is what's on the screen, and the copy is the later state. So the first of a pair is always the current one. Checked.
5. **3D shapes keep their outline.** The undo copy of a freshly spun shape is the flat outline, with kind 1, 2 or 0. The first copy inside the 3D shape is the same outline too. After any other change, or after Cleanup, only the copy inside the shape is left. Checked.
6. **The last copy of the outline joins up with the first.** The page doesn't say so. Checked.

## Movement

There is no list of steps, no speed and no switch in the file. Movement is only this: an object with u16 1 at offset 72 is followed by its other position, as a whole object with its own points. Animate swaps every such pair, one object after the other, and leaves the rest alone. Checked with ANIMATE, which has a moved, a turned (Z), a turned (Y) and a scaled flag beside a still one. It still moves after saving and opening.

- An object has one other position or none. A second change replaces it: TWOCHG was moved, then turned, and holds only the moved and the turned state. An undo copy never has a copy of its own (0 at offset 72). Checked in all files.
- Any change makes a pair. So a still part that was moved once while drawing also moves in Animate, and a spun shape swaps with its flat outline. Cleanup > UNDO removes the pairs, and they are then gone from the file too (CLEANED).
- Speed comes from the computer alone.

For a reader: draw the first of each pair. A film has two pictures, one with the first of each pair, one with the second.

## Up and down

y points down, x to the right, from the top left corner of the whole screen. Checked with a lopsided L: its long arm is at the top on the screen and has the smaller y in the file. The drawing area on a VGA screen is about x 1 to 638, y 17 to 454, but objects can reach outside it.

z is 0 for everything until it's turned about X or Y, or spun. The view is straight on: x and y go to the screen as they are, and z is not used. With c the centre of turning and a the angle typed, positive angles do this (checked with 30 degrees in TURNED):

| About | New position |
|---|---|
| X | y = cy + dy cos a, z = -dy sin a |
| Y | x = cx + dx cos a, z = dx sin a |
| Z | x = cx + dx cos a + dy sin a, y = cy - dx sin a + dy cos a. Anticlockwise on the screen |

When there is a z already, about X it goes on with y = cy + dy cos a + z sin a, z = z cos a - dy sin a. Checked with the bucket in PUMP, a spun shape turned 15 degrees, all 36 points to 0.001. About Y with a z already isn't checked. Nothing on the screen tells whether +z is near or far.

## Object head

| Offset | Meaning | |
|---|---|---|
| 0 | u16 kind: 0 points, 1 line, 2 outline, 3 3D shape | checked |
| 2 | u16 last change: 0 none, 1 moved, 2 turned about X, 3 about Y, 4 about Z, 6 scaled, 7 spun | checked. 5 was never seen |
| 4 | u16 number of points | checked |
| 6 | u16 points in one copy of the outline, for a 3D shape | checked. The number of copies is offset 4 divided by this |
| 8 | u16 left, top, right, bottom. Whole numbers, cut off, not rounded | checked. A level or upright line gets 2 more on both sides, and so does a single point |
| 16 | floats x, y, z of the centre of the box, moved and turned with the object, and w | checked. w is junk |
| 32 | u16 x1, y1, x2, y2 of the axis as it was clicked. After any later change: x, y of its second end on the screen, then 0, 0 | checked in SPINKIND and PUMP, and in 10 shapes of the samples. 0 for other objects |
| 40 | floats x, y, z, 0 of the axis' first end, then x, y, z, 1 of its second. They're moved and turned with the shape | checked in the same files. For other objects seven zeros and a 1 |
| 72 | u16 1 if the other position follows | checked |

Copied objects look like new ones (change 0). Boxes, circles, paint strokes and closed outlines are all kind 2, with nothing to tell them apart. A closed one repeats its first point. A paint stroke can end with its last point twice.

- **Circle** with step s and radius r: points at c + r (cos ks, sin ks) for k = 1 to n, then the first again. It starts one step on from the right, and goes clockwise on the screen. Checked with all seven steps.
- **Box and rectangle**: top left, top right, bottom right, bottom left, top left. Checked.

## Spinning

The outline is copied at 0, s, 2s ... degrees round the axis. The first copy is the outline as drawn, with z 0. The steps are 10, 18, 20, 24, 30, 36, 72 and 90 degrees, so there are 36, 20, 18, 15, 12, 10, 5 or 4 copies. The step isn't written. Checked with all eight in STEPS. The axis can lie at any angle and can be drawn either way (AXES).

A closed outline has its first point twice in every copy. So a net made of a triangle has 4 points in each. A line, a circle, a group of points and even one point can be spun (SPINKIND). Spinning a finished 3D shape takes its first copy and spins that again. The pair then has two 3D shapes.

One object can't hold more than 32K, and the program says so.

## Other screens

The first two numbers are 639 and 479 for VGA, 639 and 349 for EGA, 639 and 199 for CGA. Positions are in points of that screen, and nothing corrects for their shape: an EGA or CGA circle is round in numbers and squashed or stretched on a real screen of the time.

When a VGA drawing was opened on an EGA screen, every y was multiplied by 349/479 and x stayed the same. **z stayed the same too**, so a tilted shape is slightly wrong afterwards. Checked with TURNED. The new file has the EGA size in its head.

## Not in the file

Colour, line type, layers, text, sizes, units, names, dates. The program has none of these. Its white is the only colour.

## Still open

- What change 5 is. No command wrote it.
- Where the extra object in the one sample comes from.
- Whether other revisions write anything else. We have only 1.01.
