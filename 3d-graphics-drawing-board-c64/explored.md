# Explored (menu as row.column; tools top to bottom)

## For the writer
- Added with the guide (real VICE, keyset joystick in port 2, walkthrough): the program keeps the first input it gets
  (joystick or keyboard) and ignores the other until reloaded; CTRL (host Tab) ended the demo and, used first, locked
  to the keyboard (`2` = right tried). Demo leaves perspective changed (10, 20 seen). Rotate's fire returns to the menu.
  After auto line removal **fire** returns (right did nothing, unlike the earlier note). Save fixes the drawing
  (`subparts : 1`). `destroy old file (y/n)?  n`: y + RETURN replaced. BackSpace does nothing at `save:`. `load:` +
  bare RETURN shows the first file with `f7=load  f1=quit`. Cursor starts at 0,0,0; 20 taps = 20 units; up+left = z+1,
  down+left = z-1. A loaded subpart file reads `subparts : 0`.
- **The manual is online:** Glentop, "3D Graphics Drawing Board", 1986, ISBN 1 85181 026 9, scan at
  https://files.commodore.software/reference-material/manuals/commodore-64-manuals/software-manuals/3d-graphics-drawing-board-manual.pdf
  (text copy in the work folder: `manual-s.txt`). Retell it, don't copy. It names every icon; second agent checked them in the program.
- Icon names now known: the guide's first guesses were wrong for 1.5 (temporary origin, not reset), 2.2 (reset horizontal, not mirror),
  2.4 (zoom), 3.1 (copy), 3.3 (combine), 3.4 (scale), 3.5 (stretch), 4.4/4.5 (save/load PICTURE, not film), 5.5 (remove lines),
  tool 5 (temporary hide), tool 12 (reset horizontal, not mirror).
- Main-menu commands act on the whole model; tools on the current subpart only.
- From the menu a **diagonal** push goes to the drawing screen; from the tool column right goes back to the menu (tried).
- Point picking (commands that need existing points): the cursor jumps from point to point in drawing order; **down** = previous
  point, up = next; it starts on the last point. No free movement.
- Screen colour (the manual's "traffic lights", seen): green = waiting, amber = expects input, red = working.
- Manual only, not tried: keyboard instead of joystick (1 = up, left-arrow key = down, CTRL = left, 2 = right, space = fire;
  port 1 wiring, so plausible); RUN/STOP at the start menu runs the demo, CTRL ends it (the first agent saw a demo without pressing anything);
  autofire stops the program working; 256 points at most; picture files can't be edited; removed hidden lines come back
  on the next change; interaction table of file kinds (p. 95-96); load by RETURN with no name steps through files (F7 load, F1 quit);
  save prompt has no delete key, RETURN with nothing typed cancels; zooming very small or very large can lose the drawing.
  Manual says `LOAD"HIRES3",8` then `RUN`; our disk copy loads with `LOAD"*",8` then `RUN` (tried).
- Seen: left idle at the menu after loading, the program starts its demonstration by itself.
- Traps (seen): pyramid/prism radius stage only moves sideways; after fixing a subpart the tool arrow stays on `!`; main
  menu rotate/zoom/move change the saved coordinates; perspective and scale don't.

## Main menu (all tried on a box subpart plus a 4-sided pyramid subpart, 13 points 20 lines; numbers from the program's memory)
- [x] 1.1 box: two fires; 8 points 12 lines.
- [x] 1.2 pyramid: number (default 5) fire, up/down, fire -> drawing screen. Centre of base, fire; sideways = radius, fire; apex, fire.
  4 sides, radius 25, height 50 gave 5 points 8 lines as expected. Count 3-50 (manual; 3-45+ seen).
- [x] 1.3 prism: same three fires; third is the other end. 6 sides gave 12 points 18 lines (`testdata/prism`).
- [x] 1.4 line.
- [x] 1.5 temporary origin: toggle; `r` shows on the icon. At the next drawing the status reads 0,0,0 where the pencil starts;
  the saved points are still absolute.
- [x] 2.1 rotate: number = step in degrees (default 5; manual 1-90); fire, fire; status `beta: gamma:`; right = beta+, up = gamma+;
  fire ends. Turns all points about the origin and changes the coordinates (beta 90: x' = -z, z' = x).
- [x] 2.2 reset horizontal: pick three points (fire on each). The whole model is turned so that their plane is level (their y became
  equal, about 30), keeping the first point where it was.
- [x] 2.3 move: cursor moves everything; (+20,+10,+5) added to all 13 points; fire ends.
- [x] 2.4 zoom: number = percent per step (default 10, manual 1-50); fire, fire; up enlarges. Coordinates x1.21 after two steps, about the origin.
- [x] 2.5 perspective (viewing angle): default 0 = none; one push = 1 (held: faster); manual 0-30. Model unchanged; bigger number
  draws it smaller with depth.
- [x] 3.1 copy: current subpart flashes (left/right picks another), fire; the arrow goes to the local move tool and the cursor moves
  the copy; fire. 13p/20l -> 18p/28l, 3 subparts after `!`.
- [x] 3.2 erase subpart: flashing subpart, left/right chooses, fire, `sure?` with flashing stripes, fire. 13p -> 5p (the box erased).
- [x] 3.3 combine: flashing subpart, fire; with only two subparts that one fire joined them (one subpart of 13 points; the menu shows
  `subparts : 0` while it is still open). With more, the manual says a second choice and fire. Three subparts (body + copy of the pyramid): fire on the flashing first
  choice (the current one, 3), then subpart 1 flashed by itself, fire -> 2 subparts, the joined one last and left open
  (menu `subparts : 1`: the panel counts fixed subparts only; one unfixed drawing reads 0). Shots `e2/shots/z-c*`.
- [x] 3.4 scale: number (default 1, manual 1-50). Set to 3: the status shows 90,90,45 for the point 30,30,15, and one push moves 3.
  Stored coordinates and the view unchanged.
- [x] 3.5 stretch: pick a point (fire), move it, fire. Apex to (40,60,15); only that point changed.
- [x] 4.1 save data: `all` / `subpart`, `save:`, name, RETURN -> `ok`. `subpart` (seen): push right, fire, the current subpart flashes, left/right picks, fire, `save:` with an open-circle sign, name,
  RETURN -> `ok`. The box of body as `onepart`: SEQ, name starts $D7 (`testdata/onepart.seq`).
- [x] 4.2 load data: `all` / `subpart`, `load:`, name, RETURN (see testdata).
- [ ] 4.3 save koala: first agent saved one (`new/try/pic.koa`).
- [x] 4.4 save picture / 4.5 load picture (the film-strip icons): `save:` + name -> `ok`. After erase all, 4.5 `load:` + name -> `ok`,
  the menu still says 0 points and the drawing screen shows the saved picture (box and pyramid). No model comes back.
- [x] 5.1 directory: one name at a time in the message panel (`hires3` first), `return=continue  f1=quit`.
- [x] 5.2 print: `printer plotter` -> `mps-801 mps-802` -> `normal enlarge`; printer/mps-801/normal sent 8095 bytes to VICE device 4
  (`testdata/print-body-mps801.bin`, `.png` = VICE mps801 rendering). plotter `normal` with VICE device 6 raw: 347 bytes of 1520
  commands (`testdata/plot-body-1520.bin`, `.png`). The png beside the MPS file was wrong (the 1520's test squares) and
  is made again. mps-802 and `enlarge` not tried.
- [x] 5.3 list coordinates: pick points; status `x: y: p: s:`. p = point number from 0, s = subpart. x,y are **screen pixels** from
  the top left of a 320x200 screen (y down, after perspective), not model coordinates: (-60,-20,0) read 110,116 at perspective 10.
- [x] 5.4 erase all: `sure?`, fire = yes, move = no.
- [x] 5.5 remove lines: first agent ran auto and manual. Auto again on a cube turned 30/25: red while working (all
  lines), then the three hidden edges are gone, amber border on the drawing screen; 12 lines stay in memory (`z-h2`, `z-h3`). Manual: auto only suits convex shapes; manual method: two end points, fire,
  `draw` (move along to draw) or fire again for `remove`, double fire ends; save a picture to keep the result.

## Drawing-screen tools (tried as above; act on the current subpart)
- [x] 1 pencil. [x] 2 rotate: like 2.1 but only the subpart; still about the model's origin, not the subpart's centre.
- [x] 3 move: (0,+20,0) on the pyramid only. [x] 4 zoom: pyramid x1.21, about the origin.
- [x] 5 temporary hide: toggle, icon turns pink; while drawing, earlier work is hidden, and returns afterwards (manual).
- [x] 6 `!` fix (close) subpart: green when there is something to close, red after; `s:` goes up by one.
- [x] 7 `.?` choose point: pick any point; its subpart becomes current (`s:` 2 -> 1).
- [x] 8 erase line: pick both ends, fire on each. 20 -> 19 lines; the points stay.
- [x] 9 `square ?` choose subpart: subparts flash, left/right, fire.
- [x] 10 join points: two picks; 20 -> 21 lines.
- [x] 11 move point: pick a point, then a second one; the **whole subpart** of the first moves so that the first lands on the second.
- [x] 12 reset horizontal: three picks; only the current subpart is turned.

## Pictures
`notes/shots/icons.png` (name under each frame = menu `a21` is 2.1, `t2` is tool 2 and so on).
