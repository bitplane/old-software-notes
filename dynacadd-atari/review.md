# DynaCADD 2.04.06 (Atari ST): what the guide rests on

## Tried in the program (details in explored.md)
Start box (Auto, No) and parameters box; part and sheet; units, A4, scale; typed commands, coordinate box, calculator; insert point, line, box, circle, arc, ellipse, polygon, solid, text, section, fillet, subfigure, face, 3D line; Bezier, B-spline; DIMLOC, DIMHORI, DIMVERT; move, copy, multiple copy, rotate, mirror, scale, stretch, array, offset distance, divide into N, trim (to intersection, corner, increment), change radius/layer/pen, delete; layer table, SELLAYER, LAYERNAME, LAYERON, LAYLOCK, COPYLAYER; macro definition and run; count, distance; define view, extrude, revolve, hide faces, GCPVIEW; DEF, DXF 2D/3D, 3D2 out; DEF, DXF 2D, 3D2 in; PostScript and GEM plot; save, quit, restart, reopen; FontEdit (start, menus, quit).

## The write stage's check
The guide's first drawing was followed from a freshly started program through save, Quit, emulator restart and Auto. It came back. Corrected from it: the dimension needs a right click; the previous-session question appears after a Quit; after measuring, a right click brings the report back. Deviations: the part and sheet were typed in lower case (stored upper case); the line and dimension had to be retyped because keys were lost on a very busy host; the Save/Quit keys were Alternate shortcuts.

## Only from the program's help, its disk texts or the Amiga guide
Everything marked [help], [disk text] or [Amiga] in the guide. Also from the help without a mark in places: the function-key words (F1-F10 table), the view-button list. The whole Tools meaning column is marked [Amiga].

## Not tried
Line options, circle/arc variants, elliptical arc, hatch pattern, text options other than height/width, fonts, groups, pictures, page origin; other dimension kinds; ROTANG/ROTNCOPY, ALIGN, offset through and paths, TRIMONE/MULTI/DIST, DIVLOC, EQUIDIST, MASK, BURNVIEW, CHALOC, text changes; curve editing; EDITVIEW other than DEFVIEW and HIDEFACE; GCPNORMAL, GCPARC, TRANGCP, REMGCP; reports other than COUNT and MEASDIST; printer, point file, plotting to a port, background output to a port; DXF 3D in, Merge; Merge Drawing, Clear, Restore past their confirm box; MakePlot and 150_200 beyond opening; INSTALL.TOS; the TT build; 1.50.

## Seen once, worth retrying
- Stretch acting as a ratio about the middle of the selection.
- Save Part As; Database Sort showing the memory box.
- REVFACE being lit by default (faces appeared without typing it).
- SELLAYER switching all other layers off (from help, seen with the layer table).
- Sweep: not run at all.
- GCPPLANE: two runs added no plane; the reason is unknown.

## Fillet (radius 1 cm)
| Lines | Picks | Result |
| --- | --- | --- |
| (22,19)-(22,15), (22,15)-(27,15) | horizontal then vertical, 4 px inside | arc centre (23,16), 180-225 degrees; vertical cut to y=16, horizontal uncut; error box |
| (22,13)-(22,9), (22,9)-(27,9) | the same order, 4 px outside | identical to the first |
| (22,6)-(22,2), (22,2)-(27,2) | vertical then horizontal, inside | zero-length arc centre (23,3), neither cut; error box |
| (12,13)-(12,8), (13,7)-(18,7) (already at the tangent points) | on the lines | quarter arc, no error. Arc seen on screen; file not dumped |
| earlier: (2,8)-(2,3)-(8,3) | (5,3), (2,6) | arc on the outer side of the horizontal; error box |
| earlier: crossing lines | right of and above the crossing | arc in the opposite quarter, stubs |

No single rule for which lines get cut was found beyond these. Still to try: lines that stop well short of the corner.
