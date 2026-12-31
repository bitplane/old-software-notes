# MiniCad+ guide: review notes

## Followed in the running program (disk 2's copy, fresh boot disk, 31 Dec 2026)
- Worked drawing word for word, File > Save as, shut-down, boot disk rebuilt with the file copied over, restarted: opened intact.
- 3D example (extrude, Reshape depth, Front, Rotate, Render, Top): as written.
- Tried and now in the guide: three top icons (pan, zoom in, zoom out), Fit To Window, arc tool (the "R" icon), Units to mm, Scale 1:2,
  new class / Assign Class / Invisible (kept on reopen), Sweep of a rectangle, Multiple Extrude of two boxes, Text export then
  Import into a new drawing, a three-line macro from the "Unix" disk, Print with no printer (error -43).

## Only from the program's texts, READ ME or macro notes (marked in the guide)
Snap Drag, Command overriding snaps, tablets, class staying current, groups going to None, display accuracy rule, perspective %,
two-object dimension dialog, printing progress and Command-period, MiniPascal routine list, "MiniCad StartUp", encrypted import,
master-disk check, system requirements.

## Seen once: retry
Multiple Extrude's depth rule; closing the last window leaving the program; Save as following the folder of the last import;
Rotate Surface/array/Clip results from round one; Page Setup hanging; `=SUM(A1..A2)` giving `#FAC?`.

## Open
Page Setup (not retried), printing with a printer, Import PICT / PICT as Picture / MiniCad 3D, Revert, Copy/Paste, other dimensions,
Enter/Exit Group, Name Object, Convert To Mesh / To 3D, 3D Objects, Back/Right/Bottom/On Screen views, Set Grid and Preferences effects,
Intersect (Cmd-I), Trim doing something, colours, layer scale, the template disk's macros, typing in the data bar.

## Traps met while testing
- "This application is an invalid copy" appeared again after the emulator was stopped with a drawing open. Rebuild with build.sh.
- Quit asks once per open drawing: check the Mac reached the Finder before shutting down.
- At the last shutdown the emulator had to be stopped by stop.sh, so rebuild the boot disk before reusing it.
