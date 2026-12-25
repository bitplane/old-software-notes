# Steps

Everything was done with mouse and keys in the real program, at hand speed, in one go after a restart of the computer. The program is unchanged. `tools/film/film.py` has one function for each step, and `tools/film/check.py` compares the saved file with the plan.

"By hand" is the recording, waits included.

| Line | What's done | Step | By hand, s | Film, s | Starts at |
|---|---|---|---|---|---|
| a1 | the finished picture in Preview, the bulb seen from the stool, then the side view with the lines |  |  | 12.1 | 0:01.0 |
| a2 | the empty scene (six colors are in it already), close-up of the tools, the menu with the middle button. Its own recording, step S0 |  |  | 13.5 | 0:13.1 |
| b1 | Sweep/Rotate, the lock on | A | 33 | 8.5 | 0:26.6 |
| b2 | points -400,-150, -150,300, 0,300 (at x 0 click 3 dots left of the middle line), No. of faces 16, Go |  |  | 12.7 | 0:35.1 |
| b3 | Scale, the box, 0.2 0.2 0.2, OK. Then Color, the name, Shade |  |  | 7.0 | 0:47.8 |
| b4 | the same with 0,250, -200,150, -250,0, -200,-150, 0,-250, faces 12, scale 0.04 0.04 0.04 | B | 53 | 7.8 | 0:54.8 |
| b5 | Color, click the name, New Color, 100 80 0, name Bulb, OK. Then the name again, Bulb |  |  | 14.3 | 1:02.6 |
| c1 | cord first: -100,0, -100,50, -50,50, -50,250, -500,250, -500,300, 0,300, faces 8, scale 0.05 1.2 0.05, Cord. Mostly cut. Object, name Stool, Return, Sweep/Rotate: -150,0, -50,50, -50,350, -200,400, -200,450, 0,450, faces 12, scale 0.4 0.4 0.4, Stools | C D | 86 | 7.0 | 1:17.0 |
| c2 | Object, Kitchen, Return, Sweep/Rotate: -350,-450, -350,-400, -50,-350, -50,200, -500,250, -500,300, 0,300, faces 16, scale 0.4 0.4 0.4, moved to 0 -420 0, Wood | E1 | 56 | 7.1 | 1:23.9 |
| c3 | Object, the arrow, Stool, Place, and typed: -270 -600 0; 270 -600 0; 0 -600 -270; 0 -600 270 | E2 | 61 | 7.2 | 1:31.0 |
| d1 | close-up of a stool and the table, nothing clicked |  |  | 10.2 | 1:38.2 |
| d2 | the same |  |  | 9.3 | 1:48.4 |
| d3 | Plane, two corners at -240 -150 0, two at 0 -10 0, all typed. Sight | F1 | 32 | 10.1 | 1:57.7 |
| d4 | Plane, two corners at -240 -80 0, two at 240 -80 0. Sight | F2 | 33 | 3.8 | 2:07.8 |
| e1 | Object, the arrow, Root, Edit. Place Kitchen at 0 0 0. F6 for lines in color. Close-up of the edge | F3 | 30 | 8.4 | 2:11.6 |
| e2 | the same picture, close-up from the eye to the bulb |  |  | 11.9 | 2:20.0 |
| e3 | the same |  |  | 6.2 | 2:31.9 |
| f1 | the arrow in the info box as far as the Kitchen, Delete. The screen full of one color is its own recording, steps S1 and S2. Preview needs up to 15 s there until it's done | G1 | 10 | 13.1 | 2:38.1 |
| f2 | Light, -350 700 -450 (shown in f3). Viewer, 90 -32 -283, OK (the box then says 328 for -32). Shift and the key for Perspective | G2 | 37 | 7.3 | 2:51.2 |
| f3 | menu, View, Preview. A key goes back |  |  | 9.8 | 2:58.4 |
| g1 | front view, the arrow to the shade, Sweep/Rotate, first point pulled from -400,-150 to -400,-300 | H1 | 34 | 7.9 | 3:08.2 |
| g2 | faces 16, Go, scale 0.2 0.2 0.2, Shade |  |  | 5.6 | 3:16.1 |
| g3 | Perspective, Preview, a key. Then the two pictures from the stool next to each other | H2 | 16 | 9.4 | 3:21.7 |
| g4 | the two pictures, then the second one alone |  |  | 6.1 | 3:31.1 |
| h1 | front view, place Kitchen at 0 0 0. Close-up of the edge: line and edge are about 2 dots apart there | I1 | 20 | 6.4 | 3:37.2 |
| h2 | the same, close-up of the level line |  |  | 10.4 | 3:43.6 |
| i1 | Object, Kitchen, Edit; the two planes picked by the arrow, Delete; Plane with the corners -700 -600 -500, -700 -600 1500, 700 -600 1500, 700 -600 -500, Floor. Back to Root. Ctrl-A, 0 130 0, OK. Viewer 20 18 -4500, Perspective | J1 J1b J1c J2 | 118 | 12.8 | 3:54.0 |
| i2 | Preview, a key |  |  | 5.1 | 4:06.8 |
| j1 | F3, lampshade, the little picture dragged into the open folder Kitchen, which is empty before | K | 11 | 5.8 | 4:11.9 |
| j2 | the finished picture again |  |  | 12.4 | 4:17.7 |

In all 630 s by hand, and 4:34 in the film, with 4 s for the end card. K0 opens the folder window, off camera.

A step without a time belongs to the one above it.

# Before recording

- Restart, start file with 256 colors. In 16 million the colored lines come out in wrong colors.
- Close the folder windows that open at the start. The Kitchen folder has to be empty.
- Keep the clicks on empty places away from the parts. An empty place is at 300,200 in the emulator's window.

# Traps

- An outline that starts at the same point as the one before it loses its first point. That's why the socket starts at -100 and the stool at -150.
- An outline has to end at the middle line, not start there. Otherwise the first ring of faces is black in Preview.
- Opening a sweep again sets faces to 10 and scale to 1.
- Color percentages in steps of 20 come out right in the colored lines. 75,75,70 was pink.
- Preview has one lamp, a black background and no way to change either.
- With the kitchen in, Preview from the seat paints giant faces one after the other, and ends in a single flat color.
- Preview uses the top left 640 by 512 dots of the window, so the film has to crop to that.
- Preview changes the screen mode, and the hourglass stays until it's done. The film cuts both out.
