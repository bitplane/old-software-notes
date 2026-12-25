# MaxonCAD 2.5 demo: how to work it

MaxonCAD is a flat drafting program for the Amiga, by MAXON Computer GmbH in Germany. We used the demo of version 2.5 (title box: 30 April 1994), unchanged, from the Amiga Plus CD 2 of 1995.

**The demo can't save.** Every way of saving ends in "Demo-Version: Speichern ist nicht möglich" (demo version: saving isn't possible). It can print. So there are no drawings of ours in its format.

- We tried everything here on the real program, except lines marked **[read only]** or **[not tried]**.
- Positions on the screen are counted 640 across and 512 down from the top left. The program's own screen has 256 lines, so every second one is a copy.
- German names are written as on the screen, with their meaning.
- `features.md` has the commands, `size.md` the counts, times and film ideas.

## 1. Terms

- The text `lies mich` (read me) calls it the current demo version for people who are interested in the product. Copyright 1991 to 1994, all rights reserved. It may not be copied, passed on or translated without permission. Nothing in it limits how long the demo may be used.
- A second text, `vollversion` (full version), gives DM 348 as the price of the full version, DM 198 for students.
- Nothing of the program is in this repo, and none of its sample drawings.

## 2. Setting up

fs-uae, Amiga 1200 with Kickstart 3.1, 68020 at normal speed, 8 MB extra memory, a Workbench hard drive with the demo's folder on it. Scripts are in `tools/`.

| Do this | What happens |
|---|---|
| `./up` | starts the Amiga |
| `./again` | starts it with a serial cable that ends in a file, for printing |
| `./p < script.py` | runs a script with `h`, the driver, and freezes the emulator afterwards |
| `echo 'command' \| ./r './go.sh 40'` | runs a shell command on the running Amiga |

The program needs two names for its folders: `assign CAD:` to its own folder and `assign CADFONTS:` to `cadfonts` in it. An installer comes with it and does that **[not tried]**. `BIB:` for the symbol libraries (the folder `bib`) is optional, but without it the Amiga asks for a disk called BIB. `NOR:`, for standard parts, isn't in the demo.

Double-click `maxoncad-demo`. A title box appears, OK closes it.

## 3. The screen

- A screen of its own, 640 by 256 in 8 colours. Einstellen > Bildschirmauflösung (screen mode) offered an empty list here.
- Each drawing has a window. The title shows the drawing's name and the active layer.
- Below it are the number fields: X and Y, then R (distance from the last point) and W (its angle). To their right is the line that says what the program wants next, sometimes with one or two extra fields above it.
- Right edge: tools in two columns. The right column changes with the tool. Below them the line patterns (left) and widths (right), and at the edge the colours.
- The `+` and `-` at the lower left zoom.

## 4. How it works

There are three ways to give a command: the menus (hold the right button), the tool pictures, and **two letters typed over the drawing**. `l1` is a line, `k1` a circle, `bv` a dimension. There's no Return after them. A text file called `shortcuts` in the program's folder lists them all, and `features.md` has the ones we used.

The command stays until another one is chosen. Read the line at the top right, it always says what comes next.

**Giving a point**

| How | What to do |
|---|---|
| By eye | click |
| On the grid | `ra` switches the grid on and off, `rg` sets it. "dyn. Raster" changes with the zoom, "festes Raster" (fixed grid) keeps its millimetres |
| Typed | click the X field, type, click the Y field, type, Return |
| From the last point | the same with R and W |
| A corner or crossing | `ps`, then the two lines |
| A centre | `pz`, then the circle |
| Top, side or bottom of a circle | `pq`, the circle, the side |
| Middle of two points | `pm`, then both |
| Square to a line | `pl`, a point, the line |

Points don't catch on corners by themselves.

**Picking.** Click on the line of an object. With the grid on, the click jumps to the grid first and often misses, so switch it off or pick where the line crosses the grid. For text and dimensions, click on the letters.

**Selecting.** Many commands ask for "Element(e) wählen", so pick one object. For several, use Bearbeiten > Selektion first: Alles (all), Mehrere (two corners, `sm`), Elementkette (a chain of lines), innerhalb Polygon (inside an outline).

- **What is selected stays selected after copying and hatching**, and the next command uses it again. Clear it with Selektion löschen.
- **Element löschen (delete) is the other way round.** Choose it first and select afterwards. If something is selected before, nothing gets deleted.
- The Selektionsfilter limits selecting to some kinds of object, widths, patterns or colours. Filter on "Schraffuren", then Element löschen, then Alles selektieren removes all hatchings and leaves the rest. Set it back to "alles" afterwards.

**Undo goes back one step only.** A second `u` brings the step back.

## 5. Drawing

| Tool | Keys | Clicks | Remark |
|---|---|---|---|
| Line | `l1` | start, end | each line is on its own |
| from its middle, parallel, square to | `l2` `l3` `l4` | as asked | |
| Tangent from or to a circle | `l6` `l7` | point and circle | |
| Circle | `k1` | centre, edge | or type the radius in the extra field |
| through 2 points, 3 points | `k2` `k3` | | |
| Arc | `b1` `b2` `b3` | centre and 2 points, 2 points and centre, 3 points | anticlockwise |
| Ellipse | `e1` `e2` `e3` | centre and corner, the same and a turn, centre and two radii | |
| Rectangle | `re` `rm` | two corners, middle and corner | one group |
| N-Eck | `nk` | centre, radius, turn | the extra field N holds the number of corners, 6 at first |
| Polygon | `py` | points | a double click ends it, or a click on the start |
| Freihand (freehand) | `fh` | hold and draw, then click | |
| Doppellinie (double line) | `dl` | start, end, side | the extra field D is the width. For walls |
| Ausbruch (opening) | `db` | both lines of the wall | type the width in D first, or it draws a single line across |
| Text | `tl` `tm` `tr` | left, centre or right end, then type | Return starts the next line |
| Hatching | `sb`, then `ss` | see below | |

**Text mode doesn't end by itself.** Typed commands land in the text, and neither Return nor Escape ends it. Choose the next command from the menu or the tools.

**Colour, pattern and width** count for what comes next: `c0` to `c7`, `m1` to `m6`, `d1` to `d6`. Bearbeiten > Neue Attribute gives the present ones to an object **[seen up to its question]**.

**Hatching** (Schraffur) goes wrong easily:

1. Draw each area so that its edges end at its corners. A line that runs on past the area lets the hatching out, and it spreads over everything around.
2. Clear the selection.
3. `sb`, and click every edge of one area. `sg` instead takes corners one after the other, and the last click on the first one closes it.
4. `ss`, and click inside the area.
5. Clear the selection again before the next area.

Holes inside stay empty if their outline is picked too. `st` chooses the pattern, its size and angle.

**Dimensions**

| What | Keys | Clicks |
|---|---|---|
| Level or upright | `bv` | two points, place of the line |
| Along a slope | `bp` | the same |
| Diameter, radius | `bd` `br` | circle, place |
| Angle | `bw` | tip, two points, place |
| Pointer with an arrow | `pf` | tip, end. Its words are a separate text |

The program writes the figure. The extra field T is text for the next dimensions, and it stays until it's changed. In it, `#` stands for the measured figure, so `ø# j6` gives ø95 j6. Click or type the two points first and fill in T after that: points typed after T aren't taken.

The ø is Alt+O on the Amiga keyboard. The emulator doesn't pass Alt on by itself, so `tools/again` gives F9 that job.

Bemaßung > Format der Maßzahl sets the decimals. "keine 0en hinter dem Komma" (no zeros after the point) turns 20.0 into 20. It's a switch, and it stays on for the next drawing.

**Start a dimension away from hatching.** Beside a hatched area, `bv` can move its first point to the end of a hatching line, even when the point is typed. A 4 mm step came out as 4.4 that way: on the printed page the dimension began exactly where a hatching line ended, 0.4 mm from the corner. Taken from the other side, with the hatched corner as the second point, it was 4. Look at every figure before printing.

**The place for the number is pulled the same way.** The click that places a dimension also jumps to a line end nearby. A 3 mm step beside the arrow of a finished 20 came out as an upright 35, though the preview was right until the click. In a view of about 0.2 mm to a screen point, a click 1.5 mm from the arrow's end gave the upright 35 each time, and one 1.7 mm or more away gave the level 3. Stay well clear of other line ends, or undo with right Amiga+U and place it again.

## 6. Changing

| What | Where | Remark |
|---|---|---|
| Trim one line | `t1` | click the end that stays, then the line to cut at |
| Trim two to a corner | `t2` | |
| Round | `r2` | two lines, then a click where the centre belongs. The radius is in the extra field |
| Chamfer | `f2` | two lines. The two lengths are in the extra fields, 2 mm at first |
| Move, turn, scale, mirror | Element ändern (change) | objects, then the points it asks for |
| The same with a copy | Element kopieren | `kv` moves, `kd` turns, `kf` mirrors |
| A row of copies | `mv` | object, from, to, number |
| Copies round a centre | `md` | object, centre, angle 0, the angle, number. The number doesn't count the first one |
| Stretch | Dehnen | two corners round the part that moves, from, to |
| Take a rectangle apart | Gruppe > Gruppierung lösen | needed before rounding its corners |

## 7. Layers, symbols, files

- **Layers:** Ebene > Neue Ebene makes one, but doesn't draw on it yet. In Ebenenaktivität, S is visible, B is editable, and a click on the name makes it the active one.
- **Symbols:** `sy` opens a list with a small picture. Pick the library, the symbol and a place. The field W turns it. Own symbols: Neue Bibliothek, then Symbol definieren (objects, a fixed point, a name). They last until the program ends, because saving the library is refused too.
- **Opening:** laden. The demo reads MaxonCAD drawings, its own frames in `rahmen` and DXF. The DXF sample, 741 objects, took less than 12 seconds.
- **hinzuladen** adds a drawing to the present one **[only its window seen]**.
- **Slanted views:** Hilfen > Achsen drehen turns the axes for the number fields. Rectangles and circles stay upright.

## 8. Ways out for a drawing

| Command | What happened |
|---|---|
| speichern, speichern als (MaxonCAD 2.0, MaxonCAD 1.x, DXF) | refused |
| Bibliothek speichern (save library) | refused |
| Zeichnung ausgeben > Plotter | "Plotten ist nicht möglich" (plotting isn't possible) |
| Postscript, IFF/TIFF | nothing at all, no message and no file |
| **Drucker (printer)** | **works** |
| Einst. speichern (save settings) | works, but holds settings only |

We printed with Commodore's HP_500C driver to the serial port, density 4, which is 300 dots an inch. The page came out clean and at true size: a frame of 192 by 142 mm measured 192.1 by 142.5. `pictures/flange-print.png` is that page, made smaller. It's a picture of dots, not a drawing file.

The Generic printer driver crashed the Amiga, because it can't print pictures.

## 9. What goes wrong

- Clicking exact places in the whole view. One dot is 0.4 mm there, and a dimension came out as 91 instead of 90. Zoom in first (`z`, the middle, the edge), or type the numbers. `v` shows everything.
- Hatching that spreads, deleting that does nothing, text that swallows commands: see above.
- A damaged file can hang the program. Two of our test files did.
- A drawing whose symbol library isn't found opens without the symbols, and there's no warning.
