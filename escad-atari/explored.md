# ESCAD A.63: what is explored

## For the writer
(Updated after the finish and write stage; guide.md is written. review.md lists tried / help only / open.)
Added in that stage: DXF both ways; all menus of the four bars seen; HOT commands; SETA boxes; MOVE/ROTA/MIRR choice
list; APT of a closed contour (Anfahrbedingungen 2-Nein); PRINT; DIMH with a zero point; batch example.
The unticked boxes below are the old first-pass list; review.md wins over them.

Traps:
- **A drawing with no width or no height hangs LADEN** (one circle, point or text; one horizontal or vertical line;
  an ordinate dimension): busy pointer for ever, only a restart helps. Seen for all 9 such test files, none of the
  15 others. Cause presumably the zoom-to-fit (inferred). Way round: open another drawing first, then HINZULADEN
  (add); LODB-PLUS also hung when the screen was empty. So draw something two-dimensional before saving.
- The file selector keeps the last name: press **Esc** before typing another, or the old file is loaded again.
- Type the name with .MOD (an earlier pass saw a hang without it; that file may also have been a flat one).
- HINZULADEN does not zoom or obviously show the added part: use ZOOM Out.
- Editing order: for ROTA and SCAL click the centre first, then the element. SCAL also scaled the element the centre
  click had hit. MIRR mirrored about y=0 in both tries.
- circ N: N is the DIAMETER (help says radius; ESCAD.KEY "Circ 11.5 = Radius 5.75" agrees with diameter).
- Colour cannot be chosen on a mono screen: "Linienfarbe nicht anwählbar !".
- Style/colour sometimes 0 after a start (nothing visible): SETA-STY-01, SETA-LINECO-01.
- F8 (clear database) is unreliable after a restart; DELE-ALL works.
- Unregistered: "Nicht registrierte Version ! 5 Sekunden Warteschleife." appears now and then and keys are lost.
- Driving: the program can need more than 10 s to start on a busy machine; wait before clicking "Alles klar".

## Second explore pass (29 Dec 2026): how picking and editing work
Facts below are tried unless marked. Shots are in the work folder run/shots; the results are testdata/*.MOD.
- A left click sets a "pic" (cross). The status line under the menu shows "X .. Y .." (y UP) of the last pic, and
  "MASK" while elements are masked. A click near an element's end or a text's anchor snaps to it. The last two pics
  are joined by a dash-dot line: the construction line (Konstruktionslinie).
- [x] MOVE-PIC (VERSCHIEBEN): click the element, type move-pic: box "Gepicte Elemente verschieben", "X-Koor.:",
  "Y-Koor.:" = offsets in mm, **Y up** (file y down): 5,3 moved the circle (20,15)->(25,12) (MOVED.MOD). Esc empties a
  field, Tab goes to the next, Return = OK. The boxes keep the last values.
- [x] ROTA-PIC (ROTIEREN): click the CENTRE first, then the element, type rota-pic: "Rotationswinkel: / Alter Wert /
  Neuer Wert". 90 = anticlockwise on screen (ROTATED.MOD: vertical line turned about (0.19,0)). With one pick only
  nothing happened (tried once).
- [x] SCAL-PIC: same order (centre, element): "Scalierungsfactor". 2 doubled the circle about the first pick, **and also
  the line that the first pick had hit** (SCALED.MOD): pick the centre on empty paper.
- [x] MIRR-PIC: no box. In both tries it mirrored about the X axis (y = 0), whatever the construction line
  (MIRRORED.MOD: vertical line; earlier a circle). Axis choice not understood; the help says nothing.
- [x] HOT-PLUS-PIC: element drawn thick. MOVE-HOT-COPY: box "Heiße Elemente verschieben", copy made at the offset,
  original stays hot; DELE-HOT then deleted the original (HOTCOPY.MOD).
- [x] DELE-PIC: removes the picked element at once. [x] UNDD: brings it back.
- [x] DELE-ALL (ALLES ENTFERNEN / DELETE ALLE): asks "DATA-BASE wirklich löschen ? UNDO nicht möglich !" JADOCH / NÖ.
  JADOCH emptied the drawing; UNDD afterwards brought nothing. The reliable way to start afresh (better than F8).
- [x] MASK-ALL: status "MASK"; DELE-PIC on a masked circle left it. UNMA lifts it.
- [x] CHDB-PIC-STY 02: picked circle became dashed (CIRCDASH.MOD differs from MIXED.MOD in one digit).
- [x] BRAK on a line at its middle: two lines (in EDITED.MOD).
- [x] OFFS (PARALELL ZUM ELEM.): pick the line, then a point on the wanted side, offs: "Offsetlänge eingeben :"; 4 gave a
  dotted help line (style 3) 4 mm off, length 2 x SETA LEN (24 mm here), not the length of the original (EDITED.MOD).
- [x] ORTH (AUSRICHTEN): makes the construction line horizontal (or vertical). [x] LENL (NEUE LÄNGE): "Neue Länge
  eingeben :", old 28.142, new 10, then LINE drew a 10 mm line (EDITED.MOD).
- [x] GETC with a circle picked: pic jumps to its centre ("X 20 Y -15"). GETS/GETE/GETM: help only.
- [x] CHTEX (TEXT Eintrag änd.): pick the text at its start, box "Text eingeben" prefilled; TEXT2.MOD.
  CHTE-SIZ (TEXT Größe ändern): box "Textgröße ändern" (opened only).
- [x] INFO: box "DB-Nr.: 3 / Radius:5 / Zoomfactor: 9.843" for a picked circle.
- [x] Unregistered nag "Nicht registrierte Version ! 5 Sekunden Warteschleife." also pops up after ordinary commands.

## View
- [x] ZOMI (ZOOM IN) enlarges; [x] ZOMO (ZOOM Out) shrinks; [x] ZOMF (FIT); [x] 1:1 DARSTELLUNG: tiny, true size.
- [x] ZOOM Geboxt: choose it, press at one corner (rubber box follows), then **click** the other corner.
- [x] MOVS (MOVE SCREEN): pans by the construction line; after two far-apart pics the drawing went off screen (ZOMF back).
- REDRAW: help only.

## ESCAD menu (file)
- [x] LADEN (load, also F3; lodb): selector "*.MOD laden"
- [ ] HINZULADEN (add a drawing) / HINZULADEN HOT (add as selected)
- [x] SPEICHERN (save, also F4; sadb): selector "*.MOD Speichern", .MOD added
- [ ] MENU CHANGE1 / CHANGE2 / MINI (swap menu bar, F5)
- [ ] DATABASE -RUNDEN (round data, RDAT)  - [ ] ALLES ENTFERNEN (delete all)
- [ ] EDITOR (LTEX, F1)  - [ ] PROGRAMM2 (LDAT, F2; registered only)
- [x] QUIT (save test: "Genau" at the nag)
## ELEMENTE (elements)
- [x] LINIE (line: turns the chain of points into lines; key l)  - [x] KREIS (circle; typed circ 20)
- [x] PUNKTE (point, POIN)  - [x] TEXT (dialog "Text eingeben")
- [ ] HORIZONTAL / VERTICAL help lines  - [x] WINKEL (wink 30: help line both ways, length SETA LEN each)
- [ ] PARALELL ZUM ELEM. (offset, OFFS)
- [ ] SPRINGE ZUM (jump to): ZUM LETZTEN PIC, LÖSCHE LETZTEN PIC (also right click: tried), LÖSCHE ERSTEN PIC,
      UNDO DELETE, STARTPUNKT, MITTELPUNKT, ENDPUNKT, KREISMITTELPUNKT
## CHANGE
- [ ] NEUE LÄNGE (new length)  - [ ] AUSRICHTEN (make horizontal/vertical)
- [ ] VERSCHIEBEN (move) ROTIEREN (rotate) SCALIEREN (scale) SPIEGELN (mirror)
- [ ] DELETE GEPICT/HOT/ALLE (picked/selected/all)  - [ ] MASKIERE GEPICT/HOT/ALL/LETZTE, UNMASK ALLE
- [x] APT-DATEN (dat/NAME): partly, see below
## SCR/TEXT
- [ ] REDRAW, ZOOM IN, ZOOM Out, FIT, ZOOM Geboxt (box), 1:1 DARSTELLUNG, MOVE SCREEN
- [ ] TEXT 1mm  - [x] TEXT Set-Größe (SETA SIZE 2.5)  - [ ] TEXT Größe ändern, TEXT Eintrag änd. (edit text)
- [x] TEXT Hor. / Ver.  - [x] BEMASSUNG Hor. / Ver. (dimension, 3 points; batches/DIM*.BAT)
## CHANGE1 / CHANGE2 / MINI menus (all from the menu files, open)
- [ ] HOT+/HOT- BOXED/GEPICT/ALLE, STYLE, COLOR, DELETE, MASKIERE, VERSCHIEBE, ROTIERE, SCALIERE, COPY
- [ ] CHANGE I: SETA Linienstyle, Linienfarbe, Konst.-Länge, Konst.-Farbe, Hintergrund-, Hotlisten-, Bemassungs-,
      Füllfarbe, Textgröße; GEPICT/ALLE style and colour
- [ ] SWITCH/DIM: FILL On/Off, AXIS On/Off, BEEPER On/Off
- [ ] MOV/ROT and MIRR with +COPY; Befehl testen (TAST: tried via key ;)
- [ ] BATCHES: AUTOEXEC AXIS FILL LINEART1 LOTFAELL START TEST1 TEST2 WINKEL ?; INF LADEN; Datei löschen, Ordner anlegen
## Typed only (help)
- [x] TAST  - [x] /NAME and \NAME batch (\ tried)  - [x] BRAK (key 6 after a mouse point on a circle: two arcs;
  from a batch _xy point it did not break, once)  - [x] INFO (box: "DB-Nr.: 0 / 0 GRAD / Zoomfactor: 6")
- [ ] AGAIN APT/ BEEP CHDB CHTE DFPI DLPI FLOT GET INTS LAPI MESS MOVS ORTH SWAP TG1K TG2K TRIM UNDD UNMA WAIT ZOM
- `_xy,x,y` sets a point in batches (y down). Typed at TAST it set none.
- ESCAD.SYS\ESCAD.KEY lists the keys in ASCII order from "!": ; = TAST, 6 = BRAK, L = line (lower-case l also worked).

## APT export
Pick the sides with one click near the middle of each, in driving order, then dat/NAME. Questions (default first):
"Anfahrbedingungen ?" (approach, 1-Ja), "HEADER ?" (2-Nein), "Abfahrbedingungen ? (ESO-Programm-Ende ?)" (1-Ja),
"DATEI-ENDE ?" (end of file, 1-Ja). Keys 1/2 do nothing; click or Return.
SQUARE, 4 sides picked: no error, but SQUARE4.APT holds only 2 moves. 3 sides (one click lost): "Kontur nicht
geschlossen !" (contour not closed) after HEADER, then the questions go on and SQUARE3.APT is written.
Guess, untested: with approach = Ja some picks serve as approach/exit; try Anfahrbedingungen 2-Nein, or repeat the first side.

## DXF converter (DXF\DXF2MOD.PRG; start.sh dxf)
Only from the save test: MOD->DXF gives AC1006 with 6 LINE entities for 6 lines (its log says 7). DXF->MOD untried.
