# Hi-Eddi Plus: how to run it in the workshop

VICE 3.9 x64sc in the box. Work folder `~/work/hi-eddi-plus` with `roms/` (kernal-901227-03, basic-901226-01,
chargen-901225-01, dos1541-325302-01+901229-05), `disks/a.d64` (copy of HIEDDI_A.D64 from `original/hi-eddi-plus.zip`), `disks/b.d64`
(side B), `disks/data2.d64` (`c1541 -format "data,01" d64 data2.d64`).

    tools/box bash ~/work/hi-eddi-plus/scripts/start.sh 135      # = tools/start.sh here; wait ~30 s
    cp tools/drive.sh tools/sheet.py WORK/                                        # then, inside the box:
    bash drive.sh k:j w:2 k:j w:2 k:j w:25 s:start                                # FARBE J, MENUE J, LOESCHEN J; loads the tablet
    bash drive.sh k:space k:l go:20,20 k:Return go:120,60 k:Return s:line         # go: = HOME, then cursor keys; Return = fire
    python3 -I sheet.py shots/sheet.png start line                                # several screens on one picture

- Disk change: `k:Alt_L+8`, then `xdotool type` the full path in the dialog, Return (the dialog keeps the focus). Put the program disk
  back before commands that load from it (zoom needs nothing; C=+P loads `over2`; MENUE loads at start).
- Quit: **Alt+Q** (start.sh sets +confirmonexit). Files saved by the program show as `*prg`, 0 blocks, until VICE is left that way.
- Stop only your own: `kill $(cat vice.pid)`, then openbox.pid and xvfb.pid (inside the box).
- `tools/menukeys.py`: prints the tablet's key table from `menue` and `menuemaker` (needs `ex/a/` = files extracted with c1541, names as there).
- `tools/bmp.py FILE OUT.png`: hi-res picture file to PNG.
- Many key taps are slow (0.3 s each): keep one drive.sh call below ~300 taps or run it in the background.
- `DISK=work.d64 bash scripts/start.sh 135` boots from another disk image in `disks/` (a copy of a.d64 with the large files
  deleted and test files written by c1541 avoids all disk changes).
- `drive.sh` now holds keys HOLD=0.1 s with GAP=0.22 s: longer holds repeat in the program.
- Screenshot mapping: C64 pixel (x,y) is at (60+1.875x, 94+2y) in a `s:` shot.
