# GFA-DRAFT plus 1.5E guide: what stands behind it (29 Dec 2026)

Seen in the running program: start selector, new name giving an empty sheet, rectangle by typed commands, Save image as, Quit ("Save file"), reopen; MA DA TH CI CP; typed text; mouse circle; circle segment; 3-point arc; line style 2; character size 5.00; all Preset dialogs, Select level, Function keys and Entries dialogs; window drag; Window > Delete contents; Store symbol, Load symbol; plot to RS232; .BAK on overwrite; 13 test drawings reopened.

From the README or program texts only: 260ST note, Ctrl-A..N, Ctrl-Q, quick look, GDA conversion, XON/XOFF, third character set names, the command list beyond MA DA TH CI CP, Ctrl-S / Ctrl-L / variables, "Radius of rounding", "Angle to line".

Inferred from menu or mode names, not tried: Lines menu,  ellipse segment, round corners, perpendicular, angle, construction lines, most Window operations and its check-mark settings, Image operations except Delete, Delete/Rename, Print, Plot to Centronics/Disc, Show levels, Locking.

Second session: ellipse, hatch, dimension, mouse circle and rectangle, ellipse, save, quit and reopen done; OVAL, HATCHED, DIMR reopened after a restart.

Still open, retry: results of the Lines tools (none saved: a test drawing was spoiled by the command length limit); Stretch, Skew, Reflect (preview only); image Rotate 90 and Zoom image (boxes not seen); Status; Window "Copy" left no copy in an earlier try, and after Rotate 90 the original was not on screen.

Seen once: circle segment, 3-point arc, Load symbol, plot dialogs, "Write error" / "Number of parameters passed" meanings.
The reader reads all test drawings; the `21d8` record in PLACED.000 is left as unknown.

## Menu-by-menu pass (29 Dec 2026, after the walkthrough check)

Tried on scratch drawings, results read from the saved file and the screen; guide corrected:
- Lines: Guide x/y (records `8001`/`8003`), Break (splits both), Trim (clicked parts go), Lengthen (end nearest first click moves to second click), Parallel, Tangent, Select (second click elsewhere gives WINDOW).
- Join: both lines removed in three cases (gap, collinear, crossing); file then holds odd `0001` records.
- Window: Zoom contents is a resize (factor box); Stretch and Skew by dragging a box corner; Reflect x/y; Rotate 90 and Rotation in degrees (result at the pointer); drag inside box with Copy/Move, fixed by left click (right hold lost the objects); Cut/Extract with Delete contents.
- Image: Move, Zoom (factor 2), Rotate 90. Options: Status, Round corners, Angle-to-line box.

Supersedes "Still open" and "Inferred from menu names" above for these items.

Still open: how Perpendicular, Angle to a line and Construction lines finish (clicks drew nothing); ellipse segment; Delete objects setting; Locking; Entries use; Show levels, Free image memory; Delete/Rename file; Print; Plot to Centronics/Disc.

## Third pass (29 Dec 2026): the open items

Supersedes every "Still open" list above. Seen in the running program, guide corrected: Perpendicular, Angle to a line, Construction lines (hold on the line, move, release, left-click); ellipse segment; Delete objects unchecked (no visible difference); Locking on/off (read from saved files); Entries (increment, constant; `invisible:` text once); two levels, saved and reopened (Show levels in the same run showed only level 1, once); Free image memory; Delete/Rename file and symbol; Read image (asks Save file first; changes the working name); **Save image after Save image as writes to the old file** (seen three times); Print to the printer port (Epson bytes); Plot to Centronics and Disc; scroll arrows. The guide's first drawing passed from a fresh disk copy, by commands and by hand. A quick right click did not end a hand-drawn line; holding it did (guide changed).
New test files: ELSEG, TOOLS, ENTRY, LEV (.000 + .001), THREE.PLT, THREE.PRN; drawings reopened after a restart; reader runs on all of them.

Still open: Zoom work-window's effect; using an assigned function key; Help line setting; what Delete objects is for; Print to RS232; which name Quit > OK writes to; the third character set.

Driving: Read image shows a "Save file" box before its selector. Perpendicular-type lines vanish on leaving unless fixed with a click. If the pointer read fails with a menu or box up, drive.py now waits longer.
