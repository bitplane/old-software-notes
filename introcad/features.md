# IntroCAD 2.0: feature table

- Film is how good it looks, from 1 (skip) to 5 (a highlight). This is our judgement.
- Seconds are at hand speed, from the practice piece. "~" is worked out from the number of clicks.
- Works: yes = did its job each time, care = works, and the trap is in the last column.
- Most were tried a few times. It isn't a long test.

| Feature | Menu | Seconds | Film | Works | Remark |
|---|---|---|---|---|---|
| Line, joined-up lines | Draw | 7 to 10 | 4 | yes | double click ends it, right click drops all of it |
| FreeHand | Draw | ~6 | 3 | care | few points, go slowly |
| Box | Draw | 5 | 3 | yes | |
| Circle | Draw | 5 | 4 | yes | looks flat unless the picture is stretched |
| Arc | Draw | ~6 | 4 | yes | follows the pointer round |
| Measure | Draw | ~5 | 1 | care | its window can't be read |
| Clone | Draw | 6 | 5 | care | with lines on top of each other, answer no until the right one lights up |
| TextSize | Draw | ~4 | 3 | yes | a box round one letter |
| Text | Draw > Cursor, then type | 5 | 3 | care | Backspace doesn't delete. A hundredth of an inch off the grid |
| Erase | Edit | ~4 | 3 | yes | Y ? N |
| Size: Free, No Distort | Edit | ~6 | 4 | yes | |
| Move | Edit | 6 | 4 | yes | |
| Rotate 90 | Edit | 4 | 4 | yes | about the middle, anticlockwise |
| Rotate Variable | Edit | ~6 | 5 | yes | turns with the pointer |
| Point | Edit | ~6 | 4 | yes | |
| Color, SetLType | Edit | ~6 | 3 | yes | |
| Snap: Naively, No Distort | Edit | ~4 | 2 | yes | |
| 16 colours | Colors | 2 | 4 | yes | the first is invisible, the last keeps changing |
| Modify Colors | Colors | ~10 | 4 | yes | sliders. Copy, Exch, Sprd, Undo, Reset and Find were not tried |
| Save Colors | Colors | 2 | 1 | yes | writes to the program's disk. Only seen as a changed disk |
| 7 line types, Thick | LineType | 2 | 4 | care | circles in long dashes look solid on the screen. Thick isn't plotted |
| Group, UnGroup | Part | 5 | 4 | yes | one level only |
| Part Save, Save As | Part | ~14 | 4 | yes | Save itself wasn't tried |
| Part Open | Part | ~12 | 4 | care | misses the grid by 0.01 |
| ReDraw Now, Auto | Options | 2 | 1 | care | Auto redraws after Erase, but not after Move |
| Zoom | Options | 6 | 4 | yes | in only |
| FullPict | Options | 2 | 3 | care | the rulers cover its edge |
| Slide | Options | ~5 | 2 | yes | |
| Rulers, TitleBar | Options, Project | 2 | 2 | yes | more room without them |
| Grids: plain, two projections, two isometric | Options | 2 | 5 | care | the isometric ones switch the rulers off |
| GridMesh | Options | 2 | 3 | care | the view shrinks a little each time |
| CrossHair | Options | 2 | 4 | yes | |
| Snap to Grid | Options | 2 | 4 | yes | |
| Snap to Drawing | Options | 2 | 3 | yes | |
| ShowXY | Options | 2 | 4 | yes | position, distance, length, angle |
| ShowMem, ShowTool, MouseSpeed | Options | 2 | 1 | | not tried |
| New, Open, Save As | Project | 12 to 15 | 3 | yes | Save itself wasn't tried |
| -->ADraw | Project | 12 | 1 | care | suggests the drawing's own name |
| Plot | Project | ~20 | 2 | care | no thick lines |
| Print | Project | ~20 | 3 | yes | tried to a file, in black and in colour |
| About, Quit | Project | 2 | 1 | care | windows can't be read. Quit was answered with No |
| icad_2_txt, txt_2_icad | shell | | 1 | care | lose the thickness |
| MultiPlot, ThreeDPlot, dat_2_bin | shell | | | | not tried. They draw graphs and surfaces from numbers, and can be turned into drawings [read only] |

## It doesn't have

Undo, layers, dimensions, hatching, filling, trimming, fillets, mirroring, ellipses, smooth curves, typed positions, zooming out, 3D.
