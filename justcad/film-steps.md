# JustCad 4.00 recording and replay

## Start the guest

Use the original 4.00 cabinet provided with the workshop copy. The launcher
extracts it, makes a new writable 64 MiB guest disk, and runs the 32-bit
ReactOS LiveCD under QEMU i386 with an 800×600 hidden Xvfb display. Its
startup batch file puts JustCad on `C:\JustCad`, registers `COMDLG32.OCX`
and launches the program. Drawings go into `C:\Draw`.

The tested ISO is `reactos-livecd-0.4.17-dev-1504-g85f1de1-x86-gcc-lin-rel.iso`,
SHA-256 `1433bc9152ff069f50d57086afe930c96b1c797abf8bfee625967d146bfe57e0`.
A read-only workshop copy is
`/data/gaz/tmp/oc-try-justcad/reactos/reactos-livecd-0.4.17-dev-1504-g85f1de1-x86-gcc-lin-rel.iso`.
The desktop identifies the image as 0.4.16-dev build
`20260428-0.4.16-dev-2656-g2ec1f64`.

Run this from a writable film work folder. Set `plan` to this handoff folder
and `display_number` to a free hidden display assigned to the filming
session. Use a new `guest` subdirectory for a new take.

```bash
plan=/data/gaz/tmp/oldcad-data/programs/justcad/new/film/plan
live_iso=/data/gaz/tmp/oc-try-justcad/reactos/reactos-livecd-0.4.17-dev-1504-g85f1de1-x86-gcc-lin-rel.iso
"$plan/run-guest.sh" "$PWD/guest" "$display_number" "$live_iso"
```

Leave that command running and, from the same work folder in another shell,
run `"$plan/replay.py" "$PWD/guest" boot`. This presses Space at the
boot prompt, chooses the first **LiveCD** entry, clicks **Next** at the
language dialog, and opens a command prompt with Win+R and `cmd`. The
command `D:\start.bat` installs and starts JustCad. Wait for the maximized
window to say `Drawing Name: untitled.jcd` and show **Ortho/On**,
`000.000` in the Ortho angle field, and the aqua solid pen on layer 1.
If operating manually, the key sequence at the boot loader is Space,
Up and Enter once **LiveCD (Debug)** is highlighted. Use the plain **LiveCD**
entry.

For a fast rehearsal, run `"$plan/replay.py" "$PWD/guest" drawing` after
boot. For filming, run the named scenes one at a time with `--pace 2`,
or use the coordinates below by hand. `--shots DIR` saves a full guest
PNG at each scene boundary. Boot at ordinary pace. Close the guest with
`"$plan/replay.py" "$PWD/guest" quit` once the file operations finish.
The launcher then stops its own Xvfb.

## Capture

Record the JustCad window from guest coordinates (0, 0) through (799, 573).
The ReactOS taskbar starts below that. Keep JustCad's title bar in the
picture because it contains the current prompt. Capture the SDL window's
800×600 client area. If it lands at an offset on the bare X server, use
`DISPLAY=:$display_number xwininfo -root -tree` to find the visible
800×600 QEMU window and `DISPLAY=:$display_number xdotool windowmove ID 0 0`
to align it before capture. Check a still before starting the take.

```bash
ffmpeg -nostdin -probesize 32 -analyzeduration 0 -f x11grab -framerate 30 -draw_mouse 0 -video_size 800x574 \
  -i ":${display_number}.0+0,0" -r 30 -fps_mode cfr -threads 2 -c:v ffv1 take.mkv
```

The guest pointer is already visible in the captured picture. For full
interface shots, fit the cropped 800×574 picture to the 1920×1080 output
with side margins. Use the crop in the shot notes only when the pointer
and the operation both fit. Switch back to the full view before going
to a menu outside the crop. Keep the mouse visible and let each key
entry, snap, and result have time to read. Record the drawing and menu
operations at a deliberate pace, then record the voice in matching
beats. Timings below are for the cut.

For a teaser, record the settled frame at the end of the take and use
that clip at the beginning. Leave the guest desktop, host paths, and
start-up out of the footage. The file name `winder.jcd` is the only
file name needed in the main cut.

## Screen sequence

All coordinates below are absolute guest pixels. A coordinate following a
snap button is the canvas click. A coordinate used with a typed length is
a **move** with no click, followed by the number and Enter. Use the main
keyboard period for decimal values. **SP** is (529, 86), **SM** is (611, 86),
and **SO** is (570, 86). Each snap applies to one click. The sample canvas
has square pixels and Ortho at 0°. The drawing scale after the first zoom is
about 31 pixels per inch. The final fitted coordinates differ.

| Time | Action and framing |
| --- | --- |
| 0:00–0:24 | Show [the completed drawing](screen/winder-jcd.png) with the title, two notches, hole and sizes visible. Move over the left notch, the right notch and the hole on their spoken beats. |
| 0:24–1:15 | Use `setup`, `frame`, and `hole-guide`. Stay wide for **Utilities → Numeric Display** and the first move from **LI**. Let the entry display show `12` and the three-inch inputs. Keep the rectangular stock visible while its end segments and the short hole guide form. |
| 1:15–2:05 | Use `left-notch` then `right-notch`. Start wide for **A2**, **SM**, and **SP**. Hold on the left arc after its third snap. A crop around (61, 201)–(330, 420) shows exactly where it lands before returning wide for the right arc. |
| 2:05–2:42 | Use `hole`. A detail of the top edge and hole can use (180, 165)–(460, 340). Follow the pointer to the guide’s lower tip and hold as the circle appears. |
| 2:42–3:10 | Use `clean`. Hold on the three highlighted guides before opening **Edits**, then pause on the cyan outline when the three are gone. |
| 3:10–4:19 | Use `width`, `radius`, `height`, and `leader` in that order. Hold the corresponding yellow value after each tool. Crop the resulting lower edge for `12.000″`, the left notch for `1.500″`, and the right side for `6.000″`. A tight crop around the hole and lead line shows the half-inch note. |
| 4:19–4:47 | Use `labels`. Keep the entry and canvas in frame as the title and material appear. Show the `BOTH NOTCHES` clarification beside the radius. |
| 4:47–5:37 | Use `save`, `reopen`, `measure`, then `fit`. Show the native file selected in the list. During measurement keep the left entry display and both arc picks readable. After the second snap hold `9.000″` briefly before returning to the fitted drawing. |

### 02. Set the view and lay out the stock

1. Click **ZW** (334, 86), then (280, 300) and (296, 312). The tiny
   window brings inch-scale work into view. Choose **Utilities** (123, 27),
   hover **Numeric Display** (183, 117), and click **3 Place Inches** (274, 150).
2. Click **LI** (652, 134), then the top-left corner (114, 218).
   Move right to (580, 218), type `12`, Enter.
3. Move down to (490, 520), type `1.5`, Enter. Still pointing down,
   move to (485, 520) and enter `3`, then `1.5`. The right side has three
   segments with ends near y218, y264, y357 and y403.
4. Move to (35, 403) and enter `12` to go left. Move to (114, 133) and
   enter `1.5`, then `3` to go up. Click **SP** and (114, 218) to close.
   All eight lines are on working layer 1.
5. Click **LI**, **SM**, and the top edge at (299, 218). Move down to
   (299, 360), type `1`, Enter. This short guide marks the centre of
   the hanging hole. See the [construction view](screen/construction.png).

### 03. Add the inward arcs

Click **A2** (774, 134). The first input is the centre, then the beginning
of the radius, then the end direction. Use a fresh snap each time.

| End | **SM** centre on the 3-inch chord | **SP** start | **SP** end |
| --- | --- | --- | --- |
| Left | (114, 311) | (114, 357) | (114, 264) |
| Right | (485, 311) | (485, 264) | (485, 357) |

A2 is counterclockwise. The [left arc](screen/left-notch.png) bows to x160, and the right arc bows
to x437. Leave the two chords for the on-screen cleanup.

### 04–05. Locate the hole and remove the construction lines

1. Click **C2** (693, 134), **SP**, and the lower tip of the one-inch
   guide (299, 249). Move right to (350, 249), type `0.25`, Enter.
2. Click **OS** (652, 62), then click exactly on each temporary segment at
   (114, 311), (485, 311), and (299, 230). Right-click the canvas at
   (340, 330). In the **Edits** dialog, click **Delete** (444, 358).
   The two straight crossings and the small vertical guide disappear.

### 06. Dimension the board

1. Choose **Line Width → 7:Yellow** (530, 28 → 546, 157).
   Choose **Dimensions → Arrow Size** (350, 28 → 376, 116).
   Type `0.36` and press Enter. This controls the arrow size and the height
   of the dimension text.
2. Click **OD** (652, 205). Use **SP** at (114, 403) and again at (485, 403).
   Move below the second point to (485, 438), type `1.1`, Enter.
   Click **LI** to leave the chained dimension prompt and see `12.000″`.
3. Click **RD** (693, 205), pick the left arc at (160, 312), then click
   (218, 335) for the shoulder. Leave with **LI**. It reads `1.500″`.
4. Click **OD** again. Use **SP** at the bottom right (485, 403) and then
   at the top right (485, 218). Move to (522, 218), type `1.2`, Enter.
   Click **LI**. It reads `6.000″`.
5. Click **LE** (775, 205). When the prompt says **Enter leader text**,
   type `1/2 IN. HOLE` and press Enter. Move back over the
   canvas and wait for **Enter beginning point of leader**. Click **SO** and
   (306, 249) to put the arrow on the rim, then click (350, 280) for the
   shoulder. Click **LI** to leave the tool.

### 07. Add the titles and the second notch note

1. Choose **Line Width → 8:White** (535, 27 → 548, 175). Choose
   **Text → Size** (406, 27 → 424, 56), type `0.55`, Enter, then click **LI**.
2. Click **TP** (734, 182) and (114, 165). Type `MASON'S LINE WINDER`,
   Enter. Let the whole label draw before clicking **LI**.
3. Choose **Text → Size** again. Enter `0.32`. Use **TP** at (114, 194),
   type `1/2 IN. PLYWOOD`, Enter. Wait and return to **LI**.
4. Use **TP** at (231, 344), type `BOTH NOTCHES`, Enter. Wait and return
   to **LI**.

TP stays in its text-entry prompt after a line. Leave it with **LI**
before choosing Text Size or starting another label. After typing, wait
about a second and move the pointer across the canvas to let ReactOS
finish painting the text.

### 08. Save, open and check

1. **File → Save Drawing** (13, 27 → 50, 99). Once the dialog is visible,
   double-click `C:\` at (280, 138), then **Draw** at (290, 156).
   Click the name field (314, 466), Ctrl+A, type `winder.jcd`.
   Press Enter to accept the name and again to save.
2. Click **ZA** (252, 86). Choose **File → Close** (13, 27 → 38, 73),
   then **File → Open Drawing** (13, 27 → 55, 57). The file list is still
   in Draw. Select `winder.jcd` (298, 308), then **Open** (518, 468).
   It fits automatically, with the full title and both arcs.
3. Choose **Utilities → Measure Distance** (124, 28 → 148, 55).
   Click **SM**, then the deepest point of the left arc at (90, 324).
   Click **SM** again, then the deepest point of the right arc at
   (491, 324). The Entry Display on the top left reads `9.000″`.
   Click **LI** and **ZA** to clear the measurement preview and settle
   on the finished view.

## Off-camera file handoff

From the fitted reopened native drawing, use `export-dxf`. Choose **WS**
(693, 62) and window all the objects from (11, 108) to (623, 545).
Choose **Utilities → Save DXF** (124, 27 → 148, 195). Save the suggested
`winder.dxf` in Draw. Look at the [exchange check](drawings/README.md)
before opening this file in JustCad.

For the reusable outline, start from the fitted native drawing. Click
**LI** to clear selection, then **OS** (652, 62). Pick the top and bottom
at (370, 190) and (370, 457). Pick the four short end strokes at (23, 222),
(23, 422), (558, 222), and (558, 422). Then pick the two arcs at (90, 324)
and (491, 324), and the hanging circle at (289, 225). The nine pieces
turn white. The dimension and leader lines stay yellow.

Choose **Associates → Create** (290, 27 → 293, 98), enter `Winder`, and
press Enter. Click **SP** and (23, 457) for the lower-left origin. Choose
**Associates → Save** (290, 28 → 292, 151), click **Winder** (665, 286) in
the list, and wait for the Save Associate dialog. Accept `Winder.jca` in
Draw with **Save** (508, 470).

For a clean reopen, exit and launch JustCad again. Choose
**Associates → Open** (290, 28 → 293, 125), select `Winder.jca` in Draw
and click **Open** (514, 470). Click inside the blank canvas to place
one copy, then click **LI** and **ZA**.

Once the guest has quit, extract the output with
`7z x -oexported guest/drawings.raw Draw/winder.jcd Draw/winder.dxf Draw/Winder.jca`.
The native drawing should have 16 entities and its blank-canvas Associate
placement should show nine profile objects.
