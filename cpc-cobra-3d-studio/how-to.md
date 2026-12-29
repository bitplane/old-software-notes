# Start and drive 3D Studio (CPC)
Kit and keys: the batch note cpc.md. Copy `kit/` into `~/work/cpc-cobra-3d-studio/`, the disk from `original/` to `prog.dsk` there (writable copy), and `tools/{run,boot,stop}.sh` to `scr/`. Display 168 is set in the scripts.

    tools/box timeout 110 bash $HOME/work/cpc-cobra-3d-studio/scr/boot.sh     # start, run"3d, wait for menu
    tools/box timeout 110 bash .../scr/run.sh .../scr/step.sh                                # step.sh uses: k KEYS, e SECONDS, typ text, s NAME (screenshot to shots/), pt name x y z
    tools/box timeout 60 bash .../scr/stop.sh

- Wait 1.2 s between menu keys (`k`), and screenshot the highlight before ENTER: submenu highlights vary.
- Load after boot: `k Down; e 16; e 3; typ NAME; e 3; e 14`.
- Animation part takes about 60 s to load.
