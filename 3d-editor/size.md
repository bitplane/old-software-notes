# 3D Editor 2.16: how big it is, and how long the film should be

**One film of 4 to 5 minutes.** It's a small program. What sets it apart is the object that is placed many times and changed once, and it shows well on the screen.

## Counts

About 70 commands: 16 tools, 33 lines in the menus, 4 more on the icon bar, and the buttons in the info boxes.

| Part | Commands | Must show | Worth showing |
|---|---|---|---|
| Tools | 16 | Extrude or Sweep, Object, Plane, Select | Scale, Colour, Viewer |
| File | 6 | Save, by dragging | Export |
| Select | 6 | | |
| Items | 8 | | Mirror |
| Object | 2 | | |
| View | 11 | front, isometric, Preview | a second window, colours |
| Icon bar | 4 | the click on the cube that opens it | |

Seven kinds of item: plane, matrix, mesh, extrusion, sweep, lamp, placed object. One file format, and three to export.

## Times

The practice piece, four stools under a workbench, at the speed of a normal hand:

| Step | Seconds |
|---|---|
| open an empty scene | 12 |
| a leg: name it, seven clicks, circle, extrude | 41 |
| make it thin | 10 |
| place four legs | 72 |
| the seat, extruded, moved and painted | 51 |
| place four stools | 73 |
| the bench top, painted | 33 |
| its front rail | 33 |
| front view | 2 |
| save | 12 |
| shorten the one leg | 25 |
| lower the one seat | 26 |
| back to the whole, isometric, viewer | 25 |
| save | 12 |

That's 7:24. Placing eight objects takes a third of it. In a film, show one of each four and then go faster.

| Film | Working time | With talk |
|---|---|---|
| One object, placed and changed | 3 min, with the repeats made faster | about 3.5 min |
| **The same, with a sweep, colours and Preview** | **4 min** | **4 to 5 min** |
| Every command that we tried | 15 min | too long |

The table of steps is measured. The film lengths are my judgement.

## What looks good

- Seven rough clicks that jump into a hexagon with one button.
- Go, and an outline becomes a solid.
- One leg gets shorter and sixteen follow.
- The front view, where a part clearly runs into another, and then doesn't.
- Two windows, front and isometric, that change together.
- Preview: filled faces after all those lines. It turns the screen black for a second first.
- The Acorn itself: the cube on the icon bar, and saving by dragging.

## What looks poor

- The picture is small at 100 %. Zoom to 200 before the take, or make the window bigger.
- Hexagons that are 4 units thick look like solid black lines. Use four sides or thicker parts.
- Coordinates, typed again and again.
- Nothing is hidden in the drawing window. A second window helps.
- Preview has 256 colours and large dots, and paler colours turn blue. Use strong ones.

## Traps while filming

1. Move the main window up after opening it, or its info box covers the icon bar.
2. The first click after pressing a button in Extrude or Sweep can get lost. Click the first point, look, and click it again. That does no harm.
3. An outline isn't closed by clicking the first point. Make one click more than the shape has sides, then press Circle.
4. Top and Bottom stay on from the last extrusion. After a two-sided sweep, two fields in Sweep stay grey.
5. Draw a part around 0,0,0. A placed object doesn't turn as a whole, so don't turn it in the film if it has several items.
6. Pick items with the arrows in the info box, not by clicking lines that lie close together.
7. Submenus open only once the pointer is on the arrow.
8. Don't drop a scene onto an open one, and don't use Copy or Cut. Closing the scene then hangs the Acorn. Don't delete an object either, as that quits the program.
9. Draw a face in Root before you use the Plane tool inside an object, or it's shown far too big.
10. Don't press OK on a shiny colour without setting its transmission to 0 again.
11. The Info window shows the author's name. Leave it out.
12. Clean the names in the empty scene first. The maker's own one carries bits of the program in its spare bytes, and they end up in every file. `drawings/empty.050` is clean.

## Ideas for subjects

In each, somebody needs the answer before they cut, and the drawing gives it.

1. **Stools under a workbench.** A joiner is to make four stools that go under a bench when they're not in use. The bench has a rail at the front. The front view shows the seats hitting it, and shortening one leg lowers all four stools. This is the practice piece, so we know that it works.
2. **A lampshade over a kitchen table.** A tinsmith has to know how deep to make it, so that nobody at the table looks into the bulb. The shade is a sweep, the bulb a small sphere. Put the viewer where the eyes are, and look up under the rim. Then make it deeper.
3. **A hopper for a feed mill.** A sheet-metal worker needs the slope of its corners, which are flatter than its sides, and feed sticks on them if they're too flat. An extrusion with an angle makes it in one go, and turning the view shows a corner square on.
4. **An auger for a grain pipe.** The blade is a sweep with a y shift, so the program's own spiral. The question is how many turns fit between the inlet and the outlet, and whether the shaft's bearing still has room.
5. **Steps down into a narrowboat's cabin.** One step is an object, placed five times. Does somebody going down hit their head on the hatch? The side view answers it, and one edit makes every step deeper.

I'd take the stools or the lampshade. The stools show the best feature. The lampshade shows the sweep, the viewer and Preview, and looks better.
