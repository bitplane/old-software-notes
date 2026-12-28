# PatternMaker film tools

The [script](script.txt) and [timed transcript](captions.srt) match the finished cut. [The plan](../plan/steps.md) has the detailed setup and drawing workflow. The source is a series of 1280×720 X11 captures. The cut uses closer framing for the size entry, distance entry, layer control, and fold lines. It crops the window title and covers the File menu's recent-item rows. Saving and reopening happen between shots.

To record again, use a new take directory and a private PatternMaker installation. Set the hidden display and working directory with the plan's [launcher](../plan/setup.sh). In PatternMaker, maximize the window, set **Inches, no fractions**, and open the rehearsal PAT with **8.000** and **6.500** visible. Run the macro once beforehand so LaunchPad opens in **Apron repair**. Close the resulting drawing and reopen the reference before starting the take. Keep **Seed pocket.pat** free as the output name in the personal Patterns folder.

Run these from the tools directory. Here `$workshop`, `$take`, and `$patterns` are the workshop root, a private take directory, and the private Wine installation's personal Patterns folder.

```sh
./narrate.sh "$workshop" "$take"
python3 shoot.py build --display :1772 --take "$take" --patterns "$patterns"
```

Close and restart PatternMaker, then use **File > Open** to open the new PAT. Check the cut edge, dimensions, grain arrow, and red stitch and fold layer. Capture the final shot and edit.

```sh
python3 shoot.py reopened --display :1772 --take "$take" --patterns "$patterns"
python3 edit.py "$take" "$take/patternmaker.mp4"
```

The capture script writes shot manifests beside the recordings. Frame numbers in [edit.json](edit.json) start after each recording's lead trim. On a new take, confirm the dialog-to-drawing cut frames and the File menu history mask against the new footage before rendering. Basic Viewer offered PAT and wrote a TXT notes file. The film describes checking the printed scale with a ruler. The recording setup had no default printer, so the check on paper remains to be made when printing the pattern.
