# Model Universe in Caprice32

Emulator: the CPC kit (patched Caprice32, CPC 6128). See `programs/cpc-dr-draw/new/try/` for how it is built.
Work folder `~/tmp/oldcad-box/oc-JOB` with: `kit/`, `a.dsk` (a **copy** of side A), `b.dsk` (`kit/cpcdsk.py new b.dsk`),
and the files of `notes/tools/` (`start.sh`, `h.sh`, `mu.py`, `glyphs.json`). Put it all under `tools/box`.

    tools/box timeout 170 bash ~/tmp/oldcad-box/oc-JOB/start.sh        # ends at the MAIN MENU, keyboard control
    EXTRA='-O system.printer=1' ...                                     # printer output to printer.dat

By hand: `run"disc`, `y` (colour screen), `1` (program), wait 45 s, `k` (keyboard). `run"model2` is the other loader
(saves screen lines as `image.bin` instead of sending them to a plotter).

In a step script: `. $HOME/tmp/oc-JOB/h.sh` (needs JOB set if it isn't try-cpc-model-universe), then

- `python3 mu.py to:X,Y,Z anchor line del k:Down*7 k:Return s:2 shot:f.png`: `mu.py` reads the cursor's x, y, z
  off the screen and taps the cursor keys until they match. New digit shapes go into `glyphs.json`.
- `tomain` (from design mode), `msave NAME` / `mload NAME` (from the main menu; NAME on drive B),
  `todesign`, `op N` (design menu item), `dsave NAME` (from the design menu after an operation), `ctrlc`.
- Menu keys need about 1 s between them; a redraw after an operation takes several seconds, and keys typed during
  it are read later. Look at a screenshot when a sequence goes wrong.
- Shift+F3 writes a memory snapshot (`snapshot_*.sna`, 256-byte header then RAM) into the work folder: the program's
  texts and code are in it (`z80dasm -a -t -g 0x0C00` on 0x0C00-0x2A00, and 0x8000-0x9200).
- Quit: `cpc_quit` (F10). The disk file is written when the drive motor stops.
