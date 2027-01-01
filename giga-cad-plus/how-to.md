# Starting and driving GIGA-CAD Plus (VICE x64sc, in tools/box)

Work folder `$HOME/work/giga-cad-plus` (inside the box): `roms/` (KERNAL, BASIC, chargen, 1541), `disks/system.d64` (copy of GIGCAD1.D64), `scripts/` (copies of `tools/` here). Display 132.

- Start/restart to the start menu (about 2 min): `tools/box timeout 250 bash $HOME/work/giga-cad-plus/scripts/go.sh`. It makes `disks/work.d64` (system disk without four sample objects, so there is room to save), runs `start.sh`, waits, presses fire on the title picture. `start.sh` needs `SHOP` set to the workshop folder: run it as `tools/box timeout 250 env SHOP=$PWD bash .../go.sh` from the workshop.
- Drive: `tools/box timeout 180 python3 -I scripts/g.py CMD...` (run from the work folder). `go:X,Y` moves the cursor to screenshot pixel X,Y by looking at the screen; `c:X,Y` clicks; `m:X` clicks a menu-bar item; `j:DIR:SEC`, `f`, `k:KEY`, `t:TEXT`, `w:SEC`, `s:NAME` (to, `warp`, `where`. `TOL=0` asks for the exact pixel.
- Stop: **Alt+Q** (`k:Alt_L+q`) after any save, or the file stays unclosed. `stop.sh` kills only the VICE whose pid is in `vice.pid`; use it only when nothing was saved. Xvfb and openbox pids are in `xvfb.pid`, `openbox.pid`.

- Once per X server, `keys.sh`: it gives `+`, `@`, `*` keycodes of their own. VICE's C64 keys on a host US layout:
  **←** (ends a surface) = `End`, **↑** = `asciicircum` (untried), `<L>` = `l`, CLR/HOME = `Home` (Shift+Home clears).
- `g.py` also has `h:KEY:SEC` (hold a key, `Shift_L+Home` allowed). Hold command keys 0.5 to 1 s.
- After every command wait for the redraw with warp (`warp w:30 warp w:4`): keys sent while it is busy are lost.
- A menu click that does nothing: the cursor sat just under the bar. Use `go:X,118 j:up:0.5 f` instead of `m:X` (needed after a restart).
  Menu x positions: start menu Editor 100, Form 182, Disk 252, Zoom 320, Info 392, Display 478, Spezial 585, Modi 675;
  editor Flächen 110, 3D-Editor 225, Korrektur 354, Form 462, Makro 545, Disk 621, Exit 680.
- After Editor or Exit the screen is blank for a while (loading); warp through it.

Joystick in port 2: keypad `/` up, `*` down, `-` left, `+` right, Enter fire.

## Traps in driving
- Screen: 1 C64 pixel = 2 screenshot pixels. In screenshot coordinates the canvas is x 66-702, y 114-494, the menu bar y 96-112.
- `vicerc` turns the CRT filter and smoothing off (`VICIIFilter=0`, `VICIIGLFilter=0`); the cursor finder needs that.
- Warp: loading is slow without it, but with warp on the cursor jumps hundreds of pixels per tap. Toggle it off before moving.
- While a surface is being drawn the line from the last point to the cursor is redrawn slowly, fire presses shorter than about 0.5 s can be missed, and the cursor is **not stopped at the screen edge**. A long push takes it far off screen and it needs as long a push to come back.
- Menu choices: cursor centre must be inside the bar (y about 104). `m:X` goes to y 118 and nudges up; check the result.
- `g.py`'s cursor finder can lock on to crossing lines (editor's view dividers) or lose the cursor in the menu bar. Look at a screenshot when something does not react.
- Killing a driving script mid-press leaves the key held down on the X server: release with `xdotool keyup KP_Add` etc.
- Check for `timeout` inside the box (`tools/box timeout N ...`).

## Learned by the third explore agent
- A full start takes about 2 min, a chain of 5 to 8 `g.py` steps 1 to 3 min on a busy machine. Keep chains short of
  `timeout 178`: a killed chain stops in the middle and may leave a key held (`xdotool keyup KP_Divide KP_Enter Alt_L End`).
- `g.py` loses the cursor when it sits on the rotation axis (`cursor not found`): look at a screenshot, then `f`.
- `keys.sh` now also gives `:` its own keycode (needed for disk commands); `t:` handles `=` and `*`.
- `ob.*` files can be read off `disks/work.d64` with c1541 while VICE runs, once the program has moved on.

## Snapshots, so that no experiment boots again (fourth explore agent)
Work subfolder `ex4/` with `lib.sh` (copy: `tools/snap-lib.sh`), `vsf2d64.py`, `start.sh` and `keys.sh`. Source `lib.sh` in a step script.
- Boot once, load an object, then `keep base` (Alt+F11 quicksave to `home/.config/vice/C64SC.vsf`, copied to `ex4/base.vsf`).
  `back base` restores it (Alt+F10) in seconds. `start2.sh` is `start.sh` with `-sounddev dummy -8 disk` and no autostart.
- After a restore VICE opens "VICE Error: Sound ..." which swallows all input; `shut` closes it.
- **A snapshot contains the disk.** After a restore, files the program saves go only into the emulator's copy, not into the
  `.d64`. Get them with `keep s1; python3 -I ex4/vsf2d64.py ex4/s1.vsf ex4/s1.d64` (683 of 683 sectors), then `c1541 s1.d64 -read "ob.NAME,s"`.
  (`grab s1 "ob.NAME,s"` in lib.sh does this.)
- **Warp left on** (a toggle lost, or a script killed by its timeout) makes the cursor jump off screen: `cursor not found`.
  `g.py` now has `won` and `woff`, which read the warp light in the status bar; use them instead of `warp`.
- `menu X` = `go:X,118 j:up:0.5 f`. Editor bar x: Flächen 110, 3D-Editor 225, Korrektur 354, Form 462, Makro 545, Disk 621, Exit 680.
- C64 ↑ is `asciicircum` once it has its own keycode: `xmodmap -e 'keycode 195 = asciicircum asciicircum'`.

## The book

Stefan Vilsmeier's "3D-Konstruktion mit GIGA-CAD Plus auf dem C64/C128" (Markt & Technik, 1986) is the program's manual. Scan and text: https://archive.org/details/giga-cad-plus-auf-dem-c-64-c-128
