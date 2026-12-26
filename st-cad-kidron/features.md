# ST CAD 1.2 by Yaron Kidron: feature table

- Film is how good it looks, from 1 (skip) to 5 (a highlight). That is our opinion.
- Reliable: yes = worked each time. Care = works, with the trap named.

| Feature | Command | Film | Reliable | Remark |
|---|---|---|---|---|
| Line | LINE | 3 | yes | left click, right click, nothing shown in between |
| Line on from the last | KLINE | 3 | yes | starts at 0,0 if there was none |
| Rectangle | FRAME | 3 | yes | |
| Circle, oval, arc | CIRCLE, OVAL, ARC | 2 | no | wrong size after REDRAW, UNDO, LOAD. Can crash |
| Angles of an arc | SET ARC | 1 | care | one setting for all arcs, not saved |
| Point | POINT | 1 | no | gone after REDRAW |
| Text | TEXT | 2 | care | 10 characters. Texts in a row can land wrong |
| Text styles | TEXT STYLE | 2 | care | not saved |
| Line styles | LINE STYLE | 2 | care | not saved |
| Fill, 37 patterns | PAINT ON, PAINT STYLE | 4 | care | not saved, and one for the whole drawing after REDRAW |
| Drawing mode | MODE | 1 | care | not saved |
| Freehand, eraser | FREE, ERASE, BRUSH, EBRASH | 2 | no | only on the screen |
| Grid | GRID, SET GRID | 3 | yes | no snap |
| Read positions | LOOK | 1 | yes | |
| Draw again | REDRAW | 3 | care | see round shapes and styles |
| "Layers" | CLEAR, REDRAW | 2 | yes | not real layers, nothing in the file |
| Take back | UNDO | 2 | care | the last one stays on the screen until the next object |
| Start again | RESET | 1 | care | the old first object comes back with REDRAW |
| Repeat | `\`, `!` | 2 | yes | |
| Save, load | SAVE, LOAD | 2 | care | wrong name ends the program. 800 objects at most |
| Memory, credits, leave | MEMORY, CREDITS, QUIT | 1 | yes | leaves without asking |
