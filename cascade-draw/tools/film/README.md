# Cascade DRAW film tools

`script.txt` is the recorded narration. `take.recipe` times each group of
keystrokes against a matching line of narration. A cue's framing has a named
crop in `cut.py`. Lines starting with `!` set up the next view between cuts.
Lines with a time play while that view is being recorded. The keypad points
out the two laps during cue 29. The title and dimensions are native DRAW text.

Run in a private work directory with a fresh copy of
`programs/cascade-draw/new/setup` for each take. Supply an unused hidden
display number assigned to your session. These commands use the workshop
voice, Python 3, DOSBox-X, Xvfb, xdotool, ImageMagick and FFmpeg. The checker
uses Pillow.

```sh
python3 /path/to/film/tools/record.py rehearse ./rehearsal ./rehearsal/setup 890
python3 /path/to/film/tools/record.py narrate /path/to/shared/voice/speak ./take
python3 /path/to/film/tools/record.py record ./take ./take/setup 891
python3 /path/to/film/tools/cut.py ./take ./cascade-draw.mp4
python3 /path/to/film/tools/check.py ./cascade-draw.mp4 ./take
```

The capture contains one VGA window at two native sizes, 720 × 400 for
menus and 640 × 480 for the sheet. The cut uses the picture from the same
take for the cold open and removes time spent switching display modes. The
drawing is saved and reopened on screen. The recorder closes DRAW and then
extracts `VENT.DWG` from its FAT12 work floppy with `fat12.py`.

The renderer writes `timeline.tsv`. The checker decodes the film, checks
the frame count and audio level, and writes a contact sheet. The edited
timeline and the check results are beside the film.

Run `bash /path/to/film/tools/reopen.sh ./setup 892` from the take
directory to restart DRAW from the saved floppy. It uses a separate
assigned display, opens VENT by name, and writes `shots/cold-reopen.png`.

If a recording session ends before the save, use a fresh setup copy and
pass `--from-cue 36` to `record.py record` to replay the earlier steps
quickly and record from cue 36. Pass `--pickup /path/to/second/take` to
`cut.py` along with the first take. This film uses the first recording
through cue 35 and the second recording from the final labels through
the reopened drawing.
