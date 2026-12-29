# Malz++Kassner CAD 4.5 Economy: what is explored

## For the writer
**Sources.** The program's help (`release4.hlp`, 1489 topics, one per command, German; extract with `notes/tools/winhlp.py`, copy in `$W/res/help.txt`) is very complete: write from it, check against the program. Menus seen on screen are shorter than the help and the command strings (no BMP or DXF export, no DXF import, no "Sonstiges", no "Bereich drucken", no Ebenen > Verwaltung, no Lotrecht/Parallel move). Where they differ, go by the screen.

**Tried** (to completion): line, rectangle, circle, arc, ellipse, spline, regular polygon, Fläche (line + arc), text, two-point dimension, pen width, screen/output colour, Öffnen, Speichern, Speichern unter, EMF and WMF export, WMF import, reopen after restart, delete, undo/redo, move/copy, rotate, scale by factor, mirror horizontal, select all, cut-out trim, corner trim, fillet, hatching, Shift snap (end point, midpoint), Fangmodi menu, layer choose/hide/Normalzustand, block create + insert rotated, Zoom > Übersicht.

**Only from the help, or open:** pens, scales, other sheet sizes (dialog seen), other dimensions and Maßparameter, point moving, chamfer, Fläche trimmen, geometry lines, libraries (.t4l), EMF/BMP/T4G import, settings dialogs, print (no printer), tour and tutorial.

**Correction (write stage).** All menus and most submenus were opened: the Economy submenus are much shorter than the lists further down, which mix in names from the help (e.g. no Linie > Auf Gerade/Horizontal/Vertikal, no Fläche trimmen union/difference, no Referenz text, no Berechnen). guide.md, section "What Economy lacks" and its tables, has what is on screen. Text box: see how-to.md (font trap).

**How selecting works** (tried): a command asks "Objekte wählen"; a single click on an outline selects and runs at once. Hold Strg to click several; releasing Strg runs the command. Umsch+Q selects everything (F10, the help's key for it, did nothing here). The command stays active for the next selection.

**Traps**
- F4 (help: grid snap on/off) closed the program twice in an earlier session; Shift+F4 asked "Speichern?". Retried in the finish stage with a saved drawing: F4 did nothing visible, program stayed (k2). Cause unknown.
- After "Speichern unter...", Ctrl+S asked "Die Datei ... ist bereits vorhanden." Weiter/Abbruch.
- Block > Einsetzen stays active: a right click did not end it and Strg+clicks kept placing copies; pick another tool (Linie) to leave it. Ctrl+Z did nothing right after that (unclear why).
- Neu after a save did not visibly clear the screen once (i0).
- Coordinate entry (F8 then Return, or click x= in the status line): only x accepted typing, Tab did not reach y (probably Wine). The help documents x/y, dx/dy, w/l, r, l, expressions like `100+30/4` and units like `15cm`.
- Right click cancels/ends a command; with no command running it opens an icon menu ("Grafisches Menü") which then would not close here.
- Hatch by "Objekte" fills the union: a circle inside a rectangle is hatched over. For a hole use "Generierte Fläche" with one reference point beside the outer and one beside the inner contour.
- "Neue Zeichnung" sets the current hatch type back to *Standard.
- In the Fläche box the keyboard goes to the "Richtung" field: click the numbered buttons, don't type the digit.
- Unregistered: "Gesperrte Version" over the drawing; 30-day trial (started 29 Dec 2026), afterwards no saving (says the program's own notice).
- Each first save asks for Titel, Thema, Autor, Kommentar.
- Colours: the line icons in the top bar set the screen colour, the colour squares at the right set the output colour (seen from the saved files).

## Datei (File) — menu seen (shot k5)
Entries: Neu, Öffnen... Strg+O, Speichern Strg+S, Speichern unter..., Zeichnungsliste... C, Import Strg+I >, Export Strg+E >, Drucken... Strg+P, Beenden Alt+F4. The help also lists "Sonstiges" and "Bereich drucken": not in this menu.
- [x] Neu (new): asks "Die Zeichnung ... wurde geändert. Speichern?" Ja/Nein/Abbruch.
- [x] Öffnen... Strg+O: file dialog, path can be typed.
- [x] Speichern Strg+S: first time file dialog "Zeichnung speichern [Strg+S]" (C:\\mkcad4\\zeichnung, namenlos.t4g, type "TVG 4.5 Zeichnungen (*.t4g)", buttons Speichern, Abbrechen, Pfade >, Optionen..., Info..., Hilfe), then details box. Afterwards it saves silently and the * leaves the title (once it did not save while a hatch command was waiting; cause unknown).
- [x] Speichern unter...: file dialog, then the details box (f19).
- [ ] Zeichnungsliste...
- [x] Import (Strg+I): submenu "1 TVG 4.5 (*.T4G), 2 Erweitertes Metafile, 3 Windows Metafile, 4 Windows Bitmap, 5 -Integrieren, 6 -Aktualisieren" (z4). No DXF. WMF: file dialog, then the content is placed at once with its own position (18-hatch-area.wmf gave rectangle, circle, hatch; shot i1). [ ] the other types
- [x] Export (Strg+E): only "1 TVG 4.5 (*.T4G), 2 Erweitertes Metafile (*.EMF), 3 Windows Metafile (*.WMF)" (shot i1); the help's two BMP exports are absent. Choose, select objects (Umsch+Q = all), then the file dialog. WMF then asks 'Soll die Metafile-Datei einen "plazierbaren Dateikopf" erhalten?' Ja/Nein/Abbruch (shot j1): done both ways (870 and 848 bytes). EMF done. [ ] T4G
- [ ] Drucken... Strg+P (no printer: "Druckereinstellungen fehlerhaft."; no printer was set up)
- [x] Beenden Alt+F4

## Bearbeiten (Edit) — seen
- [x] Undo Strg+Z, Redo Strg+A (undid and redid a delete, f2, f3; Rück from the help)
- [ ] Undoinformation löschen, Ausschneiden Strg+X, Kopieren Strg+C, Einfügen Strg+V, Angaben zur Zeichnung..., Befehlsliste... (H)

## Konfiguration — seen
- [x] Blattformate...: box "Format:" list (DIN A4), Orientierung icons (?, upright, landscape), Breite 210,0 [mm], Höhe 297,0 [mm] (s1). Closed with Escape; no other size set.
- [x] Ebenen > only "1 Liste... Umsch+F12, 2 Editieren..., 3 Vorgaben..., 4 Normalzustand, 5 Undo" (f08; NO Verwaltung submenu). Liste: popup "0 *Standard, 1 Bemaßungen, 2 Blöcke, 3 Dokumentation >, 4 Geometrie, 5 Markierungen, 6 Schraffuren, 7 Texte, 8 Zeichnung (ticked), + Editieren..., ? Listenfenster anzeigen" (f09); picking Texte put the next line on that layer. Umsch+F12 did nothing. Editieren: list with sun and printer icons; "Gewählte Ebene": Anzeigen, Ausgeben, Einfrieren, Ignorieren, Abdunkeln; buttons Bildschirm..., Ausgabe..., Selektion..., Aktivieren, Neu..., Name..., Löschen, Ebenenzustand >, In Datei..., OK, Abbruch; tick "Merkmale für Bildschirm und Ausgabe identisch" (f10). Unticking Anzeigen hid the layer (f12); Normalzustand showed it again. [ ] Vorgaben, Neu, Löschen
- [ ] Koordinatensysteme >: Liste (Umsch+F11), Editieren, Ursprung setzen, Anzeigeraster F3, Positionsraster F4 (see trap)
- [ ] Stifte (pens) >: Liste (Umsch+F10), Editieren, Vorgaben, Linienmuster (Umsch+F7)
- [x] Zoom (Z) > popup "1 Ausschnitt A, 2 Übersicht B, 3 Seite S, 4 Originalgröße, 5 Faktor..., 6 Vorherige Ansicht Num ÷, 7 Mitte festlegen Num ×, 8 Zoom verdoppeln Num +, 9 Zoom halbieren Num -". Z then 2 (Übersicht) zoomed to all objects (z3). Num+ sent by the script did nothing. [ ] the others
- [ ] Elemente als Standard sichern; Fenster > (which bars and lists show); Programmstatus...
- [ ] Optionen > Fenster, Allgemein, Pfade, Dateioptionen
- [ ] Einstellung > seen (s2): "1 Bildschirm... Umsch+B, 2 Ausgabe... Umsch+A, 3 Genauigkeit... Umsch+G, 4 Farben... Umsch+X, 5 Zeitformat..., 6 Blockliste..., 7 Tastenbelegung ändern Umsch+T, 8 -anzeigen..., 9 Maustastenfunktion... Umsch+M, 0 Öffnen..., A Speichern als..., B Angaben..."; dialogs not opened; "als Standard sichern"; "speichern beim Beenden"

## Gestalten (modify) — menu seen (shot e2b)
- [ ] Merkmale ändern (J), Text / Attribute editieren (E), Objekte bearbeiten
- [x] Objekte löschen (Entf): select, deleted without asking (f1).
- [x] bewegen / kopieren (W) > only "1 Standard" and "4 Relativ..." (e2c). Standard: select, Bezugspunkt, Zielpunkt moves. Holding Strg while giving the Zielpunkt copies, and each further click while held makes another copy (e2g). [ ] Relativ
- [x] skalieren > "1 Faktoren..., 2 Proportional, 3 Beliebig". Faktoren: select, box with buttons 0,5 0,707.. 1,0 1,414.. 2,0, fields "Horizontaler Faktor", "Vertikaler Faktor", tick "Duplikat"; 0,5 halved the line about its centre (f6, f7). [ ] others
- [x] drehen (D) > "1 Mittelpunkt..., 2 Beliebig". Mittelpunkt: select, box with buttons 0° to 315° in steps of 45°, "Rotation [deg]", "Duplikat"; 45 turned a rectangle anticlockwise about its own centre (e2i, e2j). [ ] Beliebig
- [x] spiegeln > "1 Horizontal, 2 Vertikal, 3 Gerade". Horizontal flips each selected object left-right in place (f8). [ ] others
- [ ] verzerren, ausrichten
- [ ] Einzelnen Punkt bewegen, Punkte bewegen (U), Gruppieren, Reihenfolge

## Zeichnen (draw) — seen
- [x] Linie (L), default tool: start point, end point. Status line shows x, y, dx, dy, l, w.
  [ ] Auf Gerade, Horizontal, Vertikal, Mittelsenkrechte, Lot, Parallele, Parallele numerisch, Winkel zu Linie, Winkelhalbierende, Mittenkreuz, Linienzug, Äquidistante, Zickzacklinie
- [ ] Tangente (G): Objekt-Punkt (also horizontal, vertikal, Endpunkte), Winkel-Objekt, Objekt-Objekt
- [x] Polygon (P) > Rechteck: corner, corner. [ ] Dreieck, Viereck, Parallelogramm, Beliebig
- [x] Regelmäßiges Polygon > Standard: box "Seitenanzahl" (default 3), then "Mittelpunkt", "Radius", "Winkel eingeben" (three inputs). [ ] Auf Kreis, 3 Punkte, Durchmesser, Seitenlänge-Mitte, Innenradius-Mitte
- [x] Kreis (K) > Standard: centre, radius. [ ] Auf Kreis, 3 Punkte, Durchmesser, Inkreis, Konzentrisch, Tangential, Radius-... variants
- [x] Kreisbogen (O) > Standard: centre, radius, start angle, end angle; F2 turns direction, Umsch+F2 changes mode (Ratgeber). [ ] other variants
- [x] Ellipse > Rechtwinklig: centre, then one point giving both half-axes. [ ] Gedreht, Auf Ellipse
- [ ] Ellipsenbogen; Bogenmodus (Umsch+O): Bogen, Sektor, Segment; Freihandlinie; Kurve
- [x] Fläche (filled-area object; drawn as outline only here): start point, then box "Fläche": Linie 1 Endpunkt, 2 Relativpolar...; Bézier-Kurve 3 Beliebige Tangente, 4 Tangentiale Tangente; Kreisbogen 5 3 Punkte, 6 Tangential - Endpunkt, 7 Mitte absolut - Endwinkel, 8 Mitte relativpolar - Bogenwinkel...; 9 Neue Kontur; Ende, Zurück, Abbruch; "Richtung [deg]". Points repeat until right click, which brings the box back; Ende closes the contour with a straight line. 3 Punkte: the arc's end point first, then a point it passes through (k6, k7).
- [x] Spline: points one after another, right click ends.
- [x] Schraffur (R; the key opens a popup at the mouse): "1 Objekte, 2 Generierte Fläche, 3 Schraffurenliste... Umsch+F8, 4 -Editieren..., 5 -Linienfolgen..., 6 Fixpunkt setzen" (h5).
  - Objekte: select closed outlines; their union is hatched at once (h6).
  - Generierte Fläche: select the outlines, then "Bezugspunkt eingeben" near each contour that bounds the area, right click to finish (h19: rectangle with a round hole).
  - Schraffurenliste: popup "0 *Standard, 1 Vollinie 0,25 auf 5mm, 135°, 2 ... 45°, 3 ... 45°+135°, + Editieren..." (h9); 3 gives cross-hatch. Umsch+F8 did nothing here; open it with R then 3. [ ] Editieren, Linienfolgen, Fixpunkt

## Geometrie (construction lines) — seen
- [ ] Geometrie anzeigen F9, einfrieren Umsch+F9, im Hintergrund (ticked); Markierung; Teilung > Strecke/Objekt/Feld; Mehrfachkopie > Markierungen, Rotation, Schrittweise, Strecke, Objekt, Feld
(Geometry lines, tangents, circles, ellipses appear in the strings and help; not in the menu seen.)

## Trimmen — seen (t1)
- [x] Objekt trimmen (T) > 1 Herausschneiden, 2 Aufspalten, 3 Komplett zerlegen, 4 Länge / Radius bis Punkt, 5 ... bis Objekt, 6 Winkel bis Punkt, 7 Winkel bis Objekt, 8 Drehsinn umkehren. Herausschneiden: click the object on the part to lose, then two cut points; clicked outside the two points, both ends went and the middle stayed (t2). [ ] the others
- [x] Ecke trimmen: object 1, object 2; lengthens or cuts both to meet; the clicked side of the crossing line was cut off (t4).
- [x] -runden, Außenbogen > "1 Objekt - Objekt..., 2 Eine Ecke..., 3 Komplett...". Objekt - Objekt: box "Radius: 5,0 [mm]", then the two lines; 10 gave a rounded corner (t6, t7).
- [ ] Ecke fasen > same three entries (t8), -runden, Innenbogen, Objekt wandeln in
- [ ] Fläche trimmen (F): generieren, Vereinigung, Schnitt, Differenz, Konturen kombinieren, Auflösen, Startpunkt (help)

## Beschriften (annotate) — seen
- [x] Text (X) > Standard: box "Text >Standard..." with Schrift, Schrifthöhe [mm] 5,0, Drehwinkel 0,0, Zeichenabstand, Zeilenabstand 1,0, Stauchung 1,0, Neigung, Tabulatorabstand 4,0, Unterstreichen, three alignments; OK, then "Position eingeben". [ ] Rahmen, Referenz, Auflösen
- [x] Bemaßen (M) > Strecke, Punkte: point, point, place of the line; value "99,46". [ ] Strecke/Abstand by object, Radius, Durchmesser, Winkel, Bogenlänge, Koordinaten
- [ ] Maßlinie > Gerade/Gebogen; Maßparameter...; Maßlinie editieren; Maßzahl editieren; Schriften...

## Bibliothek (library) — seen
- [x] Block (Y) > "1 Einsetzen..., 2 Erzeugen (Einsetzpunkt), 3 Erzeugen (Rahmen), 4 Bearbeiten..." (f14). Erzeugen (Einsetzpunkt): select objects (Strg+clicks), give "Bezugspunkt", box with "Block:" name, "Pfad", "Bibliothek: * Interne Blöcke", ticks "Objekte durch Instanzen ersetzen", "Standard-Attribute übernehmen" (on), "Attribute editieren", "Merkmale editieren", "Merkmale auflösen" (on), OK (f16). Einsetzen: box with block list, preview, "Ebene vererben", "Anzeigen" (on), "Lokale Attribute Übernehmen/Editieren", "Skalierung" 1,0, "Rotation" 0,0 [deg] with 0/45/90/180/270 buttons (f17); OK, then each click places one (f20). [ ] Rahmen, Bearbeiten
- [ ] Interne Blöcke aufräumen, Instanzen auflösen, Bibliotheken... (bibliothek\\: DinDraft, DinLQ, Forms, Helvetic, Times .t4l)

## Extra — seen
- [x] Alles wählen (F10 / Umsch+Q; Umsch+Q works, F10 did not) — Extra menu seen (shot ex), entries as below
- [ ] Vorherige Auswahl (F11 / Q), Permanente Auswahl nutzen (F12), Permanente Auswahl > Setzen/Löschen/Invertieren, Bereichsmodus ändern (Umsch+F6)
- [ ] Koordinateneingabe (F8 / Eing; see trap), Punkteingabe zurück (Esc), Parameter ändern (Umsch+Esc / N), Duplikat / Mehrfachlinie (F7), Orthogonalmodus (F5, -Parameter Umsch+F5)
- [x] Fangmodi: "0 Fangen aktiv F6, 1 Mittelpunkt, 2 Quadrant, 3 Kante, 4 Eck-/Endpunkt, 5 Schnittpunkt, 6 Geometrie, 7 Markierung, 8 Sonstiger Punkt, 9 Relativ, A Fangradius..." (digit keys 1-9 shown as shortcuts); ticked at start: 4, 5, 6, 7 (f03). Holding Umschalt while clicking snapped to an end point (f02); after ticking 1, Umschalt+click snapped to a midpoint (f04). Fangradius box: "Fangradius: 10", "Toleranz: 1" (f05). [ ] F6, other modes
- [ ] Steuertasten: Fensterneuaufbau (Leertaste, used), mouse buttons, arrows/Pos1/Ende/Bild scroll, Schritt einstellen

## Hilfe — seen
- [ ] Index der Referenz, Hilfe zum aktiven Befehl (F1), Hilfezeiger (Umsch+F1), Hilfe verwenden, Bestellen & Freischalten (do not use), Wichtige Informationen, Infos über Malz++Kassner CAD

## Outside the menus
- [x] Start boxes: "WICHTIGER HINWEIS!" (this version is rather old), about box (Version 4.52d, 1997-Nov-24, "GESPERRTE VERSION!"), "Willkommen zu CAD 4.5!" (Tour, Tutorial, Referenz, Weiter (Esc), Programm beenden; tick "Zeige diesen Dialog beim Programmstart").
- [ ] "Ratgeber (Hilfe mit F1)" hint window (seen; hints change with the command), floating palette, left toolbar, pen/layer lists, rulers.
- [ ] Converters for older formats (t2g_t3g.exe, t3g_t4g.exe, mpg_t2g.exe ...), mksetup.exe, tour\\, tutorial\\, zeichnung\\ samples.

- Printing: no printer in the Wine prefix and no print service in the box; not set up.

Shots named here are in the work folder, `shots/`.
