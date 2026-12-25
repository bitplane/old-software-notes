# Steps

The times are from the finished film, 5:08, and are where the words start. `tools/film/take.py` does all of it, one function for each line, in two takes: the flat drawing from an empty job, 4 minutes at the machine, and the one in space, 45 seconds. "Cut" is work that the film leaves out. The editor is `vi`, and each edit starts with `gg`, because `vi` remembers where it was.

| Line | At | What happens |
|---|---|---|
| a1, a2 | 0:00 | the finished shelves, then closer |
| a3 | 0:19 | an empty drawing. The pointer runs down the menu and the buttons |
| b1 | 0:31 | create, line, 2 positions, absolute: -6,75 to 34,75 |
| b2 | 0:41 | 0,0 to 28,0 and 0,0.75 to 28,0.75. Right click, Auto |
| c1, c2 | 0:51 | the MBS button. The three lines are marked, then the last one |
| d1 | 1:09 | still |
| d2 | 1:15 | `i` and `y` are declared, lines 2 and 3 go, the loop is typed |
| d3, d4 | 1:23 | still, with the loop marked, then the line for `y` |
| d5 | 1:46 | `:wq`, then Auto. 14 boards, 7 of them above the beam |
| e1 | 1:56 | the condition is typed. Still on the screen after the words |
| e2 | 2:04 | `:wq`, Auto. 7 boards |
| f1 | 2:12 | variation, active module, parameters, create: `rows`, "Shelves of beans", integer, 3 |
| f2 | 2:24 | 11.5 for the first rows, 6 after them |
| f3 | 2:37 | `:wq`. Room for 3 rows of beans and 6 of jam |
| f4 | 2:41 | two of the six lines for the sides are typed after the loop. Cut: the other four and `top` |
| g1 | 2:48 | attributes, dimension, decimals 2. Cut: figures 2, arrows 1, text 2, pen 4 |
| g2 | 2:56 | create, dimension, linear, vertical, each point with "end": 71.25 |
| g3 | 3:05 | 3.75 under the beam, Auto, the word Beam. Cut: 10.75, 5.25 and 28.00 |
| h1 | 3:13 | still |
| h2 | 3:21 | variation, active module, parameters, edit, `rows`, 5. The drawing waits. Then Run |
| h3 | 3:30 | still: 70.25 and 4.75 |
| h4 | 3:42 | the same with 4, and Run: 70.75 and 4.25 |
| h5 | 3:47 | still. Then save all, exit |
| i1 | 3:53 | the second drawing, seen from the corner |
| i2 | 4:06 | Shade |
| i3 | 4:15 | parameters, edit, `small`, 5.5 |
| i4 | 4:25 | Run and Shade: three shelves of jam. Then 4 again, Run and Shade |
| j1-j3 | 4:37 | both drawings side by side on white |
| end | 5:03 | the card |

Run is shown at its true speed each time, from the click until the new drawing stands. Other work is sped up under the words.

## For the next one

- An input box opens on top of the menu. The driver moves it below at once, and the film leaves out the moment before.
- Shade needs a display of 256 colours. `ffmpeg` can grab that as colour numbers, one byte for a dot, and the colour table is read beside it.
- The editor's bottom line shows a path when it opens and when it saves. `stills.py` blanks it then, and the editor's title is out of the picture.
- Closing the editor and shading make the screen flash. `cut.py` holds a picture for longer where a place would change too often.
