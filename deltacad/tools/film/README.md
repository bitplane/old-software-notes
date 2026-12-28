# DeltaCad film production

The take starts on the blank startup sheet in DeltaCad 2.4. The mouse and keyboard actions run against the editor on a private 1120 × 630 Xvfb display. The finished drawing seen at the start was recorded just after the native file reopened at the end of that take.

Use the [private launcher](../plan/launch.sh) and follow the [window setup](../plan/setup.md) through the shareware reminder. Use a fresh editor session with the default tool settings, no existing `SHUTTLE.DC` in the working program directory and no existing `take.mkv` in the capture directory. From the workshop root, set `work` to the launcher's work directory and `display_number` to the assigned hidden display number.

```bash
scripts=programs/deltacad/new/film/scripts
python3 "$scripts/take.py" "$work" "$display_number"
python3 "$scripts/cut.py" "$work" voice shared/voice/speak
python3 "$scripts/cut.py" "$work" render "$work/deltacad.mp4"
```

[take.py](take.py) records the editor and pointer. Its action times are in seconds from the start of the finished film. [narration.tsv](narration.tsv) gives the corresponding start time and spoken text for each line. [cut.py](cut.py) assembles the voice track, moves the finished drawing insert to the start, and renders the film at 1920 × 1080 and 30 fps.

The [export instructions](../plan/setup.md#save-and-check-the-drawing) cover the DXF and symbol library made from the native drawing after filming.

Use [check.py](check.py) with the exported DXF, rendered MP4 and a review directory. It checks the DXF profile and labels and makes a contact sheet from the final render.

```bash
python3 "$scripts/check.py" "$work/box/prefix/drive_c/DELTACAD/SHUTTLE.DXF" \
    "$work/deltacad.mp4" "$work/review"
```
