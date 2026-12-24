# Steps, commands and times

Every step was done in the real program at normal hand speed. The 2D part was one unbroken run (31 steps, 223.5 s with short rests). So was the 3D part (13 steps, 126.4 s of work). No click or letter was lost in either.

- `[90,215]` is a mouse click at that place on the sheet, in millimetres. "Return" is the key. In 2D a colon is typed; in 3D `/` marks a Return between parts.
- Speed is how much the recording may be sped up. x1 means leave it alone. The words `gridon` and `chainent` are typed in full.
- The scripts that did this are `../sheet2d.py` and `../model3d.py`. `../timing.py` adds up the time.

## 2D

| Line | Step | Command or mouse action | Seconds | Speed |
|---|---|---|---|---|
| a1 | finished sheet, still picture | none | | |
| a2 | empty 2D screen, then empty 3D screen | none | | |
| a3 | empty sheet, pointer near the command line | none | | |
| b1 | 5 mm grid | `select grid size 5` Return | 2.9 | x1 |
| b2 | hub, by mouse | hold right button: Draw, DRAW CIRCLE; click RADIUS, 5, space, Action; type `gridon `; [90,215]; click Return | 12.5 | x1 |
| b3 | inner rim | `draw circle radius 25: gridon ` [90,215] Return | 5.7 | x1.3 |
| b3 | outer rim | `draw circle radius 50: gridon ` [90,215] Return | 5.2 | x1.3 |
| b4 | one blade | `draw string: gridon ` [85,240] [80,275] [100,275] [95,240] [85,240] Return | 8.0 | x1 |
| b5 | its spoke | `draw line: gridon ` [90,220] [90,240] Return | 5.1 | x1 |
| b6 | **copy both round** | `rotate entity copy angle 30 ntimes 11:` [90,275] [90,230] `: gridon ` [90,215] Return | 9.8 | x1 |
| b7 | save the wheel | `save drawing name drawings:wheel` Return | 4.5 | x1 |
| c1 | wheel from the side | `draw string: gridon ` [260,275] [255,275] [255,155] [260,155] [260,275] Return | 8.6 | x1.6 |
| c1 | pole | `draw line: gridon ` [260,215] [355,215] Return | 5.3 | x1.6 |
| c1 | tail vane | `draw string: gridon ` [355,220] [395,240] [395,190] [355,210] [355,220] Return | 8.0 | x1.6 |
| d1 | blue for layer 1 | `select laycolour colour 3 layer 1` Return | 4.7 | x1.5 |
| d1 | use layer 1 | `select layer layer 1` Return | 3.0 | x1.5 |
| d2 | one leg | `draw line: x 330 40 x 297 205 ` Return | 4.7 | x1.5 |
| d2 | braces, with half the top bar and the post | `draw string: gridon ` [330,40] [285,85] [315,115] [285,145] [305,165] [285,190] `x 297 205 x 285 205 ` [285,215] Return | 13.4 | x1.5 |
| d3 | footing | `draw line rect: gridon ` [320,40] [340,30] Return | 5.6 | x1.2 |
| d3 | hatch it | `draw xhatch dist 3: chainent ` [335,30] Return | 5.0 | x1.2 |
| d4 | **mirror the half** | `mirror entity copy: window x 283 25 x 345 217 : x 285 40 x 285 200 ` Return | 10.4 | x1 |
| d5 | lower bar | `draw line: gridon ` [255,115] [315,115] Return | 5.2 | x1.5 |
| d5 | upper bar | `draw line: gridon ` [265,165] [305,165] Return | 5.1 | x1.5 |
| d5 | **copy it under the wheel** | `move entity copy: window x 225 25 x 345 217 : gridon ` [285,40] [90,40] Return | 10.7 | x1.5 |
| e1 | ground line | `draw line: gridon ` [15,40] [400,40] Return | 5.4 | x1.6 |
| e1 | green for layer 2 | `select laycolour colour 7 layer 2` Return | 4.9 | x1.6 |
| e1 | use layer 2 | `select layer layer 2` Return | 2.9 | x1.6 |
| e1 | between the feet: 90 | `draw dimension type horizontal: x 45 40 x 135 40 x 90 18 ` Return | 8.7 | x1.6 |
| e2 | height of the tower: 165 | `draw dimension type vertical: x 330 40 x 297 205 x 349 120 ` Return | 8.8 | x1.4 |
| e2 | across the wheel: 120 | `draw dimension type vertical: x 255 155 x 255 275 x 235 215 ` Return | 8.7 | x1.4 |
| e3 | title | `draw text text "WIND PUMP" param height 12: x 300 265 ` Return | 7.8 | x1.7 |
| e3 | hide the grid | `echo grid off` Return | 2.1 | x1.7 |
| e3 | save | `save drawing name drawings:windpump` Return | 4.7 | x1.7 |
| not in the film | DXF | `output dxf name drawings:windpump.dxf` Return | 4.9 | |

## 3D

| Line | Step | Command or mouse action | Seconds | Speed |
|---|---|---|---|---|
| f1 | empty 3D screen | none | | |
| f2 | tip the view | `rotate display x -15 y 30 ` Return | 4.6 | x1 |
| f3 | one leg | `draw line colour 5 ` / `xyz 45 -100 45 xyz 12 65 12 ` Return | 8.9 | x1 |
| f4 | braces for one side | `draw line colour 3 ` / `xyz -45 -100 45 xyz 30 -25 30 xyz -30 -25 30 xyz 20 25 20 xyz -20 25 20 xyz 12 65 12 xyz -12 65 12 ` Return | 22.0 | x1.8 |
| f5 | footing, flat | `draw string closed colour 10 ` / `xyz 35 -100 35 xyz 55 -100 35 xyz 55 -100 55 xyz 35 -100 55 ` Return | 15.3 | x2 |
| f5 | **pull it down** | `project entity colour 10 ` / click the edge at 55,-100,50 / `xyz 0 0 0 xyz 0 -10 0 ` Return | 11.0 | x2 |
| f6 | **copy the corner round** | `rotate copy copies 3 ` / `90 xyz 0 0 0 xyz 0 100 0 all ` Return | 10.1 | x1 |
| g1 | **bring in the wheel** | `add xcad norequesters` / `drawings:wheel.xdr` / `xyz -90 140 25 ` Return | 8.7 | x1 |
| g2 | look at it | none | | |
| g3 | pole | `draw line colour 2 ` / `xyz 0 75 25 xyz 0 75 -70 ` Return | 8.2 | x3 |
| g3 | post | `draw line colour 2 ` / `xyz 0 65 0 xyz 0 75 0 ` Return | 8.1 | x3 |
| g3 | tail vane | `draw string closed colour 2 ` / `xyz 0 80 -70 xyz 0 100 -110 xyz 0 50 -110 xyz 0 70 -70 ` Return | 14.5 | x3 |
| g3 | save | `save drawing norequesters name` / `drawings:windpump.x3d` / Return | 7.6 | x3 |
| h1 | perspective | `set perspective on ` Return | 3.2 | x1 |
| h1 | make it fit | `zoom scale absolute 1.35 ` Return | 4.2 | x1 |
| h2 | look at it | none | | |
| h3 | start the turn | `execute file norequesters ` / `drawings:turn` Return | 5.4 | x1 |
| h4, h5 | **the turn**, 30 to 60 degrees by way of a whole circle | plays by itself; keep the pointer at the bottom right | 93.8 | finished pictures only, one a frame: 13 s |

## Running time

A line's block lasts as long as its voice or its sped-up steps, whichever is longer, plus 0.4 s after each step and 0.45 s after the block.

| Part | Starts at |
|---|---|
| Opening | 0:00 |
| Wheel | 0:25 |
| Side view | 1:26 |
| Tower | 1:42 |
| Figures | 2:38 |
| Standing up | 3:18 |
| Turning | 4:50 |
| End of the last line | 5:30 |
| With 5 s to change programs and a 3 s end card | **about 5:40** |

The voice takes 200 s and was measured line by line. The steps take 329 s before speeding up, not counting the turn.

**How sure:** staying under 8:00 is safe, as 2:20 is spare. The exact length could move by about 30 s either way, because the pictures haven't been fitted to the words yet. The spare time could go on less speeding up, mostly in f4, f5 and g3.

**Quiet stretches:** the longest pause after a line is about 11 s, in g3 (pole, post and tail). The next are under 10 s. It's close to the 12 s limit there, so g3 needs its x3 or a few more words.
