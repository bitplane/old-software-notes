# CADPAK-64: how to start, drive and stop it (VICE 3.9 x64sc, in the box)

Work folder `$HOME/work/cadpak-64` (inside the box): `s1.g64`, `s2.g64` (working copies of the two G64 sides),
`roms/` (kernal, basic, chargen, 1541), `draw.d64` (our data disk, drive 9), `x/` (= the scripts in `tools/` here),
`shots2/`. Display 150. The four ROMs are those in the official VICE 3.9 source, `data/`.

**Use `tools/vc.py` + `tools/ctl.py` (below); the shell scripts are older and lose keys on a busy machine.**
Keep `s1.g64` a fresh copy: a copy that has had a file saved on it no longer starts.

    cp tools/{vc.py,ctl.py,boot.py} into the job folder's x/ ; then, in the box:
    timeout 600 python3 -I -u $HOME/work/cadpak-64/x/boot.py > boot.log 2>&1 &   # to the main menu, 3-8 min at load 100-250

- `ctl.py` runs inside the sandbox, starts x64sc with `-remotemonitor` and relays it to `mon.sock`. Keep its one
  connection open: VICE loops writing "Broken pipe" into vice.log for ever if the monitor connection is closed.
- `vc.py`: `k("di{R}")` types through the KERNAL buffer (nothing lost), `x("Tab")` holds a real key (C=, CTRL,
  F1/F5/F7: F7 through the buffer did nothing), `scr()` reads the text screen from memory, `shot()`, `cmd()`, `pt()`,
  `new()`, `save()`, `restore()`, `view()`. Put a script in x/ that does `from vc import *`. It runs in warp.
- Start it in the background and poll its log; one Bash call is cut off after about 3 minutes.
- `cmd()` retries with a space in between if the menu does not react. `save()` has hung once (see explored.md).

Older way:

- `tools/c64.sh` starts VICE (data disk on drive 9, printer 4 to `print.raw`). `tools/boot.sh` loads
  `kbcadpak-64` (keyboard version) and answers the start questions. `tools/d.sh` sends keys and takes
  screenshots. `tools/lib.sh` has `new`, `pt x,y`, `save NAME`, `waitmain`; `tools/st.py` tells from a
  screenshot whether VICE shows the main menu, a text screen or the drawing.
- Stop: Alt+Q in the window (started with `+confirmonexit`). The last file on a D64 shows as `*prg`,
  0 blocks, until VICE writes the track back: do another disk operation or quit with Alt+Q. Never kill after a save.
- Keys in VICE (symbolic map): **Left Ctrl = C64 CTRL** (keyboard drawing cursor); **Tab = Commodore key**
  (type coordinates); Left/Right/Up/Down = cursor keys; F1, F4 (= Shift+F3), F5, F7 as labelled.
- The computer was very busy (load about 270): hold keys 0.4 s, leave 0.5 s between, wait several
  seconds after every menu choice, and look at the screen. Keys sent while BASIC is still drawing a menu are lost.
  Do not send keys while warp (Alt+W) is on.

## Third pass: what worked best
- `tools/r3.py` (on top of `vc.py`): `cmd()` retypes after F1 when the menu ignores letters, `pic()`, `view()`, `save()`,
  `new()`. `tools/boot3.py` boots from a fresh copy of the disk image (`unpack/cadpak-64_s1[abacus_1987].g64` in the job
  folder -> `f.g64`) with our data disk `r3.d64` on unit 9. Screenshots go to `shots3/` (make it first).
  Run: `tools/box timeout 500 python3 -I -u $HOME/work/cadpak-64/x/boot3.py` (inside-box `$HOME`); boot takes 3-4 min.
- Then run short step scripts: `from r3 import *`. Keep each under about 3 minutes, or run it in the background.
- After any F7 view come back with F1, and if the next command is ignored, F1 again.
- A point in the zoom views and in MEASURE leaves a text screen, so `pt()` times out there: send the keys yourself.
- `stop()` in `vc.py` quits VICE with Alt+Q; Xvfb and openbox are in `xvfb.pid`, `openbox.pid`.

## By hand
`LOAD"KBCADPAK-64",8` then `RUN` (`LP*` light pen, `MO*` 1351 mouse). Printer type number, RETURN; wait about
a minute; `S` or `L` (printout size), RETURN, RETURN (paper size), RETURN (units), RETURN (units per inch).

## Finishing pass
- `tools/w.py` (on `vc.py` and `r3.py`): pauses x64sc at the end of every step script and resumes it at the start;
  `sh()`, `home()`, `slow()` (warp off, needed to steer the cursor: a held key repeats in warp). `tools/boot4.py` boots
  and pauses (data disk `w4.d64`). Run steps with `timeout` inside the box; at load 200 one typed point takes 20 s and
  more, so run long steps with `setsid ... &` and poll.
- From an F7 view: F5 then F1 (F1 alone sometimes leaves the picture up).
- Special font is `TE` `S`.
