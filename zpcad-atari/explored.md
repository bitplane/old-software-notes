# ZPCAD V1.00 ST: what was explored

## For the writer
**Tried (two passes):** typed creation of every object type; ALL eight mouse tools; selection by square and by window, the line filter; group; delete / undelete / NORTHSEA; zoom in, out, full; redraw; remove construction points; all 16 POINT and LINE construction keys; DETAIL creation and transfer; vector copy / inverse copy / move; COPY_ROTATE, COPY_REFLECT; the four dimension functions; KL_WRITE, KL_READ; loading command sets; saving and loading drawings (restart checked).
**Seen but not used:** every sub-menu block (positions below), KOMMANDOHILFE, file selector, plot window definition.
**Third pass (finish + write):** all four ELLARC keys and all seven TRIM functions (testdata/TRIM.ZNG); SHOWALL; open a selected detail on purpose, RMPOINTS inside it, close; HPGL, TEX and C_SOURCE plots of DIM (testdata/DIM?.ZPL), format loading, plot window from two points; the C-- editor (`#` opens, Alternate+H help, Control+X leaves); UNGROUP on a group; DIVIDE with the 2 erased (4 -> 5 points); vector A copy by mouse; layer / pen / type / S1 keys by click; overwrite dialog (UMBENENNEN -> .DUP); EXIT with unsaved changes (warning, default = leave). See review.md for what is left.
**Seen but not used:** KOMMANDOHILFE, hatch / command set / text sub-menu keys (menus seen), transform by fix points.
**Only from help/manual:** plot placement / rotate / autoscale / detail keys; TRMOTHER, TRPLANE, IMOVE; the other selection filters; HINZULADEN, AUSSCHNITT, RS232C, KONFIGURATION; MOVE_* and the other BASIC, TEXT, SHADE commands.

**Traps**
- Angles are radians everywhere (help says "90 Grad (PI / 4)" for TX_SLANT: it means PI/2 = 1.5708).
- Default text height 5 is tiny (drawn as a placeholder below TX_POINT=7 pixels): `TEXTSIZE(60)` first.
- An external function is only found in the current command set: `KL_WRITE` gave `LAUFZEIT FEHLER #074: FUNKTION <KL_WRITE> EXISTIERT NICHT` until `CR_SET=2` (set C).
- The file selector keeps the last name: press Esc before typing, or the new name is appended (gave files like `ALLOBJ.ZNGTY`). Allow 3 s after the form opens.
- SHADE() takes time; keys typed meanwhile can interfere. It hatches the selected boundary; MAKESHADE() instead turns the selected lines themselves into a hatching object.
- Copy and move leave nothing selected; selections are used in the ORDER made (vector: start then end; dimension: see MASS).
- Dialogs take no other input until closed; Return presses the thick button. Errors leave the typed command in the line: Esc clears it.
- After COPY_ROTATE etc. degrees; positive = counter-clockwise. Elsewhere radians.
- Freehand is left only with the right mouse button; zoom and freehand are mouse only.
- BMASS writes the radius instead of the angle.
- External commands need their set current: CR_SET=0 (BASIC), 2 (C), 3 (D).
- Deleted objects stay in the bin until NORTHSEA(), which asks "SOLLEN ALLE IN DEN MÜLLEIMER GEWORFENEN OBJEKTE ENDGÜLTIG GELÖSCHT WERDEN?".
- Attribute variables and the active layer stay set for later objects.

## Sources
- Manual: `doc/manual-zp.txt` (user manual "Referenz Handbuch", 31 Dec 1990, chapters 1-15 + app. A Zeichensätze, B Zeichnungen in TEX), `manual-cr.txt` (command language reference: C--, system functions).
- Built-in help: `doc/buttons.txt` (one block per button: left/right mouse), `WORK/scripts/help.txt` (every command and system variable).
  `WORK` = `~/work/zpcad-atari`; regenerate with `tools/unpack.sh`, `tools/fixtex.py`, `tools/zbs.py`.
- Screen: status line at top (left: current function; middle: what the mouse buttons do, e.g. `|PUNKT|ABBRUCH|`; right: pointer coordinates),
  drawing area, command line at the bottom (`»«`, 120 characters, 20-line history), button panel at the right.
- Every button has a left and a right mouse function and a system function that can be typed (`LINE()`; `Lrc`/`Rrc` = left/right, row r, column c).
- Forms: a button with an underlined letter is Alternate+letter. Double-click on a menu key: help form (`MENÜ HILFE`). HELP key: help on the word at the text cursor.

## Main menu (HAUPT) — buttons.txt blocks 10-38
`[x]` tried, `[ ]` open (description from help).

### Zoom / redraw / detail (row y=24)
- [x] L11 `FULL()` **VOLLBILD ANZEIGEN** = full view, clears the zoom stack — **tried:** back to the full view after zoom (584,24). (s8 h5)
- [x] R11 `SHOWALL()` **ALLE EBENEN ZEIGEN** = full view, shows all layers that hold objects, hides the others — **tried:** not tried. — third pass: tried, works.
- [x] L12 `ZOOM()` **ZOOM IN** = zoom to a rectangle set with the mouse (zoom stack) — **tried:** status `ZOOM IN |ECKPUNKT #1|ABBRUCH|`; two clicks (`ECKPUNKT #2`) show the frame fitted to the screen shape and `|ZOOM|NEU|`: a third left click zooms, right starts again. Mouse only (Insert did nothing). (s8)
- [x] R12 `UNZOOM()` **ZOOM OUT** = back to the previous view — **tried:** right button of the same key returned to the full view. (s8 h4)
- [x] L13 `OPENDETAIL()` **DETAIL ÖFFNEN** = edit the last selected detail as a drawing of its own — **tried:** with no detail selected: `HINWEIS CODE: 0B06`, `ES KONNTE KEIN SELEKTIERTES DETAIL GEFUNDEN WERDEN.`, `WEITER`. Right after the transfer below the screen already showed the inside of the detail (4 definition points, circle enlarged), and this message is what the key said from in there. Opening a selected detail on purpose: not done.
- [x] R13 `CLOSEDETAIL()` **DETAIL SCHLIEßEN** = close it, back to the parent drawing — **tried:** key 616,24 right: back to the parent (s31 y0). A dialog must be closed first (Return).
- [x] L14 `REDRAW()` **NEU ZEICHNEN** = redraw — **tried:** typed; redraws.
- [x] R14 `RMPOINTS()` **KONSTRUKTIONSPUNKTE ENTFERNEN** = delete all construction points, redraw — **tried:** construction points disappear. (s22, s29 v2)

Group checked by mouse: after GROUP, peiling one circle selected every member (s11 k3). Right button of the UNDELETE key asks the NORTHSEA question, buttons `JA` / `NEIN` (s11 k6).

### Selection settings (rows y=56, 72, 88)
- [x] L21 `(SF_WINDOW)` **OBJEKTSELEKTION FENSTER** = select with a window: everything found — **tried:** status `OBJEKTSELEKTION [FENSTER] |SELEKTION|DESELEKTION|`: hold the left button, drag, release; everything inside is selected (dotted). (s9 i1-i3)
- [x] R21 `(SF_WINDOW)` **OBJEKTSELEKTION PEILEN** = select with the aiming square: first object only (Shift+left/right button resizes the square) — **tried:** default. `OBJEKTSELEKTION [PEILEN]`, a square cursor with coordinates at the right; left on an object selects (dotted), right deselects. (s7 g1/g2) Square resizing not tried.
- [ ] L/R22 `(SF_DETAIL)` **DETAILS SELEKTIEREN / NICHT** = details take part in selection or not
- [ ] L/R23 `(SF_POINT)` **PUNKTE SELEKTIEREN / NICHT** = same for points
- [x] L/R24 `(SF_LINE)` **LINIEN SELEKTIEREN / NICHT** = lines — **tried:** RIGHT button = lines not selectable (window over everything then took only the circle), left = selectable again. (s10 j2)
- [ ] L/R31 `(SF_GROUP)` **GRUPPEN SELEKTIEREN / NICHT** = selecting one member takes the whole group
- [ ] L/R32 `(SF_SHADE)` **SCHRAFFUREN SELEKTIEREN / NICHT** = hatchings
- [ ] L/R33 `(SF_ELLARC)` **ELLARCS SELEKTIEREN / NICHT** = circles, ellipses, arcs
- [ ] L/R34 `(SF_TEXT)` **TEXT SELEKTIEREN / NICHT** = texts
- [x] L41 `ALLSELECT()` **ALLES SELEKTIEREN** = select all visible objects (in full view also the lost ones)
- [x] R41 `ALLDESELECT()` **ALLES DESELEKTIEREN** = deselect all

### Group, detail, delete (row y=104)
- [x] L51 (key 584,104) `GROUP()` **OBJEKTGRUPPE BILDEN** = selected objects (not points) become a group
- [x] R51 `UNGROUP()` **OBJEKTGRUPPE AUFLÖSEN** = dissolve — **tried:** clicked with nothing selected: no message, group stayed. Not tried on a selected group. — third pass: tried, works.
- [x] L52 `DETAIL()` **DETAIL ERZEUGUNG** = make a detail on the selected points (at least three) — **tried:** 4 points selected, key 600,104: a detail appears as a box with both diagonals (placeholder). (s29 v1)
- [x] L53 `DELETE()` **SELEKTIERTE OBJEKTE LÖSCHEN** = delete selected (to the bin) — **tried:** key 616,104: selected lines vanished. (s10 j5)
- [x] R53 `ALLDELETE()` **ALLE OBJEKTE LÖSCHEN** = delete all visible
- [x] L54 `UNDELETE()` **GELÖSCHTE OBJEKTE WIEDERHOLEN** = undo a delete, last 5 are kept — **tried:** key 628,104 left: they came back. (s11 k1)
- [x] R54 `NORTHSEA()` **ENDLAGERUNG NORDSEE** = empty the bin for good ("final disposal in the North Sea")

### Forms and sub-menus (rows y=136, 168, 184)
- [ ] 616,136 `` **EIN- / AUSGABE FORMULAR (I/O)** = file form
- [ ] 630,136 `` **BEDIENUNGSANLEITUNG (HELP)** = built-in instructions
- [ ] 584,168 `` **PLOTTERMENÜ** = plot menu
- [ ] 600,168 `` **BILDEBENENMENÜ** = layer menu
- [ ] 616,168 `` **SCHRAFFURMENÜ** = hatch menu
- [ ] 630,168 `` **BEFEHLSSATZMENÜ (EXT CMD)** = command set menu
- [ ] 584,184 `` **KONSTRUKTIONSMENÜ** = construction menu
- [ ] 600,184 `` **LINIENATTRIBUTEMENÜ** = line attribute menu
- [ ] 616,184 `` **TEXTMENÜ** = text menu
- [ ] 630,184 `` **MENÜ AFFINE TRANSFORMATION** = affine transformation menu

## Construction menu (Konstruktionsmenü) — buttons.txt blocks 40-75

### Mouse input (rows y=216, 232): crosshair on a grid; arrows move, Shift x10, Insert/Return = left, ClrHome/Esc = right, HELP shows grid points, RASTER() sets it
- [x] L11 `FREEPOINT()` **Punkt** = point — **tried:** status `PUNKT ERZEUGUNG PER MAUS |PUNKT|ABBRUCH|`; a left click puts a point (+). (s6 p1/p2)
- [x] L12 `FREEPOLYGON()` **Polygon** = connected lines — **tried:** `LINIEN ERZEUGUNG PER MAUS |PUNKT|ABBRUCH|`; after the first point `|PUNKT|NEU|`: every further click adds a segment, right = start a new chain, right again = leave. (s1)
- [x] L13 `FREEBEND()` **Freihand-Kurve** = freehand curve (stored as lines) — **tried:** `FREIHAND KURVE PER MAUS |MALEN|ABBRUCH|`; the pointer is a free +, hold the left button and move: short straight segments follow the pointer (no grid snap). Right button leaves; Esc/arrow keys did not move or leave it. (s5 f1)
- [x] L14 `FREECIRCLE()` **Kreis** = circle — **tried:** `KREIS ERZEUGUNG PER MAUS |MITTELPUNKT|ABBRUCH|`, then `|RADIUS|NEU|` with a dotted rubber-band circle; second click makes the circle. (s3 c1/c2)
- [x] L21 `FREECPOLYGON()` **Geschlossenes Polygon** = closed polygon — **tried:** `POLYGON (GESCHLOSSEN) PER MAUS |PUNKT|ABBRUCH|` / `|PUNKT|NEU|`; three points then right gave a closed triangle. (s6 b1/p1)
- [x] L22 `FREERECTANGLE()` **Rechteck** = rectangle — **tried:** `RECHTECK ERZEUGUNG PER MAUS |PUNKT|ABBRUCH|`, then `|PUNKT|NEU|`; two opposite corners give four lines. (s3 r1/r2)
- [x] L23 `FREEBEAMS()` **Strahlen** = rays — **tried:** `STRAHLEN ERZEUGUNG PER MAUS |PUNKT|ABBRUCH|/|NEU|`; first click = origin, each further click a line from the origin; right = new origin. (s6 a2)
- [x] L24 `FREEELLIPSE()` **Ellipse** = ellipse — **tried:** `ELLIPSEN ERZEUGUNG PER MAUS |MITTELPUNKT|ABBRUCH|`, then `|RADII|NEU|`: the second point's x and y distance are the two radii (axis-parallel only). Trap: a second point level with the centre gives a flat ellipse that looks like a line. (s3 e1-e3)

**Crosshair mode, tried:** full-screen crosshair snapping to a grid of 30 units; the status line shows the coordinates at the right. Keys: arrows = one grid step, Shift+arrows = 10 steps (a jump that would leave the drawing area is ignored), **Insert** = left button, **Esc** = right button (the manual also gives Return and ClrHome; Return did nothing here). **Help** draws the grid points (they stay until the next redraw); pressing Help also opens `KOMMANDOHILFE` once the mouse function has ended.
Screen pixels (640x400) of the eight keys: row y=216: 584, 600, 616, 628; row y=232: the same.

### POINT (rows y=264, 280), from selected objects
Columns x = 584, 600, 616, 628 for all construction rows. Select the inputs with the mouse first, then click the key; all 16 POINT/LINE keys below worked this way.
- [x] L41 `CENTERPOINT()` **Mittelpunkt** = centre of the last selected arc/ellipse — **tried:** point at the ellipse centre. (s21)
- [x] L42 `FOCUSPOINTS()` **Brennpunkte** = foci — **tried:** two points at the foci. (s21)
- [x] L43 `TANGENTPOINTS()` **Tangentialpunkte** = tangent points from a point to an ellipse — **tried:** selected point, then ellipse: two tangent points on the ellipse. (s21)
- [x] L44 `DIVIDE(N)` **Strecke in N Teile teilen** = divide between two points into N (form asks N) — **tried:** dialog `TEILEN DURCH: »2«` `TEILEN` / `ABBRUCH`; typing 4 APPENDED to the 2 and made 24 parts (erase first). (s21)
- [x] L51 `PERPPOINT()` **Lotfußpunkt** = foot of the perpendicular point -> line — **tried:** foot point on the line. (s21)
- [x] L52 `LL_POINT()` **Schnittpunkt Linie/Linie** = intersection of two lines — **tried:** intersection point. (s21)
- [x] L53 `LE_POINTS()` **Schnittpunkte Linie/Ellarc** = line with arc — **tried:** intersection with the circle (one seen in the picture). (s21)
- [x] L54 `EE_POINT()` **Schnittpunkt Ellarc/Ellarc** = two arcs; also select a point near the wanted one — **tried:** the intersection nearest the selected point. (s21)

### LINE (rows y=312, 328)
- [x] L71 `PAIRLINES()` **paarweise verbinden** = selected points joined in pairs — **tried:** 4 points (ALLSELECT): two separate lines. (s21)
- [x] L72 `POLYGON()` **alle verbinden** = all selected points joined — **tried:** 3 points: open two-segment line. (s21)
- [x] L73 `CPOLYGON()` **geschlossenes Polygon** = joined in selection order and closed — **tried:** closed triangle. (s21)
- [x] L74 `RECTANGLE()` **Rechteck aus 2 Punkten** = axis-parallel rectangle — **tried:** axis-parallel rectangle from 2 points. (s21)
- [x] L81 `PERPLINE()` **Lot** = perpendicular from point to line — **tried:** line from the point down to the line. (s21)
- [x] L82 `TANGENTLINES()` **Tangenten** = tangents from point to ellipse — **tried:** two tangents from the point to the circle. (s21)
- [x] L83 `PARALLEL()` **Parallele** = parallel to line through point — **tried:** parallel line through the point, same length. (s21)
- [x] L84 `TRECTANGLE()` **Parallele + Rechteck** = parallel plus two lines, making a rectangle — **tried:** rectangle with one side on the line, the opposite through the point. (s21)

### ELLARC (row y=360)
- [x] LA1 `CR_CIRCLE()` **Kreis Mittelpunkt/Punkt** = circle from centre and point — third pass: tried, works.
- [x] LA2 `PPP_CIRCLE()` **Kreis durch 3 Punkte** = circle through three points — third pass: tried, works.
- [x] LA3 `CC_ELLIPSE()` **Ellipse aus konjugierten Radien** = ellipse: centre + two conjugate radius points — third pass: tried, works.
- [x] LA4 `BBP_ELLIPSE()` **Ellipse aus Brennpunkten** = ellipse: two foci + a point — third pass: tried, works.

### TRIM (row y=392)
- [x] LC1 `LINETRIM()` **Linie trimmen** = split or lengthen the first line at the second — third pass: tried, works.
- [x] RC1 `LPOINTMOVE()` **Endpunkt verlegen** = move a line end point — third pass: tried, works.
- [x] LC2 `XLINETRIM()` **zwei Linien trimmen** = trim two lines to each other — third pass: tried, works.
- [x] LC3 `ELLARCTRIM()` **Ellipse -> Ausschnitt / voll** = two points + ellipse -> arc; arc alone -> full — third pass: tried, works.
- [x] RC3 `LELLARCTRIM()` **dto. mit Linien** = also draws the two radii — third pass: tried, works.
- [x] LC4 `XELLARCTRIM()` **Ellipse aufteilen** = split at the rays through several points (counter-clockwise) — third pass: tried, works.
- [x] RC4 `LXELLARCTRIM()` **dto. mit Linien** = with radii — third pass: tried, works.

## Sub-menus: seen open (s0 `sheet-menus.png`), key positions in screen pixels
- [x] Panel keys: y=168 PLOT 584, layers 600, hatch 616, EXT CMD 630; y=184 construction 584, attributes 600, text 616, affine 630. Each opens its block below the panel.
- Plot: window key (616,216), 3x3 arrow keys for placing on the paper, rotate (616,280), scale field `1.000000`, autoscale, detail placeholder (632,360), format form (616,392).
- Layers: four columns of numbers 01-10 / 11-20 (y=216..360) and hatch layers S1-S4 (y=376,392); left pair = 01-10, right pair = 11-20. 20 numbered layers on screen plus S1-S4.
- Hatch: hatch key (600,264), distance field `20.00000`, angle field `45.00000` (degrees on screen; SH_ANGLE is radians), S1-S4.
- Command sets: `BEFEHLS-SATZ` A `BASIC.` B `TEXT.Z` C D E `------`.
- Attributes: `PEN` 1-8 (y=232,248), `TYP` 1-8 (y=280,296), three justification keys (y=328), `GET SET SEL` draw (y=360), plot format forms (584,392). The screen counts from 1, the variables from 0.
- Text: height `5.000000`, width `5.000000`, slant `90.00000` (degrees), fonts A ISON(ORM), B ROMA(N), C GOTH(IC), D MATH, E GREE(K), each with a placeholder toggle.
- Affine: transfer to detail (600,216), to layer (616,216), COPY (600,344), MOVE (628,344), fix points A B C (y=376), vectors A B C (y=392).
The panel switched to the layer block by itself after KL_WRITE/KL_READ: check which block is shown before clicking a fixed position.

## Line attribute menu (Attribute) — buttons.txt blocks 76-95
- [ ] LA1 `LAGET()` **Attribute holen** = take the current attributes from an object
- [ ] LA2 `LASET()` **Attribute setzen** = give the selected objects the current attributes
- [ ] LA3 `LASELECT()` **nach Attributen selektieren** = select by attributes
- [ ] RA3 `LADESELECT()` **nach Attributen deselektieren** = deselect by attributes
- [ ] LA4 `LADRAW()` **nach Attributen zeichnen** = draw only matching objects
- [ ] RA4 `LAUNDRAW()` **alle anderen zeichnen** = draw the others
- [ ] keys `LA_PEN, LA_TYP, LA_JUST` **STIFTINDEX 0-7, LINIENTYPINDEX 0-7, JUSTIERUNG -1/0/1** = pen, line type, justification (left/bottom/inside, centre, right/top/outside)
- [ ] keys `LA_SWPEN, LA_SWTYP, LA_SWJUST` **Schalter** = switches: which attributes count (left on, right off)
- [ ] keys `` **PLOTFORMAT Formulare** = pen / line type forms of the plot format

## Affine transformation menu — buttons.txt blocks 96-132
- [x] L12 `TRDETAIL()` **Objekttransfer zum Detail** = move selected objects into the detail — **tried:** affine key 600,216 with circle + detail selected: the circle left the parent drawing and is inside the detail (s29 v4, s31 y0).
- [ ] R12 `TRMOTHER()` **Objekttransfer zur Mutter** = move them to the parent
- [ ] L13 `TRPLANE()` **Ebenentransfer** = selected objects to the active layer
- [x] L92 `COPY()` **Duplizieren** = copy by vectors (A, B, C) — **tried:** vector A = (+300,0): circle duplicated 300 to the right. Afterwards NOTHING is selected (a second COPY/ICOPY silently does nothing until you select again). (s12, s20)
- [x] R92 `ICOPY()` **invers duplizieren** = with inverted vectors — **tried:** with the circle selected: duplicate at -300. (s20 x2)
- [x] L94 `MOVE()` **Verschieben/Abbilden** = transform by fix points / vectors — **tried:** selected circle moved +300 (s20 x1).
- [ ] R94 `IMOVE()` **invers** = inverted
- [x] LBn `FIXPOINT(n)` **Fixpunkt A/B/C** = last selected point is fix point n (right: remove, RMFIXPOINT) — **tried:** one selected point, key B: star marked `B`; right button removes. (s12 t6) No transform by fix point buttons tried.
- [x] LCn `VECTOR(n)` **Vektor A/B/C** = vector n from the two last selected points (right: remove, RMVECTOR) — **tried:** select start point, then end point, key A (600,392): dashed arrow marked `A`; right button removes it (s12 t1/t5).

Typed, set A (BASIC.ZBS, `CR_SET=0`), select objects first, the specification last: `COPY_ROTATE(90)` with one selected point = copy turned 90 degrees COUNTER-CLOCKWISE (degrees, unlike the radians elsewhere); `COPY_REFLECT()` with two selected points = mirrored copy. (s20 x3/x4) With nothing selected for the point: `ES KONNTE KEIN SELEKTIERTER PUNKT GEFUNDEN WERDEN.` `CODE: 0B01`.

## Plot menu — buttons.txt blocks 133-162
- [ ] top `` **Plotfenster definieren** = left: plot window from two selected/entered points; right: show it (needed before a plot file can be written)
- [ ] pos `` **Plotfenster auf dem Papier positionieren** = left/right/top/bottom/centre/corners (PL_HORJUST, PL_VERJUST)
- [ ] rot `PL_ROT` **Papier um 90 Grad drehen** = rotate paper (right: normal)
- [ ] auto `PL_SCALE` **Autoscale** = ignore PL_SCALE (right: off)
- [ ] det `PL_HIDEDETAIL` **Details in Ersatzdarstellung** = details as placeholders (right: opened before plotting)
- [ ] form `` **Plotterformat Formular** = edit the plotter format

## Layer menu (Bildebenen) — blocks 163-170; 24 layers 0-23
- [ ] keys `HIDEPLANE(n) / SHOWPLANE(n)` **Ebene sichtbar** = per layer: visible on/off
- [ ] keys `ACTIVATEPLANE(n)` **Ebene aktiv** = active layer for new objects (0-23)
- [ ] var `PS_REDRAW` **Neuzeichnen nach Umschalten** = redraw after switching

## Hatch menu (Schraffur) — blocks 168-185
- [ ] key `SHADE()` **Schraffur erzeugen** = L42 by help: hatch the selected boundary (MAKESHADE() instead turns selected lines into hatching)
- [ ] S1-S4 `SHPLANE(n)` **Schraffurebenen S1-S4** = activate a hatch layer (right: all off)
- [ ] var `SH_DIST, SH_ANGLE, SH_EPSILON` **Abstand, Winkel, Lücke** = distance (5.0), angle (rad, 0.785), largest gap (0.01)

## Command set menu (Befehlssatz) — blocks 186-194
- [ ] A-E `CR_SET 0-4` **Befehlssatz A..E aktuell** = choose the current command set

## Text menu — blocks 195-211
- [ ] A-E `TX_SET 0-4` **Zeichensatz A..E** = current font; sets TX_HEIGHT, TX_WIDTH etc.
- [ ] A-E `TEXTERSATZ(set,on)` **Ersatzdarstellung** = texts of a font drawn as placeholder (left) or fully (right)

## I/O form (`EIN- / AUSGABE`)
Rows: ZEICHNUNG (`ZPCAD.ZNG\`), BEFEHLSSATZ A-E (`ZPCAD.ZBS\`, A = BASIC.ZBS, B = TEXT.ZBS), ZEICHENSATZ A-E (`ZPCAD.ZCS\`: ISONORM, ROMAN, GOTHIC, MATH, GREEK),
PLOTTER DATEN (`.ZPL`), PLOTTER FORMAT (`.ZPF`, default HPGL_FA3), KONFIGURATION (`C:\zpcad\ZPCONFIG.ZCF`).
- [x] LADEN = load. The buttons at the right depend on the selected row, and the form REMEMBERS the last row. Command set rows: `LADEN, SPEICHERN, SPEICHERN ALS, ENTFERNEN` (ENTFERNEN, at the place where drawings have SPEICHERN ALS, unloads the set without asking). Plotter data row: `AUX:, PRN:, SPEICHERN, SPEICHERN ALS`. Form row y: ZEICHNUNG 112, sets A-E 128..192, fonts 208..272, PLOTTER DATEN 288, PLOTTER FORMAT 304, KONFIGURATION 320.
  File selector: `DATEIAUSWAHL FÜR BEFEHLSSATZ`, `PFAD:`, `DATEINAME:`, drives `A:\ B:\ C:\`, filters `*.* *.ZPL *.ZNG *.ZPF *.ZBS *.ZCF *.ZCS *.TXT`, `ABBRUCH`, `LADEN`/`SICHERN`. (s17, s31)
- [ ] HINZULADEN = merge into the current drawing
- [ ] SPEICHERN = save
- [x] SPEICHERN ALS = save as
- [ ] AUSSCHNITT = save / load part
- [ ] RS232C PARAMETER
- [x] ENDE = close (default button)

## External commands (command sets, typed at the command line; only A and B loaded at start)
- [ ] BASIC.ZBS: ANGLE_DIVIDE ARROW CC_TANGENT CHOPELLARC CHOPLINE COPY_REFLECT COPY_ROTATE COPY_TRANSLATE CUTOFF KURVE MARKER PMARKER MOVE_REFLECT MOVE_ROTATE MOVE_TRANSLATE N_ECK ROUNDOFF SYSCHARSET TANGENT WHAT WHATATTR WHATDETAIL WHATELLARC WHATLINE WHATPOINT WHATSHADE WHATTEXT
- [ ] TEXT.ZBS: BOXTEXT CHARSET CTEXT FRAME PTEXT REFPOINT REFPOINTS
- [x] MASS.ZBS (dimensioning), loaded into slot D, `CR_SET=3`, `TEXTSIZE(30)`; select POINTs, type `NAME(scale, decimals)`; result = ordinary lines, arc and text, grouped (no dimension object); drawing takes some seconds. Help texts in `doc/mass.zbs.txt`. (s22, `testdata/DIM.*`)
  - `MASS(1.0,2)` two points 400 apart: arrows and `400.00`
  - `SMASS(1.0,0)` two points 60 apart: outside arrows and `60`
  - `RMASS(1.0,1)` centre then rim point: radius arrow and `150.0`
  - `BMASS(1.0,n)` centre, arc start, point on second leg (`BEMASSUNG FÜR WINKEL`): the arc is right, but the TEXT IS THE ARC RADIUS (`200.0` for a 59.5 degree angle, `200.000` for 90 degrees), not the angle. Seen twice.
- [ ] SHADE.ZBS: CROSSSHADE MAKELINES MAKEPOINTS SCHRAFFUR
- [x] KLARTEXT.ZBS (KL_WRITE and KL_READ tried; KL_READ("DIM.TXT") rebuilt the drawing; both are SLOW, tens of seconds for 27 objects, and the status line shows `|WEITER|ABBRUCH|` while reading; wait before the next click): KL_WRITE(path) writes a human readable ASCII dump of the drawing, KL_READ reads it back
- [ ] CHARSET.ZBS: PREPARE WRITECHAR (making fonts)
Their help texts are inside the `.zbs` files (`doc/*.zbs.txt`, made by `tools/zbs.py`).

## Other
- [x] `KOMMANDOHILFE` form (HELP key, tried by accident): list of names, field `Auswahl:`, buttons `SYSTEMVARIABLEN`, `SYSTEMFUNKTIONEN`, `A..E BEFEHLSSATZ`, `ENDE`, `HILFE`; an unknown word gives `SYSTEMFUNKTION ALLDELETE() EXISTIERT NICHT!` with `WEITER`. (s5 f2)
- [x] C-- development environment: `#` Return opens the editor (status <ENTWICKLUNGSUMGEBUNG>, set A, BASIC.ZBS); Alternate+H = `C&R SYSTEM HILFE`; Control+X leaves. (c1-c3)
- [ ] `EXIT` Return leaves the program (tried in the save test)
- [ ] Keyboard: arrows/Insert/ClrHome/Help/Undo, command history
- [x] Creation by typing: POINT LINE RECTANGLE CIRCLE CIRCLEARC ELLIPSE ELLARC (all appeared as expected)
- [x] TEXT, TEXTSIZE
- [ ] RASTER, SETAREA

