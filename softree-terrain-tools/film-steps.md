# Record the farm-lane ditch

Use the six cues in [script.txt](script.txt) and the title and description in [description.md](description.md). Allow about five minutes. The narration follows what the viewer is seeing. Leave a short hold after the imported survey appears, after the last row is committed, and at each grade check.

## Set up a fresh Windows guest

The rehearsal used 640 × 480 VGA in Windows 3.1, DOSBox-X SDL2, and Terrain 3.111B Freeware in metric mode. `prepare.sh` copies the Windows and installed Terrain directories from the earlier learning session and stages the new survey. To use a different installed copy, give the path of its DOS C drive as a second argument.

From this plan directory, with a new private take directory and your own assigned hidden display:

```bash
plan="$PWD"
take="/absolute/path/to/private-work/take01"
export DISPLAY=:1633  # substitute the hidden display assigned to the filming job
bash "$plan/prepare.sh" "$take"
bash "$plan/start.sh" "$take" "$DISPLAY"
```

Keep the launcher in its own terminal. In a second shell with the same `plan` and `DISPLAY`, use `bash "$plan/drive.sh" focus` to position the guest window at the top left of the hidden display. `drive.sh shot FILE.png` takes a native-size reference. Use your capture tool to record the guest window or the 640 × 480 region at (0,0), 30 fps. Centre the 4:3 frame at 1440 × 1080 on a dark 1920 × 1080 matte. Keep the old pixels sharp. Cut to a closer crop for X/Y/Z, the comments and station, then back to the whole plan. Keep both the pointer and the relevant controls in frame.

The private setup expects `WINDOWS/WIN.COM` and `TERRAIN/BIN/TERRAIN.EXE` under the installed DOS C drive. Its default source is `~/tmp/oc-try-softree-terrain-tools/dos/C`. If the installed Terrain has to be rebuilt, extract `terrain.exe` from `programs/softree-terrain-tools/original/ter311.zip`, unpack that EXE with `7z x`, and stage the resulting InstallShield files together as `C:\TSETUP` in a private VGA Windows 3.1 guest. With C mounted, at the DOS prompt use `C:`, `PATH C:\WINDOWS`, `CD \TSETUP`, then `WIN SETUP.EXE`. In Setup choose **Typical**, **Metric**, the directory `C:\TERRAIN`, and leave the password blank. Restart the guest and run the same preparation with the path to that C drive. The rehearsal copy also has **Apple LaserWriter** installed in Windows **Control Panel → Printers**, assigned to **FILE:** and selected as default.

### Mouse and key input

Click once inside the DOSBox-X window to lock the guest mouse. The host title then shows the release hint for **Ctrl+F10**. The Windows arrow or the Terrain triangle is the pointer to follow. A red cross is Terrain's current vertex marker. On a hidden X display, `drive.sh move DX DY` sends small relative steps, and `drive.sh click` presses the left button. The test guest moved roughly two VGA pixels per small step count. Read the pointer back from the guest picture and use small corrections near a control. Host absolute positioning is suitable for the initial capture click. After capture, use relative movement. All screen coordinates below are native 640 × 480, starting from the guest's upper left.

For example, on a fresh warning box the pointer starts near (320,240). After locking, `move 2 28`, then `click` hits **OK** at (324,297). From there `move 28 28`, then `click` hits **No** around (380,353) in the Internet tutorial prompt. If the pointer starts elsewhere, follow it to those positions. The keyboard equivalents are **Enter**, then **Tab, Enter**. Dismiss these in pre-roll. Use `drive.sh key alt+f i` to send a key combination then a key, and `drive.sh type 'text'` for printable input. On a real mouse, use the same buttons and menu items. For the chosen takes, show a mouse click on File → Import, the final coordinate **OK**, and the head of the ditch.

## 01 · Finished plan · 0:00–0:31

Use a clean end shot from cue 06, or copy `reference/LANE.TER` and `LANE.TLT` into `C/FILM` in a separate take. Open `C:\FILM\LANE.TER` with **File → Open** (`Alt+F, O`). The blue ditch runs from upper left to the crooked black swale at the right. The barn and drive are below the lane. Show the whole plan first, then a closer look at the outlet numeral while the voice introduces the problem. Cut to the blank Terrain window for the start of the work. [Finished plan](reference/reopened.png)

## 02 · Bring in the survey · 0:31–1:20

1. In the blank file click **File** at (20,27), then **Import...** at (40,143), or press `Alt+F, I`. In **Import**, choose the second row, **Softree-Terrain ASCII (ID,Stn,X,Y,Z,Comment)**. Keyboard `Home, Down, Enter`. With the type chosen, leave the list up for a beat.
2. In the file chooser type `C:\FILM\SURVEY.TXT` and press Enter. The original input is supplied with DOS line endings. It provides the barn, drive, two edges and swale. Wait for the first redraw. The imported features are briefly highlighted.
3. With **Plan:1** active, choose **View → Active Window (Plan) Options** (`Alt+V, Enter`). In **Scale** use `Home, Shift+End` and type `900`. Turn on **North arrow** (checkbox near (191,221), or four Tabs from Scale followed by Space). Leave rotation at 0 and Labels enabled. Choose **OK** or Enter. Keep the Plan and Status panes side by side. [Imported survey](reference/survey.png)

## 03 · Put in the ditch · 1:20–2:42

1. Choose **Edit → Digitize/Draw New Feature** (`Ctrl+F`). Type `ditch` over the default name. Leave **Display**, **Connected** and **Elevations** checked, with **Breakline** clear. Click **Keyboard** around (309,304), or press Tab seven times from the name and then Space.
2. In **Modify Current Point Coordinates** start in X. Use Tab to advance from X to Y to Z to Comment. Enter these rows. On the first two rows use **Add** (`Alt+A`) from the Comment field to commit the row and advance. In the film, let the viewer follow the digits in the fields and then see the row appear in the table.

| Point | X | Y | Z | Comment |
| --- | ---: | ---: | ---: | --- |
| Head | 20 | 73 | 102.40 | `Head 102.40` |
| Bend | 56 | 65 | 101.75 | `Bend 101.75` |
| Outlet | 96 | 59 | 101.10 | `Outlet 101.10` |

3. With the outlet in the fields, click **OK** at (590,380). Terrain fills the last list row as it closes. Enter can trigger **Add** here, so use the actual button or the focused **OK** with Space. The resulting ditch meets the first swale vertex at XY (96,59) and the same Z. [Last point in the dialog](reference/coordinate-entry.png)

## 04 · Make the line readable · 2:42–3:29

1. With the ditch still current, choose **Edit → Modify Selected Feature(s) → Linetypes** (`Ctrl+L`). In **Plan Window Feature Formatting**, set **Color** to **navy** and keep the **0 - solid** line. From the focused color dropdown, `Alt+Down, Down` four times (black → maroon → green → olive → navy), then Enter. The current feature highlights in magenta while selected. Leave it selected for the label edit.
2. While the ditch is current choose **Edit → Modify Selected Feature(s) → Labels** (`Alt+E, M, Down, Enter`). Select **Comments (at feature points)** and keep **Display** on. Set **Offset** to **2 mm**, check **Absolute**, set **Degrees** to **90**, and set **Font size** to **13**. [Label format](reference/label-format.png)
3. Choose **Advanced...** at (318,376). Set **Vertical Offset (chars)** at (344,193) to `0.55`. Clear the **Show Connector** in orientation row 1 at (441,291). The second offset is zero. Click **OK** at (456,122), then **OK** again at (499,377). The words and elevations should sit above the ditch. Give the finished styling a short hold before checking the numbers.

## 05 · Read the fall · 3:29–4:20

Click empty plan at about (488,376) to show the blue line, then move the pointer to the head at about (260,192) and click it. The cross should jump onto the first point and Status should show station 0.0, X 20.0, Y 73.0, and Elev 102.4. Small movements near the line help place the pointer on the vertex. With Plan still active, press **Ctrl+N** once for [the bend](reference/bend.png), then again for [the outlet](reference/outlet.png). The cross should visit (384,220) and then (520,240). The Status pane shows stations 36.9 and 77.3, and rounds Z to 101.8 and 101.1. Use the plan labels or the coordinate dialog for the exact hundredths. Show the red cross moving and hold each reading.

The reaches are 36.88 m and 40.45 m in plan. Each drops 0.65 m, for 1.30 m over 77.33 m. Show the whole plan again when the narrator mentions the outlet meeting the swale.

## 06 · Save and check · 4:20–4:53

1. Click blank plan to clear the highlight. Choose **File → Save As** (`Alt+F, A`). Enter `C:\FILM\LANE.TER`. Terrain writes `LANE.TER` and `LANE.TLT`. Use a clean workspace for the filmed save.
2. Choose **File → Open** (`Alt+F, O`), type the same pathname, and wait for **Terrain - LANE.TER**. The three labels and blue line should look like the [reopened rehearsal](reference/reopened.png). On the final hold, frame the full plan and then keep the three heights large enough to read. Use this clean ending for the opening shot as well.
3. After the take, with Plan active, select **File → Print Active Window** (`Ctrl+P`). Choose **No** at the multi-page montage prompt, accept **Apple LaserWriter on FILE:**, and enter `C:\FILM\LANE.PS` in **Print To File**. The plot should match the [one-page reference](reference/plot.png). Use the screen plan for the final filmed view so the ditch retains its color.
4. Close Terrain with **File → Exit** or `Alt+F4`. At the Windows desktop, open the minimized **Program Manager**, choose **File → Exit Windows**, and confirm. The launcher exits DOS after Windows and stops its private Xvfb. You can also stop your launcher with Ctrl+C in its dedicated terminal once the saved files are on disk. Copy the filmed TER/TLT and PS from `C/FILM` for the film job's testdata, with a reopened picture. Follow the reference's path cleanup for distribution copies, then reopen the cleaned TER/TLT as a pair. Keep the source survey with the film tools so another take can start from blank.
