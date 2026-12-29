# VersaCAD film tools

[The plan](../plan/steps.md) has the installation, drawing coordinates and menu paths. `script.tsv` contains the spoken lines and cue durations. [The cut timeline](../timeline.tsv) gives the positions in the MP4 and in the source recordings.

Use a private installation and a hidden display assigned to your session. The workshop root defaults to `oldcad-data`. Set `VC_REPO` and `VC_SPEAK` if using a different workshop or narrator-helper location.

With the VersaCAD launcher displayed, run these commands from this directory. Keep the emulator open between the recording commands.

```sh
./narrate.sh "$work"
./record.py take "$work" "$display"
./record.py seed "$work" "$display"
./record.py dimensions "$work" "$display"
./record.py lettering "$work" "$display"
./record.py notes "$work" "$display"
./record.py save "$work" "$display"
```

Close and restart the emulator using [the session script](../plan/session.sh), then run `./record.py reopen "$work" "$new_display"`. With the recording complete, cut to an output directory outside the capture directory.

```sh
./cut.py "$work" /path/to/output/versacad.mp4
./check-film.py /path/to/output/versacad.mp4 "$work/check"
```

`exports.sh "$work" "$new_display" formats` makes the HP 7475 spool and the DXF, IGES and TWGES exports, then imports and opens each interchange file. For the display list and Apple LaserWriter spool, start a separate copy of the saved drive at the DOS prompt and run `exports.sh "$copy" "$extra_display" extras`. Render the HP-GL spool with `plot-preview.py` and the PostScript spool with Ghostscript. The native and reimported geometry can be checked with `check-drawing.py DRAW_DIRECTORY FACE FACED FACEI FACET`.
