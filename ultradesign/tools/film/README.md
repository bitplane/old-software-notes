# UltraDesign film tools

The film follows an actual UltraDesign 1.0 session on the emulated Amiga.
The blank-sheet settings and launch options are in [the plan](../plan/).
The [timed narration](narration.tsv) is the recorded script. Its times are
relative to either the 16-second cold open or the start of the main take.
The cold open came from a live pass over the drawing after it was saved
and reopened. The cut ends on the same drawing.

Run locally with the workshop's FS-UAE, Xvfb and narrator. The display
number below is an example. Use a free number assigned for the job. Use
a fresh work directory for a new recording, since the application also
saves a drawing in the virtual Test: drawer.

```bash
workshop="$HOME/tmp/oldcad-data"
work="$HOME/tmp/oc-film-ultradesign"
scripts="$workshop/programs/ultradesign/new/film/scripts"
"$scripts/session.sh" "$workshop" "$work/rehearsal-session" 1080 rehearse
"$scripts/session.sh" "$workshop" "$work/take-session" 1080 record
"$scripts/voice.py" "$workshop/shared/voice/speak" "$work/voice"
"$scripts/cut.py" "$work/take-session/record/take.mkv" \
  "$work/voice/narration.wav" "$work/ultradesign.mp4"
"$scripts/verify.py" "$work/review" --film "$work/ultradesign.mp4"
```

The record run writes the raw take under `record/` and the native drawing
under `ultradesign-session/Test/`. The cut keeps the original pointer,
menus, screen colors and redraws. Closer crops show the actual readouts
and labels. The master has the workshop narration on its soundtrack.

For the off-camera files, launch [start-amiga.sh](../plan/start-amiga.sh)
in the relevant mode and put only the filmed UVW in that session's Test:
drawer. Once the application is ready, give `exports.py` the mode, X
display, host path to Test:, and output pictures directory.

- `native` uses the launcher in `draw` mode. It reopens the UVW, puts the
  objects into the Metering_Slide assembly group and saves and checks a
  ULB. The tested save used a fresh drawer with no preexisting ULB.
- `convert` uses the launcher in `convert` mode. It saves DXF and PIC and
  reopens the DXF. CADVerter may need several seconds to finish redrawing.
- `pasteup` uses the launcher in `pasteup` mode. It plots EPS and saves a
  sheet layout. In the same session use `--keep-view --plots ps hpgl dmpl
  dxy` for the other plot files. The pen driver sequence waits for
  Proceed prompts, even with file output. If a driver has just changed,
  allow its preview to settle before using Plot Out.
- To reproduce the portable UPU, open a working copy of the layout
  with `VIEWFILE/metering-slide.uvw` and `PLOTDEV/SER:` in a fresh PasteUp
  session started from Test:. Confirm the preview with a scratch plot
  filename in the Plot File field, then restore `SER:` and save the
  layout again from PasteUp. Reopen the saved composition with the UVW
  next to it.

Run `verify.py` with `--fixtures` and `--reader` pointing at the fixture
directory and the workshop's `new/notes/tools/read_ultradesign.py`. It
checks native geometry and DXF records, decodes the PIC, and renders
the plot streams into their picture files.
