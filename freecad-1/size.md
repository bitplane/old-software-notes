# freeCAD 1: how big it is, and how long the film should be

**Worth a film. One of about 5 minutes, 6 at most.** The end is what the others don't have: the parts jump together, and the thing runs by itself while you turn it round in space.

## Is it smooth enough?

**Yes.** Recorded at 60 pictures a second for 6 seconds: our treadle had 145 different pictures, each 2 or 3 frames long, five of them 5. A sample with four bars had 149. That's about 24 a second, evenly spread, like a cinema film. It goes round and round until Stop, and tipping the view doesn't stop it.

The Speed field says 30, and we got 24. So one second of simulated time at 0.02 a step takes about two seconds.

## Counts

| Group | Commands | Must | Worth | Leave |
|---|---|---|---|---|
| File, Edit | 6 | 2 | 0 | 4 |
| View | 7 | 1 | 1 | 5 |
| Select, Insert, Draw | 12 | 8 | 0 | 4 |
| Kinematic | 14 | 2 | 2 | 10 |
| Dynamic | 6 | 1 | 2 | 3 |
| Simulation | 5 | 2 | 1 | 2 |
| Middle button | 6 | 2 | 0 | 4 |
| **Together** | **56** | **18** | **6** | **32** |

**Must:** new assembly, a part with sketch, rectangle, circle, exact sizes, extrusion, density, a marker on a face and on the ground, a hinge, the motor, the simulation, the animation, tilting, save.

**Worth it, if the subject asks:** a slide, a spring, gravity, a plot.

## Times

The practice treadle took 6 minutes from the empty window to seeing it run, without talk. 4:20 of that were parts and markers, which repeat.

| Film | What | Length |
|---|---|---|
| Short | two parts and a motor | 3.5 min |
| **One film** | **one part in full, two sped up, four hinges, motor, running, one curve or number** | **5 to 5.5 min** |
| Everything | springs and forces too | over 8 min, and it drags |

## What looks good

- The simulation pulls the scattered parts together in one go.
- Playing and turning at the same time.
- A thickness appears when it's tipped: until then all is flat.
- The answer can be read: a curve, or a number from it.

## What looks poor

- Thin lines, and the back ones show. Keep to three or four parts, and give them different heights so that they lie in layers.
- "Sponsor Message" is in every window, sometimes on orange or yellow. It's the program's own, so it can stay, but crop to the drawing where possible.
- Markers of a finished thing are red, green and blue crosses all over it. They can't be switched off, as far as we saw.
- Circles have 16 sides.
- Dialogs jump about with the pointer.

## For filming

1. Say in the first line that this isn't today's FreeCAD.
2. Double click the title to make the window as large as the screen before the take.
3. Put the pointer in the middle of the window before a command that opens a dialog.
4. Draw parts apart from each other.
5. Output 0.02, and an end after a whole number of turns, so that the loop has no jump.
6. Save after the simulation, then reopen: nothing has to be worked out again on camera.
7. Click Play twice if the Animation window is new.
8. Start the program again after any System Error.
9. The Transcript scrolls while it's working. Five seconds of it look good, more doesn't.

## Ideas for subjects

The first was drawn while learning, the third became the film. In each the movement answers the question.

1. **A treadle for a grindstone.** Someone is building the frame, and has to know how high the hinge goes, so that the foot board doesn't hit the floor. Wheel, rod and board, four hinges, one motor. It worked at the first try, and the answer is one number.
2. **A sifter for garden soil, shaken by a crank.** How long do the rails have to be, so that the tray never runs off the end? Crank, rod, tray on a slide.
3. **A garage door that swings up on arms.** How far does its lower edge come out over the drive, so how far back must a car stand? Door, two arms, a small block in a rail, a slow motor.
4. **A porch glider on hanging arms.** How far from the wall must its frame stand? No motor: it starts pulled back, and gravity does the rest. The front and back arms differ, so the seat tips.
5. **A heavy cellar hatch with a spring.** Which spring holds it open and lets it down gently? Two tries with two springs, side by side. There are no contacts, so the hatch must not be shown closing onto its frame.

The garage door was filmed, with two plain arms and a hinge on the wall for each (`film-picture.md`). Rad CAD's film has a hand pump that rocks between two positions. This one goes round.

## How it differs from our others with motion or loads

| Program | What moves or carries | Who works it out | Where it is |
|---|---|---|---|
| CADRE | nothing moves. Loads bend a frame of beams, or it hums at its own speeds | the program | results in a file beside the drawing |
| DANCAD3D | parts, step by step, as a macro says | you | in the macro, not in the drawing |
| CAD-3D | whole pictures, recorded one by one | you | in a film file of its own |
| Rad CAD | each part jumps between two states | you | in the drawing |
| **freeCAD 1** | **stiff parts with mass, on joints, with motors and springs, over time** | **the program, by the laws of motion** | **joints, forces, and every place at every time, all in the drawing** |

CADRE's parts bend and don't move. Here they move and don't bend.
