# Tools

Scripts that ran the MaxonCAD 2.5 demo on a hidden display. `EMU_HOST` stands for the machine that the emulator ran on, with the user if needed. The scripts work in `~/tmp/maxoncad-learn` on both machines. That folder needs `sys/` (a Workbench hard drive with the demo in `sys/MaxonCAD`), `work/`, `base/`, `shots/`, your own Kickstart 3.1 ROM as `KICK31.ROM`, and `hidden-display.sh`, which waits for the hidden display to be ready. `amiga.py` also takes the letters from the ROM, to read text off the screen. None of these are here.

| Script | What it does |
|---|---|
| `up`, `boot.sh`, `env.sh`, `again` | start fs-uae on hidden display :521. `again` adds a serial cable |
| `startup`, `watch`, `go.sh` | the Amiga's start-up file, and a way to run shell commands on it |
| `r`, `push`, `push2`, `pull` | run a command there, send files, fetch pictures |
| `p`, `mont` | give Python lines to the running program, where `h` is MaxonCAD, and join the pictures taken. `p` freezes the emulator afterwards |
| `amiga.py`, `icad.py` | mouse, keys, reading the screen, and MaxonCAD's menus, windows and number fields |
| `practice.py` | the flange, with the time of each part |
| `cable.py`, `ptyup`, `pcl2png.py` | catch what the Amiga prints, and draw an HP DeskJet print file as a picture |
| `mcd.py`, `cnt.py`, `old.py` | list a drawing or library, count its objects as the program does, and list a frame in the older format. Run them with `python3 -I` |
| `film/` | what made the film, see `film-steps.md` |
| `build.py`, `view.py` | write small test files with one number changed from line to line, and open them in the program |
