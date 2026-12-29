# FloorPlan Plus guide: what stands behind it

## Followed in the running program
- First-drawing walkthrough: New, four walls with dimensions, door, window, text, Save as `ROOM`, Exit, restart,
  Open: all there. (Room 25' x 18' inside; labels read 25', 18'6", 25'6", 19'.)
- Levels (retried): DXF from level 1 holds no level 2 line, from level 2 only the line (All and Visible); common
  origin. Print and WMF from level 2 include level 1's walls; print without them needs Lower levels off AND Visible.
  Materials list "All levels" gave 30' of wall from level 2; "Current level" gave an empty list.
- Save/Load default styles (changed wall style came back); Load asks to save and clears the drawing.
- Preferences: fractions off, cursor, backup 1 minute (BACKUP.TMP written), metric status bar; kept after restart.
- Dynamic text sizing; long file name ignored; File > Close; Space flips wall, Enter opens Draw Wall; filled shape
  closes on right button only; Ctrl+V; Walls unticked greys Doors/Windows.
- Import 1992 `SAMPLE.FPW`; file boxes show `*.fpd`, `*.fpw`, `*.wol`.
- 1992: open SAMPLE.FPW, DXF layer question, right-button select and left-button menu, Cut Wall.

## Earlier rounds only (not repeated)
Most drawing tools, editing tools, symbol commands, grid/zoom/view, measure area, reference point, printer setup.

## Only from the Help / PDF (marked or implied in the guide)
Shift multi-select and proportional scaling; Delete/Backspace removes a point; door orientation and "Constrain";
20-style and 20-doors limits; style in use cannot be deleted; autobackup recovery; DOS drawing/library import;
"basic Floorplan files can be opened"; dimension style settings; redraw order; precision 1/16"; keys D, C, U.
1992 section apart from the items above (and line, wall, save, reopen, DXF) is from its Help.

## Not tried
Help > Contents / Using help; other maximum drawing sizes; print Selected area, fixed scale, colour; Preferences
colours, decimal places other than 1, undo levels, door/window library Load; editing a symbol's details.

## Seen once
- Import of SAMPLE.FPW: dimension lines and title-box words not visible at zoom extents. Cause unknown (white on
  white? small text drawn as boxes?). Worth a look: zoom in, or Select all.
- 1992 `Invalid or missing FPWIN.INI` after install.

## For a reviewer to retry
The import of SAMPLE.FPW above; change of door orientation; `BACKUP.TMP` recovery; print to a fixed scale.
