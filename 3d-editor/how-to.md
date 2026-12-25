# 3D Editor 2.16: how to work it

3D Editor makes 3D scenes on Acorn's RISC OS computers, for a renderer or a ray tracer to turn into pictures. We used version 2.16 of 1994, unchanged, from `3deditor` (1,287,517 bytes, sha256 `bc65265f2024`), DiscMaster item 6363. The same file is on seven more CDs.

- Everything here was tried on the real program, except lines marked **[read only]**, which come from its manual.
- The feature table is `features.md`. Counts, film length, traps for filming and subjects are in `size.md`. Our test drawings are in `drawings/`.
- The guide, `docs/3d-editor.md` in oldcad, has the commands one by one. Here is what it leaves out.

## 1. Terms

Copyright 1993 and 1994. This version may be copied free if it's whole and unaltered, with all of its documents, for no more than a reasonable charge. It may not go with commercial packages or on magazine disks without permission. No time limit, key or reminder.

It's written in BASIC. You can list it, which is how some of the file format was found. Our copy was never changed.

## 2. Setting up an Acorn from nothing

An Acorn needs an emulator and a copy of RISC OS. Both are free. RISC OS Open gives away version 5.30 for the Risc PC, and RPCEmu runs it.

1. Get the source of RPCEmu 0.9.5 (`rpcemu-0.9.5.tar.gz`, sha256 `4e4624641cd1`). Building it needs Qt 5 with its multimedia part.

        cd src/qt5
        qmake
        make

   That makes `rpcemu-recompiler`. Put it into an empty folder, with the folders `poduleroms`, `netroms` and `roms` from the archive.
2. Get the IOMD ROM, `iomd.zip` (sha256 `69defdaa0429`), from [RISC OS Open's downloads](https://www.riscosopen.org/content/downloads/common). Its 4 MB ROM file goes into `roms/` with the name `riscos`.
3. Get the hard disk image `hd4.zip` (sha256 `2d0ae90df941`) from the same page. Copy what's in it into the folder `hostfs/`. This folder is the Acorn's disk. Whatever you put there shows up on the Acorn, and the other way round.
4. Write `rpc.cfg`:

        model=RPC610
        mem_size=64
        vram_size=2
        sound_enabled=0
        network_type=off
        cpu_idle=1
        mouse_following=1
        mouse_twobutton=0

   With `mouse_following` the Acorn's pointer goes where yours goes, and nothing has to be captured.
5. Start it in that folder. The desktop is there after about 25 seconds.

### File types

RISC OS keeps the kind of a file beside the name, as three hex digits, not in an ending. In `hostfs/` the type is written after a comma: `chair,050` is a file called `chair` of type 050, a 3D Editor scene. Draw files are `aff` and text is `fff`. Without the comma part a file is taken for text, and a program won't load it.

### Unpacking 3D Editor

`3deditor` is an ArcFS archive, type 3fb. ArcFS itself isn't in RISC OS. `tools/arcfs.py` unpacks it on Linux, with the types put after commas:

    python3 -I arcfs.py 3deditor OUT

Copy `!3DEditor` from it into `hostfs/`. A folder whose name starts with `!` is a program. The other folders have the manual, eight example scenes and their Draw versions.

`tools/boot.sh` writes a small start file so that the Acorn opens in 1024 by 768 with the right folders and with 3D Editor running.

## 3. RISC OS for somebody who has never seen it

- **Three mouse buttons.** Left is Select. Middle is Menu. Right is Adjust, which does a second thing, such as adding to a selection.
- **There's no menu bar.** Press the middle button over a window to get its menu. Go right over an arrow to open the next one. It only opens once the pointer reaches the arrow itself.
- **The bar along the bottom** has disks at the left and running programs at the right. Click HostFS to see the disk.
- **Double-click a program and no window opens.** Its icon comes onto the bar. Click that icon to begin.
- **Hold Shift and double-click** a program to look inside it.
- **Saving is dragging.** A save box shows an icon and a name. Type a name, then drag the icon into an open disk window. Clicking OK with only a name in the box gives an error, because it doesn't know which folder. Typing the whole path works: `HostFS::HostFS.$.Drawings.chair`, then Return. The path is disk, `$` for its top, and dots between the folders.
- **Loading** is a double click on the file, or dragging it onto the program's icon.
- Return in a box goes to its next field. In the last field it means OK.
- Ctrl-F12 opens a command line **[read only]**.

## 4. The screen of 3D Editor

- The white main window. Its title has the file, the object being edited in brackets, the view, the zoom, and a star when something isn't saved. A yellow title bar marks the active view.
- The tools at its left, two wide and eight high.
- The info box below it, which changes with the tool.
- In the info box, a raised button with numbers opens a box where you type them. The round compass moves things by the step size. The dotted square shows the grid, and the padlock locks to it.

| Left | Right |
|---|---|
| Select | Rotate |
| Scale | Fit to a box |
| Twist | Taper |
| Object | Viewer |
| Zoom | Colour |
| Light | Matrix |
| Plane | Mesh |
| Extrude | Sweep |

## 5. Axes, numbers and turning

- x right, y up, z away from you. All whole numbers, without a unit. At 100 % two units are one dot.
- The view window shows x -430 to 430 and y -258 to 258 at first, at 100 % in the XY view.
- In the Rotate box, X, Y and Z are directions, not axes. X turns about the y axis, Y about the x axis, Z about the z axis. The manual says so too.
- 35 in Z turns anticlockwise in the front view. 35 in X brings the right end towards you. 35 in Y brings the top towards you.
- Scale is a factor, such as 0.85. Mirror just makes one of them negative.
- The viewer's distance is in units, like everything else: -7000 is 7000 in front. It always looks at 0,0,0. From so far off there's little perspective, so type a smaller number to see any.

## 6. The tools, one by one

**Plane.** Four buttons with the corners, starting at the bottom left and going clockwise. With nothing selected, picking the tool makes a new plane at once, 100 by 100 at 0,0,0.

**Matrix.** Asks for the number of faces first. Click into the fields, as they don't have the cursor. The points are then numbered by column and row.

**Extrude.** The outline is seen from above, so its x is x and its up is z. The depth goes up along y from 0.

- A point within 8 units of another one only picks it. That's why the outline can't be closed by clicking on the start.
- Circle puts n points onto a circle, with the last on top of the first. So n is one more than the number of sides.
- With lids, the outline has to be such that lines from its middle to every corner stay inside.

**Sweep.** The line down the middle is the y axis. Points go to the left of it. The result starts at the left and goes round.

- The y shift is for every face, not for the whole turn. 8 faces with 60 climb 480.
- The drawing space ends at about x -616 to 616 and y -467 to 467, at any zoom. Draw bigger or smaller and use Scale.
- A point on the middle line needs the lock, and a click slightly to the left of the line.
- 720 degrees with 20 faces and a y shift of 10 makes two turns of a spiral.

**Mesh.** Select planes and press Ctrl-I. Corners in the same place become one point. In the Mesh tool: new plane, delete plane, snap together, split apart.

**Colours.** The box that shows the colour's name opens a menu: New, Edit, Delete, No Colour, and the list. The box for editing is taller than it looks, so scroll it. From the top: diffuse, mirror, specular with its coefficient, transmission with its refractive index, faceted or smooth. Click a colour patch to type percentages.

**Lamp.** It has a place and an aim in its info box, and the rest behind Lamp Data. On the screen it's a small crossed square. When it's selected, a line shows where it points.

**Preview.** In the View menu. It fills the faces, on a black screen of its own, and any key goes back. It shows the view that's active.

- Without a lamp every face has its plain colour. With one, faces get darker the more they slant away from its light. Only the first lamp counts, we read that in the program's listing, and nothing throws a shadow.
- The black behind the drawing can't be changed. A plane as a floor helps.
- Faces are painted from the back to the front, sorted by their middle. So a floor has to go far enough back for its middle to be behind everything that stands on it. Otherwise it covers the feet.
- With the viewer among the faces, the picture ends up as giant faces, one over the other. What's behind the viewer isn't cut off. Delete an object for a moment to look past it.

**Lines in colour.** F6. In a screen mode with 256 colours, percentages in steps of 20 come out right. 75,75,70 was pink.

**Moving everything.** Ctrl-A, then the button with the numbers, and type how far.

**Objects.** Return in the name field makes the object and goes into it. To get out, choose Root from the arrow and press Edit. The Place button puts one at 0,0,0, and then its position can be typed.

## 7. A clean empty scene

The maker's empty scene has pieces of the program's own code in its spare bytes, behind the names of the colours. Every scene made from it carries them. To get rid of them with the program itself:

1. Rename each of the four colours to a name of 19 letters, OK. Then again to the name you want.
2. Click Faceted in each before OK. Otherwise a stray number is saved there.
3. Do the same with Root, with 10 letters.
4. Save it, and start from that file each time by double-clicking it.

`drawings/empty.050` is such a scene.

## 8. Where it goes wrong

- **After dropping a scene onto an open one**, its objects and colours are in the lists, with a second Root. Saving does nothing after that, and the program hangs when you press Discard, three times out of three. RISC OS programs share the computer, so the whole desktop stops, and the emulator has to be restarted.
- **After Copy or Cut** it hangs in the same way when the scene is closed. We tried Copy with Paste, the same with Clear after it, the same with a save after it, and Cut alone. All four hung. A scene with a face deleted by the Delete key closed as it should. The save itself was good.
- **The first face in an object.** Make a new object, draw a face in it with the Plane tool, and it's shown about five times too big and turned by 180 degrees. Extrusions are fine. The numbers in the info box and in the file are right. After going to Root and back it's right on the screen too. If the scene already had a face in Root, drawn since it was opened, it doesn't happen.
- **Delete, in the menu beside an object's name**, asks whether you're sure. After Delete, the program is gone from the bar, without a message.
- Make root puts up a box with "1" in it. The object is the main one after that, at number 0 in the file.
- An object placed inside itself didn't show, and nothing else happened. We didn't look into the file.
- **A sweep that starts where the last one started loses its first point.** A stool with its foot at -150,0 came out without a foot, after a cord that began at -150,0. It did so four times out of four, at any speed. After a cord from -100,0 the foot was there.
- Making a new colour doesn't paint the selected item. Pick the colour from the list afterwards.
- "Convert to mesh" is always grey.
- The arrow in the colour box, for going to another colour, mixes up the surface type.
- OK on a shiny colour copies the specular values into the transmission. `shiny1` and `shiny2` show it.
- A deleted colour leaves an empty line in the table, and adds a stray record at the end.
- Double-clicking a scene while another is open starts a second copy of the program, with a second cube on the bar.
- Barndoors can't have numbers below 0.
- With the viewer inside the drawing, the menu didn't open while the program was still drawing its lines. Wait a few seconds.
- A lamp's aim box starts with the lamp's own position in it, not the last aim.

## 9. Our tools

They are in `tools/`. `make.py` draws all the test scenes by mouse and keyboard, `stools.py` the practice piece, `tries.py` the smaller questions. `3d-editor.py` reads a scene, and `compare.py` and `exports.py` check it against the screen and the exports. The reader's picture and the screen had the same lines, but for one view: the perspective of `lampdeep`, where the viewer is inside the drawing.

`film-script.txt` and `film-steps.md` are for our film about the lampshade, and `film-picture.md` has its sizes. The tools for it are in `tools/film/`.
