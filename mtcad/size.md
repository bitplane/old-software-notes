# MTcad 2.22: how big it is, and how long a film should be

**No film is needed.** It works like most Windows drafting programs, and Jw_cad already stands for Japanese ones. A film would be 4 minutes at most.

## Counts

- About 190 commands by its manual, in 13 menus. Most have a box with 5 to 15 choices.
- 256 layers, 15 colours, 5 line types, 11 snaps, up to 512,000 records.

| Must show | Worth showing | Leave out |
|---|---|---|
| right click for options | mirror copy | printers, plotters |
| double line walls, corner clean-up | hatch with a hole | settings |
| a door that cuts its wall | linked drawing at two scales | text along an arc |
| live copies changing with their original | overlay | extra commands |
| dimension chain | | |

Jw_cad has nothing like the live copies, the linked drawings and the overlay. Those are the only reason for a film. We made live copies but didn't change their original, so that has to be tried first.

## Times

The garden shed, `drawings/plan.dra`, has about 60 steps. It was drawn by a script, and the outer and inner walls took 17 seconds of its time. **It wasn't timed at the speed of a hand.** By the steps, 3 to 4 minutes is a guess.

**What went wrong:**

- The first try at the walls drew nothing, because 包絡 only works from line to line.
- The first corner stayed open and needed cleaning up.
- The inner wall was clicked and not typed, and ended 12 mm off, so its dimension says 2,662.
- The comma for thousands is a tick that stays, so clicking it again turned it off: 2,662 and 2900.

## Subjects that would suit it

Ideas only.

- A row of beach huts, one drawn and the rest live copies. Changing the door changes all of them.
- A tiled kitchen wall.
- A camp site, with one pitch linked in many places.
- A market hall with its stalls.
- A stable with six boxes.

## What looks good

Bright lines on black, thin and clean. Texts are small when the whole sheet shows. The Japanese menus need an English name on the screen.
