# CadStd Lite: how to work it

CadStd Lite is the free edition of CadStd, a small 2D drawing program for Windows. We used version 3.7.9 (program file from March 2023) and looked at 3.6.4 (2005).

- We tried everything here on the real program, except lines marked **[read only]**.
- Places on the screen are pixels in a window that fills 1024x768, with 0,0 at the top left.
- Pictures are in `pictures/`. The feature table is `features.md`, and sizes and times are in `size.md`.

## 1. Getting and starting it

**Terms, 3.7.9.** The installer and the About box say that the author grants free use of the unmodified executable, as is. They also say: "Commercial use of this software is limited to 30 days from time of first installation". The PDF, PostScript and SVG files it writes carry a line that says "NON-COMMERCIAL USE ONLY". Regular users are asked to think about buying Pro.

**Terms, 3.6.4.** Free use of the unmodified program, and permission to copy the unmodified installation files. We saw no limit on commercial use there.

It has no trial period and asks for no key. The tools that only Pro has are greyed out.

**On the emulator machine.** It runs well under Wine 11, with no network and no other parts installed. From `tools/`:

| Do this | What happens |
|---|---|
| `bash boot.sh` | starts the hidden display and makes the Wine prefix |
| `bash app.sh PROGRAM` | runs a Windows program in a 1024x768 desktop there |
| `./u 'CMD' 'CMD'` | sends mouse and keys, and fetches the pictures it named |
| `bash pr.sh OUT CMD P G F` | the same, with a sheet of prompts (P), drawing areas (G) and whole windows (F) |
| `bash pause.sh on`, `off` | freezes and wakes the program |

The help page needs an HTML viewer that Wine doesn't have here: "The Help files are missing or you need to install an HTML viewer".

## 2. The screen

- Title bar with the file name and (Modified) or (Unmodified). It can lag behind after a typed entry.
- Menus: File, Draw, Edit, Select, Unselect, Settings, Undo, Redo, Window, Help.
- A row with the line type, own width, layer, grid, snap choice, and seven snap buttons.
- The drawing on black, with the paper as a dashed line and the origin as two arrows.
- Icons on the right for nearly everything, and the 16 layers as colour squares.
- Below: boxes for X, Y, Dist and Ang, then the prompt line, then the pointer's place, distance and angle, and how many objects are selected.

**The prompt line is the thing to watch.** It always says what the program waits for, like "Circle : Radius?".

At the start, and for File > New, a Startup Wizard asks for a Blank Drawing, the Drawing Scale Expert or the Gedcom Import Helper (family trees). We used the first two. Blank Drawing uses the saved settings. The Scale Expert asks for units, paper and the size of the real thing, then sets the scale. 200 x 100 mm on A4 gave 0.7:1.

## 3. How a command goes

1. Pick a tool, from a menu, an icon, or with Alt and letters.
2. Give the points it asks for.
3. **Right click ends it.** With line, polyline, spline and arrow, the right click ends the row of points. A second one ends the tool.

- A right click with no tool running starts the last tool again.
- Escape cancels.
- "Emulate Right Mouse Button" does a right click for people with one button.

### Giving a point

- Click. The point jumps to the grid if snap is on Grid.
- Type in the X box, Enter, then the Y box, Enter. Tick **Abs** for places on the sheet. Without the tick, the numbers are a distance from the last point.
- Or type in Dist and Ang, Enter after each. 30 and 120 gave a line 30 mm long at 120 degrees.
- One-time snaps: press the button, then click near the object. The prompt adds, for example, "(Snap to End of?)".

| Button, left to right | Finds |
|---|---|
| 1 | where two objects cross. Click both |
| 2 | the line that touches two circles. Use it for the first point, click both circles, and the whole line is placed |
| 3 | centre of a circle or arc |
| 4 | end |
| 5 | middle |
| 6 | the touching point on a circle, for the second point of a line |
| 7 | the point square to a line, for the second point |

The last two are grey until the line has a first point. Snap can also be set to Angle, with 15, 30, 45, 60 or 90 degrees, or None.

### Selecting

- Most edit tools ask "Select Entities". Click the objects, then right click to go on.
- Drag a box to the right to take what is inside, and to the left to drop objects from the selection.
- Objects that are already selected are used at once. **Use Unselect > All first**, or an old selection gets changed too.
- Select > Vertex Win takes corners only: two clicks for the box. A Move after that stretches the drawing. We moved two corners of a line and the third stayed.

## 4. Drawing

| To | Keys | Then |
|---|---|---|
| Line | Alt+D, L | points, right click |
| Polyline | Alt+D, P | points, right click. It stays one object |
| Rectangle | Alt+D, R | two corners |
| Circle | Alt+D, C | centre, a point on the edge |
| Arc from centre | Alt+D, 1 | centre, start, end |
| Arc, ends then middle | Alt+D, 2 | start, end, a point between |
| Arc through three points | Alt+D, 3 | start, middle, end |
| Ellipse | Alt+D, E | centre, first radius, second radius with its angle |
| Curve (B-spline) | Alt+D, B | points that pull it, right click |
| Arrow | Alt+D, A | head first, then corners, right click |
| Text | Alt+D, T | words and size in a window, place, angle |
| Dimension | Alt+D, D, then H, V or D | first point, second point, place for the figure |
| Another drawing | Alt+D, I | file, place, angle |

The B-spline touches only its first and last points. The others pull it.

Text has five sizes, and the window has buttons for the degree, plus-minus and diameter signs. When you type the angle, the text may not show until the next redraw.

Dimensions work out their own figure. One look (Settings > Dimension) goes for the whole drawing.

**Line types** are Visible (thick), Thin, Hidden, Center, two Cutting planes, Phantom, two Stitches, Chain and User Defined Width. On the screen all but the last are one pixel wide. PDF shows the true widths.

**Layers.** There are 16, with fixed colours. Click a colour square to draw on it. Click the coloured button in the top row to choose which ones show. Hidden layers stay hidden for the next new drawing.

## 5. Changing

| Tool | Steps |
|---|---|
| Copy, Move | select, right click, From?, To? Copy goes on asking To? |
| Rotate | select, right click, centre, angle (by mouse or in the Ang box) |
| Mirror X | flips left and right about a point. Asks "Copy While Mirroring?" |
| Mirror Y | flips top and bottom |
| Scale | factor in a window, select, right click, fixed point |
| Array 2 (Rect) | columns and rows, select, right click, two corners that give the spacing |
| Array 1 (Polar) | number of extra copies and the angle between them, select, right click, centre |
| Delete | select, right click |
| Change > Entity | click an object, click its corner, click the new place. On a circle it changes the radius |
| Change > Text, Text Type, Line Type, Layer | select, right click, window |
| Join Lines | two lines with a common end become one polyline |
| Simplify | turns dimensions, dashes, curves and polylines into plain lines. Asks first |
| Undo, Redo | Alt+U, Alt+R. **Four steps only** |

Greyed out in Lite: angular and radial dimensions, chamfer, fillet, gap, intercept, offset, project, replace text and trim.

So there is no trimming and no rounded corner. Draw an arc by hand and place the line ends with snaps.

## 6. Looking

Home shows the whole sheet, Page Up and Page Down zoom, F3 centres, Window > Zoom Window takes two points. The wheel zooms if Settings > Display has it on **[read only]**. Settings > Display also turns off the icons and the black background. Query Element gives an object's type, places, length and the running total of lengths.

## 7. Files

- Save and Save As write `.cad`. File > Save Settings keeps units, paper and grid for new drawings.
- Export writes DXF, HPGL, PDF, PostScript, SVG and DAE. The first two and DAE are clean. The other three have a grey line of text at the bottom.
- "Simplify" in the Export window turns text and dashed lines into simple lines. HPGL always does it.
- Open and Import both read DXF. Dimensions, arrows and splines come back as plain lines.
- Print has three ways to fit the paper, and copies to several sheets. We didn't print.
- Edit > Copy Clipboard copies a picture, a drawing or the whole window. We didn't paste the result anywhere.

## 8. Things that went wrong for us

- An old selection was moved along with the new one. Unselect > All helps.
- A plain Enter doesn't press OK in the two Array windows. Click it.
- Exporting marks the drawing as changed, so New asks about saving.
- New keeps the last layer, line type and hidden layers.
- After an undo of more than four steps nothing happens, and there is no message.
- A Query window stays open behind other windows until you close it.
