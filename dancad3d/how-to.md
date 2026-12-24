# DANCAD3D 2.5G: how to work it

DANCAD3D is a 3D wire drawing and animation program for MS-DOS. We used version 2.5G, "for release February 1991", unchanged, from `dancad.zip` (737,507 bytes, sha256 `9c45322c63fe`), DiscMaster item 16624.

- Everything here was tried on the real program, except lines marked **[read only]**, which come from its manual.
- The feature table is `features.md`, counts, film length, traps for filming and subjects are in `size.md`, and our test drawings are in `drawings/`.
- The guide, `docs/dancad3d.md` in oldcad, has the commands one by one. Here is what it leaves out.

## 1. Terms

The start screen: "You may share DANCAD3D.COM, Please write for permission to sell it." and "Please do not copy the printed manuals, video or the set of disks." No time limit, key or reminder. Copyright 1986-1990.

DANPLOT 2.51 in the same archive has its own: "Suggested price $10.00, please write for permission to copy DANPLOT". We only looked at its menu.

## 2. Setting up

1. Unpack the zip into a folder and mount it as drive A: as a floppy. `INSTALL A C` makes `C:\DC25`.
2. DOSBox-X: a VGA PC, 486, fixed at 25,000 cycles, the real date, no sound. The program uses EGA, 640 by 350.
3. `CD \DC25`, `DANCAD3D`, Return, Return. `DANCAD3D MAC\NAME.MAC` runs a macro at once and stops in the main menu.
4. For the mouse, DOSBox-X has to hold the pointer: `autolock=true` and `mouse_emulation=always`. Only movements count, not where the pointer is. With a pointer that isn't held, clicks work but the cursor stays put.

## 3. The screen

- Drawing area x 0 to 509, y 14 to 335. The menu is on the right, from x 512, one line for each 14 dots.
- Top line: x, y, z of the cursor, M the step, S the zoom.
- Bottom line: the view, C colour, W width, L lines used and free, E elements used and free, and whether a macro is being recorded.
- Messages come in a black band across the middle, over the drawing.

## 4. Axes and turning

- x right, y down, z towards you. Things nearer to you are bigger in perspective.
- The top view has positive z at the bottom. The side view is from the right, and has positive z at the left.
- Turns go about z first, then y, then x. A positive turn about z goes anticlockwise on the screen. A positive turn about y takes the right end away from you. A positive turn about x of the whole drawing shows it from below.
- Distance: an object at z is drawn d / (d - z) times as large. 4 and -4 gave the same. 1E18 is no perspective.

## 5. Zoom

- S sets it, and `*` makes it count. Escape without `*` brings back the old one.
- A unit is a third of the number in dots, sideways: 80 dots at 240, 12 at 36. On paper, 240 is an inch.
- Scale in the main menu sets the world unit: 240 for inches, 9.449 for millimetres. It doesn't change the zoom.

## 6. Shapes

- Polygons start at the right and go clockwise on the screen.
- Thicken makes four lines out of one, and Lathe draws shared rings twice. The number of lines matters: at most 10,861.
- Fit curve with 2 rounds makes 4 lines out of one.
- Slope with 0.5 moves x to the left by half of y.
- Flip also turns letters round.

## 7. Colours and styles

- 1 blue, 2 green, 3 cyan, 4 red, 5 magenta, 6 brown, and 9 to 15 the bright ones.
- 0 isn't drawn. Negative colours are allowed. We don't know what they're for.
- Combo with a spacing of 0 stopped the program each time, as soon as the line was drawn. With a spacing of 1 or more it's fine.
- Thick and dotted lines are plotted as many strokes. Eleven of them gave 1.6 MB of HP-GL.

## 8. Macros

- One command on a line. `# 4 ROTATE C 0 30 0` turns element 4 about its centre. `ZERO` instead of `C` turns it about 0,0,0. `# 0` is all.
- `APPEND x y z x y z colour width end style` is a line, `BEGIN_NEW_ELEMENT` starts a part, `POLYGON total drawn radius colour width end style` a polygon at 0,0,0, `# 2 OFFSET ZERO x y z` moves it.
- `# 0 DISPLAY xturn yturn zturn distance scale 1 xshift yshift` is Preview. The shift is in units of the drawing.
- `# 0 PLOTTER 0 0 0 1E18 240 1 0 0 DRIVERS\DXF.PLT` plots, `SAVE ELEMENTS 3D\NAME.3DE` saves.
- `NAME 1 = PIX\GATE 0`, then `SAVE PIXEL NAME 1 NEXT` for each frame, starting at 1. `ANIMATE PIX\GATE 100` plays them.
- The recorder writes negative colours as 250, which the macro reader refuses. It wrote 11 strips for a dot printer, and at most 10 are taken. Our dimension drawing, recorded by hand, played again exactly.

`drawings/swing.mac` is a whole one.

## 9. Files

`tools/dcread.py` reads them all, and shows the layout. 3D-Quick is the usual file, and Real-3D has the same ending. An element set is one file for each element and one for the centres. Curves are gone when they're drawn, not when they're saved.

## 10. Problems that we had

- **A wrong file name** gives "Disk full or bad filename", and the next question then shows IOERROR.MAC. Clear it with Escape and type the right one.
- **Preview was off the screen.** It had kept the shift from an earlier use.
- **Some frames were missing lines.** They were made from a picture in colour, and only the blue part of each colour is kept.
- **A 2D file came back much too large.** It had been saved at a scale of 240.
- **An empty drawing after loading.** All elements were off in the update list.
- **Dot printing to a file** keeps the last strip. Each strip starts the file again. A real port wasn't tried.

## 11. Not tried

Block text, Edit block, Insert, Rapid pull, Find, on-screen Drag, Magnify and Pixel trace, Measure, Undo, Restore, all of Numerical, status, table, workspace and font files, joining dot and jet pages, other video modes, most of the printer and plotter drivers, alias symbols, the demos, DANCAM, DANPLOT beyond its menu, and changing the standard settings. DANMOVIE, a faster player, came only with the outfit that was sold **[read only]**.
