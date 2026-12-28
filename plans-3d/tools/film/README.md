# Recording the footbridge tutorial

The film opens on the finished bridge, then follows the build from a blank drawing. The Draw dialog sets the first sill. The command row places the other timbers and turns the view. The last two chapters show **Hide Lines → Keep Model** and the EPS export. The opener is a pickup of the finished hidden-line view. The timber coordinates restored the same drawing at the chapter breaks after the capture session ended.

The capture shows the live Amiga screen and its red pointer. Each chapter is captured at 30 frames per second from the hidden X display. The cuts enlarge the menus, numbers and requesters as they are used. The app's release banner is cropped out. The spoken cues include the program, computer and version year.

## Make a take

Run these commands from the workshop root. Use the private work folder and display assigned to the job. The recording script uses display numbers 1350–1359. It expects the default 1280×960 setup from the supplied launcher.

```sh
FILM=programs/plans-3d/new/film
WORK=~/tmp/oc-film-plans-3d
"$FILM/plan/launch.sh" "$WORK" 1350
```

In another shell, wait for the five startup notices, then run:

```sh
python3 "$FILM/scripts/record.py" "$WORK" 1350
```

The script dismisses the notices, records the six takes into `$WORK/takes` and saves the drawing outputs into the session's `exchange` drawer. Create the session's `stop` file once recording and exports have finished. The launcher stops its FS-UAE and Xvfb processes.

For a resumed take, launch a fresh private session. Restore the model through the two stringers or through the finished projection. `prepare.py` dismisses the notices and rebuilds the appropriate state using the Draw dialog and the exact coordinates in `model.commands`. Pass `--ready` to skip the notices and `--scenes` to record only the required chapters. Pass `--exports` to keep the supplementary files.

```sh
python3 "$FILM/scripts/prepare.py" "$WORK" 1351 "$FILM/plan/model.commands" stringers
python3 "$FILM/scripts/record.py" "$WORK" 1351 --ready --scenes 04-deck 05-hidden-lines
```

## Cut and check

```sh
python3 "$FILM/scripts/edit.py" voice "$WORK" "$PWD"
python3 "$FILM/scripts/edit.py" picture "$WORK" "$PWD"
python3 "$FILM/scripts/edit.py" finish "$WORK" "$PWD"
```

`cues.py` contains the per-chapter narration times. The finished film's `script.txt` gives the same times on the full timeline. `record.py` saves the crop changes as JSON beside each raw take. `edit.py` uses those marks to crop and fit the program in a 1920×1080 frame and sets the narration level.

Use `readback.py EXCHANGE TESTDATA` to copy the unchanged CAD outputs and render the read-back pictures. It reports whether the paper renderings match the filmed EPS. It also renders the optional alternate projection in `Footbridge-full.eps`. Ghostscript needs an Illustrator prolog to open the AI export. The script adds it only to the temporary render input.
