# Rad CAD 1.01: how to work it

Rad CAD is a small drawing program for MS-DOS, written for a course in computer graphics. We used revision 1.01 of 14 April 1990, unchanged, from `radcad.zip` of September 1990 (174,190 bytes, sha256 `43ae08db9b6f`), DiscMaster item 16610.

- Everything here was tried on the real program, except lines marked **[read only]**, which come from its manual.
- Positions are the program's own screen dots, with 0,0 at the top left.
- The feature table is `features.md`, counts and film length are in `size.md`, our test drawings are in `drawings/`.
- The guide, `docs/rad-cad.md` in oldcad, has the commands one by one. Here is what it leaves out.

## 1. Terms

Its README says "Copy the program and distribute all you wish" and that it isn't a commercial package. No registration, no time limit, no reminder. The source code was sold by post **[read only]**.

## 2. Setting up

1. Unpack the zip into `C:\RAD`. Make an empty `C:\WORK`, go there, and run `\RAD\RADCAD`. Then only our own drawings are in the file list.
2. The real date is fine. Sound off. DOSBox-X has its own mouse driver.
3. Enter, V, Enter, then a click on "Go For It Dude" (322,262).
4. Misc > Mouse Coords > Show Mouse Coords. It's off at every start.

`tools/boot.sh` starts it on a hidden display, `tools/radlib.py` works it, and `tools/draw/` has the script of every drawing.

## 3. The screen

- Menu bar at y 0 to 15. Create, Erase, Objects, File, Misc and Exit at x 47, 123, 203, 287, 367 and 447.
- Drawing area with a frame, x 1 to 638, y 17 to 454.
- Prompt at the bottom left, position at the bottom right, y 463 to 480.
- Menu items are 8 dots apart, so aim carefully. The first is at y 26.
- The arrow covers the word it points at, and after a click in a menu it covers the next menu too. Move it away before reading.

## 4. The mouse

- **Clicks count where the button is held.** If the button is still down when a menu closes, it also closes the next one. A press of 0.09 seconds was right.
- **A click on a menu name is lost while another menu is open.** It only closes that one.
- **Circle size.** The ring follows only if the pointer's y differs from the centre's. We tested it: 20 to the right and level gave 4, 20 to the right and 1 down gave 20.
- **Box, Rectangle and Scale move the pointer themselves.** In DOSBox-X the pointer lags behind by half of each movement. Go slowly, then nudge it until the position at the bottom is right.
- In Circle the position isn't updated while the size is set.
- Typing works only for an angle or a file name. Escape doesn't cancel a file name.
- For 3-D the step list hides the menu bar's first lines, and items are at y 65 to 121.

## 5. Picking

An object is found by its box, not its lines. Of three shapes inside each other, the smallest box under the pointer won each time. "Object not found" means that no box is there. Level and upright lines have a box of 5 dots across, and so do single points.

Undo acts at once. Erase asks for a second click. The others show a frame first.

## 6. Movement

- Animate goes through all objects that have an earlier state. It wipes one, draws its other state, then does the next. Objects without one aren't touched.
- There are two states, never more. Cleanup > UNDO forgets the earlier ones.
- How often it goes to and fro, for the test drawing with four moving flags and the pump with three small moving parts:

| DOSBox-X cycles | Flags | Pump |
|---|---|---|
| 3000 | 7.1 a second | 8.2 |
| about 1450 | 3.4 | 3.9 |
| about 1000 | 2.4 | |
| about 700 | 1.6 | |
| about 500 to 580 | 1.1 | 1.0 |

- F12 with - lowers the speed by a sixth each time, also during Animate. F12 with = raises it.
- One click stops it, but only after about two turns: 1.5 to 2.4 seconds at 0.9 turns a second, in eight tries. The manual says to click several times. At this speed that's bad advice, because the second click may close the menu again.
- A 3D shape of 260 points needs over half a second to redraw at that speed, so it's nearly always incomplete. See `pictures/heavy-shape-half-redrawn.png`.

## 7. Order of work for a drawing that moves

1. Still parts. Spin them and tip them.
2. Moving parts, simple outlines, in their first position.
3. Cleanup > UNDO.
4. Move, turn or scale each moving part once.
5. Save, then Animate.

If a part goes wrong in step 4, use Undo on it, then Cleanup > UNDO again before the next try. Otherwise the wrong place stays as its second state.

## 8. Things we didn't try

- Real hardware, or a real mouse driver. The pointer lag could be DOSBox-X's and not the program's.
- Running out of memory, and more than 13 objects in a file of our own.
- Rotating about Y when the shape has depth already.
- Paint with a real hand.
