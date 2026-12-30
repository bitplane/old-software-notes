# Starting and driving VersaCAD Macintosh 2.1 D

Emulator set-up (downloads, prefs, files in and out, input): see the workshop note `mac.md` of 29 December 2026,
repeated here in short. Work folder `$HOME/work/versacad-mac` as seen inside `tools/box`, with
`dl/` (downloads), `unpack2/` (`unar -forks hidden`), `emu/` (boot.dsk, prefs, b2/ = extracted AppImage), `scripts/`
(copies of `tools/` here), `shots/`, `xfer/`. Make `emu/prefs` from `tools/prefs.template` (replace `@WORK@`).

1. `tools/box bash scripts/builddisk.sh`  (builds emu/boot.dsk; never while the emulator runs)
2. `tools/box env WORKSHOP=... bash scripts/start.sh 226`, wait 45 s. After an unclean stop press Return.
3. Mac screen is 640x480 at (191,133) of the 1024x768 display. All coordinates below are display coordinates.
   `act.sh NAME c:600,450 t:mac cmd:o t:versacad cmd:o t:versacadii cmd:o`, wait 45 s.
   Before the first start: select the program, `cmd:i`, preferred memory size 4000 K (double-click the field, `cmd:a`, type).
4. Stop: `cmd:q` in VersaCAD, wait, `bash scripts/stop.sh`; then `hcopy` files from emu/boot.dsk.

## In VersaCAD
- Tool palette (x 206 left column, 230 right): y 172 arrow / G, 196 line / double line, 220 rectangle / rounded,
  244 circle / ellipse, 268 arc / curve, 292 point / text. Click the tool, then click the points.
- **A new drawing draws in colour 0, which is invisible on white.** `cmd:p` (Attribute), double-click Farbe
  (357,218), `cmd:a`, type 1, `k:Tab`, click Default (397,244), close box (300,166).
- Delete everything: arrow tool, `cmd:a`, `k:BackSpace`.
- Save: `cmd:s`, type name, Return. PICT: menu Ablage > Sichern unter (`menu:254,142,300,224`), name,
  radio "PICT Format" (432,408), Return.
- Open: `cmd:o`, type name, Return.
- DXF/IGES/text: quit VersaCAD, open `VersaLINK` in the same folder, `cmd:5` (DXF), `cmd:3` (IGES), `cmd:1` (text),
  type drawing name, Return, type output name, Return.

## Second round: helpers (`tools/r2-lib.sh`, `tools/r2-out.sh`)
Source `r2-lib.sh` in a step script run as `tools/box timeout 170 bash step.sh` (set `WORKSHOP` for `boot`), with
`trap pause EXIT` so the emulator is stopped (SIGSTOP) between steps and `resume` at the start. It has click/drag/menu/key
helpers, `S name label` (labelled picture of the Mac screen), `sheet`, `tool NAME`, `new` (cmd-N + Basis Fenster 0..300),
`save NAME`, `open_ NAME`. Keep one script under about 3 drawings or it hits the timeout.
- Option key = `Super_L`. Basis Fenster: Option-Shift-1, double-click "Rechts" (450,252), cmd-A, type 300, Return.
  Then display (x,y) = drawing ((x-245)/3.17, (860-y)/3.17) mm.
- Menu titles at y 143: Apple 210, Ablage 258, Bearbeiten 330, Gruppe 402, Paletten 466, Einstellungen 550. Press, move, release.
  Ablage items y: Neue 160 ... Papierformat 320, Plotter auswählen 368, Einstellungen 384, Plotten 400, Beenden 432.
  Paletten: Eingabehilfen 224, Konstruktion 240, Bemaßung 256, Attribute 288, Schraffur 352. Einstellungen: 160,176,192,208,224,240.
- Tools: columns x 209/233, rows y 176,200,...,368. After moving them as in `s04`: Konstruktion icons y 540, x 475..643 step 24;
  Bemaßung y 559, x 259,282,305,328 (move: drag (310,579) to (560,520) and (248,579) to (300,540)).
- Attribute palette: cmd-P; Tab order Ebene, Stift, Farbe, Dichte, Weite, Typ; type, Tab, close box (300,166).
- Text dialog "Abbruch" (463,279). Save prompt "Nein" (383,286).
- VersaLINK icon (537,326), VersaCAD icon (412,326) in the folder window as it comes up after boot.

## Third round (`tools/r3-lib.sh`, display 386)
Easiest way to draw: typed points (cmd-I, `pt X Y`), and tool keys b, c, d, z. View: `view0` (Links 0, Unten 0, Rechts 300).
Eingabe close box (389,167); "Text:" dialog is ended with Return on the empty field. Clicking cell 1 of an opened
library window: (296,443).
