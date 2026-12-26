# Running PC-CAD 3.31

The private setup runs DOSBox-X in PC-98 mode at 640 × 400. Its built-in PC-98 font rendered the Japanese dialogs. The program's separate bundled data file is needed for its own text tools. The test setup started the supplied mouse driver before PC-CAD. The five original startup files came from the archive whose SHA-256 is recorded in [format.md](format.md). Optional demo macros and artwork were left in the archive.

The command is typed in the green area at the left. The canvas is on the right. The file name and current cell are in the top row. The top row also shows the active input layer, cursor X and Y, and the command boxes. `LISTCELLS` opens a cell-name selector. In typed input there is a separate prompt for the filename and cell name. Accept the confirmation with Enter on exit.

The normal drafting sequence is `ELEMENT`, `LAYER`, any parameters, `TEMPORARY`, then `PUT`. Configure the parameters every time a new tool needs them because the editor carries previous selections forward. With both endpoints entered inline a rectangle finishes its preview immediately. With a path entered in separate point prompts, a blank Enter ends the point list and returns to the command prompt. A path mistakenly entered as a two-vertex area appears as a red preview but does not make a stored shape. That was the first failed line trial.

For reproducible coordinates, use `TEMPORARY 1.125 -2.25 11.5 7.75`. Use a wide view first, then fit the cell or set a frame around it. For the fixture size use `SETWINDOW`, then `-7 -8` and `49 32`. This keeps the origin, negative coordinates and the lopsided parts on screen.

Write with `CLOSEFILE`. Opening a native file to view it and using `CLOSEFILE 0` preserves the saved file. At first the program left some drawings on screen after close. Use the name at the top to verify which file is open. See [the guide](../guide.md) for a typed exercise.

## Exchange

`STROUT` uses a DOS base name and rejects an existing stream of the same name. An output file and a short `.LIS` report are written. The tested stream writer identified itself as 4.22. Output is sometimes missing the working cell even though the report lists it and finishes normally. Saving with an empty `SIDE` cell, reopening `TOP`, then exporting as its own command worked for the plain drawings. A second export after an interactive reopen recovered two initial empty exports. The nested-cell files exported with their own cells. Open a stream via `STRIN` under a spare DOS base name if the native file of that name exists. Opening the resulting cell lets you check that the imported picture is there.

The command file lists `DXFIN` to read DXF. Its entry is separate from `STRIN` and `STROUT`. No DXF output action was found. The program can write a tree or listing as a report and can send a picture to a printer according to the command file. These are outside the drawing formats studied here.

## Fixtures and verification

The original inputs are reproducible with [make-macros.py](tools/make-macros.py). Run it against a clean guest directory. In the editor, `RUN MAKEALL` invokes the separate fixture macros. Re-export any missing cell as described above. The workshop fixture clock begins on 2 January 1998, so dates in the output are synthetic. The helper advances elapsed time normally.

Use [pc-cad.py](tools/pc-cad.py) to inspect each native drawing or stream. Add `--svg OUT.svg` for a native preview. The preview has approximate font, hatch and palette rendering. The stills in the test set come from the editor after a restart.

The source check turned up the archived release and no current maker's site or newer release for sale. The catalogue's maker status records that inference. The oldcad source checkout was absent on the workshop machine. Native and stream checks ran with the included standalone verifier.
