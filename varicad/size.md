# VariCAD 9.0-2.3 trial: how big it is, and how long a film should be

## In short

**One film of 6 to 7 minutes.** Build one machine part as a solid, cut it open, send three views to the flat side, and put sizes on them. It's one part from start to end, so nothing has to be explained twice.

## Counts

The help lists **about 390 functions** in 36 groups, some of them in two groups. We used about 65 of them.

- **Must show:** a ready solid with typed sizes, turning an outline, joining, a hole with a recess, a rounded edge, a view on the flat side, dimensions.
- **Worth showing:** a bearing or a bolt from the lists, a section with hatching, volume, unfolding sheet metal, a spring.
- **Leave:** layers, blocks, assemblies in several files, parts lists, the sums for belts and springs, settings, export windows.

## Times, measured

A hand crank (`tools/crank2.sh` to `crank7.sh`), at the pace of our scripts on a busy machine:

| Step | Seconds |
|---|---|
| Hub, boss and arm, placed | 43 |
| Joining two, two holes | 46 |
| Rounded edge | ~9 |
| Joining the hub, a hole | 24 |
| Handle: outline of six points, turned, placed | 38 |
| Handle turned round and coloured | 25 |
| Two views | 46 |
| Three dimensions and a line of text | 37 |

That's 4 minutes 30, without the pauses between the scripts and with a few wrong steps in it. A film adds an opening, a section with hatching (about 40 seconds) and time to read the windows, which makes 6 to 7 minutes. That last part is an estimate.

The program answers at once for parts of this size.

## Five subjects

Each has a reason to need a drawing. Taken: a bearing stand, a pulley, a bearing cover.

1. **Hand crank of a well winch.** The old one has snapped, and a workshop is to make a new one from the drawing. Hub, arm, boss, turned handle, a hole with a keyway. We built most of it, it looks good, and it shows nearly every tool. Our first choice.
2. **Soft jaw for a bench vice.** Pairs of them are to be milled, so the drawing needs tolerances. Block, two holes with recesses for the screws, a groove, bevelled edges, section through a hole, bolts from the list. The simplest.
3. **Body of a small water pump.** The casting has frost cracks, and a foundry wants a new pattern. Turned body, flange with a ring of holes made by linked copies, pipe stub, section with hatching. The section looks best here.
4. **Housing for a pair of gears.** A mixer runs again once its broken housing is replaced. The gear tool gives the distance between the shafts, then a box with two bores for bearings from the list. The longest. It would take the full 8 minutes.
5. **Sheet-metal hopper for a grain mill.** A tinsmith needs the flat shape to cut. Square to round or a cone, unfolded, with its sizes. The only one that shows the unfolding, but we unfolded only a cone.
