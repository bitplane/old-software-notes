# Start and drive 3D Studio (CPC)
Kit and keys: the batch note cpc.md. Copy `kit/` into `~/work/cpc-cobra-3d-studio/`, the disk from `original/` to `prog.dsk` there (writable copy), and `tools/{run,boot,stop}.sh` to `scr/`. Display 168 is set in the scripts.

    tools/box timeout 110 bash ~/work/cpc-cobra-3d-studio/scr/boot.sh     # start, run"3d, wait for menu
    tools/box timeout 110 bash .../scr/run.sh .../scr/step.sh                                # step.sh uses: k KEYS, e SECONDS, typ text, s NAME (screenshot to shots/), pt name x y z
    tools/box timeout 60 bash .../scr/stop.sh

- Wait 1.2 s between menu keys (`k`), and screenshot the highlight before ENTER: submenu highlights vary.
- Load after boot: `k Down; e 16; e 3; typ NAME; e 3; e 14`.
- Animation part takes about 60 s to load.

## Scripted test set (31 Dec to 1 Jan)
notes/tools/dataset/: d.py (keys, screen waits, highlight finder; display 445), g.py (make, save and print one object), specs.py (the objects), batch.py, reopen.py (reload, print, picture, COPY), ani.py (animation from a fresh disk each time), play.py (reload and play), boot.sh. They sit in scr/ of a work folder with kit/ beside it.
- F9 switches the speed limit: fast while loading only, hold the key 0.3 s. A lost F9 leaves it fast and keys then repeat.
- Never run two of these scripts at once on one display.
- A face typed too soon after the last loses its first letter: wait for a still screen and check the cursor moved by 16 px per letter.
- A drawing is finished when "COPY Point ENTER" shows at lower left.
