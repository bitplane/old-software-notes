# Film steps

[Script](script.txt) and [keyboard sequence](commands.txt) share cue IDs. Bracketed headings in the command file are cue labels. Type each remaining line and press Enter, including filenames, cell names and coordinate pairs at the prompts. The procedure uses the keyboard throughout. The PC-98 command boxes are visible at the top of the screen.

## Set up the take

1. Copy `programs/pc-cad/new/setup` into your own work directory. Run its `./run-hidden N` with your assigned hidden X display number. The launcher starts DOSBox-X on a private Xvfb display. Run the launcher from a shell that permits Bubblewrap's user namespace. In Codex, shell escalation was needed for this launcher.
2. Wait until the splash is gone and the left pane shows a green `?` under the `PC-CAD ver3.31` title. The DOSBox-X window can appear several seconds before the program accepts input. Give it another beat after the prompt appears and focus the emulator before typing. Start capture here, so the DOS startup and host paths stay out of the picture. A fresh guest copy gives you an unused `STEPTEST` stem.
3. Capture the 640 × 400 emulator window at 30 fps. Use the setup window directly or target its X window by name `^PC98` on the hidden display. Keep the native pixel aspect. For a full interface shot at 1920 × 1080, scale to 1728 × 1080 and center horizontally. Any finish or title card should stay on the same 1920 × 1080, 30 fps timeline.
4. Use the installed workshop voice at `shared/voice/speak`. In `script.txt`, each row is chapter, cue, spoken line and suggested hold in seconds. Budget about six minutes. Render or time the spoken lines first. Let the long runs of repeated typing occupy the corresponding narration, then hold the result. Keep a little pre-roll for each take. If PC-CAD reaches the shareware time limit between takes, save and restart, or rebuild the cue in a fresh copy.
5. For a rehearsal or a scripted take, the workshop helper `programs/pc-cad/new/notes/tools/input` takes one quoted argument per line. For example, `PC_CAD_DISPLAY=N /path/to/input 'SETWINDOW' '-7 -15' '117 65'`. Set `PC_CAD_KEY_DELAY` in milliseconds and `PC_CAD_LINE_DELAY` in seconds. Allow at least 0.2 s between lines. Around 18 ms between keys gives the program time to echo as it types. For the take, group prompt responses with their commands and leave pauses on the marked visual results.

## Screen and narration

Approximate starts are editing anchors. Use the speech and the state changes together when setting the final cuts.

| Cue | Target start | Picture and action |
|---|---:|---|
| 01a | 0:00 | Open on the final native drawing in PC-CAD. Show the clipped corner and follow the marks 2 through 10 from left to right. A slower lateral crop across the row works if the numbers need more room. |
| 01b | 0:19 | Hold the right end through “ten,” then cut to the empty editor when naming PC-CAD. Leave the title and green question mark visible. |
| 02a | 0:36 | Type `NEWFILE`; wait for `File Name:` and enter `STEPTEST`. Set the drafting modes, then use `NCELL` and type `MASK` at `Cell Name:`. Both names appear in the top strip. |
| 02b | 0:53 | At `Win1:` and `Win2:` enter the view corners. Hold on the coordinate pair in the command pane. |
| 03a | 1:07 | Create the layer 1 outline. Show the red clipped outline immediately after the `TEMPORARY` line. The long command is wider than the pane. The picture, rather than the clipped command echo, carries the shape. |
| 03b | 1:27 | Type `PUT` as the line calls for it. Hold the white outline so the viewer sees the change from preview to stored shape. |
| 04 | 1:36 | Build `WINDOW` in its own closer view. Hold the red rectangle after the coordinate pair, then show it turn yellow at `PUT`. The cell name at the top changes to `WINDOW`. |
| 05a | 1:54 | `OCELL`, `MASK`, then give the same view as before. Stay wide while setting `ELEMENT 0` and `BASENAME WINDOW`, so the empty mask and the command history share the frame. |
| 05b | 2:12 | Show the full `APARAM 5 1 19 1` echo while the narration names the parameters. Show the five yellow rectangles together after `PUT` and `AMOLD 2`. The final argument is the row pitch. A single row uses the first row only. |
| 06 | 2:32 | Type `19 - 16`. The response is `3.`. Show that result, then hold on the gap between the first two openings. |
| 07a | 2:47 | Back in `WINDOW`, show the rectangle in its close view. At `GET` the `Point:` response `8 0` picks the bottom edge. The preview turns red. |
| 07b | 3:01 | At `St:` enter `16 12` on the right edge. At `To:` enter `14 12`. `MARK C` shows both right-hand vertices at x = 14 and the height still at 24. Hold before `PUT`. The red edge should move left on screen. |
| 08 | 3:17 | Reopen `MASK`, using the same frame as 06. Show the five narrowed openings immediately. `19 - 14` returns `5.`. Match the gap crop from 06 for this shot. |
| 09 | 3:32 | On layer 3, type `TEXTSTRING` and enter `2` at `Strings:`. Show its anchor near the bottom of the first opening, then commit it. |
| 10 | 3:49 | Add the remaining four labels. Let the numbers appear with the spoken list. The last one is offset slightly left to center its two digits. |
| 11 | 4:05 | Show the first two windows up close as the short upright marks, horizontal line and `19` appear. This is a hand-drawn pitch dimension on the notes layer. |
| 12a | 4:22 | Add the heading and both footer notes. The finished picture should match the native rehearsal still. |
| 12b | 4:38 | Send 12b-hide, hold on the white and yellow cutting edges, then send 12b-show when the narrator brings the notes back. Give each view a steady beat. |
| 13 | 4:53 | Show `CLOSEFILE`, then `OPENFILE` and `OCELL` with their prompt responses. Restore the wide frame, let it settle before typing `CLS`, and show the reopened drawing. |
| 14 | 5:09 | Keep the command pane visible for `STROUT STEPTEST` and the program's `nomal end` message. Check the stream off camera. |
| 15 | 5:26 | Clear the command scrollback with `CLS`. End on the finished drawing. Hold the picture at least two seconds after the last word. |

## Framing and checks

- Keep the full editor for changing cells, immediate command feedback and the save. Use closer crops for the first gap, the one-cell edit and the 19 mm pitch mark. With the wide view set by the command file, the finished sheet fits in source rectangle x = 212 to 635, y = 86 to 348. The first two windows and their pitch mark fit in x = 245 to 394, y = 132 to 299. Crop coordinates refer to the 640 × 400 application window, measured from its top left.
- The command pane is x = 0 to 197. The result of a command normally lands at the bottom. Use that region for the two arithmetic results and place any caption away from it. For the before and after shots use the same crop on the first gap. Enough of the neighboring opening should remain visible to show what the dimension means.
- If `MARK C` leaves a temporary vertex marker, it clears on `PUT` or `REDISPLAY`. If a batch seems busy, wait for the green `?` and steady strokes before cutting. Avoid speeding up sections with repeated redraws enough to produce a flash.
- `GOFF` hides the visible grid. `FMOLD 0` suppresses the default hatch so the yellow openings read clearly within the white blank. `BMOLD 0` hides a reference-base diamond. `TBMOLD 0` hides text anchors. If only the outer openings show, send `AMOLD 2` and `REDISPLAY`. `SETWINDOW` resets size and framing across cell changes.
- `GET` moves the only source rectangle into the red temporary buffer. Stop on the `MARK C` result if the rectangle looks wrong. It should read, in order, `0 0`, `14 0`, `14 24`, `0 24`, `0 0`. Use `UNGET` while the original is still recoverable and try the pick and stretch again. Keep the temporary geometry until the points are right.
- The saved native library is `STEPTEST.CAD`. The export is `STEPTEST.STR`, alongside a `STEPTEST.LIS` conversion report. Export after the close and reopen shown in the plan. If the stream exists already, use a fresh DOS stem for the retry. Read the resulting file or import a copy under an unused stem such as `READBACK.STR` with `STRIN READBACK` after closing the current library. Open `MASK` and display all five members. Both `MASK` and `WINDOW` must be present in the stream. The export is an exchange drawing. Use the native file for saved layer colours. Apply the view with `SETWINDOW` after opening.
- The final filming take should supply the film brief's MP4, title and description, script and tools, plus its own reopened CAD and STR drawings with screenshots and a README in `new/testdata/`. Private reference drawings and stills from this rehearsal are in [rehearsal](rehearsal/README.md). The opening shot can come from the end of the filming take. At the end of the session, close with `CLOSEFILE 0` once the saved files are confirmed, then type `EXIT` and press Enter on the confirmation.
