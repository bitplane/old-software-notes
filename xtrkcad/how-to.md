# Running and checking 1.1.2

See the private [setup](../setup/README.md) for the isolated launch. Wine 11 ran the Win16 executable. The job used hidden display 710. The first nested launch in the managed shell failed before Linux could create its namespaces. Running the launcher with sandbox approval let bubblewrap create them. GLX was disabled after the local Xvfb failed during GLX initialization. X authority uses a wildcard entry so the Wine namespace's hostname can differ from the host's.

The cover-disc installer was reported to fail on file sizes during screening. This run copied only the installed XTRK directory from the shared Wine box into a separate setup, then let Wine create fresh prefixes. Both the drawing session and the final reopen used private prefixes. The program startup showed About and a small Map. Close Map to reach About. Keep the drawing directory at C:/work.

The test room starts 96 × 48 in, N scale. At 8:1 on the resized 1280 × 900 hidden screen, one inch used 12 pixels. The drawing origin was at screen pixel (60,776). Right went positive x, up went positive y. The saved files show exact coordinates when both endpoints fell on whole-inch multiples. The reader and tests use model inches. Use **Options > Preferences** for view units and **Options > Setup** for layout scale and titles.

The old Save and Open dialogs initially showed the Windows system directory. A full DOS path in File Name worked and set the subsequent directory to Work. The Win16 edit control accepted Home then Shift+End to select the text. The two factory title strings were cleared for the fixtures. libfaketime gave the generated headers a fixed historical day.

The tests used [input.sh](tools/input.sh) under the hidden display. It drives mouse and keyboard events. The original application did the drawing, saving, exporting and printing. The images of reopened layouts are in [testdata/pictures](../testdata/pictures/).

## Practice

- **Siding approach.** After the regular turnout was defined, placing it and joining two straights to the through route took under half a minute with ordinary moves and clicks. Pick the straight a little inside the desired end and then the turnout near the matching end. The diverging end remained free. The turnout and both straights have reciprocal links in the file.
- **Inside corner.** Set Normal easements, pick the first straight near the inside end, then press on the body of the second straight near its inside end and drag slightly. The first pass missed because the cursor was just beyond the second straight. The successful pass shortened both pieces and inserted one arc with a transition at each end. It took under a minute including the missed pick.
- **Small shed.** The design palette took a text label followed by Tab, then a box and a short sloping line. The app wrote its own custom library. Loading a copy as a Parameter File made the shed available for the layout. Attempts at rotating it with a right drag left its stored angle at zero. Those repeated saves are omitted from the fixtures.

The layout Notes attempt crashed Wine with an unhandled page fault. The file saved before opening Notes reopened in the next session. The curve and ruler operations are recorded in the [screen notes](pictures/README.md).

## The finer drawings (testdata/fine)

The scripts in [tools/fine-set](tools/fine-set) drove them in the box on a hidden display: `drv.py` (screen positions, palettes and dialogs; at 8:1 the room's lower left is at pixel (34,716) with 12 pixels an inch, for a window sized 1100 × 775 at (0,0)), `sets.py` (one function per drawing), `run.py` (draw and save), `reopen.py` (open each after a restart, print the bitmap, export). They expect the work folder `~/work/xtrkcad`, display 462 and the Wine drive in its `pfx`.
