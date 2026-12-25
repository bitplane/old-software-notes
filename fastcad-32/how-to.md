# FastCAD 32 demo 5.16: how to work it

FastCAD 32 is a flat drafting program for Windows 95 by Evolution Computing. We used the maker's demo, version 5.16 of 7 April 1998, unchanged, under Wine 11 on Linux.

- Everything here was tried on the real program, except lines marked **[read only]**, which come from its help or menus.
- Screen positions are for a 1280 x 960 screen, with the window at 20,46 and 1240 x 862 big.
- `features.md` has the commands, `size.md` the counts and film length, `drawings/` our drawings with a list, `tools/` the scripts.

## 1. Terms

- DiscMaster item 14394, `Freesoft_1998-03_cd.bin/Recenzovane/grafika/FastCAD/FC32DEMO.EXE`, 2,548,846 bytes, from a magazine disc of March 1998.
- The notice at each start says that it is fully functional for 31 days, and that About shows how many remain. After that, saving, converting, cutting and copying stop **[read only]**. The full version was sold by phone.
- We found no other licence text: none in the installer, the help or the program's folder.
- The installer asks for a name and an organisation.
- **The 31 days began on 24 December 2026, in one Wine box.** On 25 December, About said "You have 30 days remaining" at all three starts. The program is only used there: no second install, no older copy, no change of date.
- It never asked for a key, and it saves without limits so far.

## 2. Setting up

| Do this | What happens |
|---|---|
| `tools/up` | hidden display :501 and a small window manager |
| `tools/go` | starts the program and keeps a picture of the notice |
| `tools/stop` | ends the program by its process ids |
| `tools/run PLANS [NAME...]` | draws the named plans, saves them, and shows a sheet of pictures |
| `tools/hand.py gasket-by-hand.txt` | the same by mouse and keys at the speed of a hand, with a clock |

1. Press OK on the notice: click 640,575.
2. After it was left with `EXIT`, the program opens the drawing of last time again.
3. Everything works from the command line at the bottom. Type at a steady pace, 12 to 20 ms a letter was fine.
4. `LOADM C:\FCWORK\BASE.FCW` and `SAVEASM name` skip the windows for files. If the old drawing was changed, it asks whether to save it: N.
5. **Click 400,35, the title bar, if letters go nowhere.** Never click below the window.
6. After 65 minutes and about 200 drawings, the program hung at full load while opening the window for fills. We ended it by its process id. `EXIT` at the end of the second session ended in a crash box of Wine's, and at the end of the third it was fine. No file was harmed.

## 3. The screen

- 15 menus. Below them the status line: position, width, layer, line style, fill. Clicking a field opens its window.
- Left: 24 colours, drawing buttons, the catalogue of symbols. Right: more buttons. The colours scroll on to 256.
- Bottom: the command line, and Depth, Grid, Ortho, CsrSnap, Snap, Attach.
- In the opening view 1 inch is 98.3 dots: x = 191.7 + 98.3 X, y = 858.6 - 98.3 Y.
- Colours at x 35: green 639, red 615, blue 591, yellow 567, light blue 543, pink 519.

## 4. How it works

- Type a command and Return, then points and numbers, each with Return, or click. The prompt says what comes next.
- The grid is 1 inch, and Snap catches every quarter.
- Return or a right-click ends a command, and Return after that repeats it. Esc leaves it.
- In a script file, `;` is a Return. Commands that end themselves, like `BOX`, `ELIPP`, `ARCS`, `CIRP`, must not have one, or they start again and swallow the next line. `LINE`, `PATH`, `POLY`, `SPLINE` and `CIRR` need one.
- Some commands don't like scripts: `TFIL`, `TCHAM`, `DEFSYM`, `SYMBOL`, `ELIPA`, `DIMH` and its family. Type those.
- **Picking:** most edit commands first open a window: each, window, layer, colour, kind, all. `SELBYA` picks everything at once, `SELBYE` by clicks, and `SELBYD` brings the window back.
- **Curves:** `SPLINE` passes near its points, `PSPLINE` through them. `BEZ` wants start, end, control, control.
- **Solid shapes:** `FSTYLE Solid` and draw, or draw loose lines and arcs and then `MPOLY2`. What's inside becomes a hole.
- **Widths** show as outlines until the fill is Solid.
- **Symbols:** `DEFSYM` takes the originals off the sheet, so don't erase anything afterwards. I did, with `ERASE` and Prior, and then the program said that no definition existed. `ATTRIBM` before it adds a blank, and each placing then asks for it. `EXTRACT` lists all of them, one a line, without adding them up.
- **Rows:** `REPEAT` columns, rows, a point, and the same point in the second column and second row. **Round:** `CARY` spokes, rings, centre, a point.
- **Dimensions** measure from their own points. They aren't tied to the thing, but follow if both are in the `STRETCH` window.
- Colour 31 means no change: it takes the colour of whatever was drawn just before it. First in a symbol, that's the colour the symbol is placed in. A blank from `ATTRIBM` is drawn before everything else in the symbol, so give it colour 31 as well. With a black blank, the rest comes out black.
- **Grid:** `EGRID` takes different spacings across and up, and a starting point. With one snap division and Snap on, clicks land only on those places.
- `STRETCH` and `FRONT` leave marks or old colours on the screen until `REDRAW`.

## 5. Traps

1. A new drawing from the maker's template has 23 line styles and 52 fills of theirs, but no symbols. We made an empty base without them, so that our files hold nothing of the maker's. `LSTYLEDLG` and `FSTYLEDLG` delete them one by one.
2. A new fill or line style starts with odd numbers in its fields. Set them all.
3. **`MPOLY2` leaks when ends don't meet.** Use `EPT` and click the line well away from the circle. Close to it, `EPT` takes the circle's quarter point.
4. F5 should do the same as `EPT` **[read only]**. At the speed of a hand it didn't catch the end.
5. Typed places for the line of a `DIMB` gave rubbish. Click them.
6. `TANGENT` starts again by itself. Esc ends it.
7. After dimensions change, the old number can stay as a dark ghost. `REDRAW`.
8. `LIST` and `EXTRACT` open a text window on top. Close it at its cross.
9. The scale -1 isn't taken for a symbol. Type `0-1`.
10. A picture fill keeps only the path of the BMP.
11. Hatches and dashes don't grow with a symbol, or turn with their shape.
12. 3D lines from the 3D menu are saved and listed, but nothing shows, also after turning the view with `Z3D`. The help says that 3D isn't finished.
13. Far from 0,0 positions are rough: 1000000.1 turns into 1000000.125.
14. Files can have left-over memory in them, such as bits of the menu or `C:\`. Look inside before giving them away. `tools/strays.py` lists such text.
15. DXF and DWG lose hatches, dots, pictures, widths and units. Release 12 loses ellipses too. The program draws the frame of a spline as well when it reads its own DXF.
16. Saving as BMP did nothing. EMF works.

## 6. Practice pieces, at the speed of a hand

**A gasket** (`tools/gasket-by-hand.txt`), one solid shape with three holes:

| Step | Seconds |
|---|---|
| Middle circle | 3.3 |
| Two ears | 3.5 |
| Four tangents | 10.7 |
| Break the ears open | 9.2 |
| Break the middle open | 8.8 |
| Bore and bolt holes | 6.1 |
| One solid yellow shape | 7.7 |
| Dimension | 7.1 |
| All | 57.8 |

At the first try with F5, the arcs ran past the tangents and the fill spilled over the window. With `EPT` it was right.

**An orchard** (`tools/orchard-by-hand.txt`), six trees on a plot:

| Step | Seconds |
|---|---|
| A tree, with a blank for its kind | 9.2 |
| Make it a symbol | 7.2 |
| The plot | 4.3 |
| Four trees with their kinds | 12.0 |
| Two bigger ones | 8.1 |
| The list | 2.4 |
| All | 44.4 |

`pictures/` has both, taken while they were drawn. `drawings/gasket2.fcw` and `drawings/orchard.fcw` are the same drawings from typed positions.
