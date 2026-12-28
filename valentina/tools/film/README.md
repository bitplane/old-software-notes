# Recording and editing the Valentina film

The filmed draft follows the [rehearsal plan](../plan/README.md). The mouse and all editing actions were recorded from a private 1280×720 Valentina 0.3.3 window. The opening uses the wider piece made during the take. File pickers are cut out and the PDF format shot is framed below the workstation path.

Run from the workshop root. Prepare a private runtime using [the setup instructions](../plan/setup.md). Use a fresh take directory and a clean Valentina settings directory for the first recording. Choose a free display from the assigned range.

```bash
val_work="$HOME/tmp/oc-film-valentina"
val_take="$val_work/fresh-take"
val_scripts="$PWD/programs/valentina/new/film/scripts"
"$val_scripts/narrate.sh" "$PWD" "$val_take"
"$val_scripts/session.sh" "$PWD" "$val_work" "$val_take" :1391
python3 "$val_scripts/cut.py" "$val_take" "$val_work/valentina.mp4"
python3 "$val_scripts/check.py" "$val_work/valentina.mp4" "$val_take/edit"
python3 "$val_scripts/proof.py" "$PWD" "$val_work" "$val_take" "$val_work/proof" :1392
```

[script.txt](script.txt) lists the spoken cues in film order. The capture script records the source times for each cue and crop. The editor writes the assembled shot times to `edit/timeline.tsv` in the take directory. The film checker decodes the finished MP4, measures the narration level and makes contact sheets. The proof tool reopens both native patterns in Valentina and renders the six wider-size layout exports.
