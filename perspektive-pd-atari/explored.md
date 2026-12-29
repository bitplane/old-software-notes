# Perspektive 1.1: what was tried

## For the writer
Guide written and checked (../guide.md, review.md). Also found while checking: angle fields take no minus (type 270), Alt+V/Alt+W do nothing, Show Objekt steps through same-number faces. Desk menu `Perspektive` = About box, button `Ach nee!` [x].
Tried: everything below marked [x]. From the program's texts only: author details, GEM export needs GDOS, object numbers, convexity, Nummern-Offset "runter". Open: GemFile, GemImage, Ausdruck (greyed), Nummern (greyed), Flags `S Sicht` (no visible effect seen).
Traps, most useful first:
1. Any slip in a PER file (no final 9999, face not closed, a word, decimal comma) hangs the program; after some seconds `Panic: Bus Error`. (OHNE, OFFEN, TEXT, KOMMA; crash text seen for the missing 9999.)
2. Face wound the wrong way vanishes with Hidden on (FALSCH).
3. A door/window exactly in a wall's plane vanishes, with the piece of wall edge under it (TUERFLUS). 0.05 in front works.
4. After a load with Hidden on, parts may be missing (seen twice: after a file with a culled front wall, the next file's door was missing); Ctrl+H twice redraws it correctly.
5. Arrow keys pan by about a screen; `0` doesn't undo pan, only zoom; loading doesn't undo pan either; the opposite arrow does.
6. Zuladen overwrites/duplicates points with equal numbers; takes the view of the merged file. Use ^N first.

## Menus (shortcut marks: ^ = Control, the other sign = Alternate, none = plain key)
### Datei
- [x] ^L Laden...  box "Lade Datensatz", *.PER
- [x] ^M Zuladen...  same box (title also "Lade Datensatz"); adds points and faces, header replaced by the new file's
- [x] ^S Sichern...  writes the PER; header holds current Standort/Blickpunkt/Mittelpunkt
- [x] ^Q Banane  quits at once, no question
### Parameter (Alt)
- [x] S Standort, B Blickpunkt, M Mittelpunkt: dialog with X,Y,Z (8+4 digits, Escape clears a field, down arrow next, minus typed first), Abbruch / Okay!
- [x] V Vergrößerungsfaktor, W Sichtwinkel: alert "GEM-Error: Not implemented!" button "notiert"
- [x] K Transformationen: "Koordinatentransformationen", α β δ ("Verdrehung um Mittelpunkt"), X Y Z ("Verschiebung"), Abbruch / Let's Fetz!. α=90: (x,y)->(-y,x) rel. centre (A90). β=90: x'=-z, z'=x (B90). δ=90: y'=-z, z'=y (D90). Shift X=10 adds 10 (SHIFT). Changes coordinates, so saved. Rounding e.g. 3.500003.
### Sicht (plain keys)
- [x] > smaller, < bigger, 0 normal (zoom only; not saved)
- [x] = Mitte auf Blickpunkt (Mittelpunkt := Blickpunkt, MITTE.PER)
- [x] V Vogelperspektive: Standort := (Blickpunkt x, y, z+50) (VOGEL.PER)
- [x] arrows Bild hoch/runter/links/rechts: see trap 5
### Edit
- [x] Show Objekt: "Show Objekt", field "Objekt = 1", up/down arrow buttons change the number, button "Objekt" marks that face in the drawing, CANCEL closes. The dialog stays in the middle and hides what is behind it. Close box at top right did nothing on one click.
- [x] Edit Objekt: "Coming soon! (mal nachfragen)", click on the text closes
### Flags
- [ ] S Sicht: ticks, no visible effect
- [x] G Guck: the x mark at the Blickpunkt (on at start)
- [x] P Punkt: points only, as dots
- [x] H Horizont: dash-dot line (on at start)
- [ ] N Nummern: greyed, also with Punkt on
- [x] ^H Hidden
### Support
- [x] ^C Save Campus (box "Sichere Campusfile", *.CAD)  [x] ^A Save Arabesque ("Sichere Arabesque-File", *.AOB)
- [ ] ^G GemFile, ^I GemImage, ^P Ausdruck: greyed
- [x] ^N Nº-Offset: "Nummern-Offset", field Offset, Abbruch / "Mach hin!"; renumbers the loaded model at once (+100: NOFF.PER)
### Infos
- [x] Datensatz (Aha!), Sourcecode, Menüpunkte (Aha!), Public-Domain, Exporte (Mal sehn!). Return closes.

## PER tests
Loads: integers without decimals, all on one line, LF only, point numbers with gaps in reverse order, several faces with one object number (samples), up to 240 points / 144 faces / number 1120 / 9 corners (samples HAUS, KREIS).
