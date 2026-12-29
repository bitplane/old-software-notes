# Running ARKEY CAD 1.30 demo (Atari ST)

Hatari, mono ST (640x400), 4 MB, EmuTOS 1.4 US, `C:` = a host folder with the disk's files, `C:\ARKEYD.PRG` auto-started. Everything runs in the box.
```
tools/box bash programs/arkey-atari/new/notes/tools/start.sh        # display :165 (ARKDISP), work folder ~/work/arkey-atari (W)
tools/box bash programs/arkey-atari/new/notes/tools/d.sh home M:Par2/Grid w:6 s:name
tools/box bash programs/arkey-atari/new/notes/tools/stop.sh all
```
Screenshots: `$W/run2/shots`. Files written by the program: `$W/c2`.

Driving (`tools/drive.py`, commands at its top):
- `M:Menu/Item` picks a menu entry.
- To place a point: `m:X,Y w:.6 c:X,Y w:1.5`. A right click is `c:X,Y,3`.
- After a menu command wait 4-8 s (15 s for file selectors) before typing or clicking; input during a redraw is lost.
- In `Select Index !` click a number, then `k:Return` (not the OK button).
- `k:Escape` empties a prefilled field.
- At start: screen px to mm is about 18.2 mm per pixel, origin near pixel 322,210.
- File selector: click a folder, then the file, then OK (222,362); or just type a name and Return.

## On a very busy machine (load in the hundreds)
`tools/start-busy.sh` (frameskips 8, `--compatible off --cpu-exact off`) and `tools/drive-busy.py` (same commands as `drive.py`; `w:N` waits until N seconds have passed AND the emulator has used N*0.12 s of CPU, at most 8N; clicks are held longer). With `drive.py`'s fixed times, clicks were lost.
- A point: `m:X,Y w:1 c:X,Y w:4` (6-8 in Edit commands). Index dialog: click 1 at 172,176, then `k:Return`. Componenttype: Type 1 at 211,225. `OK` of the not-saved warning: 270,232.
- File selector: first file row y 181, rows 16 apart, x about 230; OK at 219,360; Cancel 325,360. It remembers the folder last used.
- Keep a script under about 170 s; put `timeout` inside the box.
- At load 100-200, wait `w:18` to `w:30` after a menu pick before looking for its box (`w:8` lost a height entry). The Height, Numeric and layer boxes open empty.
- A library component may wait for a second (direction) click before it is drawn, and until then other commands do not start.
