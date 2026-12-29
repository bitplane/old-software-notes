# Review notes (proof pass, 29 Dec 2026; 85 tool calls, the limit)

Walked word for word on fresh disks: data disk, first drawing, update, quit, VICE restart, reopen. Fixed: fonts are on both pages; after swapping back GEOS must be made to read both disks; Open needs a name picked.

Checked now: LOAD"GEOS",8,1; Commodore font copies; ruler units (80 px/inch, distance = max + min/2); Undo twice does not redo (second sighting); Return in text; paint/canvas rows; preview; page map picks up a rectangle.

Still open:
- Box move and copy never pick the area up (tried: mode clicked first, long click, held fire with joystick, double click, joystick only). The guide says so.
- From labels only (worded so in the guide): paste Centered/Scaled, photo manager copy and pages, rename (the menu did not open in the last run), where the page map's rectangle goes on the second click.
- From an earlier pass, not re-run: pixel edit (the retry failed because the options menu did not open), Stretched paste, grid-erase gaps, whole-box restyle.
- Untried: paste Pattern/Smoothed/Transparent, brush Mode, effect of constrain and canvas colour, disk > format, 1351, program messages taken from its strings.

- Pairs oneline/twolines and fillblack/fillpat added to testdata; the reader run on tools, redline and those four and compared with the reopened screens: they agree. `d64cvt.py` in tools takes GEOS files off a .d64.
