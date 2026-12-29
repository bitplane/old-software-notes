# Running MiniDraft 1.10 in the workshop
Hatari 2.6.1, plain ST, 4 MB, mono 640x400, EmuTOS 1.4 (US), C: = WORK/hd (MINIDRAF.PRG, MINIDRAF.RSC, DRAWINGS/). Display :126. WORK = `~/work/minidraft-atari` as seen inside the box, which is `~/tmp/oldcad-box/oc-try-minidraft-atari` outside (setting MD_WORK). Do not use `~/tmp/oldcad-box/...` inside the box: it is a different, nested folder; WORK/rom holds the EmuTOS image.
From the workshop folder:
- `tools/box bash <this dir>/tools/start.sh` (starts Xvfb :126 and Hatari, autostarts the program), `.../stop.sh all` ends both.
- `tools/box python3 <this dir>/tools/drive.py home m:87,9 w:1 s:name` (commands at the top of the script; `r` is a long right click; `k:` keys by X name, e.g. `k:Control_L+n`, `k:Alt_L+l`, `k:F1`; Atari Undo = F12 or see below, Help = F11 in Hatari's default map).
- Menus drop on hover: move to the title (`m:`), then click the item. Titles at y 9: Desk 39, File 87, Edit 135, Graphics 199, Tools 267.
- Draw: choose a primitive, Space (Add), click points; right click stops.
- Printing goes to WORK/printer.bin (`--printer`).
- drive.py helpers: `p:X,Y` held click (needed to place things and for the icons), `gm:/tm:/fm:Y` menu items, `em:X,Y`, `f:A,B` fill dialog fields, `sv:NAME`, `ld:NAME`.
- Scripts in `tools/` take over from `../try/`; their default WORK is `~/work/minidraft-atari` (inside the box). The older scripts in `try/` use `~/tmp/oc-...` too but lack these helpers.
