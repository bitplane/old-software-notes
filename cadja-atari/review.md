# CADja 1.2 demo: what was and wasn't tried (for a reviewer)

Guide: `../guide.md`. Details and click orders: `explored.md` ("Third pass" and the checklist). Manual:
`LESEMICH.TXT` on the disk (command numbers = menu squares).

## Tried
132 of 151 commands, on screen: drawing, circles/arcs/curve/join, lines and tangents, text, geometry edits, trim,
chamfer, fillet, copy/move/rotate/mirror, delete (all but 106), hatching and its angles, all dimension types,
leader, styles and pens, change line, origin, grid, end snap, layers (active, hide, info, show all), zoom, pan,
previous zoom, info commands 96/97/100/101/102, shipped symbols, ASC import, ZEI load, ACC PARAM, quit.

The guide's "first drawing" was followed in a freshly started program, including TEST.ASC copied out of the guide's
code block (CR LF) and loaded: line, circle and `Test` appeared. Every step did what it says.

## Only from the manual or the program's own texts (marked *(manual)* in the guide)
1, 28, 47, 75 (effect), 98, 99, 106, 107, 109, 111, 117, 118, 120-122, 124, 126, 147, 154; keys D, P, A, N, R, F,
Esc, Alternate+Help; EINPASS and EINPASSEN/MASSSTAB for symbols; `LIN/KR`; `PARAM` in text edit; typing only one of
x/y or l/w; layer rules for copy/delete; pen widths; hardware needs; full version.

## Not tried at all
Above list; plus key F1/F2 after an intersection, other units than mm, other sheet formats from ACC PARAM,
`Maßstab ändern` beyond its question, `PARAM SICHERN` in this pass (seen in the save test), options of
`PARAM BEMASSEN`, snap settings' effect, layers other than 1 by hand.

## Seen only once: retry these
- 75 `Schraffurstatus löschen`: clicked once, `Elementeninfo` still said `Schraffur`; unresolved.
- 83 puts the figure on the side nearer the click (two cases). The manual lists 82/83 the other way round.
- 37 bend: the first try (default pointer speed) drew nothing; the second drew the arc.
- 71 missed once at full view and worked at zoom 2.
- 25: the `1. und 2. Punkt ist gleich` alert when leaving with a right click.
- 26 straight piece (G), 29/30 join, 144 angle, 139 pen 12, 42 change group (only one matching line).
- Symbol errors -064 / -037 (earlier pass). "Limit of the demo" is inference.

## Changes to earlier notes
- Menu clicks that opened the wrong command in this pass were pointer lag on a busy host, not the program.
- A loaded .ZEI changes the sheet size, and clearing keeps it: scripts that assume A4 (`p:` in drive.py) are then off.
- `../testdata/` is unchanged (nothing new shows more than it does). `cadja_asc.py` reads all of it; `LF.ASC` and
  `NOHEAD.ASC` are refused on purpose (broken on purpose).
