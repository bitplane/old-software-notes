Scripts that made `testdata/fine`. Copy them to `rig/` in a job folder beside an `amiga/` folder set up as in
`how-to.md` (with FS-UAE on an X display; set the display number in `rig.py`) and a Kickstart 3.1 ROM as `rig/KICK31.ROM`
(its font is used to read the screen). In the box: `python3 -B boot.py` is not needed if you click OK on the title
box yourself; then `python3 -B make.py NAME...` and `python3 -B reopen.py NAME.mcdraw...`
(`reopen.py` wants `check/boxes.json`: name to [x0, y0, x1, y1] in mm). `rig.py` and `amiga.py` are the
mouse, keyboard and screen-reading layer from the film job.
