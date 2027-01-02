# Mini-CAD: everything in the program

`[x]` tried to its end, `[src]` read in the supplied C source or `b.o` (disassembled), `[doc]` from `BEDIENEN.DOC`. Screenshots in `shots/` (640x400, the 640x200 screen with lines doubled). What is not covered: `review.md`.

## Makers and texts
- `INFO.TXT`: "Naehere Informationen und Erfahrungsaustausch unter folgender Adresse : Dr.med. P. Spoleanschi, Frankfurt/Main". No name in the program itself and no magazine; **no year** in the program, texts or strings. The disk is XE 29 of a series; all files on the CD are dated 1986-02-05.
- Files: `B200.PRG`, `BEDIENEN.DOC` (German, one page), `INFO.TXT`, C sources `M.C` (menu), `BI.C` (demos), `C.C` (box, rotation), `K.C` (ball), `Z.C` (tube), `V.C` (shading), `S100.C` (hidden surfaces, edges; older 100x100 version), `.O` objects, `LM.BAT`. `B.O` holds main, box and wireframe; its source is not on the disk.

## Screen
- [x] Ten buttons at the left, nine values with `+`/`-` beside them; a value is not shown until changed (all start at 0). `shots/demo-screen.png`
- [x] Drawing area 200x200 units (x 325..525, y 0..200 of the 640x200 screen), middle = (0,0,0); bars top/right/left show X, Y, Z [src].
- [x] Small square bottom left: white = waiting, dark = drawing.
- [x] Dial beside A1, A2, A3.
- [x] Colours: blue at the start; green or blue after a demo.

## Start screen (demos)
- [x] `cubus= kreuz  kugel= perlen` / `zyl= glucose  cls= tisch zylon= ende`: each demo waits for a key. `shots/demo-kreuz.png`, `demo-perlen.png`, `demo-glucose.png`, `demo-tisch.png`
- [x] `+`/`-` pressed before a demo: the demo adds that step each time it redraws the numbers; cross came out askew. `shots/demo-distorted-after-plus.png`
- [x] `zyl on` leaves the demos; its text stays until `cls`. [src] Other buttons only set the mode there; ENDE does nothing there (tried).

## Buttons
- [x] `cubus`: box 2*GX wide, GY lines high; 20/20/10 took 12.5 s at real speed. Faces of colour 0 are white. `shots/cubes-a1-a2-a3.png` (each with one angle = 4)
- [x] `kugel`: radius GX; GZ 4 nearly black, 10 medium, 30 pale crescent (doc says the reverse); GZ 1 draws as 10, display unchanged. `shots/spheres-gz-4-10-30.png`
- [x] `zyl on`: new tube at MX MY MZ. GZ 1 round, 2 = 18 sides, 9 square (wireframe), 12 prism, 10 open part, 18 invisible (edge-on sheet). GY negative = upwards. `shots/wire-cylinders.png`, `tube-gz-10-18-12.png`
- [x] `zyl`: continues the tube; new GX = taper; GY 0 + new GX = flat ring; changed angle = bend (A3 6, GY 8: six pieces, clockwise). Continues after `cls`; before any `zyl on` draws a cone from the middle. A1 1 + A3 3 finished normally. `shots/tube-cone-bend.png`, `tube-up-down-flange.png`, `bend-two-angles.png`
- [x] `kanton`, then GZ 0 and `kanton` again: edges drawn (white faces outlined). `shots/edges-kanton.png`
- [x] `kantof`: after `ohne`, boxes are shaded again. [src] no edge memory.
- [x] `ohne`: box and tube as wireframe. **`kugel` in wireframe: `Panic: Bus Error ... *** Press any key to continue ***`, back to the desktop** (3 of 3). `shots/wire-sphere-crash.png`
- [x] `cls`: clears picture and depth memory; values, mode and tube end stay.
- [x] `Neu MP`: cross pointer; click on a ball: MX 36, MY 1, MZ -20. Background: bar flashes top right, nothing changes, cross stays. MY is in lines (right for boxes, half of what a ball or tube needs). `shots/neu-mp-crosshair.png`, `neu-mp-picked.png`
- [x] `ENDE`: waits; any key returns to the desktop.

## Values
- [x] GX GY GZ, MX MY MZ, A1 A2 A3; no limit seen (-2941 reached). Held button repeats, about 18 a second at 8 MHz.
- [x] MY: a box moves one line per step, ball and tube half a line.
- [src] Angle step 0.17 rad (9.7 degrees). A1 vertical axis, A2 horizontal axis, A3 screen plane (positive = clockwise, seen).

## Mouse and keys
- [x] Left button only. Keys only to end a demo and after ENDE. Hatari AltGr+G saves `grab0001.png`.
- [x] Button hit area: x < 60 (square and first three letters). x 61..109 is `+`, 111..159 is `-` [src]; a click on the middle of "cubus" raised GX, one on "cu" drew the box.

## Example (the guide's)
- [x] `zyl on`, `cls`, `kanton`; GX 30 GY 8 GZ 15 MY 40 `cubus`; GX 5 GY -60 GZ 1 MY 72 `zyl on`; GX 18 GZ 10 MY -6 `kugel`; GZ 0 `kanton`. `shots/example-ball-on-post.png`
