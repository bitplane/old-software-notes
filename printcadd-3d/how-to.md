# PrintCADD 3-D 1.09: how to work it

A shareware 3D drawing program for MS-DOS, July 1992. We used it unchanged, from `h110.zip` (676,407 bytes, sha256 `6482411bc071`), DiscMaster item 10594.

- Everything here was tried on the real program, except lines marked **[read only]**, which come from its manual.
- The guide, `docs/printcadd-3d.md` in oldcad, has the commands one by one. This page has what it leaves out.
- `features.md` is the feature table. `size.md` has counts, film length, filming traps and subjects. Our test drawings are in `drawings/`.

## 1. Terms

- Start screen: "This a user supported software. It is not a free product nor is it in the public domain. You may use this product on a trial basis. After a trial period you must register this product by sending $75.00".
- No limit, no key. The reminder is one screen at each start, and any key closes it.
- From the documents: commercial users register within 30 days. Pass it on unaltered. A distributor who charges needs permission, which members of the shareware association have, and may ask at most $12.50.
- Copyright 1990, 1991. The version box says `V 1.09 CoPr=N EMS=N 286=N`. The documents list 8 builds, and this is the plain one.

## 2. Setting up

1. `PRCSHARE.EXE`, `HELP.EXE` and `SAMPLE.EXE` are self-extracting LHA files. We unpacked them with 7-Zip, and kept them apart from our drawings.
2. DOSBox-X: a VGA PC at a fixed 25,000 cycles, no sound. With no `PRCAD.DEF` it starts in 640 by 200 and asks for the screen.
3. In VGA the letters are the PC's own 8 by 8 ones, on 80 columns and 60 rows, so they can be read off the screen.
4. For the mouse the emulator has to hold the pointer: `autolock=true`, `mouse_emulation=locked`. The first click only catches it. 20 dots of mouse are 3 grid steps.
5. **Set `System`, `Directry`, `Drawing` to a folder of its own first.** See 4.

## 3. The screen

- Top line: menu names or the question. In Cad/cam it shows the layer, `Els` (points), `Surfs` and the font. `Surfs` isn't a count of the file.
- Each window has a line with its letter, zoom, projection, turns and size.
- Bottom line: x, y, z of the cursor, and D, the distance from the last point.
- The colour box at the top left is the fill of the next face.
- Blips, big crosses at typed places, are on at first. `Vars`, `Blipmode` turns them off, and it stays off.

## 4. Saving, tested

As it comes, `Optimise` is off. The program writes every line straight into the drawing, `Quit` asks nothing about saving, and the drawing is there afterwards. `System`, `Directry`, `Optimise` turns it on, also with just Return on the folder it suggests, which is the program's own. Then `Quit` asks "Save Current Edits?".

| Drawing and Optimise folder, with Optimise on | Answer | What happened |
|---|---|---|
| different | Yes | saved |
| different | No | the old file is as before |
| the same | No | a new drawing is gone, and one that had been saved before is gone too |
| the same | Yes | gone |

We tried the last one three times, twice of them with a fresh copy of the program. **An earlier version of these notes said that the program comes like this. That was our mistake:** we had pressed Return on every line of `Directry` in the fresh copy, and that turned `Optimise` on. `PRCAD.DEF` says `On` or `Off` near its end. The `.GVF` is there, complete, while the question is on the screen, and is gone after the answer. The `.LYR` stays. We think that it copies the file onto itself and then deletes the working copy. This was in the emulator's own DOS. A real DOS wasn't tried.

The `.LYR` is written beside the drawing. `Load` looks for it in the program's own folder, not in the `Optimise` folder: with `Optimise` in a third folder it was found in the program's, and with the drawing in a third folder it wasn't found.

A new drawing that's dropped with No leaves its `.LYR` behind. The next new drawing with that name then starts with those layers, and a layer made again is in the list twice.

Turning a layer off goes into the `.LYR` at once. After `Quit` and No the drawing was as before, but the layer was still off in the `.LYR`. We saw it with two drawings.

## 4b. Seen while planning the film

- `3ptArc` through three points with the same x wrote dots of the screen into the file as coordinates. `ptRadcirc` with the axes set to the view was right.
- `Thickness` goes along the user's z axis, not the drawing's.
- `Sides` for an arc doesn't take 2. It stayed at 16.
- With 168 shapes, `Centresort` took 4 seconds and `Truesort` 32. `Centresort` drew the inside of an arched doorway wrong, and `Depthsort` was much worse.
- `Stretch` moves the corners in the box through the whole depth, on the layers that are on. A size drawn before it keeps its number.
- After the axes are set to a view, their zero is the middle of the window.

## 5. Keys and menus

- Pressing the same letter again goes to the next command with that letter. In `Directry`, D is `Drawing` and then `Disp list`.
- After a command the highlight stays in the lower half of the menu. Escape goes back to the upper half.
- In `Vars`, `Zoom` and others, a toggle changes at once, without a question.
- Boxes for a group and window corners are moved by dots, not by grid steps: 1 dot with an arrow and 10 with Shift for groups, 8 and 80 for windows. Typing a place isn't possible there.
- `Point off screen !` means that nothing was entered.

## 6. View and perspective

- Turns: x, then y, then z. x and y counter-clockwise, z clockwise.
- Perspective makes a point at z after the turns d / (d - z) times as large, d being the viewing distance. 200 inches for a thing of 80 looks natural.
- Clipping distance is from the eye. 10 cut nothing.
- The dotted white line is the edge of the drawing's limits, and it shows after zooming.
- Up to four windows. They lie on top of each other, and `Rdrw`, `regenAll` tidies them (seen).
- Setting the zoom with a new centre left a dotted white line from the old edge on the screen. `Redraw` kept it, and `regenAll` removed it.

## 7. Shapes

- `Thickness` makes one face for each edge and a copy on top. All are separate afterwards.
- `Stretch` takes every corner in its box, at any depth, also the letters and lines of sizes. Ours moved the digits of a size inside the oven and left its inch mark behind.
- `Revolve` leaves the outline as lines at each step, as well as the faces. 16 steps of a line with 7 pieces gave 112 faces.
- `2ptCirc` with ends at different heights gives a circle whose radius is half of the distance in space.
- Circles start at the right and go counter-clockwise, seen from above.
- Lines that weren't ended as a surface are saved and shown too.

## 8. Hiding

- `Quickhide` paints faces from far to near. `Hiddenline` does the same without colours. `Lastsort` uses the order of the last time.
- `Centresort` went wrong with a hole and where long rails pass a short post. `Depthsort` wasn't better than `Truesort` in the drawing where we compared them.
- Letters and other open surfaces hide nothing.

## 9. Printing

- `printFile`, `Touchup`: after the second piece the program flicked between two menu lines and took no key. We had to stop the emulator. We had pressed keys while it was saving, which may be the reason.
- `printFile`, `Continuous`: fine, with `Linehide` and `Truesort`. 219 KB at 180 dots per inch, and about two minutes. A few short stray lines are left in the picture.
- The list of printers was empty until the maker's `.PRD` files lay in the program's folder.
- `printFile` asks for `Nohide`, `Shadehide` or `Linehide`, then for the sorting, like `Quickhide`. `Shadehide` with no shading set gave a solid black oven.
- It redraws the picture 8 or 9 times and prints a part each time. With `Linehide`, the parts of the oven didn't fit each other: some lines were missing and some that should be hidden were there. A plot has all lines, with nothing hidden.
- `Touchup`, the first choice after the size of the file, wasn't tried again.
- `.PFL` holds the printer's own codes. `tools/pfl.py` draws it.
- `Output`, `Driver` makes a new printer driver. Escape goes through all of its questions, one by one.

## 10. Macros

F3, a name, the keys, F3, `Stop`. F4 plays it. Ours drew a rectangle again. A `.MAC` has 12 bytes for each key. `PRCAD NAME.MAC` runs one from DOS **[read only]**. `Timer` adds pauses **[read only]**.

## 11. Problems that we had

- **The wrong thing got thicker.** Three rails above each other share an edge in the plan, and the program offers the lowest. Work in a turned view, and take an edge that stands alone. The drawing on disk is always up to date, so a script can look at it after each step.
- **A pentagon was filled wrongly.** Its centre came from Escape.
- **A part had a side missing.** Its outline was closed, but the first point wasn't repeated.
- **Layer names were gone after loading.** See the guide.
- **An old drawing was replaced by a new one of the same name.** No question.
- **Letters were specks.** `Textscale` starts at .27.
