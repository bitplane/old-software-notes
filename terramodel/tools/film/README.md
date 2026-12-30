# Rebuild the Terramodel film

Run command lines from the workshop root. The runtime uses the workshop container, a private Wine prefix and display `:1535`. Pick a different assigned free display by updating the display number in both `runtime.sh` and `drive.py` before running anything.

```sh
film="$PWD/programs/terramodel/new/film"
tools/box bash "$film/tools/runtime.sh" setup
tools/box bash "$film/tools/runtime.sh" start
```

Copy `testdata/gravel-stockpile/observations.txt` into the private Wine prefix's `drive_c/d` folder. Maximize Terramodel inside its 1024×768 desktop and create a blank project named `C:\d\Gravel Stockpile.pro`. Clear the message scroll with Window > Clear message scroll, then open Help > About. Record the scripted moves and keystrokes starting with that box open.

```sh
tools/box python3 -B "$film/tools/record.py"
python3 -B "$film/tools/cut.py" \
  "~/work/terramodel/takes" \
  "~/work/terramodel/cut"
tools/box bash "$film/tools/runtime.sh" stop
```

`plan/cues.json` gives the narration, shot lengths, timed phrases, actions and any source crops in 1024×768 display coordinates. Action times are in seconds from the start of a take. `record.py` captures the X pointer with the application. `cut.py` scales the takes, makes narration with the workshop voice, and renders the film in the film folder.
