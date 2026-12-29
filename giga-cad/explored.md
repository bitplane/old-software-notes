# Giga-CAD 1.0 (C64): explored (two explore agents, 29 December 2026)

## For the writer
(Third session, 29 December 2026; `../guide.md` is written. Older `[ ]` marks below are superseded by this list.)
- **Authors:** Stefan Vilsmeier and Stefan Lippstreu, 1986. 64'er Sonderheft 6/86.
- **Sources:** (64'er) the article, copy in `~/work/giga-cad/web/article.txt`; (listing) the uncompiled BASIC.
- **Tried this session** (sheets: Form key 3 (turn about left-right axis); hidden line and shading to
  the end (cube x1.5: about 735 and 826 s C64 with loading; unscaled cube shaded 442 s); `S` in the viewer, pictures
  reloaded after restart; perspective (default 50,300,30) rendered; light prompt (default 0,500,-200); 24-frame wire
  film about Z onto a data disk, played in CAD.MOVIE; hardcopy of a `pi.` picture to a printer file (names over 10
  characters are re-asked); Loeschen A (`+`, `V`, `L`); Makro H, E, B, D; Zeichnen with `↑`; save over an existing
  name (error 63); `5` typed over default `50` moves 50; the guide's worked example, with restart and loading.
- **Film disk left in:** Erstellen gives `Diskettenfehler : 62 ,file not found`.
- **Only from article/listing:** see `review.md`.
- **Traps:** typed values overwrite the default (also `File - Name` in Makro B); the last section below.

## Start
- [x] `LOAD"LOADER",8` / RUN: "Giga-CAD V1.0 loading..." (source), then the main menu; footer "GIGA-CAD SYSTEM".
  Joystick in port 2 moves a cross cursor; fire selects a word in the top bar. No title picture, no Info entry
  (Plus has both).
- [x] The left-arrow key (C64 `←`; host End) backs out of menus, pictures and modes.
- [x] Disk-loading parts show "Systemdiskette einlegen !" and **wait for a key** (Erstellen, Exit, and Darstellen
  with hidden line).
- [ ] The system disk needs at least 25 free blocks (64'er errata). The D64 we have has 0 free; we removed the four
  `listing` files from a copy.

## Main menu: Erstellen, Form, Disk, Zoom, Darstellen, Zusätze, Modi
It shows the whole object from the front (b right, c down). Plus: Editor, Form, Disk, Zoom, Info, Display, Spezial,
Modi.
- [x] **Erstellen** (create; Plus "Editor"): prompt, key, loads the editor (64'er: `←` cancels).
- [x] **Form** (Plus "Form"): the nine transform symbols appear over the lower left of the picture; keys and prompts as
  for a new surface, but the whole object moves (below, "Symbols"). `←` leaves.

### Disk ("Disk - Menue") (Plus: "Disketten-Operationen", which then asks what kind of data)
- [x] **A. Objekt laden** (load object): "Objekt - Name    ?", type the name without `ob.`, Return; loads and returns
  to the main menu with the picture. Replaces the object in memory (64'er). Tried on all files in `../testdata/`
  from a freshly started program: each looked as saved.
- [x] **B. Objekt speichern** (save object): "Objekt - Name    ?", writes SEQ `ob.NAME` with all macros, returns to
  the Disk menu, no message. A name of just `←` cancels (source; tried).
- [ ] **C. Diskettenkommando senden** (send disk command, e.g. `S:OB.NAME`) (64'er; Plus: same)
- [ ] **D. Directory anzeigen** (show directory; any key returns) (64'er; Plus: same)
- [ ] **E. Grafik laden** (load picture `pi.NAME`): viewer with light grey border: `1`/`2` screen, `M` multicolour /
  hi-res, F1/F2 line colour, F7/F8 background, F3-F6 other multicolour colours, `R` thin frame, `S` save, `←` (64'er)
- [ ] **F. Grafik speichern** (save picture): "Grafik - Name", then "Grafik - Bildschirm #" (64'er, source)

### Zoom ("Zoom - Menue")
- [ ] **A. Zoomen des Objekts** (zoom): fire at top left, stretch a frame of fixed proportions, fire at bottom right;
  `L` redoes the first corner; `←` leaves (64'er)
- [ ] **B. Orginalgroesse** (original size; spelled so) (64'er)
- [x] **C. Optimaler Ausschnitt** (best fit): the turned cube was redrawn filling the screen, in the main menu.
- [ ] **D. Betrachten der Grafik** (view the graphic screens; keys as Grafik laden) (64'er)
- [ ] **E. Zentrieren** (centre; undoes zoom; advised before films) (64'er)
  Plus: has a Zoom menu; its entries were not explored.

### Darstellen (render; Plus "Display")
- [x] Wireframe (all modes "aus"): the object alone, full screen, grey, no bar or border; `←` goes back.
- [ ] With hidden line: "Systemdiskette einlegen !", key, the painter (`cad.paint`) is loaded and draws line by line,
  slowly. **Not seen finished** (see "Rendering results"). Shading not tried.

### Modi ("Darstellungs - Modi"; "aus" = off, "an" = on; a letter toggles)
Screens. Settings act at the next Darstellen (perspective also in Form and Zoom); `←` leaves. Plus:
same kind of menu (book ch. 2.5), not explored there.
- [ ] A. Fluchtpunktdarstellung (perspective; asks "Fluchtpunkt-Koordinaten: X,Y,Z", Y = distance) (64'er, source)
- [ ] B. Zeichnen der Schnittlinien (draw intersection lines; pure hidden line only) (64'er)
- [x] C. Hidden-Line Modus: toggles "aus"/"an".
- [x] D. Schattierungs-Modus (shading): switching it on switched C on too (seen). 64 grey patterns, 192 in
  multicolour (64'er).
- [ ] E. Lichtquellen-Koordinaten (light position X,Y,Z) (64'er)
- [ ] F. Multicolour-Modus  - [ ] G. Doppelmodus Hires & Multi (two screens; ignored for 4x/10x)
- [ ] H. Hidden-L. & Schattierung (one on each screen)
- [ ] I. Schnittebene (cut plane parallel to the screen; "Tiefe der Schnittebene: Y", negative = nearer; one dot
  grid step = 10) (64'er)

### Zusätze (headed "Zusaetze"; Plus "Spezial")
- [ ] A. 4-fache Aufloesung: 640x400, asks a name, saves `hv.NAME 1..4` (64'er)
- [ ] B. 10-fache Aufloesung: 1000x640, turned 90 degrees, saves `hz.NAME 1..10` (64'er)
- [x] C. Film erstellen: opens "Film erstellen": A. Drehung des Koerpers (turn the object, asks X, Y or Z),
  B. Drehung um den Koerper (round it: the light turns too; excludes A), C. Drehung der Lichtquelle (turn the light),
  D. Verschieben des Fluchtpunktes (offered 5,15,5), E. Verschieben der Schnittebene (offered 5.5), F. Kippen der
  Z-Achse (tilt the Z axis, offered -30), G. Aendern der Groesse (size, offered 3), H. Berechnung (compute: confirm
  `J`, name; 24 frames `fi.NAME 1..24`; 192 blocks, 384 in double mode; bar at the right), I. Neue Parameter (reset).
  Wording seen; amounts from source/64'er. No film was computed.
- [ ] D. Film ergaenzen (make one more frame; name with its number) (64'er)
- [ ] E. Rahmen zeichen an/aus (frame round large pictures; spelled so)

## Editor (Erstellen): Fläche, Rotation, Form, Makro, Zeichnen, Löschen, Exit
Three views: **top left = from the side** (depth runs horizontally; a smaller a, e.g. -60, shows to the left), **top right = from the front**, **bottom right = from above**; nine symbols bottom left;
(7th picture: turned cube). A double frame round the symbols = a surface or body is active and keys are taken.
The active one blinks (a screenshot in the off phase shows empty views).
Plus: bar is Flächen, 3D-Editor, Korrektur, Form, Makro, Disk, Exit (no Disk menu in this version's editor).

### Fläche (surface; Plus "Flächen")
- [x] 2D screen, dot grid every 10 pixels, cross = origin (screen 160,100). Fire = corner; a line follows. The cursor
  speeds up while held (source: 1 pixel more per step, up to 20).
- [x] `←` ends the outline (no need to fire on the first corner); the surface appears in the views, active. Stored
  without a repeated closing point. Plus: same.
- [x] CLR (Shift+Home) clears the 2D screen. Plus: same.
- [ ] `L` delete last corner; `C` dashed help circle (two fires: centre, point; `C` again removes); `←` with fewer
  than 3 corners leaves (64'er). At most 30 corners (source; Plus: 50). Crossing lines leave holes when shaded (64'er).

### Symbols and keys on a new surface or body (and in Form)
Keys `1`-`9` = the symbols row by row. A key opens a text screen with a prompt and a default; Return accepts it.
| Key | Effect | Prompt | Tried |
|---|---|---|---|
| 1 | turn about the depth axis (in the front view's plane) | "Drehwinkel ? 90" | [x] Form, 25 |
| 2 | turn about the vertical axis | same | [x] Form, 30 |
| 3 | turn about the left-right axis (by elimination) | same | [ ] |
| 4 | move in depth; positive value makes the stored a smaller (side view: left) | "Verschiebungssummand ? 50" | [x] 40, 60 |
| 5 | move up | same | [x] 30, 20 |
| 6 | move right | same | [x] 80, 20 |
| 7, 8, 9 | stretch in depth, up, right (64'er) | "Verzerrungsfaktor ? 1.5" (in one place the source has "Verzerrrungsfaktor") | [ ] |
| 0 | stretch all three by one factor | same | [x] Form, 1.5 |
Turns and size are about the **origin**, not the object's centre (computed from our files, `format.md`). Factor -1
mirrors (64'er). Plus: same layout; 4 = depth, 5 = up, 6 = right there too.
- [ ] Joystick on a chosen symbol (64'er): turn up/down = 15 degrees, right/left = 1.5; move 20 / 2 units; stretch
  1.2 / 1.02. Fire ends it; the special keys below work only when no symbol is inverted.
- [x] `+` duplicate the surface; the copy is active. Move it, then
- [x] `*` join copy and original with side surfaces (square -> cube of 6 surfaces). Surfaces only, not bodies (64'er).
  Plus: `*`, also `Shift+*` (book).
- [x] `←` fixes it (redraw). [ ] `L` delete it; `F1` collect several transforms and redraw once (dark blue frame)
  (64'er).
- Range -3276.8..3276.7; visible about -160..160; going far beyond can crash (64'er).

### Rotation (body of revolution; in Plus it is `R` inside Flächen, book)
- [x] 2D screen with a scale along the bottom. Draw an open line as in Fläche, `←`. Then "Rotationskoerper
  erstellen": "Anzahl der Facetten ?" (4), "Rotationswinkel ? 360", "Verbindungsvorschrift ? 0", "Makro - Name ?". The body appears, active; `←` fixes it.
  On the drawing screen **the axis is horizontal, at screen y = 180** (20 pixels above the bottom); in the views it is
  vertical: left on the drawing = top. A line from (130,100) to (190,180) gave a square pyramid, radius 80, height 60
  (`ob.pyramid`). A line that ends below the axis crosses it (we got a small second tip).
  Facets = corners of the circle per line segment; the body becomes a macro of that name (`PYR` in the file).
- [ ] `+`, `L`, `0`, `F1` on the body (no `*`) (64'er).

### Form (in the editor)
- [ ] Whole object with the same symbols (64'er; the main menu's Form was tried).

### Makro ("MAKRO -Hauptmenue") — menu seen, entries not tried (64'er + source)
- [ ] A.Makro laden (file `ma.NAME`, type without `ma.`; asks a new name if already in memory)
- [ ] B.Makro speichern (macro name, then "File - Name")   - [ ] C.Diskettenkommando senden
- [ ] D.Makros auf Diskette   - [ ] E.Makros im Speicher
- [ ] F.Makro erstellen (clear screen to build one; the word Makro stays inverted)
- [ ] G.Makro einfuegen (place one)   - [ ] H.Alles Erstellte als Makro (all becomes one macro, no undo)
  `←` leaves. At most 63 names (source). Plus: Makro menu with insert, delete, all as macro, archive (book).

### Zeichnen (draw in 3D; Plus "3D-Editor")
- [ ] Cross cursor in all three views; joystick moves in the front view, with fire held in depth. `↑` sets a corner,
  `L` removes it, `+` fixes the surface and starts another, CLR restarts, `C` help circle, `F` switches to Fläche,
  `←` fixes (3+ corners) and leaves (64'er).

### Löschen ("Hauptmenue 'Loeschen'"; Plus "Korrektur")
- [ ] A. Flaechen durchblaettern: `+`/`-` step through surfaces, `L` delete, `V` change connection rule 0-2, `↑`
  re-place in Fläche mode, `F1` collect, `←` (64'er)
- [ ] B. Makros durchblaettern (same per macro)  - [ ] C. Bekanntes Makro loeschen (by name, then `L`)
- [x] D. Alles loeschen: "Sind Sie sicher ?", `j` = yes (first agent).
- [ ] E. Verbindungsvorschrift: rule 0, 1 or 2 for surfaces made from now on (not rotation bodies). 0 buildings, 1
  often good on rotation bodies, 2 spheres (64'er).

### Exit
- [x] "Systemdiskette einlegen !", key, back to the main menu with the object.

## Separate programs on the disk (all from 64'er/source; none started)
- [ ] `cad.movie` ("Movie - Hauptmenue"; reset first, `LOAD "CAD.MOVIE",8`): A Film laden, B Einzelnes Bild laden
  (name with number, position 1-24), C disk command, D directory, E Ablauf zyklisch / vor-/rueckwaerts, F Hires /
  Multicolor, G Farben aendern (64'er advises 6,14,0,15,15 for multicolour), H Film ansehen (joystick left/right =
  slower/faster, up to 24 frames/s)
- [ ] `cad.hardcopy` ("Hardcopy - Hauptmenue"): A Einzelne Grafik laden (`pi.`; rename others `R:PI.NAME=NAME`),
  B 1-fach, C 4-fach, D 10-fach, E Einfache/Doppelte Dichte, F Druckeranpassung (control codes, secondary address;
  stored in `cad.printer.data`; defaults Epson), G disk command, H directory, I Druckerkommando senden, J
  Druckerparameter pruefen. 8-pin printers; separate drivers `cad.hard.mps801` / `mps802`. Errata: the printed
  MPS 802 driver cannot do the single hardcopy (64'er). Printing to a file was **not** tried.
- Limits: 421 surfaces, 1322 points; more are ignored (64'er).

## Traps
- Wait for the prompt, the double frame or the finished redraw: keys pressed while the program is busy do nothing
  useful, and a key still waiting can be taken as the next command.
- "Systemdiskette einlegen !" stays until a key is pressed.
- Saving gives no message. An existing name should not be overwritten (normal Commodore DOS behaviour, not tried);
  `S:OB.NAME` sent as a disk command deletes a file (64'er).
- Loading replaces the object in memory.
- Emulator: quit VICE properly (Alt+Q) after saving, or the file stays unclosed (`*seq`, 0 blocks).

## Open
Makro menu; Zeichnen; Loeschen A-C, E and connection rules 1/2 (none in our files); stretch keys 7-9 and key 3;
joystick transforms; perspective, light, cut plane, multicolour; Grafik save/load; 4x/10x; film player; hardcopy.

## Rendering results
Cube of `ob.cuberot`, Modi C "an", Darstellen: "Systemdiskette einlegen !" stayed until a key was pressed; then
single edges appeared one after another. After about 80 s (warp on for part of it, very busy machine) only part of
the upper edges was drawn. The run was stopped, so
there is no finished hidden-line or shaded picture, no saved `pi.` file and no film. To finish: `restore:turned`,
Modi C (or D), `←`, `tools/draw.sh TAG` (the script answers the prompt and waits; this corrected version has not
been run), then `ky:s` and a name to save the picture from the viewer (64'er).
