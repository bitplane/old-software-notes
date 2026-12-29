# Technobox Drafter light 2.0: what has been explored (29 December 2026)

Marks: `[x]` tried to completion, `[~]` opened or only its first prompt seen, `[ ]` not tried. "text" = from the program's own strings. There is no manual and no help file; `TBDRAFT/README.TXT` on the disk is a short introduction.

## Third run (finish and write, 29 December): read this first

Where this differs from anything below, this is right.

**Now tried to completion** (scripts `scripts/f*.sh`, `w*.sh`, shots `run/shots` in the work folder)
- Tools: Lot, Parallele (box `Abstand:`, Startpunkt, Endpunkt), Tangente (box `Winkel:` 45), Gemeinsame Tangente, Konzentrischer Kreis (`Kreisabstand:` 10), Normale, Verkettete (first arc 3 points, then 2 each), Bereich löschen, Löschen zwischen 2 Punkten (line), Linienart ändern (one element), Linientyp wechseln (ALL elements of the clicked one's pen+style), Strecke dehnen, Kreisbogen schließen, Symbol auflösen, Text ändern, Schraffur auflösen, Bemaßungstext ändern (value, upper, lower tolerance), dimension icons 10-3/4/5 (10-5 = leader), 11-2/3/4, 12-1/2/5, five information tools, zoom (4 icons), Ursprung setzen (readout relative to it; file keeps sheet coordinates).
- Menus: Zuladen, Ebene ausblenden/einblenden, Raster sichtbar, Linienraster, Fasen with `Erstes Element`, Dimetrie (crosshair), Mehrzeiliger Text, Text unter Text, Zeilenabstand, Rechtsbündig, Unterstreichen, Fest definieren, Aufrufen normal and fixed (fixed keeps its size), Eintrag ändern (rename box) and löschen, Bib. optimieren, Manuelle Bemaßung, Kontur bearbeiten / Bearb. abbrechen, An Ausgabe (screen).
- Value boxes: `ABBRUCH` cancels the entry, nothing drawn; next click brings the box again. So the radius box is normal behaviour, asked once per choice of the tool.
- Right click does NOT end polygon or arc chains.
- **Crash:** `Toleranzangabe` ticked + placing a linear dimension = EmuTOS `Bus Error` at text+00057604 (twice, separate boots).

**Only opened or ticked, effect not seen:** Ebene symbolisch, Raster aktiv, Fangen, Dicke sichtbar, Rasterabstand/Fangradius/Fasenbreite/Fasenwinkel/Skalierung/X-Y-Z/Bemaßungsoption boxes (presets read), Punktbemaßung (angle box, then the two-point prompts and `nur vorhandene Punkte`), Ebene löschen (question answered Nein).

**Open:** Kein Element, Kontur löschen, Ebene löschen with Ja, erase between points on a circle, drawing in Isometrie/Dimetrie/XYZ, other units, function keys, Auto. sichern, Metafile/Fremdprogramm (refused), printing (Start gave no bytes in Hatari's printer file), DXFTOTDR, loading CAD/1 or Campus files.

## For the writer

Two explore runs (29 December). The sections below this one are from the first run; **where they disagree with this section, this one is right** (mainly the full circle and the memory limit).

**Most useful facts**
- Memory: drawing + free = 24000 bytes, with 4 MB and with 14 MB alike (`MEM14.TDR` on 14 MB: 102 used, 23898 free; 4 MB: 146 + 23854). Another ST memory size changes nothing. A line is 20 bytes. Files made on 14 MB open on 4 MB.
- **The full circle does ask for a radius.** `Vollkreis: Mittelpunkt (a)`, give the centre, status `Vollkreis: Radius (r)`, the circle follows the mouse; type `x=30,y=0` + Return for radius 30 (seen once, with a typed centre). Clicking the centre spot twice stored a circle of radius 0. A box `Radius:` preset `10.0` (`ABBRUCH`, `O K`) appeared once after a single mouse click in the drawing; accepting it is the likely source of the radius-10 circles of the first run. How to call that box on purpose is not established. A bare number (`25`) goes into the `Befehl:` field and does nothing.
- `Blatt Information...` has editable sheet-size fields `Blattgröße (x / y)` (not changed by us).

**Exact order of clicks** (all tried; "frame" = two corner points; (a) absolute, (r) relative; after an action the tool stays active)

| tool | order, with the status texts |
|--|--|
| Element löschen | click the element (`Element definieren (a)`); it is gone at once |
| Element bewegen | click element (`Element definieren (a)`), then the offset (`Kreis bewegen: Kreis plazieren (r)`): `x=50,y=-20` moved the circle by that |
| Element kopieren | click element, then offset from the original (`Kreis kopieren: Kreis plazieren (r)`); stays for further copies |
| Bereich bewegen | frame (`1.Punkt des Rahmens (a)`), `1.Punkt definieren (a)`, `1.Punkt plazieren (a)`, `2.Punkt definieren (r)`, `2.Punkt plazieren (r)`. Two reference points and where they go: **moves, turns and scales** in one. For a plain move give the same offset twice (`x=50,y=0` and `x=50,y=0`). Only elements wholly inside the frame are taken |
| Bereich kopieren | the same five steps; the original stays. Define (50,130), place (120,130), second define `x=50,y=0`, place `x=0,y=80`: copy turned 90 degrees and 1.6 times as big |
| Spiegeln | frame (`Spiegeln: 1.Punkt des Rahmens (a)`), then **click an existing line** as axis (`Spiegelachse definieren (a)`). A mirrored copy; the original stays. A point on no line ends without a result |
| Rotieren | frame, centre (`Rotationsmittelpunkt definieren (a)`), box `Anzahl der Rotationen:` (number), box `Rotationswinkel:` (degrees). 3 and 90 gave three copies at 90, 180, 270; original stays |
| Trimmen | `1.Strecke definieren (a)`, `2.Strecke definieren (a)`: both lines are cut (or extended) to their crossing; the clicked side of each is kept |
| Abrunden | radius first: `Parameter > Abrundungsradius...` (preset `10.000`); then click the two lines. Lines shortened, arc added |
| Fasen | click the two lines; with presets 10 mm was cut off each |
| Ebene aktivieren | `Alt-A`, box `Ebene aktivieren:`, number. Status then `Ebene: >2<1,( )`: active layer in `> <`, other shown layers after it, hidden ones in the brackets |
| Ebene ausblenden | `Alt-U`, layer number; status `>2<( 1, )`, its elements disappear |
| Bib. erstellen | `Ctrl-E`, file selector `*.TSY`, name (`MYLIB.TSY`). This enables `Aufrufen`, `Definieren`, `Eintrag ...` |
| Normal definieren | frame (`Normal Symbol einrahmen: 1.Punkt (a)`), `1.Fixpunkt angeben (a)`, `2.Fixpunkt angeben (r)`, box `Symbolname:` (12 characters). The framed lines in the drawing become a symbol too |
| Aufrufen | `Symbol > Aufrufen...`, browser `Symbolbibliothek:`, click the name; `Plaziere Symbol: 'box1' 1.Punkt (a)`, `2.Punkt (r)`. The two points are where the fixpoints go, so they set position, angle and size: fixpoints 50 apart placed `x=0,y=40` gave 90 degrees at 0.8 |
| Streckenbemaßung (10-2) | click the line, offset. Stored with arrows `ffff` (from outside); 10-1 stores `0101` (inside) |
| Durchmesserbemaßung (12-3) | one click on the circle (`Kreis/Maß definieren (a)`); dimension through the centre, `60.0` |
| Winkelbemaßung (11-1) | click two lines, then place (`Maß plazieren(r)`); `90.0` |
| Radienbemaßung außen (12-4) | one click on the circle (`Radius/Maß definieren (a)`); `R30.0` |
| Text options | `Textwinkel...` (preset `0.000`), `Texthöhe...`, `Unterstreichen`, `Text kursiv` are on/off with a tick; then the Text tool (`Einzeiligen Text positionieren`), click, box `Text:`, Return. Settings stay until changed. `Mittig` moves the stored start point so the text is centred on the click |
| Schraffur | `Schraffurwinkel...` (preset `135.000`), `Schraffurabstand...` (preset `10.000`), `Kreuzschraffur` (tick); then `Kontur kopieren`, frame, `Schraffieren`: `Schraffur ausgeführt`. Before a contour is copied, `Schraffieren`, `Kontur bearbeiten`, `Bearb. abbrechen`, `Kontur löschen` are greyed |

**Text menu as shown:** Texthöhe..., Textwinkel..., Zeilenabstand... / Unterstreichen, Text kursiv, Linksbündig (ticked), Mittig, Rechtsbündig / Einzeiliger Text (ticked), Mehrzeiliger Text, Text unter Text.
**Parameter menu** fillet setting: `Beide Elemente` (ticked), `Erstes Element`, `Kein Element`.

**Refused in this version** (seen, button `O K`): only `Datei > Metafile` and `Datei > Fremdprogramm...`, both `Drafter light 2.0 ! / Befehl in dieser / Version nicht möglich.` Nothing tried in this run was refused. Seen only in the program's texts: `In dieser Operation / ist der Drafter light / in der Leistung / eingeschränkt worden. / Befehl nicht möglich.`, `DEMOVERSION: / Diese Funktion kann in / der Demoversion nicht / ausgeführt werden!`, `Softwarepröbchen: ... Abspeichern nicht möglich` (saving does work).

**Still open**
- Tools: Bereich löschen, Löschen zwischen 2 Punkten, Linienart ändern, Linientyp wechseln, Symbol auflösen, Text ändern, Schraffur auflösen, Bemaßungstext ändern, Strecke dehnen, Kreisbogen schließen, Lot, Parallele, Normale, Tangente, Gemeinsame Tangente, Konzentrischer Kreis, Verkettete Kreisbögen, zoom tools, Ursprung setzen, dimension icons 10-3 to 10-5, 11-2 to 11-4, 12-1, 12-2, 12-5, the five information tools (row 13).
- Menus: Ebene einblenden/löschen/symbolisch, Raster*, Fangen, Fasenbreite/-winkel, Erstes/Kein Element, Skalierung, Dimetrie, X-Y-Z Achsen, Zeilenabstand, Rechtsbündig, Mehrzeiliger Text, Text unter Text, Fest definieren, Eintrag ändern/löschen, Bib. optimieren (with a library), Punktbemaßung, Manuelle Bemaßung, Toleranzangabe, Bemaßungsoption, Kontur bearbeiten/löschen, Dicke sichtbar, Zuladen, An Ausgabe.

**Traps**
- Type points as `x=20,y=30` + Return (field `Befehl:` opens at the first key). A bare `50,100` drew nothing.
- `Sichern unter...` (Ctrl-C) opens the selector and makes the new name the current drawing.
- A dropped menu stays down until you click; shortcuts typed meanwhile are lost.
- `Neu` over an existing name asks to overwrite; with unsaved changes it asks to save first. `Neu` creates the file at once.
- ANSI sheet `A` switched the unit to 1/10 inch.
- Crosses left on screen after moving or framing are only markers.
- `Arbeit sichern` writes `TBDRAFT.INF` beside the program.

## Start screen, sheet
- [x] Without a drawing only `Datei` works (`Neu`, `Laden`, `Ende`).
- [x] `Neu` dialog `Neue Zeichnung erstellen` (new drawing): `Zeichnungsname` (name, 8 letters, `.TDR` added), `Blattgröße` (sheet: A5 A4 A3 A2 A1 A0, ANSI A-E; A3 preset), `Blattformat` `Hochkant`/`Quer` (portrait/landscape; Quer preset), `Maßstab` (scale, 1/1), `Abbruch`, `O K`. Tried: A3 and A5 landscape, ANSI A.
- [x] Window: title = file path, `*` before it after a change; top left x/y; status line with the current prompt; 13x5 toolbox on the left.

## Toolbox (row-column; x = 36+24*(col-1), y = 73+24*(row-1))
Names are the status-line text, read by clicking each icon.

| | 1 | 2 | 3 | 4 | 5 |
|--|--|--|--|--|--|
|1| Vergrößerung wählen (zoom window) | Letzte Vergrößerung (previous zoom) | Volles Blattformat (whole sheet) | (status shows `Ebene: >1<(  )`; probably redraw) | Ursprung setzen (set origin) |
|2| Strecke (line) | Polygon | Rechteck (rectangle) | Dreieck (triangle) | Text |
|3| Lot (perpendicular) | Parallele | Abrunden (fillet) | Trimmen (trim) | Fasen (chamfer) |
|4| Vollkreis (full circle) | Kreisbogen links (arc anticlockwise) | Kreisbogen rechts (arc clockwise) | Kreis durch 3 Punkte (arc through 3 points) | Verkettete Kreisbögen (chained arcs) |
|5| Normale (radial line) | Tangente (tangent) | Gemeinsame Tangente (common tangent) | Konzentrischer Kreis (concentric circle) | Ellipse |
|6| Bereich löschen (erase area) | Element löschen (erase element) | Löschen zwischen 2 Punkten (erase between 2 points) | Linienart ändern (change line style) | Linientyp wechseln (change line type) |
|7| Symbol auflösen (explode symbol) | Text ändern (edit text) | Schraffur auflösen (explode hatching) | Bemaßungstext ändern (edit dimension text) | empty |
|8| Spiegeln (mirror) | Rotieren (rotate) | empty | Strecke dehnen (stretch line) | Kreisbogen schließen (close arc to circle) |
|9| Bereich kopieren (copy area) | Element kopieren | Bereich bewegen (move area) | Element bewegen | empty |
|10| Streckenbemaßung (linear dimension) | Streckenbemaßung | Streckenbemaßung | Streckenbemaßung | Streckenbemaßung: 1.Punkt (by points) |
|11| Winkelbemaßung (angle dimension) | Winkelbemaßung | Winkelbemaßung | Winkelbemaßung | empty |
|12| Durchmesserbemaßung innen (diameter inside) | ... außen (outside) | Durchmesserbemaßung (diameter) | Radienbemaßung außen (radius outside) | Radienbemaßung innen |
|13| Koordinateninformation (point coordinates) | Elementinformation | Schnittpunkt Strecke-Strecke (intersection line-line) | Schnittpunkt Kreis-Strecke | Schnittpunkt Kreis-Kreis |

The four icons with the same name in rows 10 and 11 differ in the picture (arrow and text placement); how they behave is open.

- [x] Strecke: `Startpunkt (a)`, `Endpunkt (r)`.
- [x] Polygon: `Startpunkt (a)`, then `Endpunkt (r)` again and again; each segment is a separate line. (20,20), (50,0), (0,40), (-30,20) gave three lines. `testdata/POLY`.
- [x] Rechteck: `1.Eckpunkt (a)`, `2.Eckpunkt (r)`; four lines.
- [x] Dreieck: three points, each relative to the last; three lines.
- [x] Vollkreis: see "For the writer".
- [x] Kreisbogen links / rechts: centre, start (relative to centre), end. The end given as x=-40,y=40 ended at 135°, i.e. it counted from the **centre**. Left = anticlockwise, right = clockwise.
- [x] Kreis durch 3 Punkte: three points, each relative to the one before; points are marked with crosses on screen.
- [x] Ellipse: centre, `1. Radius/Hauptachse (r)`, `2. Radius (r)`. Stored as 20 arcs.
- [x] Text: click or type the position, a field `Text:` opens, Return.
- [x] Streckenbemaßung (10-1): `Strecke definieren (a)` (a point on the line), `Maß plazieren (r)`; the text `100.0` is filled in by itself.
- Editing tools, symbols, further dimensions: see "For the writer" (tried in the second run).

## Datei (File)
- [x] `Neu... ^N`
- [x] `Laden... ^L` (open): GEM file selector
- [~] `Zuladen... ^M` (merge in): file selector opens
- [x] `Sichern ^S` (save): asks `Eine Datei mit gleichem Namen existiert bereits. Überschreiben?` `Ja`/`Nein`
- [~] `Sichern unter... ^C` (save as)
- [x] `Plotfile` (writes `NAME.TPL`; see testdata)
- [~] `Auto. sichern` (autosave): `Automatisches Sichern alle x Minuten:`, preset 0
- [~] `Arbeit sichern` (save settings, by its name): status shows `Arbeit sichern`, no dialog; writes `TBDRAFT.INF`
- [~] `An Ausgabe ^O` (to output): screen `Technobox Zeichnungsausgabe` with `Gerät` (device `.SET`), `Plotfile`, `Seriell`, `Parallel`, `Datei` (greyed), `X-Offset`, `Y-Offset`, `Alle Sifte` [sic], `Nur Stift 1`, `Stiftgeschwindigkeit: 20.0`, `Start` (greyed), `Ende`
- [x] `Metafile ^F`: refused
- [x] `Fremdprogramm... ^P` (run another program): refused
- [x] `Ende ^Q` (save test)

## Blatt (Sheet)
- [~] `Ebene aktivieren` Alt-A: `Ebene aktivieren:` asks a layer number
- [ ] `Ebene einblenden` Alt-E (show layer), `ausblenden` Alt-U (hide). Texts: `Die aktive Ebene kann nicht ausgeblendet werden!`
- [~] `Ebene löschen` (delete layer): `Ebene löschen:`
- [~] `Ebene symbolisch`: clicked, nothing visible
- [x] `Blatt Information...`: name, scale `1.00 / 1.00`, active layer, sheet x/y mm, drawing size, free memory
- [ ] `Raster aktiv` Alt-R (snap to grid), `Raster sichtbar` Alt-I (show), `Linienraster` (line grid)
- [~] `Rasterabstand`: `Rasterabstand:7.519` (smallest that shows), preset 10.000
- [ ] `Fangen` Alt-F (snap to points)
- [~] `Fangradius...`: preset 3.0 (pixels, per README)

## Parameter
- [~] `Abrundungsradius...` (fillet radius), `Fasenbreite...`, `Fasenwinkel...` (chamfer width, angle): not opened
- [ ] `Beide Elemente` (preset) / `Erstes Element` / `Kein Element`: which lines fillet and chamfer cut
- [~] `Skalierung...` Alt-M: `Maßstab:` 1.000
- [x] `2 - dimensional` (preset), [x] `Isometrie`: the crosshair turns to isometric axes; [ ] `Dimetrie`
- [~] `X-Y-Z Achsen...`: asks `X - Achse:`, `Y - Achse:`; `Der Winkel muß größer als 5 Grad und kleiner als 75 Grad sein!`
- [~] `Einheiten...`: box `Koordinatenanzeige`: `Einheit` Millimeter (preset), Zentimeter, Dezimeter, Meter, 1/10 Inch, Inch, Foot, Yard; `Darstellung` Normal (preset), Polar, Keine; `Kommast.: 1` (decimals)

## Linie (Line)
- [x] `Vollinie` Alt-V, `Langer Strich` L, `Kurzer Strich` K, `Strich Punkt` T, `Strich 2 Punkt` Z, `Punktlinie` P (all Alt). Picture `testdata/STYLES`.
- [x] `Stift 1`-`Stift 8` Alt-1..8, preset 3. (In the all-pens drawing the pen 1 line was lost by the script; `PEN1` has it.)
- [ ] `Dicke sichtbar` (show pen widths)

## Text
- [x] `Texthöhe...`: `Texthöhe in mm:`, preset 2.500; Escape empties the field. Text: 1.0 to 100.0 mm.
- [ ] `Textwinkel...`, `Zeilenabstand...`, `Unterstreichen`, `Text kursiv`, `Linksbündig` (preset), `Mittig`, `Rechtsbündig`, `Einzeiliger Text` (preset), `Mehrzeiliger Text`, `Text unter Text`

## Symbol
- [ ] With no library active `Aufrufen`, `Normal/Fest definieren`, `Eintrag ändern/löschen` are greyed.
- [x] `Bib. aktivieren... ^A`: file selector `*.TSY`. `BSP_ELEK.TSY` (disk folder `TSY`, copied next to the program) holds überstrom_3~, öffner_hand, lampe, motor_3~, schütz_3~, schließ_hand, schließer, sicherung_1~, sicherung_3~, spule, thermosch_1~, verbindung.
- [~] `Aufrufen... S`: browser `Symbolbibliothek:` with three columns of names; nothing placed
- [~] `Normal definieren`: `Normal Symbol einrahmen: 1.Punkt (a)`; then (text) a second corner and `1.Fixpunkt`, `2.Fixpunkt`
- [ ] `Fest definieren`, `Eintrag ändern...`, `Eintrag löschen...`
- [~] `Bib. erstellen... ^E`: file selector. `Bib. optimieren...` without a library: `DISK-FEHLER: Zugriff nicht möglich!`, then `HINWEIS: Die Symbolbibliothek ist nicht vorhanden!`

## Maß (Dimension)
- [~] `Punktbemaßung`: asks `Bemaßungswinkel:` 0.000
- [ ] `Manuelle Bemaßung`, `Toleranzangabe` (clicked, no effect seen), `Maßhilfslinien` (preset on)
- [~] `Bemaßungsoption...`: box `Bemaßungsparameter`: 1./2. `Maßend` Pfeil (arrow, preset)/Punkt/Strich; `Sonderzeichen` Durchmesser, Quadrat, Plus Minus, Ungefähr, Grad; `Maßhilfslinien` `Obere Länge: 2.000`, `Untere Länge: 0.000`; `Bemaßungstext Höhe: 3.500`

## Schraffur (Hatching)
- [x] `Kontur kopieren` (copy outline): frame the outline with two points; it turns dotted.
- [x] `Schraffieren` (hatch): status `Schraffur ausgeführt`. Preset 135°-looking lines, about 10 mm apart.
- [ ] `Kontur bearbeiten`, `Bearb. abbrechen`, `Kontur löschen`, `Schraffurwinkel...`, `Schraffurabstand...`, `Kreuzschraffur`
