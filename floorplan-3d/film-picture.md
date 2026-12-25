# The picture

A small bathroom and the closet beside it, first as they are and then as they could be, drawn as one plan. The last picture is the changed room seen from the seat of a wheelchair. It is our own room. The tub, toilet, basin, mirror and doors are shapes from the program's library, and the narrator says that the maker drew them. The blue circle and the green sheet are ours.

`film-plan-before.png` and `film-plan.png` are the old and the changed room from above, and `film-seat.png` is the view from the seat.

**The room.** Four-inch walls. Inside, 3500 by 2350 mm for the bathroom and the closet together. At first the bathroom is 1998 wide and the closet 1400. The tub, 1524 by 762, lies in the upper left corner. The basin and the toilet stand next to each other at the left wall, as in many small bathrooms, with a mirror over the basin. A 762 mm door in the lower wall opens inwards. The closet has a door of its own on the right that opens outwards.

**The blue circle** is 1525 across, a round column 5 mm high. It stands for the space that a wheelchair needs to turn around.

**The green sheet** is 1525 by 1420 and 5 mm thick. It stands for the free floor at the toilet. It is a box that we wrote as a `.3ds` file and brought into the program before the recording. It hangs 700 mm above the floor, over the toilet, so the toilet itself doesn't stop it, but the basin and the door do.

**The arrangement that fails.** Between the front of the toilet and the closet wall are 1338, 187 less than the circle needs. The basin and the door's swing are both inside the toilet's free floor. The program takes neither the circle nor the sheet into the room.

**The arrangement that works.** The closet wall moves 600 to the right. The basin and its mirror go to the upper wall, between the tub and the closet wall. The circle still doesn't go in, because the door swings through it. Turned to the other side, the door is out of the way of both shapes, and both go in. Then a door 914 wide takes the place of the old one, across from the basin, and opens to the hall.

**From the seat.** The camera stands just inside the door, 1200 mm high, with a lens of 90 degrees. It sees the toilet, the tub, the basin and the mirror. Tipped down it sees the circle on the floor as well. The mirror's lower edge starts at 1067 mm and comes down to 900.

**The changes of plan** come from the program itself. It refuses the circle and the sheet, and each time there is a plain reason. The mirror is the thing put right in the 3D view.

## Every free space, worked out by hand

Millimetres. x runs to the right and y up, from the inside corner at the lower left. The room inside is 2350 deep. The toilet's front is at 660 from the left wall and its middle at 449 from the lower wall. The tub's front is at 1588 from the lower wall.

| What | Needed | Old room | Spare | Changed room | Spare |
|---|---|---|---|---|---|
| Turning circle, left to right: toilet's front to closet wall | 1525 | 1998 - 660 = 1338 | **-187** | 2598 - 660 = 1938 | 413 |
| Turning circle, front to back: lower wall to tub | 1525 | 2350 - 762 = 1588 | 63 | 1588 | 63 |
| Toilet, free floor from the side wall | 1525 | the basin starts at 813 | **-712** | 1588, to the tub | 63 |
| Toilet, free floor from the wall behind | 1420 | the door's swing starts at 1168 | **-252** | 2598, to the closet wall | 1178 |
| Toilet, middle to the side wall | 405 to 455 | 449 | 6 | 449 | 6 |
| Tub, floor along its front, 1524 long | 760 wide | 102, to the basin | **-658** | 1588 - 703 = 885, to the toilet | 125 |
| Basin, floor in front of it, straight on | 760 wide | 885, toilet to tub | 125 | 1074, tub to closet wall | 314 |
| Basin, the same, in depth | 1220 | 1998 - 448 = 1550 | 330 | 2350 - 448 = 1902, to the door | 682 |
| Basin between two sides, deeper than 610 | 915 wide | | | 1074 | 159 |
| Doorway, clear, with the door open at 90 degrees | 815 | 762 - 45 - 13 = 704 | **-111** | 914 - 45 - 13 = 856 | 41 |
| Floor inside the door, pushing it open from the front | 1220 | | | 1902 | 682 |
| Mirror over a basin, lower edge | 1015 at most | 1067 | **-52** | 900 | 115 |
| Basin's rim | 865 at most | 852 | 13 | 852 | 13 |

The doorway is measured between the face of the open door and the stop. The program's door is 25 thick and has no stop. A real one is nearer 45, with a stop of 13, so the table takes those two off.

The standard allows the circle and the toilet's floor to lie over each other, and in the plan they do.

In homes the standard lets a basin stand at the wall behind the toilet, if it is at least 455 from the toilet's middle and there are 1675 of free floor out from that wall. The old basin is 364 from it, so it wouldn't pass that way either.

### What still falls short or isn't in the plan

- **The basin's post.** Under a basin the standard wants free space for knees, 685 high and at least 205 deep there. The library's basin has a post. A basin set into a bare counter was tried, but the program only takes one on a closed cabinet, which is no better. The film says that the new basin shouldn't have a post.
- **Grab bars** at the toilet and the tub, and **a seat** at the tub. There is wall enough for the bars: 1067 is needed beside the toilet and there are 1554 up to the door's frame. They aren't drawn, and the film says that they are missing.
- **The hall.** On the side where a door is pulled open the standard wants 1525 of depth and 455 beside the latch. The hall isn't in the plan. The film says that it has to be measured.
- The height of the toilet's seat, 430 to 485, wasn't checked. It is a shape from the library.

## Where the sizes come from

The federal accessibility standard for buildings in the United States, as its government publishes it, read on 25 December 2026, and for the eyes a figure in its older edition. Its sections are 304.3 for the circle, 305 and 306 for free floor and knees, 404.2 for doors, 603.3 for mirrors, 604.2 and 604.3 for the toilet, 606 for the basin and 607.2 for the tub. A seated person's eyes are between about 1090 and 1295 high.

The same standard lets a door swing into the turning circle, but not into the free floor of a toilet. FloorPlan 3D refuses both, so in the film it is the program that refuses, and the narrator doesn't call it a rule. The film says that rules differ from place to place and that somebody has to check them.
