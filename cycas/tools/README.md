# Tools

Copies for reference. They expect a folder `~/tmp/cycas-learn` on both machines, and `EMU_HOST` stands for the machine that ran the program.

| File | What it does |
|---|---|
| `cycas.py` | **the reader.** Lists every chunk of a drawing, symbol or settings file, and complains about anything that it doesn't know. `--quiet` only complains, `--svg` draws the plan. Needs only Python |
| `svgpng.py` | makes a PNG of an SVG with librsvg. ImageMagick's own SVG reader lost the lines and turned texts wrongly |
| `cmp.sh` | puts our picture beside the program's screen |
| `epscheck.py` | counts how many strokes of the program's EPS are in our picture, and the other way round, to 0.1 mm |
| `diff.py` | says which bytes of which chunk differ between two drawings |
| `run`, `stop`, `up`, `hidden-display.sh` | start and stop the sandbox, the hidden display and the window manager, by process id |
| `h.py` | mouse and keys on the hidden display |
| `cy.py` | the program's functions by name, such as `do('wall','axis')`, `at(x,y)`, `opening(...)`, `save(name)`, `eps(name)`. The table `F` has the place of every button at 1280x960 |
| `py`, `b` | send a script or a command to the other machine |
| `house.py` | the steps of the practice piece, `300-workshop`, in six parts |

Pictures from the program at 1:100 show x from -14.15 to 14.1 and y from -11.6 to 11.64. A metre is 37.5 pixels there.
