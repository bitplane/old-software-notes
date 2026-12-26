# Record the nest-box front

Use [script.txt](script.txt) for narration and [description.md](description.md) for the title and description. The times are cut targets for a film of about five minutes. Record the individual actions at their normal pace and align them to the corresponding words. [picture.png](picture.png) is the finished sheet reopened in the program.

## Start the Atari

Run [start.sh](start.sh) with your own work folder and a free display number assigned to your session. Pass the display with its leading colon. The script makes a new `gfa-film` subdirectory, starts its own hidden 640×400 Xvfb, and runs an Atari ST in Hatari 2.6.1 with 4 MB and a German EmuTOS 1.4 ROM. It reads the workshop's original GFA-DRAFT disk and copies the staged macros to the guest's `C:\GFADRAFT\FILM`. The original ZIP supplies the full English 3.13 build. If the default ROM copy from the earlier GFA rehearsal is unavailable, pass the path to `etos512de.img` as the third argument. The identical copy in the workshop machine's `st-cad-atari-learn/emutos/emutos-512k-1.4/` also works. The tested ROM's SHA-256 is `5805c0a4834f8935c427454785d32c59e796b11ad6802101052b84fb1eb7a745`.

Wait for the **Read image** picker. The path is `C:\GFADRAFT\FILM\*.0*` and **Auswahl** already says **START.000**. Press Return. Wait for the white canvas and **EDIT** in the status row. A file or dialog transition may take several seconds. Use the visible state to time clicks. The work is at the stock metric 1:1 scale, two screen pixels per mm.

Screen positions here are pixels from the top-left of the 640×400 Atari frame. If the Atari and host pointers are offset, move slowly to (0,0), then all the way to (639,399) without clicking. Move inside the drawing and confirm the status coordinates. The mapping is `screen x = 71 + 2X` and `screen y = 398 − 2Y` for drawing units (X,Y). For example, (421,90) should read (175.0,154.0). Menu titles open on hover. If a title stays closed just after a tool or file operation, move down to the status row, then back to the title and wait for the drop-down.

Use the Atari **Clr/Home** key to leave **COMMAND** for **EDIT**. This is host **Home** in Hatari. In the German key setup the command semicolon is **Shift+comma** and the slash for the labels is **Shift+7**. [type-atari.py](type-atari.py) can type a whole line onto the assigned hidden display and pauses after the first key. Give it the text in shell quotes and press Return yourself when appropriate. For lettering, move the cursor to the baseline and type while in **EDIT**. Clicking in the drawing starts line work.

## Follow the script

| ID | Action and cut |
| --- | --- |
| 01 | Open on the finished sheet for a few seconds, then move to a close view of the upper board and entrance. Cut back to the blank editor at the start of 02. |
| 02 | Hold the blank editor. Move the crosshair to (151,354), the future bottom-left corner. The status row should read X 40 and Y 22. Show the two coordinates together. This margin leaves room beneath and to the left for measurements. |
| 03 | Click **COM** at (53,312) and move the pointer into the canvas. Verify **COMMAND**. Press **Ctrl+L**. In the macro picker, single-click **01BLANK.MAC** at (254,182) and press Return. The bottom and right sides appear. On the words “moves the pen” and “draws to the next one,” indicate the bottom-left and bottom-right endpoints at (151,354) and (381,354). |
| 04 | Press **Ctrl+L** in **COMMAND**, pick **02PEAK.MAC** at (254,198), and press Return as the narrator reaches the peak. Follow the right shoulder (381,134), peak (266,64), and left shoulder (151,134) with the pointer after the macro draws. Both macros use **TH 0.60**, **MA** with an absolute point, and **DA** for the connected outline. |
| 05–06 | With **COMMAND** still showing and the pointer in the drawing, type `MA 97.5,111;CI 16`. Wait after the initial **M** for the text field. Frame the top row long enough to read the whole command. Press Return on the cue and cut to the entrance around (266,176), with enough roof and shoulders visible to see where it sits. The built-in circle leaves a center mark. If a keyboard take misses a character, Esc clears the entry before it is run. **03BORE.MAC** at picker row (254,214) is a tested fallback for drawing the same circle. Run just one of the two versions. |
| 07 | **Ctrl+L → 04SCREW.MAC** at (254,230) → Return. Four small circles appear at (171,334), (361,334), (171,156) and (361,156). Follow the lower pair and then the upper pair. Give the upper pair a close view with the large bore in the same frame. The macro uses a 0.30 mm pen and four `MA` and `CI 2` pairs. |
| 08 | **Ctrl+L → 05MARKS.MAC** at (254,246) → Return. The two dimension lines, their extensions and arrows, and the rule under the title appear. These are drawn linework. Show the lower arrows for width and the left arrows for total height. |
| 09 | Hover on **Preset** (96,8) and choose **Character set** (124,139). Select **7.00** (344,129) and **OK** (100,336). Select the first **ABC** button (52,42). With the pointer in the canvas press **Home** and verify **EDIT**. Type the heading at the first baseline in the table below. Repeat the **Character set** dialog for **5.00** at (280,129). Check **EDIT**. Type each remaining line at its listed origin. Start each label by moving the pointer, with no click, Return, or Home between labels. |
| 10 | Show **115** appearing on the bottom dimension line, then **145** at the left. Read the entrance and screw notes from the right-hand column as those lines go on. Cut between the letters and the holes they refer to. End on the whole sheet. |
| 11 | Move to the status row to clear the crosshair. Hover **File** (472,8) and select **Save image as** (520,43). Check **Auswahl** says **FRONT.000** under `C:\GFADRAFT\FILM\*.*` and press Return. Wait for **EDIT**. Reopen **File → Read image** (518,59), click **No** (351,232) at **Save file** if asked, and choose **FRONT.000** (253,182) → Return. The suggested name may be **START.000**, the image that was originally open. The reopened file is the check for the last shot and the input to the plotter utility. |
| 12 | **File → Plotter output** (520,170). Click **No** (351,232) at **Save file**. The utility identifies the **HP 7475** at the bottom. Click **Disc** (499,89), then **START** (76,360). Keep zoom at 1.000. Wait for the plotting message to disappear and the utility to return. Click **Cancel** (565,360), then wait for the CAD drawing. The output is **FRONT.PLT** next to **FRONT.000**. |
| 13 | Hold the reopened sheet. Start tight enough to see the lower-left corner as the narrator calls it out, then return to the whole drawing for the final line. Park the pointer over the status row. |

The macro picker shows **Verzeichnis** at the top. All five files are in `C:\GFADRAFT\FILM\*.MAC`, with the five rows arranged from 01 to 05. `Ctrl+L` executes a file against the current image. Running a stage twice adds a second copy. For a clean take, reload **START.000** via **Read image** and click **No** at the save question. Use a new work folder when the default save name needs to be free.

### Lettering baselines

Use unrotated font 1. The status row should show the drawing coordinates for each origin before typing. Enter the two dimensions, then the body lines in the order below. The scale is in the title block, so the two dimension labels are plain numerals.

| Text | Size in mm | Drawing (X,Y) | Frame pixel (x,y) |
| --- | ---: | ---: | ---: |
| `NEST BOX FRONT` | 7.00 | (175,154) | (421,90) |
| `115` | 5.00 | (90.5,14) | (252,370) |
| `145` | 5.00 | (7.5,90.5) | (86,217) |
| `ALL SIZES MM` | 5.00 | (175,135) | (421,128) |
| `ENTRANCE  32 DIA` | 5.00 | (175,113) | (421,172) |
| `CENTRE  57.5,89` | 5.00 | (175,103) | (421,192) |
| `4 SCREWS  4 DIA` | 5.00 | (175,79) | (421,240) |
| `X  10 / 105` | 5.00 | (175,69) | (421,260) |
| `Y  10 / 99` | 5.00 | (175,59) | (421,280) |
| `FROM LOWER LEFT` | 5.00 | (175,45) | (421,308) |

### Framing

Capture the 640×400 Atari display. Cut to 1920×1080 at 30 fps with nearest-neighbor scaling and padding to keep the ST pixels square. Keep the whole frame for menus and changes of mode. The listed source crops are (left, top, width, height) in the Atari framebuffer.

| When | Source crop |
| --- | --- |
| Whole drawing | (77,54,549,333) |
| Command as typed | (72,0,480,39) |
| Peak, entrance and upper holes | (140,55,253,169) |
| Width | (139,328,256,60) |
| Height | (78,54,117,309) |
| Shop notes | (411,64,214,254) |

Keep the small dimensions and the 4 mm holes on screen as their numbers are spoken. Use restrained cuts between regions. Record enough seconds of genuine screen activity for each line, keeping the cursor quiet during holds. Leave the host desktop and paths outside the frame. Trim stipple-heavy redraws between a file picker or output utility and the drawing. The render ends on the CAD view after **Cancel**.

### Files for the filming session

Copy the drawing saved during the filmed take and its same-stem sidecar to the film's testdata. Render a new 640×400 picture after reopening the saved file and keep the paired files together. The rehearsal file names, sizes, alternative outputs and preparation details are in [rehearsal/README.md](rehearsal/README.md). Use the rehearsal drawing as a comparison for the filmed one.
