# Tools

Scripts that ran 3D Editor 2.16 on RISC OS 5.30 in RPCEmu, on a hidden display, and that read its files. `EMU_HOST` stands for the machine that the emulator ran on, with the user if needed. They work in `~/tmp/3d-editor-learn` on both machines. There, that folder needs `work/rpc/` (the emulator with its ROM and `hostfs/`, see `how-to.md`) and `root/` (the Qt libraries, if the system has none). None of these are here.

| Script | What it does |
|---|---|
| `3d-editor.py` | reads scenes to the last byte and lists them. `-v` adds the points and the leftover bytes. `-p VIEW OUT.png FILE` draws one |
| `compare.py`, `exports.py` | check the reader against the screen, and against the QRT, BAU and Draw exports |
| `arcfs.py` | unpacks an ArcFS archive, with the file types behind commas |
| `run`, `stop`, `pause`, `fresh`, `hidden-display.sh` | start, end, freeze and restart the emulator |
| `boot.sh` | makes the Acorn start in 1024 by 768 with 3D Editor and two folders open |
| `a.py`, `ac` | mouse and keys. `SPEED=1` is a normal hand. `ac` does it from the other machine |
| `ed.py`, `e` | the same in terms of the program: tools, planes, colours, saving, exporting |
| `make.py`, `mk` | draws the test scenes, with their exports and pictures |
| `stools.py` | the practice piece, with the time of every step |
| `tries.py` | smaller questions: merging, picking, previewing, what makes it hang, opening everything again |
| `pull`, `collect.py` | fetch the files, and put them together for the test data |
