# Running and driving CAD GEM

Work folder `~/work/cad-gem-c64`: `cadgem.d64` (copy of the original), `roms/`,
`scripts/` (from `tools/` here), `shots/`, and our data disk `draw.d64`
(`c1541 -format "testdata,01" d64 draw.d64`). Display 153.

    tools/box bash ~/work/cad-gem-c64/scripts/start.sh   # wait 45 s

## Driving through the monitor (use this)

    tools/box timeout 300 bash SCRIPT     # SCRIPT begins: . $HOME/work/cad-gem-c64/scripts/m.sh

`scripts/` needs start2.sh, inner.sh, relay.py, e.sh, m.sh (copies in `tools/`). `fresh` starts the program.
The sandbox has no network, so inner.sh runs relay.py beside VICE and passes lines from `kb.fifo` to the monitor.
- `kb 'box\x0d'`: text into the keyboard buffer, nothing lost or repeated. `attach DISK` swaps drive 8, no dialog.
- `goto X Y`, `click X Y`, `menu X`: steer the arrow by reading sprite 0 ($D000, $D001, $D010). Top-row words
  need `menu` (arrow pushed to y 50). MCREATE MEDIT MVIEW MDISK, DLOAD DSAVE DFILES are their x.
- `newfig NAME`, `pt X Y Z`, `join_ r p r ...`, `stop_`, `save2 NAME [n]` (saves to draw2.d64), `reload DISK PICTURE`.
- RUN/STOP is still xdotool Escape. A script of 4 points, 4 lines and a save takes about 4 minutes.

The older joystick-and-xdotool notes follow.

Then, in a script run with `tools/box`, `. $HOME/work/cad-gem-c64/scripts/d.sh; focus`.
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
