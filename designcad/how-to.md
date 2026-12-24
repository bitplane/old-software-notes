# DesignCAD 3D MAX 12: how to work it

DesignCAD 3D MAX is a 2D and 3D CAD program for Windows, by Upperspace. This is version 12.0.024, built in April 2003. It was used unchanged, from the trial package.

- Lines marked **[macro]** were done with a macro of the same commands, and lines marked **[read only]** come from its help. The rest was done with the mouse and keys.
- Positions on the screen are pixels in a window that fills 1024x768, with 0,0 at the top left.
- The feature table is `features.md`, counts and film length are in `size.md`, and our test drawings are in `drawings/`.

## 1. Terms

- It's a 30-day trial. The first window says so each time, with Purchase, Activate, Try It and Exit. Click Try It. It didn't ask for a key.
- The licence allows one copy on one computer.
- We found nothing held back while the days last. It saves and exports, and adds no notice to the drawings.
- Our install is from 24 December 2026, so it ends around 23 January 2027. The days weren't reset, and mustn't be.
- The installer has boxes for a first name, a last name and an email address. We gave it a made-up name.
- The package is `tucows_313244_DesignCAD_3D_Max` on archive.org, 12.5 MB.

## 2. Setting up under Wine

It ran in Wine 11 on a hidden display, with no network.

| Trouble | What it needs |
|---|---|
| The option box of a command (Hatch, Rotate, Text...) doesn't show | Wine leaves it behind the main window. `tools/keep-pixels.py` lifts it |
| The Door box still doesn't show at first | it's there, at the top left. It appears after the first click in it. `tools/dshot` takes its picture anyway |
| A black patch round anything that's moved, copied, rotated or scaled | Options > General: turn off Enable off-screen bitmap |
| The drawing goes black when the Hatch box opens | carry on, then press Ctrl+R |
| Shading gives a black window | in the Shading box, untick Enable graphics acceleration |
| Print and Print Preview stop with "No printers are installed" | not tried with a printer |
| Starting it with a drawing's name on the command line | don't. It starts itself again without end |
| Hatch Fill says "Command failed!" | not solved. Use Hatch, which takes the outline |

`tools/start` starts the program. `tools/begin` also clicks Try It, and joins its automation. Then close the tip at 649,490.

## 3. The screen

- Menus, a row of buttons, a column of tools and one of snaps at the left, scroll bars, rulers, and zoom buttons at the bottom right. `pictures/screen.png` shows it with two extra bars and no rulers.
- **The prompt at the bottom left says which points to give.** Watch it all the time.
- When a command has settings, a small box opens at the top left. Fill it in before giving the points.
- The colour square at the bottom of the tools is the colour for new objects.
- View > Show/Hide has more bars. The two worth having are the Coordinate Bar, with the position and the distance from the last point, and the Double Line Bar. Click a name to mark it, and again on its square to tick it.
- `pictures/menus-1.png` to `menus-3.png` show the menus, and `options-1.png` and `options-2.png` the Options box (key Q).

At 100% a unit is 8 pixels. With the rulers on, X is at 116 + 8 X across and Y at 716 - 8 Y down in a new drawing. The two extra bars move this. Read the Coordinate Bar.

## 4. How a command works

1. Pick it from a menu, a button or a key. The keys are single letters, such as V for a line.
2. Give the points that the prompt asks for.
3. Commands with a fixed number of points end by themselves. For the others, such as lines and curves, press Return.
4. Esc leaves a command. F3 repeats the last one **[read only]**.

**Points.** Click, or type a letter for another way:

| Key | Point |
|---|---|
| right button, or `.` | gravity: the nearest point of an object |
| `:` | typed X, Y and Z. Tab goes on, Return sets it |
| `'` | typed distance from the last point **[read only]** |
| `;` | typed distance and angle **[read only]** |
| `K`, `Ctrl+K`, `F4` | on a line, its middle, a crossing **[read only]** |
| `G` | snap grid on and off. Set the step with Ctrl+G |
| `H` | only level and upright **[read only]** |

Gravity finds the points that were set, not the edges that you see. For a wall that's its hidden middle line, which is what you want for a dimension.

## 5. Drawing in 2D

| Object | Key | Points |
|---|---|---|
| Line | V | two or more, then Return. End on the first point to close it |
| Curve | C | as a line; it passes through them **[macro]** |
| Bezier curve | menu | point, control point, point, control point... **[macro]** |
| Circle | O | centre, a point on it **[macro]** |
| Arc | A | centre, start, end, and other ways in the menu **[macro]** |
| Ellipse, elliptical arcs | menu | centre, end of one axis, end of the other **[macro]** |
| Plane, box, polygons | P, menu | corners **[macro]** |
| Text | T | type the words in the box, then the place, then Return |
| Text on an arc | menu | start, a point on the arc, end. The prompt calls the second one "center" **[macro]** |
| Hatch | # | choose the pattern, click the outline, Return |
| Dimension | @ | two ends, then the place of the number |
| Other dimensions | menu | angle, arc, chamfer, diameter, radius, coordinate, baseline, extended, progressive, distance only **[macro]** |
| Balloon, Pullout | Dimension > Info | **[macro]** |

There are 13 line types, 48 hatches and 12 arrow heads. Widths are in drawing units.

**Text box.** It keeps the last words. Double-click the word before typing a new one. Ctrl+A in it does nothing. Vector Font gives plain one-line letters.

## 6. Walls, doors and windows

This is the best part of the 2D side. `pictures/plan.png` was made this way.

1. View > Show/Hide, and tick Double Line Bar.
2. Click the `||` button. Every line is now a double line.
3. In the bar, set the width, Center, Both and AutoTrim. Double-click the width before typing. Then start the line with the tool button. If you press V while the width is still being typed, it goes into that box and makes the width 0.
4. Draw the outside wall and end on its first point. There's a slanted line at that corner until the wall is cut.
5. Draw the inside walls from one wall to another. The joints open up by themselves.
6. Draw > Window. Choose a size, or Custom at the top of the list, and set the thickness to the wall's. Give the centre, then the place of the note.
7. Draw > Door. Tick Center Align and Middle Align. Give the centre, then where it swings to. It follows the pointer until you click.

Doors and windows cut the wall. Sizes in the lists are for drawings in feet.

## 7. Selecting and changing

Click an object to select it. It turns purple, with a blue handle where you clicked. Click an empty place to let go. Ctrl+A takes everything.

| To | Do |
|---|---|
| Copy (N) | a point to hold, then the new place, then Return |
| Move (M) | places for the handle **[read only]** |
| Rotate (R) | type the angle, Return, and Return again. It turns about the handle. Or drag, in steps |
| Scale (S) | the factors, or drag **[box only]** |
| Mirror (/) | the direction, then where the image goes **[box only]** |
| Fillet (F) | set the radius, then click both lines |
| Trim (E) | the line, then the one to trim it to. Trim Shorter End is ticked |
| Section Delete (D) | two corners. It cuts out what's between them |
| Draw > Circular Array | the number in all, the angle they spread over (minus is clockwise), then the middle |
| Draw > Array | the number of copies, then the points. The copies follow the pointer |
| Undo (Ctrl+Z) | several steps |
| See and change its settings (Ctrl+I) | the Info Box: layer, colour, points, length, area, line, material |

In the Info Box, the hand copies another object's settings ("Same As").

## 8. 3D

Click the 2D button. There are four windows: front, top, side, and a main one that's seen at an angle. New drawings open in the mode that was used last.

| To make | Do |
|---|---|
| Box (]) | two opposite corners, typed or clicked |
| Cylinder, cone | Solids menu: middle of the foot, a point on its edge, the top |
| Sphere, ring | Solids menu: the middle and a point on it; for a ring one more, for the thickness |
| Half sphere, tube, pyramid, rounded box | Solids menu **[macro]** |
| Join, cut away, keep the overlap | Solids > Solid Add (Ctrl+J), Subtract (Ctrl+U), Solid Intersect **[macro]** |
| Turned shapes | draw half the outline, select it, W, choose the axis, and click a point on it |
| Pulled shapes | select, X, then two points that far apart, Return |
| A surface between lines, or in four curves | Draw > Surface Connect, Surface Patch **[macro]** |

The goblet in `pictures/goblet.png` is one line of ten typed points, turned round the Y axis in 20 steps.

**Materials.** Options > Material sets it for what you draw next. For something already drawn, select that object alone, press Ctrl+I and choose from the list at the bottom. A typed letter goes to the next name that starts with it, so B gives Black, then Brass, then Brick.

**Looking.** Y, then drag, turns the view. Return ends it. Ctrl+W fits the window, and Ctrl+Shift+W fits all four.

**Shading (Tools > Shading, F8).** Phong is the best of three. Lines aren't shown unless you tick Line. The next change to the drawing brings the wire view back.

**Hidden lines (Ctrl+F8)** leaves out what's behind. Save As can store that view as a flat drawing.

There are up to eight lights, textures, and animation to AVI files **[read only]**.

## 9. Layers, groups, symbols

- L opens the layers: 1000 of them, with a name, a lamp to hide, a lock, and a colour or line type of their own. Make Current draws on it.
- The names stay for the next new drawing in the same sitting.
- Tools > Group Define makes a group **[macro]**.
- Any drawing can be a symbol. File > Load Symbol (Ctrl+F9) puts it in **[macro]**. The Symbol Library shows small pictures of symbols **[read only]**, but the trial package has none.

## 10. Files

| File | How | Remark |
|---|---|---|
| `.dcd` | Save | its own |
| `.dc` | Save As: DesignCAD 3000, 2000 or 97 | double lines come out as plain lines in 2000 and 97 |
| `.dc3`, `.dc2` | Save As | text files, 3D and 2D |
| DXF, DWG | File > Export | eight versions, from AutoCAD 2.5 to 2000. The versions were set by automation |
| IGES, WMF, RIB, VRML | File > Export | |
| WPG | File > Export | in the list, not tried |
| DWG, DXF | File > Import | a DWG came back right |
| IGES, HPGL, WMF, XYZ | File > Import | **[read only]** |

Its DXF files for AutoCAD 2.5, 2.6 and 9 have circles and arcs mirrored to the other side of the page. It shows them wrong itself when it imports them. Use version 10 or later.

Save As has ticks for a flat copy of the view, with or without hidden lines, and for only what's selected. An empty drawing can't be exported.

## 11. Macros and automation

- Tools > Macro Execute (%) runs a text file of commands and points. Tools > Macro Record writes one **[read only]**.
- Tools > Command History lists what was done, in words that a macro can use. Good for learning them.
- It also answers to automation as `DesignCAD.Application`. `tools/serve.js` keeps that open, and `tools/lib.js` has saving in every format.

| Trap in macros | What to do |
|---|---|
| 3D mode carries over to the next drawing | run a `2DMode` or check the number of views |
| Dimension settings stick | state them all, each time |
| A sphere's settings | `latitude` and `longitude` |
| Door, window, Hatch Fill, parallelogram | don't work as macro commands |
| Fonts | the True Type or Vector Font button in the Text box overrules the macro |
| Double lines | set `DoubleLineMode` and `DoubleLineStyle` by automation first |

## 12. What went wrong in practice

- Pressing V too soon after typing a width gave a wall of the wrong width.
- "STOREBENCHWORKSHOP": the Text box added each word to the last.
- The snap grid put a dimension on round numbers beside the wall. Gravity put it on the wall's points, and it read 90.000 exactly.
- "Br" in the material list chose Roof, as each letter starts again.

### Found while making the film

- Doors and windows don't cut a round double wall, only straight ones. The film draws an arc, leaves the gap, and puts the door in a straight wall that joins it.
- Circular Array counts the object that you start with. 11 over 330 degrees gave eleven posts, 33 degrees apart. 12 over 360 gave twelve, 30 degrees apart, and none on top of another.
- That box also keeps its axis, number and angle for the next drawing.
- A new drawing starts with the grid snap off. An outline clicked by eye came out .03 ft too high.
- Capitals are as tall as the text size, so lines of text one unit apart touch at size 1.
- Sweep doesn't work in a flat drawing. Switch to four views first.
- Solid Subtract by clicking took the base instead of the room that stood on it.
- What's drawn in black is light grey when shaded.
- The program starts flat or in four windows, whichever it was in last. With 3D on, clicks for a flat drawing go wrong.
- In Wine, the drawing goes black after a save until Ctrl+R, and Ctrl+Shift+W leaves the main window half drawn.
