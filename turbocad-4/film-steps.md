# Steps

The film is 4:34 long and has one take, of 525 seconds. Every command and click is in the table, at the speed of a hand, from an empty drawing. Positions in the drawing are inches, the tree is at 45,60. Screen and window positions are pixels. A typed point goes into the X and Y fields at the lower right. "point at" followed by a key means: move there, then press I for the nearest crossing or V for the nearest corner.

In `tools/film`, `geo.py` has the numbers, `mkplan.py` writes the steps, `film.py` does them, and `timeline.py` says which part of the recording is seen with which sentence.

## Before the film

- Start the program fresh and press Try First in its notice. The notice has a phone number and an address in it, so it isn't in the film.
- View > Symbols Palette closes the palette. The page then sits where the steps expect it. The palette comes back with every start.
- Shift+A (Absolute Coords) must be on. It's the first thing in step `new`.

## The steps

| Line | Step | Seconds | What |
|---|---|---|---|
| off camera | new | 3.4 | key Escape, key Escape, key shift+a, key Escape, key ctrl+n, press New TurboCAD Drawing at 27,174 |
| a2 | units | 9.6 | Options > Units and Scale..., press Drawing Setup at 225,176, `1" = 1'-0"`, key Tab, press Drawing Setup at 157,298, key End, key Return, press Drawing Setup at 199,294, press Drawing Setup at 199,294, press Drawing Setup at 53,394 |
| off camera | dimset | 5.5 | screen right-click 592,33, press Properties at 158,18, set Properties : 208,268 : 12, press Properties at 374,61 |
| a1 | barkset | 7.9 | screen right-click 503,33, press Properties at 125,18, press Properties at 75,148, press Properties at 291,61, key End, press Properties at 225,210, press Properties at 374,61 |
| b1 | trunk | 8.9 | Insert > Circle/Ellipse > Center and Point, type X, Y 45,60, screen click 187,899, `60`, key Return, key Escape |
| b2 | slants | 13.2 | Insert > Construction > Angular Line, type X, Y 45,60, field at x 70: 60, key Return, type X, Y 45,60, field at x 70: 120, key Return, key Escape |
| b3 | levels | 16.2 | Insert > Construction > Horizontal Line, type X, Y 45,44.5, type X, Y 45,39, type X, Y 45,38.5, type X, Y 45,33, type X, Y 45,32.5, type X, Y 45,27, key Escape |
| c1 | woodset | 11.0 | screen right-click 460,33, press Properties at 80,18, set Properties : 232,253 : .03, key Tab, press Properties at 125,18, press Properties at 75,148, press Properties at 291,61, key Home, press Properties at 225,162, press Properties at 374,61 |
| c1 | board1 | 8.9 | Insert > Line > Irregular Polygon, point at 33.28,39.40, key i, point at 56.72,39.40, key i, point at 53.55,44.10, key i, point at 36.45,44.10, key i, screen right-click 760,300, screen click 820,389, key Escape |
| c2 | board2 | 9.1 | Insert > Line > Irregular Polygon, point at 29.81,33.40, key i, point at 60.19,33.40, key i, point at 57.01,38.10, key i, point at 32.99,38.10, key i, screen right-click 760,300, screen click 820,389, key Escape |
| c2 | board3 | 9.2 | Insert > Line > Irregular Polygon, point at 26.35,27.40, key i, point at 63.65,27.40, key i, point at 60.48,32.10, key i, point at 29.52,32.10, key i, screen right-click 760,300, screen click 820,389, key Escape |
| c3 | sizes | 19.7 | Insert > Dimension > Horizontal, point at 26.25,27.30, key v, point at 63.75,27.30, key v, click 45,15.4, key Escape, Insert > Dimension > Horizontal, point at 29.71,33.30, key v, point at 60.29,33.30, key v, click 45,11.8, key Escape, Insert > Dimension > Horizontal, point at 33.18,39.30, key v, point at 56.82,39.30, key v, click 45,8.2, key Escape |
| d1 | thicker | 7.3 | screen click 338,33, click 45,57, field at x 78: 1.2, field at x 162: 1.2, key Return, key Escape |
| d2 | newlevel | 6.2 | Insert > Construction > Horizontal Line, type X, Y 45,25, key Escape |
| d2 | stretch1 | 7.7 | Modify > Stretch, drag 21,47 to 69,26.0, point at 26.35,27.30, key v, point at 25.19,25.3, key i |
| d3 | stretch2 | 4.8 | drag 50.79,45 to 69,24.0, point at 62.50,25.30, key v, point at 64.81,25.3, key i, key Escape |
| e1 | unguide | 4.6 | key Escape, Edit > Clear > All Constructions |
| e1 | pickseat | 5.0 | key Escape, screen click 338,33, click 37,40, Shift+click 37.00,34.00, Shift+click 37.00,28.00 |
| e1 | seats | 11.9 | screen click 62,11, screen click 62,245, move to 304,245, screen click 310,262, field at x 365: 6, type X, Y 45,60, screen click 450,899, `60`, key Return, key Escape |
| e2 | dashset | 9.9 | screen right-click 460,33, press Properties at 125,18, press Properties at 75,115, press Properties at 80,18, press Properties at 75,200, set Properties : 228,149 : .4, set Properties : 232,253 : 0, key Tab, press Properties at 374,61 |
| e2 | leg | 17.7 | Insert > Line > Rectangle, type X, Y 65.25,58.25, type X, Y 84.25,61.75, type X, Y 65.25,58.25, type X, Y 68.75,61.75, type X, Y 80.75,58.25, type X, Y 84.25,61.75, key Escape |
| e3 | cleat | 9.4 | Insert > Line > Rectangle, type X, Y 43.25,26, type X, Y 46.75,41.5, key Escape |
| e3 | pickleg | 6.0 | screen click 338,33, click 73,61.75, Shift+click 68.75,60.70, Shift+click 80.75,60.70, Shift+click 43.25,30.00 |
| e3 | legs | 11.9 | screen click 62,11, screen click 62,245, move to 264,245, screen click 270,262, field at x 365: 6, type X, Y 45,60, screen click 450,899, `60`, key Return, key Escape |
| e4 | heartset | 8.3 | screen right-click 503,33, press Properties at 125,18, press Properties at 75,148, press Properties at 291,61, key Home, press Properties at 225,194, press Properties at 374,61 |
| e4 | heart | 8.3 | Insert > Circle/Ellipse > Center and Point, type X, Y 45,60, screen click 76,899, `10`, key Return, key Escape |
| e4 | ringset | 5.0 | screen right-click 503,33, press Properties at 125,18, press Properties at 75,115, press Properties at 374,61 |
| e4 | rings | 22.9 | Insert > Circle/Ellipse > Center and Point, type X, Y 45,60, screen click 76,899, `7`, key Return, type X, Y 45,60, screen click 76,899, `4`, key Return, type X, Y 45,60, screen click 76,899, `1.5`, key Return, type X, Y 45,60, screen click 76,899, `16.6`, key Return, key Escape |
| f1 | earthset | 8.4 | screen right-click 614,33, press Properties at 125,18, press Properties at 75,148, press Properties at 291,61, key Home, press Properties at 225,210, press Properties at 374,61 |
| f1 | earth | 8.4 | screen click 338,33, click 28.40,60, Shift+click 33.5,60, Format > Create Hatch, screen click 338,33, key Escape |
| f2 | grassset | 8.2 | screen right-click 503,33, press Properties at 125,18, press Properties at 75,148, press Properties at 291,61, key Home, key Next, key Next, press Properties at 225,162, press Properties at 374,61 |
| f2 | grass | 8.9 | Insert > Circle/Ellipse > Center and Point, type X, Y 45,60, screen click 76,899, `41`, key Return, key Escape |
| f2 | back | 9.2 | screen click 338,33, click 45,101, Format > Send to Back, screen click 338,33, key Escape, View > Redraw |
| g1 | angle | 6.6 | Insert > Dimension > Angular, click 33,95, click 63.48,92, click 52.21,87.5, key Escape |
| g2 | view | 7.4 | View > Create View, click 48.2,80.4, click 68.2,99.4, press Create Named View at 110,44, type `CORNER`, press Create Named View at 263,21 |
| g2 | frame | 11.1 | Insert > Viewport, type X, Y 90,57, type X, Y 130,95, press Named View at 100,37, type `CORNER`, press Named View at 262,26, key Escape |
| g3 | caption | 12.1 | Insert > Text, field at x 78: 2.5, click 90,54.5, click 90,54.5, type `One corner, twice as large. Set the saw to 30.`, key Return, key Escape, Insert > Text, key Escape |
| h1 | stripset | 11.5 | screen right-click 460,33, press Properties at 80,18, press Properties at 75,113, set Properties : 232,253 : .03, key Tab, press Properties at 125,18, press Properties at 75,148, press Properties at 291,61, key Home, press Properties at 225,162, press Properties at 374,61 |
| h1 | strip | 29.9 | Insert > Line > Rectangle, type X, Y 3,1, type X, Y 99,6.5, key Escape, Insert > Line > Single, type X, Y 3.14,1, type X, Y 6.32,6.5, type X, Y 43.56,1, type X, Y 40.38,6.5, type X, Y 70.84,1, type X, Y 74.01,6.5, type X, Y 97.54,1, type X, Y 94.37,6.5, key Escape |
| h1 | names | 26.5 | Insert > Text, field at x 78: 2.5, click 19,5, click 19,5, type `40 7/16`, key Return, key Escape, Insert > Text, click 54,5, type `33 1/2`, key Return, key Escape, Insert > Text, click 80,5, type `26 9/16`, key Return, key Escape, Insert > Text, click 72,11.5, type `Cut 6 boards like this`, key Return, key Escape, Insert > Text, key Escape |
| h2 | side | 29.4 | Insert > Line > Rectangle, type X, Y 101.3,12, type X, Y 104.8,25, type X, Y 116.8,12, type X, Y 120.3,25, type X, Y 101.3,25, type X, Y 120.3,28.5, type X, Y 101.25,28.5, type X, Y 107.5,30, type X, Y 108.25,28.5, type X, Y 114.5,30, type X, Y 115.25,28.5, type X, Y 121.5,30, key Escape |
| h2 | stoneset | 8.4 | screen right-click 460,33, press Properties at 125,18, press Properties at 75,148, press Properties at 291,61, key Home, press Properties at 225,130, press Properties at 374,61 |
| h2 | stones | 12.8 | Insert > Line > Rectangle, type X, Y 99.8,10.5, type X, Y 106.3,12, type X, Y 115.3,10.5, type X, Y 121.8,12, key Escape |
| h2 | height | 8.1 | Insert > Dimension > Vertical, point at 120.10,12.30, key v, point at 121.30,29.80, key v, click 126,21, key Escape |
| h2 | sets | 11.5 | Insert > Text, field at x 78: 2.5, click 97,34.5, click 97,34.5, type `6 sets of legs like this`, key Return, key Escape, Insert > Text, key Escape |
| h3 | words | 23.2 | Insert > Text, field at x 78: 2.5, click 90,47, click 90,47, type `6 of 2 x 6 x 8 ft, seat`, key Return, key Escape, Insert > Text, click 90,43, type `3 of 4 x 4 x 8 ft, legs`, key Return, key Escape, Insert > Text, click 90,39, type `1 of 2 x 4 x 8 ft, under the seat`, key Return, key Escape, Insert > Text, key Escape |
| h4 | title | 11.0 | Insert > Text, field at x 78: 3.5, click 90,101, click 90,101, type `Bench around an old tree`, key Return, key Escape, Insert > Text, key Escape |
| h4 | look | 3.1 | key Escape, move to 1240,560 |

## What isn't in the film

- The six windows where colors are chosen, and most of the typing of points for the legs, the leg set and the rings.
- The third size, the text height, and the title being typed.
- The strip below the window and the clock are cropped off.

## Watch for

- When a window closes, it leaves a black hole for up to half a second. The film cuts before that.
- The Edit menu gets wider when its first line is long ("Undo Delete all Constructions"). Its submenu is then farther right, so `seats` clicks at 310 and `legs` at 270.
- Never click on a corner or a middle of the box around a selected object: that's a handle, and it squashes the object.
- After Send to Back, the old order stays on the screen until View > Redraw.
