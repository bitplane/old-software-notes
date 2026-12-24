# Home Plan Pro 5: how to work it

Home Plan Pro is a Windows program for flat house plans, by Home Plan Software. We used version 5.2.19.13 from February 2010. The title bar says 5.2.19.3.

- We tried everything here on the real program, except lines marked **[read only]**. Those come from its help, or from a menu that we only opened.
- Places on the screen are pixels in a window of 1024x768, with 0,0 at the top left.
- Pictures are in `pictures/`, the feature table is `features.md`, sizes and times are in `size.md`, and our drawings are in `drawings/`.

## 1. Terms

- Shareware. The licence allows 30 days of evaluation free of charge. After that it costs $39.
- The unregistered copy may be copied and passed on free of charge, unchanged.
- The help says that all copies are fully functional. That was true of all we tried: saving, exporting and PDF work without a key. The only sign is a notice at the start.

We didn't register, and we changed nothing in the program. We don't know whether it can still be bought.

Where it came from: [DiscMaster item 23608](https://discmaster.textfiles.com/browse/23608/), the cover disc of a Polish magazine from April 2010, `PCWorld0410.iso/redakcyjne/programy/Home Plan Pro 5.2.19.13/hppro.exe`, 3,521,704 bytes, sha256 starting `71e3d384618f`. A build from 2006 is in item 44302.

## 2. The setup we used

- Wine 11 in a prefix of its own, 1024x768, without a network. It installs with the usual switches of Inno Setup (`/VERYSILENT /DIR=c:\hpp`). A silent install starts the program at the end.
- Nothing had to be fixed for saving.
- PDF and printing want a default printer, or "There is no default printer currently selected" appears. We set up a pretend PostScript printer with `tools/laser.reg` and `tools/laser.ppd`.
- Full-screen cross hairs leave coloured marks under Wine. Switch them off in Preferences.
- The standard text font, MS Sans Serif, looks bad when large under Wine. Arial is fine.
- `tools/` has the scripts. `m` works the mouse and keyboard, `hp` starts the program, `nap` and `wake` freeze it between jobs, `plnhex.py` lists a drawing, and `expo` makes the clicks that export a drawing to every format.

At the start: the evaluation notice (a button runs it unregistered), then a tip of the day and a sample plan.

## 3. The screen

- Menus on top, then a bar of buttons, then a yellow line that says what to click next. Read it. It's the best help in the program.
- Two columns of tools at the left. Rulers along the plan in feet. A small map at the left, and the number of elements below it.
- At the bottom: a row of dots for the zoom, the lengths of what is being drawn, the line style, the Color button and the snap.

| Tool, left column | Tool, right column |
|---|---|
| Select one, 20,98 | Select a group, 54,98 |
| Line, 20,126 | Dimension, 54,126 |
| Polygon, 20,154 | Rectangle, 54,154 |
| Arc, 20,182 | Ellipse and circle, 54,182 |
| Wall, 20,210 | Scaled pattern, 54,210 |
| Door, 20,238 | Window, 54,238 |
| Text, 20,266 | Fast text, 54,266 |
| Fill, 20,294 | Figures, 54,294 |
| Hide, 20,322 | Clone, 54,322 |
| Picture, 20,350 | Bezier curve, 54,350 |
| Parallel lines, 20,378 | Double rectangle, 54,378 |

Redraw is at 37,401 and Color at 867,752. The menus are at y 37: File 15, Edit 46, Options 88, View 131, Preferences 185, Tools 246, Auto Draw 297, Layers 352, Pictures 402, Text 447, Window 491, Tool Guide 556, Help 609, Updates 654.

With the plan at its start and a zoom of 1 inch for each pixel, the plan's 0,0 is at 112,130. So a place in inches is 112 + x, 130 + y.

## 4. How drawing goes

Click a tool, then click the points. No holding and dragging: each corner is a click of its own, and the shape follows the mouse. The tool stays on, so the next click starts another. Escape puts it away.

| Object | Clicks |
|---|---|
| Line, dimension, wall, window | start, end |
| Rectangle, scaled pattern, hide | two corners |
| Ellipse, circle | middle, then a corner of its box |
| Arc | start, end, a place on it |
| Polygon, fill | corners. The last one twice, with a pause between the two clicks |
| Door | hinge, latch, then the side it opens to |
| Bezier curve | start, end, then the two handles |
| Figure | one click for its middle |
| Clone | one click for the top left corner |

Keys while drawing:

- **Space**: next line style. Thin, medium, thick, dashes, dots, and two kinds of dash-dot. For a wall, it puts the thickness on the other side of the line instead.
- **Full stop**: jumps to a point nearby.
- **U**: undo. **Home**: back to the top left of the plan.

Two helpers are on at first, both in Preferences > Drawing. Lines are kept level or upright, and Shift switches that off for the moment **[read only]**. A new line starts at the end of an old one if that's within 10 pixels, and Ctrl switches that off **[read only]**. We turned both off for the test drawings.

Exact sizes: **Auto Draw** has a line, dimension, circle, ellipse, rectangle, wall and walled area "from Cursor Position". Click where it starts and type the size. The line takes an angle too. We tried the line and the walled area, and only opened the one for the rectangle. The others are **[read only]**. "Contiguous Walls" asks for angle and length too, draws the wall, and offers another from its end.

## 5. The tools one by one

**Wall.** 6 inches thick at first, with framing. It lies to one side of the line that is clicked: below, when drawing from left to right. `Ctrl+W` with nothing selected opens the wall settings: thickness, eight fillings, colours, spacing of the framing.

**Door.** Draws the leaf and its swing, and writes the width. How far it opens is in Preferences. The swing is painted white, so it covers whatever was drawn before it. Click hinge and latch along the outer line of the wall and swing the door across the wall, and the wall opens cleanly. Swing it away from the wall, and the wall stays shut behind it. Lay floor tiles before the doors.

**Window.** A narrow box in light blue. Its thickness and colour are in Preferences, and changing the colour there changes the windows that are drawn already.

**Dimension.** The figure appears by itself, in feet and inches down to 1/32. The ends are arrows or slanted strokes, chosen in Preferences for the ones to come.

**Scaled pattern.** Framing, siding, blocks, bricks, tile and shingles, in inches, so they keep their size when zooming. In a rectangle or a polygon. Click the pattern in the list, set its sizes, then press Rectangle or Polygon. The colours stay for the next time.

**Fill.** Draws a polygon with a filling: a colour, 78 hatchings, or 39 small patterns. The figures are made of screen dots and don't scale. "Hide Fill Outline" stays ticked until it's taken off.

**Figures.** Furniture, kitchen, cabinets, bath, office, garden and utilities, seen from above, some from the side. Symbols for plumbing, electricity, heating and alarms. Windows and doors seen from the front. A right click turns the figure by 45 degrees before it is placed, `+` makes it 10 percent bigger.

**Text.** Opens a window for words, font, size, colour and direction. **Fast text** writes straight on the plan with the last font. Every line becomes an object of its own. **Keep to one word.** When we typed "Main room", the R after the space opened the colour window. The words `PrintScale`, `CurrentDate` and `CurrentTime` get replaced when printing **[read only]**.

**Hide.** A white rectangle. It covers what is there, and what is drawn later shows on top.

**Clone.** Puts down the last object again.

**Picture.** BMP, GIF and others from a folder. The program asks whether to turn it, then the picture hangs on the mouse. Double-click to put it down. Until then, menus do nothing useful.

**Auto Draw.** Stairs ask for the height and the width, suggest a number of steps, and draw them from above, from the side or from the front. French doors take the clicks of one door and draw two. "Metes & Bounds" draws a plot from directions and distances and writes them along the lines, in letters that were much too big for our short lines. There are six arrows.

## 6. Changing things

Click the select tool, then the **edge** of the object. The middle doesn't count. A right click on the edge selects it and opens a menu: delete, move, turn, resize, copy, flip, colour, line style, fill, properties. We tried turn, fill and properties there.

- **Properties** shows the place and size in feet, inches and 1/32, and they can be typed. It also has the order, layer, line style and colour. This is the way to put something exactly.
- **Turn** has buttons from 5 to 45 degrees, 90 and 180, and a field.
- **Group**: the second select tool with a box, or `Ctrl+A` for everything. Then the same buttons in the bar.
- **Copy**: Edit > Make a Copy. The copy follows the mouse. Double-click to put it down.
- Tools > Divide a Line Into Two cuts a line where it's clicked.
- Edit > Change Size of Entire Plan saves the plan first, then asks for a percentage. 50 made everything half as big.
- The two arrows in the bar flip what is picked, level or upright.

## 7. Layers

Layers > Add a Layer (F11), a name of up to 10 letters, then "Make new layer the active layer?". F12 opens the small window with Active and Visible, but behind the main window when that's maximised. "Make All Non-Active Layers Invisible" and "Make All Layers Visible" in the Layers menu always work.

A layer without anything on it isn't saved. Nor is it saved which layers are switched off.

## 8. Measuring

- Tools > Calculate Area: click the corners, the last one twice. It writes the square feet on the plan until the next redraw. Our 100 x 50 inches gave 34.72.
- Tools > Calculate Linear Distances: click along the way, the last point twice. A window gives the sum.

## 9. Views

- The dots at the bottom go from 1/32 inch for each pixel outwards. `+` and `-` go one step.
- Tools > Magnify Area: click two corners. View > Make Drawing Fit Screen brings back the whole drawing. It also moves the drawing to the upper left of the plan, so its coordinates change.
- **`Ctrl+S` doesn't save. It's the key for Make Drawing Fit Screen.** Save from the File menu.
- Options > Metric Drawing Mode changes the rulers and figures. It asks first. The mode belongs to the program and not to the plan. **A metric plan opened in USA mode shows wrong sizes**, without a warning: 5000 mm became 13 feet 1/4 inch. Set the mode first, then open. We didn't try converting (F9).

## 10. Files

| To | How |
|---|---|
| Save | File > Save As. `.pln` |
| Copy to another disk | File > Make a Backup. It's the same file again |
| Save a part | select, then File > Save Selected to Clip File. `.clp`. Load Clip File puts it on the mouse, and a double click puts it down |
| DXF | File > Export. AutoCAD 2000 or 14. With several layers it asks how to treat them |
| EMF | File > Export |
| BMP, GIF, JPG | File > Export. Asks for the width, 800 at first |
| PDF | File > Save as PDF File, or Export. It fits the drawing to paper, or takes a scale such as 1/4 inch to the foot. The page is cut to the drawing, and can lose a bit at the edge. The 39 small fill patterns don't come out. Works without registering |

- File > Preview shows the page, and needs a printer.
- It can't read DXF.
- **A DXF counts in screen dots.** Its size depends on the zoom.
- Pictures go to the program's own folder at first, not next to the plan.
- When a plan is opened, the view starts at its top left corner and the zoom fits it. Preferences > Start up can keep the saved zoom instead **[read only]**.

## 11. Traps

- **The text window offers "Plan by:" with the name of the Windows user.** Take it out if the plan will be given away.
- **A plan with a picture holds the picture's whole path**, which can have a user name in it.
- Small windows that say "Plan saved" or give a sum must be closed first. Clicks elsewhere are lost until then.
- After drawing, the first click on Color may do nothing.
- In the text window, letters typed while a button has the focus work as shortcuts. Type the words first, and choose the direction last.
- Text can only be turned in a TrueType font.
- The size field in the text window is a list, and typing 24 may jump to another size.
- Undo doesn't reach back over a walled area made with Auto Draw.
- The number fields have a 0 in them. Clear it, or 10 becomes 100.
- Tool settings, such as colours and "Hide Fill Outline", stay for the next object, also in another plan.
- "Move selection. Double click to anchor" means that something still hangs on the mouse. Finish it before using a menu.

## 12. Not tried

Printing on paper, fax and email. Search for Plan Files, Manage Backed Up Plans, the usage log, Edit Existing Colors, toolbar shortcut keys, contiguous lines, dimensions and curves, the snap grid, dimension between two parallel walls, View All Text and Create a Column. Converting a plan to metric.
