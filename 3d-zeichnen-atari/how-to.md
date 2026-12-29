# Running 3D-Zeichnen (Atari ST)

Hatari, mono ST, 4 MB, EmuTOS 1.4 US; C: is a host folder holding `GFABASRO.PRG`, `ZEICHNEN.BAS`, `HARDCOPY.PRG`, `CRD\`, `PO\`.
Display :144, work folder `~/tmp/oldcad-box/oc-learn-3d-zeichnen-atari` (settings `WORK`, `WORKSHOP` in start.sh). Everything in `tools/box`.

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
