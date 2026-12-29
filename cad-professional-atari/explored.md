# CAD project 1.3 demo: what has been explored

## For the writer
Written up in `../guide.md`; status of every claim in `review.md`. The checklist below is current. Screenshot names (sNN, gNN) are
contact sheets in the work folder's `run/`.
- Dimensions gave no number (two sessions). Text goes where typed only in the normal view. Sheet preset is `Hoch`; a file opens only
  on its own sheet. Library window and TASCHE/NUT end the program. The file manager (and any other tool) ends a waiting mode.
- Four drawing areas work: `SCHIRMORT:` square, new name, `ÖFFNEN:`; with two open, `Print` and shape windows first show a
  four-square pointer to pick the area. A line dragged into the lower right area was not saved to a file.
- `Print`: pick area, then "Angewählte Funktion ist nicht in der DEMO implementiert."; Hatari's printer file stayed absent.

## 1,500 objects
Not reached. README.DOC: "Die maximale Anzahl der Objekte ist auf 1500 beschränkt!". No attempt to get round it.

## Top row (drawing, selection, view, order, groups)

- [ ] **T0** (8,9) `Rel 1.3` icon: no help window
- [x] **T1** (31,9) `~0` INFO — tried: the start screen `CAD project INFO` shows `selektierte Elemente:`, `Gruppen:`, `Speicherbedarf: ... KB`.
- [x] **T2** (57,9) `~1` MARKER — tried: LMT, click: marker shown as a ring; not saved (MARKER1).
- [x] **T3** (78,9) `~2` PUNKT — tried: RMT: dialog `PUNKT / MARKER`, `Setzen an X:` `Y:`, `O.K.` `CANCEL` (POINT1). LMT click not tried.
- [x] **T4** (100,9) `~3` GERADE — tried: RMT: dialog `GERADE` (`Startpunkt X/Y`, `Eingabe:Endpunkt` with `Endpunkt X/Y`, or `Eingabe:Länge,Winkel` with `Länge`, `Winkel ... Grad`), fields prefilled from the last object (LINE1, LINE2). LMT drag draws a line (save test).
- [x] **T5** (123,9) `~4` POLGONZUG — tried: LMT clicks, RMT sets the last point (POLY1). Stays open.
- [x] **T6** (145,9) `~5` AUTO-FREIHANDLINIE — tried: LMT clicks, RMT last point: a smooth curve through them (AUTO1).
- [x] **T7** (167,9) `~6` FREIHANDLINIE — tried: drag with the left button: freehand line (FREE1). RMT smoothing dialog open.
- [x] **T8** (189,9) `~7` KREIS/BOGEN/SEKTOR — tried: RMT: dialog `KREIS-BOGEN-SEKTOR`: `Zentrum X/Y`, `Durchmesser:`, `Startwinkel: 0.0`, `Endwinkel: 360.0 Grad (abs.)`, `Radiusstrahlen:` button `JA` (CIRCLE1, ARC1). LMT/RMT dragging in the drawing open.
- [x] **T9** (211,9) `~8` KREISBOGEN DURCH 3 PUNKTE — tried: RMT: dialog `KREISBOGEN durch 3 Punkte`, "Es folgen die Übergaben der 3 bestimmenden Koordinatenpaare:"; the field order is P1X P2X P3X P1Y P2Y P3Y. Collinear points: "Kreisbestimmung nicht Sinnvoll" `CANCEL`. Our result was a full circle (ARC3; seen once, retry). LMT open.
- [x] **T10** (233,9) `~9` TASCHE / NUT — tried: window `TASCHE NUT` (1.Zentrum, Radius R; `NUT`: 2.Zentrum; `TASCHE`: LÄNGE X/Y). NUT 50/60, R 10, 100/60 and TASCHE 60/60, R 5, 60 x 40: both `O.K.` gave EmuTOS "Panic: Address Error ... text+00016d96"; once the window click raised "Fehler: 16". (s54, g11, g13, g14)
- [x] **T11** (255,9) `~10` N-ECK — tried: RMT: dialog `N-ECK regelmässig`: `Eckenzahl:` 6, `Zentrum X/Y`, `Durchmesser Hüllkreis:`, `Startecke liegt auf: 0.0 Grad (abs.)` (NGON6). LMT open.
- [x] **T12** (277,9) `~11` ABGERUNDETES RECHTECK — tried: LMT drag (ROUND1). RMT dialog open.
- [x] **T13** (299,9) `~12` RECHTECK — tried: RMT: dialog `RECHTECK`: `Startpunkt X/Y`, `Eingabe:Endpunkt` or `Eingabe:Länge,Breite` (RECT1). LMT drag open.
- [ ] **T14** (321,9) `~13` VERRUNDEN / FACETTIEREN — tried: RMT: window `FASE-RUNDUNG` (`FACETTIEREN`: `Größere Fasenbreite:` 30.000, `abs.Winkellage:` 0.0; `VERRUNDEN`: `Rund.Radius:` 20.000; "Konturpunkt mit nächstem MAUSCLICK bestimmen."). No corner was changed: open. (g10 i3)
- [x] **T15** (342,9) `~14` KOPIEREN — tried: LMT with a rectangle selected: INFO then shows 2 selected elements (the copy lies on the original). Once, straight after a pointer-mode move, the program froze with the icon black. (g10 i1, g6 d2)
- [x] **T16** (364,9) `~15` ALLES SELEKTIEREN — tried: LMT: everything selected (frame with 8 handles).
- [ ] **T17** (386,9) `~16` ALLES SELEKTIEREN AUSSER
- [x] **T18** (408,9) `~17` VERGRÖSSERTE(VERKLEINERTE*) DARSTELLUNG — tried: LMT: one step larger about the screen centre; RMT: full-screen overview with a hand, a dragged frame is zoomed to. (s26 m2, s28 n0 n1)
- [x] **T19** (430,9) `~18` VERGRÖSSERTE(VERKLEINERTE*) DARSTELLUNG — tried: LMT: one step smaller; at the normal overview it changed nothing. (s26 m3 m4)
- [x] **T20** (452,9) `~19` GESPEICHERTER SCHIRMAUSSCHNITT — tried: RMT: "Soll diese Schirmposition gespeichert werden ?" `JA` `NEIN`; after `JA` and a view change, LMT jumped back. (s28 n2, s30 o0)
- [ ] **T21** (474,9) `~20` ELEMENTZOOM — tried: RMT with nothing selected: no window. Open. (s30 o1)
- [x] **T22** (496,9) `~21` LÖSCHEN — tried: LMT: deletes the selection at once, no question. Undelete (T23) open.
- [x] **T23** (518,9) `~22` LÖSCHUNG RÜCKGÄNGIG MACHEN-UNDELETE — tried: LMT straight after `LÖSCHEN` of two lines: both back. (s26 m0 m1)
- [ ] **T24** (540,9) `~23` IN DEN VORDERGRUND STELLEN
- [ ] **T25** (562,9) `~24` IN DEN HINTERGRUND STELLEN
- [x] **T26** (584,9) `~25` GROUP-ZUSAMMENFASSEN ALS GRUPPE — tried: LMT with two lines selected: group (GROUP1). UNGROUP open.
- [x] **T27** (606,9) `~26` UNGROUP-GRUPPE AUFLÖSEN — tried: LMT on a group: each line has its own frame, INFO `Gruppen:` 0 (before: 1). (s21 j2 j3)
- [x] **T28** (628,9) `~27` POINTER-ZEIGEFINGER — tried: LMT, click on a rectangle outline: frame; drag: rectangle moved. Resize, mirror, distort: help only. (g6 d0 d1)

## Left column (editing, constructions, files, libraries)

- [x] **L0** (11,27) `~96` ROTATION — tried: LMT with a rectangle selected: turned 45 degrees about its centre. RMT window open. (g11 j2)
- [x] **L1** (11,45) `~95` TANGENTENKONSTRUKTION — tried: circles (80,80) d40 and (180,80) d60 drawn by dialog, `ALLES SELEKTIEREN`, LMT: the two outer tangents appear at once. RMT (inner/outer) open.
- [x] **L2** (11,63) `~94` BEMASSUNG-RUNDUNGSVORGABE — tried: RMT: `AUSGABEPARAMETER-NACHKOMMA-MASSE`, `Automatisch` (preset) / `Halbautomatisch`, `Keine Rundung`, 1.000 ... 0.005 (0.100 preset). With `Halbautomatisch`, line selected, LMT: a `+` follows; LMT, RMT and drag produced no number and the saved file holds only the line. (s09, s11, s13, s15)
- [x] **L3** (11,81) `~93` LOT FÄLLEN — tried: RMT: `LOT AUF STRECKE` (`Fixpunkt:` X Y, or next `Mausclick`), line (40,100)-(140,100), point 60/60: line (60,60)-(60,100) added. (s48 w4, LOT file in the work folder)
- [ ] **L4** (11,99) `~92` WINKELHALBIERENDE
- [ ] **L5** (11,118) `~91` INTERPOLATIONSKURVEN
- [ ] **L6** (11,136) `~90` RADIUS ANFÜGEN
- [ ] **L7** (11,154) `~89` STRECKE TEILEN
- [ ] **L8** (11,172) `~88` TRANSFORMIEREN — RMT dialog and `O.K.` with values tried (see For the writer); where the element goes is open.
- [ ] **L9** (11,190) `~87` GERADE VERKÜRZEN
- [ ] **L10** (11,208) `~86` GERADE VERLÄNGERN
- [x] **L11** (11,226) `~85` ZOOMAUSSCHNITTDATEI -SCREEN SAVE — tried: LMT after zooming, then file manager `SICHERN ALS:`: A5 file (testdata SCRN), reopened. (s52 x1)
- [x] **L12** (11,244) `~84` SAVE-SICHERN DER DATEI(EN) — tried: save test: "Dateien wirklich sichern?" `JA` writes the files.
- [x] **L13** (11,263) `~83` FILEMANAGER — tried: opens `FILEMANAGER`: drives `A` `B` `C`; `kopieren` `schieben` `Ordner` `umnennen` `LÖSCHEN` `FORMAT.` `Notizen` (all open); `SCHIRMORT:` (quadrant), `ZIELEBENE:` / `BACKGROUND`; `ÖFFNEN:` (new name: "Sie legen ein neues File an mit Namen : X.CAD" `OK` `RETRY`), `SICHERN ALS:` ("2 OBJEKTE in Datei LINE1.CAD" `SAVEAS` `Abbruch`: it counts records, a line is 2), `ENTFERNEN:` (open), `O.K.weiter`, `O.K. ENDE`, `CANCEL`, `Dialogzeile: BITTE DATEI LADEN!`. Shot shots of the save test. `ENTFERNEN:` tried: "Gewählten Bereich ( Anzahl Objekte: 2 )" `löschen` `Abbruch`. `ÖFFNEN:` onto an occupied area: merge question (see Traps).
- [ ] **L14** (11,281) `~82` PROGRAMMPARAMETER
- [x] **L15** (11,299) `~81` BIBLIOTHEKS AUFRUFTASTEN — tried: LMT: window; a part is placed by **dragging** it into an area with a file (else "Zuerst eine Datei für diesen Bereich öffnen!" `gleich`). Both upper corner boxes raise "Fehler: 18 ... PROGRAMMENDE"; `JA` gave "Fehler # 000 PC>$000000" and the program ended without saving. So a placed part was never saved. (s37, s39, s46)
- [ ] **L16** (11,317) `~80` BIBLIOTHEKS AUFRUFTASTEN
- [ ] **L17** (11,335) `~79` BIBLIOTHEKS AUFRUFTASTEN
- [ ] **L18** (11,353) `~78` BIBLIOTHEKS AUFRUFTASTEN
- [ ] **L19** (11,371) `~77` BIBLIOTHEKS AUFRUFTASTEN

## Right column (screen, fill, find, text, output)

- [x] **R0** (629,27) `~28` REDRAW-SCHIRMBILD NEU AUFBAUEN — tried: LMT: redraws; brings back shapes that vanished after text mode. (g5 c0)
- [ ] **R1** (629,45) `~29` CALC-BERECHNUNGEN — LMT opens `CALCULATIONS`; `CALC` not pressed.
- [ ] **R2** (629,63) `~30` FILL AREA DEFINITION
- [ ] **R3** (629,81) `~31` FIND-SUCHE END-/ECK-/SCHNITTPUNKT
- [x] **R4** (629,99) `~32` TEXTMODUS — tried: LMT switches it on, click in the drawing, type, Return = next line; LMT again switches it off (TEXT1). Editing with RMT: from help.
- [ ] **R5** (629,118) `~33` TEXT FORMATIEREN
- [ ] **R6** (629,136) `~34` ZEICHEN-SATZ UND -GRÖSSEN
- [ ] **R7** (629,154) `~35` WAHLTASTEN SCHRIFTGRÖSSE
- [ ] **R8** (629,172) `~36` WAHLTASTEN SCHRIFTGRÖSSE
- [ ] **R9** (629,190) `~37` WAHLTASTEN SCHRIFTGRÖSSE
- [x] **R10** (629,208) `~38` WAHLTASTEN SCHRIFTGRÖSSE — tried: LMT before typing: stored size word changes (testdata TXT12). `10` is preset. (s48 w1)
- [ ] **R11** (629,226) `~39` TEXT ROTIEREN
- [ ] **R12** (629,244) `~40` SCHRIFTSTIL-WAHLTASTEN
- [ ] **R13** (629,263) `~41` SCHRIFTSTIL-WAHLTASTEN — tried: LMT with a text after `ALLES SELEKTIEREN`: nothing changed in the file or on screen. Open. (g10 i0)
- [ ] **R14** (629,281) `~42` SCHRIFTSTIL-WAHLTASTEN
- [ ] **R15** (629,299) `~43` SCHRIFTSTIL-WAHLTASTEN
- [ ] **R16** (629,317) `~44` SCHRIFTSTIL-WAHLTASTEN
- [ ] **R17** (629,335) `~45` SCHRIFTSTIL-WAHLTASTEN
- [x] **R18** (629,353) `~46` AUSGABEFENSTER DRUCKER/PLOTTER — tried: save test: `AUF PLOTTER` > plot file `O.K.` answers "Angewählte Funktion ist nicht in der DEMO implementiert." button `Schade`. Matrix printing not tried (README.DOC: the demo cannot print).
- [ ] **R19** (629,371) `~47` PRINTJOB / PLOTJOB

## Bottom row (quit, sheet, grid, pan, pattern, line)

- [x] **B0** (11,391) `~76` PROGRAMMENDE-QUIT — tried: save test: `Quit` > `Ja` leaves the program.
- [x] **B1** (33,391) `~75` DIN-FORMATFESTLEGUNG, MASSEINHEIT -STAB — tried: `ZEICHENFORMAT` (also at start): "Das Grösstformat beträgt DIN A 0 / Das Einzelformat ist bestimmbar:" `DIN A 0` `A 1`..`A 5`; "Max. 1 2 4 ....... Einzelblätter (Bei Mehrblatteinteilung möglich)"; "Die Lage ist wählbar:" `Hoch` `Quer`; "Gewünschte Masseinheit:" `m m` `M` `Inch`; "Gewünschter Masstab : 1.0 : 1.0"; `O.K.` `CANCEL`. Only A4, Hoch/Quer, mm, 1:1 used.
- [ ] **B2** (55,391) `~74` NULLPUNKTE SETZEN
- [ ] **B3** (77,391) `~73` VISUELLER SNAP
- [ ] **B4** (98,391) `~72` NUM.SNAP-EINRASTEN AUF GITTERPUNKTE
- [ ] **B5** (120,391) `~71` HILFSLINIEN-RASTER
- [x] **B6** (143,391) `~70` GESAMTÜBERSICHT ARBEITSRAUM — tried: LMT: overview with all sheets. (s26 m6)
- [x] **B7** (166,391) `~69` NORMALQNSICHT EINZELFORMAT — tried: LMT: normal view, 0.375 mm per dot, from the sheet top left. Text typed here is stored where typed. (s26 m5)
- [x] **B8** (188,391) `~68` BILDVERSCHIEBUNG — tried: LMT in the overview: no change. Open in other views. (s30 o2)
- [ ] **B9** (210,391) `~67` BILDVERSCHIEBUNG
- [ ] **B10** (232,391) `~66` BILDVERSCHIEBUNG
- [ ] **B11** (254,391) `~65` BILDVERSCHIEBUNG
- [ ] **B12** (276,391) `~64` BILDVERSCHIEBUNG 1/1
- [ ] **B13** (298,391) `~63` BILDVERSCHIEBUNG 1/n
- [ ] **B14** (321,391) `~62` PIXELSCROLL VORWAHLTASTE
- [ ] **B15** (342,391) `~61` TRANSPARENT
- [x] **B16** (364,391) `~60` MUSTERAUFRUF BZW: AUSWAHL — tried: RMT: a box of 40 patterns (5 x 8), `OK` `Edit` `Cancel`; `OK` applies the chosen one to the selection at once and presets it (RECTBLK, RECTBRCK).
- [ ] **B17** (386,391) `~59` KEIN MUSTER-NO FILL
- [ ] **B18** (408,391) `~58` LINIEN-TEXTFARBE
- [x] **B19** (431,391) `~57` KEINE LINIE-NO LINE — tried: LMT with a rectangle selected: outline gone (a white one is then invisible, RECTNOL).
- [x] **B20** (453,391) `~56` PFEIL ALS LINIENENDE — switched on and off around one line (LINEARR): flag in the file, no head seen on reopening (perhaps it is at the start, hidden under the left icons).
- [ ] **B21** (475,391) `~55` PFEIL ALS LINIENENDE
- [x] **B22** (497,391) `~54` LINIENWAHLTASTEN — tried: solid line (back to normal).
- [x] **B23** (519,391) `~53` LINIENWAHLTASTEN — tried: with a line selected: dashed (LINEDASH).
- [x] **B24** (541,391) `~52` LINIENWAHLTASTEN — tried: with a line selected: dotted (LINEDOT).
- [ ] **B25** (563,391) `~51` LINIENWAHLTASTEN
- [x] **B26** (585,391) `~50` LINIENBREITE — tried: RMT: window `LINIENBREITE`: pens `Nr.1`..`Nr.8` (DIN 0.18 0.25 0.35 0.50 0.70 1.00 1.40 2.00), `Alternativ Breite in Pixeln: 1 Dots.`, "Linienbreite: NUR, wenn Linienstärke anzeigen EIN.", `O.K.` `CANCEL`. A click on a pen applies it to the selection and closes the window (LINEW4, seen thick).
- [ ] **B27** (607,391) `~49` LINIENEDITOR
- [ ] **B28** (629,391) `~48` EXTERNES KLICKFELD
