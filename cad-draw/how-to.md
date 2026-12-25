# CAD/DRAW 1.11a: how to work it

CAD/DRAW is a 2D drawing program for Windows 3.1 by TommySoftware, Berlin. We used the English shareware version 1.11a of 20 October 1993, unchanged, under Wine 11.0 on Linux.

- Everything here was tried on the real program, except lines marked **[read only]**, which come from its help or menus.
- Screen positions are for a 1280 x 960 screen with the window at full size.
- `features.md` has the commands, `size.md` the counts and film length, `drawings/` our drawings with a list, `tools/` the scripts.

## 1. Terms

- Shareware from DiscMaster item 2695, `SOFM_Apr1995.bin/pc/sri/windows/grfxpub/caddraw`. Four parts, `tscd_a.exe` first.
- 30 days to test it, then register ($49.95 then) or erase it. The whole unchanged package may be passed on. No taking apart.
- It may only be used in the country chosen at installation.
- Every start shows the same notice with the version, the country, an empty line for the licence and one for the serial number, and the 30 days in words. **It has no count of days left.** It never asked for a key.
- The 30 days began on 24 December 2026, in one Wine box. The program is only used there: no second install, no older copy, no change of date.
- It saves drawings without limits. The title bar says "UNREGISTERED VERSION".

## 2. Setting up

| Do this | What happens |
|---|---|
| `tools/up` | hidden display :491 and a small window manager |
| `tools/go` | starts the program and keeps a picture of the notice |
| `tools/go 'c:\tscadraw\drawing\cdw\line.mpg'` | the same, with a drawing. It opens without its settings |
| `tools/stop` | ends the program by its process ids |
| `./run NAME...`, `./look SECONDS NAME...` | draws the named plans of `plans.sh`, and shows them |
| `tools/reopen NAME...` | opens saved drawings again after a restart |

1. **Wine often hung in the windows for files** (Save, Load, Merge). The cause is Wine's 16-bit helper `winevdm.exe`, which reserves too little stack. Our copy of Wine's helper has 1 MB of stack set in its header, and only our box sees it. After that, 40 of 40 windows worked, and all saves since. The program itself is unchanged.
2. `xdotool key F8` sends Alt+F8 on this keyboard map. Send the plain key code instead (74 for F8, 73 for F7).
3. F8 needs the pointer over the drawing.
4. No printer driver is installed, so printing stops with "No printer driver found."

## 3. The screen

- 11 menus. Three status lines below: command and next point, then layer, line width and style, mode, status, then position. Most fields open their window with a click.
- Left column: grid buttons, PS and SS (first and second kind of selection), 1 to 12.
- White sheet with a dashed edge, rulers in millimetres.
- In the opening view 1 mm is 2.73 dots: x = 373.4 + 2.73 X, y = 126.25 - 2.725 Y.
- Right-click opens five pages of 25 pictures.
- Windows have a size each, so a script can tell them apart: point entry 340x330, save and load 420x340, colour 400x420, mode 430x350, layer 540x400, sheet 510x330, units 480x360, grid 440x370, outline 360x190 and 370x250, line editor 460x250, insert symbol 560x420, messages 380x120.

## 4. How it works

- A command stays until another is chosen.
- Esc takes back the last point. A right-click ends a chain and asks Yes, No or Return.
- F8 opens a window for the next point: absolute, relative or polar, and a radius or an angle where one is wanted. It has nine buttons for the corners, edge middles and centre of the sheet.
- Alt+Backspace takes back, Ctrl+Backspace repeats. Ctrl+Insert and Shift+Insert copy and paste.
- F7 makes a copy instead of moving, turning or mirroring. It stays on until pressed again.
- **Select** goes by the frame around a shape. A click anywhere in the frame picks it, and where frames overlap it can be the wrong one.
- **Outline:** start point, then Polyline or Bézier chain. Right-click: New contour, Polyline, Bézier chain, Accept, Return, Cancel. A Bézier piece takes control point, control point, end. With "Tangent, equal" or "any" in its parameters, the same clicks mean something else, see `tangeq` in the drawings.
- **Fill:** Mode field, Both, then the background colour. A solid fill takes the background colour, not the foreground.
- **Hatch:** select, then Union. Intersection and Difference need some shapes in the second kind of selection, or they do nothing useful.
- **Round, chamfer, trim, tangent:** the program shows one possible answer in blue. Backspace shows the next, Return makes it green, a click draws it.
- **Dimension:** the two points, then the place of the line and of the number.
- **Object info** changes the properties of all selected objects. Each has a Set box, and only ticked ones change. Choosing a value ticks it.

## 5. Traps

1. **Scale and origin are lost on opening** unless MPI was ticked at saving and is ticked again at loading. Dimensions work themselves out again, so 4609.77 at 1:50 turns into 92.2.
2. Lines all look thin until Display modes is set to Line width: Original. That setting is kept in the `.MPI` file, not in the drawing.
   The MPI box remembers its last state while the program runs, so look before clicking it. The scale is only lost after a new start.
3. After changing scale or units it warns that the grid may not be sensible. Choose Edit, Off or Ignore.
4. Space redraws, but in an open window it presses the marked button. Close first.
5. Colours go from 0 to 100.
6. A new fill covers what's below. Draw spars, edges and labels last.
7. Round and Chamfer want exactly two single lines. Use Resolve on a rectangle first.
8. A hidden layer can't be the chosen one.
9. Shapes hatched together get one hatch, which doesn't join a group with only one of them. Text turns into loose lines, ungrouped. Select them right away and group them.
10. After mirroring with F7, only the copy is selected. Select both before hatching.
11. Selecting and unselecting leaves white gaps. Press Space.
12. Polylines are never filled.
13. Name fields keep their old text. Mark it all before typing.
14. An empty drawing can't be saved ("file is empty").
15. Circles stay round when sheared or stretched.
16. `DXF_MPG.EXE`, the converter, stopped with "Error 2: Error opening file" at every try, with the name typed, picked or in capitals.
17. The text fields of dimensions and symbol libraries can have leftover memory in them. Look inside before giving files away.

## 6. Practice pieces, at the speed of a hand

**A kite at 1:10** (`tools/kite.sh`), 900 by 1400, four colours:

| Step | Seconds |
|---|---|
| Scale 1:10 | 7.1 |
| Grid 50 mm | 4.7 |
| Each colour | ~8 |
| Each triangle | 4 to 6 |
| Outline only, 0.7 mm | 6 |
| Two spars | 8 |
| Bézier tail | 10 |
| All, without dimensions | 86.5 |

**A section through a valve seat** (`tools/valve.sh`):

| Done | At second |
|---|---|
| Colour of brass, outline with fill | 9 |
| Half the body, 10 corners | 25.5 |
| Mirrored as a copy | 33 |
| Hatched | 37.5 |
| Black washer with its colour | 49 |
| Water with its colour | 59 |
| Dimension | 65.5 |
| Label and arrow | 75.5 |

What went wrong: only the mirrored half was hatched, and the label sat on the hatching, where it's hard to read. `drawings/valve.mpg` was drawn again with both halves hatched and no label. `pictures/valve-by-hand.png` is the first try. `drawings/kite.mpg` was drawn from the typed positions too.
