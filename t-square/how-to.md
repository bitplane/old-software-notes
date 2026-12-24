# T-Square 2.3 SS: how to work it

T-Square is a flat drafting program for MS-DOS by HIT Systems in England, first sold in 1984. We used the shareware "single screen" version 2.3 SS, released 12 December 1990, unchanged.

- Everything here was tried on the real program, except lines marked **[read only]**, which come from its help or notes.
- Positions on the screen are pixels in the program's own 640x480 picture, with 0,0 at the top left.
- The feature table is `features.md`, counts and film length are in `size.md`, and our test drawings are in `drawings/`.

## 1. Terms and limits

- The discs may be copied and passed on freely. Registering cost £25 plus VAT and postage, for the latest shareware copy, a printed manual and a year of help by phone. The full version cost £99 and came with a dongle. The page with these prices says "valid till July 1991".
- **It saves, and it exports DXF and HPGL.** A line was drawn and saved, the program was closed and started again, and the line was there.
- Half the drawing space. DB Left says 3445 units, where the full version has 6945. A line takes one unit.
- A notice at the start says that it runs without a dongle. It comes back about every ten minutes, also in the middle of a command. We measured 664, 620 and 693 seconds. Any key puts it away, and the command goes on.
- 30 of the 163 menu items answer "This feature is not available". `features.md` marks them.

## 2. Setting up in DOSBox-X

1. Mount the four discs as A: and an empty folder as C: with `-freesize 20`. With more free space, INSTALL.EXE thinks there's none.
2. Leave the date alone. We first set it to March 1991, because the page about registering says "valid till July 1991". That's only about the offer. A fresh copy started on 24 December 2026 did everything the same: it drew, saved, wrote DXF and HPGL, had the same space, and showed the same notice, the second time after 582 seconds.
3. On C: type `A:INSTALL`, then `TSQUARE`. The user number is 1 and the password is TSQUARE, as the notes on the disc say.
4. The mouse must be locked to the window. The arrow moves one dot for one dot of mouse movement.
5. A speed of 25000 cycles was fast enough for everything.

If the program is stopped without QUIT to DOS, the next start says that it stopped abnormally and still has a drawing booked out. Press a key. No harm came of it.

`tools/start.sh` does steps 1 to 4 on a drive where it is installed.

## 3. The screen

- A red menu bar at the top, with three pages. MORE at the right end, or a right click on the bar, brings the next page.
- The last line on the screen says what to do next. **Watch it all the time.**
- While a command runs, the menu bar gives way to the position line: Xd and Yd from the origin, Xr and Yr from the last point, L the length and A the angle.
- Questions come up in a box over the lower part of the drawing. Help windows cover it too.
- The cross is as big as the screen. In menus it's a small arrow.

A whole A3 sheet leaves some room at the right. x on the screen is 1.45 X - 1, and y is 462 - 1.45 Y, with X and Y in mm. One dot is 0.7 mm. `pictures/menus.png` shows every menu.

**Right click a menu item for help.** Page Up and Page Down turn the pages, and End closes it.

## 4. How a command works

1. Set the options first, with the Options item at the end of the same menu. Return keeps a value and goes on to the next one. All of them have to be passed.
2. Left click the command.
3. Give points, by clicking or typing. The command starts again for the next object.
4. Right click ends it. F10 does the same.

Moving the cross up off the top of the screen brings the menu bar down while a command waits. That's how to zoom in the middle of a line.

**Typed positions**, whenever the cross is on the screen:

| Key | Gives |
|---|---|
| X, Y, then a number and Return | the cross goes to that position from the origin. Then D sets the point |
| the same with + or - | the same, from the last point |
| L, A | length and angle from the last point, then D |
| D | sets the point where the cross is, like a click |
| C | cursor step |
| arrow keys | move the cross one step |
| F1, F2, F3 | line type, pen, level |
| F4 | cursor step, snap to nodes, snap to grid, in turn |
| F6 | takes back the last line |
| F8 | in many commands, changes from picking lines to picking circles and arcs |
| F9 | radius, in the fillets |

F, H, V, Z, N and S are in the help too, but showed no effect in our try. The help also has zooming on the number keys **[read only]**. With arrow keys they only moved the cross, and with digits nothing happened. That may be the emulator.

Picking an object: click on it. It gets a small X or it flashes, and some commands ask Y or N. The marks stay until Redraw Sheet.

## 5. Drawing

| Object | How |
|---|---|
| Lines | LINES > 2 points, point after point, right click to start another |
| Rectangle | LINES > Rectangle, two corners |
| Circle | CIRCLES > Circle: centre, then a point on it. With typed numbers give the centre, then a place on the edge |
| Part of a circle | CIRCLES > Part Circ: centre, start, end. Anticlockwise |
| Arc | ARCS > Arcs: both ends, then a point between |
| Curve | LINES > CURVE: points, right click. It becomes short lines |
| Parallel line | LINES > Parallel: click the line, then the side. The gap is in the Options |
| Tangent | Tan to 1 Arc or Tan to 2 Arc: click each circle near where it should touch |
| Fillet | ARCS > Lin to Lin, Lin to Arc, Arc to Arc. T cuts the lines, B breaks them, L leaves them |
| Text | TEXT > Input: type it, Return, then its bottom left corner |
| Text from a file | TEXT > Import: the place, then the file's name with its path |
| Label with an arrow | TEXT > Label: arrow point, place of the words, the words |
| Number in a ring | TEXT > Balloon, the same way |
| Dimension | DIMS > Line Dims: two points, then the place of the figure |
| Dimensions from one line | DIMS > Datum Dims: click the line, then the end point and height of each |
| Dimensions end to end | DIMS > Chain Dims: points, and one height |
| Hatch | AREAS > Hatch Area: click a line of the outline, or F8 first and click a circle. Then F9 for each island and a click on it, with F8 between them for a circle. F8 at the end accepts, F10 gives up |
| Symbol | SYM's > Options for name, scale and angle, then Draw and its place |

**The third point of a dimension decides its direction.** It counts from the second point. If you go level from there, give or take 22 degrees, the dimension is upright. If you go up or down, it's level. Anything between is slanting. So for a level dimension put the third point straight above or below the second. A wrong direction gives 0.00. One upright dimension, from 200,20 to 200,80 with the third point at 215,50, drew nothing at all, twice.

**Own symbol**: draw the parts, SYM's > Save, click two corners round them, then the origin. It asks whether you want snapping points, and N is fine. Type the name last, up to four characters. To place it, SYM's > Draw asks for the name first, then a point for each copy. Look in SYM's > Options before that: at 1:2 it's set to 7.5 by 5 (15 by 10 divided by the ruler scale), so put in 1 and 1. Our own symbols can hold other symbols.

**Hatching** follows the outline by itself. The outline has to be closed. Spacing of 0.5 looks solid on the screen, and that is the way to fill an area.

## 6. Changing

Each kind of object has its own Erase, Move and Change. Change gives the object the values set in Options, so set those first.

| To | Do |
|---|---|
| Move a line's end | LINES > Move a Line |
| Shift a line | LINES > Shift a Line: the line, from, to |
| Cut a line in half, or in parts | Bisect, Disect |
| Move, copy or erase many | BOX_EDIT: two corners round them, a reference point, a new place |
| Turn, scale, mirror | the same Box Copy or Box Move, with scale and angle in BOX_EDIT > Options. A negative scale mirrors |
| Copies in a row | BOX_EDIT > Lin Repeat for the number, distance and angle, then Box Copy |
| Copies round a centre | BOX_EDIT > Rad Repeat for the number and angle, then Box Copy |
| Change pen, type or level of many | BOX_CHANGE > Set Options with old and new values, 0 for all, then Change, then DISPLAY > Redraw |
| Switch levels | LEVELS > Set Levels: click ON or OFF |

Set the repeats back to 0 and the scale to 1 afterwards. There's no undo, only F6 while drawing lines.

## 7. Files

- FILE > Save Drawing asks for a title and a reference. It gives the drawing the next number, or offers to write over one with the same title.
- Drawings are in `USERS\user\project`. FILE > Change Dir changes both, and makes them if they're new.
- FILE > Get Drawing shows a list. Click the title.
- OUTPUT > Make DXF and Make HPGL write files in the program's folder.
- FILE > Get DXF asks for the file with its path and for a scale. Type 1. Return alone gives an internal error.
- An imported DXF comes in 30 mm further right and higher, all in pen 1.
- A backup is written every ten minutes. OUTPUT > Backup Delay changes that.

## 8. Traps

- **The pen, line type and level are shared between menus.** The pen set for dimensions is also the pen of the next line. Check before each new group.
- SYM's > Options starts with a scale of 15 by 10. Set it to 1 and 1.
- Settings are kept when you quit, and opening a drawing brings back the ones that were saved with it. We saw it with the symbol scale and the height of dimension text. So look at SYM's > Options and DIMS > Options after opening a drawing.
- LEVELS > Reset ALL also puts the settings and the drawing folder back. Our next drawing was saved in the wrong folder.
- Ruler Scale divides the symbol scale and the parallel gap that are already set. Set the scale first.
- With a cursor step over 0.7 mm, or snap to grid, slow mouse movement is lost. Use a step of 0.25.
- Circles touched by a tangent become arcs. Draw the holes and hatch first.
- Arc to Arc fillets need clicks close to where the arc will end.
- Erasing leaves dots in the lines it crossed. DISPLAY > Redraw Sheet mends the picture.
- Window 1:N takes only mouse clicks, and right click doesn't leave it.
- Dimension arrows can change colour when the drawing is opened again. The file has no pen for them, and they seem to take the pen that is set in DIMS > Options at that moment. For a film, show the drawing without opening it again.
- The arrow number can also be 0, which draws none, though the prompt says 1 to 9. Over 9 is refused. We found no way to get an arrow at only one end, though the help says it's possible.
- Now and then a click on a menu isn't noticed. Look at the last line of the screen before going on.
- The printers and the plotter didn't work here. "Cannot reopen vector buffer file" came for the printer, set to a port or to a file. Plot Drawing came back at once.

## 9. Practice piece

A belt drive, `pictures/belt.png`: a big pulley with six holes, a small one, the belt as two tangents, centre lines, a hatched base, a dimension, two labels and a title. 22 steps took 213 seconds at the pace of a hand the first time. The base was drawn by eye with the mouse, the rest with typed positions. What went wrong:

- The first try at the base with the mouse drew nothing, because the cross moves with mouse speed. Look at the position line, stop, and correct.
- The hatch was missing then too, since there was no outline to click.
- The title in font 3 came out next to the base and nearly touched it. Leave more room.
