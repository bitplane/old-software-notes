# Giga-CAD 1.0 guide: what stands behind it (29 December 2026)

"Article" = 64'er SH 6/86, https://www.64er-magazin.de/SH8606/gigacad.html. "Listing" = the uncompiled BASIC on the
disk. The marks are in `explored.md`.

## Tried in the running program
- Boot, main menu, every menu's wording.
- Worked example from an empty program with corners set by the joystick (VICE keyset; the program's variables only
  read, never written): tilt, save `wuerfel`, shade, save picture `bild1`, quit, restart, load both. All worked.
- Cursor: tap = 1 unit; hold 0.25 s ~9, 0.5 s ~24, 1 s ~90. One 0.2 s press of fire in four was not taken.
- Pyramid paragraph: works. `Anzahl der Facetten ?` has no default (guide corrected).
- Editor: Fläche (square, triangle), `+`, `*`, `←`, `CLR`, `L` on a new surface; Zeichnen; Löschen A and D;
  Makro H, E, B, D.
- Form: keys 1-6 and 0. Disk: save and load of objects, load of pictures, after restarts.
- Darstellen: wire frame, hidden line, shading, wire frame with perspective. Picture viewer: `S`, `←`.
- Modi: light moved to 500,200,300, multicolour, cut plane at Y = 0, one picture each
  (`shots/proof-light-multi-cut.png`: top default light and moved light, bottom multicolour and cut).
- 4-fold picture of `cuberot`, shaded, to the end: pieces 1-4 saved after about 45 min C64 (first two ~15 min).
- Film (Z-axis turn, wire frame); CAD.MOVIE A, H; CAD.HARDCOPY A, B to a printer file; Zoom C.

## Only from the article or the listing
Joystick steps on the symbols; `F1`; keys 7-9, factor -1; `L` and `C` in Fläche; 30-corner and 63-name limits;
Löschen B, C, E; Makro A, C, F, G; disk C, D, F; Zoom A, B, D, E; picture keys except `S`; double modes,
intersection lines; 10-fold pictures; printing large pictures; other film motions, Film ergaenzen, frame option;
coordinate and capacity limits; printer interfaces and drivers.

## Seen once only
- Rendering times (emulated PAL C64, true drive, VICE cycle counter, warp; polled, so +-30 s). This run: tilted
  example cube 348 s; `cuberot` shaded 502 s, moved light 587 s, multicolour 351 s, cut 503 s. Earlier run: about
  14 min for the 1.5 times cube shaded, 12 with hidden lines.
- The missed press of fire.
- How to leave the film while it plays. `File - Name` in Makro B keeps the tail of the offered name.
- `Diskettenfehler : 62 ,file not found` with a film disk left in.

## A reviewer should retry
- The worked example's times for a 1.5 times cube (this run's `cuberot` was quicker than the earlier figure).
- What the screen asks for when a large picture is finished.
- Makro F/G and A with `ma.teilfel`. Format of `ma.` files (read off one file only; no reader).
