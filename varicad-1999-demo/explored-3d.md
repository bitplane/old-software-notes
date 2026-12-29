# VariCAD Demo 7.0-1.6 (1999): the 3D part, explored

Explored in Wine on a 1024x768 screen. Pictures are (contact sheets, the letter under each frame is
the step). "help" = read in the program's Czech manual (`lib\help\man.cz`), not tried. Numbers in mm.

## For the writer

Three rounds (all 29 December 2026); pictures, `3d2-*`, `3d3-*`. Round 3 is at the end of this file and
corrects the older sections where they differ.

**Tried to the end:** switching to 3D; cylinder, box, cone, tube, pipe elbow; extruded and revolved profile; placing by
right click and by typed x,y,z; iso, front, top views, zoom all; union, subtraction, hole, fillet, chamfer; erase,
undo; **move, copy, rotate, mirror, enlarge**; a **standard bolt** from the library; volume, centre of gravity, mass,
surface area, **moment of inertia**; **parts list file** (`exa3`, the demo writes it); **export of a view to 2D, seen
on the 2D side**; bearing load calculation.
**Tried partly:** sections `rez` (cut and tool defined, choosing the cut bodies not confirmed), attributes `eda3`
(dialog and one field; not kept, OK not pressed), surface development `rzv` (settings dialog only), 3D display
settings `n3z` (dialog only), compression spring, bolt, beam calculations (dialogs), shaft drawing `hri`.
**Tried, refused:** IGES export ("demo nepíše soubory na disk"); `3kp` solid elbow ("neznámý příkaz").
**Not tried (help or menu only), most useful first:** printing (commands in `lib\commands.cz`: `prn` printer, `wpr`
Windows print, `wps` default system print, `plt` plotter, `las` laser; setup `nti`, `ntw`, `nlt`, `ppr`); IGES import
`z igs`; the other calculations (springs, bolts, pins, keys, splines, torsion, belts, gears, beam); other settings
(`n3d`, `nba`, `n3l` and the rest of Nastavení); bearing and rolled-profile insertion; `3kj`, `3kt`, `prch`, `rpr`,
`jeh`, `srb`, `rop`; re-export `r32`; `rtz`, `sro`/`sroz`/`sso`; interference; assemblies; groups, hide/show.
There is **no sphere, no torus and no intersection** command.
No 3D model can be saved and nothing is written from 3D to IGES, so there is no 3D test data; the parts list `.arc` is
the one file 3D work was seen to produce.

**Traps, most useful first**
1. **A 3D model cannot be kept.** The demo does not save (see `explored.md`), so model, measure, and it is gone at exit.
2. **A new body goes where the last one was put**, not to the origin (two boxes accepted by right click after one
   had been placed at x=10 both landed at x=10; help: set by `n3l`). Type `k` and the position every time it matters.
3. **While a command asks you to select bodies, letters are selection keys, not typing.** A = whole model space,
   T = all from the tree, R = window completely inside, I = window inside, U = window outside, O = completely outside.
   Typing the next command there is read as those keys or ignored. Press Esc (twice to be sure) first.
4. **`Mazání`, fillet, chamfer, union and subtract stay active** after one go and ask for more. Esc before the next
   command, or it is swallowed.
5. **Picking is by edges.** A click on a shaded face or empty space gives "položka nenalezena" or "nezachycena žádná
   položka". For union and subtract the A key did nothing: click an edge that belongs to one body only.
6. **In 2D, after `k` the number field stays open for the next point** (`F3 konec číselného vstupu`): type the next
   `x,y` without `k`. A second `k` goes into the field and the point is not read (revolve axis then says "body osy
   rotace jsou totožné"). In 3D, a second axis point typed without `k` was not taken (tried once, in `mso`).
7. **The 2D screen can stay black after you have been in 3D** (no grid, no lines, but coordinates read and clicks
   work). Minimising and restoring the window brought it back more than once. Seen under Wine only; probably a
   repaint fault of this setup rather than of the program.
8. **Round things are 32-sided.** Volume and area come out a little low (worked below).
9. In the hole dialog `l1` (overshoot outward) must be filled and above 0: empty gives "chyba v numerickém zadání l1",
   0 gives "chyba v číselném zadání". 5 was accepted.
10. The origin of a basic body is in the middle of one end face, not in the middle of the body.
11. Changing the view does not zoom to fit; type `zau` after it. A screen that goes black after a move or copy is
    usually that: the bodies are off the view.
12. A letter typed without Enter at the idle prompt stays in the line and makes the next command "neznámý příkaz".
13. Keys typed while a dialog is open go to the dialog. Close result dialogs (`obj`, `mso`) with Esc.
14. A basic-body dialog used a second time does not close on Enter: click OK. Text such as `k0,0,0` in a size field
    gives "chyba v numerickém zadání".

## Getting into 3D, the screen

Type `3d` + Enter (or the button at the right end of the menu bar, labelled **3D** in 2D and **2D** in 3D). The menu
bar words stay the same; the contents are 3D ones (`cfg\menu3.cz`, listed in `explored.md` section 2). The box top
right shows the axes with the letters X (red) Y (white) Z (green); the help says the axis cross of a body is X red,
Y blue, Z violet, set in `nba`. Idle prompt: "vyber položku z menu nebo zadej příkaz :". Typing `vlo` (a 2D
command) from 3D went back to 2D by itself.

## Basic solids

### Válec, `3va` (cylinder) TRIED
Dialog with drawing: `d`, `l`, `x1`..`x4`, `r1`, `r2` (greyed until ticked), tick boxes "sražení na začátku",
"zaoblení na začátku", "sražení na konci", "zaoblení na konci", button "barva tělesa", "odměřit", "převzít",
"převzít vše", OK / Zpět / Ven. Type d, Tab, type l, Enter (focus jumps to OK), Enter. Then prompt
"umístění tělesa (těles)" with the small **IkonMenu** window; right click accepts the offered place (origin).
The cylinder lies along +X from the origin. Pictures: `3d-start-and-cylinder-dialog`, `3d-placement-iconmenu`,
`3d-cylinder-views`.

### Hranol, `3hr` (box) TRIED
Dialog fields in this order: **z, x, y**; "odměřit", "převzít", "převzít vše", "barva tělesa", OK / Zpět / Ven.
Entered 80, 50, 20, Enter, Enter, right click: box from z 0 to 80, x -25..25, y -10..10 (origin = middle of an end
face; checked by the centre of gravity z=40). `3d-box`.

### Placing: "umístění tělesa (těles)"
- Right click = accept. `k` = "zadej absolutní souřadnice x, y, z z vstupu :", type `-25,0,40` + Enter; a wire preview
  moves there; right click accepts.
- IkonMenu (4 columns) shows letter buttons `y x u v R`, axis and rotation buttons, and `e @ c m / b d k g / p o a =`
  and `> n + OK`. From the Snap menu: E end point, @ arc centre, C centre of intersection curve, M midpoint,
  B between points, D dx dy dz, K coordinates, G from a point, P reference point, O nearest. The others were not tried.
- help: new bodies go to the origin or take the position of the last one, set by `n3l`; several placements of one
  tool or body copy it.

### Other solids (help only)
`3kj` komolý jehlan (truncated pyramid), `3ku` kužel (cone), `3tr` trubka (tube), `3kt` kuželová trubka, `3ko`
koleno trubka (pipe elbow), `3kp` koleno plné. Their sizes can be typed, measured, or taken from an existing body of
the same kind.

## Bodies from a 2D outline

Draw the outline in 2D first (rectangle `obd`, circle `ksr`; `obd` takes `k` `100,100` Enter `k` `140,120` Enter).
Then, in 3D, type the command: the program **switches to the 2D drawing itself** to collect the outline and comes
back to 3D for placing.

### Vytažení profilu, `ep3` TRIED to the end (`3d2-extrude-pick`, `3d2-extrude-placed`, `3d2-extrude-volume`)
Drawn: rectangle 100,100 - 140,120 and inside it a circle, centre 130,110, radius 5.
1. "položky pro vytažený profil (F4 nezadávat ref. bod)". Cursor on a side of the rectangle, key `f` (find the
   closed outline it belongs to).
2. "ukaž segment obrysu blíže začátku, F4 dočasně znevidit. segment, F3 opravy": click that side.
3. "ukaž stranu vně obrysu": click outside the rectangle.
4. Back at step 1's prompt: one click on the circle added it (no side asked). Enter ends.
5. "zadej referenční bod": `k`, `100,100`, Enter.
6. "zadej výšku tělesa": `30`, Enter.
7. "umístění tělesa (těles)": right click.
Result: a 40 x 20 x 30 block with a d10 hole. 2D x and y became 3D x and y, the height goes along +Z, the reference
point became the origin. `obj`: **21657.6** mm^3, centre 18.9184, 10, 15. By hand: 40·20·30 = 24000 less a 32-sided
d10 hole 78.04·30 = 2341 gives 21659; x of centre (24000·20 - 2341·30)/21659 = 18.918. (True circle: 21644.)

### Rotace profilu, `rp3` TRIED to the end (`3d2-revolve`, `3d2-revolve-volume`)
Drawn: rectangle 200,100 - 210,130 (a closed outline). Picked like above with `f`, side, click, outside click, Enter.
The prompt is "položky pro rotující profil (F4 nezadávat ref. bod)". No reference point was asked; next came
"ukaž první bod osy rotace" (`k`, `190,100`, Enter) and "ukaž druhý bod osy rotace" (`190,130`, Enter, **no `k`**),
with the snap line "Snap mody : L M A @ O X F P Z S G 1 2 3 4 5 6 / K D R B # T E I C Q W mez". Then right click.
Result: a ring, radii 10 and 20, 30 long; the 2D axis became the 3D X axis, starting at the first axis point.
`obj`: **28093.4** mm^3, centre 15, 0, 0. By hand with 32 sides: (1248.6 - 312.1)·30 = 28093. (True circle: 28274.)

help, not tried: an open outline takes the line joining its ends as the axis. **`rpr`** the same through a given
angle. **`rop`** turning transition between two outlines, **`srb`** screw surface (radius, pitch, angle; negative =
left hand), **`jeh`** pyramid between two outlines, **`prch`** rectangle to circle. Outlines must not cross or lie
outside one another. F4 options: give or auto the reference point and the X direction. Key `e` follows a chain from
the item under the cursor. Manual from line 6300 of its text.

## Union and subtraction TRIED (`3d2-union-subtract`, `3d2-union-subtract-volumes`)
Two boxes z 10, x 20, y 20, placed at `0,0,0` and `10,0,0` (overlap half), front view, `zau`.
- **`spt`** union: "vyber těleso, které se přičítá": click an edge of one body, then an edge of the other. The line
  where they overlapped on one side disappears. `obj`: **6000** mm^3, centre 5, 0, 5 (4000 + 4000 - 2000).
- **`rte`** subtract: "vyber těleso, které se odečítá" (the tool, clicked first), then "vyber těleso, od kterého se
  odečítá". Tool = box at 0, from box at 10: **2000** mm^3, centre 15, 0, 5. The tool is gone.
- `und` takes either back to two separate bodies.
- `obj` with A on two unjoined overlapping boxes gives 8000: it simply adds them.
- help: bodies must cross or touch over a face. `rtz` subtracts and keeps the tool; `sso`/`sro`/`sroz` keep only the
  part you point at; `rbs` breaks the tree back into bodies.

## Holes, fillets, chamfers

### Díra, `3di` TRIED
Dialog: `d`, `l`, `l1`, `a`, `l2`, `d2`; tick boxes "sražení hrany", "zahloubení" (counterbore), "kuželové dno"
(pointed bottom) which enable a, l2/d2; colour, OK. The values are remembered for the next time.
Then "vyber těleso, do kterého se vrtá díra" (click an edge of the body), then the placing prompt. The tool drills
along +X from its origin. d 20, l 50, l1 5 at `-25,0,40` gave a hole right through the 50 wide box.
`3d-hole-dialog`, `3d-hole-done`. help: `3fr` cylindrical-cutter milling, `3ds` end-mill slot work the same way;
`mte` edits a finished hole.

### Zaoblení hran, `zh3` TRIED
"vyber hrany pro zaoblení" > click an edge (it lights up) > "vyber hrany pro zaoblení, Enter - konec" > right click >
dialog "zadej hodnotu zaoblení hrany :" (default 5), "odměřit", "převzít", "Barva zaoblení", OK. Stays active.
`3d-fillet`. help: several edges must form one continuous curve; the fillet follows later changes of the body and is
dropped with a warning if it no longer fits.

### Sražení hran, `sh3` TRIED
Same, with "vyber hrany pro sražení, Enter - konec" and "zadej hodnotu sražení hrany :", "Barva sražení".
`3d-chamfer` (B1 dialog, B2 result).

## Selecting, erasing, undo, moving

- **Výběr menu** (`3d-selection-menu`): Ze stromu vše `T`, Celý modelový
  prostor `A`, Výřez kompletně uvnitř `R`, Výřez uvnitř `I`, Výřez venku `U`, Výřez kompletně venku `O`; greyed here:
  Ze stromu jednotlivě `S`, Ze stromu podmnožiny `B`, Podmožiny s rozdíly `N`, Definované skupiny `W`, Jméno nebo
  atributy `E`. Selected bodies turn to wire; the prompt gains ", Enter konec, X vyřadit ;"; right click ends.
- **Mazání, `mp3`** TRIED: A, right click: all gone; prompt "vyber položky k vyřazení" stays until Esc.
- **`und`** TRIED: took back the last hole. `red` not tried.
- **Transformace a kopírování, `tte`** partly: "vyber položky ke změně polohy (nebo kopírování)" > A > right click >
  "umístění tělesa (těles)" + IkonMenu > `k`, `100,0,0`, Enter: preview moved, right click (`3d-transform`). The body
  was afterwards out of the unzoomed front view, so the move seems to have been done. Rotation and copying not tried.
- help: `zrc3` mirror (pick a plane; copies attributes, rename the copy), `zve3` scale about a point, `rbs` breaks
  a Boolean tree back into bodies and tools, `nb3` colour, `zn3`/`zv3` hide/unhide.
- The placing prompt lists its keys: "Poloha : OEMCBKPG@ Posun : tTxXyYzZ Rotace : rRuUvVwW., / Směrování : hij
  Ostatní : A=<>nN +-*/ nekopíruje". None of the Posun/Rotace keys was tried.

## Views and display
- `ppu` top (Půdorys) and `pna` front (Nárys) TRIED, `piz` isometric TRIED, `zau` zoom all TRIED
  (`3d-cylinder-views`, `3d-views-wireframe` C1 top, C2 front).
- Others (menu Pohled): `plb`, `ppb` left/right side, `pzp` back, `pze` bottom, `rpn` square on to a face,
  `x90 x180 x270 y90 y180 y270` turn by steps, `zpr`/`zrd` previous/redo zoom. Mouse per menu: Ctrl+Shift+pick
  button = rotate, Shift+pick = zoom, Ctrl+pick = pan (not tried).
- help: `zs3` switches one body between shaded and wire, `zss` a group; `n3z` 3D display settings (whole body one
  colour or each part its own); `n3r` rotate with arrow keys.

## Output to 2D, IGES, sections
### Export ze 3D do 2D, `e32` TRIED partly (`3d2-converter-export2d`, `3d2-igs-refusal-export-place`)
Dialog "Definuj způsob exportu do 2D :": "bez zakrytí neviditelných hran" / "zakrytí neviditelných hran"; Viditelné
čáry: "převzít barvu ze 3D těles", "Definice čáry"; Neviditelné čáry: "vyznačí neviditelné hrany"; Tečné spoje:
"odstranit tečné spoje", "značit tečné spoje odlišně"; Odstranit: "kryjící se čáry", "spoje na hladkých přechodech";
"exportovat pouze výřez"; buttons "Exportovat vše", OK, Ven. Enter (OK) > "vyber položky k exportu do 2D / RIUO
výřez ; / A všechno ;" > key A, right click > the program goes to 2D: "ukaž referenční bod vkládání (Enter pro
vložení do 0,0)", a magenta outline of the current view follows the cursor (the front view of the union: a 30 x 20
rectangle with one upright edge) > click > dialog "připojený export ze 3D :" **Zachovat, Posunout, Zrušit, Zpět,
Ven**. What stays in the 2D drawing afterwards was not seen (black screen, trap 7).
- help: the view on screen is what is exported (turn the view first); a section is exported the same way with the cut
  switched on. Re-export: `r32` redraws all after the model changed, `zre`, `zrv`, `zpe` cancel, `pr2` old/new;
  `srr`/`srrv` hatch an exported section.

### IGES
Soubor > Export/Import (`hks`), dialog "Hromadná konverze souborů": "z dxf", "do dxf", "z igs", "do igs(2D)",
**"do igs(3D)" greyed**. "do igs(2D)" then "Konvertuj" on the folder of `.dwb` drawings: **"demo nepíše soubory na
disk"** (first file, "1 z 20, ESC stop, soubor : arc"). Nothing written. One try. ("z dxf" does write `.dwb`, see
`how-to.md`.) "z igs" not tried. Settings `igso`, `igsi`: help only.

### Sections
help only: `rez` defines, switches and removes cuts; the cutting tool is a simple body (extrusion or box), not a
union or difference and not in a group.

## Measuring
### Objem, hmotnost a těžiště, `obj` TRIED
"zadej přesnost výpočtu objemu - s rostoucí přesností roste doba výpočtu": hrubá, střední, přesná, nejvyšší; OK >
"vyber těleso (tělesa) pro výpočet objemu" > select, right click > dialog "výsledný objem těles :" (mm^3, dm^3,
m^3), "souřadnice těžiště, od počátku souř. systému :" x y z, "- těžiště vyznačeno značkou v prostoru",
"hmotnost těles :", button **"měrná hmotnost"**, "hmotnost = ?? kg". The button opens "vyber materiál těles :"
(ocel 0,06 %C, 0,23, 0,435, 1,22, ocel s nízkým obsahem Cr a Ni, ocel nerez, ocel rychlořezná, šedá, bílá,
temperovaná litina, ... scrolls) and "měrná hmotnost [g/cm^3] :" 7.87. `3d-volume`, `3d-material-list`.

| body | program | exact circle | 32-sided polygon (by hand) |
|---|---|---|---|
| cylinder d40 l60, volume | 74916.7; centre x=30 | π·400·60 = 75398 | 1248.6·60 = 74915 |
| same, mass at 7.87 | 0.589595 kg | 0.5934 kg | 74916.7·7.87 g = 589.6 g |
| same, surface (`pvt`) | 10024.9 | 10053 | 10025 |
| box 80x50x20 less hole d20 | 64392.3; centre 0,0,40 | 80000-15708 = 64292 | 80000-312.1·50 = 64393 |

### `pvt` surface TRIED
"vyber tělesa (těleso) k určení celkové velikosti povrchu" > "Povrch tělesa (těles) :" mm^2 : 10024.9,
dm^2 : 1.00249, m^2 : 0.0100249. `3d-surface-inertia`.
### `mso` moment of inertia: started, not finished (`3d2-moment`)
"přesnost výpočtu momentu setrvačnosti - s rostoucí přesností roste doba výpočtu" (same four) > "první bod osy, ke
které se určuje J" / "Poloha : O E M C B K D P G @" (`k` `0,0,0` Enter: a mark appears) > "druhý bod osy, ke které
se určuje J" (I typed `0,0,10` without `k`; not taken). help: two axis points, then density.
help only: `vz3` distance with dx dy dz, `so3` coordinates, `br3` point-plane, `bv3` point-cylinder, `rov` cylinder
radius, `uhr` angle of faces, `vzt` distance between bodies, `stat` counts, `klz`/`klzo`/`kos...` interference.
**Surface development** exists (`rzv`, "Rozviny povrchu"; help, manual line 6963): flat faces, cylinder and cone
shells, rectangle-circle transitions, fillets between two planes; gives the 2D shape and a table of XY points.

## Calculations (typed commands, names from the menu file)
`vlo` Ložiska (bearings), `voh` Ohyb nosníku (beam), `tla` Tlačná pružina, `taz` Tažná pružina (springs), `vss`
Šrouby (bolts), `vkk` Kolíky (pins), `vps` Perový spoj (keys), `vds` Drážkování (splines), `vkh` Krut (torsion),
`vrp` Řemenový převod (belts), `vcs` Čelní ozubení, `vks` Kuželové ozubení (gears). `hri` Hřídele is a **drawing**
tool for shafts ("definuj kreslení rotačních součástí": radius, chamfer, options), not a calculation.

### Ložiska, `vlo` TRIED, checked by hand
"Vypocet unosnosti loziska": X, Y, V, "Kuličková"/"Ostatní" (ball/other); load 1: Fr [N], Fa [N], Ln [ot]
("Trvanlivost v hodinách" for hours); "Přidej", "Smaž vše", "Výpis", "Vypočítej"; below: equivalent force, total
life, "Dynamická únosnost [kN]", "Výpočet", "Zpět", "Ven".
Order: fill, **Přidej** (else "Není zadané žádné zatížení!"), Vypočítej (fills equivalent force and life), Výpočet.
X 1, Y 0, V 1, Fr 1000, Fa 0, Ln 125000000 gave 1000 N, 125000000, **5.00 kN**.
By hand: C = P·(L/10^6)^(1/3) = 1000 · 125^(1/3) = 5000 N. Agrees. `3d-bearing-dialog`, `3d-bearing-no-load`,
`3d-calculations` H1, H2.

### Opened only (`3d-calculations`)
- `tla` "Vypocet tlacne pruziny", pre-filled: F8 3000, F1 2000, tau 800, safety 1.1, stroke h 20, G 80500, end coils
  nz 2, ground coils z0 1, D 35, wire d 7.92, "Průměr drátu z normy", type "kontrola"/"výpočet D", "Výpočet".
- `vss` "Vypocet sroubu": "Závit dle normy", load [N], allowed stress [MPa], d3, d2, "Rozměry šroubu z normy",
  bolt and flange stiffness, preloaded or not, "Kontrola".
- `voh` "Staticky vypocet nosniku": "Charakt. nosníku" first, then Průřezy, Podpory, Zatížení, Výpočet, Výpis,
  Uložení výsledků; views of deflection, forces, moments, stresses.

## Libraries (standard parts)
Menu Knihovny as seen in 2D: Šrouby, Podložky, Matice, Kolíky a pera, Ložiska, Ložiska SKF, Drážkování, závity,
Válcované profily, Kroužky a ostatní, Příruby, Hydraulika, Elektro, Pneu, Tolerance, Svary, Razítka
(`3d-extrude-prompt-libraries` I4). No part was inserted.

## Driving notes
Same scripts as `how-to.md`, own prefix, `D=190`. Dialogs open centred on the mouse: move to 440,360 before a
command and the buttons stay put (box dialog OK at 390,604; on a second use two Enters did not close it, the button
did). Repaint a black 2D screen: `xdotool windowminimize W; windowmap W windowactivate W; windowmove W 0 0`.
In the front view after `zau`, the two-box test has its left edge at screen x=42 and right edge at x=838.

---

# Round 3 (29 December 2026): the rest of the 3D menu

Pictures of this round:. Start state: box z 30, x 20, y 10 (axes: x red, y white, z green;
its origin is the middle of the z=0 face, centre of gravity 0,0,15, volume 6000), iso view.

## Move, copy, rotate, mirror, scale (TRIED, checked with `obj`)

Menu Editace. Order: command + Enter > select (`a` = all) > right click (ends selection) > the placing prompt with
IkonMenu. Full text of that prompt:
"umístění tělesa (těles) / Poloha : OEMCBKPG@ Posun : tTxXyYzZ Rotace : rRuUvVwW., / Směrování : hij Ostatní : A=<>nN +-*/ nekopíruje"
(the help lines show after a key or on reopening). Keys act on the own axis cross of the body that carries the group.

- **Move by a distance:** `x` > "zadej hodnotu posunu podle vektoru :" > `50`, Enter. A magenta arrow shows the axis.
- **Copy:** press `+` then Enter: the body stays where it is and a new one hangs on the cursor. Then `y`, `40`, Enter.
  Right click places. With `tte` the command went on asking for a place; **Esc twice** ends it and keeps what was
  placed. The IkonMenu OK button did not end it here (tried once).
- Result of `tte` > a > right > x 50 > + > y 40 > right > Esc Esc: two boxes, `obj` 12000, centre **50, 20, 15**. As
  calculated. Bodies can leave the screen: black screen until `zau`.
- **`*` instead of `+`** (help): identical copies, a change to one goes to all; `ziv` takes one out. `=` steps back.
- **Rotate about the own x axis:** `u` > "zadej úhel rotace podle osy :" [90] > Enter value > right click, Esc Esc.
  Both boxes turned +90 deg about the carrier's x axis; the carrier was the last copy (at 50,40,0): centre went from
  50,20,15 to **50, 25, -20**, which is what a right-hand turn gives. `v`, `w` presumably the y and z axes (not tried).
- **`r` = predefine a rotation axis** (does not ask an angle): dialog "předdefinování osy rotace" / "způsob určení
  vektoru :" "dva body", "osa válcové plochy", "bod a rovina (normála)" > OK > "první bod definovaného vektoru /
  Poloha : O E M C B K D P G @". Cancelled there with Esc.
- **Mirror, `zrc3`:** dialog first: "způsob určení zrcadlové roviny :" "podle osového kříže prvku", "podle osového
  kříže celého tělesa", "podle vybrané roviny", "ze tří bodů" > OK > "vyber prvek, podle jehož osového kříže se určí
  zrcadlová osa" > click an edge of the body > dialog "zrcadlová rovina :" "Rovina os XY / XZ / YZ" (each with the two
  axis colours) > "vyber tělesa k zrcadlení / RIUO výřez ; / A všechno ;" > `a`, right click. It makes a mirrored copy
  and keeps the original: XY plane on the box gave 12000, centre **0, 0, 0**. Esc to leave.
- **Enlarge, `zve3`:** "vyber tělesa ke zvětšení / RIUO výřez ; / A všechno ;" > `a`, right click > "ukaž referenční
  bod (střed zvětšení) / Poloha : O E M C B K D P G @" > `k` `0,0,0` Enter > dialog "zadej hodnotu zvětšení :" (2
  offered), **Enter, Enter**. The two mirrored boxes: 12000 became **96000** (x8), centre 0,0,0.
- After `obj`, close its dialog with Esc (Enter presses "měrná hmotnost", which has the focus).

## Other basic solids (TRIED: `3ku`, `3tr`, `3ko`; dialogs seen: `3kj`, `3kt`, `prch`)
**No sphere and no torus:** menu Základní objemy is Hranol, Válec, Komolý jehlan, Kužel, Přechodka obdelník -
kružnice, Trubka, Kuželová trubka, Koleno trubka, Koleno plné. Each placed with `k` `0,0,0`, right click.

| command | fields | entered | `obj` volume | centre | by hand |
|---|---|---|---|---|---|
| `3ku` cone (truncated) | h, d1, d2 | 30, 20, 10 | 5462.55 | x 11.7858 | 32-gon 5462.6 (true 5497.8); x = 11.786 |
| `3tr` tube | l, d1, d2 | 50, 30, 20 | 19509.3 | x 25 | 32-gon 19509 (true 19635) |
| `3ko` pipe elbow | a, d1, d2, d | 90, 20, 16, 50 | 4300.59 | 0, 16.88, 16.88 | ring 112.37 x bend about 38.3: d is the diameter of the bend (true 4441); drawn with few facets |

- `3kj` truncated pyramid: z, x, y, x1, y1, x2, y2. `3kt` conical tube: l, d1, d2, d3. `prch` goes to the 2D screen:
  "podstava přechodky" (draw the two outlines first). None of the three taken further.
- **`3kp`** (Koleno plné, in the menu file) typed as a command: **"neznámý příkaz"** (once).
- Second use of a basic-body dialog: Enter does not close it, click **OK**.

## Sections, `rez` (TRIED partly; menu "Výstup do 2D a řezy 3D" > "Řez 3D")
Model: the tube, and a box 30x20x10 at 0,0,0 crossing it as the cutting tool.
1. `rez` > dialog "řezy 3D těles", list, "vyber činnost :", buttons "Zapnout-vypnout", "Přidat / vyřadit položky",
   "Přidat řez", "Přejmenovat řez", "Zrušit řez", "Definovat nástroj", "Zrušit nástroj", "Ven" (only Přidat řez and
   Ven enabled at first).
2. "Přidat řez" > "jméno řezu" > `rez1`, Enter, Enter: listed as "0 rez1".
3. "Definovat nástroj" > "vyber těleso, kterým se vytváří řez" > click an edge of the box: the box is no longer drawn,
   the list shows "- rez1".
4. "Přidat / vyřadit položky" > "vyber nebo vyřaď tělesa, která jsou řezána / RIUO výřez ; / A všechno ;". Here `a`,
   right click did not bring the dialog back, and after Esc "Zapnout-vypnout" said
   **"nejsou definována žádná tělesa k řezu"**. So a cut was never seen; how this selection is confirmed is open.

## Standard parts (TRIED with one bolt)
Menu Knihovny in 3D: Šrouby, Podložky, Matice, Kolíky a pera, Ložiska ZKL, Ložiska SKF, Válcované profily, Kroužky a
ostatní, Příruby. (Bearing and rolled profile not inserted: same way, from the help/menu only.)
1. Knihovny > Šrouby: window "GrafickaKnihovna", "vyber prvek": ČSN EN 24014, 24015, 28765, 24017, 28676, ČSN 02 1143,
   1208, ČSN EN ISO 1207, ČSN 02 1146, ČSN EN ISO 2009, ČSN 02 1174, 1176, 1178, "DALŠÍ" (next page).
2. Click a picture: dialog (title `en24014`) "označení" list M1.6 ... M12 (scrolls), "délka [mm]" (empty until a size
   is picked), "hodnoty proměnných", buttons "Nahradit vybrané", OK, Alt., Ven. M10, 55: d 10, l 55, b 26, k 6.4,
   s 16, d1 8.16.
3. OK > placing (`k` `0,60,0`, right click) > Esc. A hex-head bolt lying along +x appears.

## Attributes and parts list (TRIED)
- **`eda3`** "vyber těleso k editaci, mazání nebo zobrazení atributů" > click an edge > dialog "editace - doplnění" /
  "mazání", "vyber položku k editaci :" množství, název - rozměr, norma roz., materiál, materiál výchozí, třída
  odpadu, čistá hmotnost, hrubá hmotnost, číslo výkresu, posice, ... (scrolls). Click a line > field > text, Enter,
  Enter. **Then press OK in the list dialog**: I left it with Esc and the name was not kept.
- **`exa3`** (parts list): file dialog "zadej název souboru, kam psát atributy" > `list1`, Enter, Enter.
  **The demo does write this file**: `lib\list1.arc` (310 bytes, in the dialog's default folder). It holds the
  library bolt's attributes: "Sroub M10x55", množství 1, název - rozměr "Šroub M10x55", norma roz. "ČSN EN 24014",
  původ "*N", rozteč 1.5, třídící znak "02 1101". Bodies without attributes (the tube) are not in it. So
  "3D writes nothing" above is true of IGES, not of parts lists. The dialog came up again afterwards; Esc.
  help: a parts list is also made in 2D from such files (Kusovník).

## Moment of inertia, `mso` (TRIED to the end)
Precision (Enter) > first axis point `k` `0,0,0` Enter > second **`k`** `100,0,0` Enter (each with its own `k`, this
is what was missing before) > "vyber těleso (tělesa) pro výpočet momentu setrvačnosti / E jméno ; RIUO výřez ; /
A všechno ;" > `a`, right click > "Výsledný moment setrvačnosti k ose : 2.38145e-005 * [měrná hmotnost] kg*m^2",
button "měrná hmotnost" > material 7.87 > **"kg*m^2 : 0.00018742"** (= 2.38145e-5 x 7.87). Bodies: the tube
(d30/d20 x 50) on the axis and the M10x55 bolt 60 from it. By hand, roughly: tube 3.2e-6 (x density in g/cm^3),
bolt about 5700 mm^3 x 60^2 = 2.05e-5, together 2.37e-5. Agrees.

## Surface development, `rzv` (TRIED to the settings dialog)
First call said "Soubor dat data\dsrf.dat neexistuje nebo je poškozený. / Data nahrazena souborem
c:\program files (x86)\varicad\lib\data\dsrf.dat. / Funkce se spustí novým vyvoláním." (call it again). Then dialog
"Rozvin teles": "Definuj způsob rozvinu :" pozicovat, zobrazit osový kříž, zapsat do souboru (+ "Název souboru"),
"Min. vzdálenost pozic" 0.0, "Tloušťka materiálu" 0.0, "Odměření tloušťky", "Součinitelé ohybu :" Načíst, Uložit,
Default; "Obrysové čáry :" převzít barvu ze 3D těles, "Definice čáry"; "Pozice :" "Definice čáry"; OK, Ven. No
surface was picked and no development made: open.

## 3D display settings, `n3z` (dialog seen)
"kreslení 3D objektů :" bez zneviditelnění, stínování, stínování s vyznačením hran, stínování se všemi dráty,
stínování se všemi ploškami; součásti stromu stejné barvy; "stupně mezi dráty válcové plochy :" menší hustota,
větší hustota; OK, Ven. Nothing changed. `n3d` (Tvorba 3D): not seen.

## Export to 2D, after placing (more of `e32`)
"ukaž referenční bod vkládání" > click > "připojený export ze 3D :" **Zachovat** (Enter) > a further dialog:
"pokračovat v exportu pohledů", "ukončit, přepnout do 3D", "ukončit, zůstat ve 2D", tick "tento pohled do seznamu
reexportů", OK, Ven.

### Seen on the 2D side (`3d3-export-2d-result`)
"ukončit, zůstat ve 2D", OK: the iso view of the tube and bolt is in the 2D drawing as **yellow lines (colour taken
from the bodies), hidden edges removed**, the facet edges of round surfaces left out. It was black until minimise,
restore and `zau`. The button top right still read "3D", that is, this is the 2D screen. The drawing cannot be saved.

## Driving, round 3
`g.sh NAME "action" ...` in the work folder runs `scripts/x.sh` and puts the snapshots on a sheet `s/NAME.png`; action
`e` minimises and restores. Mouse at 440,360 before a command keeps dialogs in one place: basic-body OK about 390,605,
`obj` OK 390,524. `up.sh` starts display, program, OK on the notice and `3d`. Keep a shell call over 100 s in mind:
give the outer call a longer timeout.
