# Start and drive Drafix 1.00 on Atari ST

## Tested emulator

`start.sh` launches the workshop copy of Hatari 2.6.1 with the shared EmuTOS 1.3 `etos1024k.img`. The guest is a 4 MB Atari ST with a monochrome 640×400 monitor. It mounts `WORK/st` as Atari drive C, initializes it from `USER_016.LZH` on first launch, and automatically launches `C:\DFX.PRG`. Files written in C appear in the host directory. The launcher uses a private Xvfb display and disables SDL fallbacks to a real desktop. Hatari's initial bus-error probe warnings and a warning about a missing `AUTO` directory were followed by a working editor.

From the workshop root, keep this command running in its own terminal or command session. Wait through the EmuTOS boot screen until the Drafix menubar appears.

```sh
notes="$PWD/programs/drafix-atari/new/notes"
work="~/work/drafix-atari"
"$notes/start.sh" "$work" :1560
```

The optional third argument is `DFX.PRG`, `DFXPORT.TOS`, `DFXSETUP.TOS`, or `desktop`. This lets the porting tool and separate setup utility run with the same C drive. `DFXPORT.TOS` was launched and exported a drawing through this method. In the GEM desktop, C contains the installed program and the original seven example DWGs. Start `DFX.PRG` from that folder so it can find `DFX.CNF` and the `DFXF*.FNT` fonts. `DFXINIT.BAT` in this archive contains DOS commands (`graftabl`, `halomsmi`) and is unnecessary for the Atari editor.

For a clean emulator exit, from another terminal run:

```sh
"$notes/drive.py" "$work" :1560 ctl 'hatari-shortcut quit'
```

`start.sh` waits for Hatari and then closes the Xvfb it started. Use the optional `WORK/hatari.pid` to identify this session's Hatari in the session that launched it. A stale X socket can remain after externally interrupting a command session. Use a free assigned display, or confirm the old display no longer responds to `xdpyinfo` before removing only that session's exact X lock and socket.

## Pointer, buttons and text

For GUI automation, `drive.py` converts a point in the 640×400 screenshot to relative guest motion, then checks the emulated pointer. In fullscreen SDL mode, absolute `xdotool mousemove` changes the host pointer without targeting the guest. The helper reads the cursor in the VDI mouse state of the specified EmuTOS build through Hatari's command FIFO. `--desktop` selects a different pointer variable for the GEM desktop. The Drafix cursor sometimes moves two pixels per input step, so target the middle of menu labels. Wait about 0.2 seconds after each menu click or longer for the file list and complete redraw. The file picker uses a question-mark pointer whose hotspot is below and right of its top-left pixel.

```sh
"$notes/drive.py" "$work" :1560 click 53 6
"$notes/drive.py" "$work" :1560 click 70 16
"$notes/drive.py" "$work" :1560 click 139 26
"$notes/drive.py" "$work" :1560 button 1
"$notes/drive.py" "$work" :1560 text START
"$notes/drive.py" "$work" :1560 key Return
"$notes/drive.py" "$work" :1560 shot "$work/after-save.png"
```

The vertical labels in the lower left report what the mouse buttons currently do. A left press anywhere accepts a `Save` or `Load` verification prompt. A right press cancels, or ends a connected line operation. At a prompt where the pointer is hidden use `button 1` or `button 3` without aiming at those labels. `Enter` submits a text field. For repeated keys use `DISPLAY=:1560 xdotool key --repeat 8 --delay 75 BackSpace` or call `drive.py ... key BackSpace` repeatedly.

## Verified round trip

1. A fresh Drafix session opened a blank 640×400 drawing with a grid and cross at the drawing origin.
2. `Draw > Line > Single` presented `Connected lines` and `Select grid coordinate`. Two picked points, followed by a right click, produced two connected lines. The first ran from the drawing's current reference point, the origin. The displayed coordinates at the final point were `x: 0.250"`, `y: -1.250"`. The DFXPORT export confirmed the endpoints (0, 0), (−4.750, 1.750) and (0.250, −1.250) inches.
3. `File > Drawing > Save` prompted `** VERIFY save drawing`. Left click accepted. At `Drawing file name -`, typing `START` and pressing Enter wrote host file `WORK/st/START.dwg`, 923 bytes.
4. Hatari was quit, then launched again as a new process. It opened a blank drawing. `File > Drawing > Load` prompted `Select file name - C:\*.dwg`. Press Enter to list all matching files or erase the existing mask and enter an exact name including `.DWG`. Typing on top of the default input appends characters. The exact name still produces a selection list. Click `START.DWG` in that list. When a drawing is already active, the editor first asks `** VERIFY load drawing. You have an active drawing`.
5. `START.DWG` loaded with the same two segments, grid and view. The archive-supplied `ATARI.DWG` was also opened during this test. The published drawing below was created from the blank drawing and contains no sample objects.

See [the reopened original drawing](../testdata/START.png), [the save verification](screens/file-save.png), [the save name prompt](screens/file-name.png), [the wildcard list](screens/reopen-list.png), and [the exact-name selection](screens/reopen-select.png).

## Driving notes added in the "finish" stage

- Press **both** mouse buttons for the third legend action (`xdotool mousedown 1 mousedown 3`, hold 0.3 s). The X middle button is Hatari's double-click, not a third button.
- While a point is being picked, set the raw pointer (`drive.py --desktop move`): raw = (140 + x/0.0875, 80 − y/0.0875) for drawing inches x, y at the default view; the dial shows the snapped value. The same works for picking items. In menus use the normal `move`.
- Before typing a file name send 30 BackSpace; Escape is not enough.
- Third-row menu x positions (y=26). ArcCir: 80 140 200 260 320 380 440. Line: 83 143 207 264 323 383 447. Shape: 84 140 203 260 320 383 440. Note: 84 145 204 260 320 380. Dimen: 84 135 183 235 288 339 391 447 495 547. Second row Draw (y=16): Note 128, ArcCir 190, Line 250, Shape 316, Dimen 432, Hatch 493.
- Pick lists (file, linetype): move with raw coordinates of about screen/2.5 (`drive.py --desktop move`), wait, then left-click. The VDI pointer read (0, 0) there, so a normal `move` failed.
- When sending digits with `xdotool key`, send one key per digit: `key 90` is read as a keycode, not as "90".
- Popup pick lists (units, layers, markers, sizes): rows are 8 screen pixels apart from y≈47 (≈44 in the 16-row marker lists, so aim between). `drive.py --desktop move 50 round(y/2.5)`, then left button.

## Notes from the fine drawings

- Click **Coord** once (it then stays the mode, even when the highlight goes); type `x,y`, Return, left button. The pointer is frozen while the prompt is up, so choose menus before. Type minus as `KP_Subtract`: the X `minus` key arrives as `/`.
- Saving over an existing name asks `Verify update`; left is Update. Typed indrawing symbol names pick up stray bytes.
- To check which drawing is loaded: File > Drawing > Save, left, read the name in the prompt, right.
- DFXPORT ends after one file. From the desktop press Ctrl+Z (EmuCON) and run `dfxport.tos` there for each file: `e`, name, output name.
- Scripts used: `~/work/drafix-atari-data` (`d.py`, `lib.py`, `ro.py`, `ex.py`, `verify.py`, `cmp.py`, `readme.py`).
