# Round 3, part A: symbols, Params, Ptmark

Done in the running program on 29 December 2026. Screens are sheets in `screens/r3a-*.png`.

## Pick lists and value prompts

- A pick list opens with a question mark. Point at a row until it is highlighted and press left. Seen with layer ranges and layers, Units, Sheet size and origin, Color, marker types and dimension terminators. A right press cancels.
- Pen and linetype: **not verified**. They are lists of the same kind, so pointing and pressing left is the thing to try; the one attempt failed in the driver. Color > Pen (a list of pen numbers) was picked this way.
- A value prompt ending in ` :` takes a typed number and Return (grid spacings, dimension sizes, marker size, symbol angle). Params > Scale and Symbol > Scale need **Set** (left) first.

## Symbols

Two kinds. **Draw > Symbol > Save** stores a symbol inside the drawing (`Select basepoint for indrawing symbol -`); no file appears on disk. **File > Symbol > Save** writes `NAME.sym` to disk. Both begin with `Select items to be used`: Use Group / Use Visible, then basepoint and `Enter symbol filename -`. sheet

After Draw > Symbol > Save (Use Visible) the five source lines stayed, and an insert of the new symbol lay over them.

- **Select** asks From Disk / From Drawing. From Drawing: pick an insert on screen; `Selected symbol - valve.sym`, Okay / Cancel.
- **Enter:** pick the insertion point, then Accept / Reject / Move (both buttons). It repeats until a right press.
- **Scale:** `Current symbol scaling factor is - 1.0000`, Set / Okay. Set asks `Scale symbol from size -` then `Scale symbol to size -`; the factor is to ÷ from (2 then nothing gave 0.5; 1 then 3 gave 3). Typing a number without pressing Set changed nothing.
- **Angle:** `Current symbol rotation angle is - 0.000° :`. Typing 90 (later 30) and Return set it. Pressing Set first and then typing 30 left it at 90°; what Set asks for was not read.
- **Align:** `Select symbol insertion basepoint -` with Enter / Cancel / Align (both). Align gives `Select symbol alignment direction -`; pick a point, the preview turns toward it, Okay / Cancel / Move.
- Scale and angle stay set for the following inserts.

sheet · drawing [VALVES.DWG](../testdata/VALVES.DWG), symbol file [VALVE.SYM](../testdata/VALVE.SYM)

Not tried: Draw > Symbol > SelLib, Select > From Disk in this round, Modify > Symbol > Undo / Replace, Group > Save > Indraw / SelLib, File > Symbol > Delete / Dir / SelLib, Library > Delete.

## File format of symbols

`read_drafix.py` now reads these; all DWG and SYM files in testdata pass.

- DWG: with in-drawing symbols, the definitions start at 0x368 (right after `Gdbg` and two zeros); the drawing's records follow them.
- Definition: type 0x40, layer, pen, one byte, flags; four floats (xmin, ymin, xmax, ymax); 12 bytes not understood; name, NUL, one byte; member records as in a drawing; a zero.
- Insert: type 0x20, layer, pen, one byte, flags; floats x, y, scale, angle (radians), **all times the unit factor 4**; 12 bytes not understood; the name twice, each NUL-ended; one byte.
- `.SYM`: three zero bytes, then one definition with its members and a zero.

## Ptmark

sheet. No drawing with markers was saved this round.

- **Select:** `Marker type  0 -  Cross +` and 16 types; left (**Mark**) chooses. Circle chosen; no crash this time.
- **Size:** `Marker size - 0.125" :`; 0.5 gave a circle 0.5" across.
- **Angle:** 45 typed; effect not visible on a circle.
- **Enter:** one marker placed; a second pick in the same command placed none.
- **Align:** picking a line previews the marker on it, Okay / Cancel / Flip; canceled there.

## Params

Layer sheet
- **Range:** pick a range, `Enter new range name -`; the name replaces `16- 31` in the list.
- **Name:** pick a range, then a layer, `Enter new layer name -`.

Units sheet. Each list marks the current value with an arrow. The dial (bottom line) showed, with mm, precision 0.1, Comma and Deg Min Sec, Relative Polar: `dr: 105,5 mm  dθ: 15° 42' 31"`. Leading No: `dx: ,500"  dy: ,250"` (Relative x,y). Radians, Absolute Polar: `r: 1,875"  θ: 2,498 rad`. Dial off: `x:` and `y:` stay empty.

Scale, Sheet sheet
- **Scale:** Set, `Scale:  Drawing size -`, then `Actual size -`. 1 and 4 redrew the geometry at a quarter size (it keeps its real coordinates).
- **Sheet > Size:** presets take effect at once. Special size asks `Special size (length , width) -`; one number gives `Values must be separated by a comma`. `10,6` (twice) was accepted and the list then marked Special size, but the outline on screen did not change, not even after Display > Reset.
- **Sheet > Origin:** Lower left, Center (default) or Select. Select prompts `Set grid origin` (Set / Okay) but moves the drawing origin.

Grids sheet
- **Dot 0.5, Hilite 2:** small dots every 0.5", crosses every 2". At the default 0.125" the small dots are not drawn at this view.
- **Aspect:** `Enter y grid distance -`, then `Enter x grid distance -`; 2 and 1 doubled the vertical spacing.
- **Lock 0.5:** with aspect 2 the dial gave x 1.500, y 1.000 near (1.2, 0.7).
- **Curlock:** Free cursor lets the drawing cursor follow the mouse between points (the dial still shows the grid point); Lock cursor (default) makes it jump.
- **Origin:** picking a point moved the dots only, not the drawing origin.

Color sheet
- **Backgnd:** Black shows after Display > Redraw; White restores.
- **Grid:** White hides the dots and sheet outline.
- **Menu**, **Prompt:** text colour, then background colour (only the first was chosen).
- **Pen:** pick pen 0-15, then Black or White for it.

Dimens sheet
- **Lengths:** terminator size (default 0.125"), break length, extent overrun (default 0.094"), leader length. Terminator size set to 0.25.
- **Termtyp:** Solid box chosen (default Solid lg arrow); saved dimension has markers of type 5, height 0.25 (types count from 0 down the list).
- **Txtsize:** 0.25 gave a note of height 0.25.
- **Txtang:** Aligned chosen; no difference on a horizontal dimension.
- **Txtloc:** left button Above, both In, right keeps. Above chosen; with these settings the 6" dimension had outward stubs, no line between the extension lines, and the text beside the right end.
- **Centyp:** list is the marker list; effect not checked.

**Font > Mode:** Fast font / Detailed font; list seen, not changed.

## Traps

- **Crash:** setting Dimens > Lengths > Extent overrun to 0.25 ended in `Panic: Illegal Instruction` (pc=3a3f7fc8), twice out of two.
- Symbol scale is asked as two sizes, not as a factor.
- Special size may not change the sheet.
