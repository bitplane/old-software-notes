# Recut the depot lending library film

The recorded picture is FLO running in FS-UAE. The replay sends mouse and keyboard events to the Amiga. The film uses the capture's own pointer, including the drag outlines and paste previews. [The production plan](../plan/README.md) gives the setup, source parts and drawing coordinates.

The tools expect `python3`, `ffmpeg`, `xdotool`, ImageMagick's `import` and the workshop Amiga setup. Run the launchers in foreground terminals so Ctrl+C stops their private emulators and displays. Use only assigned hidden X displays. Run the following from the workshop root and set `work` to a private work directory and the display variables to two assigned numbers without the colon.

```bash
film="$PWD/programs/floorplan-construction-amiga/new/film"
plan="$film/plan"
scripts="$film/scripts"

mkdir -p "$work/intro-amiga/Drawings"
cp "$plan/reference/DepotLibrary.FCSPic" "$work/intro-amiga/Drawings/"
"$plan/run-flo.sh" "$work/intro-amiga" "$intro_display"
```

In another terminal using the same variables, open the introduction picture, then record the pointer tracing the layout.

```bash
FLO_DISPLAY=":$intro_display" "$plan/rehearse.sh" start
FLO_DISPLAY=":$intro_display" "$plan/rehearse.sh" reopen
python3 "$scripts/take.py" intro ":$intro_display" "$work/capture"
```

Launch a separate blank session in a fresh directory for the drawing. From the capture terminal, wait for the cover, then run the three drawing sections in sequence on the same running Amiga. Each command records its own segment and cue marks.

```bash
# Launcher terminal
"$plan/run-flo.sh" "$work/drawing-amiga" "$draw_display"

# Capture terminal
FLO_DISPLAY=":$draw_display" "$plan/rehearse.sh" start
for section in walls checkout reading; do
    python3 "$scripts/take.py" "$section" ":$draw_display" "$work/capture" || break
done

python3 "$scripts/narrate.py" shared/voice/speak "$work/voice"
python3 "$scripts/edit.py" "$work/capture" "$work/voice" "$work/cut" "$work/floorplan-construction-amiga.mp4"
```

`script.txt` gives one spoken passage per cue, after its pipe separator. `edit.py` uses the take's framing marks and starts each passage just after its cue. It writes the 1080p30 film and a timeline. The native drawing is `drawing-amiga/Drawings/DepotLibrary.FCSPic`. Stop the drawing launcher, start the same private installation again, then run the `start` and `reopen` stages with `FLO_SHOTS` set to a private directory for the reopened picture.
