# Recording and checking the cart-wheel film

The [plan](../plan/README.md) has the point coordinates, editor commands and export procedure. [script.tsv](script.tsv) is the narration used in the cut. [timeline.tsv](timeline.tsv) maps picture times to the original capture times.

Run the commands below from this directory within the workshop. Set `work` to a private job directory and `workshop` to the workshop root. Use an assigned free hidden display number in the range 930–939. The examples use 930.

```sh
../plan/prepare.sh "$work/amiga"
cp ../plan/drawings/cart-wheel.atc "$work/amiga/work/ATcadMAX/opening-wheel.atc"
./narrate.sh "$workshop/shared/voice/speak" "$work"
```

1. Start `"$work/amiga/launch.sh" 930` and wait for the Version box. Run `python3 record.py "$work" 930 opening`. The opener uses the rehearsed drawing.
2. Quit that emulator with F11 and launch a fresh session on the hidden display. With `cart-wheel.atc` and `spoke.ats` free as new names in the private program drawer, run `python3 record.py "$work" 930 build`. It draws the circles and saves the first spoke as a symbol. Run `python3 record.py "$work" 930 continuation` on the same editor state to complete, save and reopen the drawing. For the actual cut, the continuation was retaken in a fresh guest with the circles and spoke reproduced using the `start`, `circles`, `seed` and `symbol` stages of the plan's `replay.sh`. Use `--guest` if the private guest is in a different directory.
3. Run `python3 cut.py "$work" "$work/atcad-max.mp4"`. The cut uses the moving pointer and geometry from the recorded FS-UAE window. The coordinate field, symbol requester, diameter and bore get their own closer views. The repeated symbol requesters are shortened after the full insertion has been shown. The narration is timed to the recorded cues and normalised to the level of the preceding workshop film.
4. With the emulator closed, run `python3 fixtures.py "$work/amiga" 930 export-boot`. Start the emulator and wait for the DXF prompt. Use the same command with stages `dxf`, `plotter` and `printer` in order. Quit after `work/pages/Page.00001` has appeared. Retain that page as `cart-wheel.iff` and the ATC, ATS, DXF and PLT written by ATcad.
5. Run the `import-boot` stage with the emulator closed. Start the emulator, run `import` at the DXF prompt and `verify` once the editor shows its Version box. The screenshots of the opened drawings and the inserted symbol appear in the private guest's `shots/` directory. Decode the print page with `ffmpeg -i cart-wheel.iff -frames:v 1 cart-wheel-iff.png`. Quit with the `quit` stage when finished.
