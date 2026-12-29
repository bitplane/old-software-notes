# Running Campus CAD 1.2a (for the workshop)

Everything runs in the box, display :122 only. Work folder `~/work/campus-cad-12es` (inside the box also `~/work/campus-cad-12es`).

```
T=~/oldcad-data/programs/campus-cad-12es/new/notes/tools
tools/box bash $T/start.sh          # unpacks the disk on the first run, boots Hatari straight into the program (10 s)
tools/box bash $T/d.sh home w:3 c:333,240 w:2 t:NAME c:311,197 c:435,270 w:4   # Nuevo, name, A5, O K (landscape, scale 1:1)
tools/box bash $T/stop.sh all       # our Hatari and Xvfb only
```
Hatari 2.6.1, mono ST, 4 MB, EmuTOS 1.4 US, C: is a host folder. `start.sh desk` gives the GEM desktop. Shots go to `run/shots`. `tools/read_cad.py FILE` lists a .CAD or .PLT.

## Driving, learned the hard way
- Positions are Atari screen pixels, 640x400. A5 landscape, full view: screen x = 128 + 2.45*X mm, y = 396 - 2.414*Y mm.
- Type a point as `x=20,y=30` then Return (opens `Kommando:`). Plain `20,30` was not tried here.
- A numeric prompt (`Radius:`, `Abstand:`, `Winkel:`, ...) blocks everything until Return. Clear with Escape before typing.
- End a tool with a right click before using a menu. With a tool or prompt active the menu drops but ignores the click and stays.
- Menus drop on hover: move to the title, wait 1 s, click the item.
- File selector: Escape, wait 1 s, then `NAME.CAD`, wait 1 s, Return. **Type the extension**: the program adds none. Without the waits the first letter gets lost or the load silently does nothing.
- After `Ficha > New` answer `N O` (415,240), wait 6 s: splash, then the new-drawing dialog.
- After a restart: `Cargar` (413,240), wait 4 s, name as above, wait 7 s.
- `timeout` on the host does not stop what runs inside the box: don't use it on a driving script.

- Run `home` at the start of every driving script, or the pointer can drift and clicks are lost. Script-wide helpers used by the second pass are in `~/work/campus-cad-12es/explore2/go.sh` (work folder).
- Symbol folder: in the selector click the close box (193,145) and the folder names to get to `C:\CAMPUS\CAMPUS\SYM\`.
- Bottom palette slot: icon rows y 311, 336, 361, 386, columns x 16/41/66/90/115. Answer `Abajo` (404,243) to put a palette there. Symbol buttons x 64, y 318/334/350/366/382.

## Positions
- Menu titles (y 8): Desk 30, Ficha 79, Genera 138, Linea 199, Texto 254, Rayado 306, Medidas 398, coordinate readout 500.
- Ficha (x 110): New 47, Carga 63, Complem 79, Grabar 95, Grabar como 111, Plotdatei 127, Planos: Activarlos 159, Enfocarlos 175, Desenfocar 191, Borrar 207; Simb.Bibl.: Crearlos 239, Activarlos 255, Optimizar 271; Fin 303.
- Linea (x 220): Ocup 43, M_larg 59, M_P 75, S_2_P 91, M_cort 107, Punto 123, Lapiz 1-8 155..267 (step 16), sichtbar 283, Ebene symb. 299.
- Texto: 1.8/2.5 (256/323,43), 3.5/5.0 (y 59), 7.0/X (y 75), Angulo Tex (256,91), aus/ein (y 123), Normal/Cursiva (y 155), Izqda 187, Centro 203, Dcha 219, una linea 251, varias 267, Text abajo 283.
- Rayado (x 320): patterns 43..138 (step 16), Distanc 155, Copiarlo 187, bearbeiten 203, löschen 219, ausführen 251, abbrechen 267.
- Palette chooser icons (top left): draw (16,41), erase (41,41), transform (66,41), view (90,41), dimension (115,41), symbol (16,66), info (41,66). A click asks `Arriba`(243,243) `Centro`(323,243) `Abajo`(404,243): which of the three palette slots it goes to.
- Draw palette in the centre slot: rows y 207/232/257/282, columns x 16/41/66/90/115.

## Added in the finish/write pass
- `start.sh x 'C:\CAMPUS\DRUCKER\DRUCK_9.PRG'` autostarts another program. `stop.sh` now checks that a recorded id is still ours (ids get reused in the box).
- Slower helpers for a busy machine: `~/work/campus-cad-12es/s122/lib.sh` (work folder). One script should stay under 170 s: about two loads.
- The first menu click after a load is often ignored; right-click with no tool opens `Befehlseingabe:`, which blocks menus until a tool is picked.
- The library path is in `c/CAMPUS/CAMPUS.SET` (A:); setting it to C: in the work copy saves clicking through the selector (restored afterwards).
