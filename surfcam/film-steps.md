# Steps and times

Everything was done in the real program, in its demonstration mode, from an empty part and in one session, at normal hand speed. Numbers are x, y, z in inches. The points and sizes of the cowl are in the list of parts in `drawings/list.md`.

- "Hand" is how long the step took in seconds, without what was cut out. "Starts at" is where the line starts. **The film is 7:14.2 long**, with a 3 s end card. Most hand work is sped up, up to 3.2 times. The two takes of the cutter run at true speed.
- `tools/film/` has the scripts. `scenes.txt` has all steps, `sc.py` plays and records them, `cut.py` puts the film together, `sheet.py` makes pictures to check it, `flash.py` counts flashes.

| Line | Step | Hand | Voice | Starts at |
|---|---|---|---|---|
| a1 | The finished cowl, a still picture |  | 8.5 | 0:00.0 |
| a2 | The same from the corner, a still picture |  | 12.4 | 0:09.4 |
| a3 | The empty program |  | 11.6 | 0:22.2 |
| b1 | Pointer down the buttons. Options: the button says Inches | 8.5 | 8.8 | 0:34.1 |
| b2 | Click view: the list. Esc. Pointer to cview | 8.8 | 14.0 | 0:43.6 |
| b3 | Layers > Make: LINES 1, FORMER 2, LIP 3, OTHER_HALF 4, SIZES 5 | 12.7 | 9.8 | 0:58.1 |
| c1 | Layer 1, red. Create > Spline > Points > Points, Option on ControlPts | 10.0 | 8.4 | 1:08.4 |
| c2 | The six points of the middle line, Done, Display > Fit | 12.9 | 9.3 | 1:17.6 |
| c2b | Hold | 1.0 | 6.8 | 1:29.4 |
| c3 | White. The same box on Interpolate, the same six points, Done | 19.5 | 10.9 | 1:36.5 |
| c4 | Delete, click the red curve | 3.8 | 6.4 | 1:50.6 |
| e1 | View 2, cyan. Arc > Center/Rad: 3, 0, 180, at 0,0,0. Fit | 12.1 | 11.1 | 1:58.1 |
| e2 | The same at 0,6,0 | 4.5 | 4.6 | 2:09.6 |
| e3 | View 5. Radius 4 at 8,14,0 and 7 at 13,14,0 | 17.2 | 9.5 | 2:14.6 |
| e5 | View 7, Fit | 5.0 | 3.7 | 2:26.1 |
| f1 | Layer 2, yellow. Surface > Drive curv, Single, the middle line | 9.6 | 10.4 | 2:30.2 |
| f2 | The first arch, Center, the arch again. The other three | 12.3 | 10.0 | 2:41.0 |
| f4 | Done | 2.3 | 3.1 | 2:53.7 |
| g1 | Display > Shade > Options: Sort type Full, Shade type Smooth | 7.8 | 8.8 | 2:57.2 |
| g2 | Select > Visible > Done, Shade | 5.4 | 7.3 | 3:06.5 |
| h1 | Redraw. Layer 1, red. Line from -4,1,0 to 4,2,0. Cview 1 | 13.7 | 14.7 | 3:14.8 |
| h2 | Spline > Project, Accept, the surface, the line | 7.2 | 8.5 | 3:32.0 |
| h3 | Layer 2, yellow. Surface > Composite, the surface, Single, the curve | 10.2 | 6.4 | 3:41.0 |
| h4 | Click the long side, Done, Redraw | 6.6 | 5.0 | 3:47.9 |
| i1 | Layer 3, white. Circle > Center/Rad: .5 at 13,21,0 | 9.4 | 9.5 | 3:53.7 |
| i2 | Surface > Revolution, 2 points, 8,14,0 and 13,14,0, the circle, 0 to 180 | 11.6 | 7.4 | 4:03.7 |
| j1 | Layers > Set > Invisible, 1 to 1, Done | 5.1 | 9.1 | 4:11.6 |
| j2 | Layer 4, cview 2. Transform > Mirror > Visible, 0,0,0 and 10,0,0 | 9.8 | 6.2 | 4:21.2 |
| j3 | Copy to layer: current. Return | 4.2 | 4.1 | 4:29.1 |
| j4 | Fit, shade | 7.1 | 5.5 | 4:33.6 |
| r2 | View 1, Fit, shade | 9.5 | 4.3 | 4:41.4 |
| r3 | View 5, Fit, shade | 9.5 | 2.3 | 4:47.5 |
| r1 | View 1, Display > Rotate, Left six times, Esc, Fit, shade | 14.9 | 6.6 | 4:53.1 |
| s0 | View 1, cview 1 (cut out). Layer 5, white. Text/Dim > Style > Text: height .8 | 11.0 | 8.3 | 5:02.2 |
| s1 | Linear: -3,3,0, 3,3,0, number at 0,-1,0. Fit | 9.9 | 9.4 | 5:11.9 |
| s2 | Linear: 13,7,0, 13,21,0, number at 17,14,0. Fit | 9.0 | 5.5 | 5:22.7 |
| n1 | Layers > Set > Invisible, 3 to 5. View 7, Fit | 10.0 | 6.0 | 5:29.1 |
| n2 | Close-up of the arrow. Edit > Surfaces > Side, the surface. Close-up again | 11.5 | 8.1 | 5:37.2 |
| n3 | NC > NC mode > 3 axis, Cut, the surface. Tool Library 10 | 8.9 | 10.1 | 5:47.8 |
| n4 | Scallop value .02 | 4.0 | 10.9 | 5:58.4 |
| n5 | Return twice. Animation wait is 1. Cut off when the cutter is back at the mouth | 16.3 | 8.2 | 6:09.8 |
| n5b | The second take, from the saved part, with a wait of 0 | 14.4 | 6.1 | 6:22.4 |
| n6 | View 2, Fit | 6.2 | 8.1 | 6:28.9 |
| z1 | Files > DXF > Write. The box for the name is cut out | 3.9 | 5.5 | 6:37.4 |
| z2 | Layers > Set > Visible, 2 to 4 | 5.2 | 5.1 | 6:43.5 |
| z3 | View 1, Rotate, Left six times, Fit, shade. Held 3 s after the voice, then the end card for 3 s | 17.6 | 14.2 | 6:49.0 |

## Before recording

- Leave with Exit, not by stopping the program, and start it again.
- After n2, off camera: Options > Display, double-click Tool animation wait, type 1. It has to be done before NC > Cut, as it closes that box.
- After n5, off camera: Esc, save the part and open it again, so that the cutter's path is gone. Set the wait to 0, and go through n3 and n4 again. Open it once more before z1.
- From there on the title bar shows a folder. It's covered in the film for the whole of those recordings.

## What to look after

- Points and Drive curv keep their last setting. The steps set them every time.
- Delete takes effect at the click. There is no Done.
- The letter for Layers is A. L is Delete.
- Fields such as Scallop add typed figures to the old ones. Clear them first.
- The clicks on the net work at one scale only: 0.32205 after the four arches, 0.33223 once layers 3 to 5 are hidden. Don't press Fit in between.
- After the first size, press Fit. The number is below the edge of the picture until then.
- The program is mostly black, so a filter that drops black frames drops everything.
