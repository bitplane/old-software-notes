# VersaCAD Macintosh 2.1 D: review notes on guide.md (30 December 2026)

## Followed in the running program (fresh disk, r5 scripts)
- Worked drawing word for word, saved, program quit and restarted, opened: everything there.
- First start asks for the line type file (no VCADstyles beside the program on the fresh disk: builddisk.sh did not make it).
- Typed Relative (Del X, Del Y) and Polar (Winkel then Dist), positions checked against Ref X/Y.
- Levels: list after unticking "Zeige alle Ebenen"; level 1 off, then 2 off, then all on.
- Hatching: works with Schraffur File "gross" and a restart; line hatch and sand pattern; reopened (testdata/hatch-square).
- Seen once: Winkel Bemassung settings dialog (Option-v); "Fenster" dialog after Gruppe durch Rahmen (closed, group not examined).

## Only from the program's texts
Most tool keys, snap descriptions, copy / scale / group-by-objects dialogs, linear and radius settings, section calculation,
many messages, parts of the library palette. 3D menus are as explored on 29 December.

## To retry
- Snaps: still not seen to move a point (t with one click on each of two crossing lines gave an ordinary two-point line;
  whether the key had registered is unclear: Schrittweise stayed lit). Basilisk's absolute mouse may be the reason.
- Group frame (Hinzufuegen), dissolve, durch Objekte; Zerlegen's result; Ausrichten; Drucken.
- 3D: coloured model in Oberflaeche / Lichtquelle, Kontur Rotieren about Y, Zwei Fenster. Two runs failed on getting out of
  the HyperCAD folder in Versacad3D's open dialog. A drawing with colour 35 and Z oben 40 was saved for it (col3d).

## Traps for scripts
- On a fresh boot the Basilisk window sits 20 px low: move it to 189,113.
- With no drawing open, a click at the dialog position (381,289) lands on the desktop and switches to the Finder.
- Option = Super_L, but openbox takes Super+d (show desktop, black screen).
