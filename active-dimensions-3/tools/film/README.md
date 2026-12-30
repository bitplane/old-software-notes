# Film tools

The take uses the bundled Windows demo of Active Dimensions 3 v2.2 and its companion Outline editor. The drawing is made by clicking and dragging in the programs on hidden display 1560. The capture follows the same window rectangle in both editors.

From the workshop root, with a fresh job work folder and an empty `files/` directory, synthesize the narration, run the session, and cut the film.

```bash
film="$PWD/programs/active-dimensions-3/new/film"
work="~/work/active-dimensions-3"
mkdir -p "$work"
python3 "$film/scripts/narrate.py" "$work/narration"
tools/sandbox "$work" -- "$PWD/tools/box" bash "$film/scripts/session.sh" \
    --inside-sandbox play.py record
python3 "$film/scripts/cut.py" "$work" "$film/active-dimensions-3.mp4"
```

This invocation starts the private X server inside the workshop's networkless sandbox. `session.sh` also supports the usual Podman box. Place the narration in its job folder and run `tools/box bash "$film/scripts/session.sh" play.py record`. That mode starts Xvfb in the box and runs Wine inside the separate application sandbox.

`play.py rehearse` runs the drawing at a faster pace with checkpoints. `play.py rehearse-editor` starts with the saved files and rehearses the 3D views. `play.py reopen` starts a fresh editor and records a still after opening each file. The recorded take leaves `drawing.mkv`, `timeline.tsv`, two native files in `files/`, and checkpoint stills in `shots/` in the job folder.

For the released take, add `--hold 2510:2622:2630 --hold 2817:2870:2878` to the cut command. These ranges replace two Wine redraw gaps after the Outline save dialogs with clean frames of the same profile from the take.
