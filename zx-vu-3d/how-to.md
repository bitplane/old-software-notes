# VU-3D: how to run and drive it

Fuse 1.6.0 (`fuse-emulator-sdl`) in the box, ZX Spectrum 48K, Sinclair `48.rom` (from `shared/screening/cad-screen-3/root/usr/share/spectrum-roms/`).

Work folder `W` (default `$HOME/work/zx-vu-3d` inside the box), display `D` (156). Copy `tools/*.sh` and `mktape.py` to `$W/scripts/`, `draw-lib.sh` to `$W/draw/lib`, `48.rom` and side A of the tape (as `vu3d-a.tzx`) to `$W/`. Run everything with `tools/box timeout N bash ...`.

| Script | Does |
|--------|------|
| `start.sh [TAPE]` | Xvfb, openbox, Fuse with the tape inserted (`FUSEOPTS` adds options) |
| `load.sh [TAPE]` | Restart Fuse and type `LOAD ""` |
| `d.sh CMD...` | keys: `k:X` press, `h:X` hold 0.4 s, `c:A+B` chord, `t:TEXT`, `r:X*N`, `s:SEC`, `p:NAME` screenshot |
| `mv.sh KEY N` | hold Caps Shift + KEY for N slow steps (0.2 s each; exact enough for long moves, check the data line) |
| `save.sh NAME` | from the main menu: clear the tape, Save, write `out/NAME.tzx` |
| `make.sh NAME` | load, Create, run `draw/NAME` (bash, sources `draw/lib`), Quit, save |
| `mod.sh NAME KEYS...` | load `boxclosed` from `combo4.tzx`, Modify, keys, Quit (`Q=` to leave out the q), save |
| `mktape.py OUT PROG.tzx DATA.tzx...` | one tape with the program and data files, so that Load by name finds them |
| `quit.sh` | F10, Return |

- Load a saved model: append it to the program tape with `mktape.py`, `load.sh` that tape, then `2`, ENTER, name (first screen) or main menu `3`. Later files: main menu `2` (Abandon), then `3`, in tape order.
- Menus take a number and `Return`; banner commands take one letter.
- Cursor keys are the digits 5 6 7 8. With Shift: slow.
- Fuse's printer: `FUSEOPTS="--printer --zxprinter --graphicsfile print.pbm"`.
- Trap: the answer to "press any key" must not be Space. After `n` on the last plane of Modify you are at the main menu: a further `q` is typed into the prompt and spoils the next choice.
- Stop: `quit.sh`, then kill your Xvfb and openbox by the ids in `$W/*.pid`.
