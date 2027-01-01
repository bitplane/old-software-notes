# Running JIL2D 1b

The preserved shareware release runs on Hatari 2.6.1 with EmuTOS 1.3, in STE monochrome mode with 4 MiB and a 16 MHz emulated CPU. Start in an assigned hidden display. The launcher in the private setup starts the desktop. In EmuTOS, double-click drive C and then `JIL2D.PRG`. The application takes a few seconds to load its configuration and may show an information panel after the startup OK.

Atari values can be entered through **Insert**. The three-point line used for the first test was entered with three calls to `add-pt`. The equivalent grouped form is `add (1 2) (4 2) (4 5)`. At the starting zoom some coordinates lie past the edges of the window. Enter `fit` to see the whole drawing.

The package includes a macro language. The test tools use `.read-macro NAME.JIL` to run a small command file through JIL2D. Use short files. An experiment with a 4.4 KB command list executed only its final portion. The automation sends keypad minus to enter command names containing hyphens on this Hatari keyboard map.

The preservation copy of the Atari program and its support files belongs in the private setup only.

Use disposable copies for reopening tests. On the Hatari GEMDOS
drive JIL2D displayed the saved geometry, then briefly attempted
a write against the native drawing handle on some loads. A writable
copy could gain bytes after its original end. Keep the first save
outside the mounted drive if it is a format fixture.

The pointer exercise took about twenty seconds after setup. It used
seven clicks to make a stepped tab, S to end the outline, and another
click for the hole centre. The first radius was too large for the
stepped plate. Fitting the drawing made both intersections visible.
This is the exercise shown in `pictures/practice_fit.png`.

To reproduce `RHATCH`, make a fresh drawing and enter this command
sequence in a short JIL macro.

```text
add (1 2) (5 2) (5 3.5);add-pt 2.5 4.5;add-pt 1 4;add-pt 1 2;newln;
crosshatch all 1 0.45 45;
.write-binary all RHATCH.DWG DWGSCALE;.write-binary all RHATCH.FIG;
fit;redraw;
```

Wait for the program to return to READY before entering another
command. The DWG and FIG both reopened with the clipped strokes.

## Running without the mouse (test drawings)

`tools/batch/` drives the box's own Hatari 2.6.1 unattended: `--auto
'C:\JIL2D.PRG'` starts the program, one click closes the information box, and
`.read-macro M.JIL` runs one short command file per drawing. A second start
opens copies and takes `write-mon` screen pictures, which `mon.py` turns into
PNG. Copy the scripts to `~/work/jil2d/scripts`, set SHOP to the workshop root, write a spec like
`b7.py` (name, commands, view box) and run `batch.sh SPEC` in `tools/box`
(display 471, set in `lib.sh`). A 15-drawing batch takes about a minute.

- `add` takes three points at most.
- `set NAME = value` for numbers; without `=` an expression reads 0.
- A nested `.read-macro` returns to the file that called it.
