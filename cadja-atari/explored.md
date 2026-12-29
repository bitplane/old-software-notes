# CADja 1.2 demo (Atari ST): what has been explored

## For the writer
Source of facts: **tried** `[x]` (29 December 2026, mono ST, EmuTOS 1.4, Hatari), otherwise the manual on the disk
(`LESEMICH.TXT`, German, commands numbered 1-160 by menu position: the numbers below). Say which is which.

Pictures of what the drawing commands made:,,.

Tried (second pass: on `EDIT.ASC`, `tools/mkedit.py`; most entries give the exact click order in the checklist)
- ASCII import completely (`format.md`, `../testdata/`); drawing commands; delete all kinds but dimensions; copy, move,
  multiple copy, rotate, mirror, scale (through move region > NEIN > MASSTAB); trim, chamfer, fillet, rounded box;
  typed coordinates and snap keys; grid, end-point snap; layers; zoom window; dimensions and leader; text size and
  edit; one vertical hatching; symbols (placing a shipped one works); element, angle and sheet info.

General rules (tried)
- A command stays active: it asks for the next element until you right-click.
- **Number fields:** the cursor stands *before* the default, so typing 2 into `10` gives 210. Clear with the Delete
  key, then type, then Return. Escape is taken as a letter here (`nur Zahlen eingeben`).
- Boxes: Return presses the heavy-framed button.
- **Undo** key: brings back deleted elements one per press, last deleted first (4 presses after an area delete of 4).
  Pieces cut out with 68/69 do not come back. Press `Blatt neu` to see the true state.
- **Typed points** (at any point prompt): x, value, Return, y, value, Return = absolute point (150, 100); then
  l 50 Return, w 30 Return = next point polar (193.301, 125). Each letter opens its own field.
- **Snap keys**, pointer near the spot: e end point, m middle of line, k on contour, s intersection (prompt
  `Schnittpunkt mit ?  2. Element def`, then click the second element). D, P not tried.

Only from the manual / open (most useful first)
- Not tried: 71 delete dimension, 73-75 delete hatching, 47, 59, place numbered points (1, 35, key P).
- Geometry edit 35-39, change line 42/43, lines 3-5, 10-14, circle 20, arcs 25/26, join 29/30.
- Line style 129-134 and pens 135-139 from the menu; hatch angles 140, 141, 143, 144; flow direction 154; show end
  points 128; 0-point 44/45; contour snaps 117/118 and radius 120-122; layer delete/show 109, 111, 124, 126.
- Dimensions 82, 83, 85, 87, 89, 91-93, the options of 94; views 77, 78; distance value of 102; intersections 97-99.
- 106 delete and 107 rename symbol; items of the ACC PARAM menus; 147 reorganise; 157 was seen in the save test.

Traps
- The demo saves and exports nothing: 146, 152, 153, 155, quit-with-save all say `nicht in der Demoversion`.
- ASCII files need CR LF, or a text swallows the rest of the file. ASCII load adds to the drawing without asking.
- **Own symbols do not work** (command 105): calling one ends the program (`Fehler # -064`), `Sym Def` in a new library `Fehler # -037`. Defining in `DEMO.SYM` changes that file: keep a copy. Shipped symbols can be placed.
- Text and dimension figures too small for the screen are drawn as a bracket placeholder: zoom or make them bigger.
- The text editor square is 64, one right of where the manual's numbering puts it.
- Clicking again after `Elementeninfo` shows data only clears the data.
- Hatching takes three steps: DEF (46, frame the outline), AUSFÜH (48): spacing + Return, then frame.
- In an emulator, clicks sent too fast after the pointer moves are lost.

## Third pass (finish stage, 29 Dec; FIN.ASC imported or emptied sheet) - overrides "Only from the manual / open" above
- 82: dimension lines/arrows outside, figure inside at the click. 83: figure outside, on the side nearer the click (click at the middle of 100-160: right; left of middle: left; shots t_a). (LESEMICH lists 82/83 the other way round.) 85, 87, 89 work like 84/86/88.
- 91/92 are switches for 81-83 (menu square turns black): horizontal / vertical measure. 93: box `Bemaßung direkter Abstand oder Eingabe eines Winkels` `DIREKT`/`WINKEL`; WINKEL: field `Bemaßungswinkel =`, then back to menu; next 81 measured at 45 deg.
- 59: `Bemaßungstext def` click figure, click new place: moved. 71 `Bemaßung löschen- Bemaßungstext def`: click the figure: whole dimension gone (needed zoom 2; missed once at full view).
- 129-134: click highlights, new lines take it. 135-138 same. 139: `Stift-Nr (Max 12)=` 12 accepted (Elementeninfo Stift=12). 127 draws thick.
- 43 `Linien Art/Stift ändern (einzeln)- Element def`, header shows current style/pen; click: that element takes them. 42 `...(Gruppe)`: click one element: all of its style+pen get the current ones.
- 46 again: box `Bestehende Schraffurebene wird gelöscht` OK/ABBRUCH; earlier hatch lines stay. 141 = lines falling left to right, 143 horizontal, 144 `Schraffurwinkel =` 30 gave 30 deg. 73 deletes a whole hatching, 74 one hatch line. 75 `Schraffurstatus löschen- Schraffur def`: clicked once, effect NOT confirmed (Elementeninfo still said `Schraffur | Ebe.= 1 | Stift= 1`, not sure the click arrived).
- 128 `Eckpunkte zeigen- bis Zeichnung neu aufgebaut wird`: small squares on end points.
- 35 `Linie def`, `Anzahl (>=2)=`, `Punkt Nr. (>=1)=`: 4 gave 3 numbered points. 36 `Linie def`, `Endpunkt def`: end nearest the click moves along the line. 37 arc through the line's ends with apex at the 2nd click, line stays. 38 line: click middle -> two lines to the new point; click circle: `Radius ändern- Radius def`. 39 `Bogen zu Kreis`: arc becomes full circle.
- 44 `0-Setzen- Punkt def`: symbol drawn, readout relative. 45 restores.
- 3, 4: horizontal/vertical from start point. 5 rays. 10 Lot and 11 Parallele: line def, start, end (end taken only along the fixed direction). 12: click two circles. 13: circle, start, end. 14: circle, start, end: line from start towards centre. F key in 11 not tried.
- 20: click circle, then centre of new circle: touching circle. 25: chain of 3-point arcs (`Bögen über 3-Punkte`); right click at the last point gives `1. und 2. Punkt ist gleich`; then OK and SPACE. 26: box `absolute oder relative Koordinateneingabe` `absolut`/`relativ`(default), 3-point arc, then tangent arcs, G = straight piece (`Punkt def. (Taste -g-=Linientel)`).
- 30 `Parameter Bögen an Kreise tangierend- Radius (>0)= 10`; then 29: `Bogen an Kreis tangierend 1.- Kreis def`, `2.-`; `Radius ist zu klein` if it can't reach; all possible arcs shown, `gewünschten Bogen def`: click one.
- 158: GEM menu bar `CADja`(Info) `Speicher`(Frei, Datenspeicher) `Parameter`(Maßstab ändern, Din-A 0-5, Lage Blatt Quer/Hoch) `Maßeinheit`(mm cm dm m Zoll 1/10 Zoll) `Hauptmenü`.
- 97 `Schnittpunkt x 141.236 |y 141.236 |=F1`, mark F1 on the drawing (key F1 itself not tried). 101 header `Blatt Info`. 102 value written on the measuring line. 77 pans, 78 brings back the last zoom. 149 keeps the sheet size a loaded .ZEI brought (KUPPLUNG: A3). Title screen `LADEN` opens a .ZEI. Quit box `Beenden und speichern` `JA`(preset)/`NEIN`/`Abbruch`; NEIN returns to desktop.
- Machine note: fast clicks can land one or more icons off on a busy host; `SPEED=1 SETTLE=.5` in the environment of drive.py fixed it.

## Elementeninfo (exact layout)
| Element | Shows |
|---|---|
| Linie | `Ebe.=` `Stift=` `X1= Y1= X2= Y2=` `L=` `W=` |
| Kreis (also arcs) | `Ebe.=` `Stift=` `Xm= Ym=` `R=` `G=` `Aw= Ew=` `X1= Y1= X2= Y2=` |
| Punkt | `Ebe.=` `X= Y=` `Nr.=` |
| Text | `Ebe.=` `Stift=` `X1= Y1=` `Texthöhe =` `Textwinkel=` |
| Schraffur | `Ebe.=` `Stift=` |

## Checklist (number = icon on the menu screen, shots/menu.png)

### Points
- [ ] 1 **Punktdefinition** (define numbered point 1-2000): manual: absolute coordinates; recall with key P

### Lines
- [x] 2 **Linie** (line): mouse start and end; key x, value, Return, then y typed for the end point (relative to start). Prompts `Linie- Startpunkt def`, `Endpunkt def`; readout x,y,l,w relative to the start
- [x] 3 **X-Linie** (horizontal line) -> see "Third pass"
- [x] 4 **Y-Linie** (vertical line) -> see "Third pass"
- [x] 5 **Strahlen** (rays from one start point) -> see "Third pass"
- [x] 6 **Polylinie** (polyline): three clicks = two segments; right click ends and returns to menu
- [x] 7 **Box** (rectangle): two opposite corners
- [x] 8 **n-Eck** (regular polygon): after 9: centre, tip
- [x] 9 **PARAM n (8-1)** (number of corners): `Eckenzahl( >=3 & <=12)= 3`; typed 6 Return, goes on to n-Eck
- [x] 10 **Lot** (perpendicular) -> see "Third pass"
- [x] 11 **Parallele** (parallel line): manual: key F = fixed distance -> see "Third pass"
- [x] 12 **Gemeinsame Tangente** (tangent common to two circles) -> see "Third pass"
- [x] 13 **Tangente** (tangent) -> see "Third pass"
- [x] 14 **Zentrumlinie** (line towards a circle centre) -> see "Third pass"
- [x] 15 **Fasen**: chamfer; reached through 16: `Fasen  1. Linie def` with `Fasenbreite 1.= 10 | Fasenbreite 2.= 10`; click line 1, line 2: slant drawn, both lines shortened.
- [x] 16 **PARAM L1-L2 (15-1)**: `Parameter Fasen- Fasenbreite eingeben`: `Breite 1.-Linie (>0)= 10` Return, `Breite 2.-Linie (>0)= 10` Return, then command 15 starts by itself.

### Circles
- [x] 17 **Kreis** (circle: centre, radius)
- [x] 18 **Kreis über 3 Punkte** (circle through 3 points): `1. Punkt def`, `2.`, `3.`; marks left at the points until redraw
- [x] 19 **Konzentrische Kreise** (concentric circles): centre, then each radius
- [x] 20 **Kreis-Kreis tangieren** (circle touching a circle) -> see "Third pass"
- [x] 21 **Ellipse** (ellipse): `Mittelpunkt def`, `Radius X/Y def` (one point), `Winkel def`. Stored as many short circular arcs (info on it says `Kreis`, R=4.408)

### Arcs
- [x] 22 **Kreisbogen im Uhrzeigersinn** (arc clockwise): `Bogen (Uhrzeigersinn)-`: `Mittelpunkt def`, `Radius def`, `Startwinkel def`, `Endwinkel def`
- [x] 23 **Kreisbogen im Gegenuhrzeigersinn** (arc counter-clockwise): same clicks
- [x] 24 **Kreisbogen über 3 Punkte** (arc through 3 points)
- [x] 25 **Kreisbogen verkettet** (chained arcs) -> see "Third pass"
- [x] 26 **Kurve** (tangential arcs and straight pieces): manual: key G inserts a straight piece -> see "Third pass"
- [x] 27 **R-Box**: `R-Box- Startpunkt def` (`Radius =10`), `Endpunkt def` (read-out is relative to the start). Box 65 x 40 drawn with rounded corners; 40 x 20 at radius 10: `Box für Radius zu klein` `OK`.
- [ ] 28 **PARAM R (27-1)**: not tried (manual: asks radius, then starts 27).
- [x] 29 **Verbinden mit Bogen** (join circles/arcs with tangent arcs) -> see "Third pass"
- [x] 30 **PARAM R (29-1)** (its radius) -> see "Third pass"
- [x] 31 **Runden**: fillet; reached through 32.
- [x] 32 **PARAM R (31-1)**: `Parameter runden- Radius eingeben` `Radius (>0)= 10` Return, box `RUNDEN / Linie Linie oder / Linie Kreis` `LIN/LIN` (default) / `LIN/KR`, then `Runden  1. Linie def` (`R= 10`): click two lines: arc drawn, lines shortened. LIN/KR not tried.

### Text
- [x] 33 **Text** (place text): `Text- eingeben (max 72 Zeichen)`, Return, `positionieren`. Default size shows as a placeholder bracket at full view
- [x] 34 **PARAM TEXT (33-1)**: `Parameter Text- eingeben` `Texthöhe in mm (>=1.5)= 3.5`, then `Textwinkel = 0`.
- [x] 64 **Text editieren (TEXT EDIT)**: `Text editieren- Text def`, click text, box `Textparameter ändern oder Text editieren` `PARAM` / `EDIT` (default). EDIT: the old text in an input line. PARAM not tried. (Square 63, where the manual puts it, is empty.)

### Edit geometry
- [x] 35 **Linie aufteilen** (divide line into numbered points) -> see "Third pass"
- [x] 36 **Linienlänge ändern** (change line length) -> see "Third pass"
- [x] 37 **Linie biegen** (bend line into arc) -> see "Third pass"
- [x] 38 **Linie zerren / Radius ändern** (stretch line / change radius) -> see "Third pass"
- [x] 39 **Aus Bogen wird Kreis** (arc to circle) -> see "Third pass"
- [x] 40 **Trimmen zweier Linien**: `Linien trimmen (beide)` `1. Linie def`, `2. Linie def`: crossing lines are cut at the crossing; **the sides you clicked are kept**.
- [x] 41 **Trimmen der erstdefinierten Linie**: `Linien trimmen (erste)`: line 1, line 2; only line 1 changes (tried: line lengthened up to line 2, which stays).
- [x] 42 **ÄNDERE LINIE ALLE** (change all lines of one style/pen to current) -> see "Third pass"
- [x] 43 **ÄNDERE LINIE EINZELN** (change one element to current style/pen) -> see "Third pass"

### Origin
- [x] 44 **0-Punkt setzen** (set origin): effect of an origin seen through the ASC header, see format.md -> see "Third pass"
- [x] 45 **0-Punkt unten links** (origin back to lower left) -> see "Third pass"

### Hatch
- [x] 46 **Schraffurebene definieren (DEF)**: `Schraffurebene def - Startpunkt (Rahmen) def`: two corners; redraws
- [ ] 47 **Schraffur bearbeiten (BEARB)** (edit on hatch layer)
- [x] 48 **Schraffur ausführen (AUSFÜH)** (hatch): first `Abstand eingeben (in mm) Schraffurabstand (>=1)= 10` + Return, then `Schraffurbereich- Startpunkt (Rahmen) def` two corners. Got 45 degree lines 10 mm apart
- [ ] 140 **Schraffurwinkel 45 rechts** (hatch angle): default (highlighted)
- [x] 141 **Schraffurwinkel 45 links** (hatch angle) -> see "Third pass"
- [x] 142 **Schraffur senkrecht**: toggle on the menu; the next hatching had vertical lines, clipped to a circle.
- [x] 143 **Schraffur waagrecht** (horizontal) -> see "Third pass"
- [x] 144 **PARAM SCHRAFF WINKEL** (any angle) -> see "Third pass"

### Copy/move
- [x] 49 **Linie kopieren**: `Linie kopieren- Linie def`: click the line, `Endpunkt def`, click: **the point where you picked the line** lands there. Then asks `Linie def` again.
- [x] 50 **Kreis/Bogen kopieren**: `Kreis/Bogen kopieren- Kreis def`: click on the circle, `Kreis kopieren- Endpunkt def`, click: the picked rim point lands there.
- [x] 51 **Bereich kopieren**: `Startpunkt (Rahmen) def`, `Endpunkt (Rahmen) def` (dotted frame), `Festpunkt def` (reference point, marked x), `Festpunkt setzen` (new place), then box `Bereich kopieren / Größe und Winkel bleibt gleich` `JA` (default) / `NEIN`. JA: copy made. NEIN: see 57.
- [x] 52 **Text kopieren**: `Text kopieren- Text def`: click the text, `Text plazieren` (a box follows), click: the text is **centred** on that point.
- [x] 53 **Bereich mehrfach kopieren (X-COPY)**: frame, then three fields **in this order**: `Abstand (>0)= 10`, `Anzahl (>0)= 1`, `Winkel = 0`. 50 / 2 / 90: two copies, 50 and 100 mm above.
- [x] 55 **Linie bewegen**: as 49, the original goes. Picked point lands on the click.
- [x] 56 **Kreis, Bogen bewegen**: as 50, the original goes.
- [x] 57 **Bereich bewegen**: clicks as 51, box `Bereich bewegen ...`. `NEIN` opens `Maßstabseingabe oder einpassen` `MASSTAB` / `EINPASS`. MASSTAB: field `Maßstab =` (empty), 0.5 Return: region moved to the new place at half size, text too. EINPASS not tried (manual: 4 points give scale and direction).
- [x] 58 **Text bewegen**: as 52, the original goes.
- [x] 59 **Bemaßungstext bewegen** (move dimension text) -> see "Third pass"
- [x] 60 **Bereich rotieren**: frame, `Rotationsmittelpunkt def`, `Rotationswinkel = 180`, `Anzahl (>=0 )= 1`. Makes a turned **copy**; the original stays (tried 180 degrees).
- [x] 61 **Bereich rotieren ohne zu drehen**: frame, `Ursprung. def`, `Rotationsmittelp. def`, angle, count. 90 degrees: a copy at the turned position, not turned itself.
- [x] 62 **Bereich spiegeln (SPIEG.)**: frame, then `Bereich spiegeln (Spiegelachse)- Linie def`: click an existing line as axis. Mirrored copy, original stays. The text in the region did **not** appear in the copy.

### Delete
- [x] 65 **Punkt löschen (DEL)**: `Punkt löschen- Punkt def`; click the point. Command stays active.
- [x] 66 **Linie löschen**: `Linie löschen- Linie def`; click the line. Stays active. Undo: see "Undo" above.
- [x] 67 **Kreis/Bogen löschen**: `Kreis löschen- Kreis def`; click on the circle line. Stays active.
- [x] 68 **Linienteil löschen**: `Linienteil löschen- 1. Punkt def`, then 2nd point, both on the line; the piece between goes (line x 20-100, clicks at 40 and 70). Undo did not bring it back.
- [x] 69 **Bogenteil löschen**: `Kreisteil löschen- 1. Punkt def`, `2. Punkt def`, both on the circle; circle r 20, clicks at 0 and 90 degrees: that quarter went (manual: always the part under 180 degrees). Undo did not bring it back.
- [x] 70 **Text löschen**: `Text löschen- Text def`; the cursor is a larger square; click at half the text height, inside the text.
- [x] 71 **Bemaßung löschen**: not tried; manual: as text delete, frame at half height of the figure. -> see "Third pass"
- [x] 72 **Bereich löschen**: `Bereich löschen- Startpunkt (Rahmen) def`, then the second corner; everything inside goes (3 lines and a text).
- [x] 73 **Schraffur löschen** (delete one hatching) -> see "Third pass"
- [x] 74 **Schraffurlinie löschen** (delete one hatch line) -> see "Third pass"
- [x] 75 **Schraffurstatus löschen** (hatch lines become plain lines) -> see "Third pass"

### View
- [x] 76 **ZOOM**: `Zoom- Ausschnitt def`: first click = new screen centre, then move to size the frame and click: `Zeichnung- Neuaufbau / Zoomfaktor 1.47`.
- [x] 77 **Zoomfenster verschieben (V)** (pan) -> see "Third pass"
- [x] 78 **Vorheriges Zoomfenster (A)** (previous zoom) -> see "Third pass"
- [x] 79 **BLATT GANZ**: back to the whole sheet (`Zoomfaktor 1.00`).
- [x] 80 **BLATT NEU** (redraw): `Zeichnung- Neuaufbau / Zoomfaktor 1.00`
- [x] 127 **ZEIGE STIFTE** (show pen widths): redraws with thick lines; testdata/STIFTE-zeige-stifte.png
- [x] 128 **ZEIGE ECKPUNKTE** (mark end points) -> see "Third pass"
- [ ] 154 **FLUSSRICHTUNG** (show/change flow direction): program string ` Flußrichtung zeigen/ändern-` / ` Element def `

### Dimension
- [x] 81 **Bemaßung, Text innerhalb**: `Punktbemaßung- Startpunkt def`, second point, `Maß plazieren` (click where the dimension line goes). Figure `80`, 0 degrees, arrows, extension lines; unreadable bracket until zoomed.
- [x] 82 **Bemaßung, Text außerhalb** (text outside) -> see "Third pass"
- [x] 83 **Bemaßung, Maßlinien außerhalb** (arrows outside) -> see "Third pass"
- [x] 84 **Durchmesser, Text innen**: `Durchmesserbemaßung- Kreis def`: click circle, click to place the figure.
- [x] 85 **Durchmesser, Text außen** (diameter outside) -> see "Third pass"
- [x] 86 **Kreisbogen, Text innen**: radius: click circle (arc), click to place. Figure `R16`.
- [x] 87 **Kreisbogen, Text außen** (radius outside) -> see "Third pass"
- [x] 88 **Winkel, Text innen**: `Winkelbemaßung 1.- Linie def`: line 1, line 2, place.
- [x] 89 **Winkel, Text außen** (angle outside) -> see "Third pass"
- [x] 90 **Hinweispfeil (ABC)**: `Hinweispfeil- Startpunkt def` (arrow tip), `Endpunkt def`, then `Bemaßungstext editieren- max 45 Zeichen`, Return. The text lies along the leader line.
- [x] 91 **Bemaßungswinkel 0 Grad** (measure at 0 degrees) -> see "Third pass"
- [x] 92 **Bemaßungswinkel 90 Grad** (measure at 90 degrees) -> see "Third pass"
- [x] 93 **Bemaßungswinkel Eingabe** (DIREKT / WINKEL) -> see "Third pass"
- [x] 94 **PARAM BEMASSEN**: box `Parameter Bemaßung` (shots/dim-params.png): end symbols `P.1` / `P.2`; `Kommastellen` 0-4 (0 set); `Maßhilfslinien` `JA`/`NEIN`, `Abstand` 0; `Toleranzangabe` `JA`/`NEIN` (NEIN set); `vorg. Zeichen` diameter, square, `R`, `M`, `=`, `~`; `Automatisch`/`Manuell`; `O K`. Options not tried.

### Info
- [x] 96 **Elementeninfo**: `Zeichnungselement def`; click element, data in the two top lines; the next click only clears them. See table below
- [x] 97 **Schnittpunkt Linie/Linie** (intersection to F1) -> see "Third pass"
- [ ] 98 **Schnittpunkt Linie/Kreis** (to F1, F2)
- [ ] 99 **Schnittpunkt Kreis/Kreis** (to F1, F2)
- [x] 100 **Winkelinfo**: click two lines: `Innenwinkel =   43.891 Grad`.
- [x] 101 **Blattinfo (BLATT)** (sheet info): `Din A 4 | x 297mm y 210mm | Maßstab 1.0 / 1.0 | Elemente 47`
- [x] 102 **STRECKE MESSEN**: `Strecke messen- Startpunkt def`, two points: a heavy measuring line with circle marks is drawn (gone after redraw). The value was not caught in a picture. -> see "Third pass"

### Symbols
- [x] 103 **SYM DATEI**: `Symbolbibliothek aktivieren-`: file selector for `.SYM` (the shipped one is `SYM\DEMO.SYM`). A new name makes an empty library (save test).
- [x] 104 **SYM AUFRUF**: `Symbol aufrufen- Symbol def`: list box (shipped: `CADja`, `GF-200`, `Kurve`, `Mutter`); click a name, `Symbol plazieren- Festpunkt def`, click, box `Symbol plazieren / Größe und Winkel bleibt gleich` `JA` / `NEIN`; JA places it (tried `Mutter`, shots/symbol-placed.png), then asks `Festpunkt def` again. NEIN: manual: `EINPASSEN` or `MASSTAB`.
- [x] 105 **SYM DEF**: `Symbol definieren- Startpunkt (Rahmen) def`, `Endpunkt`, `Festpunkt def`, box `Einfügepunkt setzen oder Länge 1/Winkel 0 (mm)` `SETZEN` (default) / `L1/W0`, click the second point, `Name eingeben ( Max 20 Zeichen)`, Return. **Broken in the demo:** the name goes into the `.SYM` index, but the program writes nothing to `.DAT` (it only opens it read-only, seen in a GEMDOS trace), so calling the new symbol gives `Fehler # -064  PC>$000000` `Abbruch` and the program quits to the desktop. In a new, empty library `Sym Def` ends with `Fehler # -037`. These are not the demo's usual refusal message, but shipped symbols work, so read it as the demo not storing symbols (inference).
- [ ] 106 **SYM LÖSCH** (delete symbol)
- [ ] 107 **SYM UMBEN.** (rename symbol)

### Layers
- [x] 108 **EBENE AKTIV**: box `Ebene aktivieren` (table 1-40 + `Schraffurebene`): **click** the layer in the table (typing a number did nothing).
- [ ] 109 **EBENE EINBL**: not tried (same table, manual).
- [x] 110 **EBENE AUSBL**: box `Ebene ausblenden`: click a layer: it reads `-AUS-geschaltet` and its elements vanish; the box stays open until a click elsewhere / right click.
- [ ] 111 **EBENE LÖSCH** (delete layer)
- [x] 112 **Ebeneninfo (?)** (layer status): table 1-40 `-EIN-geschaltet`, `nicht benutzt`, `- A K T I V -`, `Schraffurebene`. shots/ebenen-info.png
- [ ] 124 **EBENE SYMBOLISCH** (show layers symbolically)
- [x] 125 **Alle Ebenen einblenden (ALLE)**: shows all layers again (used).
- [ ] 126 **Alle Ebenen ausblenden (ALLE)** (hide all but active)

### Grid/snap
- [x] 113 **Raster**: toggles the grid; a click leaves you on the menu.
- [x] 114 **PARAM RASTER (113-1)**: `Parameter Raster- Abstand eingeben` `Raster x= 10` Return, `Raster y= 10` Return, `Raster sichtbar` JA/NEIN, `Raster snap` JA/NEIN. Grid shows as dots, cursor jumps to them.
- [x] 116 **FANGEN ECK**: toggle on the menu (square turns black). A click near a line end then takes the end exactly (click 81,181 gave X1=80.000 Y1=180.000).
- [ ] 117 **FANGEN KONT** (snap to contour)
- [ ] 118 **FANGEN ECK+KONT** (both)
- [x] 119 **PARAM FANGEN (118-1)**: box `Vorrangig fangen bei Eck+Kontur` `ECK-P` / `KONTUR`, then box `Fangradius wirkt auf alle eingeschaltenen oder nur auf aktive Ebene` `ALLE` / `AKTIVE`.
- [ ] 120 **FANGGR. 3 RADIUS** (snap radius 3 px): highlighted = default
- [ ] 121 **FANGGR. 5 RADIUS** (5 px)
- [ ] 122 **FANGGR. 9 RADIUS** (9 px)

### Line style
- [x] 129 **Vollinie** (solid): the six styles seen by ASC import only; default is solid -> see "Third pass"
- [x] 130 **Strichlinie kurz** (short dash) -> see "Third pass"
- [x] 131 **Strichlinie lang** (long dash) -> see "Third pass"
- [x] 132 **Strich-zwei-Punktlinie** (dash dot dot) -> see "Third pass"
- [x] 133 **Strich-Punktlinie** (dash dot) -> see "Third pass"
- [x] 134 **Punkt-Punktlinie** (dotted) -> see "Third pass"

### Pens
- [x] 135 **STIFT 1** (0.25 mm) -> see "Third pass"
- [x] 136 **STIFT 2** (0.35 mm) -> see "Third pass"
- [x] 137 **STIFT 3** (0.5 mm, default) -> see "Third pass"
- [x] 138 **STIFT 4** (0.7 mm) -> see "Third pass"
- [x] 139 **PARAM STIFT 5-6...** (pens 5-12) -> see "Third pass"

### Files
- [x] 145 **ZEICHN. LADEN** (load .ZEI): save test: ZEI/KUPPLUNG.ZEI opened
- [x] 146 **ZEICHN. SICHERN** (save .ZEI): `nicht in der Demoversion` (new/try/save-refused.png)
- [ ] 147 **DATEI REORGANISATION** (purge deleted elements (no Undo afterwards))
- [x] 149 **ZEICHN. LÖSCHEN** (delete drawing): `Zeichnung löschen` JA / NEIN (NEIN is the default). shots/zeichnung-loeschen.png
- [x] 151 **ASCII LADEN** (import .ASC): fully, see format.md. `Datei existiert nicht`, `falsches Format`. shots/item-selector.png
- [x] 152 **ASCII SICHERN** (export .ASC): `nicht in der Demoversion`
- [x] 153 **ASCII ELEMENTENLISTE** (export chosen elements): `nicht in der Demoversion`; manual: key A/R enters a comment
- [x] 155 **PLOT DATEI** (plot file .PLO): `nicht in der Demoversion`
- [x] 157 **PARAM SICHERN** (save settings): save test: writes cad_1.par (13 bytes)
- [x] 158 **ACC PARAM**: opens a second screen with a GEM menu bar `CADja  Speicher  Parameter  Maßeinheit  Hauptmenü` (manual/strings: memory, scale, sheet size, portrait/landscape, unit mm cm dm m 1/10-Zoll Zoll; about box `CADja V 1.2|Computer Technik Kieckbusch|Tel 02626/78336|(c)1989 Michael Rauch`).
- [x] 160 **PRG END** (quit): `Beenden und speichern` JA / NEIN / ABBRUCH; JA gives `nicht in der Demoversion`

Empty squares: 54, 63, 95, 115, 123, 148, 150, 156, 159.

### Keys (from the manual; e, m, k, s, x, y, l, w, Undo tried)
Esc = left button / stop redraw; X, Y, L, W = type a coordinate, length, angle; E end point, K contour, M middle,
S intersection, D definition point snap; P recall point; Undo restore deleted; A layer; G line within Kurve;
F fixed distance in Parallele; N redraw; R grid; SPACE back to menu; Alt+Help screen dump.
