# TurboCAD 4 trial: how to work it

TurboCAD 4 is a flat drafting program for Windows 95 by IMSI. We used the maker's trial edition, version 4.0 build 35.1, 1997, unchanged, under Wine 11 on Linux.

- Everything here was tried on the real program, except lines marked **[read only]**, which come from its help, README or menus.
- Screen positions are for a 1280 x 960 screen, with the window at 0,0 and 1280 x 938 big, and a menu bar at y 11.
- `features.md` has the commands, `size.md` the counts and film length, `drawings/` our drawings with a list, `tools/` the scripts.

## 1. Terms

- DiscMaster item 26122, `DPCB0298.iso/DTP/TurboCad/`, a folder of about 12 MB, from a magazine disc of February 1998 (the date is our reading of the disc's name).
- The disc calls it a "free trial to use this fully functional application". The README calls it "this evaluation CD", and says that TurboCAD 3D isn't part of it.
- We found no licence agreement in the README, the installer, the help or the program. The About box warns against unauthorised copying and distribution.
- **The trial is 60 days. They began on 24 December 2026, in one Wine box.** The program is only used there: no second install, no older copy, no change of date.
- On 25 December it was started 11 times. The notice said **"Days Remaining: 60"** each time. It offers Buy Now, Try First and Cancel. It never asked for a key.
- A box "TurboCAD v4 is not yet registered" came up twice during work, with Register and Continue. Escape closes it.
- Nothing is limited so far: it saves and exports everything.

## 2. Setting up

| Do this | What happens |
|---|---|
| `tools/up` | hidden display :551 and a small window manager |
| `tools/begin` | starts the program, keeps a picture of the notice, presses Try First, chooses New from Scratch |
| `tools/stop` | ends the program by its process ids |
| `tools/run plans.txt [NAME...]` | draws the named plans by script and saves them |
| `tools/hand.py bench-by-hand.txt` | the same by mouse and keys at the speed of a hand, with a clock |

1. **It crashed right after Try First, until it got its own `MFC42.DLL`** (4.2.6068, in `SHARE` of its installer) instead of a newer one in the box. `sand` lays that file over the newer one, for our processes only. The box itself isn't changed. A film needs the same.
2. `sand` also gives the program our own copy of `TCW40.INI`, with our hatch patterns instead of the maker's, no user name, and no questions while saving.
3. The folder `C:\TCWORK` is a folder of ours outside the box.
4. Leave with File > Exit. It hung once there after an hour, with its windows already gone, and we ended it by its process id. No file was harmed.
5. It leaves files called `STO….tmp`, of 1536 bytes, in the user's Temp folder.

## 3. The screen

- 11 menus, a row of tool buttons at y 33, and a row for style, layer, colour, line style, fill and width at y 61.
- Left: a palette with symbols, blocks, or the results of measurements. Next to it, snaps. Right: zoom.
- Bottom left: numbers for the tool in use, such as length and angle. Bottom right: X and Y of the pointer, which also take typed positions.
- At the opening zoom, 1 inch of paper is 89.5 dots: x = 233.6 + 89.5 X, y = 859.4 - 89.5 Y.
- Tool buttons: select 338, line 460, double line 481, dimension 592, each at y 33.

## 4. How it works

- Choose a tool, then click points or type them. For typing: click the X field at the bottom right, X, Tab, Y, Return.
- **A typed position can stay locked** (the small box beside X or Y is ticked). Then the pointer only moves the other way. Click the box to free it.
- Ctrl+A selects the whole drawing, also when you're in a field. Use Home and Shift+End there.
- Many-cornered shapes don't end by themselves. Right-click, then Finish or Close (Alt+F, Alt+C **[read only]**).
- Esc leaves the tool.
- **Right-click a tool button to set what it draws from then on**: width of a wall, text height, arrows.
- **Units:** Options > Units and Scale, choose Metric, type the scale, such as 1:20. Sizes of text, arrows and gaps stay at the same numbers, so 0.25 inches becomes 0.25 mm. Set them by hand. For 1:20 we used text 110, arrows 70, extension 40, offset 30, gap 25.
- **Walls:** set the width of the double line first. Modify > T-Meet 2 Double Lines: click the one that ends, then the one it runs into. Meet 2 Lines joins two ends in a corner.
- **Copies round a centre:** select, then Edit > Copy Entities > Radial. The numbers are at the bottom left. Sets is the total with the first one. Give the centre, **then** the angle, as giving the centre changes it. Return.
- **Frames:** View > Create View, **click** both corners (typed ones give an empty view), name it. Then Insert > Viewport, two corners, choose the view. It shows all of the view, from the frame's lower left. No scale is shown, so work it out: frame width through view width, or the same with the heights, whichever is smaller. The frame shows the same after saving and reopening.
- **Fill with a hole:** select both shapes, then Format > Create Hatch. The menu entry is grey unless the Select tool is on and something is selected. The hatch is a separate shape. Its circles turn into 120 short lines.
- **Blocks and groups:** Format > Create Block and Create Group **[read only]**. We made and placed ours by script. A block hangs from the middle of its frame.
- **Symbols:** a library is just a folder of drawings, and the palette shows a picture of each. Drag one onto the page. It arrives as loose things, with no link to its file. The window to add a folder was garbled in Wine, so we put a line into our copy of `TCW40.INI`.
- **Put another drawing in:** Insert > File. It lands at its own positions.
- **Dimensions** belong to the line they were clicked on, and follow it. Put them on with the points of the line.
- **Angles:** click the two lines, then the place for the number. Which angle you get depends on where you click the lines. Clicked on the half near the corner, the long line gave 240. Clicked past its middle, away from the corner, it gave 60.
- **Area:** Tools > Measurement > Area, click the corners, right-click, Close. The palette at the left shows it for the world and for the paper.
- **Order:** Format > Bring to Front, Send to Back. After Send to Back the screen shows the old order until View > Redraw.
- **Exact points while drawing:** go near the point, then press one letter. I takes the nearest crossing, V the nearest corner. It works for lines and for sizes.
- **A circle by its distance around:** give the centre, then type into Circumf. at the bottom left, not Radius.
- **Making one thing larger:** select it, type XScale and YScale at the bottom left, Return.
- **Moving corners:** Modify > Stretch, drag a window over the corners, click a corner to hold it by, then where it goes. The sizes follow.
- **Selecting several:** click the first, Shift and click the others. Never click on a blue square: that's a handle, and it squashed one of our shapes flat.
- **Guides:** Insert > Construction. Edit > Clear > All Constructions takes them all away.
- The submenus of Edit move to the right when the undo entry at its top is long.
- **Text height:** the first click after typing a height only leaves the field. Click the place a second time.
- **Layers** are in Options > Layers **[read only]**. We made ours by script.
- **Scripts:** Tools > Run Scripts runs files in its own Basic. That's how we made most drawings. A script can also open and save by file name, and the extension chooses the format.

## 5. Files

- `.TCW` drawing, `.TCT` template, `.TCX` text, `.WMF` picture. In Wine the windows list only these. Through a script, `.DXF`, `.DWG`, `.DWF` and `.PLT` work too.
- DXF and DWG are for AutoCAD 11 and 12.
- **A DXF or DWG of a drawing with a frame comes back too large or small**, by the frame's scale, although the file is right. Delete the frame first.
- The program can't open its own `.TCX`: it stops at "Loading Header".
- WMF comes back with its text missing or damaged. DWF and PLT leave the frames empty.
- Each save keeps a backup of the last version, unless it's switched off in Options > General.

## 6. Practice

- `tools/walls-by-hand.txt`: outer walls, two inner ones, two T-joins, a corner and a dimension. **84 seconds.** `pictures/walls-first-meet.png`, `walls-joined.png`.
- `tools/bench-by-hand.txt`: a tree, one board, five copies round it, two lengths and an angle. **96 seconds.** `pictures/copies-round.png`. The angle came out as 300, see above.
- `film-steps.md`: the bench round a tree from our film, with every click. **9 minutes** at the speed of a hand, four times without a stop.
- The first tries failed because the pointer went diagonally into the submenus.
- `workshop` has its doors and names from a script, and the rest by mouse at machine speed.

## 7. Not tried, or didn't work

- Pictures and embedded documents: "Failed to create object" in Wine, also with Paste Special.
- Printing and Page Setup, as there's no printer. The page size comes from the wizard.
- Trace, chamfer, trimming, splitting, node edit, tangent lines and circles, snaps, copies in a row or a grid.
- Align, send by mail, windows side by side, customised menus.
- FloorPlan and other old formats. Custom properties: we saw no place for them.
