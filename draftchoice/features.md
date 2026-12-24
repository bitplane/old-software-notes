# DraftChoice 2.15: feature table

- Seconds is film time at normal hand speed, from the first letter to the result. A plain number was measured, some of them inside a step of the practice drawing. "~" is an estimate. The program itself mostly answers in under 0.3 seconds.
- Film is how good it looks, from 1 (skip) to 5 (a highlight). This is my judgement.
- Reliable: yes = worked every time I tried; care = works, with the trap named; no = did not do its job here. Most things were tried one to three times.
- Letters are the red letters of the menus. `D L` is Draw, Line.
- Pictures are in `pictures/`.

## Drawing

| Feature | Letters | Seconds | Film | Reliable | Picture or remark |
|---|---|---|---|---|---|
| New sheet with scale and units | `F N` | 6.5 | 2 | care | choosing SI sets Paper to 10 mm |
| Grid and snap | `O G`, F6, F9 | 7.2 | 3 | yes | makes mouse clicks exact |
| Line | `D L` | 3.4; 5.7 by menu and mouse; 4.0 by icon | 3 | yes | |
| Box | `D B` | 3.0 | 3 | yes | |
| Circle | `D C P` | 3.0 | 3 | yes | 4 ways in the set-up window |
| Arc | `D A C` | 4.3 | 3 | yes | runs clockwise |
| Arc from numbers, arc on two lines | `D A A`, `D A T` | ~8 | 2 | yes | |
| Polygon | `D P P` | 3.3 | 3 | yes | |
| Bezier | `D E` | 4.0 | 4 | yes | |
| Joined line, 5 points | `D O P` | 7.0 | 3 | yes | `c` closes |
| Spline | `D O S S` | ~7 | 4 | yes | |
| Freehand | `D O S F` | ~6 | 3 | care | lift the pen before Esc |
| Tape (double line for walls) | `D O S T` | ~12 with set-up | 5 | yes | with a hatch it makes the walls of a plan |
| Curve from formulas | `D R` | ~15 | 5 | yes | petal flower |
| Text of 10 letters | `D T P` | 4.9 | 3 | yes | |
| Text set-up | `D T S` | ~5 | 2 | yes | |
| Second, fillable font | `F I F S` | 6 | 3 | care | needed again after every Load |

## Changing

| Feature | Letters | Seconds | Film | Reliable | Picture or remark |
|---|---|---|---|---|---|
| Copy | `E C` | 6.8 | 3 | yes | goes on until Esc |
| Move | `E M` | 6.0 | 3 | yes | |
| Rotate | `E R` | 9.5 | 4 | yes | |
| Scale | `E S` | ~8 | 3 | yes | |
| Erase | `E E` | 4.0 | 2 | yes | asks first |
| Undo | Shift-F1 | 0.3 | 3 | care | many steps back; not an import |
| Array, circular | `E A`, C | 9.6 | 5 | yes | array-circular-volume |
| Array, volume | `E A`, V | ~10 | 5 | yes | a profile turned into a vase of wires, array-circular-volume |
| Array, path | `E A`, P | ~12 | 5 | care | Esc at the last question still copies |
| Array, linear | `E A`, L | ~10 | 4 | yes | |
| Mirror | `E I` | ~7 | 4 | care | Esc in the window still flips |
| Trim, extend, break, offset | `E T` `E X` `E B` `E O` | ~6 each | 3 | care | trim can leave a stub |
| Fillet, chamfer, corner | `A C` | ~7 | 4 | yes | |
| Warp | `A W` | ~10 | 5 | yes | bends a shape inside an envelope |
| Rubber (stretch) | `A R` | ~7 | 4 | care | explode boxes first |
| Tween | `A N` | ~9 | 3 | care | circle to square twists |
| Change text, style, fill, hatch | `A T` `A S` `A F` `A H` | ~8 | 3 | care | the order of steps differs |
| Move to another layer | `A L` | 8.7 | 4 | yes | flowers turned red |
| Edit points of a joined line | `A O` | ~8 | 2 | care | Double spoils closed boxes |
| Change units of a dimension | `A U` | ~6 | 2 | yes | |
| Align | `A A` | ~8 | 2 | care | the letter O is not OK |

## Looks

| Feature | Letters | Seconds | Film | Reliable | Picture or remark |
|---|---|---|---|---|---|
| Fill patterns, about 45 | `O F` | 10.4 | 5 | care | the letter S closes the window |
| Hatches, 13 | `O H` | ~9 | 4 | yes | |
| Line styles, 14 | `O S` | 9.3 | 3 | yes | |
| Line thickness | `O S` | ~5 | 3 | care | thick boxes and wide circles can hang three exports |
| Change layer | LAYER button | 4.1 | 2 | yes | |
| Name and colour a layer | LAYER button | 9 each | 2 | yes | 7 layers took 65 seconds |
| Marks off, clean picture | `O T M` | ~4 | 4 | yes | practice-shed |
| Zoom to a window | `I W` | 3.3 | 5 | yes | |
| Zoom all | `I A` | 0.9 | 4 | yes | |
| Named views | `I S`, `I V` | ~10 | 2 | yes | |
| Isometric cross, straight lines only | F7, F8 | ~2 | 4 | yes | |

## Symbols, sizes, macros

| Feature | Letters | Seconds | Film | Reliable | Picture or remark |
|---|---|---|---|---|---|
| Make a symbol | `S M` | 9.8 | 4 | yes | |
| Place a symbol, scaled and turned | `S U` | 8 each | 5 | yes | window-symbol-use |
| Animate symbols | `S A` | ~15 | 4 | care | black and white screen only |
| Dimension | `M D P` | 3.7; about 7 with the set-up shared out | 5 | yes | |
| Boundary: sizes a box by itself | `M B` | ~5 | 5 | yes | |
| Radius, diameter | `M R`, `M I` | ~7 | 3 | yes | |
| Angle | `M A` | ~6 | 3 | **no** | leaves a broken line that hides the drawing |
| Leader | `L F` and others | ~5 | 4 | yes | |
| Balloon | `L B` | ~7 | 3 | **no** | not saved |
| Query object | `M Q O` | ~5 | 4 | yes | query-object |
| Macro | `O M`, Alt-A | ~12 | 5 | yes | |
| Calculator | F3 | ~6 | 3 | yes | |

## Files

| Feature | Letters | Seconds | Film | Reliable | Picture or remark |
|---|---|---|---|---|---|
| Save | `F S` | 4.5 first, 3.1 again | 2 | yes | |
| Load | `F L` | ~5 | 2 | care | throws away unsaved work |
| Lotus PIC, WordPerfect WPG | `F X P`, `F X W` | ~5 | 1 | care | PIC can hang on thick boxes and wide circles. WPG comes back in without circles |
| VALUE, SYM, BSAVE, part DCH | `F X` | ~5 | 1 | yes | |
| PCX | `F X C` | ~5 | 1 | **no** | saves the wrong part of the screen in DOSBox-X |
| HPGL plot | `F P` | 48 for a full sheet | 1 | care | click the name field; thick boxes can hang it |
| PostScript | `F P` | 27 for a full sheet | 1 | care | boxes with a thick or no outline can hang it |
| Epson printer | `F P` | ~5 | 1 | **no** | 15 dots on a metric sheet |
| Import PIC, WPG, HPGL, VALUE, ASCII, SYM, DCH | `F I` | ~6 | 2 | care | WPG comes in tiny |
| Import a two-colour PCX as an object | `F I X` | ~8 | 4 | care | 16 colours give garbage |

## Only read or only opened

Set-up of Colors, Output and Serial; OShell; Symbol Delete, Reset and Font; Attach to middle, tangent, reference point and closest; the start switches such as `/ES`; the 50 printers other than HP7470, Postscript and Epson FX80; using files in WordPerfect.
