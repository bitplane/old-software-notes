# Running Cad Master (TI-99/4A) in the box

MAME 0.285 `ti99_4a`, no display needed (`-video none`), no network (tools/sandbox).

Files wanted in a work folder W (default ~/work/cad-master-ti99): `scripts/` = the files in `tools/`;
`emu/roms/` (console, GROM, disk ROMs); `emu/editass.rpk`; `emu/disk1.dsk` = a copy of the original .dsk.

- ROMs: `tools/mkroms.py` builds them from 994AROM.BIN, 994AGROM.BIN, DISK.BIN (github.com/tursilion/classic99, roms/)
  and the TOSEC Editor/Assembler .g file. DISK.BIN's first 4K is fdc_dsr.u26, second 4K u27 (MAME warns about u27; works).
- rpk: zip of phm3055g3.bin and layout.xml (`<pcb type="standard"><socket id="grom_socket" uses="grom"/></pcb>`).
- Start: `tools/box timeout 90 bash $W/scripts/start.sh` (leaves MAME stopped with SIGSTOP).
- Drive: write commands to a file, `tools/box timeout 200 bash $W/scripts/do.sh FILE` (continues, runs, stops it).
  Commands (drive.lua): key K [gap [hold]] (frames), type TEXT, wait N, png NAME, dump NAME (video RAM),
  menu N (bar on Draw at start; 1-5), quit.
- Several fresh sessions in a row: `make-tests.sh N...` runs `scripts/sN.txt` each.
- A session file starts: wait 200 / key SPACE 100 / key 2 120 / key 5 120 / type DSK1.CAD1 / wait 30 / key ENTER 2000.

Driving traps
- Letters: send SHIFT+letter (capitals). Hold 14 frames for the menu, 40 for CTRL and FCTN keys: the program polls slowly.
- Cursor: hold 60 frames = about 72 dots; far slower with auto measure on.
- Bar stays where last used; after FCTN 9 from the drawing it was on Draw.
- Load/Save: wait 2500 frames. The disk image is written when MAME quits.
- screen:pixel() in Lua was not reliable with -video none; use png or dump.
