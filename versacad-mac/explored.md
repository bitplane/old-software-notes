# VersaCAD Macintosh 2.1 D: what has been explored

## For the writer (30 December 2026, after the fourth 2D round)
Driving: `how-to.md`, `tools/r3-lib.sh`.
- Tried: every drawing tool and option dialog; save, quit, reopen; typed points (Eingabe, absolute); tool keys b c d z k i o t,
  Option-z, Option-Shift-1/2/3, Shift-4; Attribute fields; linear, angular, radius dimension; move, copy, rotate, scale,
  duplicate, undo, object geometry; library and symbols; **Rundung, Fase, Verschneiden, Objekt brechen, Winkel, Parallel,
  Tangente; Spiegeln**; Zerlegen (up to its question); Gruppe menu (two items run); Einstellungen dialogs; plotting; Hilfe;
  VersaLINK.
- Only from the program's resources: most other tool keys, help texts (STR# 427), error messages, plotter list.
- Open, most useful first: drawing a hatch (work-file message; more memory not tried); Relative / Polar / Set Ref; layers
  really off (the box "Zeige alle Ebenen" was never unticked); whether snaps move the point; Gruppe durch Rahmen / Objekte /
  auflösen; datum dimension and dimension settings; result of Zerlegen; Isometrie on a group; Ausrichten; Drucken; 3D (see
  `explored-3d.md`).
- Traps:
  0. A snap key (o, t) makes the next click pick the object; the prompt does not change. Clicking where nothing is gives "Das
     ausgesuchte Objekt ist zu klein.". Construction tools need the click exactly on a line, else "Kann in der Nähe des
     Punktes keine Linie finden.". A construction tool stays active after use.
  1. Run in 256 colours (else "Die Zeichnung ist zu groß.", error 25, or stuck on the splash).
  2. **"Abbruch" on the "Text:" dialog that comes back after placing a text removed that text** (seen twice, typed placement).
     End text entry with Return on the empty dialog (OK); the text stayed.
  3. New drawings take the last saved colour, which can be invisible (0) or very pale yellow (1): set Farbe 255.
  4. After a key that opens another palette (d opens "Bemaßung"), press cmd-I again, or typed digits do not reach Eingabe.
  5. The drawing window is bigger than a 640x480 screen: with Basis Fenster Links 0, Unten 0, Rechts 300 only about
     x 0..185, y 77..211 mm are seen. Shift-4 (Fenster voll) shows everything.
  6. Text and dimension text are 0.25 mm high by default: set Weite/Höhe (Option-z) first.
  7. Line types come from a file asked for as `VCADstyles` (we copy VCADpatterns: lines like `2 d0.2500 m0.2500`).
  8. Attribute palette, Typ pop-up froze the Mac (seen once). Type the number. "Default" reloads the default values.
  9. Selected objects show pink; an opened drawing comes up with objects selected.
  10. Seen once: VersaCAD quit to the Finder without a message around saving a new drawing and choosing Paletten >
      Schraffur; the file saved there was then refused: "Der Name ist schon vergeben (kein VersaCAD File)"
      (= the name is taken by a file that is not a VersaCAD file).

## Worked first drawing: plate with a hole, a dimension and a text
Done twice on 30 December; the file opened again after quitting and restarting (`testdata/plate-typed.*`).
The second run lost the text by ending with "Abbruch" (trap 2); it was added again as in step 6 and saved.
1. Open "VersacadII 2.1 Deutsch" (select its icon, cmd-O). Ablage > Neue Zeichnung (cmd-N).
2. Option-Shift-1, dialog "Basis Fenster": double-click Links, cmd-A, 0; the same for Unten 0 and Rechts 300; Return (OK).
3. Paletten > Attribute... (cmd-P): Tab, Tab (field Farbe), type 255, Tab; click the close box.
4. Press b (Rechteck). Paletten > Eingabe... (cmd-I). Type 40, Tab, 100, Return; 140, Tab, 160, Return.
5. Press c (Kreis): 90 Tab 130 Return (centre); 105 Tab 130 Return (radius point, so radius 15).
6. Option-z, dialog "Text": Weite 5, Tab, Höhe 5, Return. Dialog "Text:": type Lochplatte, Return. cmd-I, 40 Tab 170 Return.
   "Text:" comes up again: press Return with the field empty.
7. Press d (Lineare Bemaßung), cmd-I: 40 Tab 100 Return; 140 Tab 100 Return (the two ends); 90 Tab 85 Return (depth of
   the dimension line); 75 Tab 87 Return (lower left corner of the text). The dimension reads 100.0000.
8. cmd-S, type Lochplatte, Return ("Alle Objekte", "VersaCAD Format").
9. Ablage > Beenden (cmd-Q). Start VersaCAD again, Ablage > Öffnen Zeichnung (cmd-O), type Lochplatte, Return.

## Fourth round
### Eingabehilfen (snaps), r4-snaps.png
- [x] Paletten > Eingabehilfen: icons, two columns: Frei | Rotation fang; X fest | Y fest; "None" (Kein Fangen) | Schnittpunkt;
  Schrittweise (dots, on at start) | Gitternetz; Objekt | Oberfläche. There are no separate end / middle / centre /
  perpendicular / tangent snaps (the last two are construction tools).
- [ ] Keys o (Objekt) and t (Schnittpunkt) light their icon and switch Schrittweise off; i switches it back. The first click
  after o or t picks (prompt unchanged), the second sets the point. In the emulator the point stayed where the pointer was:
  no snapping seen near a corner, circle or crossing. Guess, not checked: the program moves the Mac pointer and Basilisk's
  absolute mouse puts it back.
### Konstruktion palette (Paletten > Konstruktionshilfen), icons left to right; r4-fillet-chamfer.png, r4-construction.png
- [x] 1 Ausrichten/Verschneiden: prompt "Definiere erste Linie oder Kreisbogen zum Verschneiden." (define the first line or
  arc to trim). Two crossing lines, one click on the part to keep of each: cut back to a corner. [ ] Ausrichten (align)
- [x] 2 Objekt brechen: "Definiere eine Ecke des Rahmens." (one corner of the frame). Two corners round part of a line: that
  piece is removed, two lines remain.
- [x] 3 Rundung (fillet): "Definiere erstes Objekt, welches die Rundung begrenzt." Click two lines: done at once. Double-click
  icon: "Rundungen": "Kein Ausrichten / Automatisch Ausrichten (chosen) / Manuell Ausrichten" (no / automatic / manual
  trimming), "Kleine Rundung / Große Rundung" (small / large), "Radius:" 0.25 by default (invisibly small); 8 gave a clear arc.
- [x] 4 Fase (chamfer): "Definiere die erste Linie zum Abschrägen". Two lines: joined at once; default too small to see.
  [ ] its dialog
- [x] 5 Winkel (perpendicular): click the reference line, "Definiere den ersten Punkt der Linie.", "... den zweiten Punkt einer
  Linie.": a line at right angles to the reference.
- [x] 6 Parallel: "Definiere eine Bezugslinie." (reference line), then two points: a parallel line.
- [x] 7 Tangente: click a circle (a small "< >" box appears), then a second point: line from the circle to it. Next prompt
  "Definiere den Tangentenpunkt auf einem Kreisbogen, Kreis oder einer Ellipse."
- [ ] 8 Isometrie: without a group "Es sind keine Objekte in der aktuellen Gruppe / Erst eine Gruppe bilden." (form a group
  first).
### Mirror, explode, zoom, layers; r4-mirror-explode-zoom.png
- [x] Spiegeln (mirror): double-click: "Spiegeln", checkbox "Mit Kopie" (with copy, off). Select, choose the tool: "Definiere die
  gewünschte Linie."; a horizontal line follows the pointer and ONE click mirrors about it (checked in the saved bytes).
  Far from the object it leaves the view. [ ] other axis angles, Mit Kopie
- [ ] Zerlegen (explode): with a rectangle selected asks "Sollen expandierte Objekte in die aktuelle Gruppe?" (put the pieces
  into the current group?) Ja / Nein / Abbruch; Ja switched group mode on. Pieces not examined.
- [x] Option-Shift-2 and two corners zooms in; Option-Shift-3 and two clicks zooms out again.
- [ ] Einstellungen > Ebenen (cmd-L): "Ebenen", only the box "Zeige alle Ebenen" (show all layers) while ticked. Unticking
  missed twice. Attribute > Ebene 2 puts new objects on layer 2 (checked in the file).
### Gruppe (menu enabled in group mode), r4-group.png
- [x] Items: "bilden durch Attribute", "bilden durch Rahmen", "bilden durch Objekte", "bilden durch invertieren", "aktuelle
  Gruppe auflösen" (make by attributes / frame / objects / inverting; dissolve).
- [x] durch Attribute: dialog "Gruppe bilden durch Attribute": Ebenen, Stift, Farbe, Dichte, Weite, Art, Z Werte, Gruppenname,
  Pfeil, Markierung, Hilfslinien; "Hinzufügen" / "Wegnehmen" (add / remove) / "Abbruch". Closed without a choice.
- [ ] durch invertieren: asks "Weiter mit Gruppe invertieren" Ja / Abbruch; change of highlighting not confirmed. durch Rahmen,
  durch Objekte, auflösen: not reached.
### Other
- Finder, Get Info on versacadii: Suggested 2000 K, Minimum 1000 K, Preferred 4000 K (our setting). Hatch not retried.
- Driving: the Basilisk window can come up 20 px lower; after the window exists: `xdotool windowmove WINDOW 189 113`. Pause
  the whole process tree, not the session. Our work disk's "Lochplatte" now has an extra line (testdata unaffected).

## Third round, what was done
### Typed input, keys, view
- [x] Eingabe (cmd-I), palette "Eingabe": "Absolute" (sic) / "Relative" / "Polar", X, Y, "Ref X:", "Ref Y:", "OK", "Set Ref".
  X, Tab, Y, Return acts as a click at that point; Ref shows the last point. [ ] Relative, Polar, Set Ref (s03)
- [x] Keys b, c, d, z (opens "Text:" at once), Option-z (text options "Frei plazieren / Paragraph plazieren, Weite, Höhe,
  Schrift, Text lesbar, Text ausgerichtet"), k (redraw), Shift-4 (fits all), Option-Shift-1 (Links, Unten, Rechts typed;
  Oben computed) (s04-s07)
- [x] Text flow: "Text:" dialog, Return, prompt "Definiere die untere Ecke ..." with a preview, click or type the point
- [x] Menus read: Ablage: Neue Zeichnung cmd-N, Öffnen Zeichnung cmd-O, Schließen cmd-W, Sichern... cmd-S, Sichern unter...,
  Information, Neue Bibliothek, Öffnen Bibliothek cmd-B, Papierformat..., Drucken cmd-;, Plotter auswählen...,
  Plotter Einstellungen..., Plotten cmd-', Beenden cmd-Q. Paletten: Werkzeuge, Dialog Fenster, Koordinaten, Eingabehilfen,
  Konstruktionshilfen, Bemaßung, Attribute... cmd-P, Eingabe... cmd-I, Bibliothek, Schraffur (s02)
- [x] Saving over a name: "Replace existing "x" ?" Cancel / Replace (System's own dialog)
### Library and symbols (s24-s27)
- [x] Ablage > Neue Bibliothek: "Neue Bibliothek:" name, "Anzahl der Symbole:" 100, "Anzahl der Reihen:" 10, "Anzahl der
  Spalten:" 10, button "Neu". A window with numbered cells opens. Öffnen Bibliothek cmd-B
- [x] Double-click an empty cell: "Leeres Symbol": "Hinzufügen...", "Löschen...", "Handgriff...", "Umriß...", "OK".
  Hinzufügen: file dialog "Symbol auswählen"; a symbol is a whole saved drawing. Then "Symbol Name: draw1" with
  "Austauschen...", "Löschen...", "Handgriff...", "Umriß..."
- [x] Place: click the cell once, prompt "Definiere die Position des Symboles", preview, click in the drawing
- [ ] Paletten > Bibliothek (with the window open it vanished and no palette was seen, once); from resources: Spiegeln,
  Handgriff setzen, Objekt ausschneiden, Umriße, Aktuelle Attribute, Skalier. X/Y, Komprimieren. [ ] Löschen, Handgriff, Umriß
### Groups (s24)
- [x] "G" (top right of the tools) switches group mode on (highlighted); only then is the menu "Gruppe" enabled: "bilden durch
  Attribute", "bilden durch Rahmen", "bilden durch Objekte", "bilden durch invertieren", "aktuelle Gruppe auflösen".
  A click on the rectangle in group mode turned it pink. [ ] the menu commands
### Hatching (s14-s23)
- [x] Paletten > Schraffur (drawing with an object): palette "Schraffur.": "Neu", "Schraffur", "Aufnehmen", "Muster",
  "Grenzen", "Rechnen", "Zeige Schraffur". At first only Neu and Aufnehmen are enabled. Neu asks "Weiter mit Schraffur Neu?"
  (Ja / Abbruch), no visible effect
- [x] Aufnehmen: palette "Schraffur aufnehmen.": "Alles", "<", ">", "Teilweise", "Weiter", "Fertig", "Abbruch", "Gruppe".
  Click a side (a cross mark), "Alles" takes the whole object; a second side of the same rectangle: "Diese Objekt ist bereits
  aktiv. Noch einmal aktivieren?" (Abbruch). "Fertig", then "Grenzen": all buttons enabled
- [x] "Muster": dialog "Schraffur": list sand, beton, parkett, ziegel, ...; "Skalierung:" 1.0, "Winkel:" 0.0, "Schraffur #:" 1
- [ ] Drawing it: after Skalierung 5, Return: "Kein Platz im Arbeitsfile für die Schraffur." (no room in the work file). The
  later clicks hit this alert, so "Schraffur" and "Rechnen" are untried. Probably Einstellungen > Attribute > Arbeits File,
  "Schraffur", size (not tried)

## Start and files
- [x] Splash/Über: "VERSACAD Macintosh EDITION, Version 2.1 D, Copyright © 1988, 1989 Versacad Corp." (buttons OK, Info). No key.
- [x] Ablage: Neue Zeichnung (cmd-N), Öffnen Zeichnung (cmd-O), Schließen (cmd-W; changed drawing asks "Änderungen abspeichern?"
  Ja / Nein / Abbruch), Sichern (cmd-S), Sichern unter, Beenden (a17)
- [x] Save dialog "Sichern unter:": "Alle Objekte" / "Nur aktuelle Gruppe"; "VersaCAD Format" / "PICT Format"
- [x] Information > Aktuelle Zeichnung: "Objekt Speicher belegt: 0 noch frei: 5995", "Symbol Speicher ... 1999", "Anzahl Symbole ... 200",
  "Gesamtzeichenzeit", "Gesamtzeit seit letztem Speichern" (a19)
- [x] Information > Gesicherte Zeichnung: choose a file; shows "Zeichnung:", "Benutzte Ebenen" (chart 1-250), "Plotter Stifte",
  "Objekt total: 4", "Symbol total: 0", "Zeit" (a19)
- [x] Neue Bibliothek, Öffnen Bibliothek (cmd-B): see Third round
- [ ] Papierformat: chosen twice, nothing appeared (no printer set up). Drucken (cmd-;) untried
- [x] Plotter auswählen: list (Apple LaserWriter, Bruning Zeta 824CS, Calcomp ...; resources STR# 420 has the full list) with
  icons for modem, printer and **disk = plot to a file** (a20)
- [x] Plotter Einstellungen: Papier (Plot Fläche, Papier Größe, "A Portrait"), Schirm (Zeichenfläche), pop-up "Beide Proportional",
  Grundeinstellung, Skalierung (Skal. Faktor 0.63500125), Spezifikation (a19). Its sub-dialogs untried
- [x] Plotten (cmd-'): printer: "Kopien", "Farbe"; to file: OK, then "Plot File sichern unter:". Writes HPGL (testdata)
- [x] Apple > Hilfe: in English, two pages (Tool and Constraints palettes; Dimension, Construct and Window palettes),
  buttons Next / Done, "Click any icon for a description" (descriptions not clicked; STR# 427 has German ones) (a20, a21)

## Screen
- [x] Window title, prompt line "Dialog Fenster", "Koordinaten" box (mm), grid dots
- [x] Basis Fenster: Option-Shift-1: "Links, Unten, Rechts, Oben" (Oben follows the others) (how we set the view)
- [x] Option-Shift-2 (zoom in): prompt "Definiere eine Ecke des Fensters" (not completed)

## Tool palette (German help names; key letters from STR# 427; b c d z tried)
Double-click a tool for its options dialog (OK / Abbruch).
- [x] Zeiger (Shift-q): click an object to select
- [x] G, Gruppe (Shift-g): switches single object / group mode (clicked, see Third round; key untried)
- [x] Linien (l): "Linie" / "Fortlaufende Linie". Two clicks; continuous ends when another tool is chosen
- [x] Mehrfachlinien (m): "Linie/Fortlaufende Linie, Weite 0.25, Anzahl 2, Anbinden, Versatz, Rotation, Abschluß, Handgriff";
  a floating palette "Mehrfachlinien" repeats the last four. Two clicks give two ordinary lines
- [x] Rechteck (b): "Ecken" (2 clicks) / "Diagolal" (sic, untried)
- [x] Vieleck (p): "Segment Anzahl (3 - 180)" 8, "Mitte/Radius / Länge Radius:", "Umkreis / Inkreis". Centre, radius point
- [x] Kreis (c): "Mittelpunkt/Radius, Durchmesser, Länge Radius:, Länge Durchmesser:". Centre, point
- [x] Ellipsen (j): "Achsen allein" (tried: 2 ends of the small axis, then 1 of the large) / "Mittelpunkt/Achsen"
- [x] Bogen (a): "Drei Punkte, Mittel-u. zwei Endpunkte, Radius:; Uhrzeiger / Gegenuhrzeiger". Three clicks tried
- [x] Bezier/Spline (s): "Bezier Kurve / Spline Kurve, Hilfslinien, 1 / 2 Kontroll Punkt". Tried Bezier 1 point: start, end,
  control; goes on from the end ("zweiten Punkt"); choose the arrow to stop. Spline untried
- [x] Punkt (w): one click each, no options
- [x] Text (z): "Frei plazieren / Paragraph plazieren, Weite, Höhe, Schrift 1, Text lesbar, Text ausgerichtet"; then dialog
  "Text:", click the place; the dialog comes back; Abbruch ends. Paragraph untried
- [x] Bewegen (Shift-m): with an object selected, one click moves it (a30)
- [x] Kopieren (Shift-c): click places a copy, "Definiere den Versatz in Richtung der Kopien."; copy settings dialog untried
- [x] Rotieren (Shift-r): object follows the pointer, click
- [x] Skalieren (Shift-s): "Bewege den Zeiger um das Objekt zu skalieren."; preview follows. (Undo then took it back.)
- [x] Spiegeln (Shift-i): see Fourth round
- [ ] Zerlegen (Shift-x): from help: splits objects into parts (not text, points, dimensions)

## Bearbeiten (a17, a30)
- [x] Widerrufen (cmd-Z); Duplizieren (cmd-D, copy slightly offset); Alles auswählen (cmd-A, round 1; BackSpace deletes)
- [x] Objekt Geometrie: "Rechteck Geometrie": Anfang X/Y, Gegenüber X/Y, Weite, Höhe, Rotation, Umfang, Fläche (qmm), button Attribute
  (one such dialog for each kind of object, resources DITL 609-620)
- [ ] Ausschneiden, Kopieren, Einsetzen, Löschen, Wiederherstellen, Rotieren > Links (cmd-E) / Rechts (cmd-R), Zeige
  Zwischenablage, Objekt Attribute, Objekt Handgriff > fangen (cmd-H) / neu plazieren / Rotationspunkt wechseln (cmd-G),
  Objekt Rotationspunkt > fangen (cmd-T) / neu plazieren / Handgriff wechseln

## Gruppe
- [ ] bilden durch Attribute / Rahmen / Objekte / invertieren, aktuelle Gruppe auflösen (greyed while nothing is grouped)

## Paletten (a17, a30)
- [x] Werkzeuge, Dialog Fenster, Koordinaten (ticked at start); Eingabehilfen, Konstruktionshilfen, Bemaßung open at the screen
  edges, partly under the Mac's Control Strip: drag by the title. Positions were not kept after a restart (we did not save them)
- [ ] Eingabehilfen (snaps; icons and names from help): Frei f, Rotation fang r, X fest x, Y fest y, Kein Fangen n, Schnittpunkt t,
  Schrittweise i (on at start: clicks snap to whole mm), Gitternetz g, Objekt o, Oberfläche/Equation e
- Konstruktion and Eingabehilfen: see Fourth round
- [x] Bemaßung: linear: point 1, point 2, depth, lower text corner; text is filled in ("79.0000"). Angular: 5 clicks (prompts
  "... ersten Punkt", "zweiten Punkt der Bemaßung", "Tiefe der Bemaßung", "untere Ecke des Textes"). Radius: "Finde den Kreis
  oder den Bogen für die Bemaßung", click the circle, click the place ("22.0000 R"); elsewhere: "Es ist kein Kreis oder Bogen
  neben dem ausgesuchten Punkt." (a26, a29). [ ] Nullpunkt (datum), dimension settings
- [x] Attribute (cmd-P): Ebene, Stift, Farbe (pop-up: 256 colours), Dichte, Weite, Typ (trap 2), Z oben, Z unten, Name, Arrow,
  Marker, Template, buttons Object (greyed without selection), Default, Revert. Tried Ebene 2, Stift 3, Farbe 35, Weite 3, Typ 2
- [x] Eingabe (cmd-I), Bibliothek, Schraffur: see Third round (resources also have a line-hatch dialog: Abstand, Versatz, Winkel)
- [ ] Window palette (from Hilfe: Base Window, Window In, Window Out, Full Window, Sketch/Redraw; keys Shift-1..5, k)

## Einstellungen (a18)
- [x] Einheiten (cmd-U): "Linentype Maßst.: 1.00000000", "Koordinaten: Absolut" (Absolut/Relativ/Polar), "Winkeleinheiten:
  Dezimal Grad" (/Grad/Minute/Sekunde/Richtung), "Maßeinheiten: Millimeter" (Inch ... Kilometer, Fuß forms, user defined)
- [x] Ebenen (cmd-L): "Zeige alle Ebenen" ticked
- [x] Dokument ("Zeichnung"): Roll-Grenzen 3 Bildschirme, Schritt Rollen 1/10 Bildschirm, Fenster Rollen 1/2 Bildschirm
- [x] Zeichnungs Optionen: Zeige Markierung, Zeige Vorlage, Zeige Symbol (ticked), Symbol Umriß, Langer Cursor
- [x] Attribute > Farbe: Hintergrund 0, Gitternetz 255, Selektiertes Objekt 14
- [x] Attribute > Arbeits File: File Sicherung VersaCAD Ordner / System Ordner; File Typ Objekte/Symbole/Schraffur; Objekt File
  klein / mittel / groß / Größe
- [x] Attribute > Fenster: "Paletten Position": "Sichern aktuelle Pos." / "Grundeinstellung"
- [x] Pause: stops until a click

## VersaLINK (separate program, English)
- [x] Export: VersaCAD to DXF (cmd-5), IGES (cmd-3), ASCII Text (cmd-1); open drawing, "Transfer to:" name, "Do It"
- [x] Import: DXF to VersaCAD (cmd-6), IGES to VersaCAD (cmd-4): pick the file, give a new drawing name; no message at the end.
  Both results opened in VersaCAD. The DXF one is in inches (a33)
- [ ] ASCII Text to VersaCAD (cmd-2), Options (cmd-O: Drawings/Libraries, Short/Long Form, error file, CR/LF)

## Versacad3D (menus from resources)
- [ ] Ablage: Öffnen (cmd-O), Sichern (cmd-S), Sichern als 2D File, Sichern als EPSF File, Drucken Postscript (cmd-P),
  Beenden. Fenster: Ein/Zwei/Vier Fenster. Einstellungen: Voreinstellungen, Fenster. Kamera: Zoom rein/raus (cmd-1/3),
  Schwenk L/R/U/O (cmd-4/6/2/8), Schritt (cmd-J/L/K/I). Zeichnungs Art: Oberfläche, Drahtmodell, Lichtquelle,
  Perspektive, Isometrie.
- Seen once at a wrong colour depth: it opened an "untitled" window after HOOPS messages ("'Number of colors = 0' is
  not enough for anything", "'Fixed colors' came out too small"). Not retried at 256 colours.

## Also in the package, untouched
Libraries and sample drawings (`Drawings_Libraries`: Library, Office1, Pipe and samples), HyperCAD stacks (Start, Stückliste,
Schedules, Parametric Design, Text to VersaCAD, ...; need HyperCard, which our System 7.5.3 disk does not have), utilities Crunch and fonts.
