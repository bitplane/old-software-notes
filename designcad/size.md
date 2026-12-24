# DesignCAD 3D MAX 12: how big it is, and how long the film should be

**One film of about 9 minutes**, in two halves: a plan with walls, doors and windows, then something turned or built from solids, with shading at the end. It's a large program, but the commands all work the same way.

## Counts

About 290 menu commands, counted from the menus. A few submenus weren't opened to the end, so it's a low count.

| Menu | Commands | Must show | Worth showing |
|---|---|---|---|
| File | 28 | save | export |
| Edit | 57 | copy, trim | rotate, fillet, section delete |
| View | 20 | set view, fit | |
| Tools | 31 | shading | hidden lines |
| Options | 19 | 2D mode, double line mode | layers, materials |
| Draw | 53 | line, door, window, text, sweep | hatch, curve, circular array |
| Point | 23 | gravity | typed points |
| Dimension | 22 | dimension | radius, angle |
| Solids | 21 | box or cylinder, subtract | sphere, add |
| Animation | 2 | | |
| Window, Help | 18 | | |

Also 13 line types, 48 hatches, 12 arrow heads, 23 materials, 1000 layers and 8 lights.

## Times

Measured at a steady hand speed: a wall of 5 points in 5 seconds, a line with ten typed points in 27, a door, window, text or dimension in 4 to 5 each. The plan in `pictures/plan.png` is 14 objects, about a minute and a half of work without mistakes. The goblet is about a minute, with shading.

| Film | Steps | Working time | With talk |
|---|---|---|---|
| Plan only | 25 | 2 min | about 4 min |
| **Plan and a solid thing** | **60** | **5 min** | **about 9 min** |
| Everything worth showing | 100 | 9 min | about 15 min |

The step time is measured. The rest is my judgement; allow two minutes either way.

## What looks good

- Walls whose joints open by themselves.
- A door that swings after the pointer, then cuts its own hole.
- One bent line turned into a goblet, in four windows at once.
- Subtracting a solid.
- Phong shading, with a white background and strong colours.

## What looks poor

- Typed points. The box opens over the drawing each time.
- Black flashes with Hatch. Leave it to the end, or press Ctrl+R at once.
- Drawing by gravity in the angled window. It's hard to see which point you'd get.
- The thin lines. Give walls a colour, or use Filled.

## A warning for filming

The trial ends around 23 January 2027. Film before that, in the same install, and don't reset it.

Before recording: switch off the off-screen bitmap, take Enable graphics acceleration off in the Shading box, show the Double Line Bar, and open the Door box once.
