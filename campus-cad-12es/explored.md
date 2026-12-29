# Campus CAD 1.2a: exploration checklist

Screenshots in `screens/`. Pictures of the reopened drawings are in `../testdata/`. `[x]` tried to the stated result, `[ ]` open. Names are exactly as on screen; meaning in brackets. "Resource"/"program text" = read from the program's RSC/PRG, not tried.

## For the writer (most useful first)

**Tried:** new drawing (A5 HORZ 1:1 only), save as, load after restart, plot file, HPGL to file; line styles and pens; all draw tools; typed coordinates; three dimension tools and editing a dimension; text and editing a text; hatching with the preset pattern; layer activate and hide; mirror, rotate, box copy/move, line and circle copy/move; Modi line, line group, dimension, TEXT; erase line, box, circle, text, dimension, between two points; info tools; zoom, move window, full sheet, grid; symbol library create and activate, Fixiert Def., **placing a fixed symbol**; **Genera: beide/erste/keine, Abrundungsradius, Fasenbreite, Fasenwinkel, Raster Activo/Inactivo, Fangradius 3 and 6, con Escalas; coordinates Polar, sin, Expon., keine, Centimetro, Zoll; UNDO after an erase; both origin icons**; printer program DRUCK_9 up to "START".

**Only from the program's own texts (resource, INFO_ACC.DOC):** Desk menu items, Graphtec spooler, Complem, Grabar, layer Enfocarlos/Borrar, Normal Def./Umbenennen/Borrar, other hatch patterns, Distanc, bearbeiten, dimension menu choices, keyboard command words and macros.

**Open:** what the Filter sin/con lines change (Texto sin: box erase still erased texts, box copy still copied them; the other three not tried); Modi SYM and Modi hatching (clicks during other prompts, no result); erase symbol and hatching; text and symbol copy/move; typed polar values (`w=30,l=40` drew nothing, one try); Fliessk. back after Expon. (click did not take); a finished printout (12 bytes reached the printer 25 s after START, not waited for).

**Files:** `../testdata/README.md`; format in `format.md`, reader `tools/read_cad.py`.

**New results of the finish pass (29 Dec)**
- TOLB, ERA0, ERA1 each loaded twice in a fresh program without trouble: files fine; the earlier fall to the desktop was the script (click on `Fin`). It happened once more in this pass, same cause.
- `Trimmen` `keine`: both lines stay full, the arc is added. `erste`: only the line clicked first is shortened. `Abrundungsradius` 10.0 preset, `Fasenwinkel` 45.0 preset. Fasenbreite 20 + Fasenwinkel 30: 20 along the first line, 30 degrees to it (GENERA.CAD).
- `Raster` `Activo`: clicked points go to the grid point below-left (21.5,103 -> 20,100; 58,97 -> 50,90); `Inactivo`: exact click (SNAPC.CAD). Grid tool: prompt `Raster>1.65 mm:`.
- `Fangradius`: erase click 5 mm from a line did nothing at 3.0 mm, erased it at 6.0 mm.
- `con Escalas`: box copy asks `Vergrösserung:` after the four points; 2 doubled the texts and their spacing.
- Readout: Polar shows `w:` angle `l:` length; `sin` hides it; Expon. `x:1.0E02`; Centimetro `10.0` for 100 mm; Zoll `4.0` for 101.6 mm. With Centimetro, typed `x=2,y=3` `x=4,y=0` drew from 20,30 mm, 40 mm long.
- UNDO (view palette): after an erase, clicking the icon brought the erased line back at once; prompt `Volver a Llamarlo:`.
- Origin icon (41,151): `Ursprung setzen (r)`, click a point, the readout there is 0.0/0.0. Icon (16,151) stays highlighted and catches: a line begun 1.4 mm from a line end appeared to start on that end (seen on screen only, not saved).
- Symbol placing: `Aufruf`, click the name, `1.Punkt angeben (a)`, `2.Punkt angeben (a)` (a typed second point acted as relative to the first): position and turn come from the two points. The file holds a record type 20 (sub 2, 38 bytes, name ELE) followed by the symbol's lines (SYMB3.CAD). Right click did not leave the tool; picking a draw tool did.
- The symbol folder preset `A:\CAMPUS\CAMPUS\SYM\` is in CAMPUS.SET (in our work copy changed to C:).
- A click on the sheet with no tool active opens `Befehlseingabe:`; while it is up, menus ignore clicks; picking a tool clears it.
- The first menu click straight after loading is sometimes ignored; while a tool or prompt is active it always is.
- Printing: `CAMPUS\DRUCKER\DRUCK_9.PRG` (also DRUCK_24.PRG): `Datei` > Treiber `Definieren` (SETUP\FX1000A3.SET, also NEC_P7A2/3/4, ND10_A3, ...), Plotdatei `Definieren` (looks in CAMPUS\DRUCKER), `Ende`; `Schalter`: Ausgabekanal `Datei`/`Drucker`, Strichstärke `ein`/`aus`, Plotliste `benutzen`/`nicht benutzen`; `Ausgabe` > `START`. Box shows `Anzahl der Elemente`, `Salir con <CONTROL C>`.

**Traps**
- Right-click to leave a tool before using a menu; otherwise the menu opens and the click is ignored. After the box tools the first menu click can still be ignored: try again.
- A numeric or text prompt blocks until Return (`In Arbeit ....` shows in the menu bar) and takes whatever is typed next. Escape clears the field.
- **After `Ficha > New` lines are stored with pen 1 although the `Linea` menu still ticks `Lapiz 3`**, and default text is 2.5 mm; after a fresh start they are pen 3 and 2.0 mm. Pick the pen again after `New`. (Seen in five drawings.)
- `New` also puts the three palette slots back to view / draw / erase+Modi.
- `Modi` line-group changes every element with the same pen and line style as the one clicked.
- The program adds no `.CAD` to a name typed in the file selector.
- `Ficha > New` asks `Möchten Sie die Zeichnung s i c h e r n ?` even straight after saving: `Salir` = cancel, `S I` = save, `N O` = discard.
- A full circle asks `Radius:` once; every further click is another circle of that radius.
- The selection box must hold something, else `Die Auswahlbox ist ohne Inhalt!` (program text).
- The symbol folder points at `A:\CAMPUS\CAMPUS\SYM\*.SYM` (kept in `CAMPUS\CAMPUS.SET`): on a hard disk the selector first says `This application cannot find the folder or file you just tried to access.`
- In the start box `ABRIR UN PLANO` the button `Fin` sits left of `Nuevo` and `Cargar`: a mistimed click in a script ends the program (seen as the GEM desktop). Wait a few seconds after `start.sh` before `home` (likely cause, not proven).
- Small text is unreadable at full-sheet view (looks like a bow tie).
- Menus and prompts mix Spanish and German.

## Group 1: start, files, sheets
- [x] Splash (`Anwender:`), then `ABRIR UN PLANO : Desea Comenzar o Cargar un Plano/Dibujo.` `Fin` (end) / `Nuevo` (new) / `Cargar` (load). Before a drawing only the `Datei` menu (`Nuevo`, `Cargar`, `Fin`); other use gives `Bitte erst eine Zeichnung laden oder neu erstellen !` screens/boot.png
- [x] `Realizar un Dibujo Nuevo:` (make a new drawing): `Nombre del Dibujo` 8 letters `.CAD`, `Pfadname`, `Dimensiones DIN` A5 A4 A3 A2 A1 A0 (A3 preset), `Escala __1 / __1`, `VERTICAL`/`HORZ`, `Salir`, `O K`. Only A5 HORZ 1:1 tried. screens/new-dialog.png
- [x] `Ficha` (file): `New`, `Carga` (load), `Grabar como` (save as, existing name asks `Eine Datei mit gleichem Namen existiert bereits. Überschreiben?` Nein/Ja), `Plotdatei` (writes .PLT; typed `HATCH.PLT` in the selector). Heading `Dibujar`. screens/menu-ficha.png
- [ ] `Ficha`: `Complem` (merge), `Grabar` (save), `Fin` (tried in the save test: asks the save question, returns to the desktop).
- [ ] Desk menu: `C A M P U S Info` (resource: `CAMPUS CAD Version 1.2a (D)`, `Traducido por : digital workshop, D-4630 Bochum 1, Kornharpenerstr.122a, Domingo Querol`, `<C> digital workshop`), `HPGL Spooler`, `Graphtec Spooler`. screens/menu-desk.png
- [x] `HPGL Spooler`: `HPGL Plottervoreinstellung:` `Einen Stift gebrauchen` (one pen) / `Alle Stifte gebrauchen` (all, preset); `Ausgabe -> Printer Schnittst.` (preset) / `Modem Schnittst.` / `Datei`; `Stiftgeschw. in mm/sek.: 200`; `Offset x-Achse in mm : 0`, `y`; `Abbruch`, `O K`; `<C> digital workshop 87`. `Datei` + `O K` + pick the .PLT wrote HATCH.PLO (381 bytes), then a notice closed with Return. `INFO_ACC.DOC` on the disk documents it (German): one pen / up to 5 pens by line width; CONTROL C aborts.
- [ ] `Graphtec Spooler`.

## Group 2: layers (`Planos`), symbols (`Simb.Bibl.`)
- [x] `Activarlos`: prompt `Ebene aktivieren :`, typed 2: status line `Aktiv:2`. New lines go to layer 2.
- [x] `Desenfocar` (hide): prompt `Ebene ausblenden:`, typed 1: status `Aus:1`, its lines vanish. LAYERS.CAD keeps both.
- [ ] `Enfocarlos` (show, `Ebene einblenden:`), `Borrar` (delete layer, `Ebene löschen:`, asks `Soll diese Ebene wirklich gelöscht werden!`). Program text: the active layer cannot be hidden, deleted or activated again.
- [x] `Crearlos` (create library): selector headed `Symbolbibliothek erstellen`, at first on A:\ (see traps). Clicked to `C:\CAMPUS\CAMPUS\SYM\`, typed `OURS.SYM`: an empty (0 byte) library, in use at once.
- [ ] `Activarlos` (open a library), `Optimizar`.
- [x] Symbol palette `Symboltechnik` (icon at 16,66; asks `Arriba`/`Centro`/`Abajo`): `Fixiert Def.`, `Normal Def.`, `Umbenennen` (rename), `Borrar`, `Aufruf` (place). screens/palette-symbol.png
- [x] `Fixiert Def.`: `Fix. Symbol einrahmen (a)`, two corners; `1.Fixpunkt angeben (a)`, `2.Fixpunkt angeben (r)` (crosses), `Symbolname:` ELE. The library grew to 84 bytes and the boxed line became a symbol in the drawing too (SYMB.CAD). (The symbol holds one vertical line.)
- [x] `Aufruf`: window `Symbolbibliotek:` with the library path and the names; click `ELE`, then `Fix. Symbol 'ELE' platzieren: 1.Punkt angeben (a)`, `2.Punkt angeben (a)`. Return on the list only closes it. A fixed symbol asked no `Vergrösserung:`. **The placing is not confirmed**: after a click for the 2nd point the saved drawing held no new symbol. **Finish pass: placing confirmed (SYMB3.CAD).**
- [ ] `Normal Def.` (program text: placing asks `Vergrösserung:`), `Umbenennen`, `Borrar`. Sample libraries in `CAMPUS\SYM`: ARCHITEK, BEISPIEL, DEMO, ELEKTRO, LAYOUT, SCHRIFTF, one more with an umlaut name.

## Group 3: draw palette (screens/editor.png)
Prompts show under the menu bar; (a) = absolute point, (r) = relative to the point before. Typing opens `Kommando:`; `x=20,y=30` Return gives a point. The readout `x: y:` shows relative values after the first point. Right click ends.
Row 1:
- [x] Line: `Tramo: Punto Inicio (a)`, `Punto Final(r)`. (ONE)
- [x] Polygon: `Poligono D: P. Inicio (a)`, `P. Final (r)` repeated, each point relative to the last; right click ends. (SHAPES)
- [x] Rectangle: `Rectangl: 1.P Angulo (a)`, `2.P Angulo (r)`. 40x30 typed gave 40x30. (SHAPES)
- [x] Triangle: `Triángl: 1.P Angulo (a)`, `2.P Angulo (r)`: the two points are one side of an equilateral triangle; from (80,20) with +30,+40 the third corner is (60.359,65.981), left of the direction 1→2. (SHAPES)
- [x] `TEXT`: see group 5.
Row 2:
- [x] Perpendicular (icon with angle): `Une: Definir los Tramos (a)` click ONE line, `Une: Punto Inic.(a)`, `Une: P. Final (r)`: draws a line at right angles to the picked one, from the start to the level of the end point. Seen on screen (BISECT attempt, not kept).
- [x] Parallel: `Paralelas : Definir los Tramos (a)` click a line, `Abstand:` 10.0 preset, `Paralelas: Punto Inicio(r)`, `Punto Fin.(r)`: a line at that distance on the start point's side, as long as the two points span. Seen on screen (not in a kept file).
- [x] Fillet: `Redondea: 1.` / `2.Definir los Tramos (a)`, click two lines; radius 10 preset. (CONSTR)
- [x] Trim: `Cortar: 1.` / `2.Definir los Tramos (a)`: crossing lines, the clicked sides stay (mode `beide`). (CONSTR)
- [x] Chamfer: `Fasen: 1.` / `2.Definir la Línea (a)`: 10 x 10 preset. (CONSTR)
Row 3:
- [x] Circle: `Circunf.: Punto Medio (a)`, then `Radius:` 10.0 preset (asked at the first centre only), further clicks repeat it. (TANG, radius 20)
- [x] `Circulo a la Izda` (arc counterclockwise): `Punto Medio (a)`, `Kreisanfang (r)` (start, relative to centre), `Kreisende (r)` (only its direction counts). (CIRCLES: start +20,0, end -20,+20 → +135°)
- [x] `Circulo a Dcha` (clockwise): same points → -225°. (CIRCLES)
- [x] `Circulo 3 Puntos`: `Punto Inicio(a)`, `2.Punto (r)`, `3.Punto (r)`. Small crosses mark the points (screen only). (CIRCLES)
- [x] Arc chain: `Encadenamiento Arcos: Punto Inicio(a)` (resource), then 3-point prompts; each further pair of points continues from the last end. (CIRCLES)
Row 4:
- [x] Radial line: `Normal: Definir el Rádio (a)` click a circle, `Punto Inicio(a)`, `Punto Fin (r)`: a line along the radius direction through the picked point. (TANG: vertical line under a circle)
- [x] Tangent: `Tangente: Definir el Radio (a)` click circle, `Winkel:` 45.0 preset (typed 0 = horizontal), `PUnto Inic (a)`, `Puno Fin (r)` (sic). (TANG)
- [x] Tangent joining two circles: `Uniones de Tangente: 1.Definir el Rádio (a)`, `2.…`: click both circles near the side wanted. (TANG, both tops)
- [x] Concentric: `Concentricas: Definir Tramos (a)` click circle, `Kreisabstand:` 10.0 preset (typed 5), click outside. (TANG)

## Group 4: transform palette (icon at 66,41; put in the bottom slot: rows y 311/336/361)
Box tools: two corners (`Rahmen absetzen` = set down the frame), then the points. Originals stay except for move. Changed records go to the end of the file.
- [x] Mirror (row 1 left): `Reflejo: Enmarcar la Zona`, `Spiegelachse definieren (a)`: **click an existing line**, which is the axis; a mirrored copy is added. A click on empty sheet did nothing. (MIRROR: about the line x=90, (20,30)-(60,30) gave (160,30)-(120,30))
- [x] Rotate (row 1 second): `Girarlo: Enmarcar la Zona`, `Rotationsmittelpunkt definieren (a)` (centre), `Anzahl Rotation:` (number) 2, `Rotationswinkel:` 30: copies at +30° and +60°, counterclockwise. (ROT2)
- [x] Copy box (row 2 left): `Copiarlo: Enmarcar la Zona`, `1.Definir Punto (a)` (reference point), `1.Punkt platzieren (a)` (where it goes), `2.Punkt definieren (r)`, `2.Punkt platzieren (r)`: the copy is turned so that the first direction matches the second (defined along 0°, placed along 45°: copy turned 45°). Seen on screen.
- [x] Move box (row 3 left): `Moverla: Enmarcar la Zona`, same four points; `x=20,y=0` typed for both second points moved without turning. Only what lay inside the box moved. A right click instead of the 2nd point moved nothing. (MOVES)
- [x] Copy line (row 2, `|→|`): `Copiar Línea: Definir la Línea (a)`, `Linie kopieren: Linie platzieren (r)`: typed x=40,y=100 is the offset. (COPY, after the originals' vertical was erased)
- [x] Move line (row 3): `Mover Línea: Definir la Línea (a)`, `Linie bewegen: Linie platzieren (r)`, x=0,y=40. (MOVES)
- [x] Copy circle (row 2 middle): `Copiar Círculo: Definir Círculo (a)` click the circumference, `Kreis kopieren: Kreis platzieren (r)`: the offset is counted from the clicked point; a mouse click works. (CCOPY)
- [x] Move circle (row 3 middle): picked, x=60,y=-40: centre (40.1,100) → (100.1,60). (MOVES)
- [ ] Copy/move text (`Copiar Textos: Definir Textos (a)`) and symbol (`Copiar Simbolos: Definir Simbolo (a)`): program text. `Linie dehnen` (stretch line) is in the program text; no icon found for it.

## Group 5: text (`Texto` menu, screens/menu-texto.png)
- [x] `TEXT` tool: `Posicionar una línea de Texto`, click, then `Text:`, type, Return. Stays on for the next one.
- [x] `Alto Texto` 1.8, 2.5, 3.5, 5.0, 7.0, `X mm` (only 7.0 chosen); `Angulo Tex` (`Textwinkel:` typed 30); `Texto Subrayado` `aus`/`ein` (underline); `Tipo Texto` `Normal`/`Cursiva` (italic); `Ajustarlas` `Izqda`/`Centro`/`Dcha`. (TEXT, TEXTUL)
- [ ] `Textsatz`: `una linea`, `varias lineas`, `Text abajo` (program text: `Mehrzeiligen Text positionieren`, `Text unter Text`); `X mm` (`Texthöhe in mm:`).
- [x] `Modi TEXT`: see group 9.

## Group 6: hatching (`Rayado`, screens/menu-rayado.png)
- [x] `Copiarlo` (copy contour): `Schraffurkontur kopieren:`, click two corners of a box round the lines. Then right click.
- [x] `ausführen`: hatched at once with `45Grad Izqda`, after Return; strokes 10 mm apart along the sheet edges (14.14 mm in x), inside a 60 x 50 rectangle. (HATCH)
- [ ] Other patterns `45Grad Cruz`, `45Grad Dcha`, `Vertical`, `Modo Cruz`, `Horizontal`, `Variable` (`Schraffurwinkel:`), `Distanc` (`Schraffurabstand:`), `bearbeiten`, `löschen`, `abbrechen`.

## Group 7: dimensions (`Medidas`, screens/menu-medidas.png; dimension palette)
Menu (not changed): `Punktbemaß.` / `Streckenbem.` (checked), `Automatico` (checked) / `Manual`, `Toleranzangabe`, arrows `↑ Maßl.` `↓ Maßl.`, signs ⌀ □ ± ~ `Grad`, `1.Punto` / `2.Punto`: `Maßpfeil` (checked) `Maßpunkt` `Maßstrich` `LEER ohne Alles`.
- [x] Linear, row 1 left: `Medida del Tramo: Definir la Línea (r)`, `Maß platzieren (r)`: 60.0 written. (DIMS)
- [x] Angle, row 3 left: `Medición (Angulo Inter): 1.Definir la Línea (a)`, 2nd, place: 90.0. (DIMS)
- [x] Inside radius, row 4 fourth: `Medida Radio Interno: Definir Medida Radio (a)`: R15.0. (DIMS)
- [ ] Row 1 others (three chain icons, arrow), row 2 (three two-point ones), row 3 second, row 4: inner circle, outer circle, `Medida de Diámetro` (selected, nothing drawn on one try), radius outside.
- [x] `Modi` dimension: see group 9.

## Group 8: erase palette (bottom slot at start; rows y 311, 336)
- [x] Line: `Borra un Tramo`, click the line.
- [x] Box (row 1 left): `Borrar Zonas: 1.Punto de Caja`, `2.Punto de Caja`: two lines wholly inside went. (ERA1)
- [x] Circle (row 1 second): `Borra Círculo`. Text (row 1 fifth): `Borra Textos`. Dimension (row 1 fourth): `Borra Mediciones`. Each: click the object. (ERA0 before, ERA1 after)
- [x] Line between two points (row 2 third): `Borrar los Tramos entre dos Puntos: 1.Punto (a)`, `2.Punto (a)`: clicked where two verticals cross a line; the piece between went, two lines remain. (ERA1)
- [x] Circle between two points (row 2 fourth): `Borrar el Círculo entre dos Puntos: ...`: clicked top, then right: the quarter between (clockwise from the first) went, a 270° arc remains. Reverse order not tried. (ERA1)
- [ ] Symbol (row 2 left, `Borra Simbolos`), hatching (row 2 second, `Borrar el Rayado`): prompts seen only.
- [x] Undo (view palette, `UNDO`): prompt `Volver a Llamarlo:` (call back again). Tried after a save, with a click on the sheet: nothing came back. **Finish pass: works after an erase.**

## Group 9: Modi (bottom slot, rows y 361, 386)
- [x] Line type/pen (row 3 left): alert `AVISO : Para poder Cambia la Línea se utilizaran los mismos Parámetros!` (to change the line the same parameters are used) `O K`, then `Linientyp und Linienart ändern (a)`: the clicked line takes the current `Forma` and `Lapiz` (M_P + Lapiz 6 → style 4, pen 6). (MODIL)
- [x] Line group (row 3 second; program text `Ändern von Liniengruppen (a)`): same alert; clicking one line changed **all elements of that pen and style** (a line, a circle and a text, pen 1 solid → Lapiz 3 Ocup); pen 6 lines and the pen 2 dimension untouched. (MODIG)
- [x] Dimension (row 3 third): `Maßzahl ändern: Maßzahl definieren (a)` click the number; `Neues Maß:` (old value preset) 100; `Neue Toleranz:` +1 (upper); `Neue Toleranz:` -2 (lower). Drawn tiny beside the number. (TOLA before, TOLB after)
- [x] TEXT (row 3 fourth): `Text editieren: Text definieren`, click; `modifiziere Text` with the old text; Escape, `Dos`, Return. (Seen in a file not kept.)
- [ ] SYM (row 3 fifth), hatching (row 4 left).

## Group 10: view palette, info palette, Genera, Linea, coordinates
View palette (top slot; y 101, 126, 151):
- [x] Zoom window (16,101): `Fenster setzen`, two corners. (41,101) previous view. (90,101) full sheet.
- [x] Move window (66,101): `Fenster verschieben`, a dotted frame follows the mouse; the tool stays on.
- [x] Grid (16,126): prompt `Raster>1.65 mm: 0.0` (smallest allowed at this zoom); typed 10: dots every 10 mm.
- [x] Origin icons (16,151) and (41,151): the second shows `Ursprung setzen (r)` (set origin); the readout changed after the first too. Effect of each not worked out. **Finish pass: see "For the writer".**
- [ ] Redraw (115,101); `Zoomgrenze erreicht!`, `Keine Verschiebung möglich` (program text).

Info palette (icon at 41,66; bottom slot). The answer appears in the line under the menu bar:
- [x] Line (41,311): `xs=20.0 ys=100.0 xe=100.0 ye=100.0 l=80.0 w=0.0` (start, end, length, angle).
- [x] Circle (16,311): `xm=151.3 ym=100.0 xs=171.3 ys=100.0 r=20.0 w=360.0` (centre, start, radius, sweep).
- [x] Text (66,311): `xs=19.8 ys=59.9 tw=0.0 th=2.0` (start, angle, height).
- [x] Element status (16,336): `Elementstatus ermitteln: Element definieren (a)`, click a line: `Linie / Ebene 1 / Volllinie / Stift 3`.
- [x] Sheet (41,336): dialog `Blattinformationen`: `Zeichnungsname : ERA0.CAD`, `Zeichnungsmaßstab : 1.0 / 1.0`, `Aktive Ebene : Nr.1`, `Blattgröße (x / y) : 210 / 148 mm`, `Zeichnungsgröße : 354 Byte`, `Freier Speicherplatz: 2860951 Byte`, `O K`.
- [x] Layers (66,336): shows the status line `Aktiv:1 Aus: An:` (active, off, on).
- [x] Line/line crossing (41,361): click both lines: `xs=60.0 ys=100.0` and a cross there.
- [ ] Circle/line crossing (16,361).

Menus:
- [x] `Linea` (screens/menu-linea.png): `Forma` `Ocup`, `M_larg`, `M_P`, `S_2_P`, `M_cort`, `Punto` (solid, long dash, dash-dot, dash-dot-dot, short dash, dots); `Anchos` `Lapiz 1`..`8` (3 ticked). (STYLES, PENS)
- [ ] `Linea`: `sichtbar` (`Dicke sichtbar`, show widths), `Ebene symb.`
- [x] `Genera` (screens/menu-genera.png), opened, ticks at start: `Moverlo/Copiar/Simbolo` **`sin`**/`con Escalas` (without/with scaling); `Filter` `sin`/**`con`** for `Texto`, `Medicion`, `Rayados`, `Simbolo`; `Trimmen/Abrunden/Fasen` **`beide`**/`erste`/`keine` (both/first/none shortened); `Abrundungsradius`, `Fasenbreite`, `Fasenwinkel` (fillet radius, chamfer width, angle); `Fangradius` 1.0/**3.0**/6.0 mm (catch radius); `Raster` **`Activo`**/`Inactivo`. Nothing changed. **Finish pass: see "For the writer"; Filter effect still unknown.**
- [x] Coordinates menu under the `x: y:` readout (screens/menu-coordenadas.png), ticks at start: **`Normal`**/`Polar`/`sin`; **`Fließk.`**/`Expon.`; `Kommastellen` (decimals) keine/**eine**/zwei/drei/vier; `Einheit` **`Milimetro`**, `Centimetro`, `Decimetro`, `Metro`, `1/10 Zoll`, `Zoll`. Nothing changed. **Finish pass: see "For the writer".**
- [ ] Keyboard: program text mentions `Befehlseingabe:`, `Taste F-` (F keys), `Makro aufrufen:`, `Befehlsliste laden:`, `Tabletbefehle laden:`, functions (`Klammerfehler`: brackets in typed values).

