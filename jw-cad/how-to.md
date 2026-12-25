# Jw_cad 2.22B for DOS: raw notes

How it was run and what it did. The page for users, with the table of all menus in English, is `docs/jw-cad.md` in `oldcad`. The file layout is in `format.md`.

## Program and terms

- `jwcv222b.lzh`, 879,919 bytes, sha256 `754a8356776979a6...`, from DiscMaster item 28642, `dos/business/cad/jwcad/`. The start screen says 2.22B, 1991-1998.
- Free. Section 5 of its manual allows copying and use by anybody, and passing it on unchanged and complete. It wants to be asked before it's put in a book or magazine. The terms are to be printed and included, unless no money beyond costs changes hands. Changing it for personal use is allowed, passing on changed copies isn't. No warranty.
- No key, no time limit, nothing locked. No field for a name, office or date anywhere.

## Emulator

- DOSBox-X with `dosv=jp`, VGA, a DOS mouse, 25,000 cycles. See `tools/jw.conf` and `tools/boot.sh`. It draws in 640x480 with 16 colours, doubled to 1280x960.
- `JW_CADV -V6a` gives 800x600. It worked, but the doubled window is then larger than our hidden screen, so it was only used with keys.
- Unpack with `lha`. Files must be in one folder, and the program is started from there.
- DOSBox keeps a list of the folder, so files copied in from outside show only after a restart.
- After an unclean stop, the file window can show drive B. Press `2`, then `3` for C.

## Driving it from a script

- `tools/jwlib.py` moves the mouse, presses keys, and reads the message bar as text, so that every step can be checked. It compares the screen with two tables of letter shapes, made by showing the letters in the emulator. The tables are the system's font, so they aren't here.
- On the whole A3 sheet, x in pixels = 120.8 + 1.2315 x mm, and y = 462 - 1.2315 x mm.
- After zooming to a window, the middle of the window is at pixel 380.5, 243.5, and the scale is the smaller of 518 / width and 448 / height.
- Always read the bar after a snap. A right click with nothing near does nothing, and then typed words run as commands. This happened with the text of the practice plan: it switched through a dozen commands. Nothing was drawn, by luck.
- Page Up goes down the file list.

## What each command asks

Read from the bar while using it.

- **Selection** (`c C d h1 w n1`): first corner, second corner, then "add or leave out single things", `1` to confirm. The first corner with the right button includes texts, with the left it doesn't. Ending with the right button skips the adding.
- **After a copy** the bar offers: place again, `1` same shape in another way, `2` other shapes, `3` repeat.
- **T** moves the end nearest to the click. **V** keeps the part clicked. **D** left cuts a piece out, right erases it all.
- **W** needs a line, a start, a move, an end, a move. A right click at the same place instead of the move joins it to a crossing wall. That wasn't tried, since `h 2` does it later.
- **h 2** cleaned L and T junctions of double walls with one box each. Lines of another pen or type stay as they are, so centre lines aren't cut.
- **x** asks start line, next line, `1` rest by itself, `1` finished. Holes go between the two `1`s. Kinds, angle and spacing stay for the next hatch. The kinds come in a circle with `5`: single, double, triple, bricks, shapes.
- **S 1**: start of the end lines, height of the dimension line, first point, second point, then right clicks for a chain. Values are written with commas: 3,500.
- **s 1** shows 16 doors and windows of set A, and there are more sets. The width is asked first, 1800 as set. Each is drawn as lines and arcs in the right size.
- **s 5** marks heights with cyan texts at the line ends. The shadow for 8 to 16 o'clock was drawn at once, and the equal-time curves took a few seconds.
- **Shadows were checked** with `tools/sun.py`: a shed with a 3 m ridge at 36 degrees north. Noon 5.082 m against 5.083. 9 and 15 o'clock agree to a centimetre, and so do the 2 and 3 hour edges with the hours worked out at their points. It uses solar time. Only layers that can be edited throw shadows, not those for looking only. The season goes back to midwinter at each start.
- **A right click with no point near it** gives an error, and a text typed after that runs as commands. In the practice the grid was off once, and this happened.
- **s 8** shows the view while you turn it. `1` asks which layer and then a place.
- **d** warns that it can't be undone.
- **q 5** and **q 1 2** ask before losing unsaved work.

## Files it writes

| File | What it is |
|---|---|
| `NAME.JWC`, `NAME.BAK` | drawing, and the one before |
| `ZUKEI_1_\NAME.JWK` | figure |
| `NAME.DXF` | DXF, mm, real size by the scale of group 0 |
| any name | HP-GL plot, by the settings in `SAMPLE.JWP`. Letters are written as text |
| `AUTO.JWC` | automatic saving. Empty, since it was off |
| `JW_PROF.000`, `JW_FILE0.000` | its settings, folders and last 20 names. Paths are only in here |

`$f` in a text becomes the file name when printing *(only read)*, so a plot can hold it. No drawing had a path, name or date in it.

## Not tried

Printers, serial output, automatic saving, turned axes, the remembered view, zoom by number, drag shortcuts (`-A`), symbols on lines (`h 4`), outside programs (`h 5`, `s 7`), section and front views of doors, tidying up (`s 4`), changing latitude and season, elevations with depth in 2.5D, spiral stairs from circle data, the table calculator (`Q 5`), typing Japanese with an input method.
