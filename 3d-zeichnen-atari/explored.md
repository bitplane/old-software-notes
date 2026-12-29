# 3D-Zeichnen: what was explored (29 December 2026)

## For the writer
Tried: everything in the menus, point entry, the undocumented-in-menu keys, file load/save/merge, positions, views, fills, quit. Only from ZEICHNEN.DOC: P hardcopy
(needs full GFA BASIC), the author's offer of the commented source (disk + 30 DM). The BASIC source was not listed (no lister), so there may be keys we don't know of.
Checked in the write stage (see review.md): NEIN, V2 saved in a .PO, menu click in DREHEN, BE headings, FILE NOT FOUND.
Open: entering points while in V1-V4; H with a negative rise.
Traps, most important first:
1. `0,0,0` ends a polyline, so no point can be at the origin: lines from 0,0,0 vanish (axes drawn from the origin showed nothing).
2. Keys are case-sensitive: L S M Q F need Shift (lower case l s m q f do nothing); r/R, d/D, x/X, y/Y, z/Z differ.
3. No "new"/clear command: remove points one by one with `-` (keys pressed quickly get lost) or restart. LOAD replaces the drawing.
4. H counts entries, the `*` terminator included: after `*`, give one more than the number of points (N=5 after `*` took only 4 of 5 points).
5. Function keys F1-F8 pressed on the keyboard did not change the fill (tried twice); picking from OPTIONS does. V0-V4, LP, SP can't be typed: digits are observer keys and L opens LOAD.
6. A fill in a full-screen view floods the screen if the pointer is outside a closed shape. Fill isn't saved; C wipes it.

## Screen
- [x] Menu bar `3D DATEIEN OPTIONS BEWEGEN DREHEN`; menus drop on hover. (sheet: menus)
- [x] Four areas. Top left, 200 wide: X to the right (0..200), Y down. Top right: Z right (from the left edge), Y down. Bottom right: Z right, X down.
      Bottom left: perspective, may spill over its frame. Middle strip: `x=000 y=000 z=000`; each window also labels its coordinate.
- [x] Left button sets the first coordinate, right button the second (TL: X, Y; TR: Z, Y; BR: Z, X). Values exact to 1 unit; dotted crosshair, small cross in the other views.
- [x] Start state: AL=90 BE=35 GA=0 PH=10 XV=-290 YV=770 ZV=130; steps 30 degrees / 100; view V0; fill black.

## Points
- [x] `+` add point with current x,y,z; `-` remove last entry (also removes on screen); `*` end polyline.
- [x] `H` (lower case h): prompts `ANZAHL (LETZE) PUNKTE : ` (how many last points; "LETZE" sic) then `ERHOEHUNG : ` (rise), Return each. Draws the copy at z+dz and the uprights.
      5 points + 60 gave a box (prism.crd); 2 points + 40 gave a wall (wall.crd).
- [x] Capital `F` (Shift+f) fills the area at the mouse pointer with the chosen fill. Lower case f: nothing.
- [x] Capital or lower case `C` redraws (removes fills).
- [ ] `P` hardcopy: from the doc only; run-only GFA BASRO can't.

## 3D menu
- [x] INFO: alert `LOUIS Vincent / 8 RUE DU BROCHET / F-67300 SCHILTIGHEIM`, button `return`.

## DATEIEN
- [x] `L LOAD`: GEM item selector `\CRD\*.CRD`; type name + Return. Replaces the drawing. Key L (Shift).
- [x] `S SAVE`: same selector. Key S. File gets the typed name.
- [x] `M MERGE`: same selector; adds the file to the drawing (merged.crd). Key M.
- [x] `Q QUIT`: alert `EXIT PROGRAMM` `JA` `NEIN`; JA returns to the desktop (save test). Key Q. NEIN stays.
- [x] `LP L BEOB.POS`: selector `\PO\*.PO`, loads observer position (dedessus.po: top view, screen switched to perspective only). Menu only.
- [x] `SP S BEOB.POS`: saves it. Menu only.
- [x] Source has ` FILE NOT FOUND ! ` / `RETURN!` alerts for load/merge (shown as `FILE NOT FOUND`, `RETURN` for a name that does not exist).

## OPTIONS
- [x] `R DREHEN 30°SCHRITT`, `r DREHEN 5°SCHRITT`, `D BEWEGEN 100 SCHRITT`, `d BEWEGEN 10 SCHRITT`: keys R r D d set the step (checked: r then 2 gave AL 90→95; R then 8 gave 95→65; d then x XV -290→-300; D then X → -200).
- [x] `V0 ALLE` four areas; `V1 PERSPEKTIVE` perspective full screen; `V2 OBEN` full screen parallel view from above: Y right, X up; `V3 SEITE`: Y right, Z down;
      `V4 VORN`: X right, Z down (axes.crd; scales differ between the directions). Observer values stay shown. Menu only.
- [x] `F1 FILL (HELL)` (light), F2..F7, `F8 (SCHWARZ)` (black): eight patterns, light to black; F1 sparse dots. Menu only (see trap 5).

## BEWEGEN (move observer), key = menu letter
- [x] `X + (Beobachter)` `x -` `Y +` `y -` `Z +` `z -`: capital adds, lower case subtracts the step from XV, YV, ZV (all six seen).

## DREHEN (turn), key = menu digit
- [x] `2 AL+(Beob.)` `8 AL-` `4 BE+` `6 BE-` `7 GA+` `9 GA-` `1 PH+` `3 PH-`: all eight seen with step 30 (PH 10→40→10). Menu ("zoom" = PH, from the doc).
- [x] Clicking a menu entry works (`4 BE+`: BE 270 to 300).

## Files
- [x] \CRD\*.CRD and \PO\*.PO in the root of the drive; format in format.md. Supplied: CAVE_*, ETAGE_*, RDC_* (cellar, upper floor, ground floor of a house), 7 positions.
- [x] Our test files: testdata/README.md.
