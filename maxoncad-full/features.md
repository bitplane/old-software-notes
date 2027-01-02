# MaxonCAD 2.5 full release feature checks

The eight top menus are **Zeichnung**, **Ebene**, **Symbole**, **Zeichnen**,
**Bemaßung**, **Bearbeiten**, **Hilfen** and **Einstellen**. The right-hand
palette has tool pictures, with separate rows for line width and pattern.
The CAD screen uses 640 by 256 pixels. The emulator doubled that image
to make text easier to read.

| Feature | Action | Observed |
|---|---|---|
| Free-position line | `l1` and two clicks | A separate line for each pair of clicks. |
| Exact line | `l1`, then X and Y and Return for each point | The file records integer micrometre values for whole-millimetre entries. |
| New drawing | Zeichnung > Neue Zeichnung | Own window and a layer named from the drawing name. |
| Save As | Zeichnung > Zeichnung speichern als | Three drawing formats. The dialog also offers all, active or visible layers. All layers was used for the fixtures. |
| Load | Zeichnung > Zeichnung laden | Reads the full program's own MaxonCAD 2.0, MaxonCAD 1.x and DXF exports. |
| Drawing output | Zeichnung > Zeichnung ausgeben | The menu offers Drucker, Plotter, Postscript and IFF/TIFF. |
| Circle | `k1`, centre and edge | A whole circle in all three formats. |
| Circular arcs | `b1` or `b3` | Centre and two end positions, or three points on the curve. |
| Ellipse and turned ellipse | `e1` and `e2` | Native curves. DXF writes their outlines as polylines. |
| Rectangle, open polygon, six-sided polygon | `re`, `py`, `nk` | Each is a group of line segments in the native file. A double click ends the open polygon. |
| Colour, line pattern and line width | `c3`, `m3`, `d4` | Each command affected later strokes. |
| Layers | Ebene > Neue Ebene and Ebenenaktivität | Creating a layer leaves the former layer active. Click the new name in Ebenenaktivität to draw on it. |
| Text | `tl`, position, text, Return | Return commits the first line and offers a new one. Choose a palette tool to leave text entry. |
| Horizontal and radius dimensions | `bv` and `br` | The generated figure is stored with the dimension geometry. |
| Hatch by corners | `sg`, select vertices and repeat the first vertex, then `ss` and click inside | The file has a group of clipped hatch strokes. The calculation flashes a progress percentage. |
| Statistics | `si` | Shows counts by type for visible and hidden geometry. |
| EPS output | `pc`, then EPS Ausgabe | Writes vector strokes to a file. |
| Own symbol library | Symbole > Neue Bibliothek, then `sd` and Bibliothek speichern | Defined one rectangle about its corner and saved it in a library. |
| Symbol instances | `sy`, library, symbol, then location | Placed two instances after loading the separate library in a fresh launch. |
| IFF and TIFF | `if`, file destination and chosen output button | Both rasters decode to the same foreground count. |
| Point styles | `p1`, `p2`, `p3` | Dot, cross and circle mark. Both legacy 1.x and DXF omit these in the export. |
| Freehand | `fh`, drag and click the end | Stored as relative steps in both binary drawing formats. |
| Elliptical arc | `eb`, centre, radii corner, start and end | Preserved as a curve in the binary drawings. DXF writes a polyline. |
| Raw PostScript | `pc`, then Postscript Ausgabe | Emits the same page operators as the EPS body and a final `showpage`. |
| HP-GL | `pt`, Plotterparameter, set Gerät to a filename, then Plotten | Direct file output with pen commands and absolute plot positions. |
| Mirror with a copy | `kf`, pick the source and two points of the axis | The reflected line appeared on the opposite side. The source stayed selected. |
| Undo | `u` | Removed the mirror copy. A second `u` put it back. |

The full release menus were inspected in a drawing window. In addition to
the exercised commands the menu offers drawing merge, layer copying and
colouring, standard parts, polygon smoothing, angle and area measurement,
grid and tablet settings, function-key assignments and backup settings.
The dedicated printer, digitizer and standard-parts workflows are open.
