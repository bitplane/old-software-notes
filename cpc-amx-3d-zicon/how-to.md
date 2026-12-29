# AMX 3D Zicon in Caprice32 (in the box)

Kit: copy of ~/work/cpc-dr-draw/kit, plus `tools/caprice32-amx-middle.patch` (PageDown = joystick line 9 bit 6, the AMX middle button = **Move**; without it several screens can't be left). Rebuild: copy that job's build/caprice32 (already has the autosave patch), apply the hunk, `make -j8 APP_PATH=$PWD`, copy cap32 into your kit.

- `tools/start.sh` restarts to the main screen (~55 s), A = copy of the program disk, B = blank data disk, joystick emulation on.
- X = Execute (key 77), Z = Cancel (76), PageDown = Move (78), arrows move the pointer.
- `tools/zp.py`: finds the arrow in a screenshot and steers it (`goto`, `menu(header_x, row)`); `tools/zz.py` runs a list of steps; `tools/batch.sh list` runs one fresh start per line.
- Menus show no pointer. Header x: disk 140, utilities 448, status 560, output 660; open at y=112. Bottom icons at y=450, x = 88,120,...312 (rotate/zoom), 353..449 (move), 488 disk, 520 centre, 552 magnify, 584 lasso, 616 "1", 648 "2", 680 bin.
- In joystick mode z, x and the arrows don't type (a name "box" arrived as "bo"): zz.py switches joystick off (F7 F7) for those.
- Button presses also put characters in the CPC key buffer (Cancel = Return), which later prompts read.
- `tools/detok.py FILE` lists a Locomotive BASIC file. All of the program is BASIC (ZICON+.RXM).
- Recovery at "Ready": keypad 0 types `goto 40`.
- Second pass: `tools/ops.py` (in the work folder, beside `zzp.py`) steers and presses (`m:x,y`, `x:`, `z:`; env P = press length, W = wait). Point selection: aim the arrow tip 5 px right of and below the point; object (X,Y) is at screenshot (389+X, 285-Y).
- Leftover characters answer prompts: drain by pressing Move ~30 times while the program waits at CALL &BB18 (Sketch). Look at a screenshot before typing.
- After Colours turns the screen dark, `zp.py` no longer finds the arrow or highlights: restart.
