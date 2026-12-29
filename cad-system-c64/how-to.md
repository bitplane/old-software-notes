# The CAD System V3.0D (C64): how to start, drive and stop it

All inside `tools/box`; work folder `~/work/cad-system-c64` (inside the box `~/work/cad-system-c64`).

## Once
- Program disk: `cbmconvert -D4o cadv3.d64 -a CADV3.ARC` (from `original/`). FastCAD: the same with FASTCAD.ARC.
- Blank data disk: `c1541 -format "data,01" d64 data.d64`. Four VICE ROMs in `roms/` (see the names in `tools/cad.py`).
- Run `notes/tools/cad.py` where it is (it finds the workshop's `tools/sandbox` from its own place; or set CADTOOLS).

## Run
    tools/box timeout 175 python3 -I programs/cad-system-c64/new/notes/tools/cad.py CMD...
    ... cad.py "start:data=data.d64" w:8 warp w:16 warp w:2 k:Return warp w:9 warp w:2 k:y warp w:9 warp w:6 s:menu   # boot, proven timing
    ... cad.py cmd:b clr p:40,40 p:120,100 save:hr:box                                                               # draw and save
    ... cad.py load:hr:box          # C=r, name, key, then 'b' to show the picture; screenshot shots/re_hr_box.png
    ... cad.py quit                 # Alt+Q (never kill it after a save)
Display 151 (CADDISPLAY), work folder CADD. Each call should stay under 3 minutes (about 4 drawings).

## The driver (`tools/cad.py`)
- `g:X,Y` / `p:X,Y` moves the crosshair to C64 screen pixel X,Y (0-319, 0-199; the program's own coordinates, as ENQUIRE shows) by
  looking at the screen and nudging the joystick; `p` then fires. It only finds the **black crosshair**, not the box cursors of
  zoom, stamp, window, RLE and figures: move those with `h:left+up:1.2`, then `f`.
- `cmd:k` types a command key and warps while it loads (`cmd:c-w` = C=w; capitals = shifted). `ww:N` waits N s warped.
- `clr` = shift+Home (CLR). `k:BackSpace` = DEL, `k:backslash` = pound sign, `k:End` = left arrow. C= is host Tab.
- Screenshot mapping: 720x544 window client; C64 pixel (x,y) is at (60+1.875x, 95+2y). Absolute origin from `xwininfo`
  (xdotool's geometry is 19 px off).

## Timing traps
- Keys typed while something loads or draws are lost or queued: wait. Filled discs take 20 s or more to draw; a save of 33 blocks
  about 30 s of C64 time. The driver's `save:` waits for "Press a key".
- VICE writes the d64 back late: `c1541 -list` may show `0 ... *prg` until the next disk access or quit.
- After a boot, check with a screenshot that the main menu is there before going on.
- Reopened pictures of many files: put them on a d64 for drive 9 (`start:data=drawings1.d64`) and loop over `load:hr:NAME`
  (about 30 s each). `load:dd:four`, `load:jj:four`, `load:rle:four` for the other types.
- FastCAD: `start:disk=fast2.d64 boot=fastboot` (disk made from the `unar` files with `c1541 -write`).
- Printer options `-pr4drv mps803` fail for want of the printer charset ROM (`PRINTER/` in the official VICE tarball).

## Added in the second round
- Driver ops `qs` / `ql`: VICE quicksave / quickload (Alt+F11 / Alt+F10), with the sound warning dismissed. A snapshot also
  restores the disk, so files saved after `qs` are gone after `ql`. `bg:X,Y` moves a box cursor (zoom, stamp, window); it taps
  no keys, because digits leave zoom. Left arrow is `k:End`. `underscore` is not left arrow.
- Printer: copy `vice-3.9/data/PRINTER/mps803*` (official tarball) to `vd/PRINTER/` and add to the start options
  `-directory $W/vd:$$ -iecdevice4 -device4 1 -pr4drv mps803 -pr4output graphics -pr4txtdev 0`; `print.dump000.bmp` in the work
  folder is written on quit.
- FIGURE DRAW: needs the repaired copy (guide, section 11); `fin/fdfix.d64`, `start:disk=fin/fdfix.d64 boot=fd`.
- Scripts of this round: work folder `fin/s*.sh`, `fin/g*.sh`.
