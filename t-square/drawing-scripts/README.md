# What made the drawings in ../../testdata/fine

Used with `studio.py` and `tsq.py` from `../../../notes/tools` (copied to `tools/` of the work folder
`~/work/t-square`, with `D` and the display number :539 changed), a copy of the installed C:
drive in `c/`, `vga.psf` and `font.b85`. `boot.sh` starts the PC, `p` sends Python to it (`prelude.py`,
`lib.py`, `make.py` go in `run/`), `batch([names])` draws, `pass.sh` with `rest.py` reopens everything.
`dump.py`, which `lib.py` uses to look up a drawing's number, only reads `DIRECT.DAT`.

Things that bit: a keystroke is lost now and then, so check every number with `../check.py`. To know
which drawing is open, start Save Drawing, read the title it offers, clear it and press Return.
Negative typed numbers are measured from the last point.
