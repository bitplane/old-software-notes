# freeCAD 1: feature table

- Film is how good it looks, from 1 (skip) to 5 (a highlight). This is my judgement.
- Seconds are at a normal pace. "~" is worked out from the number of clicks.
- Works: yes = did its job each time; care = works, with the trap named; no = failed.

| Feature | Menu | Seconds | Film | Works | Remark |
|---|---|---|---|---|---|
| New assembly | File | ~6 | 1 | care | drops the old one without asking |
| New part and sketch | Select, Insert | ~18 | 2 | yes | four commands each time |
| Rectangle, circle, ellipse | Draw | ~8 | 3 | care | drag upwards |
| Exact place and size | middle button | ~14 | 3 | yes | numbers end in d |
| Stretching by the handles | mouse | ~4 | 3 | yes | |
| Extrusion | Insert | ~8 | 4 | care | before saving. One outline only |
| Move and turn a part | middle button | ~14 | 3 | yes | the same window reads its place while an animation stands |
| Density, typed mass | Dynamic | ~10 | 2 | yes | |
| Marker on a face, on the ground | Insert | ~16 | 2 | care | don't hit another marker |
| Hinge, cylinder | Kinematic | ~8 | 4 | yes | drag from marker to marker |
| Other joints | Kinematic | ~8 | 3 | yes | made and saved. Only read what they let free |
| Motor, turning or sliding | Kinematic | ~14 | 4 | yes | only constant + slope · time |
| Motion > General | Kinematic | | | no | System Error |
| KinematicIJ | Kinematic | ~8 | 1 | yes | measures only |
| Spring and damper | Dynamic | ~18 | 4 | yes | drawn as a plain line |
| Turning spring | Dynamic | ~18 | 3 | yes | made and saved, not simulated |
| Force, torque | Dynamic | ~14 | 2 | yes | the torque's window says "ForceZ" too |
| Gravity | Dynamic | ~8 | 2 | yes | |
| Starting speed | middle button | ~14 | 2 | yes | |
| Dynamic simulation | Simulation | ~12 | 5 | yes | the parts jump together |
| Quasi-static | Simulation | ~12 | 3 | yes | |
| Animation | Simulation | ~4 | 5 | yes | keeps the time, draws about 25 pictures a second and skips the rest |
| Step, direction | Simulation | ~2 | 3 | yes | first click may only wake the window |
| Plot, export | Simulation | ~15 | 3 | yes | plain curves, tab-separated text. Ctrl and a click adds a second curve |
| Three views | View | ~2 | 2 | yes | |
| Tilt and turn, also while it moves | View | ~5 | 5 | yes | left square tips, right square turns |
| Zoom in, out | View | ~4 | 2 | yes | |
| Undo, cut | Edit | ~3 | 1 | yes | |
| Save, open | File | ~8 | 1 | care | writes over without asking |
| Explain, tutorials | all | | 1 | yes | |

Not there at all: holes, cuts, roundings, joining of solids, free outlines, contacts, colours, hidden lines, text, dimensions, printing, pictures, other formats.
