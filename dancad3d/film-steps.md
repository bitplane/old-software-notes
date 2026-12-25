# How the film was made

Everything was done by keys in the real program, at hand speed, and filmed from the hidden screen. The program is unchanged and the PC has the real date. DOSBox-X ran at 25,000 cycles. `film-script.txt` has the words. `tools/film/lines.py` has the keys for each line of it, and `timeline.py` says which moment of which take goes with which sentence.

The whole drawing was done in one go, takes t1 to t9, and saved by the program with Back up. The saved places are the ones that we planned, in all 81 lines. t10 to t13 are the macro, the movement, the open gate in colour and the plot.

Drawing is shown at up to about three times the speed. Most of the rails, the brace and the fence are cut: one line every second or so, on the same still view.

| Line | What's done | By hand, s | In the film, s | Starts at |
|---|---|---|---|---|
| a1 | the finished gate in colour, shut, from the start of a take of Preview. Then closer | | 11.8 | 0:01.0 |
| a2 | the same, turned by + in Preview | | 10.4 | 0:12.8 |
| b1 | Draw lines, S 60, G 5 -1 0, `*` | 9 | 10.1 | 0:23.2 |
| b2 | the empty screen, with close-ups of the numbers at the top, from the left two thirds of the screen | | 9.8 | 0:33.3 |
| b3 | D, then G, Del and G, Ins for 5 lines | 39 | 15.6 | 0:43.1 |
| c1 | L, L, N, 14, Return | 5 | 8.5 | 0:58.7 |
| c2 | 3, C. Return, G -0.75 -5.5 -0.25, Escape. Return, G -0.25 2.5 0.25, Escape | 16 | 8.3 | 1:07.1 |
| c3 | New. Return, Escape for the centre, which is the second corner | 4 | 8.5 | 1:15.4 |
| c4 | E, C, E, 2, N. Return, G 10.75 2.5 0.25, Escape, N | 13 | 8.2 | 1:23.9 |
| d1 | D, B, Return, G 0 0 0, Escape | 8 | 5.5 | 1:32.1 |
| d2 | 8 lines. Two are shown whole, the rest cut short | 70 | 14.3 | 1:37.5 |
| d3 | B, 3 lines, then E, C, E, 5 to 14 0 0. Mostly cut | 68 | 7.1 | 1:51.9 |
| e1 | V T, V I, at zoom 42 | 8 | 7.5 | 1:58.9 |
| e2 | V S, zoom 60 | 12 | 5.9 | 2:06.4 |
| f1 | E, R, E, 4, C, 0 21.5 0, Return. Close-up of the corner, 5.1 s, 3.6 of them without speech | 10 | 14.8 | 2:12.3 |
| f2 | the same with 68.5, then a close-up | 10 | 7.6 | 2:27.2 |
| f3 | E, O, E, 4, N. Return, G 0 -0.9 0, Escape | 12 | 11.3 | 2:34.7 |
| g1 | E, O to 0 0 0.25, then E, R with -90 | 23 | 6.7 | 2:46.0 |
| g2 | E, R with -90 | 11 | 8.5 | 2:52.7 |
| g3 | the open gate. Then, off camera, the front view at zoom 130, and the two pins as element 7. From the side they are end-on and can't be seen | 39 | 7.7 | 3:01.2 |
| h1 | off camera: gate shut, V F. C, D, -0.25 -6.5 0 and 10.25 -6.5 0, colour 11, X, letters 0.9 by 0.6, one digit | 32 | 9.7 | 3:08.8 |
| h2 | close-up of the number | | 6.6 | 3:18.5 |
| i1 | Preview: -20 30 0 70 60 1 -5 1, steps 0 -5 0 1 1 0 0, C. Cropped, without the bottom line | 27 | 6.1 | 3:25.2 |
| i2 | + twelve times, - twelve times | 17 | 7.3 | 3:31.3 |
| j1 | B in the Draw Menu, Escape, 3D\GATE.3DE | 16 | 6.9 | 3:38.6 |
| j2 | Write, Abandon, 13 lines typed, F1, W, MAC\OPEN.MAC. The start of the typing, then a close-up of the whole macro for 12 s | 64 | 15.6 | 3:45.5 |
| j3 | Run, MAC\OPEN.MAC, then B | 21 | 7.8 | 4:01.1 |
| j4 | the gate, moving | | 5.6 | 4:08.9 |
| k1 | Hardcopy, Plot, Plot, DRIVERS\DXF.PLT, 0 -90 0 1E18 60 1 0 0, Space, Return. The questions cropped, then the picture, still, at a moment when the outline of the sheet isn't drawn | 28 | 12.9 | 4:14.5 |
| k2 | the gate open, in colour, to the end | | 11.9 | 4:27.3 |

The film is 4:43.2 long, with a 4 s end card.

Before c1, d1 and g3 a colour is set, 5 s each. It's shown once, in c1.

## The macro

`drawings/open.mac`. It draws 19 pictures in about 4 seconds, from 0 to 90 degrees in steps of 5, and plays them at 10 a second. One way takes 1.9 seconds. The film starts with the movement: while the pictures are made, the screen goes black about 5 times a second.

## Traps while filming

- Back up asks when the files are there already. Escape there means that nothing is saved, and the program doesn't say so. Delete the old set first.
- After starting a new element, wait a second before Del. A quick one gets lost, and the first line starts at the wrong place.
- Before a plot, the outline of the sheet blinks many times a second. It's a thin line, and `flash.py` doesn't see it. `thin.py` does.
- Sliding slowly from one view to a closer one makes the thin lines shimmer. All changes of view are cuts.
- Preview and Plot have the author's name and address in the bottom line. Their text screens are cropped to the middle, from 25 to 86 percent of the height. The main menu isn't shown at all.

## The picture

The program draws 640 by 350, and its text screens are 720 by 400. Both filled a 4 by 3 screen, so they're stretched to 1440 by 1080 in the middle of 1920 by 1080, at 30 pictures a second.

## Checks

- No place on the screen has more than 2 flashes in a second (`flash.py`: 4 changes between light and dark at most).
- `distinct.py` shows every different picture in a stretch of film, so that nothing that's there for one frame is missed.
- A speech recogniser heard every line as written, but for spellings such as "why" for Y.
