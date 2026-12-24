# IntroCAD 2.0: how to work it

IntroCAD is a small drawing program for the Amiga, by Tim Mooney, published by Progressive Peripherals & Software. We used version 2.0 of 1988, unchanged, from Amiga Format cover disk 38 of 1992.

- Everything here was tried on the real program, except lines marked **[read only]**, which come from the texts on the disk.
- Positions on the screen are counted 640 across and 400 down from the top left of the program's screen. It has only 200 real lines, so every second one is a copy.
- `features.md` has every command, `size.md` the counts and film length, `drawings/` our test drawings.

## 1. Terms

- The disk has no licence text. The title picture says "Copyright 1986-1988, All Rights Reserved" and "A program worth using is worth buying". The magazine gave the whole program away, so it may be used, but it isn't free software. Nothing of it is in this repo.
- No key, no code, no limit. Saving, printing, plotting and exporting all worked.
- Four small programs for the shell are on the disk too. MultiPlot and ThreeDPlot are in the public domain, says their text.

## 2. Setting up

fs-uae, Amiga 1200 with Kickstart 3.1, 68020 at normal speed, 8 MB extra memory. The disk starts by itself and shows the Workbench. Scripts are in `tools/`.

| Do this | What happens |
|---|---|
| `JIT=0 BOOT=30 ./up` | starts the Amiga from the disk |
| `./up 1` | starts from saved memory 1: IntroCAD open and empty |
| `./p < script.py` | runs a script with `h`, the driver. Pauses the emulator afterwards |
| `./job < commands` | starts from a hard drive instead, runs shell commands, and stops |

1. Double-click the disk icon, then the big IntroCAD icon. The title picture comes after about 3 seconds and waits for a click.
2. **The disk is full** (1K free). A second drive, a folder of the host, was DH1: in the program's file window. It's called Work on the Workbench.
3. After bringing back saved memory, the pointer is somewhere else. Push it into the corner first. `h.restore()` does.
4. Work on a copy of the disk image. Save Colors writes to it.

## 3. The screen

- Beige sheet, rulers in inches at the left and bottom, the name of the tool at the top left, 16 colours.
- Below the lower ruler: position, distance from the first point, L length, A angle (with ShowXY), free memory and the grid.
- The start view is about 10 by 7 inches. x on the screen is 60 X + 19, and y is 385 - 51 Y. It changes with every change of the grid, so `h.view()` reads the rulers.

**The screen isn't square.** 60 dots to an inch across and 51 down (25.5 real ones), as counted in 640 by 400. Circles look 15 percent flat. Stretch the picture to 640 by 470 or so to get them round. On paper they're round: 360 by 360 dots at 180 dots an inch.

## 4. How it works

Hold the right button for menus. Choose a tool and it stays. The pointer says what it wants:

| Pointer | Wants |
|---|---|
| red pencil | a point |
| black arrow with a square | two corners |
| black arrow with ? | an object. Click anywhere inside the box that would just hold it. A click in the empty room inside a wall counts as the wall |
| Y ? N | left button yes, right button no |

- **It offers every object whose surrounding box holds the click, in the order in which they were drawn.** No goes on to the next. After the last one, the arrow with ? comes back. A wall round a room is offered first for everything inside it. Draw big outlines last, or answer no once.
- **The right button drops an unfinished object**, and the whole joined-up line with it. If the right button was meant for a menu, the menu choice is dropped too. So finish first, or click right once and then open the menu.
- **No undo.** Erase asks first.
- Only Options > ReDraw > Now shows a key, Amiga-L. We saw no other.

## 5. Drawing

| Tool | Clicks | Remark |
|---|---|---|
| Line | points, double click on the last | L and A count from the first point, not the last |
| FreeHand | hold and draw | about 5 to 8 points a second, so go slowly. Stops at about 255 points. Snaps to the grid if that's on |
| Box | two corners | |
| Circle | centre, edge | 36 sides |
| Arc | centre, start, end | follows the pointer round, either way. 330 degrees worked. The end needn't be on the arc |
| Measure | two points | a window with length and angle. Draws nothing |
| Clone | object, yes, new place | once for each copy. The place where you clicked goes to the new place |
| TextSize | two corners | the size of the box for one letter. The letter fills 64 percent of the width and 71 of the height. The next box is one width further. Return goes down one height |
| Cursor | the start of the text | then just type |

Letters at the start are 0.21 inches high and 0.15 apart. All the usual signs work. Text can't be typed at an angle, but a group of letters can be rotated.

Colour, line type and thickness are for the next object. Edit > Color and SetLType give the present ones to an object that's there. SetLType also sets thick or thin.

## 6. Changing

| Edit | How | Remark |
|---|---|---|
| Erase | object, yes | leaves gaps in lines that touched. ReDraw mends them |
| Size, Free | object, yes, a corner of the dashed box, its new place | |
| Size, No Distort | the same | keeps the shape |
| Move | object, yes, new place | |
| Rotate, 90 deg. | object, yes | at once, anticlockwise, about its middle. Pick it again for another turn |
| Rotate, Variable | object, yes, a click | the angle is from the middle of the object to the pointer. The preview turns along |
| Point | near a corner, yes, new place | in a box or a closed line the first corner is two points, so it opens there **[not tried]** |
| Color, SetLType | object, yes | |
| Snap, Naively | object, yes | every point goes to the grid |
| Snap, No Distort | object, yes | the lower left corner goes to the grid, the shape stays |

**Group:** two corners. Objects that stick out are left alone. Grouping groups makes one flat group. UnGroup takes all of it apart.

**Part:** Save As asks for the object first, then a name. Open puts the part on the pointer by its lower right corner, one click places it, and to place another it must be opened again. Clone is quicker.

## 7. Positions

Options > Snap to > Grid, and GridMesh. The steps are 2, 1, 1/2, 1/4, 1/8, 1/16 inch and so on. It refuses a grid finer than about 14 dots on the screen. The finest was 1/2 with the whole sheet, 1/4 with 5 inches across, 1/8 with 2.5, 1/32 with 1.2 and 1/64 with 0.6. Even a refused Finer can shrink the view.

Snap to > Drawing goes to the corner of an object near by. At the normal zoom, 0.07 inch away worked and 0.15 didn't.

Grids: Plain, Projection 1 (flat slanting lines), Projection 2 (steep ones), Isometric 30 and 60. All of them snap. The isometric ones switch the rulers off and shrink the view.

**There's no command to zoom out.** FullPict goes back to the drawing, but with the rulers on, they cover its left and lower edge. Changing the grid mesh once or twice after that shrinks the view by about 7 percent each time, and then all of it shows.

## 8. Files, print and plot

The file window is the program's own. Click a device, click the FILE line, type, click the first button. Old text stays in the line. RAM:, DH0:, DH1: and DF0: were on the buttons here.

| Command | Result |
|---|---|
| Save As | `.cad`, plus an icon file `.cad.info` with a small picture of the program |
| -->ADraw | Aegis Draw text. **It suggests the drawing's own name.** Change it |
| Plot > Drawing | choose `hpgl`, `hp7470a` or `dmpl`, then pens (one or many), 1:1 or fill page, turned or not, PAR:, SER: or a file |
| Print > Drawing | choose a printer, then dots per inch, colour, 1:1 or fill page, portrait or landscape, PAR:, SER: or a file |
| Print or Plot > Screen | only what's in view |

- Prints to a file were looked at with `tools/prn2png.py`. Epson LQ-1000, 180 by 180 dots, landscape, 1:1 gives exact sizes. The colour printer Epson JX-80 gave a file too, which `tools/jx2png.py` shows. Its colours follow the numbers: 1 yellow, 2 cyan, 3 magenta, 4 black, 5 green, 6 red, 7 blue, 8 black, and 9 to 15 the same as 1 to 7. They aren't the colours of the screen. Colour 0 isn't printed.
- Wait until the print is done before the machine is reset. Two of our first files were cut short. A whole one ends with a form feed and ESC @.
- **Thick lines are missing from HPGL**, with one pen or many. The disk's text says that they go to pens 17 and up. They do print, thicker.
- HPGL and prints at 1:1 start at the lower left corner of the drawing, not at 0,0.
- With many pens, the pen number is the colour number, up to 15.
- An empty drawing: "No Drawing", no file. A wrong file: "Not a CAD file". New and Open: "Erase current drawing?" Quit: "Quit IntroCAD?"

`icad_2_txt IN OUT` and `txt_2_icad IN OUT` in `Advanced_Util/Translate` turn drawings into text and back. They lose the thick lines.

## 9. Traps for filming

- **The message windows can't be read**: light grey on beige with Kickstart 3.1. Ok is at 28,46, and No at 164,46 when quitting and at 228,50 in "Erase current drawing?". About's Ok is at 208,197. Darken colour 2 (the third) with Modify Colors before filming, or keep messages out of shot. Colour 2 is also the grid and the title bar.
- Backspace moves back but keeps the letter in the drawing. Erase it or it shows as two letters on top of each other.
- Darken colour 3 too, which is the menus' text. We used 10,9,8 for colour 2 and 0,1,4 for colour 3.
- The file window lists everything in the folder behind DH1:, so keep pictures and scripts out of it. It also shows today's date.
- Part > Open remembers the last part's name, even after a drawing was saved. The name needn't be typed again.
- Text and placed parts miss the grid by 0.009 by 0.010 inch, half a dot at that zoom. Moved and cloned objects are exact.
- Circles and arcs in long dashes look solid on the screen, because the pattern starts again at every corner. Short dashes (type 2) show. On paper the long ones came out dashed too.
- The grid shows through the letters. Type them between grid lines, or switch the grid off at the end.
- With the pointer lost by a few dots, a click in the file window can hit DF0: and a program file. Look before pressing Save.
- FreeHand on a slow machine cuts corners.
- Colour 15, the last in the menu, runs through other colours all the time, and so does everything drawn with it. A still picture shows any one of them.

## 10. Practice piece

A birdhouse at half size, front and side view, with centre line, hidden floor, three dimensions with arrowheads, title. All with one dimension drawn once, grouped, cloned twice and turned. Script `tools/practice.py`, pictures `pictures/practice-*`, file `drawings/birdhouse.cad`. Times are in `size.md`.

The figure of the upright dimension touches its line. Put it further left in a film.

What went wrong the first time: Clone took the line instead of the arrowhead that lay on it, because the line was drawn first. Click where only the arrowhead is, or answer no once.
