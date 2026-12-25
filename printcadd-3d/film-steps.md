# How the film was made

Everything was done by keys in the real program, at the speed of a hand. The program is unchanged, freshly unpacked and without its settings file, so it asks for the screen the first time. DOSBox-X runs at 25,000 cycles.

The whole drawing was done in one go, after a rehearsal in another fresh folder. `film-script.txt` has the words.

"By hand" is how long the step took in a test before. "Film" is the time that the line has, with the pause after it.

| Line | What's done | By hand, s | Film, s | Starts at |
|---|---|---|---|---|
| a1 | the finished oven, solid, then the doorway up close |  | 7.6 | 0:00.8 |
| a2 | the oven, then from the side with the near half off, so that the red cut shows, then the oven again |  | 11.1 | 0:08.4 |
| a3 | the box with the version, up close, then the empty screen |  | 4.6 | 0:19.6 |
| b1 | the empty screen, then System, Directry, Optimise. The menu, up close | 2 | 10.7 | 0:24.1 |
| b2 | the folder it suggests, then `C:\COPY`, Return | 2 | 10.1 | 0:34.8 |
| c1 | File, Create, Drawing, OVEN, inches, 130, grid 1 1 1 | 16 | 7.7 | 0:45.0 |
| c2 | vIew, Rotate, the three angles | 9 | 9.8 | 0:52.7 |
| c3 | Curv, Rectangle -30,-36,0 to 30,28,0, drawn before the view was turned and shown from the corner. Surf, Thickness, 40 | 13 | 10.0 | 1:02.4 |
| d1 | view Front with the axes set to it, zoom 1.1. Line with 10 points, then ptRadcirc with 8 sides, 0 to 180. Three points are shown whole, the rest is cut | 41 | 10.2 | 1:12.4 |
| d2 | Surf, Last | 5 | 7.0 | 1:22.6 |
| d3 | Thickness 10 | 4 | 3.4 | 1:29.6 |
| d3b | cOlr, Fill up close, with the red box at the top left | 13 | 9.7 | 1:33.0 |
| d4 | view Top. Two rectangles, Surf, Point between them, Thickness 16. The cap is cut to its end | 73 | 16.5 | 1:42.7 |
| e1 | fill brown, layer "Far half", view Right. ptRadcirc twice, 4 sides, 0 to 90. The line of the top part is cut to its end | 53 | 9.3 | 1:59.3 |
| e2 | Surf, Revolve, 7 steps of 22.5 | 13 | 9.2 | 2:08.6 |
| e3 | Revolve the top part, 1 step | 13 | 10.2 | 2:17.7 |
| e4 | fill red, the cut as a face, and the same with the lines hidden. Then layer "Near half" and Revolve twice the other way. Mostly cut | 76 | 9.4 | 2:28.0 |
| f1 | the oven in wires, from the corner. Rdrw, Quickhide | 12 | 7.2 | 2:37.4 |
| f2 | Newsort, Centresort (4 s) with the doorway up close, then Truesort (32 s, cut to 4) | 36 | 10.8 | 2:44.6 |
| g1 | the doorway, then lAyr, Lock, "Near half". View Right, Quickhide | 22 | 8.7 | 2:55.4 |
| g2 | Dims, Align from 0,0,40 to 0,0,60. The number up close | 14 | 7.2 | 3:04.1 |
| g3 | the number up close, with 63% of 20 = 12.6 in beside it |  | 6.1 | 3:11.3 |
| g4 | view Front, Dims, Align at the doorway. The number up close, with 10 of 20 = 50% beside it | 22 | 7.2 | 3:17.4 |
| h1 | the front with the size 10", then lAyr, Lock, "Far half", and the front without the dome |  | 7.7 | 3:24.6 |
| h2 | Mdfy, Stretch, a box round the top of the doorway, 0,-30,50 to 0,-30,53 | 18 | 8.8 | 3:32.3 |
| h3 | the 10" up close, Mdfy, Deletelast three times, Dims, Align again | 14 | 7.5 | 3:41.1 |
| h4 | the 13" up close, with 13 of 20 = 65% beside it |  | 6.0 | 3:48.6 |
| i1 | both halves on. Wndw, Resize and three times Create, the views, Wndw, Perspective. The windows are cut one after another | 66 | 12.2 | 3:54.6 |
| i2 | Rdrw, regenAll, then Quickhide in the last window (39 s, cut to 3) | 44 | 7.7 | 4:06.8 |
| j1 | Exit, File, Quit, Yes. `DIR OVEN.*`, `PRCAD`, File, Load, OVEN | 17 | 8.1 | 4:14.5 |
| j2 | the size inside, the size of the door, then the solid oven to the end |  | 9.4 | 4:22.6 |

The voice speaks for 232.5 s. The end card starts at 4:32.0 and lasts 4 s. The film is 4:36 long.

## What has to be cut

- Waiting: Truesort, and the hidden lines in the last window.
- Typing points: the outline of the front, the cap, the top part of the dome and the cut are shown in part. Each cut goes from a typed point to the finished shape.
- Picking an edge for Revolve and Thickness takes 1 or 2 seconds each time and is shown once.

## Things that go wrong if you do them another way

- Type points along the axes of the drawing (Absdraw). After the axes are set to a view, their zero is the middle of the window.
- Thickness goes along your own axes. So the front is drawn in the front view, and the chimney in the top view.
- Take ptRadcirc for the arcs. 3ptArc went wrong in an upright view.
- Turn the top part of the dome before the other half exists. After that, the pick took a wrong shape.
- Turn off both halves before Stretch. It moves every corner in the box that's on the screen, through the whole depth. The digits of the 20" size were in the box too, and moved up by 3 without the inch mark. In the film that size is shown up close only as it was before. A tidier way is to put that size on a layer of its own and turn it off.
- Have no old `OVEN.LYR` in the folder. A new drawing with the same name takes over its layers.
- Measure the 20 inches after Quickhide. Then the number stays on top.

## The film's picture

The program draws 640 by 480 in 16 colours. Enlarged 2.25 times it's 1440 by 1080, in the middle of 1920 by 1080. The numbers of the sizes are only 8 dots high and lie on their side, so they need a close-up each time.

The program fills one face after another and doesn't clear the screen in between. In the first cut, small places flickered more than three times a second. Twelve short stretches are now shown at five pictures a second. In the finished film the worst place has three flashes a second, and no silence inside it is as long as 1.5 s.
