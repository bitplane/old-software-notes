# Running QuikGrid 5.4 in the box

Work in `~/work/quikgrid` (a copy of nothing: made from `original/qgrid54.exe`).

- Install: in a Wine prefix under the work folder, run `qgrid54.exe` in `tools/sandbox`,
  tick the licence, **Next**, type `D:\QuikGrid` as the destination, **Start**. D: is `files/`.
- Xvfb with `-extension MIT-SHM`, openbox, and `GrabPointer=N`, `UseEGL=N` under
  `HKCU\Software\Wine\X11 Driver`.
- Make: `wine 'D:\QuikGrid\quikgrid.exe' 'D:\in\NAME.qcf'` does almost everything
  (see the `.qcf` files in `testdata/fine/inputs`). Wait for the window title
  `QuikGrid - NAME.qcf`.
- ER Mapper and XYZ have no command: **File → Save the current grid**.
- Reopen: `quikgrid.exe 'D:\out\NAME.qg'`; the title is `QuikGrid - NAME.qg`.
- A click on the drawing zooms, so close menus without clicking on it.
- The set's scripts (`spec.py`, `gen.py`, `make.sh`, `reopen.sh`, `check.py`) are in
  the work folder's `scripts/`.
