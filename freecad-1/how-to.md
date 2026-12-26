# freeCAD 1: raw notes

freeCAD by Aik-Siong Koh, version 1, September 2000, for 32-bit Windows. **It isn't today's FreeCAD.** That one came later, from other people, and has other files. Everything here was seen in the program unless it's marked *(read)* or *(not tried)*.

The guide, `docs/freecad-1.md` in oldcad, has the steps one by one. Here is what it leaves out. The file is in `format.md`, the counts and the film are in `size.md`.

## Source and terms

`freecad1.zip`, 4,246,609 bytes, sha256 `72a86bddf519...`, from DiscMaster item 10268. In it: the engine (`freeCAD1.exe`, 1,128,816 bytes), the program itself (`freeCAD1.im`, 5,574,284), two font helpers, a readme and ten samples. Free, no key, no time limit, no reminder. All rights reserved, no warranty. The readme says it's paid for by sponsors, and that new versions come every quarter *(read)*.

The maker's site still offers version 9 for Windows, 12.5 MB, and 8.4 for Linux and Mac OS 9, free *(not tried)*. The solver in today's FreeCAD tells its readers to look at version 9 of this program for its documentation *(read, in the README of FreeCAD's OndselSolver)*. So the two programs do meet, years later.

## Running it

It runs in 64-bit Wine on a hidden display, unchanged, without network. Nothing crashed by itself in about 40 starts. `tools/start` starts it, `tools/fresh` starts it anew in about 8 seconds. It uses little processor time while it waits.

- The main window is 632 x 512 and can be made as big as the screen. The picture in it doesn't grow, there's only more room.
- Two windows lie on top of each other, and dialogs open in the middle of wherever the pointer is. Some stick out over the edge of the screen. The field with the focus can still be typed in.
- After a simulation the Transcript comes to the front. Click the title of the main window before the next menu.

## Mouse

Wine passes on three buttons. Left picks, **middle opens the menu of an object**, right opens the menu of the window itself, with relabel, collapse and close. Choosing close there led to a System Error. A PC mouse of the time with two buttons may have worked otherwise *(not tried)*.

- Menus want a press, a slide and a release. A click opens only the first level.
- A click in a window that wasn't in front only brings it to the front. So the first click on Play, on Step or on "User Specify" often does nothing.
- Drag a rectangle from the lower left to the upper right. One that was dragged downwards couldn't be picked for its menu.
- Clicking near a marker picks the marker, also along its red and green arms. For the face, click well away.

## Order of selecting

Each command wants the right thing selected, and the message when it's wrong is often a System Error.

| Command | Wants |
|---|---|
| Insert > Part | an assembly and a plane |
| Insert > Sketch | the new part, which is selected right after it was made |
| Draw | the sketch |
| Insert > Feature | the outline just drawn |
| Insert > Marker | a face, or the assembly and a plane |
| Motion | the line of a joint, clicked after choosing the command |

Saving clears the selection.

## Tab order in dialogs

The focus is on OK at first, then Tab goes to Reset, Cancel and the first field. The two-number windows start in the first field.

- Rectangle, ellipse: X, Y, **rotation**, width, height.
- Positions by angle: X, Y, Z, then the turns about x, y, z.
- Mass: density. With User Specify: centre, z axis, a vector in the xz plane, mass, Jxx, Jyy, Jzz.
- Simulation: start, end, output, smallest step, largest step, tolerance.

Turns typed as x, y, z are done in that order, each about the axes as already turned.

## What failed

| Done | Result |
|---|---|
| Kinematic > Motion > General | "Message not understood", at once. The help says it's untested *(read)* |
| Two outlines in a sketch, then Extrusion | "Can't divide a number by zero" |
| Open a file with a sketch without height, then Extrusion | System Error, whether the sketch or its outline was selected |
| Draw with nothing selected | System Error, and a broken object stays |

Terminate gives the program back, but we always started it again after that.

## Learned while filming

- **A new size for a finished solid can't be typed.** Its menu only has the position. Markers can still be moved, so an arm gets shorter by moving its hole.
- **Gravity pulls down everything that hangs on nothing**, in half a second by 1.2 m. Set it to 0 when a motor does all the lifting. The door took the same path.
- **A part without weight stops the run** if it's loose: "zero masses", "infinite accelerations". Give every part a density.
- **After moving a marker, start from "initial assembled state".** From "current state", with the door open, it was put together upside down, and the run broke off with a "singular matrix".
- The direction of a hinge decides which way a motor turns. Drag from the arm to the wall, and plus 30 opens the door outwards. The other way it needs a minus *(not tried)*.
- End the drag of a joint on the red line of a marker, not in its corner. Then it can't catch a neighbour.
- In the Animation window, a number typed at Current and Return go to that picture. Close the window before the next simulation, or the menus don't answer as expected.
- Play keeps the time and skips pictures: a round of 6 seconds took 5.97 s, with about 25 of 30 pictures a second.
- In the plot's list a click picks one curve, and Ctrl with a click adds another. Plot > Export then writes both.
- Opening a second file keeps the zoom of the first one.
- Clicking the lower part of the door hit the world's axis and gave a System Error.

## The help

Explain has eight tutorials that build the samples step by step, and each menu has an Explain. They're good, and enough to learn it all. We don't copy them.

## The practice piece

A treadle: a wheel, a rod and a foot board, on two fixed points. The question was how far the board goes down, so that the hinge can be set high enough above the floor. Three parts, eight markers, four hinges, one motor.

At a normal pace, with a pointer that glides and typing at seven letters a second:

| Step | Seconds, counted from the empty window |
|---|---|
| Three parts with their markers | 261 |
| Two densities, four hinges, a motor | 317 |
| Simulated, 51 pictures, and saved | 343 |
| Tilted and playing | about 360 |

The answer is in the file: the low corner of the free end moves between 1.58 and 0.80 below the axle, and the hinge is at 1.20. So the hinge needs a bit more than 0.38 above the floor.

What went wrong on the way:

- The parts were first drawn where they belong, but then two markers lie on each other and can't be told apart. Drawing them apart is easier, and the simulation pulls them together.
- The second marker on the board wasn't made, because the click hit the first one's red arm.
- The rod's outline couldn't be picked after dragging it downwards.

## Checks

- Mass, moments and volume of a block agree with the formulas.
- The block with a motor of 90 degrees a second had turned by 180 after two seconds.
- The spring's force agrees with our own sum from the saved places and speeds, to 0.001%.
- In the quasi-static run the hinge carries just the block's weight.
