# PD CADD workshop notes

These notes record the initial fixture run. The [expanded guide](../guide.md) and [guide verification](guide-verification.md) document the later command tests.

## Start and input

Use the private setup instructions. Start with the mouse inside the drawing area. The screen shows the command and its prompts at the lower left. The middle status box shows line type, layer, double-line spacing, text usage, current drawing name and other settings. At the top, moving to a menu highlights it. A click opens its list.

For DOSBox-X automation the mouse button needs a short hold. A press and release in the same burst often disappeared. In the tested 640 × 480 view, after motion the drawing cursor's Y position was roughly 0.85 times the X11 pointer's Y position. Treat that as a local input observation, and read the CAD cursor before clicking. Keyboard entry worked reliably once the CAD pointer was out of the menu bar. If the mouse starts at the top left, move it twice within the drawing area before sending commands.

The tools are relative to the work folder. `fixtures.py` creates original text instructions under `dos/PDC`, and `input.sh` sends keys and held mouse clicks to the chosen display. Start after writing the DI inputs. The DOSBox-X directory cache missed a file written after launch. The `m:` action moves the pointer, `p:` presses a mouse button, `k:` sends key names, `t:` types a string and presses Enter, and `s:` captures the window.

## Known-coordinate and interactive work

Start fresh or type `ED` and answer `Y`. For a DI fixture type `DI`, its name with the extension, `ZA` and `DS`. Choose a new DOS basename at the save prompt. For the layer pair use `LS` before `DI`. Use `DU` before loading `MM.DI`. `DP` changes precision, and `ZA` fits the drawing without changing file coordinates. Only one document is open at once.

The stepped plate `TAB` was the practice piece and the starting drawing for mouse tests. Its outline and holes give enough reference points for a dimension, a curved cutout or a second fitting. Numeric entry makes it easy to get lengths exactly. Freehand placement is quick once zoomed, but right snap can pick an unexpected endpoint. The first attempt to dimension two hole centres picked perimeter points 93 inches apart. The resulting dimension was retained as `DIM` with the actual measured points recorded.

In a separate practice pass, `RE` added an 18 by 11 rectangle with a clicked first corner and a typed offset. `BC` selected it with a window and took one corner as its reference point. `BS` saved it as `STOP.BLK`. `BA 30` and `BP` placed a rotated copy into the plate drawing. The filename under `BP` could be typed. The rectangle and rotation fit easily in a single view.

## Files and failure modes

- `DL` opens a filename list. A typed basename and Enter load the drawing. `DS` saves a basename and appends `.DWG`. Use up to eight simple DOS characters.
- A first empty save displayed error 83. A zero-length entry appeared while the program showed the error. After exit it held a 64-byte header with zero lines and no tail tables.
- Plot (`PL`), DXF Out (`DF`), Read DXF (`RX`) and Save TXT (`ST`) said “Removed for demo”. The earlier screening listed DXF commands on the menu. This run checked the commands themselves.
- In this run `LP` opened the file list. In the guide run it imported the original HP-GL outline in [the fixture index](../testdata/README.md#guide-exercises).
- In this run `DO` left white bars in the view and no file appeared in the drawing directory. The guide run located the coordinate output in `SCRIPT` and read it back in the DOS shell.
- A window containing only a circle was unsafe to export as a block. The program wrote a large file with an apparent capacity count, existing line records and long runs of zero records. The four-line block saved and loaded normally.

The successful fresh block test used the file under `C:\PDC\BLK`. Block Save had put it in `C:\PDC`. For the test the saved file was copied into the `BLK` subdirectory before starting DOSBox-X. `BL STOP`, `BP STOP`, a placement click and Escape placed the block. The program's fresh placement angle was zero.

The interactive tests started with `DL TAB` and `ZA`. The following are X11 pointer positions for the tested 640 × 480 setup. For measurements use the drawing's model coordinates in the fixture list.

| Fixture | Command and inputs |
| --- | --- |
| ARC | `AR`, left clicks (403,306), (451,306), (369,273), (449,306) |
| CURVE3 | `C3`, left clicks (235,312), (374,295), (280,234) |
| CURVE4 | `C4`, left clicks (235,312), (255,239), (331,348), (378,287) |
| DIM | `DX`, right clicks (116,174) and (330,174), left click (227,266) |
| DOUBLE | `TH 2` and `3`, `DD`, left click (208,285), type `24,0` and `0,10` |
| PREBLOCK | `RE`, left click (220,287), type `18,11` |
| STOP | `BC` on PREBLOCK, window with (203,204) and (327,310), reference (220,287), name `STOP`, then `BS STOP` |
| PLACED | `BA 30`, `BP STOP`, left click (451,337) |

After `QU`, answer whether to save if asked. If the next prompt offers Quit or Continue, press `Q` to exit.

All delivered drawing bytes were compared with the reopened copies. The reader consumes every byte of the successful saves. Only the unit label is stored as character codes in these DWGs. The two printable runs in TURN are byte sequences inside ordinary coordinate floats. The BLK file contains only numbers and line endings. The surviving program source is the original demo archive, and no current maker site or successor was located.
