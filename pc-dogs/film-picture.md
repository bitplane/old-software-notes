# A gear wheel for a laundry mangle

A mangle has two rollers, and a pair of gear wheels that makes them turn together. One wheel is still there, with 30 teeth. The other lost its teeth and has to be cast again. The question is how many teeth it needs, and how big it is. The answer is 18 teeth and 5.2 inches across.

The drawing is on one sheet, full size, in inches:

- **Left:** the old wheel, only its teeth, with center lines and the roller's size as a dashed circle. "OLD, 30 TEETH".
- **Middle:** the new wheel, with its teeth in the gaps of the old one. A hub, the shaft hole and the slot for a key. "NEW, 18 TEETH", and a note for the shaft.
- **Right:** the new wheel cut through the middle, hatched, with its teeth left plain.
- **Sizes:** 6 between the shafts, 5.2 across, 1.5 thick, 2 with the hub, and 2 for the hub.

The wheels come out of a text of 40 lines, `wheel.par`, written in the program's own editor. It asks for the number of teeth, the place and the turn. It's run for the old wheel, for a wrong guess of 20, for 18, for 18 with half an inch of cloth between the rollers, and for the last time in the real drawing.

Our own design. The sizes are this drawing's own. `tools/film/sums.py` has the sums, and `check_drawing.py` there checks the wheels in the finished file. `film-picture.png` is that file on the program's screen. It is `MANGLE` in `drawings/` and in the test data of `oldcad`.

The file works from 14 teeth up. With 13 or fewer, the two sides of a tooth cross before the tip.

## Sources

- **Long teeth on mangles:** US patent 47,708 (Improved mangle): "The cogs or fingers of the gears ... are so deep, and work in each other in such a way, that the roller B can be lowered as much as may be desired without putting them out of gear." US patent 1,321,542 (Mangle, 1919): pinions "the teeth of which are deep" on the ends of both rollers, and a spring above. US patent 154,897 (clothes wringers): so that the rollers can move apart, "gears with very long teeth have been employed". Text from Google Patents, spelling of the scan corrected.
- **Plain teeth:** outside diameter = (teeth + 2) / pitch, so a plain tooth stands out 1 / pitch. Martin Sprocket & Gear, Gear Engineering Data. At 4 to the inch that is 0.25.
- **This drawing's own:** 30 teeth, rollers of 7.5 and 4.5, 0.35 for the tooth, 0.45 for the gap, shaft, key, hub and thickness.
- **Teeth without hatching in a cut view:** ISO 2203-1973, in the preview of its first pages: in an axial section, "two diametrically opposed teeth, represented unsectioned".
- **How far off a rough casting is:** IS 5519-1979, Indian Standard for grey iron sand castings, table 1. In the finest class, a size of 80 to 180 mm on a casting of up to 180 mm may be off by 1.5 mm, which is 0.06 inch. The arcs are within 0.01 inch of an involute.
