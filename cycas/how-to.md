# CYCAS 2.08: how to work it

CYCAS is a program for house plans. Walls, doors, windows, rooms and dimensions are drawn in the plan, and the same drawing is the house in 3D. It's by Verlag Frese. We used "CYCAS 2.08 public" for Linux, in English, from August 2000.

- We tried everything here on the real program, except lines marked *(read)* or *(not tried)*.
- Places on the screen are pixels in a window of 1280x960, with 0,0 at the top left.
- Features are in `features.md`, sizes and times in `size.md`, the file layout in `format.md`, our drawings in `drawings/`. The clean guide is `docs/cycas.md` in oldcad.

## 1. Where it comes from, and the terms

- [DiscMaster item 21649](https://discmaster.textfiles.com/browse/21649), `Pce25cd1.iso/Utilitarios/Outras Plataformas/Linux/Cycas 2.08/cycas2_en-2.08-1.i386.tgz`, 1,674,211 bytes, sha256 `e40575fe9e94733ffd928d4c2e773e9436605c6865a1230098917e831fb88d0e`
- Free for non-commercial use, on one computer. The licence forbids changing it and taking it apart. The archive may only be passed on whole, and a commercial publication has to ask the publisher first.
- The public version has one layer, prints up to A4 or US Letter, and exports EPS and POV-Ray. The greyed-out entries are import of DXF, export of DXF, LightWave and RPL, and Plot. Two paid versions had these *(read)*.
- There's no time limit. The About box has a Register button. We left it alone.
- Its own history: version 1.0 won a German-Austrian prize for university software in 1993, the first public version came out for the Amiga in 1997, and Linux and NetBSD followed in 1999 *(read)*.

## 2. The setup we used

- It's one 32-bit program with its toolkit built in. It needs the 32-bit X11 libraries and nothing else. It runs on a Linux of 2026 as it is.
- We ran it in a sandbox (`tools/run`) with no network and an empty home folder, on a hidden screen of 1280x960 with a small window manager. The program needs one, or its dialog boxes can't be brought to the front.
- The first start makes `~/.cycas2` with `draw`, `sym`, `dia`, `prefs` and `tmp`, and copies the samples and symbols there.
- It starts with an About box. Close it.
- The scripts are in `tools/`. `cy.py` works the mouse and the keys.
- It never crashed.

## 3. The screen

The sheet is on the left. On the right are three menus (Project, Clip, Help), twelve buttons for groups of functions, and the functions of the chosen group. The bottom line has, from the left: the position, Gauge, the zoom, the layer, Undo, guide lines and Snap. Below it a line says what the program wants, with a box for typing.

`pictures/functions-1.png` and `functions-2.png` have all groups side by side.

| Group | What's in it |
|---|---|
| Line | free, level, upright, at an angle, parallel, square to another, frame, polygon with equal sides, corners, cutting |
| Circle | circle, arc, ellipse, curve |
| Wall | by box, axis, side or angle, corners, connections, height |
| Opening | opening, door, window, and changing them |
| Dim | chains, radius, diameter, angle, heights |
| Text | text on one or more lines |
| Room | outline with name, number, area and volume |
| Pattern | hatching, points, colour |
| 3D | nine views and perspective, camera, light, solids, material |
| Unit | gable wall, ceiling, beam, pillars, stairs, window bars |
| Edit | move, copy, turn, mirror, stretch, pen, line |
| Symbol | load, save, groups, clipboard |

**The right button** on an element opens a window with everything about it. **Escape** ends a function, and it's needed before the next one is chosen with some of them.

## 4. Giving a position

Every function that wants a position shows an X and a Y box, and in 3D a Z box.

| Way | How |
|---|---|
| Click | anywhere. With Snap on, it jumps to an end, crossing, middle or centre near the pointer |
| Type | the x, Return, the y, Return. Metres, with a point: `-2.5` |
| Relative | `r`, `l`, `u`, `d` and a number go right, left, up and down from the last point. In 3D also `z` |

**Every position needs one more Return.** Typing fills in the place, and Return takes it. A click takes it at once. If the first point is typed and Return comes too often, the line has no length.

`?` beside Snap opens the list of the points that it catches. `I`, `M` and `D` make a point where two lines would cross, in the middle of two points, and at a division between two points *(read)*.

**Choosing elements.** Functions that change something show a list at the right. Choose *Element* and click, *Range* and give two corners of a box, *Opening*, *Group* or *Point*, or take *All* or *Last*. Then OK. *Passive* and *Switch* are for taking elements out again *(read)*. *Point* takes only the corners inside a box, so moving them stretches everything that has a corner there. That makes walls longer and gables higher.

Pen and line type are at the bottom of the list, or F1 to F8 and Shift F1 to F8.

## 5. Looking

| To | Do |
|---|---|
| Zoom | `+` and `-` beside the scale. **`+` makes the drawing smaller.** The manual says it the other way round |
| See everything | `A` |
| Go back to the start, 1:500 | `O` |
| Put another place in the middle | the button with the scale, then click *(read)* |
| Draw a box to zoom to | Zoom |
| Remember a view, go back to it | `M`, `R` |
| Refresh | the button with the page. Some leftovers only go away with it |
| Undo | Undo. Only the last step. A second click brings it back |
| Guide lines | `+GL` pressed: everything new becomes a magenta guide line. `-GL` deletes them all |
| Measure | Gauge, then two points: x, y and z distance, length and angle |

The scale isn't only for looking. Texts, dimensions and hatchings have their size on paper, so they grow with it.

## 6. Walls

First set the thickness, base, height and material in the box behind `?` on the Wall list. Then:

| Function | Points |
|---|---|
| Wall | two opposite corners of the wall itself. The thickness isn't used |
| Axis | two points on the middle line |
| Side | two points on one face, then the side where the body goes |
| Angle | a point, then angle and length |
| Gable Wall (Unit) | two opposite corners, then base, wall height, gable height |

- **Join** makes a mitred corner of two walls. **Attach** runs a wall up to a line. **Extend** goes to the next crossing. **Erase** cuts a piece out of a wall and leaves two walls. With the same point twice it cuts without a gap.
- **Connect, All** takes away the lines between walls that touch. *Separate* puts them back. It changes only the plan's lines. The solids stay as they are, and a moved wall keeps the gaps in its outline.
- Walls drawn over each other don't cut each other, in a cross or in a T.
- **Alter height** asks for a base and a height. Doors and windows stay at their old height above the ground, even if the wall now starts above them.
- "Wallthickness is not defined" after a gable wall means that the two points were on one line. It wants two corners.

## 7. Doors and windows

Set base, height, stop and sign in the box behind `?`. The width is on the list itself. Then: click the wall, give the starting point, click to say in which direction it goes, click the outer side. A door asks once more, for the corner of the hinge.

- The base counts from the foot of the wall that it's in, and not from the ground.
- One wall won't take an opening above another, not even if they only half overlap. The second one is left out without a word. Draw a second wall on top of the first, and put it in there.
- Where walls lie over each other, a click gets the one that was drawn first. Make one of them longer at an end, and click there.

What happens to them:

| The wall is | Doors and windows |
|---|---|
| moved, turned, mirrored, stretched | come along |
| made longer at one end | stay where they are |
| made shorter | one that no longer fits is dropped, without a word |
| made thinner by moving its corners | **all are dropped** |
| deleted | go too |

An opening can be moved along the wall with Edit, Move and the choice *Opening*. *Alter* takes the settings of the box for one that's there. *Remove* closes the wall again. *Dissolve* turns the sign into plain lines, and the hole stays.

**Profile** (Unit) puts a frame, bars and panes into a window as solids. They're separate, so they stay behind when the wall moves.

## 8. Rooms, patterns, dimensions, text

**Room.** *Area* finds the outline from a click inside it. *Polygon* takes corners. It writes name, number, area and volume, as set in its box. With `+` pressed, *Add* adds to a room. **Without it, Add takes away.** A room is not tied to the walls. If the walls move, choose its corners with *Point* and move them too. The factor is for the area only, and not for the volume.

**Pattern.** The same two ways. Types: one set of lines, two sets, points, and colour. *Add* always makes a hole. *Dissolve* turns it into lines.

**Dimension.** *-0 degree* and *-90 degrees* ask for the place of the line first, and then for the points. Escape ends the chain. Choosing one of them in a side view goes back to the plan, so sizes can't be drawn in a side view. The chain can go flat, upright, or at any angle. *Auto* takes every corner that a line crosses. `+ Point` and `- Point` change a chain later. *Value* puts another figure in, and marks it with a star. *Original* takes it out again. *Radius* and *Diameter* want a click on a circle. *Heights* writes `+ 2.50` with a small triangle, from a zero point.

**Do dimensions follow?** Yes, if "Link to elements" is on in the settings and the measured points move together with a corner. The link is only that both are in the same place. If the whole wall is moved, the dimension stays.

**Text.** The size is on the list, and goes by the arrows. The rest is in the box. Several lines are typed one after the other, and an empty one ends it.

## 9. In 3D

The nine small arrows are the plan, four sides and four corners. In a side view everything can still be drawn and changed, so a roof is made there: draw a flat prism in the plan, then go to the side and lift the points of the ridge.

- **Camera** wants the eye and the target, each with a height, and the angle in degrees. `-A` chooses which of several is used. *Perspective* shows what it sees.
- **Hidden** takes away hidden lines, in the view or in the perspective. It then asks whether to store the result. That puts plain lines into the plan, round the origin. They're one group. *Last* takes only one of them, so choose them with *Group*.
- In a side view, *Hidden* goes wrong for a solid with a corner at 0,0 of that view. Lines are missing and walls can be seen through. Draw the house a little away from 0. 3D lines that lie in a face don't show either.
- *Series* and the letters `r` and `l` go by the view. In a view from the side, right is a step in y. The number for *Series* counts the first one too.
- **Light** is a lamp or a spotlight. A spotlight wants a target too.
- **Render** needs POV-Ray, which wasn't there. We only tried the settings. Export writes the file for it.
- **Polygon, Prism, Cuboid, Tube** ask for a height or a thickness. They always lie flat, at the height of the first point.
- **Stairway** asks for width, thickness, nosing, number of steps, base and height, and draws a line with an arrow. Click the second point. When we typed it, the steps came out skewed.
- **Material** is a name on the element. It stays at the last one chosen, so look at it before each solid.

## 10. Files

| To | Do |
|---|---|
| Save, load | Project. There's no file ending. It asks before it loads over changes |
| EPS, POV | Project, Export |
| Print | Project, Print. Place the frame of the page by hand, then choose a printer or a file |
| Settings | Project, Settings. Most of them go into each drawing. *Save* there makes them the start for new ones *(not tried)* |
| Symbols | Symbol, Load: place, then a second place for the direction. Save asks for the origin. They're copies, so a change to the symbol file changes no drawing |

An EPS has the whole path of its file inside, as the title. It's cut off at 576 points, so at 1:100 what lies more than 20 m to the right is missing. Figures at the left edge can lose a part too. A whole circle that starts somewhere else than at 0 is missing in it.

## 11. Traps

- Letters typed while no position is asked for work as keys for the view, so the picture jumps.
- The dialog boxes open on the page that was used last.
- *Description* of a room has the old name in the box. Clear it first with Ctrl-A, Ctrl-K.
- A list that's still open keeps its box from closing. Press Escape.
- *Help* wants a browser from 2000 and does nothing without it.
- Edited elements go to the top of the drawing order.
- Bytes after the end of a name can be left over from another drawing, one that was open before. Restart the program before saving something that shouldn't have them.
- The long menu for the way of writing dimensions goes over the top of the screen on small screens.
