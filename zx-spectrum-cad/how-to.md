# Spectrum C.A.D.: run and drive it

Fuse 1.6.0 in the box, 48K, Sinclair `48.rom` (see the Spectrum notes), display 170, work folder `~/work/zx-spectrum-cad` with `48.rom`, `prog.tzx` (the unzipped original) and the scripts in `scripts/`.

- Start: `tools/box env OLDCAD=<workshop> timeout 60 bash .../start.sh`, then `d.sh k:j c:Control_L+p c:Control_L+p k:Return s:13` (LOAD ""). `SNAP=file.szx` starts from a snapshot with the program loaded (took under 5 s).
- Drive: `d.sh` (commands at its top). `run.sh NAME ...` also makes a picture sheet.
- Move the cursor with PC arrow keys for the minus directions, not Shift+digit chords: chords sometimes repeated. Leave 0.35 s after each move: the model is redrawn.
- State: save an `.szx` snapshot (F2) and `mem.py FILE.szx` prints cursor, points and lines from memory.
- Test drawings: `gen.py out/cmd`, then `make.sh NAME...` (starts from `aa/base.szx` through Fuse's file dialog, so it needs Fuse to have used that dialog once before; a long batch needs more than one 9-minute run). `reopen.sh` loads every file again after a restart (about 4 minutes).
- Listing: `tzx.py prog.tzx blocks/` then `bas.py blocks/b02.bin 1711`. Code: block b06, starts 49680, entry 50000; `z80dasm -a -t -g 0xC210`.
- Stop: F10, Return; then kill the openbox and Xvfb ids in the `.pid` files.

The scripts in this folder had the workshop path replaced by `$OLDCAD` after their last run.
