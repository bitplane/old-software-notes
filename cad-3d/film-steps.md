# Steps and times

Every step was done in the real program at hand speed, with the mouse and keyboard only. The first recording goes from an empty drawing to the sawn knob without a stop, on the black and white screen. The second is the color screen, after a restart. The pictures of the saw, the empty program and the empty page on the color screen are three short extra recordings of the same drawing. `tools/film/rec.py` does all the steps and records them, `cues.py` and `plan2.py` say which piece goes with which words, and `cut.py` puts the film together.

Points are in dots from the middle, across and up. One dot is one millimeter. "px" are screen dots, eight to a millimeter. The emulator ran at 32 MHz.

The seconds are the length of the step in the recording. Voice is the length of the words. The last column is where the words start in the film.

| Line | Step | Seconds | Voice | Starts at |
|---|---|---|---|---|
| a1 | The whole knob on the lid, a still picture |  | 9.3 | 0:00.6 |
| a2 | The program with nothing drawn |  | 10.7 | 0:10.3 |
| b1 | Generate, the pointer on Extrude, then Spin | 10.2 | 7.4 | 0:21.5 |
| b2 | Options > Grid, Options > Snap | 6.9 | 12.0 | 0:29.6 |
| b3 | The slider from 32 to 16 | 4.2 | 8.4 | 0:43.2 |
| b4 | (0,14) (7,13) (13,9) (16,5) (15,1) (11,-1) (8,-3) (8,-10) (10,-12) (10,-14) (0,-14) | 15.7 | 8.4 | 0:52.3 |
| b5 | The outline, close. Arrows for 16, 8, 10 and the 8 that stick out |  | 9.8 | 1:01.3 |
| b6 | Options > Do Spin. Shade 4, color 1, name KNOB | 11.8 | 9.9 | 1:12.0 |
| c1 | Spin, 8 sides: (0,6) (2,6) (2,-16) (0,-16). Shade 3, color 1, DRILL. Before it the drill by itself, after it the drill in the knob, in lines | 22.4 | 11.8 | 1:23.3 |
| c2 | Spin, 24 sides, half size: (0,-7) (5,-7) (14,-8) (22,-11) (28,-12) (28,-15) (26,-15) (26,-13) (21,-12) (13,-9) (5,-8) (0,-8). Shade 6, color 2, LID | 31.6 | 9.6 | 1:35.8 |
| c3 | Spin, 8 sides, snap off, in px: (0,32) (12,8) (12,-112) (12,-128) (32,-128) (32,-144) (0,-144). Shade 7, color 2, SCREW | 26.3 | 9.3 | 1:47.1 |
| c4 | The saw by itself, then in front of half the knob. Generate > Extrude, half size, in px: (5,80) (80,80) (80,-80) (5,-80). Shade 7, color 1, SAW | 19.7 | 9.5 | 1:57.1 |
| c5 | Objects > Select, LID and SAW. Objects > Scale, slider to 200, Return. Then knob and saw in lines | 23.6 | 7.8 | 2:08.1 |
| c6 | File > Save all, KNOB0.3D. The box for the name is left out | 10.2 | 5.2 | 2:18.0 |
| d1 | Join > Do Join: KNOB, DRILL, Subtract, HOLED | 37.5, 27 of it waiting | 11.2 | 2:24.0 |
| d3 | Select HOLED, LID, SCREW. Modes > Solid, camera 20 across and 20 up, Super view | 34.3 | 7.3 | 2:37.1 |
| d4 | HOLED and SAW in lines. Join: HOLED, SAW, Subtract, HALF | 33.6, 24 of it waiting | 4.9 | 2:44.9 |
| d5 | Objects > Home. Solid, camera -10 across, 0 up, zoom 190. Views > Super view | 32.5 | 10.1 | 2:53.2 |
| f1 | The same picture, then the empty Spin page on the color screen, after a restart |  | 10.7 | 3:05.4 |
| f2 | Modes > Set colors, Yellow and White. Then KNOB and LID, camera 20 across, 10 up, zoom 190, Super view | 45.5 | 7.4 | 3:16.8 |
| f3 | KNOB.3D, camera -10 across, 0 up, zoom 190, Super view | 37.9 | 10.0 | 3:25.5 |
| g1 | Zoom 270, Super view. Arrows for the hole, 6 on each side and 8 above | 21.5 | 8.7 | 3:37.8 |
| g2 | The same picture. Arrow for the 7 past the neck |  | 5.5 | 3:47.3 |
| g3 | The same picture without arrows |  | 5.9 | 3:53.3 |
| g4 | The whole of it again |  | 7.7 | 3:59.7 |

The film is 4:14 long with the end card.

- The boxes for loading and saving list the files in the folder, so they're left out.
- At the ST's own 8 MHz the first cut took 105 seconds and the second 89, timed with the same drawing.
- Mono patterns were enlarged by whole numbers only (3, 4, 5 or 6 times) and encoded at a high quality. In the still parts no dot changes from one frame to the next.
- The red arrows were added in the cut. The program has no pointer in Super view.
