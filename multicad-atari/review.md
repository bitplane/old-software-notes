# MultiCAD 1.30: review notes (29 December 2026)

## Tried
PRIM shapes, attributes, layers, save/load, DXF and CADja import, 5k limit (first agent). Edit menu (all), block Mark/Cut/Copy/Paste/Rotate/Vflip/Hflip/Scale/Level, Save block, Mechanical library paste, polar lines, Space, Draw guide, horizontal dimension with and without Measure, printing to a file (HP Deskjet 300 dpi, decoded: 2 x 1 in box = 600 x 300 dots), Quit/Clear alert. Guide walkthrough followed and reopened after a restart.

## Only from the manual or the program's texts
Tangents, perpendicular, arc fillet, arc radius, Bezier controls, snaps, grid, edJe, set reference, Help, Undo/Un-undo, Alt+1, Alt+3, elliptical arc, Load .INF, Save (menu), Load block, Text import, Alt+F/V/K/M, Clr Home, arrow paging, Shift+F8, sheet size table, what Preferences and Attributes options do, serial numbers, offset leader.

## Not tried or not working
Regular Polygon and Bezier do not work here (both agents). Regular Polyline, Architectural/Electrical symbol paste, As displayed printing, Epson output, F1-F9 with real TOS, running from the floppy image, real TOS.

## Seen only once
Grid overflow to negative Mem; `@______` on text (twice); Break, Delete, both joins, X ortho, Rotate 90, F9, printing size; Ctrl+A opening Architectural.

## A reviewer should retry
- Bezier and Regular Polygon under real TOS (could be EmuTOS).
- Paste reference with Cut Refer. Block (the guide is vague: the top left of the marked box landed near the pointer).
- DIMH level: dialog shows 5, mdf.py reads 6.
- Ctrl+J for edJe (read from the icon label only).
