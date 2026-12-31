# Running 3D-Zeichnen (Atari ST)

Hatari, mono ST, 4 MB, EmuTOS 1.4 US; C: is a host folder holding `GFABASRO.PRG`, `ZEICHNEN.BAS`, `HARDCOPY.PRG`, `CRD\`, `PO\`.
Display :144, work folder `~/work/3d-zeichnen-atari` (settings `WORK`, `WORKSHOP` in start.sh). Everything in `tools/box`.

| script (notes/tools) | does |
|---|---|
| `start.sh` | Xvfb + sandboxed Hatari; GFA BASRO shows a file box |
| `d.sh home d:263,214 w:6` | picks ZEICHNEN.BAS |
| `fresh.sh` | stop, start, load the program: empty drawing |
| `stop.sh [all]` | stops our Hatari (and Xvfb) by process id |
| `pt.py X,Y,Z ... CMD` | enters points (sets X, Y, Z, presses `+`); other args are drive.py commands |
| `menu.sh TITLEX ITEMX ITEMY` | picks a menu entry |
| `save.sh NAME`, `load.sh L\|M NAME` | DATEIEN > Save / Load / Merge by file name |

Traps: the pointer drifts, so `home` before each point; wait 1 s after each `-`. `*` is `k:Shift_L+8`, `+` is `t:+`.
Menus open on hover over the title (y 9): 3D 32, DATEIEN 85, OPTIONS 155, BEWEGEN 228, DREHEN 296.

## Scripts for the finer test set (notes/tools/fine, 31 December)
Work folder `~/work/3d-zeichnen-atari-data` (scripts in `s2/`, C: is `c2/`), display :426, run through `run.sh SECONDS STEP.py`.
`lib.py` sets x, y, z and reads the readout back until it matches (no pointer drift); `learn.py` makes the digit pictures first
(a redraw can turn the readout bold: add each digit ORed with itself one pixel to the right). `make.py NAME...` draws the recipes,
`po.py` the positions, `reopen.py crd|po` photographs and re-saves. In ZEICHNEN.BAS LOAD does not clear the screen (press c), and a
drawing shorter than the last one shows a left-over line: reopen in rising order of entry count after a restart.
