# PC-Draft-CAD 3.06g: feature table

- Seconds is film time at normal hand speed, from the first move to the result. The program answers at once. A plain number was measured in the practice pieces; "~" is worked out from the number of steps.
- Film is how good it looks, from 1 (skip) to 5 (a highlight).
- Reliable: yes = worked every time; care = works, with the trap named; no = did not do its job here.
- Most things were tried two to ten times, some only once. It is not a long test.
- "Menu" is the function key and the letter; "Key" is the single key.

## Tried

| Feature | Menu | Key | Seconds | Film | Reliable | Remark |
|---|---|---|---|---|---|---|
| Line | F2 L | L | 3 | 3 | yes | |
| Joined-up line | F2 M | M | ~1 a point | 3 | yes | loses its points in CAVE |
| Box | F2 B | B | 2.9 | 3 | yes | |
| Circle | F2 C | C | 2.5 | 3 | yes | |
| Circle through 3 points | F2 I | I | ~5 | 3 | yes | |
| Arc | F2 A, F2 R | A, Alt-A | 3 | 3 | yes | centre first |
| Ellipse | F2 E | E | ~3 | 3 | yes | shows as a box while pulled |
| Bent curve | F2 V | Y | ~5 | 4 | yes | follows the third point as it moves |
| Smooth curve | F2 S | Ctrl-V | ~1 a point | 4 | care | stops short of the last point; 3 points show nothing |
| Double line with neat corners | F2 X | Alt-L | 4.1 | 5 | yes | walls join by themselves with the right end numbers |
| Parallel line | F2 P | | ~2 | 2 | yes | |
| Text | F2 T | T | 4.5 | 3 | yes | any angle |
| Dimension | F2 D | D | 6.2 | 4 | yes | writes the figure itself |
| Pattern fill | F2 F | Alt-F | ~6 | 5 | care | any object can be the pattern; the list has a nameless first line |
| Line styles, 7 | F6 L | | ~3 | 2 | care | circles and arcs look solid on the screen |
| Line widths | F6 W | | ~3 | 3 | yes | |
| New object | F3 N | N | ~2 | 2 | yes | |
| Copy an object | F3 C | | 1.6 | 5 | yes | very quick |
| Copy and turn | F3 C, F3 R | | 3.1 | 5 | yes | one step of a rosette |
| Size, stretch, mirror | F3 S, T, X, Y | | ~3 | 4 | yes | stretch and mirror change all copies |
| Clone, move, erase, pick, origin | F3 L, M, E, P, O | | ~3 | 2 | yes | |
| Group | F3 G | | ~5 | 3 | yes | |
| Database window | F3 D | | ~8 | 4 | yes | shows and changes every number |
| Library, load and add | F4 O L, F3 A | | ~8 | 4 | yes | comes with doors, baths, sinks |
| Layers | | Alt-N, Alt-Y | ~4 | 3 | yes | on and off only in the database window |
| Move an end, move, cut, meet | F7 O, J, V, X | O, J, V, X | ~3 | 4 | yes | two lines made to meet looks best |
| Delete, bring back | F7 D, S | U, Alt-U | 1 | 3 | yes | |
| Quick move | | Q | 6 | 1 | care | clear each field, and Enter in each |
| Grid and snap | F6 G, F6 S | | ~4 | 3 | care | doesn't hold dimension points or object origins, but Alt-S puts the cursor on the grid once, also while a dimension is being pulled |
| Shift for level and upright | | Shift | 0 | 2 | yes | |
| Zoom, pan, all, 10 views | F5 | W, Z, P, Shift-F1.. | ~3 | 3 | care | the zoom number works the opposite way to the manual |
| Full-screen cross | | K | 1 | 2 | yes | |
| Area | | Alt-X | ~1 a point | 3 | yes | always in square feet |
| Units | F6 U | | ~4 | 3 | yes | all dimensions change at once |
| Colours | F6 C | Alt-R | ~5 | 4 | yes | Alt-R gives a dark blue sheet |
| Fonts, 5 | F4 F L | | ~5 | 5 | care | all the text changes at the next redraw; a wrong name can hang the program |
| Record and play keys | F4 M | | ~10 | 5 | yes | plays in a moment |
| Save, load | F4 D | | ~5 | 1 | yes | type the ending |
| CAVE text file | F4 C | | ~5 | 1 | care | loses joined lines and smooth curves |
| WPG | F8, `WPG--DRV.EXE` | | ~12 | 1 | yes | |
| HPGL | F8, `HPGL-DRV.EXE` | | ~12 | 1 | yes | prints only the view |
| LaserJet, dot matrix | F8 | | ~12 | 1 | yes | |
| Paper edge | F8 O P | | ~3 | 2 | yes | |
| Cost report | F8 C | | ~3 | 4 | yes | counts copies and adds up prices |
| Help | F1 | | ~2 | 2 | yes | |

## Not tried

| Feature | Why |
|---|---|
| GEM Draw export, DXF and WPG import, database print-out | only in the registered version |
| Messages and pauses in macros | read about only |
| Sideways printing, paper sizes, print modes | the choices were seen, not used |
| Saving a font (F4 F S) | |
| Suspend key S, element before (Alt-G) | |
| Very large drawings | the largest one tried was the program's own house, 6 KB |
| CGA, Hercules, Super VGA | only plain VGA was used |
