# Review notes

## Run in the program
Loading with run"dim; creation with lines, quadrilaterals, an arc, 2 and 3 planes, two objects; factor, ALFA, INCZ; save, restart, reload; projection and turning; screen save; Cota (first two C presses); erase; new object; Dist between two points.
Proof pass (29 Dec): the guide's first drawing from start to reload; Amplia (zone K, 0; > for three steps, 3x; F); Desp, Text (Return, TAB, DEL, SHIFT+Down) and Impres in Proyec, printer output captured (testdata/PRINT.PRN); printer setup items 1, 2, 4, 5, 6, 7.

## From the manual or the listing only
Printer option 8 (pressed during the test print, so ignored); Amplia < and I, and more than three steps; LISTADO paging; negative arc height; BETA, GAMMA, INCX, INCY; the object limit of 20; .BAK on overwrite; loading the screen file from BASIC; New pl. refused after Proyec (manual; the listing shows no guard).

## Worth a retry
- How fine a single cursor press is: taps of 0.03 s moved about 2 units on a very busy machine.
- The tape version (cad-3d-tape.zip) was not tried. Only CAD3D.ZIP of the two disk archives was run.
- Scripts of the proof pass: ~/work/cpc-cad-3d/proof (p.sh has a cursor "goto X Y" that reads the coordinates off the screen).

## Rectify an earlier plane
Rectify plane 0 (R, 0, 0, INCZ -50, move point, C, E, T, INCZ 50), saved as SQ2. Plane 0 before [(-21.0, 19.0, 50.0), (19.0, 19.0, 50.0), (19.0, -19.0, 50.0), (-21.0, -19.0, 50.0), (-21.0, 19.0, 50.0)] after [(-21.0, 19.0, 50.0), (11.0, 19.0, 50.0), (19.0, -19.0, 50.0), (-21.0, -19.0, 50.0), (-21.0, 19.0, 50.0)] ; plane 1 unchanged: True
