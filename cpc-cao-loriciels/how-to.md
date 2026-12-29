# Running C.A.O. (Loriciels) in Caprice32

Emulator and kit: `~/tmp/sonnet-batch/cpc.md` (Caprice32, patched to write disks back). CPC 6128.
Work folder `W` (set in the scripts), display 146. Copies of the two disks as `disks/A.dsk` (Mode 1), `disks/B.dsk` (Mode 2),
an empty data disk `disks/data.dsk` (`python3 -I kit/cpcdsk.py new disks/data.dsk`) goes in drive B.

- Start: side A `run"caocolor`, side B `run"highcao`. About 20 s to `COMMANDE ?`.
- `tools/box timeout 110 bash $W/restart.sh [diskA] [diskB] [loader]` quits and starts again (screenshot `shots/start.png`).
- `tools/box timeout 900 bash $W/drv.sh NAME 'step|seconds' ...`: `TEXT|s` types and presses Return, `=TEXT|s` types only,
  `!Key|s` taps an X key, `^Key:hold|s` holds it. One screenshot per step, `shots/NAME-i.png`. `lib.sh` has `node x y z` and `save NAME`.
- `sheet.py out.png cols files...` makes a contact sheet. `ramdump.py OUT` copies the CPC's 64K RAM out of the running emulator.

## Traps when driving it
- Commands must be in capitals. In `cpc-drive.sh` the Shift delays in `stap` were lengthened (0.1 s / 0.25 s); with the old ones
  a digit after a capital came out shifted (`SQ3LINK` became `SQ#LNK`).
- Know which screen you are on: the editor takes letters as keys, the SYS screen swallows what you type.
- After an emulator restart the first `SYS`: three Returns reach the name field.
- ESC (X `Escape`) leaves the editor, DEL (`BackSpace`) redraws, CLR (`Delete`) is not used.
- Screenshot after `run"caocolor` in every script (restart.sh does; cpc-start.sh by itself does not): a lost key sends the whole
  script into BASIC. Check `cpcdsk.py` after the first SAV of a run: one first SAV left no file.
- Never `LOD` a name that is not on the disk: all cells become junk.
