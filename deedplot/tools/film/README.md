# DeedPlot film production

Run these from the film directory with Python 3, Pillow, FFmpeg, Xvfb,
xdotool, and DOSBox-X. Choose a free hidden display you have been assigned.
The capture uses the supplied DeedPlot 0.53 archive.

```sh
./scripts/narrate.sh
python3 scripts/record.py DISPLAY /absolute/path/to/fresh-take
python3 scripts/cut.py /absolute/path/to/fresh-take deedplot.mp4
python3 scripts/testdata.py /absolute/path/to/fresh-take ../testdata
python3 scripts/check-film.py deedplot.mp4 timeline.tsv /absolute/path/to/check-sheet.png
```

Set `DEEDPLOT_SPEAK` to the workshop's `shared/voice/speak` if working from
a copy of this film directory. In a copy, also pass `--archive
/absolute/path/to/ddplt053.zip` to `record.py`. With `--rehearsal`, the
script runs the same DeedPlot operations without narration timing or video capture.
Pass `--saved-take /absolute/path/to/a-recorded-take` to reopen its exact
PLTs in a fresh session and recapture the map stills and printer jobs.

`script.tsv` is the recorded narration. The capture sends the timed
keystrokes to DeedPlot and samples its DOS window. The cut uses fresh
native map frames at matching magnification for the open and closed
gate. It cuts past the animated notice, the startup and the DOS
restart. The full outline at the opening is the 40 feet/inch print
preview. Its top-row name and lower contact area are outside the visible
film content. The corrected PLT was saved before applying the in-memory
direction adjustment used by the acreage routine.

The printer files come from DeedPlot's generic 9-pin driver captured on
LPT1. The test-data script checks the native PLT calls and endpoints,
copies the reopened native map images, and renders each print job. The
check script verifies the decode, frame rate, audio level and cue timings,
and samples every cue for visual review.
