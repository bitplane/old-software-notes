# Review notes (guide written 29 Dec 2026, Claude Sonnet)

## Tried in the program
Walkthrough of the guide from an empty file: size table S/M/L with M as base, rectangle, scissors, Pattern information, point grading
with Equal X, save, Alt+F4, reopen; marker new (90 cm), load, order, auto nest (3 sets, 54.57 %, 0.43 m), save, restart, reopen.
Also: rectangle by typed width/height, Ctrl+Z / Ctrl+Y, Compare length box (opened), everything marked [x] in explored.md, marker
toolbar tooltips. Menu names of both programs are from the English resource files.

## Only from the Chinese help or the program's texts
Everything marked † in the guide: most of the pattern and grading tools, digitizer and camera input, hidden tools, keyboard list,
printing, most menu items, the settings' details, most of the marker program's commands and keys.

## Not tried or not completed
V dart (dialog shown, W 3 / D 10, OK: no visible dart, two tries); pattern pleat (no box appeared); pattern rotate (clicked outside the
piece, no result); typed length with the intelligent pen and the divider (attempt inconclusive); printing and plotting to hardware;
TIIP and Gerber import; DXF export from the marker; cutter and cap-nesting menus; installing on real Windows.

## Seen only once
F4 closed RP-DGS (seen twice, under Wine only; cause unknown, no log). CR arc needing Shift. The two Save As boxes on a new marker's
first Ctrl+S. Scissors opening the information box by itself after clicking points (with a box selection it did not).

## For a reviewer to retry
F4 on real Windows; V dart and pattern pleat; the † entries for Divider, Pattern rotate/flip, Add seam by typed number, and the
marker's number keys.

## Corrections to earlier notes
The black canvas was Wine using EGL (notes/tools/egl.reg), not a saved setting. A box-selected scissors cut does not open
"Pattern infomation". testdata has no number 31.

## Pattern and grading tool pass (29 Dec 2026, Claude Sonnet; supersedes the lists above where they differ)
Worked, guide corrected: notch by typed distance, seam by typed number, corner box (opened only), V dart on a piece edge (needs the
right-click after Ok), button holes at a spot and along a line, grainline (two clicks, right-click), pattern rotate (right-click),
pattern flip, inner lines via Scissors, divide, join, point grading in Y, size show/hide boxes, shoulder-line grading (box opened, Ok
not pressed). Test files 33-40.
Not completed: the pattern **Pleat** tool on a piece edge (4 tries: one edge or both, box-select, then right-click gives only the
right-click menu; no dialog). Its guide row keeps the dagger. Retry with drawn pleat lines (the help's first method).
Not tried this pass: sew line, interlining, sleeve notch, compare patch work, horz/vert adjust, resmooth, border to assist curve,
symmetry, the other grading tools.
Marker keys (marker-one-placed): Left arrow slides the selected piece to the edge; right-click turns it 90 degrees, so does 5
(sent as both 5 and keypad 5, one of them worked). Keys 4 and 8 did nothing on the first try (Num Lock? see the help); 7 and 9 flip
not confirmed; other arrows and "stops at another piece" not tried. Line grading Ok, corner types applied: still to do.

## Batch proof of the † lines (29 Dec 2026, Claude Sonnet; supersedes the lists above where they differ)
guide.md: 145 lines with † at the start, 120 at the end (most of those left now carry † on one clause only).
Method: scripts of 10-25 items on testdata copies, one sheet per batch (work folder, p2/).

**Correction: F4 does not close RP-DGS.** `xdotool key F4` (any F key by name) arrives with Alt held, so it was
Alt+F4. Send F keys by keycode (F1-F10 = 67-76, F11 = 95, F12 = 96). With that, F2-F5, F7, F10, F12 and Ctrl+F11/F12
worked; F1 does nothing. The programs' accelerator tables (RP-DGS.exe, rp-gms.exe, resource type 9) were read and
give the key lists; Z selects nothing named, Snip curve is Shift+C.

Seen but not working or not visible (left †): F5, F9, F11, Ctrl+H, Ctrl+K effect; J move-and-rotate (3 tries);
mirror free angle; fixed-length adjust; add dart hill; join corner by boxing with the pen; right-button box;
eraser on a notch (1 try); compare patch work; border to assist curve; parallel-intersection, assist-curve,
arc and point-by-segment grading; marker flip (Q/E) and small turn (Z/C), Shift+R/F, double-click to return a piece,
plain I. Not tried: horizontal/vertical adjust, resmooth, replace curve, enable/disable assist grading (button off
screen at 960 high), keep-shape and equal-height grading on a curve.
Marker "output to dxf": the box "Export dxf file" opens; three scripted tries wrote no file (no DXF test file).
Test files 41-49 added, each reopened after a restart.
Contradiction left in: the marker's 5 / right-click turned 180° here with Limit rotation off, 90° in the earlier pass.
