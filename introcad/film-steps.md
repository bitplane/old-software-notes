# Steps and times

Every step was done in the real program, IntroCAD 2.0, by a script with mouse and keys, a little faster than by hand. Each line of `film-script.txt` was recorded by itself, starting where the one before had stopped. The script checks which object is lit up before it says yes, and stops if something isn't as planned.

- Positions are in inches on the sheet.
- "Recorded" is how many seconds the recording of the line took. "In the film" is how long it's on the screen. Waits when nothing moves were shortened, to 0.2 s at the shortest, clearing old names was cut out, and what was still too long was sped up.
- "Starts at" is where the line starts in the finished film. The film is 4:56 long with 3:56 of speech, 3 s of rest on the finished plan and a 4 s end card.
- `rec.py` records the steps, `idle.py` finds the waits, `timeline.py` says which word goes with which step, and `cut.py` puts the film together. They're in `tools/film/`.
- Before the film, the third colour was made a darker grey, and the fourth, which is the menus' text, a dark blue. With only the grey changed, the menus were hard to read. That's done with Colors > Modify Colors.

| Line | What's done | Recorded | In the film | Voice | Starts at |
|---|---|---|---|---|---|
| a1 | the finished plan, still, without the pointer |  | 12.4 | 10.9 | 0:00.0 |
| a2 | the title picture. Then the empty program, with the pointer going over the seven menus |  | 13.1 | 11.3 | 0:12.4 |
| b1 | Options > Zoom, two corners. Options > GridMesh > Finer, until the bar says 0.25 | 16 | 13.2 | 11.4 | 0:25.5 |
| b2 | Options > Snap to > Grid, ShowXY, the pointer moves about, Rulers off | 12 | 10.1 | 9.3 | 0:38.6 |
| c1 | LineType > Thick. Draw > Line, the short wall in 9 clicks, the last one double. Then the pointer shows the gaps for the door and the window | 19 | 10.7 | 9.9 | 0:48.8 |
| c2 | the long wall started wrong, dropped with the right button, then drawn in 9 clicks | 15 | 10.1 | 9.2 | 0:59.5 |
| c3 | Thick off. Blue, Box for the window. Red, Line for the door. Dashed, Arc: hinge 2,1.25, latch 3.25,1.25, end 2,2.5 | 23 | 13.4 | 11.2 | 1:09.6 |
| d1 | solid, blue. Box, Box, Line. Part > Group, two corners | 21 | 12.6 | 10.1 | 1:23.0 |
| d2 | brown. Box for the desk, Circle for the lamp, box and line for the chair. Group the chair, Part > Save As, the chair, DH1:, CHAIR.prt | 39 | 18.9 | 11.8 | 1:35.6 |
| d3 | green. Box, then a dashed box in front of it. Group | 20 | 10.2 | 8.4 | 1:54.5 |
| d4 | Edit > Move, a click at 4.25,2.5. The wall lights up: no. The wardrobe: yes. Placed against the left wall. Options > ReDraw > Now | 21 | 20.6 | 18.6 | 2:04.6 |
| e1 | the pointer goes to the corner where they meet, then along the wall | 7 | 11.7 | 10.9 | 2:25.2 |
| e2 | Project > Save As, TRY.cad | 13 | 4.0 | 3.7 | 2:36.9 |
| e3 | Edit > Rotate > 90 deg., the wardrobe, yes | 9 | 9.2 | 8.3 | 2:41.0 |
| e4 | Edit > Move, the wardrobe, beside the door. ReDraw > Now. The pointer goes along the long wall, one piece at a time with the words, and rests at the end | 17 | 16.6 | 11.0 | 2:50.1 |
| f1 | Part > Open. CHAIR.prt is already in the name field. Placed at 4.75,4.5. Edit > Snap > No Distort, no to the wall, yes to the chair. Rotate 90 twice, the same way. ReDraw > Now | 33 | 17.2 | 10.7 | 3:06.7 |
| g1 | Project > Save As, PLAN.cad | 11 | 6.2 | 5.7 | 3:23.9 |
| g2 | red. Three lines, then Group | 16 | 7.4 | 6.1 | 3:30.1 |
| g3 | Draw > Clone, placed at the bottom, partly off the screen. Rotate 90. Size > Free, the right end pulled from 5.75 to 7.25. ReDraw > Now | 26 | 12.2 | 8.8 | 3:37.5 |
| h1 | black. Draw > Cursor and typing, five times | 24 | 12.8 | 9.9 | 3:49.6 |
| h2 | 1 IN = 2 FT. Draw > TextSize, two corners. BEDROOM. Options > Grid > Off, ReDraw > Now | 19 | 8.2 | 7.4 | 4:02.4 |
| i1 | Project > Save As, BEDROOM.cad | 11 | 5.4 | 5.0 | 4:10.6 |
| i2 | Project > -->ADraw. The window offers BEDROOM.cad. Changed to BEDROOM.adraw | 14 | 12.5 | 11.2 | 4:16.0 |
| i3 | Project > Print > Drawing, Epson LQ-1000, 180 dots, 1:1, landscape, to a file. Waiting for the file is cut. Then the page as printed, drawn from the print file, for 2 s | 31 | 11.2 | 5.9 | 4:28.4 |
| i4 | the finished plan again, still, with 3 s of rest |  | 12.4 | 8.8 | 4:39.7 |
