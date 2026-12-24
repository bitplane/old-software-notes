# ArCon+ 5: how to work it

ArCon+ is a Windows program for designing houses. You draw a plan in centimetres, and it builds the house in 3D. By mb Software and Eleco Software. We used version 5.04, English, from 2004.

- We tried everything here on the real program, except lines marked **[read only]**. Those come from its manual, or from a menu or window that we only opened.
- Places on the screen are pixels in a window of 1024x768, with 0,0 at the top left.
- Pictures are in `pictures/`, the feature table is `features.md`, sizes and times are in `size.md`, and our drawings are in `drawings/`.

## 1. Terms

- A trial from the maker. Its ReadMe says "ArCon 5.0 allows you to use the FULL version of ArCon as a 30 day evaluation". Unlocking cost £150.
- The licence is for one user on one computer, with one backup copy. It forbids passing the program on, taking it apart and getting round its protection.
- No key is needed. A notice at each start shows the days left and a serial number. **Keep that notice out of films and pictures.** Click Continue.
- Saving and every export that we tried work in the trial.
- We first started it on 24 December 2026, so ours ends about 22 January 2027. The count wasn't touched, and mustn't be.

Where it came from: [DiscMaster item 13390](https://discmaster.textfiles.com/browse/13390), the disc "Homebuilding & Renovating - Design Your Dream Home", a magazine's disc from 2004, file `ArCon.exe`, 201,768,960 bytes, sha256 starting `b4a5b7157c09d160`. The disc also has a demo that can't save or print.

## 2. The setup we used

- Wine 11, boxed in without a network, on a hidden screen of 1024x768. The program runs as it is.
- **Don't use Wine's virtual desktop.** The small panels of tools never show in it. Use a plain window manager and switch off Wine's window frames (`Decorated=N`).
- F keys do nothing in our setup, though the manual and the tooltips give them. Use the icons.
- `tools/emulator` has the scripts for the machine that runs it. `ac` starts ArCon and passes the notice, `m` works the mouse and keys, `nap` and `wake` freeze it between jobs, `quit` leaves it. `tools/lib.sh` turns plan centimetres into clicks. `tools/acp.py`, `recs.py` and `check.py` read the project files, `wrl.py` measures a VRML.
- After a crash it offers the automatic save at the next start.

## 3. The screen

It has two modes. **Construction mode** is the plan. **Design mode** is the 3D view. Icons at 185,63 and 197,63 change over. Each change takes a few seconds.

In the plan, the tools are in a column at x 20. The ways to use the chosen tool are at x 49, from y 122 down. The line at the bottom says what the thing under the mouse is, and shows the position in centimetres.

| Tool | y | Tool | y |
|---|---|---|---|
| Select | 92 | Pillar | 329 |
| Wall | 122 | Chimney | 352 |
| Round wall | 145 | Roof | 382 |
| Beam | 168 | Dormer | 405 |
| Door | 192 | Skylight | 428 |
| Window | 215 | Solar cell | 451 |
| Stairs | 238 | Panel | 474 |
| Wall cutout | 261 | Plot and terrain | 504 |
| Ceiling cutout | 283 | Guideline | 533 |
| Block | 307 | Text | 557 |
| | | Dimension | 581 |
| | | Section | 602 |

**Three ways to click a tool.** A click takes it. Holding the button down, or resting on it for 0.4 seconds, opens a panel with its kinds: slide to one and let go. A right click opens its settings. So move the mouse away after a click, or the panel covers the plan.

On the first screen of a new project, a plan centimetre is 0.31873 pixels. The 50 cm grid point x,y is at 171.4 + 0.31873x, 630.4 - 0.31873y. Points that don't snap are at 166.6 and 626.7. After a visit to the 3D view, the plan is 15 pixels lower and 2 to the right.

## 4. How drawing goes

File > New asks for the first storey's sizes, then shows an empty plan. Click points. They snap to the grid and to other walls.

| Object | Clicks |
|---|---|
| Walls in a row (49,122) | corner after corner, then back on the first |
| One wall (49,146) | start, end |
| Circle of walls | middle, then the radius |
| Arc of walls | start, end, a point that it goes through |
| Door, window, wall cutout | one click on the wall. It sets the left end |
| Straight stairs | start, end of the run, then the side for the width |
| Roof (49,146) | one click on an outer wall. It finds the outline by itself |
| Roof (49,122) | two corners. The free roof has one more way, with any number of corners |
| Dormer | the two ends of its front, on a roof. The terrace takes a third for its depth |
| Pillar, chimney | its low left corner |
| Block (49,122) | its middle. The next two ways are two corners, and any outline |
| Section | two ends of the line |

Stairs, roofs, dormers, beams and blocks open a window with their sizes after the last click. **Escape closes the window. The Cancel button also drops the tool.**

**Typing sizes.** The number switch at 49,738 opens fields for exact lengths while you draw. It's remembered for each way of drawing, and it moves the page up by 37 pixels. In the windows, Tab goes on to the next field but doesn't pick out the old number. Press Home, then Shift+End, then type. Some fields have a small button beside them, which takes a Tab of its own.

## 5. The parts of a house

**Storeys.** In the Floor menu: New top floor, New floor above current, New bottom floor, Edit, Delete, and which ones show. The window has the name, height, floor space, ceiling thickness, suspended ceiling, and the level above ground. A new storey can take over nothing, everything, or only the walls. "Floor plan only" is the default and the most useful. The attic of the practice house was named "1. Attic" by the program.

**Walls.** The panel has 36.5, 30, 24, 17.5, 11.5, 10 and 8 cm, and a virtual wall, which divides a room and has no body. Double-click a wall for other sizes, colours and hatching. A wall is as high as its storey. It can't be given a height of its own.

**Doors and windows.** Right-click the tool, type width, height and height above the floor, then click along the wall. What you type counts from under the floor covering, so 91 gives a sill of 90 on the ground floor. In an attic with 8 cm of floor it gave 83. The plan shows the true one, as "SH 83".

**Stairs.** 17 icons: straight, L, U, winding, curved, spiral, ramp, free outline, and one more that we didn't open. All but the spiral and the ramp come in wood and in concrete. The clicks set the length. The window then has steps, tread, height and width. They depend on each other: typing 15 steps with a tread of 30 made the run longer than we clicked. So click the run, type the steps, and leave the tread alone. There is a ceiling cutout tool for the hole above them. We didn't check whether the stairs make their own.

**Roofs.** Free, pent, gable, hipped, part-hipped, mansard gable, mansard hipped and barrel. The window draws the profile, with overhang, pitch and height at the wall for each side, and a small preview. "Advanced" opens the Roof Editor, where each side gets its own kind **[read only]**. When the storey is too low for the roof, it warns that the gables may be incorrect or missing. Make the attic high enough: 450 did for a roof of 45 degrees over 6 metres.

**Dormers.** Flat, pitched, triangular, trapezium, hipped, barrel, bat and terrace. They need a roof under them. If the front is on the line of an outer wall, a message says that the two overlap. We kept it, and the windows then looked blocked from outside in the 3D view.

**Pillars, chimneys, beams, blocks.** "To next ceiling" makes a pillar or chimney fit its storey. A chimney needs one piece on each storey. In the beam's window, the Tab after the depth lands on a button.

**Rooms.** They appear by themselves inside closed walls, with a number. Double-click the name for the room's name, note, area and volume. Rooms can be put together as apartments in the Apartment menu.

**Several buildings.** Building > New. Each has its own storeys and ground level.

**Plot.** The terrain tool draws the plot, areas around it and high points. The ground slopes from the high point by itself. After a high point's height comes a question whether it's right. Answer it, or all later clicks are lost.

**Notes.** Text, dimensions, guidelines and sections. Dimensions snap to the faces of walls. A section opens its own window. When a section is wanted, draw it last, and look at it from the Window menu.

## 6. The 3D view

- The house stands there finished, seen from above, with the program's roof tiles, plaster and grass.
- **Moving:** switch on Walkthrough, 150,97. Hold the left button in the picture and move: up goes forward, sideways turns. We only made small moves with it. Dragging without it does nothing.
- The icon at 357,97 asks for a name to save the view under.
- **Looks:** hold the icon at 98,93. Wire frame, plain colours, colours with textures, the same in better quality, hidden lines, and one more line style.
- **Raytracing:** the lightning at 121,93. Real shadows and glass in under 8 seconds. They go when the view changes.
- **Catalogue** at the right: furniture, colours, textures and materials in folders. Double-click a folder. Drag a colour onto an outer wall, and all the outer walls that we could see change with it, on both storeys. Drag slowly, with a pause at the end, or nothing happens. A folder can't be dragged.
- **Furniture:** drag it in, then double-click it for its size, its height above the floor, and mirroring. "Allow distortion" must be ticked to change one size alone. Icons at the left turn it by 90, 45 or 30 degrees.
- File > Save as picture offers BMP and other kinds **[read only]**.

## 7. Files

- Projects are `.acp`. Save As is `Alt+F`, `A`. Our projects were 21 to 53 KB.
- Open with the icon at 42,63. `Alt+F`, `O` didn't work. The question whether to save the old project comes after the new one is picked. Answer it with the mouse.
- File > Export as, from the plan: EMF, VRML, MB Exchange, HPGL, DXF and PCF. PCF asks for a folder and writes `0000.pcf`, `0001.pcf` and so on, one text file for each storey, with walls and openings in 3D.
- **The DXF is only a flat plan, with all storeys on top of each other and a layer for each.** It has walls, openings, dimensions and text. Roofs and stairs are missing. Hiding a storey changes nothing.
- The HPGL has only the storeys that are shown. Floor > Visible floors sets that.
- The MB Exchange file is text, and has the plan with the roof, its timbers, the stairs and the outlines of the furniture.
- **VRML has the whole 3D model.** Three boxes leave out textures, objects and lights, and all three are ticked at first. "Without objects" leaves out the ground too. With textures, it writes a JPG for each beside the file.
- In the 3D view, File > Export offers DXF too. We picked it once and no file came.
- An export counts as a change, so the program asks to save afterwards.
- **File > Send starts a mail assistant.** Stay away from it.

## 8. Traps

- Close each message before the next click. Clicks elsewhere are lost without a sound.
- Once, the plan stopped taking the mouse until a restart. We had pressed `Ctrl+N` and typed blind just before.
- Doors in walls of 11.5 cm or less need an exact click. Turn the zoom up.
- Furniture dragged onto an upper floor can sink through it, by about a metre in ours. Double-click it, take the tick off "Adjust height ('after free fall')" and type 0 as its height above the floor.
- When a storey gets higher, the program asks whether to delete doors "that do not fit", though they do. Answer No.
- Windows and doors under a roof bring a question about overlapping another one, each time. Answer Yes.
- A dormer whose front is on the inside of an outer wall gets a window with the wall behind it. Put its front on the outer edge, set 0 windows, and place an ordinary window in the wall.
- Type the heights in the view position window. "Define with mouse" there hung the program in Wine.
- The title block at the lower right holds the project's name and the date. Project information has fields for an owner and an architect, which we left empty.
- The exports remember the last folder. VRML and the others don't share it.
- Solar cells: one click on a roof placed nothing. We didn't learn them.

## 9. Not tried

Printing, macros, templates, objects of one's own, lights, recording a walk, wood construction, loading and saving single buildings, most of the Roof Editor, panels, sun and time of day, the cost estimate and room lists. We opened the last two. The estimate works out a price from the volume.
