# GeoCAD 1.0: what was explored

## For the writer
- Tried: new, load, close, save as, compute, stop; Typ (Mercator, Plattkarte, Parallelprojektion), Kontinente, Gitter, Filter, Rotation, Objekte (on/off, pop-ups), Größe; Netzlinien, Farbdarstellung, Info opened; .MAP reopened after restart; .IMG viewed.
- From manual/.RSC only: output dialogs, GDOS, paths, object info fields, fortsetzen.
- Second pass (29 Dec): all 15 projections computed; scissors = press, release, move, press (each press held ~0.5 s), then Control+N; Control+S rewrites the file (checksum changed); Größe with a map open asks "neu dimensionieren?" JA/NEIN; conic with centre on the equator refused (alert, Ersetzen/Abbruch); Control+N with nothing changed asks "Karte wirklich neu berechnen?"; toolbar icon 4 = set the projection centre (alert text; saved centre became non-zero after it was active).
- Open: GEO_FPU.PRG; colour screens; GDOS output; object info with a selected object.

Screenshots: `~/work/geocad-atari/shots/`. Menu and dialog texts from `GEOCAD.RSC`; `DOKU/GEOCAD.TXT` and `README.TXT` are cp437.

## Menus
Desk menu **GEOCAD** > über GeoCAD (About: "GEOCAD Version 1.0", "Das universelle Kartographieprogramm", "Copyright 4/1995, Benedikt Stratmann, Recklinghausen"; the .RSC text says "9/1992"; save test `about.png`).

**Datei**
- [x] Kartenentwurf.. ..neu (Control+O): new window "N: Mercator - C:\GEOCAD\KARTEN\NONAME.MAP", small, blank; all continents, graticule on (`new.png`, `merc.png`). Menu shows ^O.
- [x] ..laden (Control+L): selector "Karte laden..", `C:\GEOCAD\KARTEN\*.MAP`; opens blank until computed (`load.png`, `re_*.png`)
- [x] ..schließen (Control+U): closes the map window without asking (seen with a saved and a new map)
- [x] ..speichern (Control+S): rewrites the current file without asking
- [x] ..speichern als (Control+A): selector "Karte speichern..", 4216 bytes always; title changes to the new name (`saveas.png`)
- [ ] Rasterbild.. ..speichern als: tried in the save test (1376x688, 1 plane, 12,438 bytes, `new/try/TEST1.IMG`)
- [ ] GDOS.. ..einstellen/ausgeben (Control+E), ..direkt ausgeben (Control+P): greyed without GDOS (save test)
- [ ] Programm.. ..beenden (Control+Q): quits (save test)

**Arbeiten**
- [x] sel.Objekt.. ..zeige Info (Control+I): with nothing selected "Es ist kein Objekt selektiert!" [Abbruch] (`info.png`). Not tried with an object. Dialog "Objekt" with Typ, Name, Größe, Fläche, Parent, Id., Anzahl Koordinaten (from .RSC)
- [x] Berechnung.. ..neu (Control+N): computes; info line "Berechne <name>", then "o.k.". Full default world map 60-100 s even with the emulator at full speed (`full.png`, `merc.png`)
- [x] ..abbrechen (Control+C): "Berechnung wurde abgebrochen!" (`abort.png`)
- [ ] ..fortsetzen (Control+G): from the manual: goes on if no parameter changed
- [ ] Ausschnitt.. ..volle Größe (Control+V): whole world again (save test, after a cut)

**Parameter**
- [ ] ..speichern: writes GEOCAD.INF (save test, `saved_par.png`)
- [ ] ..Pfade einstellen (Alternate+P): Koordinaten, Karten, Metafiles, Rasterbilder (from .RSC; save test `paths.png`)
- [x] akt. Karte.. ..Typ (Control+T): "Kartentyp für (N)", box "Atlas" (`typ.png`): Zylindrische Karten: Mercator, Plattkarte, Flächentreu; Konische Karten: Mittelabstandstreu, Flächentreu, Konform (Lambert); Azimutale Karten: Mittelabstandstreu, Flächentreu, Stereograph. Proj., Zentralprojektion, Parallelprojektion; Unechte Entwürfe: Hammer, Mercator-Sanson, Winkel, Stab-Werner. Buttons Setzen, OK, Abbruch. Info line "Parameter wurden verändert!"; the title keeps the old projection name until computed. Plattkarte computed (`re_PLATT.png`)
- [x] ..Kontinente (Control+K): Europa, Afrika, Asien, USA, Pazif. Inseln, Grönland, Australien, Antarktis; ALLE, KEINE; Setzen, OK, Abbruch (`kont.png`)
- [x] ..Gitter (Control+Z): "Gitterparameter": Breitengrade and Längengrade each "zeichnen", "automatische Skalierung" / "fest: Abstand __° __'"; "Längen/Breiten gleich"; "zeichne.." Äquator, Wendekreise, Polarkreise (all on). Fields show the current spacing (18°/15° and 30°). With both "zeichnen" off the equator, tropics and polar circles are still drawn (`gitter.png`, `re_GITTER.png`)
- [x] ..Filter (Control+F): "..überspringe jeweils N Punkte", default 0; 25 saved in FILTER25.MAP (`filt.png`)
- [x] ..Rotation (Control+R): "Drehung von (N)", "Drehwinkel __° __'"; 30 turns the picture anticlockwise about the middle of the sheet (`rot.png`, `re_DREH30.png`)
- [x] Darstellung.. ..Objekte (Control+J): "Objektkonfiguration" (`obj*.png`). List with a tick box each: Ozean, Kontinent, Staat, Bundesstaat, Bundesland, Bezirk (off); Küste, Insel, Staatsgrenze, Landesgrenze, Regierungsbezirk, Verwaltungsbezirk, See, Fluß, Kanal, Quelle, Stadt, Hauptstadt, Autobahn, Bundesstraße, Hauptstraße, Nebenstraße, Weg, Eisenbahn, Nebenstrecke (on), Brücke (off), Berg (on), Höhenlinie (off), Kirche, Kloster, Ruine, Aussichtspunkt (on), Textobjekt, Benutzerobj. 1-5 (off). "..selektiere ALLE / KEINE". Darstellung: Art (Linie, Symbol); Modus (repl., transp., xor, invers); Linie (pop-up of line patterns); Farbe (16); Dicke 0,1 mm; "Umrandung ein"; "Text ein", "ab Größe", "Farbe", "Größe 8 Punkt", "Font: SYSTEM 6x6"; Symbol (leer, Kreis, Dreieck, Quadrat, Raute, Stern, Ruine, Kirche); "ab Größe"; Muster (pop-up of fill patterns); "Größe 2,0 mm"
  - TRAP, seen once: clicking the "Font:" field (no GDOS) crashed: "Panic: Bus Error ... pc=000440be" (`q4.png`)
- [x] ..Netzlinien (Alternate+N): "Gitterdarstellung": Netzlinien, Polar_/Wendekr., Äquator, each Typ, Farbe, Dicke 0,1 mm (`netz.png`). Values not changed
- [x] Fenster.. ..Größe: "Entwurfblatt - default": "optimal anpassen an Bildschirm" / "fest ____ x ____ Punkte"; Setzen, OK, Abbruch. 540x320 applied to maps opened afterwards; the open window did not change (`size*.png`)
- [x] ..Farbdarstellung: "Bildschirmdarstellung": "wie Bildschirm (nur mit NVDI 2.5)" greyed / "monochrom" (`farbe.png`). Without a map window Netzlinien gives "Dieser Dialog bezieht sich auf ein Kartenfenster!..."

## Window and toolbar (large window, top to bottom)
- [x] Atlas (Typ), scissors (cut: save test, two drags, then an empty map), [x] full size (Control+V), [x] graticule with a point (projection centre), [x] ruler (grid), arc with arrow (rotation), [ ] output, [x] calculator (compute) — only the menu/keys were used here; identification by picture
- Window: close box, full box, size box, sliders; the window can't be larger than the sheet. Title "N: <projection> - <file>".
