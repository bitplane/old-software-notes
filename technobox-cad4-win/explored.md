# Technobox CAD4 bhv Edition 4.1: what is explored

`[x]` tried to completion here, `[ ]` open, `(help)` = from CAD4BHV.HLP only, not tried.
German name first, English in brackets. Full menus and dialogs: the extracted resources text; help text: the extracted help text
(topic numbers below as H<n>). Screen positions: `how-to.md`.

## For the writer
(Updated by the writing stage, 29 Dec. The guide is ../guide.md, what is verified in review.md.)

**Tried since the two exploring rounds, all working:** single Tangente; dimensions Winkel links/rechts, Kreis
innen/außen (testdata/DIMS2.TCD); Kopieren + Einfügen through the clipboard into a new sheet; Ändern (Strecke,
Kreis, Elemente ändern); all Ansicht entries (PageDown = larger, PageUp = smaller, cursor keys scroll);
Ausschnitt verändern (prompt is in the status line); Symbol definieren with a new library, Navigator load and
place (TEILE.TCB, SYMBOL.TCD; the reference distance scales the symbol); toolboxes are shown/hidden in the
Fenster menu (this replaces the INI edit below); opening the empty DXF names the drawing NAME.TCD.

**Still not tried:** Lösche Gruppen-Status, Schraffur dialog, Schließen/Speichern, Drucken dialog (only the save
test), Parameter > Befehle, imports (.TC2/.CAD/.TDR/HPGL, a DXF with elements), Hilfe entries, Speichern unter
as TCB.

**Traps**
- Leaving a command: **Shift+right click** (or Ctrl+right). Plain right click only restarts it; Escape and
  the arrow button did nothing while a drawing command ran.
- Edit commands need marked elements (Strg+Pos1 = all). If a command is clicked first, the click that then
  marks an element is also taken as its first point, so the result is not what you typed.
- DXF export (Speichern unter > Drawing Exchange Format) writes header and tables but **no elements**: 8 tries
  (lines; circle + text; marked and not; a sample drawing; TMP set). The save dialog has no options button;
  status says "100% erstellt." Help and README say it exports (R10, ellipses as polylines).
- Vergrößere takes X and Y factors separately from the two points: a circle can become an ellipse.
- String 1024 (the extracted resources text): "Zeichnungen werden in dieser Version nur mit den ersten %ld Elementen
  abgespeichert..." i.e. this edition may cut off large drawings on saving. Limit unknown, **not tested**.
- File names are DOS 8.3 ("Der Dateiname ist zu lang.").
- Coordinates typed with XY active are relative to the last point; AX (Alt+A) is absolute. The mode
  indicator is right of the toolbar. A digit opens the Koordinateneingabe box.
- Saving over an existing file asks "Replace existing file?" (Windows box, English).
- The Bemaßung (dimension) toolbox is hidden as installed: Fenster > Bemaßung shows it.
- When driving it: F11 (Open) did nothing here; Alt+D then F was used instead.

## Start and files
- [x] Start: reopens the last drawing. Status line: "Es ist kein Befehl aktiv. Warte auf Eingabe."
- [x] Datei > Neu... (New, Strg+F11): dialog "Neues Blatt": Zeichnungsmaßstab 1.00 / 1.00, Arbeitseinheit
  Inch/Millimeter, Format A0-A4, Drucker, A-E, Lage Quer/Hochkant, Größe X/Y. Alt+4 = A4, Alt+Q = Quer. H6
- [x] Datei > Öffnen... (Open, F11): formats Zeichnung TCD/TC3, Bibliothek TCB/SY3, DXF, HPGL (PLO/PLT/HGL),
  CAD/2 TC2, more below in the list (try.md). Opened a sample (ZEICHN\FLANSCH.TCD) and all of ours. H7
- [x] Datei > Speichern unter (Save as, F12): TCD, TCB, DXF. TCD works; DXF see above. H10
- [ ] Datei > Schließen (Close), Speichern (Save, F3; help: overwrites without asking) H8 H9
- [x] Datei > Metafile speichern... (Save metafile): box "Metafile speichern", *.WMF; status "100 Prozent
  geschrieben."; not reopened. H13
- [ ] Datei > Drucken (Print, Strg+F12): dialog in resources; try.md printed to PostScript. H14
- [ ] Datei > Beenden (Quit)
- [x] DXF import: Öffnen, name Z2.DXF (the program's own, empty export): opens an empty sheet titled Z2.TCD.
  Import of a DXF with elements is not tried.
- [ ] Open .TCB/.SY3 library, .TC2, .CAD/.TDR
- [ ] HPGL import: opening programs/campus-draft-atari ARCS.PLT, once as TCD (by name) and once with format
  HPGL chosen, left no drawing open and no message. Both tries with no drawing open (after the first, the
  current one had been closed). Try again from Datei > Neu first, then Öffnen (import into a drawing).
  The .DRA was copied as CAMP.DRA but not tried (not a listed format).

## Drawing toolbox "Zeichnen" (help H57-H72)
Status prompts read "Zeichne X: Bestimmen Sie ...". The command stays active for the next object.
- [x] Zeichne Strecke (Line): start, end. Draws chains of separate lines; right click starts over.
- [x] Zeichne Polygon (Polyline): points, right click ends.
- [x] Zeichne Rechteck (Rectangle): two corners.
- [x] Zeichne N-Eck (Regular polygon): centre, corner; default 6 ("Zeichne 6 - Eck").
- [x] Zeichne Vollkreis (Circle): centre, point on circle.
- [x] Zeichne Kreisbogen links (Arc counter-clockwise): centre, start, end.
- [ ] Zeichne Kreisbogen rechts (Arc clockwise)
- [x] Zeichne Ellipse: centre, end of one axis, end of the other.
- [x] Zeichne Ellipsenbogen links (Elliptical arc ccw): centre, major, minor (= start), end.
- [ ] Zeichne Ellipsenbogen rechts
- [x] Zeichne Kurve (Spline): points, right click. Fewer than 5: "Zum Konstruieren der Kurve werden
  mindestens 5 Punkte benötigt." Settings by double click on the button (help).
- [x] Zeichne verkettete Kreisbögen (Chained arcs): points, right click.
- [x] Text: start point first ("Text: Bestimmen Sie den Startpunkt!"), then box "Texteingabe" (max 512,
  Strg+Return new line, Return = OK). Textparameter... (Alt+T): Font list (Arial, AvantGarde, Bookman,
  Courier, Courier New, ...), Kursiv/Fett/Unterstrichen, Links/Rechts/Mittig, Höhe 5.00mm, Winkel, Abstand 1.00mm.
- Leaving a command: right click only restarts it ("Start"), Escape and the arrow button do nothing while
  a drawing command runs. **Shift+right click** (or Ctrl+right) = abort: "Es ist kein Befehl aktiv."
  (CAD4BHV.INI [Mouse]: RightButton=Start:, ShiftRightButton=Break, MiddleButton=ElementSelect,
  ControlMiddleButton=ElementAddSelect.)
- [x] Trimmen: "Bestimmen Sie das erste Element!" -> "das zweite", click each on the part to keep. Crossing
  lines (20,100)-(80,100), (60,80)-(60,130) -> corner at (60,100). Acts at once (no dialog).
- [x] Fasen (Chamfer): two clicks; lines meeting at (60,100) got a 45 degree chamfer (50,100)-(60,110).
- [x] Abrunden (Fillet): two clicks; arc radius 10, lines shortened by 10. Options for Abrunden/Trimmen/Fasen:
  dialog "Abrunden - Trimmen - Fasen" (resources 25520: radius, angle, width, change both/first; not opened).
- [x] Knacke an Schnittpunkten (Break at intersections): click an element; it is cut where others cross it
  (a single line with no crossing stays whole).
- [x] Konstruiere Parallele: click a line (circle, ellipse), then "Startpunkt" and "Endpunkt": (40,170), (80,170)
  gave a line there parallel to (20,150)-(100,150). Fixed distance/angle options: dialog "Konstruktion" (25160).
- [x] Konstruiere Lot (perpendicular): click the line, start point, end point: (180,180), (180,160) on a
  horizontal line.
- [x] Tangente an 2 Kreise: click both circles near the side wanted; the tangent is drawn at the second click.
- [ ] Tangente: "Bestimmen Sie den Referenzkreis oder die Referenzellipse!" -> "Startpunkt der Tangente" ->
  "Endpunkt der Tangente" (end point never given, no result seen).
- [x] Kreisbogen rechts: centre, start, end; (60,100), (100,100), (60,140) gave the 270 degree clockwise arc.
  Ellipsenbogen rechts likewise. testdata/ARCCW.TCD
- [x] Text unter Text: click an existing text ("Bestimmen Sie den vorhandenen Text!"), box "Texteingabe",
  new line is placed height + spacing (6 mm) below. testdata/ARCCW.TCD

## Edit toolbox "Bearbeiten" (H79-H88)
- [x] Schraffur (Hatch): status "Fläche definieren", click inside a closed area: hatched at once with 45
  degree lines. The dialog (double click, H88: patterns, solid fill, bitmap) is open.
- Marking: [x] Alles markieren (Strg+Pos1), then the edit button: works for all below (marked = green).
  A command clicked with nothing marked says "Es sind keine Elemente markiert!"; after OK it waits
  ("Element markieren."), and the click that marks an element is ALSO taken as the command's first point.
- [x] Bewege (Move): "Bewege: Bestimmen Sie den Referenzpunkt!" -> "Positionieren Sie den Referenzpunkt!".
  Circle at (100,100), ref (100,100), target (150,100): centre (150,100). Elements stay marked, command repeats.
- [x] Kopiere (Copy): same two points; original stays, copy at (160,130). testdata/COPY.TCD
- [x] Drehe (Rotate): "Rotationsmittelpunkt" -> "Referenzpunkt" -> new position of the reference point.
  Line (100,100)-(140,100), centre (100,100), ref (140,100), new (100,140): line now (100,100)-(100,140).
- [x] Vergrößere (Scale): "Projektionspunkt" -> "Referenzpunkt" -> new position. X and Y factors come
  separately from the two points: circle r20, centre (100,100), ref (120,100), new (140,100) gave an
  ELLIPSE with half axes 40 and 20 (X x2, Y x1). testdata/SCALE.TCD. Double click: dialog "Skalierung",
  fixed factors X/Y (help H82; dialog in resources, not tried).
- [x] Spiegle (Mirror): "Spiegeln: Bestimmen Sie den Startpunkt der Spiegelachse!", then end point. The
  original stays and a mirrored copy is added: line (60,50)-(80,90), axis x=100 -> copy (140,50)-(120,90).
- [x] Rotiere (Polar array): "Rotieren: Bestimmen Sie den Rotationsmittelpunkt!", done at the click. Default
  5 copies: circle at (140,100), centre (100,100) -> 6 circles at 60 degree steps. Double click the button:
  dialog "Rotieren": Anzahl der Kopien 5, Einzelwinkel 60.00, Gesamtwinkel 360.00.
- [x] Löschen (Entf) with everything marked: all elements gone, no question.
- [ ] Lösche Gruppen-Status, definiere Symbol: seen, not tried
## Dimension toolbox "Bemaßung" (14 buttons, H91-H104)
Positions: two columns x=96/119, rows y=105+23*n. testdata/DIMS.TCD holds those made in this round.
- [x] Bemaße Strecke (inside arrows): two "Bezugspunkte", then "Positionieren Sie den Maßtext!" -> "100".
- [x] Strecke außen: same three steps, arrows from outside, text centred ("40").
- [x] Strecke links / rechts: same steps, text left / right of the dimension ("10").
- [x] Winkel (inside) and Winkel außen: click one leg ("zweiten Bezugspunkt"), click the other, place text: "45".
- [ ] Winkel links, Winkel rechts: seen, not tried
- [x] Radius innen / außen: click on the circle: radius "R20" drawn at once, inside / outside.
- [x] Kreis (diameter): click the circle -> "60" across the circle at once.
- [ ] Kreis innen: click circle, then "Positionieren Sie den Maßtext!" (not placed). Kreis außen: clicked,
  no result seen.
- [x] Hinweis (leader): "Bestimmen Sie die Spitze des Pfeils!", second point for the text, box "Eingabe:
  Maßtexteingabe" -> "NOTIZ" along the leader.

## Function line
- [x] Pen list: 0.18 red, 0.25 blue, 0.35 green, 0.50 black, 0.70 yellow, 1.00 magenta, 1.40 cyan, 2.00 grey.
- [x] Line type list: 6 styles.
- [x] Coordinate box buttons XY, WL, AX, UX; Alt+A = absolute (Alt+X, Alt+W, Alt+U from help).
- [ ] Sheet, redraw, zoom window, bigger, smaller, origin, catch end/middle/nearest/intersection/grid

## Menus Bearbeiten, Parameter, Ansicht, Fenster, Hilfe
- [x] Bearbeiten > Alles markieren (Select all, Strg+Pos1): marked line turns green. On the sample FLANSCH
  nothing got marked. New elements also show green until the next command.
- [x] Rückgängig (Strg+Z): removed the circle just drawn. Wiederherstellen (Strg+Y): brought it back.
  With a command waiting for points, Entf/Strg+Z can give "Der gewählte Befehl und der aktive Befehl
  schließen sich gegenseitig aus! Der Befehl wird nicht ausgeführt."
- [x] Löschen (Entf): see edit toolbox.
- [ ] Ausschneiden, Kopieren, Einfügen, Ändern (H19-H35)
- [x] Parameter > Programm (Strg+P), "Programmparameter": Zeichenfenster: Text als Rechteck darstellen,
  Linienbreiten darstellen, Fadenkreuz (off); Gesperrte Ebenen in der Farbe (on), Gruppen in der Farbe (off),
  Markiertes in der Farbe (green); Konstruktionsvorschau: Rahmenvorschau; Einheiten: Längen Millimeter,
  Winkel Grad, Nachkommastellen 2; Sonstiges: Autosave Zeit 15 (on), Warnton, Einstellung speichern,
  Tooltips anzeigen (on); Fensterrand: Lineale, Bildlaufleisten (on). Opened only.
- [x] Parameter > Fangen (Strg+F), "Fangen - Markieren": Punkt, Strecke, Kreis, Ellipse, Text, Symbol,
  Schraffur, Bemassung (all on), Alle Elemente, Alle Gruppen, "Bewegen / Kopieren einschließlich
  teilmarkierter Strecken" (off), Fangradius. Opened only.
- [x] Parameter > Raster (Strg+R): Linealraster or 2D-Punktraster (selected), X/Y-Abstand 10.00mm, Rasterfarbe.
- [x] Parameter > Ebenen (Strg+E), "Ebenenauswahl": one layer "A S Grundebene"; Name, Ändern, Löschen,
  Neu..., Aktiv / Sichtbar / Gesperrt. Opened only.
- [ ] Parameter: Blatt, Linienart, Befehle submenu (H38, H40)
- [x] Ansicht > Darstellungsfaktor (Strg+D): box "Eingabe", "Darstellungsfaktor:", showed 59.30. Not changed.
- [ ] Ansicht: the other five (F5 = Ausschnitt verändern gave no visible prompt here) (H44-H48)
- Neues Blatt with a scale that is not a number: "Kein gültiger Maßstab."
- [ ] Fenster > Navigator, symbol libraries (H123-H128); Hilfe entries
