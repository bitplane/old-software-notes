# Running and driving CAD GEM

Work folder `~/work/cad-gem-c64`: `cadgem.d64` (copy of the original), `roms/`,
`scripts/` (from `tools/` here), `shots/`, and our data disk `draw.d64`
(`c1541 -format "testdata,01" d64 draw.d64`). Display 153.

    tools/box bash ~/work/cad-gem-c64/scripts/start.sh   # wait 45 s

## Driving through the monitor (use this)

    tools/box timeout 300 bash SCRIPT     # SCRIPT begins: . ~/work/cad-gem-c64/scripts/m.sh

`scripts/` needs start2.sh, inner.sh, relay.py, e.sh, m.sh (copies in `tools/`). `fresh` starts the program.
The sandbox has no network, so inner.sh runs relay.py beside VICE and passes lines from `kb.fifo` to the monitor.
- `kb 'box\x0d'`: text into the keyboard buffer, nothing lost or repeated. `attach DISK` swaps drive 8, no dialog.
- `goto X Y`, `click X Y`, `menu X`: steer the arrow by reading sprite 0 ($D000, $D001, $D010). Top-row words
  need `menu` (arrow pushed to y 50). MCREATE MEDIT MVIEW MDISK, DLOAD DSAVE DFILES are their x.
- `newfig NAME`, `pt X Y Z`, `join_ r p r ...`, `stop_`, `save2 NAME [n]` (saves to draw2.d64), `reload DISK PICTURE`.
- RUN/STOP is still xdotool Escape. A script of 4 points, 4 lines and a save takes about 4 minutes.

The older joystick-and-xdotool notes follow.

Then, in a script run with `tools/box`, `. ~/work/cad-gem-c64/scripts/d.sh; focus`.
- `main create|edit|view|disk`, `item load|save|scratch|files`, `ed points|lines|list|add|delete`
- `pt X Y Z` (waits for each prompt), `a KEY...` (join mode), `name_ NAME` (swap disk, save, swap back),
  `loadfirst`, `restart_`, `shot NAME`
- Stop: `kill $(cat vice.pid)` after the data disk has been detached (attach another), or Alt+Q.

Traps
- "Lost keys" in the save test were not lost: an out-of-range value is rejected and the prompt clears.
- Joystick timing is not repeatable. Horizontal holds under 0.3 s may not move at all while a figure is
  on screen. Take a picture before pressing the button. The `main`/`ed` timings often need checking.

- At the first `X=` of a new figure wait 6 s before typing, or the first characters are lost.
- `tools/e.sh` (source instead of d.sh) holds keys longer and its `attach` waits for the dialog; `fresh` restarts with warp on while loading.

## The one-of-each set (`tools/data-set/`, work folder `oc-data-cad-gem-c64`, display 448)

`tools/box timeout 900 bash ~/work/cad-gem-c64/scripts/draw.sh NAME...` makes and saves,
`reopen.sh NAME...` loads, photographs and prints the lists. `main.hash` in the work folder is the md5 of
the main-menu window crop (`h` in l.sh) and `main.ref.png` an emulator screenshot of the main menu.

- The arrow can be put anywhere without the joystick: write sprite 0 in the monitor (`> d010 00`, `> d000 xx yy`).
  The top row answers at y=50. In a submenu the highlight only follows when the joystick moves: nudge it.
- A monitor `undump` of a snapshot leaves the keyset joystick dead: restart VICE instead (about 20 s in warp).
- Typed input goes through `keybuf`. Warp may stay on while typing, not while steering with the joystick.
- Printer: `-iecdevice4 -device4 1 -pr4drv ascii -pr4output text -pr4txtdev 0 -prtxtdev1 FILE`. The file is
  sometimes only partly written while VICE runs.
- From the EDIT menu, press the button with the arrow at the bottom of the screen to get back to the main menu.
- VIEW > DISTORT > WIDTH and DEPTH do not take a click on a teleported arrow (HEIGHT does).
