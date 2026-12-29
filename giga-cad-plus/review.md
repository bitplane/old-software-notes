# Review notes: GIGA-CAD Plus guide (29 December 2026)

Sources: the program (VICE 3.9 x64sc in tools/box); the book by Vilsmeier, Markt & Technik 1986, marked
"(book)" in the guide; the disk's `leser-info`, marked "(program)".

## Tried in the program
Start, title, all eight start-menu entries and the Editor bar; Flächen (corners, ←, L, clear, rotation body, hole); placing by
typed values; duplicate and connect; 3D-Editor (one tilted face with ↑); Korrektur A-D (next, delete, lift, confirm J);
Makro A-D; Form turns and matrix record; Modi A (perspective picture), C, D, E, I; Display wire frame, hidden line, shading;
4x resolution; film calculation; Zoom B, C; Disk load/save of object and picture, directory, disk command.
The guide's worked example was followed in a freshly started program: build, turn, hidden line, shading, save to a blank disk
(swapped in through VICE's attach dialog), restart, load. It worked as written. Timing: hidden line about 3 min, shading about
5 min at 100 % speed (read off screen changes every 2 s, loading included; not a stopwatch).

## From the book or the program's texts only
Joystick steps on the icons; SHIFT and C= with transform keys; f1, f2, f5; variable axis; W, . (pull point), M, V; SHIFT+* ;
circle result (only radius 0 was tried); 10x resolution; film choices b, c, d and the film player; multicolour, double modes,
cut lines, frame; in the picture screen M, f-keys, R; printing programs' menus; converter, slide show, film show; limits
(421 surfaces, 50 corners, 32 macros, coordinate range); saving macros, matrix, axis; disk command list.

## Not tried
Joystick on the icons, variable axis, W, pulling a point, 10x, playing a film with giga.movie, multicolour, G, H, B of Modi,
printer set-up, converter, slide show. Randlinien `ja`, rotation angles other than 360.

Printing with `giga.hardcopy` (printer type MPS 802): A load `box1`, E (1x), `Drucker eingeschaltet (j/n) ?` j; VICE raw printer file got 61308 bytes (`fin/print.raw` in the work folder); the output was not rendered or checked.

## Seen only once
The hole flag 0x80; `?illegal quantity error` after S without 1/2; the film's `3` over `24` giving `34`; `Systemdiskette einlegen !` appearing
again at the end of a shaded Display (seen as the last screen of a run; fire then showed the picture); Korrektur, D.

## Worth retrying
Manual zoom (the frame showed only as a dot and the picture did not change when fired: the book's description may need the
stick held longer). A hole in a shaded picture. The film player with the frames made here. Printing (see explored.md).
