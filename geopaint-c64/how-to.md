# geoPaint in the box (VICE 3.9 x64sc)

Work folder `$HOME/work/geopaint-c64` (inside the box). Copy `notes/tools/*` to `ex/` there; set `OLDCAD` in `start.sh` to the workshop folder. Change the display (154) in `start.sh` and `lib.py`.

Needs: `roms/` (four VICE ROMs, see c64.md), `vd/vice-3.9/data/PRINTER` from the VICE source tarball (Debian's vice lacks the MPS-803 ROM), and disks `ex/boot.d64` (copy of GEOS64.D64) and `ex/paint.d64` (our data disk, made in GEOS as in the guide).

- Start: `tools/box bash ex/start.sh BOOT.d64 DATA.d64` (absolute paths). Drive 8 boot, drive 9 data, MPS-803 printer as device 4 writing `pr/print.dumpNNN.bmp`, joystick in control port 1, remote monitor on loopback inside the sandbox, relayed by `relay.py` to the unix socket `ex/mon.sock`.
- Drive: `tools/box env T=300 bash ex/run.sh step.py` with the helpers in `lib.py`. `quit.py` = Alt+Q (always quit that way).
- **The pointer is set by writing GEOS mouseXPos/mouseYPos ($3A/$3B, $3C)** through the monitor: exact and instant. geoPaint notices some changes only after a joystick tap (`nudge`, used by `click`). Fire is the keypad Enter.
- Disk swaps: `mon('attach "path" 8')`; the same image cannot be in both drives. Then deskTop: disk > open.
- `lib.py` coordinates are screenshot pixels: C64 x = (sx-60)/1.875, y = (sy-95)/2.
- Scripts with many moves run longer than 180 s; wait for them.

- Open-dialog list names sit at screenshot x about 266 (rows 237, 265 ...). After a killed script the monitor relay can stop answering: restart VICE.
- `c1541 -geoswrite file.cvt` puts a test file back on a disk; a disk attached at start stays in the drive until you `attach` another, so copy the image that was really in it.
