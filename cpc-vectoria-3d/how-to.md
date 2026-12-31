# Running and driving Vectoria 3D here

- Emulator: Caprice32 kit as in the workshop CPC notes, CPC 6128. Work folder ~/work/cpc-vectoria-3d, display 100.
- The program is a CP/M .COM on a data-format disk, so it needs a CP/M Plus system disk (cpm.dsk here). That disk is not among the
  originals: it was copied from ~/work/cpc-dr-draw/w2/dl/CP-M_Plus.dsk, fetched by the DR Draw job.
- b.dsk = copy of the original DSK (unmodified image, protection track included). It passes the program's disk check in drive A, also after
  the emulator has written saved files back into it.
- `tools/box timeout 180 bash $PWD/tools/vstart.sh` (copy the scripts into the work folder): boots CP/M, puts b.dsk in A with the F1
  menu, runs `vectoria`, stops at the main screen. The file is picked by its row in the F1 list: keep only b.dsk, cpm.dsk, data.dsk,
  prog.dsk in the folder.
- `tools/box timeout 400 bash $PWD/v.sh "m 7; m 2; t name; w 2; k Return; w 5; t o; w 15; s shot"` drives it (see vec.py). The pointer
  moves one step per arrow press; vec.py finds it by comparing screenshots and walks to the target. Slow: 3-10 s a move.
- Menu entry N is at y = 90 + 32 N, x = 676 (screenshot pixels). View centres: face (210,177), side (502,177), top (210,370).
- A Return right after typed text is sometimes lost: `w 2; k Return`.
- Stop: kill the ids in cap32.pid, openbox.pid, xvfb.pid inside the box.
- Quicker than vec.py: notes/tools/drv.py "KEY KEY*N s:name w:sec t:text" (menu rows are digit keys, i/k jump to views). Run it from
  d.sh: `cd work; DISPLAY=:100 timeout 560 python3 drv.py "$1"`; shots go to sh/. Keep a script under 175 s: keys left half typed after a
  timeout upset the next run. Waits of 5 s after a menu, 15 s after a load, 25 s after a save, on a very busy machine.

## Faster and repeatable: the step-list emulator (31 Dec)
`new/film/tools/caprice32-film.patch` gives a Caprice32 that plays a list of keys with no window and no speed limit (a drawing takes 3-5 s
and every run gives the same result). `tools/make_set/` drives it: `vg.py` (commands), `set.py` (the drawings), `draw.py`, `run.sh`,
`batch.sh`, `reopen.sh`, `print.sh`. Menus need about 3 emulated seconds before the next key, a big revolve 90; after `->`, wait 2.5 s
before Return or the Return is lost. Copying an object needs `fin` twice afterwards, choosing one (nuobj) three times.
