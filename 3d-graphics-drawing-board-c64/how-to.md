# Running it in the box (VICE x64sc)

Work folder `~/work/3d-graphics-drawing-board-c64`: four VICE ROMs in `roms/`, the D64 from the RAR
as `disk.d64`, the two scripts of `tools/` in `scripts/`.

    tools/box bash .../scripts/c64-start.sh try-3d-graphics-drawing-board-c64 126 /home/user/tmp/oc-try-3d-graphics-drawing-board-c64/disk.d64
    tools/box bash -c 'cd $HOME/work/3d-graphics-drawing-board-c64; bash scripts/drive.sh warp w:60 warp'

`drive.sh` commands: `j:DIR:SEC` joystick, `t:TEXT`, `k:KEY`, `s:NAME` screenshot, `m:ROW,COL` move the menu
highlight (checked against the screen), `G` go to the menu, `C` erase all, `S:NAME` save all. Leave VICE with Alt+Q.

- The machine was very loaded (load about 280): inputs got lost and one step took seconds. Check screenshots.
- `m:` must be followed by a pause before fire; fire on a number icon must be short (0.2 s).
- `G` from the cursor draws a junk line to get the arrow back, so erase before drawing.
- `S:` assumes the joystick is free and the menu reachable. The load loop tried at the end (`m:4,2`, fire, name)
  did not work: it left prompts open. Load by hand, one screenshot per step.

## Exact driving through VICE's monitor (second agent; use this when the machine is busy)

`tools/vm.py DISK SCRIPT` runs x64sc with `-binarymonitor` and runs everything in emulated time, so load cannot lose
inputs. Copy `vm.py` and `go.sh` into a subfolder `e2/` of the work folder (which holds `roms/`, `vicerc`), then

    tools/box timeout 175 bash .../e2/go.sh DISK SCRIPT

- VICE's "joyport set" had no effect here, so `patch()` rewrites the program's port read (`$BC29 lda $DBFF,X` ->
  `lda $02A7`) and `joy()` pokes that byte. It is applied after every `load SNAPSHOT`; after a `boot` call `py patch()`.
- Script lines: `boot 4`, `type LOAD"*",8` (capitals), `ret`, `w 90`, `type RUN`, `ret`, `w 95`, `py patch()`, `dump FILE.vsf`;
  then `load FILE.vsf`, `menu R C`, `fire`, `tap DIR N`, `j DIR SEC`, `goto X Y Z`, `tool N`, `s NAME`, `model TAG`.
- Send `tap right`, `tap left` before the first fire on a fresh start. `goto` moves by real joystick steps.
- `args ...` as a line adds VICE options (printer: `-iecdevice4 -device4 1 -pr4drv raw -pr4output text -pr4txtdev 0 -prtxtdev1 FILE`).
- The model in memory: points `$C400` (as in the file), lines `$CA00`, subpart ends `$CF00`; cursor `$BFC0` (x, -y, z).

## Real-time driving (writer's walkthrough)
`c64-start.sh` + `drive.sh` with `j:DIR:0.1` taps: one tap = one step (about 1 in 20 lost under load), menu holds of
0.2 s = one button. Export DISPLAY=:126 for any xdotool line outside drive.sh. The first input fixes joystick or
keyboard, so send no key before the first joystick move. Alt+Q quits without a question.
