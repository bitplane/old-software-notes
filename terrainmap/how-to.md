# TerrainMap 2.0: how to run and drive it

Needs wine (11 used), Xvfb, xdotool, ImageMagick. Put the unzipped `TMAP20.ZIP` in `~/work/terrainmap/unpack` (`TM_WORK` changes the place, `TM_DISPLAY` the display, default 2740).

| script in `tools/` | does |
|---|---|
| `start` | Xvfb + own prefix (no Z:, no network, no links into the home folder), program in a 1024x768 wine desktop, files in `C:\tmap` |
| `stop [app]` | `wineserver -k`, then our Xvfb by its id (`app`: keep the X server) |
| `x "c X Y" "t text" "k Return" "w 2" "s name"` | drive; see the head of the script |
| `shot`, `sheet OUT 3x1 a b c` | screenshot, contact sheet |
| `reopen FILE...` | new window per file, load, Fit, picture (program already running) |
| `mkdata.py DIR` | writes our XYZ / contour / grid / break line inputs |
| `tmapread.py FILE...` | reads the binary files |

**First clicks:** ACCEPT (100,206), close "Getting Started..." (355,35), maximise (735,15). Then File > New and double-click the child's title bar (300,121) so windows open maximised.

**Menus:** mnemonics work and do not move: `k alt+f n` New, `alt+f o` Open, `alt+t l` Load TIN, `alt+g l` Load Grid, `alt+c l` Load Contour, `alt+v f` Fit. Menu bar x positions shift by 17 px when a child window is maximised, so prefer keys or the toolbar.

**Toolbar** (y=60): NEW 17, ADD 49, XYZ 87, BRK 119, T2C 157, T2G 189, T2V 221, C2T 260, C2G 292, 3x3 330, G2T 362, G2C 394, ImT 433 (XYZ import), ImC 465, ImG 497, ExP 535, ExT 567, ExC 599, ExG 631, ExV 663. (y=90): FIT 17, MOV 49, IN 81, OUT 113, SEL 145, V2D 183, V3D 215, ROT 253, SET 285, MOD 323, UPD 355, SHD 393, PRO 425, SLP 458, ARA 490, VOL 522.

**Dialogs** are modal; clicks elsewhere do nothing. File dialogs take a typed name + Return (their button says "Open" even when saving). In number fields: double-click, `k End`, `k shift+Home`, type.

**Writing stage:** run with `TM_DISPLAY=2748`. `reopen` now does Fit and then one Zoom Out (Fit alone loses the outer edges); the pictures in testdata are its screenshots cropped to `790x488+1+108`. Start needs about 9 s before the first click. New child windows open not maximised: the reopen pictures are taken that way. Save boxes add no extension, so type it.
