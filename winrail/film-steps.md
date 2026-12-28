# Rehearsal and recording steps

Use [script.txt](script.txt) in numbered blocks. The start times are edit targets. Keep the pointer moving at a working pace and leave important fields on screen through the corresponding words. Show the actual German menus. A crop of the live WinRail view will make the height box and the endpoint marks readable at 1920×1080. A little silence while the pointer works is fine.

| Start | Block | Action to synchronize |
| --- | --- | --- |
| 0:00 | 01 | Open on the finished 3D bridge close-up. Move slowly along the lane from the truck to the gap. |
| 0:18 | 02 | Cut to the blank plan. Point along the stock tiles, hover on the first one and place the first straight. |
| 0:42 | 03 | Attach the second straight as he says “click.” Hold briefly on the first ring. Add the next pieces one by one. |
| 1:08 | 04 | Finish the eight-piece approach. Trace from its low end to the last free end. |
| 1:25 | 05 | Open the height dialog, type 56 and check **Steigung errechnen**. Confirm it on “spread over.” |
| 1:55 | 06 | Use the H button to reveal the heights. Move from 0 to 7 and 14, then toward 56. Make the readings large in the edit. |
| 2:17 | 07 | Select the stretch. Open **Rampe/Sockel**, show the width and angle, then confirm. |
| 2:45 | 08 | Attach the two level straights and pause on the repeated 56 readings. |
| 3:03 | 09 | Open the scenery library, place its only tile by coordinates and send it behind the rails. |
| 3:31 | 10 | Add the notes in the plan. Show the grade line and clearance text as they appear. A short cut across repeated font and layer work is fine. |
| 4:04 | 11 | Open the 3D viewer, hide the land mesh and plan text, tilt to show the climb along its length. |
| 4:29 | 12 | Pan and zoom to the lane, then rotate slightly to see past the back of the truck. Keep the truck roof and both abutments in the shot. |
| 5:00 | 13 | Back in 2D, save and reopen the drawing. Hold on the notes and the crossing through about 5:20. |

## Start the private copy

The tested host uses Wine 11.0 WoW64, bubblewrap, Openbox, Xvfb, Mesa software OpenGL, Ghostscript's ghostpdf.ppd and Liberation Sans. The included launcher expects the workshop Wine at `/opt/wine-stable`. Give it a fresh work folder, your assigned hidden display number and the local archive `programs/winrail/original/winrail/winrail.exe`. It runs in the foreground and closes its private display when WinRail exits. If your shell restricts user namespaces, run the launcher where the workshop's bwrap is permitted.

```sh
./run.sh /path/to/private/film-work DISPLAY_NUMBER /path/to/original/winrail/winrail.exe blank
```

Use `reference` as the last argument for the finished reference view. The launcher creates a private Windows C drive, installs the runtime with the bundled unpacker, sets up a file-only default printer, and copies the scenery source, compiled library and reference drawing to `C:\DRAW`. To recompile the one-part library, run `C:\WinRail\pcc.exe LANE.BDF` from `C:\DRAW`. The supplied BLB has already been compiled and tried.

Dismiss **Währungs-Umrechnung** at 1.000 and **Info zu WinRail** at startup. Dismiss About off camera. Maximize the **2D** WinRail main window on the hidden 1280×800 display. Leave the 3D viewer at its initial size for a clean redraw. Click the main window's maximize button or use `DISPLAY=:NUMBER wmctrl -r :ACTIVE: -b add,maximized_vert,maximized_horz` when the main window has focus.

Dialog coordinates below are root pixels for the tested layout. Use the captions and field names when a dialog moves. If Wine accepts keys but suddenly ignores mouse clicks, check the X window under the pointer. A full-screen unnamed **InputOnly** Wine Explorer helper occasionally covered the application in rehearsal. On your display, use `xdotool getmouselocation` and `xwininfo -id ID` to identify it. Unmap only that helper with `xdotool windowunmap ID`.

## Draw the approach

1. In **Ansicht → Eigenschaften → Oberfläche** enter **Horizontal** `2400` and **Vertikal** `1000`. Select **als gefüllte Doppellinie** and **Schwellen anzeigen**. On **Gitterlinien** choose **Verbergen** and turn off **Seitenränder anzeigen**. Click **OK**. Set the main **Zoom** at upper left to `8` and press Enter. It is a scale denominator.
2. Use the first tile in `H0\Demo.blb` at about (34,121), **Fl-6101**, 200 mm. Choose **Werkzeug → Element platzieren** (**E**, blue down arrow around 130,65). Ctrl-click the canvas. In **Element platzieren** choose **Mittig**, enter **X** `300`, **Y** `500`, then **OK**. The straight appears at (133,407) to (228,407). WinRail offsets the Y placement from this dialog. The saved track centerline is y=450 down. Use the actual end mark as your pick.
3. WinRail switches to **Schiene anlegen** (**S**, x=154 on the top toolbar). Pick each free **right** end in turn on y≈407. Use x=**228, 323, 417, 512, 606, 700, 795**. Move first, let the attachment cursor appear, then click. There should be seven round joints and one right end around x=889. Click the toolbar **A** (461,64) to hide repeated article codes.
4. Use **Werkzeug → Höhe** (**H** on the canvas, or the blue vertical double arrow near 228,64). Click the free end (889,407). In **Höhe festlegen** type `56` into **Höhe**, check **Steigung errechnen** and leave **Höhe anzeigen** and **Diese Einstellung für verbundene Schienen übernehmen** checked. OK. Click the toolbar **H** around (462,88) if the heights are hidden. The labels read 0, 7, 14, 21, 28, 35, 42, 49 and 56. Make the first two joints and the far end legible in the film. To show the length beside the grade calculation, select the approach with the pointer and choose **Spezial → Gleislänge**. Its information box reads **1600 mm**. Dismiss it before opening the ramp dialog.
5. Pick **Werkzeug → Markierungspfeil** (**M**, x=106) and select the rail around (465,407). The full chain should highlight. Choose **Spezial → Rampe/Sockel…**. In **Rampe erzeugen** set **Zusätzliche Breite oben** to `8`, **Neigungswinkel** to `45`, **Basishöhe** to `-2`. Under **Farben**, set **Oben** and **Seitlich oben** to the muted olive (bottom row, third swatch in the eight-column **Basic Colors** grid). Set **Seitlich unten** to the adjacent darker olive (bottom row, second swatch). Leave **Unten** black. The ramp's outline expands toward the top. Create it while only the eight approach pieces exist.
6. Switch back to **Schiene anlegen**, still with Fl-6101 active. Click the right end of the grade at (888,407), then the new end at (982,407). Both new straights are level at 56 mm. Look for the joint rings and the third 56 at the open right end near x=1077. The first level piece is the bridge track.

## Add the crossing and annotate

1. Choose **Element → Bibliothek laden…** and open `C:\DRAW\LANE.BLB`. If asked for currency conversion, accept 1.000. Select the single tile. The part strip now has no scroll row and the drawing rises about 17 px on screen. Use **Element platzieren**, Ctrl-click the canvas and choose **Mittig** with **X** `2100`, **Y** `651`. These placement-box fields put the actual part origin at (1899, 450 down). The rectangular deck crosses the lane between the two rail joints at x≈888 and 982. The truck is below the track in plan view.
2. With **Markierungspfeil**, click the road away from the tracks around (936,310) to select the scenery. Use **Element → Nach hinten stellen** (**I**) so the rails draw across the deck. Click blank paper to deselect. Switch the main toolbar **H** off for the final plan framing.
3. Use **Werkzeug → Textfeld** (**X**, x≈253) and Ctrl-click each anchor below. On the **Textfelder** tab replace the default one-line `Text` with Home, Shift+End, then type the new text. Use **Schriftart…** for the specified Liberation Sans face and size. For each of the three objects set **Allgemein → Layer** to `1` before clicking **OK**. Click blank paper with the pointer when finished.

| Anchor with LANE active at zoom 8 | Text | Font |
| --- | --- | --- |
| (133,224) | `FARM LANE OVERBRIDGE` | Liberation Sans Bold, 20 |
| (315,303) | `APPROACH  /  3.5 PERCENT` | Liberation Sans Regular, 14 |
| (973,461) | `46 mm CLEAR`, Enter, `42 mm TRUCK` | Liberation Sans Regular, 14 |

Use the main toolbar **Layer wählen** (stack of colored sheets about x=512) to check both `000` and `001` if the notes disappear. The railroad, earthwork and scenery should stay on 000. On a new prefix, a reopened file may need 001 re-enabled.

## 3D views to record

In the main window, use **Layer wählen** to clear layer `001` before opening **Ansicht → 3D-Ansicht**. The default viewer was about 956×600 px at the upper-left. Crop to this window for this shot. Reframe the whole-view shot around the full rail run. In the bridge shot, keep the beam above the truck and the road through the opening.

1. Click the first toolbar icon **Landschaft** around (21,43) to remove the green mesh and show the lane cleanly. Turn off the axis cross around (117,43) if present. If any plan text is visible, use **Layer wählen** around (210,43) where available. Keep `000` checked and clear `001`.
2. Keep **Gesamtansicht** on for the full grade. Focus a rotation slider with a click and press **Home** to set it to zero. Each Right moves one degree. Set **Rotation X** to about 65°, Y and Z to 0°. At the initial viewer size the X thumb is near (160,75) at zero and (181,75) at 65°. If automating, use `xdotool key --repeat 65 --delay 12 Right` after Home on the X slider. Show the embankment as a continuous climb and the two top pieces as level.
3. For the close shot, turn **Gesamtansicht ein/aus** off at the magnifier around (247,43), which enables **Zoom**. Zoom goes in as the thumb moves left. Focus **Zoom** near (329,44), then press **Home, Right**. Set **Rotation X** to 78°, leave Y at 0°, and set **Rotation Z** to 18°. Focus each slider separately. The Z slider starts around (479,75) in the initial-size window. Drag the bottom horizontal scrollbar thumb about 125 px right, from (471,588) to (596,588), and the right scrollbar thumb about 17 px up, from (946,334) to (946,317). That centers the crossing and truck in the initial-size window. Adjust by eye if the viewer is positioned differently. [Close-up framing](picture-bridge.png) shows the desired angle.
4. Close the 3D viewer with its X or Alt+F4, then turn layer `001` on again in the main window. Run through the framing at the actual capture geometry before filming. Maximizing the 3D viewer mid-shot left stale black rectangles on this host. The default window avoided that redraw issue.

## Save, reopen and hand off the film drawing

Use **Datei → Speichern unter…** and check **WinRail-Dateien (*.ral)** in the type list. The dialog accepts `C:\DRAW\OVERPASS.RAL`. Click the filename field and use Home then Shift+End to clear a remembered name. On screen you can enter just `OVERPASS.RAL` if the folder is already DRAW. Use **Datei → Öffnen…** to open it again, enable layer 001 if needed, and end on the labeled plan. The launcher copies the rehearsal to `REFERENCE.RAL`, so the take can have its own `OVERPASS.RAL`.

For the eventual film test data, keep the RAL created in the take. **Datei → Speichern unter…** also offers BMP, PCX, JPG, PNG, WMF, EMF and AutoCAD DXF. Select each type explicitly before naming its output. The reference plan wrote all seven formats in rehearsal. Keep the library source and compiled BLB alongside the drawing if needed for further editing. Reopen the RAL after exit/restart for the picture and verify the exports before moving them to the film job's test-data folder. Render DXF and metafiles in an appropriate viewer. WinRail can reinsert its own PCX with **Bearbeiten → Grafik einfügen…** if an external viewer rejects that format.
