# Steps

Everything was done with the mouse and the keys in the real program, at the speed of a hand, from an empty drawing to the last picture without a stop. That's one recording of 896 s. `tools/film/film.py` holds the steps. It uses `win.py` beside it, and `mk.py` and `fm` one folder up. `film.py 3 4` does only stages 3 and 4, from what the stage before saved.

Three short pieces were filmed on their own afterwards, from the files that the big one had saved:

- `near.py`: the drawing with the door shut, for the start, and the top of the door close up while it passes the board (j2)
- `flip.py`: the door upside down, after starting from "current state" (g4)
- `num.py`: the two typed picture numbers, 54 and 99, with the pointer moved off them (f4, i2)

Before the film starts, the main window is dragged to the upper left corner and made wide, so that it has nearly the shape of the film. The film shows 1434 by 807 dots of it, from 2, 2. That leaves the other window (Transcript) out until a run brings it to the front.

"Hand" is how long the work took in the recording, waiting for the program included.

| Chapter | Line | Hand, s | Voice, s | In the film, s | Starts at |
|---|---|---|---|---|---|
| The job | a1 |  | 9.6 | 10.0 | 0:00.6 |
|  | a2 |  | 8.7 | 9.2 | 0:10.6 |
|  | a3 |  | 5.7 | 6.1 | 0:19.8 |
| The door | b1 | 33 | 8.8 | 9.4 | 0:25.9 |
|  | b2 | 5 | 6.7 | 7.1 | 0:35.3 |
|  | b3 | 6 | 8.6 | 9.0 | 0:42.5 |
| The arms | c1 | 37 | 12.7 | 13.8 | 0:51.5 |
|  | c2 | 66 | 6.6 | 7.1 | 1:05.2 |
|  | c3 |  | 5.0 | 5.7 | 1:12.3 |
|  | c4 | 66 | 6.6 | 7.0 | 1:18.0 |
|  | c5 | 43 | 6.3 | 7.1 | 1:25.1 |
|  | d1 | 30 | 7.0 | 7.4 | 1:32.1 |
|  | d2 | 9 | 6.2 | 6.7 | 1:39.6 |
| The garage | e1 | 103 | 5.9 | 6.4 | 1:46.2 |
|  | e2 | 138 | 6.8 | 7.3 | 1:52.6 |
|  | e3 | 68 | 6.0 | 6.5 | 1:59.9 |
|  | e4 | 26 | 10.0 | 10.5 | 2:06.3 |
|  | e5 | 6 | 6.4 | 6.8 | 2:16.8 |
| The first try | f1 | 32 | 6.7 | 7.8 | 2:23.7 |
|  | f2 | 19 | 2.3 | 8.8 | 2:31.4 |
|  | f3 |  | 8.1 | 8.5 | 2:40.2 |
|  | f4 | 3 | 7.5 | 7.9 | 2:48.7 |
|  | f5 | 5 | 2.7 | 3.1 | 2:56.6 |
| Moving a hinge | g1 | 2 | 8.3 | 8.8 | 2:59.8 |
|  | g2 | 12 | 9.5 | 11.3 | 3:08.5 |
|  | g3 | 11 | 4.8 | 5.3 | 3:19.8 |
|  | g4 | 40 | 10.2 | 10.7 | 3:25.1 |
| The second try | h1 | 24 | 1.8 | 9.2 | 3:35.7 |
|  | h2 | 6 | 6.9 | 7.3 | 3:45.0 |
|  | i1 | 18 | 10.3 | 10.7 | 3:52.3 |
|  | i2 | 15 | 7.5 | 8.0 | 4:03.1 |
|  | i3 | 5 | 7.1 | 7.5 | 4:11.1 |
| From an angle | j1 | 19 | 7.6 | 15.1 | 4:18.6 |
|  | j2 | 50 | 6.2 | 6.6 | 4:33.7 |
|  | j3 |  | 6.8 | 7.3 | 4:40.3 |
|  | j4 |  | 10.3 | 15.3 | 4:47.6 |

The film is 5:07 long with a 4 second card.

## What was cut

The drawing takes ten minutes by hand and gets a little over one and a half in the film. Nobody needs to see ten boxes being typed, so most of it is cut, not only sped up. What's left of the typing runs at up to three times its speed. `tools/film/cues.py` has every cut.

**True speed.** The program shows a round of 6 seconds in 5.97 s, even when it skips pictures. In stage 1 we thought that it draws all 30 pictures a second. While it's being filmed it draws about 25, other ones in each round. Shown as it was, that stutters. `tools/film/rounds.py` collects the pictures of all rounds, puts them in order and gives each one picture of the film. So the speed is right, every picture is the program's own, and the movement is smoother than on the screen that day. In the second try one picture of 181 never came up from the side, so there a round has 180.

The close view of the door's top edge is slowed down to a third.

## The steps by line

| Line | What's done |
|---|---|
| b1 | File > New > Assembly, Return. View > Zoom In, a box round the place. Select > Assembly1. Select > Plane > X right Y up. Insert > Part > New, Return. Insert > Sketch, Return. Draw > Rectangle, drag. Middle button in it, Edit |
| b2 | 0, 0, turned 0, 0.05 by 2.13. OK |
| b3 | Insert > Feature > Extrusion, from -2.44 to 0 |
| c1 | Click the door's edge, Insert > Marker, Return: it stays in the corner. Twice more, and with the middle button Position > Angle: 0.025, 0.45 and 0.025, 1.85 |
| c2, c3 | The lower arm: rectangle -1, 0.4, 0.06 by 1.31, from 0 to 0.02. Markers at 0.03, 0.03, -0.02 and 0.03, 1.28, -0.02 |
| c4 | The upper arm: rectangle 0.6, 0.9, 0.06 by 1.175, from 0.04 to 0.06. Markers at 0.03, 0.03, -0.06 and 0.03, 1.145, -0.06 |
| c5 | Select > Assembly1 and the plane, Insert > Marker. 0.025, 1.70 and 0.85, 1.10 |
| d1 | Kinematic > Joint > RevoluteZ, drag, Return. Lower arm to wall, lower arm to door, upper arm to door, upper arm to wall. Let go on the red line of a marker, not in its corner |
| d2 | Kinematic > Motion > RotationalZ, click the line from the lower arm to the wall, Return. Constant 0, slope 30 |
| e1, e2 | Seven more parts. Sizes in `film-picture.md` |
| e3 | Dynamic > Mass, each of the ten parts, density 500 |
| e4 | Simulation > Dynamic, "current state", 0 to 0.5, every 0.0333. Click the main window's title |
| e5 | Dynamic > Gravity, 0, 0, 0 |
| f1 | Simulation > Dynamic, "initial assembled state", 0 to 3.5 |
| f2, f3 | Simulation > Animation. Drag its window under the drawing. Play |
| f4, f5 | Stop. Current: 54, Return. Then 93. Close the window |
| g2 | Middle button on the marker at the wall end of the lower arm, on its red line. Position > Angle: 0.03, 0.83, -0.02 |
| g3 | The marker on the wall, the same way: 0.025, 1.25, 0 |
| g4 | Simulation > Dynamic, "initial assembled state", 0 to 6 |
| h1, h2 | Animation, Play, Stop. Current: 181. Close the window |
| i1 | Simulation > Plot > Assembly1Part1Marker1. In its window, Plot > Select: click time off and rOfO1 on in the right list, OK. Drag the window under the drawing |
| i2, i3 | Animation. Current: 99. Middle button on the door, Position > Angle. Cancel |
| j1 | Animation, Play. Click the main window's title, so that it covers the other. View > Tilt Rotate World. Drag the left square 40 dots to the right, let go, then 20 dots down |
