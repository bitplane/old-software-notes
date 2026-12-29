# Review notes: RiscCAD Professional 8f demo guide

## Tried in the running program (second session, "finish" + "write")
- Reference point: Ctrl+Select (found in the program's BASIC, `!RunImage`, then confirmed). Move by holding Select, Copy,
  Cut, Paste (menu and toolbar button), paste places the ref point at the click.
- Transforms applied with OK: Rotate 90, Mirror Y axis (with and without reference point), Magnify 2, X scale 0.5,
  Step and repeat (3 copies, 30mm).
- Delete one object; Select all; Window; Group (Info says "1 group"); Escape does not delete.
- Construction: Stretch, Break (break point accepted, pieces not measured), Trim (Length by 10mm, accept), Join; Trim box.
- Snaps: None, Grid, Point, End, Centre, Quad, Mid, Distance on line, Distance round arc (default 0), Intersection;
  Relative/Polar/Distance boxes opened; Adjust on Polar removes the offset. Absolute XY by the first session.
- Line style: dashed set and drawn. Layers window and layer menu opened. Style submenu (greyed with no text selected).
- Edit tool: prompt only. Display control, Preferences, About, program menu, Area fill (first session).
- Supplied drawings opened: COLUMBIA, Trek (first session), Cassette2. The guide's first drawing followed as written in a
  fresh start (steps 1-9 in one run; close/quit of step 10 in a later run). Saving is refused, so no save/reopen.
- Crashes: Angle bisect on crossing lines (third time; Continue does not clear it). Arc Divide: the arc through 0 degrees
  divided, the 0-90 quarter arc gave 17850. Condition read from BASIC line 17850 (`IFG>=360=G=G-360`), matches both.

## Only from the maker's texts (marked † in the guide, or plain in settings lists)
Toolbox entries not exercised (Point tool, Text Scaled/Rotated/Increment/Ctrl-T, most dimension kinds, Perimeter, Break
box options, Fillet circle types, rectangle and polygon variants), Edit object types, Paste toolbox, Preferences items,
Drawing protection and passwords, Templates, CADStore, Quickboard, the keys table (from `Docs/KeyStrip`, a Draw file).

## Not tried
Ungroup was used once inside the walkthrough (it worked). Polar and Rectangular array never applied. Move by box, Pull
onto grid, Move to layer: never completed. Style items on selected text. Changing colours, thickness, current layer or
layer visibility then drawing. Scale view and Grid boxes applied. Cursor style. Inserting from Templates. 12 of the 15
supplied drawings (a batch attempt opened only Cassette2: the close click missed). F-keys other than F3, F11.

## Seen only once: retry
Chamfer/fillet with picks at the far ends; X scale on a transformed rectangle changed only its top line afterwards (the
group seemed to be lost after Magnify: not in the guide); Ctrl-V doing nothing (seen 3 times, cause unknown, may be the
emulator); "Use reference point" chosen with Select dropped the selection (not in the guide).

## Corrections to the first session's notes
- The toolbar button at the fifth place is Display control, not Drawing setup.
- The reference point is Ctrl+Select. A rectangle is a group.

## Workshop
A filer Ctrl-K in one test deleted `Drawings/SCREW` in the work copy of the disc; restored from `demo.zip`. `original/`
was not touched.
