# Problems, workarounds and doubts

## Needs care when filming
- **The Amiga crashed once during the turn.** It rebooted about 30 s in, right after the whole model had been built. Five other full turns ran to the end: two with an earlier version of the model (one of them right after building it), and three with the final model, reopened from its file. I don't know the cause. The film should save the model first, save the emulator's memory, and then start the turn.
- **The earlier notes are wrong about the smooth turn.** A file of plain `rotate display` lines draws only the last view. What they counted was the command text scrolling. `select display immediate` makes the program draw every step.
- **The screen flashes red while each view is redrawn**, about ten times a second without a rest. The file `turn` rests 0.1 s after each degree (`delay execute seconds`), which leaves a finished picture for every degree. The film must use only those pictures. Shown as recorded, it would break the flash rule.
- Shown at one degree a frame, the turn is about seven times faster than this emulator, which already runs faster than a real Amiga. The script doesn't claim any speed.
- Saving over an old file opens an "OK to overwrite" box. `wheel.xdr`, `windpump.xdr` and `windpump.x3d` must be moved away before filming.
- `add xcad` needs the full name with `.xdr`. Without it the wheel didn't arrive, and the letters that followed were taken as other commands.
- A saved emulator memory remembers its folder. The ones from `xcad-learn` would have written there, so I made new ones.

## Found out
- **Nothing has to be stood up.** Y is up in both parts, so the wheel arrives upright and facing you. The position given to `add xcad` puts it at the top of the tower.
- **The wheel came across complete:** 27 shapes of 27 (3 circles, 12 blades, 12 spokes).
- It can be pulled up with `project entity` too. That doubled every line and was harder to read, so the wheel stays flat. From the exact side it's a single line.
- Layers do come across, unlike what the notes suggested. The whole sheet stood up in 3D, but without hatching, measurements and title.
- `draw line` joins all the points it's given. `project entity` draws in white unless given a colour.
- Near a corner, `project entity` picked the leg instead of the footing. Clicking the footing's outer edge works.

## Changed on the way
- A side view was added to the sheet, because the front view can't show the tail. **It isn't in the approved list, so it needs a yes.**
- The side wheel was a rectangle first. Copying the tower took its bottom edge along, so it's now one closed string.
- The height measurement crossed the wheel, so it moved to the side view.
- The pole first ended at the tower, leaving a gap to the wheel. Fixed, and the 3D part was rehearsed again.

## Unsure
- I judged for myself that it reads as a wind pump. Nobody else has looked.
- The figures are millimetres on the paper. The sheet gives no scale, and the script says so.
- Script line g1 says the sign of Y is turned round. That's what the program needed; I don't know why.
- The dry remarks at the end of some lines (g1, h2, h4, h5) are mine and need approval with the rest.

## oldcad against the program's screen
Compared with the saved sheet reopened in X-CAD, at the screen's own scale.

- All 67 objects were read, and nothing is reported missing or damaged. Every line, hatch, measurement and letter is within one pixel. Nothing is missing or extra.
- Colours match: black, blue (0,136,238) and green (0,136,0).
- Differences:
  1. At 17 pixels in the wheel, where blue and black cross, the topmost colour differs. Enlarged, this is pixel rounding, with the same lines on top.
  2. oldcad's lines are smoothed, so thin ones look paler at this size. X-CAD's are hard-edged.
  3. X-CAD's window shows the edge of the sheet. oldcad's picture ends there.
- `oldcad` can't read `windpump.x3d`, as its README says.

## Not tested
- Recording, fitting the pictures to the words, and the cut.
- The DXF in any other program. I only counted what's in it: 75 lines, 24 joined-up lines, 3 circles, 4 texts.
- The finished 3D file in anything but X-CAD.
- Whether the turn also crashes on a slower emulated processor.
