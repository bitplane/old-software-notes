# CADRE 1.02: how big it is, and how long the film should be

## In short

**One film of about 6 minutes.** One frame, a first try that turns out too weak, and a second that holds.

**The film has to say, in one plain sentence, that this is a demonstration of an old program and no substitute for an engineer.** The best place is right after the first result.

## Counts

| Group | Choices | Must | Worth | Leave |
|---|---|---|---|---|
| File menu | 12 | 2 | 2 | 8 |
| Edit menu | 7 | 4 | 1 | 2 |
| Element form: types, names, library | 8 | 5 | 1 | 2 |
| Solve | 5 | 1 | 1 | 3 |
| View | 12 | 3 | 1 | 8 |
| Panel: turning, zoom, numbers, bend | 14 | 5 | 3 | 6 |
| Screen editor | 7 | 1 | 2 | 4 |
| Tools | 11 | 0 | 1 | 10 |
| Options | 3 | 0 | 0 | 3 |
| **Together** | **79** | **21** | **12** | **46** |

**Must be shown:** nodes, one beam in full, a named section, supports, the load, the bent frame, the exaggeration, turning it, the table of movements, the moment in the beam, changing the section in the library with Update All, solving again, save.

## Times

`GANTRY1` typed by a script at the speed of a practised person, about nine letters a second, without reading or talking. 9 nodes, 6 beams in two sections, 4 supports and 1 load:

| Step | Seconds |
|---|---|
| Title and name | 10 |
| Nodes | 18 |
| Beams and two sections | 41 |
| Supports | 24 |
| Static, and the load | 6 |
| Solve and see it bent | 7 |
| Table of movements | 6 |
| **Together** | **113** |

The program answers at once. The rest is my estimate: 30 seconds to change the section and solve again, 20 to save, 45 for an opening and an ending, 60 to explain the third node and the four numbers, 25 for the sum with the moment, 40 to turn and bend the frame. That makes about 5 1/2 minutes, so 6 with some room. ROOF2 takes a third longer to type than the gantry, and BRIDGE two thirds longer.

## For filming

- Show one node, one beam and one support in full. Speed up the rest: they are the same form again.
- **The bent picture is scaled to fit.** 48 mm and 3 mm look the same. So a film can't show "less bend" by the picture alone: put the number next to it. Or set the scroll bar lower for the second one, and say so.
- The frame is a thin yellow line on dark blue. Use Ctrl+T, and turn the frame a little so that it has depth.
- Turn Num on to explain supports and loads, red and light blue. Turn it off for the bend.
- The table's columns run together. Zoom in on one row, and have the narrator read it.
- Work out the sections beforehand. Show the sum once, on a plain card, and not in the program.
- The program shows no stresses. One division gives them, moment by section modulus. It's the reason why the first try fails.
- For a vibration: check that the first mode goes across the picture and not towards the viewer.
- **CADRE often stops in Wine 11,** mostly when a file window opens. Most of our sessions ended that way, and everything unsaved was lost. This Wine has no 32-bit side of its own. **A 32-bit Wine 9.0 had no such trouble:** one session with six models typed, more than 20 file windows and all the film's rehearsals. Use that.
- Each start counts up in the first window. Cut that window out or start before recording.
- The mouse pointer has nothing to do for most of the typing. The screen editor is the place where it does: split the beam where the load hangs.

## Subjects

Each has a reason for the drawing. The numbers of 1 and 3 came from CADRE. The others were only worked out with our own solver, which agrees with it.

1. **A gantry for lifting an engine.** A small garage wants one welded up from steel tube, for an engine of 350 kg over 2.4 m. The first beam, 40 x 40 x 3, sinks 48 mm and is stressed to 412 N/mm², more than mild steel takes. One of 50 x 100 x 4 sinks 3.4 mm, at about 73. Three-dimensional, an honest failure, and one changed row puts it right.
2. **A footbridge that sags.** A farm track crosses a ditch of 6 m on two old beams of 75 x 200, and it has to be made stronger without a new one. Each beam sinks 36 mm under 3 x 1500 N. A post under the middle with two 12 mm rods brings that down to 6. New beams can be added with the mouse.
3. **A barn's roof truss under snow.** Before the slates go back on, a carpenter needs to know where the webs go. Rafters and a tie alone: the tie sinks 15 mm. With four webs: 1.4 mm. Pretty, and it explains pinned joints, but the first try isn't dangerous, only springy.
4. **A shelf bracket** for paint tins, to be bent by a smith from flat bar of 30 x 5, reaching 300. Without a strut it sinks 17 mm and bends for good, at 360 N/mm². With one, 0.4 mm. The simplest, and good for a short film of 4 minutes.
5. **An arm that holds a workshop fan** and shakes its bolts loose. Where does a brace have to go? This one was chosen for the film, and all its numbers came from CADRE. A tube of 40 x 60 x 3, standing on edge and 500 long, with 30 kg on the end, swings 24.4 times a second sideways and 33.7 up and down. The motor turns at 24.2. One brace straight below only helps up and down: 153, but still 25.5 sideways. Two braces, spread to both sides, give 154.8 and 175.8. An earlier note here said that one strut takes it to 187. That only looked at up and down, and was wrong as an answer.

The fifth is the only one that shows the swinging picture, and nobody would take a hoist's numbers from it.
