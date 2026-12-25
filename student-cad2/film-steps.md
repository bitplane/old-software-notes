# Steps and times

Every step was done in the real program in one unbroken run of 12 minutes, from an empty drawing, at hand speed, with the mouse and keyboard only. Places are in meters from the upper left inside corner of the hall. Only the first round table is counted from the corner of the sheet. The steps are in `tools/film/hall.py`, and `tools/film/film.py` plays them and records. `cues.py` says what is seen with which words, `plan2.py` and `cut.py` put the film together, and `flash.py` and `shimmer.py` check it. `sums.py` checks the sizes of the hall and the numbers in the script.

The seconds are the length of the step in the recording. Voice is the length of the words. The last column is where the words start in the finished film, which is 5:01 long.

| Line | Step | Seconds | Voice | Starts at |
|---|---|---|---|---|
| a1 | The finished plan, a still picture |  | 12.2 | 0:00.6 |
| a2 | The empty sheet. Opening it isn't shown, because the program starts with a list of files |  | 10.5 | 0:13.3 |
| b1 | Stellen > Raster: 15, on, OK | 4.3 | 13.6 | 0:24.5 |
| c1 | Double-click an empty spot, circle tool. Eight circles of 0.15 m at 1.05 up, down and to the sides, and 0.75 both ways on the slants, around (1.65, 1.65) | 28.1 | 6.1 | 0:39.0 |
| c2 | Filled circle, slanted lines, radius 0.75. Alles, Erstellen, ROUND | 22.9 | 8.1 | 0:48.8 |
| c3 | Zoom > Faktor 3. Drag the table to (4.20, 1.50). Kopieren, click an empty place, click the copy, drag it to 3.15 further right. The same again | 33.2 | 9.4 | 0:58.5 |
| c4 | Mark the three with Shift, Erstellen, THREE. Kopieren, drag to 3.15 below | 23.3 | 4.5 | 1:12.4 |
| d1 | Filled box, solid black. Seven pieces, 0.15 thick, with gaps for doors and windows | 47.2 | 8.7 | 1:17.5 |
| d2 | Six more pieces, the hatch and the counter as boxes, the sink as a round box, two circles | 70.7 | 9.5 | 1:26.6 |
| d3 | Filled box 0.75 x 2.40 in checks. The words FOOD and KITCHEN | 44.8 | 6.8 | 1:42.8 |
| d4 | A line and an arc for each door. The words SIDE DOOR and DOOR | 53.8 | 11.1 | 1:51.8 |
| e1 | Text, size 4: 6 x 8 = 48 | 25.3 | 7.7 | 2:05.2 |
| e2 | The picture stands still |  | 7.4 | 2:14.0 |
| f1 | Ctrl+S. Mark both rows, Edit > Löschen, Return for OK. Ctrl+X and Faktor 3 to redraw | 18.7 | 10.4 | 2:21.9 |
| g1 | Zoom > Faktor 0.6, Seite, Teil, click at (2.58, 0.84) | 9.8 | 9.4 | 2:37.7 |
| g2 | Stellen > Raster: 3, on, OK | 4.3 | 9.9 | 2:48.0 |
| g3 | Filled box 0.42 x 0.06, solid. Box 0.42 x 0.36. Mark both, Erstellen, CHAIR | 35.1 | 4.9 | 2:58.5 |
| g4 | Kopieren, drag to 0.60 along, mark both, TWO. Kopieren, drag to 1.20 along, mark both, FOUR | 32.4 | 10.2 | 3:04.8 |
| g5 | Kopieren, Edit > Spiegeln hor., drag below | 17.0 | 4.7 | 3:18.4 |
| g6 | Filled box 2.40 x 0.75, slanted lines. Mark all three pieces, EIGHT | 28.6 | 6.0 | 3:26.7 |
| h1 | Raster 15, Faktor 3, Seite, Teil in the upper left corner. Kopieren, drag to 2.40 along, mark both, SIXTEEN | 36.9 | 5.2 | 3:33.7 |
| h2 | Kopieren, drag to 4.80 along, mark both, ROW | 16.6 | 0.9 | 3:43.6 |
| h3 | Kopieren, drag to 2.40 below. Edit > Text edit: 8 x 8 = 64 | 20.6 | 4.3 | 3:49.3 |
| i1 | Umrandungen off, light dots. Three filled boxes, 0.90 wide. Umrandungen on | 37.5 | 12.6 | 3:58.8 |
| i2 | Two boxes in the gaps of the bottom wall | 15.5 | 6.2 | 4:14.3 |
| i3 | Text, size 4: SUPPER FOR 60. Four boxes of 1.50, black and white in turn. 6 m | 65.6 | 5.4 | 4:23.2 |
| j1 | Ctrl+X and Faktor 3 to redraw. Ctrl+S | 11.6 | 9.5 | 4:33.2 |
| j2 | The finished plan |  | 9.2 | 4:44.7 |

## Where the numbers come from

- 24 inches for a seated person: National Kitchen and Bath Association, Kitchen Planning Guidelines, https://kb.nkba.org/uploads/2022/05/Kitchen-Planning-Guidelines.pdf
- An occupied chair counted as 19 inches from the table edge, 36 inches for the way out, and the width between rows: Minnesota Rules 1305.1018, https://www.law.cornell.edu/regulations/minnesota/Minn-R-1305-1018
- Between the rows, that rule asks for 12 inches and half an inch more for every foot, or part of one, beyond 12 feet. A row of 9.60 m is 31.5 feet, so 12 + 20 x 0.5 = 22 inches, or 0.56 m, between lines 19 inches from the tables. There is 1.65 - 2 x 0.483 = 0.685 m. The 65 cm in the film is measured with half a meter for each person instead.
- The hall, the kitchen, the chair, the length of the tables and the space for the line are our own.
