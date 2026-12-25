# PC-DOGS 3.1B: how big it is, and how long a film should be

**One film is worth it, 6 to 7 minutes.** Two things make it different from the others: every command can be a line in a text file, and it is the PC version of a British drafting system from the workstations.

## Counts

- 13 groups on the screen, up to 40 numbers in each, and about 270 commands in all
- 14 kinds of settings for lines and pens, 10 hatchings, 7 heights of text
- a manual of 250 or so pages, and a tutorial that draws a spanner *(the pages are a guess from its size)*

| Must show | Worth showing | Leave out |
|---|---|---|
| groups and numbers, picked with the cross | hatching round a hole | supervisor's menu |
| `K` and typed commands | centre lines in a chain line | archive, IGES |
| zooming in on a dimension, out of the bow tie | mirror | plotting |
| rounding corners after the sizes are in | a tolerance | measuring moments |
| a parametric file: the text, and then the drawing | the same file run with another number | symbols that skew |

## Times

The practice piece is `drawings/PLATE`, a cover plate of 120 by 60 with three holes and four dimensions, typed at about the speed of a hand.

- **First try, 191 seconds, and wrong.** The corners were rounded first, and the dimensions jumped to the ends of the arcs: 116 and 56 instead of 120 and 60, on a slant. `N=10` for the radius was a syntax error, so the corners stayed at 4. The text came out as `T=/COVER PLATE  2 HOLES D8/`.
- **Second try, 187 seconds, and right.** Dimensions before the corners, and holes measured between the ends of their centre lines.

So a small part takes 3 minutes without a word of explanation. With the parametric file, 6 to 7 minutes should do.

## Subjects that would suit it

Each has a question that the drawing answers, and a loop for a parametric file.

- **A rack for drill bits.** Holes from 3 to 10 mm in a block of wood. How long must the block be? Tried already, as `drawings/RACK`: the file asks for the number of holes, and with 12 instead of 8 the block grows from 106 to 180 mm.
- **New treads for a stepladder.** Each is shorter than the one below. How long is each, and does a single plank give all of them?
- **A gasket for an old water pump.** The holes have to meet the bolts, and the ring has to stay wide enough between them and the bore.
- **A gear wheel for a laundry mangle.** The old one lost its teeth. How many does the new one need to run with the wheel that's left?
- **The screen plate of a grain sieve.** How many holes fit if the metal between them has to stay 2 mm wide?

## What looks good

White, thin lines on black, on a wide sheet. Arrow heads are small and filled. The big cross looks like its time. Text has to be zoomed in on. The typed commands show at the bottom of the screen, so they make their own subtitles. The pens show as shades of grey.
