# Tools for Isoptikon 2.0

`EMU_HOST` stands for the machine that the program ran on, in Wine on a hidden display. The scripts expect a folder `~/tmp/isoptikon-learn` there.

| Script | What it does |
|---|---|
| `isoptikon.py` | reads an `.iso` to its last byte. `-l` lists every object, `-s OUT.svg` draws it, `-m` works out each curve from its formula and compares it with the stored points |
| `cmp.sh` | puts that picture beside the program's own |
| `iso` | works the program by names of tools and by places in the drawing's own units: `iso new circle D:0,0:2,0 save:NAME`. The words are at the top of the file |
| `draw1.sh`, `draw2.sh`, `draw3.sh` | most of the test drawings |
| `wheel.sh` | the practice piece, at the pace of a person |
| `live.sh` | how many pictures come when a curve's value is changed |
| `up`, `sand`, `start`, `startd`, `start2`, `fresh`, `mine`, `nap`, `wake`, `stop`, `shot`, `m`, `hidden-display.sh` | the hidden display, the sandbox and the box around Wine |
| `b`, `g` | run a command on the other machine, fetch a picture |
