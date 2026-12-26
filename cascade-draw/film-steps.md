# Film the Cascade DRAW vent

Read [script.txt](script.txt) in cue order. [description.md](description.md)
gives the title and short description. Aim for about six minutes. The
rehearsal is a front elevation at full scale in inches.

## Start the same DOS setup

Copy `programs/cascade-draw/new/setup` to a private working directory and
run `./start.sh N 3600` in the copy, with a free hidden display number
assigned to the filming session in place of `N`. The setup is VGA with the
Keyboard driver. Keep the blank `WORK.IMG` from that copy for the recording.
For the shot or replay tools, set `DISPLAY=:N` and `XAUTHORITY` to the
absolute path of that copy's `Xauthority.N`. End the session from DRAW,
then stop the launcher by its PID if it is still running.

The VGA sheet window is 640 × 480 and the DOS text menu is 720 × 400.
Record just the program window. Allow the window to settle after Esc, then
cut between the two sizes. For the film, frame at 1920 × 1080 at 30 fps with
the source aspect intact and black around the image. Use the native detail
zoom for the overlap. Leave a beat after each group, copy and move so the
viewer can see the result. The voice command in the workshop is
`shared/voice/speak OUT.wav "TEXT"`.

## Keyboard

Menu choices execute on the second digit. Parenthesized picks submit on the
closing bracket. Finish a slash setting, size or text string with Enter.
Append `^` to a command in Text mode, since the program is waiting for
words. Esc flips graphics and menus without discarding the current tool.
Use the program's keyboard cursor if a pointer is needed in the recording.
The X-shaped cursor is part of the DOS graphics screen.

The recipes contain every typed pick in filming order. Run them one at a
time, after the prior one has completed. To replay, copy this plan folder
into your working directory and run `python3 drive.py recipes/NAME.recipe`
from the copy with the hidden-display environment set. Replay starts at the
blank Logon prompt, with no drawing named VENT present. Plain lines are
literal keystrokes. In a plain line, `~` means Enter and `_` means a space.
The `:keys`, `:new`, `:open`, `:shot` and `:pause` lines are helper
instructions. Shots go into `shots/` in the current working directory.
The recipes play at rehearsal speed. Break at the cue boundaries and pace
the editing to the narration.

## Drawing register

- White level 1 is the fixed 16.00 × 6.60 face, bounded by
  `(-8,-3.3)` and `(8,3.3)`. The two guides run at y = ±2.55. Mounting
  holes are radius .12 at all four combinations of x = ±7.2 and y = ±2.93.
- White level 2 is the fixed row. Its five opening centers are
  x = −5, −2.5, 0, 2.5 and 5. The sides are 1.00 apart. They run from
  y = −1.55 to 1.55, with R.50 semicircles out to y = ±2.05.
- Aqua level 3 is one movable group with the matching five slots, the
  sliding rectangle and the small upright handle. Open, the rectangle is
  x = −7 to 6.5 at y = ±2.5. The handle is x = 5.85 to 6.25 at y = ±.60.
  Closed, all aqua geometry moves +1.25 in x. The left edge of the slider
  ends at x = −5.75, .25 past the left edge of the first fixed slot.
  Its right edge ends at x = 7.75, .25 inside the frame.
- Level 4 carries the title, travel arrow, size labels and overlap detail.
  At the middle fixed opening, the right edge is x = .50 and the nearest
  moving slot edge is x = .75. On the other side, the preceding moving
  slot ends at x = −.75 and the fixed slot begins at x = −.50. Both laps
  are .25.

## Screen cues

| Time approx. | Script | Action |
| --- | --- | --- |
| 0:00 | 01 Cold open | Take a shot from the end of the recording. Start with the closed full-window sheet for recognition, then cut to the overlap detail when the throw is mentioned. |
| 0:20 | 02 A blank sheet | Logon, Opening Menu `11 CREATE Drawing`, type `vent`, Enter, Ctrl+J. Briefly hold on the inch, 1:1 and 17 × 11 defaults. Enter `42 Setup OK`, then Esc from the Master Menu to the sheet. [02-new](recipes/02-new.recipe) |
| 0:51 | 03 The fixed face | Show `28 Rectangle` on the Master Menu and the pair of typed corners. Draw the guides with `27 Line`. Use `30 Circle`, auxiliary `15 Circle – Pick`. For each hole, type its center then `<.12,0>`. [03-frame](recipes/03-frame.recipe) |
| 1:43 | 04 One opening | Type `/L2` and Enter. Draw both sides with `27`. Let the viewer see the first cap form with `29 Arc`, auxiliary `16 ARC – 3 Point`, then draw the bottom cap. [04-slot](recipes/04-slot.recipe) |
| 2:29 | 05 Make the row | Show the Auxiliary Menu for `41 Group`, choose `12 Rectangle`, enter the corners and hold on the prompt to confirm with `42`. Use `43 MoveOrigin` and pick the left edge at `(-5.5,0)`, then the center at `(-5,0)`. Use `35 Copy`, `11 By Origin` and `16 Drag Object` to turn Drag off. Pick the source once and give the four destinations, one by one. [05-fixed-row](recipes/05-fixed-row.recipe) |
| 3:22 | 06 The sliding sheet | Use `/L2-` and `99 Redraw` to hide the fixed slots. The frame stays white. Set level three and aqua with `/L3` and `/CA`. Draw the outer rectangle and small handle, then make the matching row. Leave the first aqua slot and the first copy at normal speed. Cut across repeated construction only after that. Group the aqua objects by individual picks, then restore the white slots with `/L2+` and `99`. Hold on the aligned slots. [06-shutter](recipes/06-shutter.recipe) |
| 4:09 | 07 Throw the shutter | Enter `34 Move`, `11 Origin` and turn off `16 Drag Object`. Pick the left edge at `(-7,0)`, then put the lower-left origin at `(-5.75,-2.5)`. Hold on the change in the two rows after `99`. [07-closed](recipes/07-closed.recipe) |
| 4:41 | 08 Look at the overlap | Use `88 Zoom` around the center of the pattern. Show the adjacent white and aqua edges and then the pair on the opposite side. Show the final close-up with the yellow witness marks for the quarter-inch once the text is added. Briefly return to the full sheet for the margins and handle. [08-zoom](recipes/08-zoom.recipe) |
| 5:17 | 09 Mark it and save it | Set level 4. The travel line gets `32 Arrows`, auxiliary `16` for both ends. Show `51 Text` and the XSize, YSize and XStep settings. Place the titles and sizes with enough time to read them. Show the zoomed label before returning with `90 FullWindow`. Switch to the menu, use `94 Save/Exit` then `15 Save Drawing`, and reopen VENT from the Opening Menu. End on the drawing. [09-mark](recipes/09-mark.recipe), [10-save-reopen](recipes/10-save-reopen.recipe) |

If you alternate live graphics with the menu shots in the table, use Esc
in pairs. Recipes 03 through 09 assume graphics at their entry points.
If the screen still shows a stale outline after a level change or a move,
use `99 Redraw`. The two origin tools have different prompts: `43` takes
the new reference point without moving geometry, and `34` moves the
geometry to place the existing reference point.

## Save and take the file out

On the empty work floppy the final native file is `A:\VENT.DWG` in the
closed configuration. After `94`, `15` and `16`, the name appears in
Active Drawings. To reopen through the named edit command, press `10`,
type `vent`, press Enter and then Ctrl+J. From the reopened text screen
press Esc, let the graphics settle, then use `90` and `99`. Leave the
reopened shot on screen while the last line is read.

After recording, use Esc, `94`, `17 Exit to DOS` and `17 Confirm Exit`. Wait for DOSBox-X to
exit before extracting from the mounted image. The included tool reads the
floppy and copies the DWG unchanged. Run it with
`python3 fat12.py /path/to/setup/WORK.IMG /path/to/existing/output-dir`.
Put the film take's DWG and its reopened picture in the filming job's
`testdata/`. Save/Exit offers the native DWG. PrintPlot is a screen dump
to a printer. The rehearsal DWG in this plan is a reference for the take.

[picture.png](picture.png) shows the reopened reference.
[picture-open.png](picture-open.png) shows the aligned slots before the move.
[picture-detail.png](picture-detail.png) shows the central lap at native zoom.

The reference was made in DRAW on a blank floppy and reopened after a
DOSBox-X restart. The cold-reopened full-window picture matches the
full-window picture taken before saving. The workshop Python reader
currently stops on arc direction word `0x0001` in the first three-point
cap. DRAW displays all twenty caps. The DWG is left as written by DRAW.
