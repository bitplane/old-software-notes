# GIGA-CAD Plus: explored (four explore agents, 29 December 2026)

## For the writer
**Update, finish stage (29 December 2026, fifth agent)** - this supersedes the lists below where they differ.
- Perspective: Modi A, Return on `X,Y,Z ? 300, 50, 30`, leave, Display: finished wire frame. [x]
- Film: Form, f3, `2` `30` Return, f3 (border dark blue while recording, box not moved), Spezial, C, a, e, `File - Name ?` dreh,
  `Anfangsbild ? 1`, `Endbild ? 24`. Typing `3` gave `34`; frames `fi.dreh 1`..`19`, 8 blocks each, then the disk was full:
  `Diskettenfehler : 67 ,illegal track or sector, 36 ,..` `Noch ein Versuch (j/n) ?`. [x]
- 4x resolution: Spezial, A, `Sind Sie sicher ?` j, `File - Name ?` box4x: `hv.box4x 1`..`4`, 33 blocks each, returns to the
  start menu. [x]
- Spezial is reached with the cross well inside the bar and a short press of fire.
- Makro D: `Makro-Archiv` lists `kasten`, `kasten2`, `1274 Eckpunkte frei`. [x]
- Korrektur B (a part blinks, + next, L delete), C (name, then up-arrow lifts, 4 60 moves), D (`Sind Sie sicher (j/n) ?`,
  j: all gone;. [x]
- Hole: outline, `@`, inner outline, left-arrow (ends the hole, goes to placing), left-arrow. [x]
- Printing with `giga.hardcopy` (printer type MPS 802): A load `box1`, E (1x), `Drucker eingeschaltet (j/n) ?` j; VICE raw printer file got 61308 bytes (`fin/print.raw` in the work folder); the output was not rendered or checked.
- Test drawing `ob.loch` (hole flag 0x80, 3D-Editor face), reloaded after restart. A hidden-line
  Display on the program disk showed that temp data goes to `giga.datas` on the disk in the drive.
- 3D-Editor: up-arrow corners, joystick, fire+up for depth, left-arrow: a tilted face. [x]

**The manual is the book**: Stefan Vilsmeier, *GIGA-CAD Plus auf dem C64/C128*, Markt & Technik 1986 (book with disks).
Scan: https://archive.org/details/giga-cad-plus-auf-dem-c-64-c-128 .
Use it in our own words, marked "(book)". Do not call it a 64'er issue.

**Tried** (four agents): draw, duplicate, move by value, connect into a box; rotation body; save and load objects; **save and load a
picture**; directory, disk command; Form; hidden line, shading, light; cut plane; Zoom B and C; Korrektur A; Makro A and C; Display.
**Menus seen but not (fully) run, so their effect comes from the book:** 3D-Editor drawing, Spezial (high resolution, film =
animation), perspective (prompt seen only), manual zoom, Zentrieren, Korrektur B/C/D, Makro B/D.
**Only from the book, nothing seen:** printing (`giga.hardcopy`), multicolour, holes, matrix F3/F1, variable axis, slide show, converter.

### Order of keys (all tried). ← is the C64 left-arrow key (End in VICE), ↑ the up-arrow key. Joystick = fire and cursor.
A key pressed while the program loads or redraws is lost without a sign: wait until the screen is still.

| Task | Keys, starting at |
|---|---|
| Rectangle | Editor bar: **Flächen** · fire on each corner · **←** · (surface blinks) · **←** to fix it |
| Box from it | after the first **←**: **+** · **4** · `80` **Return** · **\*** · **←** |
| Rotation body | **Flächen** · **R** · fire on the outline points · **←** · `Anzahl der Facetten ?` · `Rotationswinkel ?` · `Randlinien sichtbar ?` · `Makro-Name ?` · **←** |
| Correct one surface | Editor **Korrektur** · **A** (first surface blinks) · **↑** (lift it) · e.g. **6**, `10`, Return · **←** · **←** |
| All as macro | Editor **Makro** · **C** · `Makro-Name ?` `kasten` Return |
| Insert a macro again | **Makro** · **A** · `Makro-Name ?` `kasten` Return · `Neuer Makro-Name ?` `kasten2` Return · place (**6** `120` Return) · **←** |
| Save object | start menu **Disk** · **B** · **a** · name · Return · **←** |
| Load object | start menu **Disk** · **A** · **a** · name · Return · **←** |
| **Save picture** | first **Display**, fire back · **Disk** · **B** · **c** (`c. Grafik`: the picture appears) · **1** (choose screen) · **S** · `Grafik - Name ?` name Return · **←** |
| Load picture | **Disk** · **A** · **d** (`d. Grafik`) · `Grafik : File -Name ?` name Return · **1**/**2** switch screens · **←** |
| Directory / disk command | **Disk** · **D** (Space back) / **Disk** · **C** · command · Return · Space |
| Turn the whole object | start menu **Form** · **2** or **3** · degrees Return · **←** |
| Hidden line / shading | **Modi** · **C** / **D** · **←** · **Display** · fire at `Systemdiskette einlegen !` · wait · fire back |
| Light source | **Modi** · **E** · `X,Y,Z ? 500, 0,-200` · Return |
| Cut plane | **Modi** · **I** · `Tiefe der Schnittebene:` `Y ? 0` · Return (`I. Schnittebene an`) · **←** · **Display** |
| Fill the screen / back | **Zoom** · **B** / **Zoom** · **C** |
| Editor to start menu | **Exit** (loads for a while) |

Still open, most useful first: run a film and a high-resolution picture (Spezial); printing; perspective (answer the prompt
with Return, then Display); manual zoom; 3D-Editor drawing; Randlinien `ja` and 180 degrees; matrix F3/F1.

**Read the OCR with care.** It garbles the C64 keys: `<+>`, `<«>`, `<>` often stand for **<←>** (left-arrow, top left key);
`<t>` stands for **<↑>**; `<*>` shows as `«`, `#`, `=` or nothing. Proven by trying: **← ends a surface** (the OCR prints `<+>`).

Line numbers in the scan's OCR text:
| Lines | Chapter |
|---|---|
| 549-790 | 1.1 screen input, menu bar |
| 794-1110 | 1.2.1 2D surface editor (circle, holes, corner delete, clear) |
| 1112-1783 | 1.2.2 placing the surface in 3D: joystick, typed values, matrix F3/F1, duplicate, connect |
| 1784-2028 | 1.3 3D editor |
| 2029-2338 | 1.4 bodies of rotation |
| 2339-2515 | 1.5 repeated duplicate, 1.6 fractals |
| 2516-2721 | 1.8 macros |
| 2722-2954 | 1.9 Korrektur |
| 2955-3338 | 1.10 disk, 1.11 Exit |
| 3339-3976 | 2.1-2.4 Editor, Form, Disk, Zoom |
| 3977-4599 | 2.5 display modes (hidden line, shading, light, cut plane) |
| 4600-5448 | 2.6 printable picture, 2.7 Spezial (high resolution, films) |
| 5449-6116 | 4 printing, 5 converter, slide show |
| 6117-7507 | 6 worked examples |
| 7508 on | command overview (all keys, page 151 on) |

Traps: **pressing S in the picture screen without first choosing 1 or 2 crashed to BASIC** (seen once; with **1** first it saved); shading (Modi D) switches hidden line on as well; fire on the first
corner does **not** close an outline; press ←. The program ignores keys while it redraws or loads
(a `*` sent then was lost without any sign). The redraw takes many seconds, and the blinking surface is invisible half the time.

Coordinates (from our own file): the program's X is depth (toward the viewer), Y is right, Z is up on screen; the file stores Z
positive downwards. In the 2D editor 1 C64 pixel = 1 unit; grid dots are 10 units apart.

## Start and menu
- [x] Title picture "Giga-CAD Plus Graphic-System, Written in 1986 by Stefan Vilsmeier & Stefan Lippstreu": fire goes on.
- [x] Start menu bar: Editor, Form, Disk, Zoom, Info, Display, Spezial, Modi. Joystick cursor, fire selects. It shows the whole object in front view.
- [x] Info: "Giga-CAD Plus Graphic-System, Version 2.0, Programmed in 1986 by Stefan Vilsmeier & Stefan Lippstreu, (c) 1986 by Markt & Technik".
- [x] **Zoom**: title `Zoom - Menue`: `A. Manuelles Zoomen` (frame by hand), `B. Optimaler Ausschnitt`
      (best fit), `C. Originalgroesse` (original size), `D. Zentrieren` (centre).
  - [x] B: the turned box was redrawn filling the screen. C: back to the old size.
  - [ ] A: the menu closes and a cursor works on the drawing; our joystick holds ran it off screen (it speeds up). Book 2.4:
        fire sets the centre, moving the cursor sizes a blinking frame (fixed proportions), fire zooms (recalculated, not
        enlarged pixels); ↑ moves the frame, L sets the centre again, ← leaves (the OCR prints these as `<t>`, `<e>`).
  - [ ] D (book: also centres in depth; advised before making films).
- [x] **Spezial** menu seen: `A. 4-fache Aufloesung` (4x resolution), `B. 10-fache Aufloesung`,
      `C. Film berechnen` (calculate a film = animation), `D. Rahmen zeichnen aus` (draw frame: off).
- [ ] Spezial A-D not run: book 2.7 only (OCR lines 4600-5448; films use matrices 1-3; `giga.film` / player on disk side 2b).

## Form, Modi, Display (start menu)
- [x] **Form**: the same 12 icons as in the editor appear bottom left over the object. Key **2** asks
      `Drehwinkel ? 90`; typed 30, Return: the box turned about the up axis. Then **3**, 20: tipped about the right axis. **←** leaves.
      The turn changes the object itself (the editor's three views showed the cone turned). Other keys as in the editor (book).
      f5 = choose matrix number, f1/f2/f3 matrices (book).
- [x] **Modi**: menu `Display - Modi`, after a start all `aus`: A. Fluchtpunktdarstellung (perspective),
      B. Zeichnen der Schnittlinien, C. Hidden-Line Modus, D. Schattierungs-Modus, E. Lichtquellen-Koordinaten,
      F. Multicolour-Modus, G. Doppelmodus Hires & Multi, H. Hidden-L. & Schattierung, I. Schnittebene (cut plane).
      A key toggles `aus`/`an`; **←** leaves. Tried: C, D, E. **D also sets C to `an`.**
- [x] E: `Koordinaten der Lichtquelle:` `X,Y,Z ? 500, 0,-200` (default: in front and above; z is positive downwards).
- [x] **Display**: calculates the picture on the full screen without the menu bar. Wireframe mode draws all edges (book). With C or D
      on it first says `Systemdiskette einlegen !`: fire goes on. Box, hidden line:; shaded box and
      cone (dot patterns per face): `../testdata/*-shaded.png`. Fire afterwards returns to the start menu. Not timed (we ran it
      in warp). Book: hidden line writes temporary data to disk, up to 36 free blocks; ← at the
      disk prompt cancels.
- [x] **I, cut plane**: `Tiefe der Schnittebene:` / `Y ? 0` (cursor on the 0;, Return; the menu
      then shows `I. Schnittebene an`. Display with shading drew the box cut open, inner faces
      showing.
- [ ] **A, perspective** (`Fluchtpunktdarstellung`): `Fluchtpunkt-Koordinaten:` / `X,Y,Z ? 300, 50, 30`. We pressed ← there, which only typed a ← into the field; no perspective picture seen.
      Book: X = distance of the viewer, 150 to 500 advised; Y and Z shift the vanishing point, -50 to 50.
- [ ] B (cut lines), F (multicolour), G, H (book 2.5)

## Disk (start menu)
- [x] Menu "Disketten-Operationen": A. Daten laden, B. Daten speichern, C. Diskettenkommando senden, D. Directory anzeigen. Keys a-d.
- [x] B then a (Objekt): "Objekt : File -Name ?"; typed `rect1`, Return: SEQ `ob.rect1` on the disk. A tick marks the chosen line.
- [x] A then a (Objekt): same prompt; after a restart `rect1` loaded and looked the same (`../testdata/ob.rect1-reopened.png`).
- [x] Save submenu: a. Objekt, b. Transformations-Matrize, c. Grafik. Load submenu also has Variable Achse (book).
- [x] C, disk command: prompt `Kommando ? "`; the answer is shown under `Diskettenstatus :`, e.g. `0 ,ok, 0 , 0` for
      `c0:ob.box2=ob.box` (copy), `1 ,files scratched, 1 , 0` for `s0:ob.box2`, `31 ,syntax error, 0 , 0` for a bad one. Space returns to the Disk menu, **←** to the start menu.
- [x] D, directory: the whole listing scrolls up, ends with blocks free; Space returns.
- [x] `box`, `cone` saved, and `box`, `cone`, `rect0` loaded again after a restart (`../testdata/*-reopened.png`).
- [x] **c. Grafik (save picture)**: Display first; then Disk, B, c shows the picture with a light grey frame (book). Press **1**,
      then **S**: screen `Grafik speichern`, `Grafik - Name ?`, `box1`, Return; back to the picture, **←** to the menu.
      Result: PRG `pi.box1`, 33 blocks (format.md). An earlier try pressed **S** without 1 or 2 and got
      `?illegal quantity error in 11888`, `ready.`. Save the object first.
- [x] **Load picture**: Disk, A, d; `Grafik :` `File -Name ?`; `box1`, Return. Keys 1 and 2 switch screens, ← leaves. Loaded after a
      restart (`../testdata/pi.box1-reopened.png`). A missing name gives `Diskettenfehler :` `62 ,file not found, 0 , 0`.
      The load submenu reads `a. Objekt b. Variable Achse c. Transformations-Matrize d. Grafik`, the save submenu
      `a. Objekt b. Transformations-Matrize c. Grafik`.
- [ ] matrix, variable axis; other keys in the picture screen (book: M multicolour, f1-f8 colours, R frame)

## Editor
- [x] Bar: Flächen, 3D-Editor, Korrektur, Form, Makro, Disk, Exit. Views: top left = from the side, top right = from the front,
      bottom right = from above; bottom left = 12 icons.
- [x] Icons (book): columns = axes X, Y (up=Z is the middle column), free axis; rows = rotate, move, stretch. Keys 1 2 3 A / 4 5 6 B / 7 8 9 C.
- [x] Exit: loads for some seconds (blank screen), then the start menu with the object.

### Flächen (2D surface editor,
- [x] Fire fixes a corner; a blinking line runs from the cursor to the first and last corner.
- [x] **<←> ends the surface** and goes to 3D placing. Fire on the first corner does not.
- [x] <L> deletes the last corner and puts the cursor back there.
- [x] <SHIFT><CLR/HOME> clears the drawing to start again.
- [x] <C> circle: asks "Anzahl der Eckpunkte ?", then "Winkel ?" (the circle runs through the last corner with the cursor as centre).
      Tried only with radius 0, so the result is not seen.
- [ ] <@> holes in a surface (book 1.2.1)
- [x] **<R> rotation mode** (book 1.4): a vertical axis line appears through the middle; the left half
      mirrors the outline; the line back to the first corner is still drawn. Points (0 right, 30 up), (30 right, 30 down), (0, 30 down),
      then **←**: screen `Berechnung von Rotationskoerpern` with `Anzahl der Facetten ?` (typed 6), `Rotationswinkel ? 360`,
      `Randlinien sichtbar ? nein` (edge lines in shaded pictures, book), `Makro-Name ?` (typed kegel).
      The cone then blinks in the editor, **←** fixes it. Stored as a macro `KEGEL `.
      Book: the angle is shared by the facets (180 degrees with 6 = half a 12-gon); too many facets gives `Zu wenig Speicherplatz!`;
      with fewer than 2 points ← returns; an arc (C) in the outline gives a sphere.
- [ ] From the book: at most 50 corners per surface; fewer than 3 corners = surface dropped.

### 3D placing of the new surface (book 1.2.2)
- [x] Typed value: key <6> asks "Verschiebungssummand ?", 80 + Return moved the surface 80 units right. So <4> = depth, <5> = up, <6> = right.
      The book's appendix names the axes differently from what one expects; trust this line.
- [x] <←> leaves placing; the surface is fixed.
- [ ] joystick on the icons (rotate 15 / 1.5 degrees, move 20 / 2 units, scale 1.2 / 1.02; from the book)
- [ ] <SHIFT>/<C=> + key (steps without typing), <0> all-axis scale, factor -1 mirrors (book)
- [x] **<+> duplicate, <4> 80, <*> connect** (draw, ←, +, 4, `80`, Return, *, ←): a box of 6 surfaces,
      `../testdata/ob.box.seq`). `+` leaves the first surface and blinks the copy. The prompt `Verschiebungssummand ?` offers 50;
      typing replaces it. **4** with a positive value moves away from the viewer.
- [ ] <SHIFT><*> connect and drop original, <W> repeat, <,> pull out a point,
      <F3> matrix record, <F1> apply matrix, <L> delete surface, macro keys (book; `*` pressed without a `+` before it left only one surface, tried twice)

### Other editor items (book only unless ticked)
- [ ] **3D-Editor**: opened only. The three views fill with a dot grid, each with a small cross cursor.
      Book 1.3: joystick moves the cursor in the front view's plane; fire held + forward/back moves it in depth; **↑** fixes a
      corner (OCR `<t>`), **←** ends; CLR/HOME clears, L deletes the last corner; the joystick speeds up while held.
- [x] **Korrektur**: `Korrektur-Optionen`: `A. Flaeche selektieren` (select a surface),
      `B. Makro selektieren`, `C. Bekanntes Makro anwaehlen` (pick a macro by name), `D. Alles loeschen` (delete all).
  - [x] A: surface 1 vanishes from the views (it blinks); **↑** lifts it into placing; **6** asks `Verschiebungssummand ? 50`,
        typed 10, Return; **←** fixes, **←** leaves. Saved as `ob.box2`.
  - [ ] stepping to the next surface, deleting, B, C, D (book 1.9, OCR lines 2722-2954)
- [x] **Makro**: `Makro-Operationen`: `A. Makro einfuegen` (insert), `B. Makro loeschen` (delete),
      `C. Alles als Makro` (everything as one macro), `D. Makro-Archiv`.
  - [x] C: `Makro-Name ?` `kasten`, Return: back to the menu.
  - [x] A: `Makro-Name ?` `kasten`, then `Neuer Makro-Name ?` `kasten2`; the copy is placed like
        a new surface (6, `120`), ← fixes. Saved as `ob.box4` (`ob.box3`: a copy not moved).
  - [ ] B, D (archive: files `ma.*`, e.g. the sample `ma.stuhl`; book 1.8)
- [ ] Form (in the editor)  - [ ] Disk in the editor (macro, axis, matrix)

## Files on the disks (from directory listings)
- Side 1 (GIGCAD1.D64, "giga cad+ system"): program `giga-cad plus`, overlays `giga.a`-`giga.t`, `hard.a`-`hard.h`; extra programs `giga.movie`, `giga.hardcopy`, `giga.anpassung` (printer set-up), `giga.converter`, `giga.dia`, `giga.film`; `leser-info`; samples `ob.test`, `ob.space shuttle`, `ob.concorde`, `ob.haus`, `ma.stuhl`. 0 blocks free.
- Side 1b: 20 objects `ob.*`. Side 2a: pictures `pi.*`, `hv.*`, `ob.fluegel`, `ob.wuerfel`, slide show. Side 2b: films `fi.*`, `pi.kugel`, `ob.jet`, `ob.star wars`, film player.
- [x] `leser-info` says (German): software for the book; read the manual first; both disks are double-sided; on a C128 only in C64 mode; sides C and D hold demos started with LOAD"G*",8,1; switch off floppy speeders if there is trouble.
- [ ] `giga.anpassung` asks about the printer ("Welchen Drucker haben Sie denn", line spacing codes, graphics control codes); from its text, not run.
- [ ] Hardcopy (book 4.2, OCR lines 5449-6116): `GIGA.HARDCOPY` prints saved pictures to a printer. **Not tried**, no print to file made.
