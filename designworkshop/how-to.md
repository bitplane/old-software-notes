# DesignWorkshop Lite 1.8: how to work it

DesignWorkshop Lite is a 3D modeller for architects, by Artifice. You draw blocks, walls and openings straight into a perspective view. We used version 1.8 for Windows, in English, from 2000.

- We tried everything here on the real program, except lines marked **[read only]**. Those come from the maker's guide, or from a menu that we only opened.
- Places on the screen are pixels in a window of 1024x768, with 0,0 at the top left.
- Pictures are in `pictures/`, the feature table is `features.md`, sizes and times are in `size.md`, and our drawings are in `drawings/`.

## 1. Terms

- Its licence says "DesignWorkshop Lite is freeware. There is no registration process, no fee requested or required". It's copyrighted and may not be sold. User groups, hard disk vendors and online services may pass it on whole. Publishers of commercial CD-ROMs need written permission.
- **The one limit: a model with more than 100 solid objects can't be saved.** We saved 100 and were refused at 101. The licence also names about 1000 surfaces, which we didn't test. Bigger models still open, render and print **[read only]**.
- Everything else worked in the free version, exports included.

Where it came from: [DiscMaster item 16142](https://discmaster.textfiles.com/browse/16142), the disc of PC Format 112 from 2000, file `101/Creative/DESIGNWORKSHOP_LITE-WIN.EXE`, 8,054,797 bytes, sha256 starting `99afa46cfd80c794`. There are Macintosh versions too: 1.5 in items 12824 and 12775, 1.8 in item 21422, and 1.8J in item 10345. We didn't run those.

The set-up offers Typical US (feet), Typical Metric, Typical Japanese and Custom. We chose US.

## 2. The setup we used

- Wine 11, boxed in without a network, on a hidden screen of 1024x768, inside a Wine desktop of that size.
- **It needs a printer.** Without one it stops at the start. We added a plain PostScript printer to Wine.
- **It needs few fonts.** With all the fonts of the machine it crashed at the start ("DWApplication.cpp 1192"). With 29 it runs.
- **Start it twice.** After the first start in a new Wine session, the Object Info window and the bar at the bottom had no labels and no numbers, for over an hour. After we closed the program and started it again in the same session, they were all there, and they stayed. It was the same every time. If the Wine session ends in between, it's a first start again.
- The window manager must not use Alt with the mouse, because the program does.
- Help opens nothing under Wine.
- `tools/emulator` has the scripts for the machine that runs it. `dw` starts it, `again` starts it a second time, `m` works the mouse and keys, `nap` and `wake` freeze it between jobs. `tools/lib.sh` and `lib2.sh` turn feet into clicks, with `cam.py`. `dwread.py` reads the drawings.

## 3. The screen

The model window has three grids, a floor and two walls. The big arrow on the floor points north. **x goes east, y goes south, z goes up.** The start of the axes is in the middle of the floor. The floor is 50 feet square with a line every 5 feet.

The pointer is a crosshair in space. Moving the mouse moves it along the floor, or at the height where it was left. **Hold Alt and move the mouse to move it up and down.** It goes in steps of half a foot.

The bar at the bottom shows X, Y, Z, then E, S, V, which is how far it has gone since the last click.

The tools, from the top:

| x 22 | y | x 49 |
|---|---|---|
| Arrow | 108 | Snap to handles |
| Snap grid | 127 | Methods, which does nothing in this version **[read only]** |
| Line | 145 | Rectangle |
| Arc | 163 | Circle |
| Polyline | 182 | Text |
| Block | 200 | Poly-wall |
| Pencil | 218 | Eraser |
| Opening | 237 | Poly-opening |
| Eyedropper | 255 | Colour |
| Rotate | 277 | Draw on the plan |
| Trim | 295 | Draw facing south |
| Reshape | 313 | Draw facing east |
| Faces | 331 | Draw on any plane |
| Eye | 353 | Look, or Walk |
| Zoom out | 387 | Zoom in |

Between Eye and Zoom is the zoom in per cent. The Block and Poly-wall tools stay on until another tool is clicked. The others go back to the arrow.

## 4. Exact sizes

Typing is the way to get exact places. Tab goes to the next box, Return takes the numbers.

1. Choose a tool. Type `x`, then the place: `x 5 Tab 3 Tab 0 Return`. The crosshair goes there.
2. Press the mouse button and hold it. **Move it a little,** or nothing gets made.
3. Type `e`, then the size east, south and up: `e 10 Tab 6 Tab 8 Return`.
4. Let go.

This worked for blocks, rectangles, circles, arcs and walls. With the line tool it adds a corner in the middle, so draw lines with the mouse or as a polyline.

**Typed numbers don't work while a handle is dragged.** Use the steps of the pointer and read the bar. The steps are half a foot at first. Layout > Preferences > Dimensions changes them, and has feet and inches too.

- A block that starts above eye level needs the pointer above the horizon before you type. Otherwise nothing gets made.

## 5. Drawing

| To draw | Do |
|---|---|
| Block | drag a corner to the far corner, with Alt for the height, or type it |
| Row of walls | Poly-wall: drag the first one like a block, then click the far top corner of each of the next. Double-click the last one. The corners are mitred |
| Rectangle, circle, arc | drag from corner to corner. A circle has 16 sides, and an arc is a quarter of an ellipse round the place where you began |
| Line | drag |
| Polyline | click each point, or type `x` and its place. Click the first point to close it, or double-click to end it open |
| Solid from a flat shape | with it still selected, hold Alt, then press on a corner handle and drag up |
| Window or door | select the block, take Opening, and drag on its face |
| Opening of any shape | select the block, take Poly-opening, click the corners and then the first one again |

An open polyline that's pulled up gets a wall across its gap.

## 6. Changing

Click something with the arrow to select it. The filled squares are its corners and the open ones are the middles of its edges.

| To | Do |
|---|---|
| Move | drag it, or use the arrow keys for half a foot at a time |
| Change the size | drag a corner |
| Make a gable | drag the middle of one top edge to the centre, then the other one onto it |
| Tilt a roof | hold Alt and drag the middle of an edge up, for the lower and the upper edge |
| Move one corner | hold Ctrl and drag it |
| Move a face | Faces tool: click the face, then drag |
| Reshape a pulled-up shape | Reshape tool: drag the middle of any edge |
| Turn | type the angle in Object Info, or drag with the Rotate tool. It turns half a degree for each pixel sideways. Choose the plane first: plan, south or east. Press on the piece, because a press on empty ground drops the selection |
| Slope the top of a wall | point at the middle of its short top edge, space, hold Alt and drag up |
| Cut in two | Trim tool: drag a line over a face. Both halves stay |
| Turn a block into four walls | Edit > Wallify, with a thickness |
| Stretch something to the next thing | Arrange > Fit Object > Upward, and so on |
| Scale | Edit > Scale, in per cent for each direction. The north-west bottom corner stayed where it was. The guide says that the middle does |
| Mirror something in its place | Arrange > Flip East-West. We tried only that one of the three |
| Copies in a row | Edit > Duplicate Linear: how many altogether, and the distance |
| Copies round a point | Edit > Duplicate Circular: how many, the angle, OK, then click the centre |
| A ring with mitred joints | Edit > Duplicate Mitered, in the same way |
| Name something, or change its phase or material | the Object Info window |

**Press space to jump to a handle.** Point near it, press space, and the crosshair sits on it. It works on the handles of what is selected.

**On thin pieces, read the bar after the space.** The middle of the end of a 2-inch wall is 1 inch from both corners. With steps of 2 inches, space always took a corner, and dragging a corner up lifts the whole top. With steps of 1 inch it found the middle. Near the height of the eye, one pixel is several inches, so it also depends on where the wall stands in the view. We got this wrong in a whole recording, because the flat top didn't show from the front.

## 7. Phases, colours and materials

- Phases are its layers. A new model has 22, such as Roofs, Glazing and People. Layout > Show Phases opens the list. The tick is the phase for new things, the second column locks, and the third hides. **Click Apply afterwards,** or nothing happens. Things on a hidden phase are left out of the DXF and 3DMF.
- Double-click the colour square to choose a colour. It goes to what is selected, and to everything drawn later.
- A material comes from the list in Object Info. There are 157: bricks, roofs, floors, glass, paint, plants, and lamps. A block with a lamp as its material is a light **[read only]**. We saw it turn white.
- In the list of materials, a letter jumps to a name and shuts the list. After that, the arrow keys move the piece. Open the list again and click.
- **A material goes to one selected piece only.** With several selected, the box shows its name, but the file had none for them. New pieces take the last material that was chosen.
- Materials show only in Lights & Textures. The other views show the colour.

## 8. Looking at it

| Key | View |
|---|---|
| Ctrl+J | plan |
| View > Elevation | north, south, east, west |
| Ctrl+K | perspective |
| Ctrl+Alt+K | axonometric. It did nothing from an elevation, so go to the perspective first |
| Ctrl+Y | wire frame |
| Shift+Ctrl+R | hidden lines. With shading on, it puts lines round the shapes |
| Ctrl+R | shading |
| Ctrl+Alt+R | shading with shadows, in a few seconds |
| Ctrl+= | Lights & Textures, in a window of its own |
| Ctrl+Alt+J | cut open. It showed nothing until the cut goes through the model. Again for off |
| Ctrl+T | save the view under a name, at the end of the View menu |

**The best view: stand in front of it.** Take the Eye tool and type `x`, then a place at the height of a person, such as `-10 Tab 20 Tab 6 Return`. Double-click Eye to fit the whole model in. Drag with Eye to go round it.

In Lights & Textures the walk tool is on from the start. The arrow keys walk and turn. **Don't click the walk tool there.** That switched to the arrow, and then the arrow keys push the model about.

Arrange > Sun & Shading Settings has the latitude, date and hour of the sun.

## 9. Files

| To | Do |
|---|---|
| Save, open | Ctrl+S, Ctrl+O. Files are `.dw` |
| DXF | File > Export 3D, or Export 2D. It opens a name box only |
| Drawing as a PICT | File > Export 2D > PICT Drawing. The grid is in it |
| Picture | in Lights & Textures, File > Export 2D > Pixel Image: BMP, JPEG, GIF, PCX, PNG, TIFF or PICT. We only made a BMP |
| 3DMF | in Lights & Textures, File > Save As. Both kinds in the list wrote text |

We saved a drawing, closed the program, started it again and opened the drawing.

**Turned pieces lose their true length in Object Info once the file has been closed.** Before that, a brace of 8'4" at 22.5 degrees shows its length, and its angle as 337.50. After opening the file again it shows 7'11" by 3'8" and an angle of 0, which is the size of the box round it. We saved it again and compared the two files. All corners and all `UVW` lines, which hold the turn, were the same. Only the path at the top changed, and each `Name:` got a space after it. So nothing is lost in the file, and a reader can measure the length between two corners.

## 10. Traps

- **Notes and pencil lines aren't saved.** They're only on the screen.
- The box for a note opened behind the main window under Wine. The menus go grey and the program seems stuck.
- A name typed in Object Info keeps the keyboard. Our next shortcut's text went into the name. Click the arrow tool first.
- Press Alt before the mouse button, not after. Otherwise the thing moves sideways a little first.
- A drag that misses a handle moves the whole thing.
- An opening begins where the mouse is after its first small move, half a foot or a foot from where you pressed. Read the bar.
- With steps of 1 inch, an opening whose first small move goes up starts an inch higher. A first move sideways starts it at the right height.
- **An opening takes no typed height** in Object Info. The old number comes back. Dragging it works.
- Object Info shows one size for a group. Read the pieces first.
- To look out from inside, set the look point first and the eye second.
- A trim line must start and end inside the face. From edge to edge it did nothing.
- The centre of a circular copy is taken at the height of the crosshair, so it can land a few feet off. Type a `z` of 0 first.
- A mitred copy needs its centre in line with the block, east-west or north-south. Otherwise nothing happens.
- After the first look round in Lights & Textures, closing it asks to save.
- A file that's opened while windows are maximised is drawn in a corner of the window. Restore the window and maximise it again.
- Clicking a corner in an elevation takes the whole side of a block, and not only the top edge.
- Importing its own DXF brought in the names of the layers and no objects. We tried three. Importing its own PICT brought in nothing.
- The program once ended by itself, between two of our tests. We don't know why, and nothing was lost.
- The crosshair leaves lines behind on the screen. A change of view clears them.

## 11. Not tried

Printing, backgrounds, Merge File, saved walks, the sun study, working orientations, moving the cut planes, Align, projection lines, Purge Materials, the eyedropper and the eraser. We didn't try the metric set-up or the Macintosh versions either.
