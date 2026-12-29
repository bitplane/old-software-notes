# Running Real 3D 1.3 demo in the box

Copy `tools/*` to `~/work/real-3d/amiga/`. From the workshop folder:

    J=~/work/real-3d/amiga
    bash $J/build.sh                              # boot drive Real:
    tools/box timeout 60 bash $J/start.sh 159     # start, 12 s
    tools/box timeout 60 python3 $J/drive.py 159 sleep:8 185,241,1     # OK on the demo notice
    tools/box timeout 30 bash $J/stop.sh

Step scripts source `lib.sh` (set `D` for another display): `d` = drive.py, `m` = choose from the menus
(held right button through points), `mh NAME` = picture while highlighted, `shot`, `sheet`.

- Ask for a position 7 right and 2 below the thing you want (1024x768 screen picture).
- In one `d` call everything is keys or clicks: `m`, `q` there are key presses, not shell functions.
- Leave a rendered picture: right button held at 190,36 (`Control`), release on `Exit` at 215,94; then `EDITOR` at 654,521.
- Icons (click points), x = 774 808 841 875 909: row y=462 triangle rect circle prism cube; y=496 pyramid sphere cone cylinder hyperbol; y=530 cut-hyperbol lamp; y=565 lathe ...; y=634 Boolean operations.
- Hierarchy list: top name at 564,421, members every 24-26 pixels from y=447.
- File requester: drive names are DH0: (Real:) and DH1: (Results:).

Rendering candlescene is very slow on the plain A1200. Add `--amiga_model=A4000/040 --jit_compiler=1 --uae_cpu_speed=max` after the display number of start.sh: the whole picture in under 100 s. `@L` opens Load animation; then candlescene, OK, and Replace (160,147).
