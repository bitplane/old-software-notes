# GammaCAD PRO 3.00: how to work it

GammaCAD PRO is a flat CAD program for Windows, by Gamma Software. Release 3.00 is from November 1996 and is for Windows 95. It was used unchanged, from the shareware package.

- Everything here was tried on the real program, except lines marked **[read only]**, which come from its help.
- Positions on the screen are pixels in a window that fills 1024x768, with 0,0 at the top left.
- The feature table is `features.md`, counts and film length are in `size.md`, and our test drawings are in `drawings/`.

## 1. Terms

- It's shareware. You may evaluate it for 40 uses or 60 days, whichever comes first. After that it was $40 to go on.
- Each start shows how many uses are left, with Order, Evaluate and Help (`pictures/evaluation-notice.png`). Starts through automation count too, and three of them took six off.
- While uses are left, nothing is held back. At 0, only Open and DXF export work **[read only]**.
- The licence forbids changing the program or taking it apart. The unaltered package may be passed on.
- We used one install, never reset the counter, and the last notice said 24 left.

## 2. Setting up under Wine

It ran in Wine 11 on a hidden display. Four things needed care.

| Trouble | What it needs |
|---|---|
| "Unable to open/create Stream 'OcDocument'" when saving, and saved files that vanish when the drawing closes | Wine and Windows 95 treat one file option (delete on release) differently. `tools/fix-wine-ole32.py` makes a private copy of Wine's own `ole32.dll` without the difference. GammaCAD isn't changed |
| No page outline, and View > Zoom page is grey | a printer must exist. `tools/laser.reg` and `laser.ppd` define a pretend one |
| Clicks land a few pixels off | run it in a Wine desktop of its own: `explorer /desktop=gcad,1024x768` |
| Ctrl+Z, Ctrl+R and Delete often do nothing | use the menu. Ctrl+L, Ctrl+U and the Alt letters worked. I don't know if real Windows does this |

The font box has empty lists in Wine, and a name typed there is dropped. `tools/fix-wine-comdlg32.py` makes a private copy of Wine's own `comdlg32.dll` that puts this right. Then type the start of a name, and the box finds it. Fonts set through automation always worked.

`tools/serve` starts the program, and `tools/up` starts the display first. Click Evaluate, then answer No if it asks to show the welcome next time.

## 3. The screen

- Menus and one row of buttons at the top. From the left: open, save, undo, add, remove, cut, copy, paste, break, extend, line, arc, circle, text, STOP, three for zooming, then colour, type and size, and help.
- A column of snaps at the left: digitizer, none, grid, midpoint, end, centre, point, nearest, intersection, tangent, perpendicular.
- The drawing in the middle. The green outline is the page, and the dashed one is the part that prints.
- A panel at the right: pointer x and y, length and angle from the last point, DX and DY, the layer, and what's set for lines, text, points and fills.
- **The prompt at the bottom left says what the program wants next.** Watch it all the time.

`pictures/menus.png`, `submenus.png`, `option-boxes.png` and `more-boxes.png` show every menu and the main boxes.

With the page view, x on the screen is 48 + 58.3 X and y is 735 - 58.3 Y. If a symbol library is open, the drawing starts 50 pixels further right.

## 4. How a command works

1. Pick the command from the menu, a button or a key.
2. Give the points that the prompt asks for.
3. It starts again by itself. Press Esc, or pick another command, to leave it. For a chain of lines each new line starts at the last point; Esc ends the chain.

**Points.** Click, or press the **right button** in the drawing for a box where you type x and y. It also takes a distance and angle, or an offset from the last point. The numbers are selected when the box opens, so just type. Ctrl+A first spoiled the number in some boxes. Tab goes to the next field, and Return is OK.

At prompts for an angle or a scale, the right button opens a box for that number.

**Snaps.** A snap stays on until you pick another or None. `Grid` rounds to the grid step. The others find a place on the object near the click.

## 5. Drawing

| Object | Points |
|---|---|
| Line (Ctrl+L) | start, end, next end... |
| Arc (Ctrl+A) | **start, centre, end**. It always goes anticlockwise, so start on the right for an arch |
| Circle (Ctrl+I) | centre, a point on it |
| Ellipse | centre, end of one axis, length of the other |
| Point (Ctrl+P) | place |
| Rectangle | two corners |
| Polyline > Open, Closed | points, then Esc |
| Text (Ctrl+T) | the words in a box **first**, then the place. The help says the other way round |
| Fill / Hatch | click the edge of a polyline or rectangle. It can't fill a circle or loose lines |
| Bitmap | choose a BMP, then one place, or two corners for "Scaled 2 point" |
| Insert symbol | choose a SYM, then place, scale, angle |

**Settings go with the layer.** Colour, line type, width, font, text height and so on are all in Options > Layer properties, and they count for what's drawn next. Each layer remembers its own.

- Line types: solid, dash, dot, dash-dot, dash-dot-dot. Only lines of width 0 show them **[read only]**.
- Text in the font it starts with (System) shows at one size, whatever height is set. Choose a real font first.
- Text angle turns the line of text. Text orientation did nothing to Arial.
- The fill type starts as Solid, so a first hatch comes out black.

**Dimensions.** Horizontal, vertical and parallel ask for two ends and a place for the line, then show the measured value in a box where you can change it. Radial asks for the arc or circle, then a place. Leader asks for the arrow head, the other end, then the words. They're plain lines and text once drawn, and don't follow the object.

## 6. Changing things

**Select first.** Drag a box over the objects. Anything inside it or crossing it is selected, turns grey and gets small green boxes. A click doesn't select. The + button makes the next box add, and the - button makes it take away; press them again to switch them off. Edit > Clear drops the selection. Edit > Select one is a mode that stays on, and clicks go on meaning "select" until you leave it.

| To | Do |
|---|---|
| Move, copy | Edit > Move or Copy, a point to hold, a point to drop. After Copy, the original stays selected |
| Rotate | Edit > Rotate, the centre, then a point or the right button for the angle |
| Scale | Edit > Scale, the fixed point, then a point or x and y factors |
| Mirror | Edit > Mirror, two points on the mirror line, then say whether the old one goes |
| Move with the middle green box | click it, then click the new place |
| Delete | Edit > Delete |
| Change colour, type, layer... | Edit > Change, pick one thing, OK, then its own box |
| See its numbers | Edit > List |
| Undo | Edit > Undo or the button. It goes back several steps. **Saving clears it** |

The outer green boxes scale and the one furthest to the right rotates **[read only]**.

These work on single objects and need no selection:

| Modify > | Asks for |
|---|---|
| Break end | the end to cut, the place |
| Break middle | the object, two places |
| Extend | **the boundary first**, then the line. They must really meet, or it says "Unable to extend drawing element!" |
| Offset | the object, on the side where the copy goes, then the distance |
| Fillet | a radius, then two lines. It trims or lengthens them. Radius 0 makes a sharp corner |
| Explode a polyline | the polyline. It becomes separate lines, which can then be broken or rounded |
| Change text | the text |

## 7. Symbols

Any drawing saved as a SYM is a symbol. Set its handle first with Options > Drawing properties > Set base point.

File > Load symbol lib offers 16 sets with 136 symbols: electrical, floor plans, furniture, landscape, maps, networks and polygons. One set becomes a second column of buttons at the left. Pointing at one shows its name in the prompt.

Pressing Return at the scale prompt takes the pointer's place as the scale, which gives huge or squashed symbols. Use the right button and type the numbers.

## 8. The page and files

- File > Page setup > Fit drawing to page works out a scale and offers it. Print/plot scale sets it, in inches or metric. Position drawing on page asks for the page's corner.
- File > Print/plot setup has the paper size. The page is only an outline, and the drawing itself never changes size.
- Save As offers a drawing (GC1) or a symbol (SYM), both version 3. It can't save for version 2.
- DXF export writes the whole drawing for AutoCAD release 12. **Fills and bitmaps are left out.** DXF import adds to the open drawing.
- Version 1.10 drawings open. Version 2 ones should too **[read only]**.
- Printing to a file got as far as asking for the name, but no file came in our setup.
- Edit > Copy and Paste ask for a point to hold and a point to drop, and go on pasting until Esc.

## 9. Traps met while practising

- The arc's order. I gave the centre first and got three quarters of a circle.
- The solid black fill, for the reason above. Edit > Change > Fill / Hatch Type put it right in 10 seconds.
- Zooming, and even opening a file and looking at it, can count as a change, so it asks "Do you want to save the changes?".
- Print/plot setup is close to Save As in the menu. Typing a file name there changes the paper.
- Automation: `CreateSymbol` takes radians and `SetTextAngle` takes degrees. A drawing with dimensions made by `CreateLinearDim` and `CreateLeader` gave "Error writing to the output file!". Ones made by hand save.

## 10. The practice piece

`drawings/gate.gc1` and `pictures/gate.png`: a garden gate with two hatched posts, two rails, nine bars, an arch, two dimensions and a title. The grid snap at .25 did all the placing. It took 2 minutes 25 seconds at hand speed, and 30 seconds more to put right the arc and the hatching.
