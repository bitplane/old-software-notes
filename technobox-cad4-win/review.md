# Review notes for guide.md (Technobox CAD4 bhv Edition 4.1)

How it was run: DOSBox-X with Windows 3.1, 800x600, in tools/sandbox (see how-to.md).

## Checked against the running program for the guide (29 Dec, writing stage)
- First-drawing walkthrough from start to finish: Neu, Alt+A, typed rectangle (Tab, Return) and circle, Strecke
  dimension by mouse, Shift+right click, Speichern unter FIRST.TCD, Beenden, restart: reopened identically.
- DXF export of that drawing: ENTITIES section empty; opening it gives an empty sheet named FIRST.TCD.
- Strg+A opens Blattparameter; Strg+Pos1, Entf, Strg+Z; Escape does not end a line command.
- Rotiere default: original plus five copies. PageDown/PageUp zoom. Symbol placed with twice the reference
  distance comes out double size.
- Once each: single tangent, Winkel links/rechts, Kreis innen/außen, clipboard copy/paste, Ändern (line, circle,
  several), the Ansicht entries, symbol library save and load, Fenster toolbox ticks, Datei menu.

## Tried only in the exploring rounds (see explored.md), mostly once
Drawing tools, text, Text unter Text, trim/chamfer/fillet/break/parallel/perpendicular/two-circle tangent,
move/copy/rotate/scale/mirror, hatch (default), 10 other dimension types, pen and line type lists, Parameter
dialogs (opened, not changed), Darstellungsfaktor box (opened), metafile save (file not reopened), printing to
PostScript (save test).

## Only from the help, read-me or program texts (not tried)
Lösche Gruppen-Status; tool settings boxes (Parameter > Befehle, double click) and their fields; fixed-factor
scaling; spline and dimension settings; Ändern forms for ellipse, text, dimension, symbol, area, bitmap;
partial-line marking and dragging; Shift for 45 degree directions; WL and Ursprung coordinates, Setze Ursprung;
snap behaviour in detail; layers; line type definitions; Drucken dialog; all imports; clipboard formats;
Navigator delete/unload/scaling; Alle schließen/speichern and window tiling (not in the menus as seen with one
drawing); descriptions/pictures stored with drawings; Speichern unter as TCB.

## Seen only once or uncertain: retry these
- The element-limit warning (string 1024) has never appeared; the limit is unknown.
- Hatching: whether marking the outline first is needed (help says so; tried only with a freshly drawn, still
  marked rectangle).
- Which end of the arc "Winkel links/rechts" puts the text (one drawing).
- Neu with unsaved drawings: a "not yet saved" question appeared once during a scripted sequence; when exactly
  Neu closes the current drawing is unclear.
- F11/F12 are DOSBox-X host keys, so the F11/F12 shortcuts of CAD4 are taken from its menu, not pressed.
