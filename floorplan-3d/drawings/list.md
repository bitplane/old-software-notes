# FloorPlan 3D test plans

We drew all of these for this purpose, in FloorPlan 3D 7.0.289, the trial. There are no names in them. The only paths are the program's own folders, the maker's paths inside its library shapes, and `C:\fw\in.dxf` in 18.

Most are pairs: one plan, and the same plan with one thing changed. The scripts in `../tools` read them. `plan.py` prints walls and openings.

## Units and places

Millimetres, x to the right and y up, as in the file. "Clicked" points snap to a grid of 500. A door or window goes where the mouse is, so its real place is a little off, and it is given here as the file has it: the middle of the opening, in plan coordinates.

Unless it says otherwise, a wall is `8" Wall`, 203.2 thick, from 0 to 2438.4 high, with the line in the middle. The two storeys of a new plan are there in every file, "Ground floor" at 0 and "Second floor" at 2743.2.

## What comes from the program's library

The plans in this table aren't in this repository, because the maker's shapes are stored inside them. They're described here so that they can be made again.

| Plan | From the library |
|---|---|
| 20 | the entry door |
| 21 to 27, 91 | an entry door shape that isn't used. The program adds the first door of its list to every plan with a door. The hinged doors themselves are only sizes |
| 46 | the skylight |
| 52, 54 | night table, and a dressing table that isn't used |
| 53 | bathtub |
| 66, 67 | hill, two gates |
| 70, 71 | floor lamp, and a ceiling fan that isn't used |
| 90 | entry doors, dormers, dresser and a dressing table |

These shapes belong to the maker. The other plans have only sizes and the names of the program's types and colours, and no meshes or pictures.

## Walls, room and storeys

| File | What it is |
|---|---|
| `01-empty` | nothing |
| `02-wall` | one wall from 1000,500 to 5000,500 |
| `03-wall-longer` | 02, to 5500,500 |
| `04-wall-6in`, `05-wall-4in` | 02 as `6" Wall` 152.4 thick, and `4" Wall` 101.6 thick |
| `06-wall-higher` | 02, 3000 high |
| `07-wall-raised` | 02 with its base level at 250. The top goes up with it |
| `08-wall-backwards` | 02 drawn from 5000,500 to 1000,500 |
| `09-wall-moved` | 02, from 1500,500 to 5500,500 |
| `10-room` | four walls, corners -2000,-1000 to 3000,2000. Room(0), 4796.8 x 2796.8 inside |
| `11-room-named` | 10, with the room named Den |
| `12-wall-upstairs` | 02 on the second floor |
| `13-text` | 02 and the text "Front door" at about 1000,1500, Arial, 350 high |
| `14-dimensions-shown` | 10, with Display Dimensions on. The outside sizes are 5203 and 3203 |
| `15-second-floor-at-3000` | 02, with the second floor's level at 3000 |
| `16-loft-added` | 15, and a third storey "Loft" at 5500 |
| `17-wall-not-packed` | 02 saved with Write compression off |
| `18-dxf-traced` | an empty plan with `18-dxf-source.dxf` read in, in millimetres. It has two lines on the layer WALLS and a circle of radius 600 on ROUND |

## Doors and windows, all in the wall of 02

| File | Type | Middle at x | |
|---|---|---|---|
| `20-door` | 69x94 Solid Door with Transom and Sidelights | 2493.8 | |
| `21-hinged` | 72x80 Door - double | 2455.7 | |
| `22-door-right` | 30x80 Door - right swing, 762 wide | 2455.7 | the pairs below start from this one |
| `23-door-left` | 30x80 Door - left swing | 2455.7 | |
| `24-door-moved` | as 22 | 3478.1 | |
| `25-door-wider` | 36x80 Door - right swing, 914.4 wide | 2455.7 | |
| `26-door-open60` | as 22 | 2455.7 | drawn open by 60 percent, not 15 |
| `27-door-turned` | as 22 | 3293.9 | opens to the other side of the wall. It moved along the wall too |
| `30-window` | 30x48 Awning-2p window, 762 wide | 2493.8 | sill at 812.8 |
| `31-window-sill900` | as 30 | 2493.8 | sill at 900 |

## Roofs, all on the room of 10

| File | What it is |
|---|---|
| `40-roof-hip-6-12` | "Asphalt shingles, 6/12": four hips, 6 in 12, overhang 406.4, thickness 152.4 |
| `41-roof-hip-8-12` | the same with 8 in 12 |
| `42-roof-overhang-600` | 40, with an overhang of 600 on the south edge |
| `43-roof-edge-12-12` | 40, with 12 in 12 on the south edge |
| `44-roof-gable-end` | 40, with a gable at the west end |
| `46-roof-skylight` | 40, with a 48"x48" skylight at about 500,-600 |
| `47-roof-saved-view` | 40, with a saved 3D view "Front corner", from the front left |
| `48-roof-two-slopes` | 40, with two slopes on the south edge: 6 in 12 up to a height of 400, then 12 in 12 |

There is no 45. Its dormer was refused, so the plan showed nothing.

## One object each, no wall unless it says so

| File | What it is |
|---|---|
| `50-stairs-straight` | "Open riser - 3'w" from 1000,500 to the east, 914.4 wide, run 5880, rise 3962.4 |
| `55-stairs-short` | the same, run 1434, rise 1066.8 |
| `63-stairs-L` | the same, 1000,500 to 3000,500 to 3000,2500, two flights |
| `62-stairs-round` | "Circular without pole-4'w" at 1000,500 |
| `51-column` | "Concrete, 12x12" at 1000,500 |
| `52-night-table` | "Night Table - 2 Drawer" at 1000,500 |
| `54-night-table-turned30` | the same, turned by 30 degrees |
| `53-bathtub` | "Vintage Bathtub" at 1000,500 |
| `56-slab`, `57-balcony`, `58-deck` | outline 1000,500, 4000,500, 4000,-1500, 1000,-1500 |
| `59-fence` | "Private fence" from 1000,500 to 4000,500 |
| `60-driveway`, `61-balustrade` | the same line |
| `64-cabinet-run` | the wall of 02 and base cabinets "4 drawers-24"w" from 2000,1000 to 3000,1000 |
| `65-lot` | a square lot of 15,240, corner at 1000,500 |
| `66-hill` | "Hill" at 1000,500 |
| `67-fence-gate` | 59 with "Private gate - left" at about 2500 |
| `70-lamp` | the wall of 02 and "Floor Lamp - Style 2" at 3000,1500, 100 watts |
| `71-lamp-60w` | the same with 60 watts |

## Whole buildings

**90-house.** Two storeys, 8000 x 6000 between the lines of the walls, corners -4000,-3000 and 4000,3000.

- Ground floor: a 6 inch wall at x 1000, rooms Hall and Study. The front door, 36x88, is at x -997.5 in the south wall, and a 30x80 door in the inner wall. Windows 30x48 at x 2493.8 south and -1995 north. Stairs from 500,2300 to -3000,2300 and then south. A dresser at 3000,-1000.
- Second floor: the four outer walls, two 36x36 windows in the south wall at x -997.5 and 2493.8, a hip roof 6 in 12, and a dormer at about 0,-1700.

It is also there as

- `90-house-list.csv`, the material list
- `90-house-view.jpg`, the 3D view in plain colours, 1126 x 802. The program wrote the same as a BMP of 2.7 MB, which we left out

`90-house-1.bmf` is its ground floor alone, before the stairs, the dresser and the names of the rooms.

**91-workshop.** The practice piece: 6000 x 4000, corners -3000,-2000 and 3000,2000, a 72x80 double door in the south wall at x -1035.6, 42x42 windows in the south wall and the north wall, and a roof of 6 in 12 with gables at both ends.

## Exports that failed

`01-empty.dxf` is a DXF of an empty plan, 52 bytes, and correct. With any object in the plan, the DXF export made a file of 0 bytes. The VRML export made none. See `../how-to.md`.
