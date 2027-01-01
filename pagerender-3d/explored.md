# PageRender3D v1.0: what has been explored (one session, 29 Dec 2026)

## For the writer

### Finish and write (Sonnet, second session, 29 Dec)

`../guide.md` is written; what was and wasn't tried is in `review.md`. Pictures of this session's steps are in the
work folder (`amiga/shots/`, sheets `s1`-`s16`, `w1`-`w6`); scripts `b1.sh`-`w6.sh` and `sheet.py` there.
Two earlier statements were wrong: a name without a path is saved in **`RAM:`** (the program's current drawer), not
on the program's disk; and the Lib menu works once the boot volume is labelled `Page3D`.

**Read first:** this file, `format.md`, `how-to.md`, `../testdata/README.md`; then the ReadMe files on disk 1
(`ReadMe`: corrections to the printed manual, which we don't have; `3DLib/ReadMe`) and disk 2 (`ReadMe`,
`SimpleScripts`, `BasicScripts`, `Stills`, `Videos`, `FontScripts`, `Tools`), and the 90-odd `*.Script` files there:
they are the best list of command syntax. Screens of the menus: `shots/menus.png`, `shots/submenus.png`.

**The program in short:** a facet modeller and renderer. 320x256 PAL page at start; X Y Z axes; below it 28 buttons
and the `3D>` command line; six right-button menus. Objects are lists of coloured 3-to-6-cornered facets, in cm.
The "work object" is the one in memory; `newname` keeps several, `merge` joins them.

**Tried** (details below): load/save of facet, setup, IFF; hand-written facet files; move, rotate, stretch, mirror,
paint, array, hex array, cyclic, extrude, twist, subdivide (6 kinds), erase backs, merge, repro, arch, cone,
crevice, dome, wave, funnel, cylinder, sphere; draw modes, light, wattage, dither, axis/centers off, views,
stereo red-blue, HAM, hires, ray trace, ANIM writing, scripts.
**Only from help/ReadMe/program text:** printing, X-Specs, genlock effect, Lib menu, most Move items.
**Open:** see the unchecked boxes. Most useful next: the 28 buttons, Object Editor, Create Object > Cylindrical,
Lib menu, ShowANIM playback, function keys, Record To, `look`, `gord`, `color`.

**Traps**
- A facet drawn with corners counter-clockwise (seen from the front) is invisible. The file loads and counts fine.
- 7 corners or more: the whole file is refused.
- Tabs, commas, CR LF, blank first line, missing `center` or `axis`: refused (format.md).
- `cylinder`, `sphere` can answer `COMMAND ABORTED...` / `See Large Console Window`; the program's text says
  "This command is too destructive for this object / Your object has been restored". A flat grid lying around the
  z axis was refused (radius 8, 20, 30); the same grid stood upright and moved 20 cm out on x worked at 20.
- `funnel 4`, `cylinder z 8`: `Incorrect argument format`. Right: `funnel z 2`, `cylinder 20`.
- A script stops at the first failing command, and the small console may show nothing.
- `load` of a setup file turned the screen dark red with odd colours until the next drawing (seen twice).
- `ray` took over 110 s for one cube (stock A1200 emulation) and keys typed meanwhile were lost in part.
  The red stop button by the console ends it.
- `color` with an argument: `No Argument for this Command`.
- Releasing the right button over a menu item runs it.

## Checklist
`[x]` tried to completion, `[ ]` open. Test files named are in `../testdata/`.

### Files (menu Page3D)
- [x] Disk:Drawer — `drawer Page3D:` then `load blockpic` worked. The start drawer is `RAM:` (`Can't open "RAM:block"`). The requester itself not used for it.
- [x] Load File on an IFF picture or setup — `load blockpic` showed the saved picture after a restart.
- [x] Load File — requester "Select a Setup, Facet or IFF"; `load NAME`; reply `"cube6" has 6 facets`. Errors: format.md.
- [x] Save File > Picture (IFF) — `save iff as NAME` (scripts: `save iff NAME`).
- [x] Save File > Setup File — `save setup as NAME`.
- [x] Save File > Work Object — `save work as NAME`.
- [ ] Edit File — opens AmigaDOS ED on a text file (program text "ED must be in your C: directory").
- [ ] Delete File — `delete NAME` (used in disk 2 scripts); confirms with "Press RETURN to Confirm DELETE".
- [x] Anim File > Create Anim File — `anim NAME`, `save anim`, `anim off` run from a script (`anim1.anim`).
- [x] Anim File > ShowANIM — typed `showanim -l Results:anim1.anim` played it (s14 k7, k8; keys listed by the player: down pause, up continue, right step, left restart, F keys speed, ESC exit). The menu items themselves and `-c` not run.
- [x] Ray Trace — `ray` (`ray trace`): replies `ray tracing...`, sleeping pointer, red stop button. Not while stereo is on ("Can't ray trace in stereo", program text). A script waits for it: `ray` then `save iff` gave `testdata/pictures/r_ray.iff`.
- [ ] Print — `print` answered `Check that your Printer is ON then Press RETURN` (w3 sheet j10); not continued, no printer.
- [x] Free Memory — `free`: `Free Memory: 9890072 Bytes / Room for about 37310 facets`.
- [ ] Amiga Dos > NewCli / Info / Dir / List.
- [ ] Functions Keys — F1, F5, F6, shift+F6 sent (also with the drawing window clicked first): no visible effect. Not chased.
- [ ] Setlace — menu item; `setlace on` (program text).
- [ ] Create Icons — toggle, on at start; `icons off` accepted and saved in the setup file. Quit [x]: menu, then Return, back to the Shell.


### Setup menu
- [x] Auto Draw — `autodraw off` / `on`. Auto Clear — [ ] `autoclear`.
- [x] Draw Modes > Fill, Lines, Wire Frame — `dmode fill|lines|wire` (`r_fill r_lines r_wire`). Lines = hatched faces with edges, wire = edges only.
- [x] Outlined — `outline on|off` (`r_outline`: edges drawn dark).
- [ ] Draw Modes > Work Enhanced, FrontFacetsOnly (both on at start).
- [x] Draw Modes > Dither Level Off 1 3 7 — `dither off`, `dither 3`, `dither 7` (start 7). `r_dither0` looks almost as `r_fill` here.
- [x] Stereo > Red-Blue — `stereo red-blue` (`r_redblue`); `stereo off`. [ ] X-Specs (LCD glasses; width max 512, needs interlace, program text).
- [x] Light > Off, Natural, More (start), Strange — `light off|natural|more|strange` (`r_lightoff r_natural r_strange`). Off = full face colours.
- [x] Wattage 800 — `watts 100` darkens (`r_watt`). `wattage 100` in a script stopped the script.
- [x] Display > Hires, Ham Mode — `hires on`, `ham on` (`r_hires r_ham`). [x] Interlace `lace on`. [ ] DualScreen. [ ] BitPlanes 1-6 (start 5; hires max 4, lores 5, HAM 6, program text).
- [x] Page Size > Pixels Width/Height — `page width 400`, `page height 400`. [ ] Overscan Full/Half/Quarter/Eight.
- [ ] Page > Dimensions Width/Height in cm (25.0 x 18.8), Positions X/Y.
- [x] DistOPP (distance from observer to page, cm) — `distopp 40` (saved file then showed 44.72, not 40: not explained).
- [ ] Printer > Columns, Rows. [ ] Genlock (`genlock on` accepted and saved; effect not seen). [ ] Default.

### Lib menu
- [x] Load Figure (menu, `star`, 20 facets; `load lib fig5`, 14 facets), Load Letter and Load Number (boxes seen, s10 w1 w2). Volume labelled `Page3D`. Disk:Drawer [ ].

### Object menu
- [x] Create Object > Flat (repeated, the guide's first job). Cylindrical [x]: closed 4-point outline, stop, `8` -> `"my_file" has 32 facets`; an unclosed outline is dropped. Drawn shapes lie on the page, centre about 57.7 57.6 57.7.
- [x] Object Editor: SubDv FCT > Angles on one facet of cube6 (`e_edit`, 9 facets), Exit. Move Pt: clicking a facet near a corner answered `OKAY` but the saved file did not change (once); `Not a facet. Try Again.` when missed. SubDv OBJ, CSys, UD not tried.
- [ ] Merge > Pick Object. [x] All Objects (`../try/boxtri`). Command `merge a b` after `newname a`, `newname b` (`m_merge`); `merge all`. [ ] `work NAME`.
- [x] Erase All — `erase all`. [x] Back Facets — `erase backs` (cube: 6 -> 3, `m_back`). [ ] Facets (pick one), Off Facets (off screen).
- [x] Rotation Axis — `rotation axis THETA PHI` then `rotate DEG` (`o_axis`).
- [x] Array > Rectangular `array NX NY NZ` (`m_array`; `o_sp`), Spacing `array spacing x|y|z CM` (start 15), Hex Array `array hex LEVEL` (`m_hex`: level 2 = 19 copies), Hex Spacing `array hex spacing CM` (`o_hexsp`: level 1 = 7). After `array hex 2` with "15" shown the neighbours were 15 or 30 apart: check which in setup (HexArraySpacing read 30 after `array hex spacing 30`).
- [x] Form Into > Arch `arch x 1` (`f_arch`), Crevice `crevice x 1` (`f_crev`), Dome `dome z 4` (`f_dome`), Funnel `funnel z 2` (`f_fun`), Wave `wave x 3`, `wave radial 3 10` (`f_wave f_waver`).
- [x] Forge Into > Cone `cone 20` (degrees, about z; `f_cone`), Cylinder `cylinder 20` (radius; `f_cyl`), Sphere `sphere 20` (radius; `f_sph`).
- [x] SubDivide Facets > Triangle `subdivide triangles into triangles` (`s_tri`: 1 -> 4), Into Tri `subdivide into triangles` (`m_subt`: square -> 2), Angles `subdivide facet angles` (`m_suba`: -> 4 triangles about the middle), Lines `subdivide facet lines` (`m_subl`: -> 4 squares), Long `subdivide long facets` (`s_long`: -> 2; square unchanged), Bent `subdivide bent facets` (`s_bent`: -> 2 triangles).
- [x] Extrude Facets — `extrude 5` (`m_extr`: square -> closed box 5 deep, 6 facets).
- [x] Twist Facets — `twist 3` (degrees per cm; `m_twist`).

### Move menu
- [x] Object > Center types `move ctr ` (`Enter direction and amount`); To 0 0 0 / To Front work (`move to 0 0 0` -> centre 0 0 0, `move to front` -> 57.679 x3). Observ Point, Light Source, CSys Origin type `move obs `, `move light `, `move csys ` (w6sheet).
- [ ] View Point, Observ Point (`move obs ...`), Light Source (`move light`), CSys Origin (`move csys X Y Z`), Gord Origin (`move gord`, `gord left|down N`).
- [ ] Look > At Object (`look at object`, `look right 5`). [x] View > Top, Side, Front — `view top|side|front` (`r_top r_side r_front`; observer at 30 0 0 for front, the cube fills the page).
- [ ] Coord System > Cartesian, Cylindrical, Spherical, Tetrahedral — `csys spher` accepted; did not change what `save work` writes.

### Script menu
- [x] Record To (`record to Results:rec1`, `move z 1`, `record off`: file holds `script   Results:rec1`, empty line, `move z 1`). Read [x]. Edit, Delete [ ]. Printer recording [ ].

### Typed commands
- [x] `stretch x 2`, `stretch yz .5` form; `rotate z 45`; `mirror x` (adds a mirrored copy: `m_mirror`); `paint 73b`; `paint +b`, `paint -r` (step one channel: f00 -> e02, `p_add`); `repro` (copy; `p_rep`); `cyclic z 4` (4 copies about z: `o_cyc`, 24 facets; on one triangle 15 cm out: `No Can Do, Not Enough Memory`); `echo TEXT`; `clear`; `draw`; `num1=sqrt(16)` -> `num1 = 4.000`.
- [ ] `undo`, `abs`, `newname`/`nn` alone, `title`, `wait`, `pause`, `scroll`, `pointer`, `wbench`, `makedir`, `copy`, `rename`, `type`, `run`, `color`, `enhance`, `ffo`, `detail`, `position`, `dir`, `list`, `info`.
  Variables `num0-9`, `var0`; functions sin cos tan asin acos atan sinh cosh tanh exp pow log (program text).
  Abbreviations from scripts: `w` work, `m` move, `r` rotate, `e` erase, `d` draw, `l` load, `nn` newname.

### Buttons (28, two rows under the page): all pressed (s1-s8, w3, w5 sheets)
- [x] Row 1 types: `go `, `gord `, `look `, `move `, `rotate `, `stretch `, `cyclic `, `mirror `; `repro` runs (`6 new facets`); Wk `Pick work object` (empty space: `Not a facet! Try again`); brush opens the paint panel; Er runs `erase` panel; UD runs `undo`; D runs `draw`.
- [x] Row 2: `up down left right` after go/look/move/gord (`go up`, `look down`, `move left`, `gord right`); circled cross `forward` (circled dot by the same list: `back`, seen only as a button); x y z add the axis and show the slider; `centers off/on`; `axis off/on`; Clr `clear`; {} `{`; `*` after `}` then slider: `{ move x 5; }*2` moved twice.
- [x] Paint panel: R slider (9af), Object `paint 9af`, Pk FCT `paint (3) 0af`, BkGrnd `paint bg 0af`, Reg0 `paint reg0 0af`, Detail `paint detail 9af`, UD, Exit. Pk OBJ: armed, nothing painted on the one click tried.
- [x] Er panel: Object (erased the work object), Pick Object (`Pick object to erase`), Pick Facet, UD, Exit (not pressed).

## Seen while making the fine test drawings (1 January 2027)

Move Pt works (click near a corner, it moves by the amount at once). Read scripts (`read Results:NAME`) run whole batches
of load/change/save. One freeze: a `read` script hung after `save iff` with the sleeping pointer; a restart cured it.
Mouse outlines: walk the pointer in small steps and close 2 pixels below the first point (`testdata/fine/README.md`).
