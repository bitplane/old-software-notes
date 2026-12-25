# Steps and times

Every step was done in the real program, the MaxonCAD 2.5 demo, on an emulated Amiga 1200, by a script with mouse and keys. The lines b1 to f4 were recorded one after the other without a stop, from a fresh start of the program. a1 and a2 show the finished drawing and were recorded after the printing.

- Positions are in millimeters from the top left of the sheet, y downward and negative.
- "Recorded" is how many seconds the recording of the line took. "In the film" is how long it's on the screen. Waits when nothing moves were shortened, and what was still too long was sped up, 4.5 times at the most. Only the three typed edges in d4 go faster, 8 times.
- "Starts at" is where the line starts in the finished film. The film is 5:07 long with 4:10 of speech, 3 s of rest on the page and a 4 s end card.
- The program's screen is shown larger where numbers have to be read. That was done when the film was cut, not in the program.
- Set before the film: New drawing "Ring". `rg`: fixed grid, 0.5. Bemaßung > Format der Maßzahl: one decimal, no zeros after the point.
- Text that goes in the T field goes in after the two points, never before.
- `rec.py` records the steps with the help of `ring.py`. It reads every typed number back before Return and checks the measured distances, because keys got lost when the machine was busy. `idle.py` finds the waits, `timeline.py` says which word goes with which step and where the camera looks, `cut.py` puts the film together, `flash.py` counts flashes, and `hear.py` compares the finished film with the script. They're in `tools/film/`.

| Line | What's done | Recorded | In the film | Voice | Starts at |
|---|---|---|---|---|---|
| a1 | the finished ring, still | 10 | 9.3 | 8.1 | 0:00.0 |
| a2 | the pointer goes round the holes, to the green one, to the yellow one, and rests between them | 10 | 11.2 | 10.3 | 0:09.3 |
| a3 | the empty program. The menus Zeichnen and Zeichnung are opened and left again; the pointer stops on Zeichnung ausgeben and Zeichnung speichern | 17 | 12.3 | 11.3 | 0:20.4 |
| b1 | `-` zooms out. `c1 d2 m1`. `k1` three times: X 100, Y -100, radius 82.5, 40, 47.5 | 28 | 13.9 | 12.9 | 0:32.7 |
| b2 | `d1 m5`. `k1` twice: radius 57.5 and 65. `l1`: 100,-12 to 100,-188, and 12,-100 to 188,-100 | 28 | 10.2 | 9.2 | 0:46.6 |
| b3 | `z` round 76,-24 to 136,-72. Green: `k1` at 100,-42.5, radius 3.4, and `b3` for the thread, three points. Yellow: `k1` at 100,-35, radius 4.5 and 7.5. Cut out: a short center line, and grouping each hole with `sm` and Bearbeiten > Gruppe > Gruppieren | 69 | 12.9 | 11.5 | 0:56.7 |
| b4 | `ms`, `pz` on the green hole, `pz` on the yellow one: T shows 7.5 | 7 | 8.3 | 7.7 | 1:09.6 |
| c1 | still | 4 | 9.6 | 8.8 | 1:17.9 |
| c2 | Bearbeiten > Element ändern > Drehen, the yellow hole, 100,-100, start 0, angle -15 | 18 | 10.8 | 9.6 | 1:27.5 |
| c3 | `ms` again: 17.6. That leaves 17.6 - 7.5 - 4 = 6.1 | 6 | 13.5 | 11.9 | 1:38.4 |
| c4 | Drehen, angle -5. `ms`: 22.5. That leaves 11.0 | 21 | 10.4 | 7.0 | 1:51.8 |
| c5 | `v`, `-`. `sm` round both holes. `md`, 100,-100, 0, 90, 3 | 27 | 9.4 | 8.4 | 2:02.2 |
| d1 | `d3`, `l1`: the two marks. The pointer goes down to the middle, then out through the yellow hole | 29 | 10.5 | 9.2 | 2:11.6 |
| d2 | `z` round the top of the section. `py`, the corners, and back to the first. The end of the thread, the mouth of the hole, two green thread lines, the center line | 71 | 13.5 | 12.2 | 2:22.1 |
| d3 | the same for the lower half: `py` twice, three lines, the center line. The pointer goes into the wide part | 73 | 12.4 | 9.8 | 2:35.6 |
| d4 | `v`, `-`. Three edges behind the cut, 222, 241 and 245, points typed. The center line. The pointer shows the rim, then the pocket | 56 | 13.1 | 8.5 | 2:47.9 |
| d5 | `ra`. `sb` and the outline, `ss` and a click inside, Selektion löschen, three times. `ra`, `x` | 34 | 7.9 | 5.9 | 3:01.0 |
| e1 | `z`. `bv` three times: 20, then 3, then 4. The 3 is placed 2.5 away from the 20's arrow, and the 4 is taken from the outer edge (245,-72 first), see the traps in `how-to.md` | 42 | 9.2 | 6.4 | 3:09.0 |
| e2 | `z` round the bore. `bv` four times, points typed: `ø# j6`, `ø# H7`, `ø#` for 80, `ø#` for 165 | 69 | 16.6 | 12.6 | 3:18.1 |
| e3 | `z` round the two holes. `l1` from `pz` to `pz`. `bp`, `ps` on line and thread, `ps` on line and yellow edge, place: 11 | 35 | 10.7 | 8.5 | 3:34.7 |
| e4 | `z`. `bw`: 100,-100, `pz` green, `pz` yellow, place: 20° | 28 | 8.7 | 5.1 | 3:45.4 |
| f1 | `z` round the lower half. The pointer comes from the motor's side, then goes through the screw hole from the gearbox's side | 23 | 11.0 | 9.4 | 3:54.1 |
| f2 | `z` round the upper half. The pointer goes to the gearbox's side, then into the threaded hole from there | 23 | 10.1 | 8.9 | 4:05.1 |
| f3 | `v`. The pointer swings between 0 and 20 degrees over the holes, then goes to the shaft line in the section | 14 | 12.4 | 11.4 | 4:15.2 |
| f4 | `-`. `pf` twice, from the notes to the holes. Zeichnen > Text > Linksbündig, the two notes, the ø with Alt+O. Cut out: Textgröße 5.0, the other letters and the frame, 6,-3 to 271,-194. `v` | 100 | 8.8 | 4.4 | 4:27.6 |
| g1 | Zeichnung > Zeichnung ausgeben > Drucker: density 4, 90° gedreht, max., scale 1:1. Drucken. The wait of 135 s is cut out | 146 | 8.9 | 8.1 | 4:36.4 |
| g2 | the page from the printer's own data, slowly from the front view to the section |  | 6.8 | 5.6 | 4:45.3 |
| g3 | close on the 11, with 3 s of rest at the end |  | 11.2 | 7.6 | 4:52.1 |

The end card, "MaxonCAD 2.5, Amiga, 1994", starts at 5:03.4.

The motor sizes come from ABB's quick reference chart of IEC motors, face mounting B14: size 90 has its bolts on 115, a rim of 95 and M8 screws, size 100 has 130, 110 and M8. Its shaft is 60 long, against 50, and both are measured from the flange face, so with a ring of 20 the new shaft ends 10 farther back. The least wall of 8 and the ring's own sizes were chosen for this drawing.

`pictures/ring-screen.png` is the finished drawing in the program, `pictures/ring-page.png` the printed page, and `drawings/ring.pdf` the same page at full size.
