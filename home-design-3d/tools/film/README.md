# Recording the Home Design 3D tutorial

The take uses the archived RiverSoft Evaluation Version 2.0 in a private Windows for Workgroups 3.11 VGA guest at 640 × 480. The recorded frame is the Windows guest, including its own mouse pointer. DOSBox-X runs inside `tools/box` and `tools/sandbox` on hidden display :1520.

## Set up once

Run from the workshop root. Pass the path of an installed 640 × 480 Windows 3.1 or 3.11 `WINDOWS` directory as seen inside the box. The preparation command copies it into the film's private guest and stages the two installer files from the archived download.

```bash
film=programs/home-design-3d/new/film
tools/box "$film/scripts/session.sh" prepare /path/in/the/box/to/WINDOWS
tools/box "$film/scripts/session.sh" install
```

Wait for the installer window. Align the guest and click Install.

```bash
tools/box python3 "$film/scripts/drive.py" align 'click 394 252'
```

Wait until installation completes. Use `session.sh restart` to start Home Design 3D on the same hidden display. Wait for its blank plan and run the alignment command again. The take expects the fresh default settings, including the dotted 24-inch grid and Align initially off. The guest pointer moves two screen pixels per relative count. The drive tool checks the arrow position on-screen where Windows shows the ordinary pointer.

## Record and cut

```bash
work=~/work/home-design-3d/work
tools/box python3 "$film/scripts/drive.py" align 'point 600 429'
python3 "$film/scripts/narrate.py" "$work"
tools/box python3 -B "$film/scripts/record.py" take < "$work/voice-times.tsv"

guest=~/work/home-design-3d
python3 "$film/scripts/cut.py" "$guest/raw/take.mkv" "$work"
tools/box "$film/scripts/session.sh" stop
```

The spoken cues are in [script.txt](../plan/script.txt). [actions.json](../plan/actions.json) gives the mouse and key actions in seconds from the start of each cue. `record.py` also accepts `--rehearse`, with optional `--from-cue` and `--to-cue`, to replay a section from the appropriate point in the live drawing. Use `--rehearse --to-cue roof_check` to rebuild just the finished plan. The guest writes its screen grabs to `shots/` and the capture and cue times to `raw/`. The cut gives the opening handle and dimension a closer view and keeps the software window readable in the 1080p master.

The delivered edit joins the construction, the first eye placement, and the camera retake in the same open drawing. The source clips and their matching cue-time files are in the job work folder. To rebuild that edit with the original narration WAVs, use the following command.

```bash
python3 "$film/scripts/cut.py" "$work/head.mkv" "$work" \
  --continuation "$work/approach.mkv" --continuation "$guest/raw/finish.mkv"
```
