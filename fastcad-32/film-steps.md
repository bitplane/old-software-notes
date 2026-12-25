# Steps

The film is 4:39 long and has one take, of 299 seconds. Every command and click is in the table, at the speed of a hand, from an empty drawing. Positions are feet from the southwest corner of the fence, see `film-picture.md`. Quoted text is typed and ended with Return. "Seen at" is the time in the finished film.

In `tools/film`, `geo.py` has the numbers, `mkplan.py` writes the steps, `film.py` does them, and `timeline.py` says which part of the recording is seen with which sentence.

## Before the film

- Start the program fresh, close the notice, hide the symbol catalogue and the scroll bars (`TOOLS`). Both are back on now.
- `EMPTY3.FCW` is the emptied base with four settings of our own: units in feet, cream background (`BKGND 19`), line style Rail (94 percent line, 6 percent gap, 8 feet), and dimensions with 2.4-foot text, 1.6-foot arrows, no decimals and " ft".
- The title bar shows a file path. The picture is cropped below it, and saving isn't seen.

## Where each line is

| Line | At | Line | At | Line | At |
|---|---|---|---|---|---|
| a1 | 0:00.8 | c3 | 1:38.2 | e2 | 3:14.6 |
| a2 | 0:12.2 | c4 | 1:48.3 | e3 | 3:30.1 |
| b1 | 0:18.2 | d1 | 2:00.6 | e4 | 3:41.0 |
| b2 | 0:26.5 | d2 | 2:10.2 | f1 | 3:47.4 |
| b3 | 0:37.2 | d3 | 2:20.9 | f2 | 4:01.5 |
| b4 | 0:48.5 | d4 | 2:31.7 | f3 | 4:12.4 |
| b5 | 0:57.8 | d5 | 2:43.2 | f4 | 4:22.7 |
| c1 | 1:11.2 | d6 | 2:53.1 |  |  |
| c2 | 1:27.1 | e1 | 3:03.3 |  |  |

## The take

| Step | Second of the take | Seconds | Seen at | What |
|---|---|---|---|---|
| units | 2 | 4.5 | 0:18.2 | `UNITS`, press Units at 270,23 |
| grass | 6 | 3.7 | 0:21.3 | `FSTYLE Solid`, `COLOR 82`, `BOX`, `0,0`, `96,72` |
| bank | 10 | 7.4 | 0:28.7 | `COLOR 75`, `SPLINE`, click 45,79, click 35,72, click 24,66, click 23,55, click 13,51, click 8,44, click -10,42, Return |
| other | 17 | 3.8 | 0:33.9 | `OFFSET`, `5`, click 17.6,53, click 20,46, Return, Esc |
| flood | 21 | 5.8 | 0:37.2 | `FSTYLE Solid`, `MPOLY2`, click 36.57,73.26, click 39.45,69.17, Return, pointer to 80,20 |
| unflood | 27 | 1.8 | 0:48.5 | Ctrl+Z, `REDRAW` |
| ends | 29 | 6.7 | 0:51.5 | `LINE`, `EPT` click 44.33,78.53, `EPT` click 47.2,74.44, Return, `LINE`, `EPT` click -9.1,42.1, `EPT` click -8.55,37.13, Return |
| water | 35 | 5.0 | 0:55.5 | `MPOLY2`, click 36.57,73.26, click 39.45,69.17, click 46.43,76.95, click -9.72,39.52, Return |
| fence | 40 | 7.1 | 0:57.8 | `COLOR 40`, `LWIDTH .7`, `LSTYLE Rail`, `PATH`, `0,18`, `0,0`, `96,0`, `96,72`, `0,72`, `0,30`, Return |
| gate | 47 | 9.9 | 1:06.7 | `LSTYLE Solid`, `LWIDTH .5`, `LINE`, `0,30`, `12,30`, Return, `LWIDTH 0`, `FSTYLE Hollow`, `COLOR 45`, `ARCS`, `0,30`, `0,18`, `12,30`, Esc |
| closer | 57 | 2.3 | 1:11.2 | `ZWIN`, `48,24`, `72,48` |
| crown | 60 | 17.0 | 1:13.6 | `FSTYLE Hollow`, `COLOR 100`, `SPOLY`, click 65.6,36, click 67.4,38.7, click 64.3,39.6, click 64,42.8, click 61,41.5, click 58.6,43.8, click 57.2,40.8, click 53.9,41.1, click 54.7,37.9, click 52.1,36, click 54.7,34.1, click 53.9,30.9, click 57.2,31.2, click 58.6,28.2, click 61,30.5, click 64,29.2, click 64.3,32.4, click 67.4,33.3, Return |
| apples | 77 | 8.0 | 1:27.1 | `CIRR`, `1`, click 64.3,36.8, click 62.2,40.1, click 58.1,40.2, click 55.6,36.6, click 57.4,32.6, click 61.7,31.9, click 60,36.3, Return, Esc |
| holes | 85 | 9.3 | 1:30.8 | `FSTYLE Solid`, `MPOLY2`, click 66.6,37.79, click 65.01,37.51, click 62.91,40.81, click 58.81,40.91, click 56.31,37.31, click 58.11,33.31, click 62.41,32.61, click 60.71,37.01, Return |
| disk | 94 | 4.0 | 1:41.2 | `COLOR 31`, `CIRR`, `5.9`, click 60,36, Return, Esc |
| front | 98 | 3.4 | 1:46.7 | `FRONT`, click 66.6,37.79, Return, `REDRAW` |
| ask | 101 | 7.0 | 1:48.3 | `TSPECH 2.6`, `TSPECS 16`, `TSPECJ 1`, `ATTRIBM`, `KIND`, `Which kind?`, `none`, `60,26.4` |
| symbol | 108 | 10.8 | 1:54.8 | `SELBYD`, `DEFSYM`, `APPLE`, `60,36`, press Select at 118,42, click 50,25.2, click 70,46, press Select at 52,82, `REDRAW` |
| back | 119 | 3.1 | 2:00.6 | `SELBYE`, `ZWIN`, `-10,-16`, `124,80` |
| grid | 122 | 11.0 | 2:12.4 | `EGRID`, Edit Rect, 135,72: 1, Edit Rect, 120,98: 18, Edit Rect, 120,124: 24, Edit Rect, 85,166: 12,12, press Edit Rect at 209,23, `GRIDON`, screen 1158,893 |
| plant-Golden | 133 | 17.4 | 2:20.9 | `COLOR 135`, `SYMBOL`, `APPLE`, `1`, `1`, `0`, click 12,12, `Golden`, click 48,12, `Golden`, click 48,36, `Golden`, click 84,36, `Golden`, click 84,60, `Golden`, Return, Esc, pointer to 118,-12 |
| plant-Red | 151 | 14.2 | 2:31.7 | `COLOR 170`, `SYMBOL`, `APPLE`, `1`, `1`, `0`, click 30,12, `Red`, click 84,12, `Red`, click 66,36, `Red`, click 48,60, `Red`, Return, Esc, pointer to 118,-12 |
| plant-Winesap | 165 | 12.4 | 2:43.2 | `COLOR 218`, `SYMBOL`, `APPLE`, `1`, `1`, `0`, click 66,12, `Winesap`, click 30,36, `Winesap`, click 66,60, `Winesap`, Return, Esc, pointer to 118,-12 |
| snapoff | 177 | 1.7 | not seen | screen 1158,893, `GRIDOFF` |
| spots | 179 | 6.7 | 2:53.1 | pointer to 12,36, pointer to 12,60, pointer to 30,60, pointer to 118,-12 |
| sizes | 186 | 11.4 | 3:05.0 | `COLOR 17`, `FSTYLE Solid`, `DIMH`, `0,0`, `96,0`, click 48,-11, Esc, `DIMH`, `0,0`, `12,0`, click 6,-5, Esc, `DIMH`, `12,0`, `30,0`, click 21,-5, Esc |
| save1 | 197 | 5.5 | 3:14.6 | pointer to 118,-12, `SAVEASM`, `BEFORE.FCW` |
| stretch | 203 | 16.0 | 3:16.8 | `STRETCH`, click 0,24, click 96,48, click 80,-11, Return, `REDRAW`, click 93,-14, pointer to 100,79, click 100,79, `96,0`, `114,0`, `REDRAW` |
| save2 | 219 | 5.7 | 3:30.1 | pointer to 118,-12, `SAVEASM`, `AFTER.FCW` |
| snapon | 224 | 1.7 | not seen | `GRIDON`, screen 1158,893 |
| add-Golden | 226 | 7.9 | 3:32.1 | `COLOR 135`, `SYMBOL`, `APPLE`, `1`, `1`, `0`, click 102,12, `Golden`, Return, Esc, pointer to 118,-12 |
| add-Red | 234 | 8.2 | 3:33.5 | `COLOR 170`, `SYMBOL`, `APPLE`, `1`, `1`, `0`, click 102,60, `Red`, Return, Esc, pointer to 118,-12 |
| add-Winesap | 242 | 8.1 | 3:34.8 | `COLOR 218`, `SYMBOL`, `APPLE`, `1`, `1`, `0`, click 102,36, `Winesap`, Return, Esc, pointer to 118,-12 |
| snapoff2 | 250 | 2.4 | not seen | screen 1158,893, `GRIDOFF` |
| sizes2 | 253 | 7.0 | 3:41.0 | `COLOR 17`, `DIMV`, `114,0`, `114,12`, click 119,6, Esc, `DIMV`, `114,12`, `114,36`, click 119,24, Esc |
| list | 260 | 5.0 | 3:49.9 | `EXTRACT`, pointer to 60,-14 |
| unlist | 265 | 2.4 | not seen | screen 257,141 |
| key | 267 | 20.3 | 4:12.4 | `TSPECS 0`, `TSPECF`, `Arial`, `TSPECH 2.6`, `TSPECJ 3`, `COLOR 135`, `CIRR`, `1.2`, `4,67.5`, Return, Esc, `TEXTM`, `6 Golden`, `6.5,67.5`, Esc, `COLOR 170`, `CIRR`, `1.2`, `4,63.5`, Return, Esc, `TEXTM`, `5 Red`, `6.5,63.5`, Esc, `COLOR 218`, `CIRR`, `1.2`, `4,59.5`, Return, Esc, `TEXTM`, `4 Winesap`, `6.5,59.5`, Esc |
| title | 287 | 9.4 | 4:19.8 | `COLOR 17`, `TSPECH 3.4`, `TSPECJ 5`, `TEXTM`, `School orchard, 15 apple trees`, `114,76`, Esc, pointer to 118,-14 |
| save | 297 | 3.0 | not seen | `SAVEASM`, `ORCHARD.FCW` |

## What the film leaves out

- `f1` to `f2` hold on one picture, the list beside the drawing, while the trees are counted.
- `d4`, `d5` and `d6` hold on the whole plot up close while the neighbors are named.
- `e3` shows only the places and the names of the last three trees, not the retyping of `SYMBOL`.
- `f3` shows the start of the first row of the count and most of the third.
- `c1` and `c2` skip or speed up some clicks.

## Watch out

- `MPOLY2` needs `FSTYLE Solid`, or it stays an outline.
- `DEFSYM` takes the pieces off the sheet. Don't erase afterwards.
- Color 31 takes the color of the thing drawn before it. The blank has to be in color 31 too, because it's drawn first in the symbol. With a black blank, all the apples came out black.
- After `FRONT`, `REDRAW` is needed, or the disk keeps the green of the crown.
- `STRETCH` with everything picked (`SELBYA`) turns the whole sheet pale while it waits for the window. So only the grass, the fence and the long size are picked, at three spots where nothing else is near. After `REDRAW` the trees are there again, and the window can be drawn with them in sight. It takes one more `REDRAW` at the end.
- Load with the title bar clicked, or the keys go nowhere.
- The list of `EXTRACT` was put into the empty corner in the same session, before the recording. It forgets its place when the program ends.
- The question of a symbol comes in a box in the middle of the screen, not in the command line.

## Checks by geo.py

```
crown reaches 7.05 ft from the trunk
width 96 = 12 + 4 x 18 + 12 | 114 = 12 + 5 x 18 + 12 | depth 72 = 12 + 2 x 24 + 12
upper bank at the fence: [(34.8, 72.2), (0.1, 43.3)]
lower bank at the fence: [(44.1, 72.3), (0.2, 38.3)]
(12, 36) to the water 5.6 LOST 
(12, 60) to the water 9.0 LOST 
(30, 36) to the water 15.9 kept 
(30, 60) to the water 1.3 LOST 
(48, 60) to the water 12.4 kept 
first Counter({'Golden': 5, 'Red': 4, 'Winesap': 3}) all Counter({'Golden': 6, 'Red': 5, 'Winesap': 4}) 15
before (12, 12) Golden beside: ['Red'] 
before (30, 12) Red beside: ['Golden', 'Winesap'] 
before (48, 12) Golden beside: ['Golden', 'Red', 'Winesap'] 
before (66, 12) Winesap beside: ['Golden', 'Red'] 
before (84, 12) Red beside: ['Golden', 'Winesap'] 
before (30, 36) Winesap beside: ['Golden', 'Red'] 
before (48, 36) Golden beside: ['Golden', 'Red', 'Winesap'] 
before (66, 36) Red beside: ['Golden', 'Winesap'] 
before (84, 36) Golden beside: ['Golden', 'Red'] 
before (48, 60) Red beside: ['Golden', 'Winesap'] 
before (66, 60) Winesap beside: ['Golden', 'Red'] 
before (84, 60) Golden beside: ['Golden', 'Winesap'] diagonal ok
after (12, 12) Golden beside: ['Red'] 
after (30, 12) Red beside: ['Golden', 'Winesap'] 
after (48, 12) Golden beside: ['Golden', 'Red', 'Winesap'] 
after (66, 12) Winesap beside: ['Golden', 'Red'] 
after (84, 12) Red beside: ['Golden', 'Winesap'] 
after (30, 36) Winesap beside: ['Golden', 'Red'] 
after (48, 36) Golden beside: ['Golden', 'Red', 'Winesap'] 
after (66, 36) Red beside: ['Golden', 'Winesap'] 
after (84, 36) Golden beside: ['Golden', 'Red', 'Winesap'] 
after (48, 60) Red beside: ['Golden', 'Winesap'] 
after (66, 60) Winesap beside: ['Golden', 'Red'] 
after (84, 60) Golden beside: ['Golden', 'Red', 'Winesap'] 
after (102, 12) Golden beside: ['Red', 'Winesap'] 
after (102, 36) Winesap beside: ['Golden', 'Red'] 
after (102, 60) Red beside: ['Golden', 'Winesap'] 
```
