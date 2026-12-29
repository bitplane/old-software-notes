# Checklist (all 29 December 2026; shots are in the work folder's shots/)

Source listing (`tools/box petcat -3 cad.prg`) read in full.

Menu
- [x] MENU heading: does nothing (listing 1220)
- [x] ALAPADATOK: six fields, down, RETURN, SPACE (alap2, ex-view). DEL ignored: typing 2, DEL, 0 gave 20. Up: listing only
- [x] PONTOK KOORDINATAI: reads DATA 8020.. silently; 999 ends
- [x] ELEK BEIRASA: reads DATA 9020.. silently; 0 pen up, 999 ends
- [x] RAJZOLAS: draws at once (draw, house); any key returns
- [x] ADATOK TAROLASA: 1 load (reload), 2 save (saved), 3 directory = SYNTAX ERROR IN 6300 (dir), SPACE back
- [x] KILEPES A PROGRAMBOL: VEGE, READY

Output choices (only with 5050 changed to `getkey fl$`)
- [x] 1 screen
- [x] 2 printer: nothing after the screen drawing (pl-2)
- [x] 3 plotter: plots to VICE's 1520, then SYNTAX ERROR IN 5820 (pl-3, plot-s). Seen once, with the sample house

Errors
- [x] HIBAS ADATBEIRAS: line along x, viewer (5,-30,0), main point (5,5,0) (trap-flat)
- [x] viewer y = main point y: cube from (30,5,20) to (5,5,5) drawn as from above (trap-side)
- [x] points-only loaded after a house: BAD SUBSCRIPT IN 5640 (trap-points), seen once
- [x] save over an existing name: no message, old file unchanged (cmp)
- [x] load a missing name: no message, IM and JM unchanged
- [x] after an error: `goto1010` then storage = FILE OPEN ERROR IN 6015; `close15:goto1010` works

Not tried
- limits of 300 points / 300 entries (listing: DIM 301)
- the stale picture after load without ALAPADATOK (listing: menu 5 does not clear FL)
- DLOAD from a real disk (program was injected)
