# Athena II 1.80 guide: what stands behind it (29 December 2026)

## Followed in a fresh program, as the guide's worked example
Grid SIZE 0.5 / SNAP / DISPLAY, ABSOLUTE CARTESIAN, rectangle, centre-radius circle, MIRROR COPY twice (4 holes), horizontal
dimension (8.000), ADD TEXT (no TEXT SIZE prompt), SAVE PLATE.AII (18 entities, checked with aii.py), QUIT alert, restart, LOAD:
everything came back, grid included. Scripts and pictures in the work folder, `fin/v*`. Not one unbroken run: clicks were lost on
a busy host and steps were repeated, and the example's array step failed and was replaced by MIRROR COPY.

## Also tried (this and earlier agents; details in explored.md)
Line, rectangle, circle, arc, ellipse, point; dashed style; B-spline insert and show control points; fills 1 and 21; 9 dimension
buttons and leader; layer choice; erase one (one object per click, also with coincident ones) and ALL; MOVE, COPY, ROTATE,
ROTATE COPY, MIRROR, MIRROR COPY, SCALE, TRIM; area selection; ZOOM VALUE/ALL; SCREEN and ENTITY INFORMATION; Set Defaults
prompts (arrow size, dim line offset, text size; CENTER LINES took effect); SAVE, LOAD, MERGE, CREATE and INSERT PART,
PRINT to DONE!, SAVE TO DEGAS.

## Seen only once: retry
- SCALE COPY: two identical copies from one click (there was an array duplicate underneath); circle stored with x radius doubled,
  y radius not.
- ARRAY COPY 2 x 3 (worked, rows/columns added, one spare copy). ARRAY COPY 1 x 1 was seen twice: no spacing prompts, copies piled up.
  Why spacing is asked in one case and not the other is a guess from these two runs.
- BREAK ITEM on a line and on an ellipse. Elliptical arc type 9 and its centre-line flag (format.md).
- Grid settings coming back with a loaded drawing.

## Only from READ_ME.1ST or the program's texts
Parallel, perpendicular, tangent, polyline, angle, vertical/horizontal line tools; point tools other than digitized; circle by
2 and 3 points, second ellipse, 3-point arc, fillet, ADD/REMOVE CNTR LINE; MOVE/INSERT/DELETE control points (moving); fill
INSERT/MOVE/DELETE/OPAQUE/BORDER; DELETE and BREAK PART, copies of a part; MOVE LAYER; CHANGE LAYER; Undo's rules; D and S keys;
ADD ROTATED / CHANGE / EDIT / hide text; ZOOM IN/OUT/AREA, NORMAL, OFFSET WIN, REPAINT; units; aspect ratio; entity report;
DELETE file; DEFAULT COLORS; PLOT; TO SCALE printing; NEO in colour; old-file messages; full disk.

## Not established
- What dimension buttons row 1 4th, row 2 2nd and row 2 4th draw, and how row 2 3rd differs from 2 1st.
- The isometric procedure: only the panel, VIEW's first prompt and the program's texts.
- CHANGE LAYER was tried twice; the saved file stayed on AA both times (our lost clicks, or the guide's READ_ME steps are wrong).
- Undo was pressed once through the emulator's key command with nothing to compare against.
- That Hatari can use the MSA image directly, colour (low resolution), and running from floppies.
- The order of the nine line styles beyond solid and dashed is read from the panel's pictures.
