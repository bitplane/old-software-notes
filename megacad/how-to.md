# MegaCAD Lt 1.5 PL: how to use it

Found out by running it. *(read)* marks what was only read on its screen or in its files. The guide with all the Polish words and what they mean is `docs/megacad.md` in `oldcad`. This page has the rest: how we ran it, what each command asks, and where a script goes wrong.

## 1. Version and terms

- MegaCAD Lt 1.5 PL, © 1987-1997 MegaTech Software GmbH, in Polish. A 32-bit Windows program.
- From the cover CD of Chip Poland, June 1999, item 23109 on DiscMaster, `chip-cd_1999_06.zip/06/software/pelne/MEGACAD`. The whole folder, 10.4 MB.
- It's a full version, given away for the fifth birthday of the Polish dealer.
- Using it for work needed a paid registration, which ended in 2000. That's from the text about it on the CD *(read)*.
- The licence is a drawing, `PRT\LICENCJA.PRT`: a contract with blanks for that registration. It gives a right to use, and no ownership or liability. All copies have the same serial number *(read)*.
- It asked for no key and no dongle at any time. The DXF, DWG and plot programs didn't either.

## 2. What is in it

- `WMEGA.EXE` draws. `WDXF5.EXE`, `DWG\WDWG.EXE` and `PLOT\WPLOT5.EXE` are separate programs.
- 58 sample drawings, 16 files of symbols, frames for A0 to A6 and B0 to B4.
- Its menu for your own commands, Własne, can call commands by name. We didn't use it, since it might reach things that the Lt version leaves out.

## 3. Our setup

- Wine 9.0, 32-bit, Windows folder of its own, no network and no `z:` drive. The locale is `pl_PL.UTF-8`, or the Polish letters come out wrong.
- One Wine desktop of 1024x768 on a hidden display. `tools/boot.sh`, then `tools/app.sh`.
- It shows its title for some seconds, and a click takes that away.
- For the film the desktop is 1440x960, and `tools/film/mg.py` has the positions for that. The first view is then 3.78 pixels to the mm too, with 0,0 near 114, 925.
- At the first view, a drawing position X, Y is at pixel 90 + 3.78 X, 734 − 3.78 Y. About 247 by 178 mm are in view. After "all" with `a` this no longer holds.

## 4. Working it with a script

- Drive it with xdotool. `tools/mc.py` has a function for each command.
- **Open the box for typed positions with `k` and check `Łańcuchowo`.** It starts at `ON`, where numbers count from the last point.
- The box stays open for the next point. Escape closes it.
- **Press `g` before clicking positions.** The way of picking stays from the command before. Then clicks do nothing, and only the bottom line tells you.
- **Never press a letter after clicking a grey menu entry.** The menu is still open. Our `k` picked Kasowanie, and the program asked whether to delete a file. It had no file to delete.
- Right clicks leave a command one step at a time. Two or three bring back the main buttons. The button MENU GŁÓWNE does it at once.
- Boxes open at the top left, over the buttons.
- `new` while a box is open leaves the old drawing in place. Check that the sheet is empty.
- Escape doesn't close the box for line styles. Its own `powrót` does.
- The editor for text blocks can end up behind the main window after Escape or a click elsewhere. Then nothing answers. Leave it with its own `O.K.`.

## 5. What the commands ask

| Command | Steps |
|---|---|
| Line | points one after another. Right click: start elsewhere. Again: leave |
| Rectangle | two corners |
| Arc, centre | centre, first end, second end, then a click on the side to keep |
| Arc, three points | first, second, third |
| Ellipse | centre, end of the first axis, end of the second |
| Polygon | box: number of corners, radius, angle. Then the centre |
| Outline | first point, then a small box: line, arcs by two or three points, arcs to the left or right with a radius, `Domknąć` to close. Closing ends it |
| Curve | points, right click, box with `Epsilon` |
| Text line | the words, Return, then the place |
| Text block | editor, `O.K.`, the place, and a box at the end |
| Hatching | box: pattern, `Skala`, `Kąt`. Then click inside, click each hole, right click |
| Dimension | box: kind and look. Then two points and the place of the line |
| Diameter with a pointer | the circle, then the bend of the pointer, then the place of the number |
| Chain and base dimensions | first two points, the place, then only one more point and a click each time |
| Stretch | two corners of a window, the point to take hold of, where it goes |
| Move, mirror, turn, scale | pick, right click, box with `n`, then the points or the angle |
| Symbol | file, box with `Kąt` and `Skala`, the place, `tak` |

`n` in the last box: 0 moves, 1 leaves the first and makes one copy, more makes that many. Each copy asks its own place or angle, and Return repeats the angle. The number stays for the next command.

## 6. What it does with a drawing

- Rectangles and polygons turn into single lines. Curves turn into points.
- A dimension holds no link to what it measures. Stretching with a window moves it along and writes the new number. Scaling by 2 leaves the number as it was.
- **A copy takes the colour, width, style and layer that are set at the time**, not those of the shape it came from. Centre lines turn into plain lines that way.
- A hatching has an outline of its own. Stretching fills it again.
- A symbol goes into the drawing as its shapes, plus a record with the whole path of its file. When we stretched a rail with five pegs, the last peg moved by 30, and its record still had the old place.
- Choosing a paper size puts the program's own frame into the drawing. **Don't share such a drawing.**

`format.md` has the file format.

## 7. Other programs

- **DXF**, `WDXF5.EXE`: Rysunek, `PRT -> DXF`. It asks for the drawing, then for the new name. `DXF -> PRT` read our own file back. The picture is the same, with the dimension as loose lines and a text.
- **DWG**, `DWG\WDWG.EXE`: the menu `ACAD wersja ?` has 2.5, 2.6, 9, 10, 11 and 12. It writes all six. Reading back, it measures every dimension again: the 40 over 80 mm became 80.00, tolerances and the Ø were gone, and Ø16 became R16.00. The letters "40" are in the file all the same. A file for 2.5 came back without dimensions, and one time the program hung on it.
- **Plot**, `PLOT\WPLOT5.EXE`: load, answer the scale and the angle, click the place, then the button for an HPGL file. A box gives a pen and a width for each colour. 40 units are 1 mm, and 0,0 is in the middle of the sheet. Letters are strokes. Choose the sheet in the menu Ploter before you place anything, or the placed drawing stays where it was. The first click after its message about the missing printer does nothing. Return answers the box for the scale, but the one for the angle needs a click on OK.

## 8. Not tried

Printing, since the machine had no printer. The clipboard. TrueType letters as outlines. Changing a text or the colour of something drawn. Parallel lines, tangents, circles by three points or tangents. The box for the stretching part of a symbol. The own menu. The font editor and the tools for symbol libraries. We found no way to make the frames for tolerances of form, record type 12, and didn't learn what `S` in the dimension box does.
