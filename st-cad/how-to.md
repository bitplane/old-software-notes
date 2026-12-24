# ST-CAD: how to work it

ST-CAD is a shareware program for flat technical drawings on the Atari ST, TT and Falcon. It is in German. We used version 1.63 from 2000, the edition for the 68030, and looked at 1.03 and 1.60.

- We tried everything here on the real program, except lines marked **[read only]**. Those come from the program's own guide.
- Places on the screen are pixels in a screen of 896x672, with 0,0 at the top left.
- Pictures are in `pictures/`, the feature table is `features.md`, sizes and times are in `size.md`, and our drawings are in `drawings/`.

## 1. Terms

- Shareware. It may be tested for four weeks free of charge. Regular use needs a fee (50 DM, then 25.56 EUR) and a personal key.
- It may be passed on only complete, with all files, and unregistered. Commercial distributors need the author's permission.
- Unregistered limits: 2 drawings open, 200 objects in each, 500 characters of text by the guide (the program's own Info window says 1024), 40 objects of undo, no DXF export, and a cross printed over the output.

We didn't use a key or change the program. We don't know whether a key can still be had.

## 2. The setup we used

- Hatari 2.6.1 as a TT with a 68030 at 32 MHz and 16 colours at 896x672, with the free EmuTOS 1.4. No Atari ROM is needed.
- ST-CAD asks for NVDI from 3.02 or SpeedoGDOS from 5. The free fVDI with its FreeType module and the Liberation fonts did instead, with the gaps listed in section 9.
- The clock was set to December 2000.

`tools/` has the scripts. `boot.sh` starts the emulator, `do` runs a few lines of Python with mouse and keys and fetches pictures, `stc.py` has a function for most commands, `dvg.py` lists what is in a file.

The Undo key is Scroll Lock in Hatari. Don't press F11 or F12, which are Hatari's own.

At the start there are two questions about missing fonts and the About window. Return closes them.

## 3. The screen

- Menus: ST-CAD, Datei (file), Bearbeiten (edit), Fenster (window), Extras, Optionen (options), Hilfe (help).
- A line with the current layer.
- The status line: place of the pointer, then the command ("Befehl="), the switches R (grid), O (right angles only), F (snap), and at the right what the program is waiting for.
- The drawing. The sheet is a dashed red line.
- Four toolboxes that open at the middle of the screen. A left click in the empty drawing, or Return, opens the one for drawing. They close when you pick a tool.

| Toolbox | Key |
|---|---|
| 1, Zeichnen (draw) | Return |
| 2, Editieren (edit) | Shift Return |
| 3, Maße (dimensions) | Alt Return |
| 4, Extras (filled areas) | Control Return |

A small arrow on an icon means that it has several kinds. Hold or click it for the list.

**Words in the prompt:** PT point, IND click on an object, CEN centre, RAD radius, W angle, L length, NEXT PT next point. The letters in brackets are the values that you can type.

## 4. How a command goes

1. Pick a tool.
2. Give points, by click or by typing.
3. Most tools start over at once for the next object. A right click, Escape or Undo leaves the tool.

There's no key for "finish" apart from the right click. Polylines, and picking objects, end the same way.

### Typing values

Type a letter, the number, Return: `x` 20 Return, `y` 30 Return gives the point 20,30.

| Letter | Value |
|---|---|
| X, Y | place |
| L, W | length and angle from the last point. 0 is right, 90 is up |
| B, H | width and height, for rectangles |
| F | factor, for offset |
| R before X or Y | from the last point instead of the origin **[read only]** |

The box for the value is a calculator too: `47.3/2` gave 23.65. F1 to F6 can hold points: Extras > Punkt-ID stores them. We saw the window with the six keys, but didn't use a stored point.

Give the program a moment between values. Letters typed before the prompt has changed are lost.

### Catching points

Move the pointer near the object and press a letter. No click is needed.

| Key | Finds | |
|---|---|---|
| e | Endpunkt | end. Tried |
| s | Schnittpunkt | crossing. Tried |
| z | Zentrum | centre of a circle or arc, with the pointer on its edge. Tried |
| m | Mittelpunkt | middle of a line. Tried |
| q | Quadrant | the nearest point of a circle at 0, 90, 180 or 270 degrees. Tried |
| t | Tangente | where a line from the last point touches a circle. Tried |
| d | Punktobjekt | a point object **[read only]** |
| o | Schnittpunkt | where the new line crosses an object **[read only]** |

They need a prompt that waits for a point. Pressing one before that does something else or nothing. Optionen > Objektfang makes the program catch ends, middles, crossings and centres by itself.

F7 grid, F8 right angles only, F9 snap to steps. The steps are set in Optionen > Zeichnungshilfen (1 mm, and 10 mm for the grid).

### Selecting

The commands in the Bearbeiten menu work on selected objects. Alt M opens a list: Alles (all), Layer, Fenster (window), Objekt, letzte Auswahl (last selection), and the same with "zurück" to unselect.

- A window takes only what is completely inside. If one line of a group is inside, the whole group comes along.
- After selecting, right click to leave the selecting mode. The objects stay selected, in magenta.
- They stay selected after a change too. Unselect all before the next job.
- If nothing is selected, the commands ask for an object.

## 5. Drawing (toolbox 1)

| Tool | What it asks for |
|---|---|
| Point | place. The shape and size are in Optionen > Zeichnungseinstellungen, for all points |
| Line | 1.PT, 2.PT |
| Line X-Y | the same, but only level or upright |
| Polyline (Linienzug) | point after point |
| Rectangle | two corners, or a corner with B and H |
| Polygon (n-Eck) | number of sides, then centre and radius, or a side |
| M-Rechteck | angle, length and width of a turned rectangle round a middle line. It draws three sides and leaves one open, on purpose |
| Circle, six kinds | centre and radius, two points and a radius, two points as the diameter, three points, same centre (many radii one after the other), touching two objects with a radius |
| Arc, four kinds | centre, radius, start angle, end angle; two points and a radius; a half circle between two points; three points. Always anticlockwise |
| Ellipse | centre, angle of the long axis, two radii |
| Part of an ellipse | the same, then start and end angle |
| Lot, Winkel | a line square to another one, or at an angle to it |
| Offset (Versetzen) | object, then a distance or a point. It makes parallel lines and circles |
| Tangent | click two circles |
| Text | see below |
| Freehand | draw with the button |
| K-Linie, four kinds | construction lines: level, upright, at an angle, and a ray. They cross the whole window |

Colour and line type are two lists at the bottom of the toolbox. VONLAYER means "as the layer". There are 16 colours and six line types.

If a line group (Liniengruppe) is set, the lists are replaced by seven ready-made lines, thick and thin. The template that the program starts with has line group 0.5. Our own template MEIN.PTP has none.

**Text.** A window takes up to ten lines, the font, height, angle, width, slant, mirror, and one of three ways to fit the text between two points. After OK, click its place. The window keeps its last settings and words.

## 6. Dimensions (toolbox 3)

| Tool | What it asks for |
|---|---|
| Horizontal, vertical, aligned | two points, then a place for the dimension line |
| Turned | two points, the angle, a place |
| Radius, four kinds; diameter across | click the circle |
| Diameter beside | click the circle, the angle, a place |
| Angle, three kinds | two lines, four points, or an arc. Then a place |
| Arrow to a note (Führung) | points, right click, words, place |
| Surface sign | point, angle, words, place |

Before the dimension appears, a window shows the measured figure. There you choose the decimals, a ø sign, brackets and the unit. Without the cross at "assoziative Bemaßung" you can type other words.

The right side of the toolbox has the ends (arrow inside, arrow outside, dot, none) for the left and right end, and the place of the figure.

"Assoziativ" means that the figure is worked out from the points. The guide says that dimensions can't be copied, turned or mirrored **[read only]**.

## 7. Changing

Toolbox 2:

| Tool | What to do |
|---|---|
| Trim both (Trimmen, beide) | click both objects on the parts that stay. They meet in a corner |
| Trim one | click the object to trim, then the one that it stops at |
| Round (Runden) | L sets the radius, then click both. It can trim both, one or none |
| Cut the corner (Fasen) | type L twice, for both lengths, then click both lines |
| Delete a part of a line or arc | click it, then click both ends of the piece. Typed values aren't taken here |
| Delete | separate tools for points, lines, circles, ellipses, hatching, fills, text, dimensions, and one for any object |
| Edit text, move text | click the text. See section 9 |
| Move the figure of a dimension, move its line | click it, then the new place |
| Divide (Teilen) | click, type the number of parts. It sets points |
| Change length | click near the end that moves, then L with the new total length |
| Close an arc | click. It becomes a circle |

Bearbeiten menu:

| Command | Key | What it asks for |
|---|---|---|
| Kopieren (copy) | Alt C | from, to, to, to ... |
| Verschieben (move) | Alt V | from, to |
| Drehen (turn) | Alt W | centre, angle |
| Mehrfach kopieren (copies in a row) | Alt X | a window: number, distance, angle |
| Rotieren (copies round a centre) | Alt R | centre, angle, number. For angle 0 it asks for the number on a full circle |
| Spiegeln (mirror) | Alt S | click a line that is already there. Then: delete the original? Ja or Nein |
| Skalieren (scale) | Alt T | centre, factor |
| Strecken (stretch) | Alt Z | from, to, then a window round the corners that move |
| Schraffurkontur (outline for hatching) | Alt K | nothing. It shows only the selected objects |
| Schraffieren (hatch) | Alt F | a window: distance, angle, crossed, colour, line type |
| Gruppe auflösen (break up a group) | Alt A | click the group |
| Undo, Redo | Undo, Shift Undo | |
| Cut, copy, paste | Control X, C, V | copy asks for a base point, paste for a place and an angle |

**Hatching goes in three steps:** select the outline, Alt K, Alt F. Holes work: select the outer and inner outline together. The outline has to be closed.

**Rotieren counts copies, not the total,** when you give an angle: 30 degrees and 4 made four more lines. With angle 0 the number is the total: 6 gave six holes.

Extras > Eigenschaften ändern (Shift C) changes the layer, colour and line type of the selection. We turned an ellipse red. Extras > Objektparameter (Shift O) shows the numbers of a clicked object, and they can be changed there **[read only]**.

Anzeigereihenfolge puts an object in front or behind. Objekthelligkeit changes the brightness of **all** filled areas, not only the selected ones.

## 8. Everything else

**Filled areas** (toolbox 4): a rectangle, or an area with exactly four corners. Give the last corner twice for a triangle. Eight strengths of the colour, with or without outline.

**Layers** (Optionen > Layer, Shift L): up to 256 **[read only]**, each with a name, colour, line type, and on or off. New objects go on the layer marked "aktuell".

**Symbols.** Select the objects, Alt N, choose or type a library in the SYM folder, give a name and a base point. Alt B puts one in: a window with a list, a preview, scale and angle, then click the place. The symbol becomes an ordinary group. Two libraries come with the program, screws and nuts to DIN 84, and electrics.

**Views** (Extras): Ausschnitt (Control A) zooms to a window, Seite shows the sheet, `+` and `-` zoom. Space draws the screen again. Everything here was tried, with Seite, in and out from the menu.

**Sheet and units** (Optionen): Blattformat for A0 to A5 or a free size, Zeichnungseinstellungen for scale, line group, points and dimensions, Einheiten for mm, cm, dm, m, km, inch. Draw in real sizes. The scale sets how large it comes out on the sheet.

**Files:**

| Kind | |
|---|---|
| .DVG | drawing |
| .PTP | template, the same format. Save a drawing under this ending to make one |
| .SYM | symbol library |
| .BAK | the last version, kept on every save |
| DXF, GEM | import only, unregistered. We imported a DXF. We didn't try GEM |

- New (Control N) asks for the template. "Andere" picks another one.
- Import > DXF: lines, a circle, an arc, text, a point and layers came in. A polyline came in as separate lines. Millimetres or inches follow the setting.
- Extras > Komprimieren clears out deleted objects and ends the undo.
- Printing goes through GDOS. We had no driver for that, so we saw only the window.

## 9. What went wrong

**In the program:**

- It crashed twice when we closed a changed drawing without saving and started a new one, once with two drawings open. Save first, and close down to one.
- A new start uses the template with line group 0.5. The colour list is then missing.
- The text window, the dimension window and the Rotieren window keep their last values.
- Rectangles with typed B and H went to the wrong side when the pointer was there. Typing the opposite corner is safer.
- Drawing white on white can't be seen. White is the first colour in the list.
- After a stray left click the toolbox is open and hides the middle of the drawing. Undo closes it.
- Pieces cut out with the mouse don't snap: we got 39.98 instead of 40.

**Only in our setup, with fVDI in place of NVDI:**

- Text is always drawn level, upright and at normal width, even when the saved angle, slant or width is something else.
- The small texts of dimensions run through their line.
- A text can't be clicked. A selection window works. With a text in the drawing, picking other objects by click failed too, several times. We took the text out, worked, and put it in last.
- Grid dots, and the crosses of the points, don't show.
- "Text in Vektorgrafik" says that it needs NVDI 5.

We couldn't check how these look with the real NVDI.

## 10. Found while filming the lantern

- Come up to a menu's title from below. A pointer that sweeps along the menu bar opens other menus, and a strip of them can stay on the sheet until the next redraw (Space).
- "Move the figure of a dimension" moves it only along the dimension line. It can't be set beside the line.
- For an upright dimension, click the free end first. A first click on a corner of a rectangle once took the whole line, and the size came out as 0.
- A mirrored half comes out as one group. Break it up (Alt A) before a window goes round a part of it, or the whole half gets marked.
- Six millimetre holes on a ring: draw one, mark it, Alt R, click the middle, angle 0, number 12.
