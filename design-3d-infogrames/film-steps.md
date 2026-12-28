# Screen actions

Times match the [narration](script.txt). Coordinates are host pixels on the 1280 × 1024 private display, measured from its upper-left corner. In this setup the editor lies at about (132,106)–(1148,919). Rectangular crop coordinates below are given as opposite corners.

## Controls that matter throughout

- Use a mouse. Open an Amiga menu by holding the right button over the top title strip. Slide to the item, then across into its submenu, then down to the desired command. Release over the selection. A click on **DRS** at (157,365) redraws and makes the regular title strip available if an object tool or previous rendering is in the way.
- The four panes are **front** (upper left), **side** (upper right), **top** (lower left) and **perspective** (lower right). X runs along the ramps, Y across them, and Z increases down in front.
- For a file dialog the Drawer is at (680,444), the File field at (530,489), and **CONFIRM** at (464,544). Click near the end of existing text, then hold the left button in the field while clearing or typing if clicks alone miss characters. Check the displayed values before confirming. For a numeric field, (991,row) in **Info** or (906,row) in **Parameters** worked. Hold the left button inside the field, use Backspace to clear to the left and Delete to clear any characters to the right, then type the value, press Return and release. Click **OK** or **CONFIRM** to apply. Holding the mouse still while typing keeps the cursor visible near the number.

## 1. Show the job and the program · 00:00–00:32

Start with the running editor and read its title on screen. Bring in a brief cut of the finished perspective if there is room in the opening, then return to the blank four panes. After the introduction, open the Preferences menu as the narration moves to the blank. [Finished perspective](rehearsal/08-solid.png)

## 2. Open the wedge · 00:32–01:07

1. Hold right on **Preferences** (354,119), slide to **Parameters** (354,249), release. Wait for the page to finish painting. In **System** choose **cm** (378,299). Leave Scale at 1.0. Click **CONFIRM** (1015,571).
2. Hold right over **Project** (216,119), slide to **Load** (216,217), then across to **Object** (373,217), and release. Set Drawer to `Work:` in place of `TOOLS:OBJECTS`. Type `Ramp-blank` in File and confirm.
3. Move the pointer from the sloping front edge to the top rectangle, then to the perspective. This establishes which pane the following clicks use. [Starting blank and its inspector](rehearsal/01-blank.png)

## 3. Size the first ramp · 01:07–02:13

1. Click **Object Select**, the box with an arrow at (1124,563). The title strip becomes **Turn / Move / Copy / Delete / Info**. Click **Info** (997,119). Pick the long upper edge in the top pane near (401,586). The lower-right pane becomes the numeric inspector. It starts at Position X −40, Y −40, Z 5, with Dimensions X 60, Y 25, Z 15 and six points.
2. Leave Position X and Y at −40. Enter the following in order, letting the text finish before starting the next field.

   | Field | Host Y at X 991 | Value |
   |---|---:|---:|
   | Position Z | 682 | 0 |
   | Dimension X | 714 | 80 |
   | Dimension Y | 746 | 20 |
   | Dimension Z | 778 | 20 |

3. Click **OK** (1054,755) to apply. Use **Info** again and pick the long lower edge of the resized top outline near (401,667). Verify X 80, Y 20 and Z 20 with Position X −40, Y −40 and Z zero. If the field pane remains empty after a pick, click the edge again. Use an inspector close-up and return to the full view on OK. [Sized first ramp](rehearsal/02-sized.png)

## 4. Copy and set the gap · 02:13–03:06

1. Close Info with **OK** if open. Click **Copy** (641,119) in the same object strip. Click once near (409,586) on the upper edge of the ramp in top view. The copy is centered around that click, overlapping the first ramp, with an exposed upper edge around Y 551 on the screen. Leave the pointer hovering and move to the **Info** control. Each extra click with Copy active can stamp another copy.
2. Click **Info** (997,119), then the exposed upper edge of the new ramp near (397,551). The inspector should say **OBJECT N° 1**, six points and five facets. Edit **Position X** at (991,617) to `-40` and **Position Y** at (991,649) to `10`. Position Z stays zero. Click **OK**.
3. Reinspect from the new ramp's top edge near (399,787). Show the position and the two separate rectangles. The first track occupies Y −40 to −20 and the copy occupies Y 10 to 30, so the inner clear strip is 30. The 50 cm wheel spacing is the center-to-center distance. If an extra object was stamped, the **Delete** control at (820,119) picks an edge and then asks **ERASE THIS OBJECT?** Verify the highlighted outline before accepting. [Copy before placement](rehearsal/03-copy.png), [Copy in its final place](rehearsal/04-spacing.png)

## 5. Bring in the bay edge · 03:06–03:43

Close Info and click **DRS**. Use **Project > Load > Object** with Drawer `Work:` and File `Bay`. This appends the blue threshold. Show the front plane first. The blue piece spans X −50 to −40 and its top at Z zero meets both ramp heels at X −40. Move to the gap near (410,722) in the top pane. The gap stays open right to the bay lip.

Save a checkpoint now with **Project > Save as > Object**. Drag right from (216,119) to (216,185) and (373,185), then release. Confirm Drawer `Work:` and File `Loading-ramps` or a distinct checkpoint name if you plan to film the save itself later. Keep the checkpoint save outside the cut. [Bay added in the four panes](rehearsal/05-bay.png)

## 6. Turn, enlarge and fill · 03:43–04:39

1. While still in the four panes, go to **Preferences > Parameters**. Set **X Rotation** to `35` at (906,241), **Y Rotation** to zero at (906,292) and **Z Rotation** to `-14` at (906,342). Click **CONFIRM**. The perspective now shows both ramps separately. The title strip menus work by mouse. The numeric view makes the framing reproducible.
2. Click the little square at the lower-left of the perspective pane at (653,870). The perspective fills the editor's working area. With **C** showing in the bottom left, click the **right X arrow** (367,904) twice, giving each click a short visible pause. This centers the model. If the lower-left gadget shows **A**, click it once to return to **C** before using the arrows.
3. Let the viewer see the wire view. Click **Solid Model**, the box icon at (1124,638), and hold the result. Move the pointer along each high end and across the gap while the narrator mentions them. The blue bay lip should have room at the left of the pane and the brown ramp tips room at the right. [Numeric view settings](rehearsal/07-parameters.png), [Centered solid view](rehearsal/08-solid.png)

## 7. Save and return to the layout · 04:39–05:20

Bring up **Project > Save as > Object** and use `Work:Loading-ramps` as the final native filename. Saving before the perspective also works and gives the same geometry. If the final take uses the early checkpoint, cut the save into this beat and record the following reopen on a restart. Use the empty four-pane editor after restarting the private install and choose **Project > Load > Object**, Drawer `Work:`, File `Loading-ramps`. Linger over the top gap and matching front heights. The Object file stores the geometry and palette. To recover the hero framing after a restart, repeat step 6.

A run that re-entered Parameters after enlarging and working in the perspective hit an Amiga Software Failure. The checked path sets angles once in four panes. A fresh launch with the saved Object is the reliable route back to a clean editor and for the last shot. [Cold reopen](rehearsal/06-cold-open.png)

## Framing and handoff

- Record the editor rect (132,106)–(1148,919), keeping the pointer and full tool strips visible. Frame at 1920 × 1080 and 30 fps for the finished film. Preserve the displayed aspect ratio with black at the sides. The title and control strips are part of the picture.
- For the **Info** numbers, cut in around (642,515)–(1093,881) while values are read. Return wide for tool clicks and the Copy overlap. The gap reads best in the lower-left pane around (187,515)–(636,881). Keep a little time on the confirmed 80, 20, 20 before closing. Spread out the clicks and keystrokes to match the words.
- Record the solid preview and any subsequent save separately from boot or recovery. The emulator paths belong outside the picture. Use the title and description in the handoff and the workshop narrator for the final edit.
- The [drawing notes](drawings/README.md) list the rehearsed export choices. Save the final film drawing and exports from the filmed take, with reopen pictures and a short manifest, when making the film.
